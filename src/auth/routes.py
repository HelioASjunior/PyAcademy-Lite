from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

from flask import Blueprint, current_app, flash, redirect, render_template, request, session, url_for
from flask_login import current_user, login_required, login_user, logout_user

from src.auth.forms import (
    ConfirmEmailCodeForm,
    DeleteAccountForm,
    ForgotPasswordForm,
    LoginForm,
    ProfileImageForm,
    RegisterForm,
    ResendConfirmationForm,
    ResetPasswordForm,
)
from src.extensions import db, limiter
from src.models.user import User
from src.services.account_service import AccountService
from src.services.audit_service import AuditService
from src.services.captcha_service import CaptchaService
from src.services.email_service import EmailService
from src.services.login_security_service import LoginSecurityService
from src.services.token_service import TokenService
from src.utils.session_security import clear_authenticated_session, renew_authenticated_session
from src.utils.uploads import delete_profile_image, resolve_profile_image_url, save_validated_profile_image
from src.utils.validators import is_strong_password, normalize_email, normalize_username


auth_bp = Blueprint("auth", __name__, url_prefix="/auth")
email_service = EmailService()
captcha_service = CaptchaService()


def _captcha_is_valid() -> bool:
    captcha_token = request.form.get("captcha_token", "")
    return captcha_service.verify(captcha_token, remote_ip=request.remote_addr)


def _audit(event_type: str, status: str, user_id: int | None = None, metadata: dict | None = None) -> None:
    AuditService.record(
        event_type=event_type,
        status=status,
        user_id=user_id,
        ip_address=request.remote_addr,
        user_agent=request.user_agent.string,
        metadata=metadata,
    )


def _dev_link_hint(link_type: str, url: str) -> None:
    """Expose action links only in non-production when SMTP is disabled."""
    if current_app.config.get("ENVIRONMENT") == "production":
        return
    if current_app.config.get("EMAIL_ENABLED", False):
        return
    flash(f"[DEV] {link_type}: {url}", "info")


def _confirm_user_email(user: User) -> None:
    user.email_confirmed = True
    user.email_confirmed_at = datetime.now(UTC)
    TokenService.invalidate_user_tokens(user.id, "email_confirmation")
    TokenService.invalidate_user_tokens(user.id, "email_confirmation_code")
    db.session.commit()


@auth_bp.route("/register", methods=["GET", "POST"])
@limiter.limit("10 per hour; 3 per minute")
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    form = RegisterForm()
    if form.validate_on_submit():
        if not _captcha_is_valid():
            _audit("register", "failed", metadata={"reason": "captcha"})
            flash("Nao foi possivel validar a verificacao humana.", "error")
            return render_template("auth/register.html", form=form)

        username = normalize_username(form.username.data)
        email = normalize_email(form.email.data)
        password = form.password.data

        if not is_strong_password(password):
            _audit("register", "failed", metadata={"reason": "weak_password", "username": username})
            flash("A senha deve conter letras maiusculas, minusculas e numeros.", "error")
            return render_template("auth/register.html", form=form)

        if User.query.filter_by(username=username).first() is not None:
            _audit("register", "failed", metadata={"reason": "username_exists", "username": username})
            flash("Nao foi possivel concluir o cadastro com os dados informados.", "error")
            return render_template("auth/register.html", form=form)

        if User.query.filter_by(email=email).first() is not None:
            _audit("register", "failed", metadata={"reason": "email_exists"})
            flash("Este email ja esta cadastrado. Voce pode recuperar sua senha.", "warning")
            return render_template(
                "auth/register.html",
                form=form,
                suggest_recover_password=True,
                recover_email=email,
            )

        image_path = save_validated_profile_image(
            form.profile_image.data,
            Path(current_app.config["UPLOAD_FOLDER"]),
            set(current_app.config["ALLOWED_IMAGE_EXTENSIONS"]),
        )

        user = User(username=username, email=email, profile_image=image_path)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        token = TokenService.issue_token(
            user_id=user.id,
            purpose="email_confirmation",
            expires_minutes=current_app.config["EMAIL_CONFIRM_TOKEN_MINUTES"],
            invalidate_previous=True,
        )
        confirmation_code = TokenService.issue_numeric_code(
            user_id=user.id,
            purpose="email_confirmation_code",
            expires_minutes=current_app.config["EMAIL_CONFIRM_TOKEN_MINUTES"],
            digits=6,
            invalidate_previous=True,
        )
        confirmation_url = url_for("auth.confirm_email", token=token, _external=True)
        confirmation_code_url = url_for("auth.confirm_email_code", _external=True)
        try:
            email_service.send_account_confirmation(
                user.email,
                confirmation_url,
                confirmation_code=confirmation_code,
                confirmation_code_url=confirmation_code_url,
            )
        except RuntimeError:
            _audit("register", "failed", user_id=user.id, metadata={"reason": "email_send_failed"})
            current_app.logger.exception("Falha ao enviar email de confirmacao")
            flash("Conta criada, mas houve falha ao enviar o email de confirmacao. Revise SMTP e tente reenviar.", "warning")
        _dev_link_hint("Link de confirmacao", confirmation_url)

        _audit("register", "success", user_id=user.id)
        flash("Conta criada. Verifique seu email para confirmar o cadastro.", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/register.html", form=form)


@auth_bp.route("/login", methods=["GET", "POST"])
@limiter.limit("20 per hour; 5 per minute")
def login():
    if current_user.is_authenticated:
        return redirect(url_for("web.index"))

    form = LoginForm()
    if form.validate_on_submit():
        if not _captcha_is_valid():
            _audit("login", "failed", metadata={"reason": "captcha"})
            flash("Nao foi possivel validar a verificacao humana.", "error")
            return render_template("auth/login.html", form=form)

        identifier = (form.identifier.data or "").strip().lower()
        ip_address = request.remote_addr or "0.0.0.0"
        can_attempt, retry_after = LoginSecurityService.can_attempt_login(
            identifier=identifier,
            ip_address=ip_address,
            max_attempts=current_app.config["MAX_LOGIN_ATTEMPTS"],
            window_minutes=current_app.config["LOGIN_WINDOW_MINUTES"],
            base_block_seconds=current_app.config["LOGIN_PROGRESSIVE_BLOCK_BASE_SECONDS"],
            max_block_seconds=current_app.config["LOGIN_PROGRESSIVE_BLOCK_CAP_SECONDS"],
        )
        if not can_attempt:
            _audit("login", "blocked", metadata={"retry_after": retry_after})
            flash("Muitas tentativas. Tente novamente mais tarde.", "error")
            return render_template("auth/login.html", form=form)

        user = User.query.filter((User.email == identifier) | (User.username == identifier)).first()
        if user is None or not user.check_password(form.password.data):
            LoginSecurityService.register_attempt(identifier, ip_address, successful=False)
            _audit("login", "failed", metadata={"reason": "invalid_credentials"})
            flash("Credenciais invalidas.", "error")
            return render_template("auth/login.html", form=form)

        if not user.email_confirmed:
            _audit("login", "failed", user_id=user.id, metadata={"reason": "email_not_confirmed"})
            flash("Confirme seu email antes de acessar a plataforma.", "warning")
            return redirect(url_for("auth.resend_confirmation"))

        renew_authenticated_session(request)
        user.last_login_at = datetime.now(UTC)
        db.session.commit()

        LoginSecurityService.register_attempt(identifier, ip_address, successful=True)
        login_user(user, remember=bool(form.remember.data))
        session.permanent = True
        session["user_id"] = user.id
        _audit("login", "success", user_id=user.id)
        flash("Login realizado com sucesso.", "success")
        next_url = request.args.get("next", "").strip()
        if next_url.startswith("/") and not next_url.startswith("//"):
            return redirect(next_url)
        return redirect(url_for("web.index"))

    return render_template("auth/login.html", form=form)


@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    _audit("logout", "success", user_id=current_user.id)
    clear_authenticated_session()
    logout_user()
    flash("Sessao encerrada com seguranca.", "success")
    return redirect(url_for("auth.login"))


@auth_bp.route("/signout", methods=["GET"])
def signout():
    user_id = current_user.id if current_user.is_authenticated else None
    if user_id is not None:
        _audit("logout", "success", user_id=user_id)
        logout_user()
    clear_authenticated_session()
    session.clear()
    flash("Sessao encerrada com seguranca.", "success")
    return redirect(url_for("auth.login"))


@auth_bp.route("/confirm-email/<token>")
@limiter.limit("30 per hour")
def confirm_email(token: str):
    token_row = TokenService.consume_token(token, "email_confirmation")
    if not token_row:
        _audit("confirm_email", "failed")
        flash("Link invalido ou expirado.", "error")
        return redirect(url_for("auth.login"))

    user = User.query.get(token_row.user_id)
    if not user:
        _audit("confirm_email", "failed")
        flash("Nao foi possivel validar sua confirmacao.", "error")
        return redirect(url_for("auth.login"))

    _confirm_user_email(user)

    _audit("confirm_email", "success", user_id=user.id)
    flash("Email confirmado com sucesso. Voce ja pode entrar.", "success")
    return redirect(url_for("auth.login"))


@auth_bp.route("/confirm-email-code", methods=["GET", "POST"])
@limiter.limit("20 per hour; 5 per minute")
def confirm_email_code():
    form = ConfirmEmailCodeForm()
    if form.validate_on_submit():
        email = normalize_email(form.email.data)
        code = "".join(ch for ch in (form.code.data or "") if ch.isdigit())

        user = User.query.filter_by(email=email).first()
        if not user:
            _audit("confirm_email_code", "failed", metadata={"reason": "user_not_found"})
            flash("Codigo invalido ou expirado.", "error")
            return render_template("auth/confirm_email_code.html", form=form)

        token_row = TokenService.consume_token(code, "email_confirmation_code")
        if not token_row or token_row.user_id != user.id:
            _audit("confirm_email_code", "failed", user_id=user.id, metadata={"reason": "token_invalid"})
            flash("Codigo invalido ou expirado.", "error")
            return render_template("auth/confirm_email_code.html", form=form)

        _confirm_user_email(user)
        _audit("confirm_email_code", "success", user_id=user.id)
        flash("Email confirmado com sucesso. Voce ja pode entrar.", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/confirm_email_code.html", form=form)


@auth_bp.route("/resend-confirmation", methods=["GET", "POST"])
@limiter.limit("30 per hour; 8 per minute")
def resend_confirmation():
    form = ResendConfirmationForm()
    if form.validate_on_submit():
        email = normalize_email(form.email.data)
        user = User.query.filter_by(email=email).first()
        if not user:
            _audit("resend_confirmation", "failed", metadata={"reason": "user_not_found"})
            flash("Email nao encontrado. Verifique o endereco ou crie uma nova conta.", "warning")
            return render_template("auth/resend_confirmation.html", form=form)

        if user.email_confirmed:
            _audit("resend_confirmation", "completed", user_id=user.id, metadata={"reason": "already_confirmed"})
            flash("Este email ja foi confirmado. Voce pode fazer login normalmente.", "info")
            return redirect(url_for("auth.login"))

        token = TokenService.issue_token(
            user_id=user.id,
            purpose="email_confirmation",
            expires_minutes=current_app.config["EMAIL_CONFIRM_TOKEN_MINUTES"],
            invalidate_previous=True,
        )
        confirmation_code = TokenService.issue_numeric_code(
            user_id=user.id,
            purpose="email_confirmation_code",
            expires_minutes=current_app.config["EMAIL_CONFIRM_TOKEN_MINUTES"],
            digits=6,
            invalidate_previous=True,
        )
        confirmation_url = url_for("auth.confirm_email", token=token, _external=True)
        confirmation_code_url = url_for("auth.confirm_email_code", _external=True)
        try:
            email_service.send_account_confirmation(
                user.email,
                confirmation_url,
                confirmation_code=confirmation_code,
                confirmation_code_url=confirmation_code_url,
            )
            _audit("resend_confirmation", "success", user_id=user.id)
            flash("Email reenviado com sucesso. Enviamos link e codigo de ativacao.", "success")
        except RuntimeError:
            _audit("resend_confirmation", "failed", user_id=user.id, metadata={"reason": "email_send_failed"})
            current_app.logger.exception("Falha ao reenviar email de confirmacao")
            flash("Nao foi possivel enviar o email agora. Revise SMTP e tente novamente.", "warning")
        _dev_link_hint("Novo link de confirmacao", confirmation_url)
        return redirect(url_for("auth.login"))

    return render_template("auth/resend_confirmation.html", form=form)


@auth_bp.route("/forgot-password", methods=["GET", "POST"])
@limiter.limit("10 per hour; 3 per minute")
def forgot_password():
    form = ForgotPasswordForm()
    if request.method == "GET":
        hinted_email = normalize_email(request.args.get("email", ""))
        if hinted_email:
            form.email.data = hinted_email
    if form.validate_on_submit():
        email = normalize_email(form.email.data)
        user = User.query.filter_by(email=email).first()

        if user:
            token = TokenService.issue_token(
                user_id=user.id,
                purpose="password_reset",
                expires_minutes=current_app.config["PASSWORD_RESET_TOKEN_MINUTES"],
                invalidate_previous=True,
            )
            reset_url = url_for("auth.reset_password", token=token, _external=True)
            try:
                email_service.send_password_reset(user.email, reset_url)
            except RuntimeError:
                _audit("password_reset_request", "failed", user_id=user.id, metadata={"reason": "email_send_failed"})
                current_app.logger.exception("Falha ao enviar email de recuperacao")
                flash("Nao foi possivel enviar o email agora. Revise SMTP e tente novamente.", "warning")
            _dev_link_hint("Link de redefinicao de senha", reset_url)
            _audit("password_reset_request", "success", user_id=user.id)
        else:
            _audit("password_reset_request", "completed")

        flash("Se o email estiver cadastrado, enviaremos instrucoes de recuperacao.", "info")
        return redirect(url_for("auth.login"))

    return render_template("auth/forgot_password.html", form=form)


@auth_bp.route("/reset-password/<token>", methods=["GET", "POST"])
@limiter.limit("20 per hour; 5 per minute")
def reset_password(token: str):
    form = ResetPasswordForm()
    if form.validate_on_submit():
        if not is_strong_password(form.password.data):
            _audit("password_reset", "failed", metadata={"reason": "weak_password"})
            flash("A senha deve conter letras maiusculas, minusculas e numeros.", "error")
            return render_template("auth/reset_password.html", form=form, token=token)

        token_row = TokenService.consume_token(token, "password_reset")
        if not token_row:
            _audit("password_reset", "failed", metadata={"reason": "token_invalid"})
            flash("Link invalido ou expirado.", "error")
            return redirect(url_for("auth.forgot_password"))

        user = User.query.get(token_row.user_id)
        if not user:
            _audit("password_reset", "failed", metadata={"reason": "user_not_found"})
            flash("Nao foi possivel concluir a operacao.", "error")
            return redirect(url_for("auth.forgot_password"))

        user.set_password(form.password.data)
        TokenService.invalidate_user_tokens(user.id, "password_reset")
        db.session.commit()

        _audit("password_reset", "success", user_id=user.id)
        flash("Senha atualizada com sucesso.", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/reset_password.html", form=form, token=token)


@auth_bp.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    form = ProfileImageForm()
    delete_form = DeleteAccountForm()
    profile_image_url = resolve_profile_image_url(current_user.profile_image)

    if form.validate_on_submit():
        old_image = current_user.profile_image
        image_path = save_validated_profile_image(
            form.profile_image.data,
            Path(current_app.config["UPLOAD_FOLDER"]),
            set(current_app.config["ALLOWED_IMAGE_EXTENSIONS"]),
        )
        current_user.profile_image = image_path
        db.session.commit()

        if old_image and old_image != image_path:
            delete_profile_image(old_image)

        _audit("profile_image_update", "success", user_id=current_user.id)
        flash("Foto de perfil atualizada com sucesso.", "success")
        return redirect(url_for("auth.profile"))

    return render_template(
        "auth/profile.html",
        form=form,
        delete_form=delete_form,
        profile_image_url=profile_image_url,
    )


@auth_bp.route("/delete-account", methods=["POST"])
@login_required
@limiter.limit("3 per day")
def delete_account():
    form = DeleteAccountForm()
    if not form.validate_on_submit() or (form.confirm.data or "").strip().upper() != "EXCLUIR":
        flash("Confirme a exclusao digitando EXCLUIR.", "error")
        return redirect(url_for("auth.profile"))

    if current_app.config.get("ACCOUNT_DELETION_REQUIRES_PASSWORD", True):
        password = (form.password.data or "").strip()
        if not password or not current_user.check_password(password):
            _audit("account_delete", "failed", user_id=current_user.id, metadata={"reason": "invalid_password"})
            flash("Senha invalida para confirmar a exclusao.", "error")
            return redirect(url_for("auth.profile"))

    user_id = current_user.id
    user_to_delete = User.query.get(user_id)
    image_path = current_user.profile_image
    clear_authenticated_session()
    logout_user()

    if image_path:
        delete_profile_image(image_path)

    if user_to_delete:
        AccountService.delete_user_account(user_to_delete)
    _audit("account_delete", "success", user_id=user_id)
    flash("Sua conta foi excluida com sucesso.", "success")
    return redirect(url_for("auth.register"))
