"""Blueprint de autenticação: cadastro, login, logout, verificação de e-mail e reset de senha."""
from __future__ import annotations

import os
import re
from pathlib import Path

from flask import Blueprint, abort, flash, redirect, render_template, request, send_file, url_for
from flask_login import current_user, login_required, login_user, logout_user
from werkzeug.security import check_password_hash, generate_password_hash

from src.auth.captcha import get_site_key, verify_recaptcha
from src.auth.email_service import send_reset_email, send_verification_email
from src.auth.models import AuthUser
from src.repositories.progress_repository import (
    consume_email_token,
    create_account,
    create_email_token,
    ensure_user,
    get_account_by_email,
    get_account_by_id,
    get_account_by_username,
    peek_email_token,
    record_login_attempt,
    update_password,
    verify_account,
)

auth = Blueprint("auth", __name__, url_prefix="/auth")
_BACKGROUND_IMAGE = Path(__file__).resolve().parents[2] / "assets" / "images" / "background.png"

_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
_MIN_PW   = 8
_MAX_UN   = 40


def _base_url() -> str:
    return os.getenv("BASE_URL", request.host_url.rstrip("/"))


def _validate_register(form: dict) -> list[str]:
    errors: list[str] = []
    username = (form.get("username") or "").strip()
    email    = (form.get("email")    or "").strip().lower()
    d_name   = (form.get("display_name") or "").strip()
    pw       = form.get("password", "")
    pw2      = form.get("confirm_password", "")

    if not (3 <= len(username) <= _MAX_UN):
        errors.append("Nome de usuário deve ter entre 3 e 40 caracteres.")
    if not re.match(r"^[A-Za-z0-9_\-]+$", username or "x"):
        errors.append("Nome de usuário: use apenas letras, números, _ e -.")
    if not email or not _EMAIL_RE.match(email):
        errors.append("Informe um e-mail válido.")
    if not (2 <= len(d_name) <= 60):
        errors.append("Nome de exibição deve ter entre 2 e 60 caracteres.")
    if len(pw) < _MIN_PW:
        errors.append(f"A senha deve ter no mínimo {_MIN_PW} caracteres.")
    if pw != pw2:
        errors.append("As senhas não coincidem.")
    return errors


def _safe_redirect(next_url: str) -> str:
    """Garante que o redirecionamento seja apenas para URLs internas."""
    if next_url and next_url.startswith("/") and not next_url.startswith("//"):
        return next_url
    return url_for("web.index")


# ─── Login ──────────────────────────────────────────────────────────────────

@auth.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("web.index"))

    next_url = request.args.get("next") or url_for("web.index")

    if request.method == "POST":
        email    = (request.form.get("email")    or "").strip().lower()
        password = request.form.get("password", "")
        next_url = request.form.get("next", next_url)

        account = get_account_by_email(email)

        # Não revelar se o e-mail existe ou não
        if not account or not account["is_active"]:
            flash("E-mail ou senha incorretos.", "error")
            return render_template("auth/login.html", next=next_url)

        # Verificar bloqueio por tentativas
        from datetime import datetime, timezone
        locked_until = account.get("locked_until")
        if locked_until:
            try:
                lt = datetime.fromisoformat(locked_until)
                if lt.tzinfo is None:
                    lt = lt.replace(tzinfo=timezone.utc)
                if datetime.now(timezone.utc) < lt:
                    flash(
                        "Conta bloqueada temporariamente. Aguarde alguns minutos.",
                        "error",
                    )
                    return render_template("auth/login.html", next=next_url)
            except Exception:
                pass

        if not check_password_hash(account["password_hash"], password):
            record_login_attempt(account["id"], success=False)
            flash("E-mail ou senha incorretos.", "error")
            return render_template("auth/login.html", next=next_url)

        if not account["is_verified"]:
            flash(
                "Conta ainda não verificada. Verifique seu e-mail ou reenvie o link.",
                "warning",
            )
            return render_template(
                "auth/login.html",
                next=next_url,
                unverified_email=email,
            )

        record_login_attempt(account["id"], success=True)
        user = AuthUser(account)
        login_user(user, remember=True)
        ensure_user(user.username)

        return redirect(_safe_redirect(next_url))

    return render_template("auth/login.html", next=next_url)


@auth.route("/login-background")
def login_background():
    if not _BACKGROUND_IMAGE.exists():
        abort(404)
    return send_file(_BACKGROUND_IMAGE, mimetype="image/png")


# ─── Cadastro ───────────────────────────────────────────────────────────────

@auth.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("web.index"))

    site_key = get_site_key()

    if request.method == "POST":
        form      = request.form
        username  = (form.get("username")     or "").strip()
        email     = (form.get("email")        or "").strip().lower()
        d_name    = (form.get("display_name") or "").strip() or username
        password  = form.get("password", "")
        captcha_r = form.get("g-recaptcha-response", "")

        if site_key and not verify_recaptcha(captcha_r):
            flash("Verificação reCAPTCHA falhou. Tente novamente.", "error")
            return render_template("auth/register.html", site_key=site_key)

        errors = _validate_register(form)
        if errors:
            for e in errors:
                flash(e, "error")
            return render_template(
                "auth/register.html",
                site_key=site_key,
                prefill={"username": username, "email": email, "display_name": d_name},
            )

        if get_account_by_email(email):
            flash("Este e-mail já está cadastrado.", "error")
            return render_template(
                "auth/register.html",
                site_key=site_key,
                prefill={"username": username, "display_name": d_name},
            )

        if get_account_by_username(username):
            flash("Este nome de usuário já está em uso.", "error")
            return render_template(
                "auth/register.html",
                site_key=site_key,
                prefill={"email": email, "display_name": d_name},
            )

        pw_hash    = generate_password_hash(password)
        account_id = create_account(username, email, pw_hash, d_name)
        ensure_user(username)

        token = create_email_token(account_id, "verify", hours=24)
        sent  = send_verification_email(email, d_name, token, _base_url())

        if not sent:
            flash(
                "Conta criada! Não foi possível enviar o e-mail de verificação — "
                "configure MAIL_USERNAME e MAIL_PASSWORD no arquivo .env.",
                "warning",
            )

        return redirect(url_for("auth.verify_sent", email=email))

    return render_template("auth/register.html", site_key=site_key, prefill={})


# ─── Logout ─────────────────────────────────────────────────────────────────

@auth.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Você saiu com sucesso.", "success")
    return redirect(url_for("auth.login"))


# ─── Verificação de e-mail ──────────────────────────────────────────────────

@auth.route("/verify/sent")
def verify_sent():
    email = request.args.get("email", "")
    return render_template("auth/verify_sent.html", email=email)


@auth.route("/verify/resend", methods=["POST"])
def resend_verification():
    email   = (request.form.get("email") or "").strip().lower()
    account = get_account_by_email(email)

    if account and not account["is_verified"]:
        token = create_email_token(account["id"], "verify", hours=24)
        send_verification_email(email, account["display_name"], token, _base_url())

    # Mensagem genérica para evitar enumeração de e-mails
    flash(
        "Se este e-mail estiver cadastrado e não verificado, um novo link foi enviado.",
        "success",
    )
    return redirect(url_for("auth.verify_sent", email=email))


@auth.route("/verify/<token>")
def verify_email(token: str):
    account = consume_email_token(token, "verify")
    if not account:
        flash("Link de verificação inválido ou expirado.", "error")
        return render_template("auth/verify_result.html", success=False)

    verify_account(account["id"])
    flash("Conta verificada com sucesso! Faça login para continuar.", "success")
    return render_template("auth/verify_result.html", success=True)


# ─── Recuperação de senha ────────────────────────────────────────────────────

@auth.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():
    site_key = get_site_key()

    if request.method == "POST":
        email     = (request.form.get("email") or "").strip().lower()
        captcha_r = request.form.get("g-recaptcha-response", "")

        if site_key and not verify_recaptcha(captcha_r):
            flash("Verificação reCAPTCHA falhou. Tente novamente.", "error")
            return render_template("auth/forgot_password.html", site_key=site_key)

        account = get_account_by_email(email)
        if account and account["is_active"]:
            token = create_email_token(account["id"], "reset", hours=1)
            send_reset_email(email, account["display_name"], token, _base_url())

        # Mensagem genérica para evitar enumeração de e-mails
        flash(
            "Se este e-mail estiver cadastrado, você receberá um link de redefinição em breve.",
            "success",
        )
        return redirect(url_for("auth.forgot_password"))

    return render_template("auth/forgot_password.html", site_key=site_key)


@auth.route("/reset-password/<token>", methods=["GET", "POST"])
def reset_password(token: str):
    if request.method == "POST":
        account  = consume_email_token(token, "reset")
        if not account:
            flash("Link de redefinição inválido ou expirado.", "error")
            return redirect(url_for("auth.forgot_password"))

        password = request.form.get("password", "")
        confirm  = request.form.get("confirm_password", "")

        if len(password) < _MIN_PW:
            flash(f"A senha deve ter no mínimo {_MIN_PW} caracteres.", "error")
            return render_template("auth/reset_password.html", token=token)
        if password != confirm:
            flash("As senhas não coincidem.", "error")
            return render_template("auth/reset_password.html", token=token)

        update_password(account["id"], generate_password_hash(password))
        flash("Senha redefinida com sucesso! Faça login com a nova senha.", "success")
        return redirect(url_for("auth.login"))

    # GET: valida o token antes de exibir o formulário
    if not peek_email_token(token, "reset"):
        flash("Link de redefinição inválido ou expirado.", "error")
        return redirect(url_for("auth.forgot_password"))

    return render_template("auth/reset_password.html", token=token)
