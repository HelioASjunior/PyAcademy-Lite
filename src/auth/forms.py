from __future__ import annotations

from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, FileField, FileRequired
from wtforms import BooleanField, EmailField, PasswordField, StringField
from wtforms.validators import DataRequired, Email, Length, Optional


class RegisterForm(FlaskForm):
    username = StringField(
        "Username",
        validators=[
            DataRequired(message="Informe um username."),
            Length(min=3, max=40, message="Username deve ter entre 3 e 40 caracteres."),
        ],
    )
    email = EmailField(
        "Email",
        validators=[
            DataRequired(message="Informe um email."),
            Email(message="Informe um email valido."),
            Length(max=255, message="Email deve ter no maximo 255 caracteres."),
        ],
    )
    password = PasswordField(
        "Senha",
        validators=[
            DataRequired(message="Informe uma senha."),
            Length(min=8, max=128, message="Senha deve ter entre 8 e 128 caracteres."),
        ],
    )
    profile_image = FileField(
        "Foto de perfil",
        validators=[
            FileRequired(),
            FileAllowed(["jpg", "jpeg", "png", "gif", "webp"], "Envie uma imagem valida."),
        ],
    )


class LoginForm(FlaskForm):
    identifier = StringField("Email ou username", validators=[DataRequired(), Length(min=3, max=255)])
    password = PasswordField("Senha", validators=[DataRequired(), Length(min=8, max=128)])
    remember = BooleanField("Lembrar sessao")


class ForgotPasswordForm(FlaskForm):
    email = EmailField("Email", validators=[DataRequired(), Email(), Length(max=255)])


class ResetPasswordForm(FlaskForm):
    password = PasswordField(
        "Nova senha",
        validators=[
            DataRequired(message="Informe uma nova senha."),
            Length(min=8, max=128, message="Senha deve ter entre 8 e 128 caracteres."),
        ],
    )


class ResendConfirmationForm(FlaskForm):
    email = EmailField("Email", validators=[DataRequired(), Email(), Length(max=255)])


class ConfirmEmailCodeForm(FlaskForm):
    email = EmailField("Email", validators=[DataRequired(), Email(), Length(max=255)])
    code = StringField("Codigo de ativacao", validators=[DataRequired(), Length(min=4, max=12)])


class ProfileImageForm(FlaskForm):
    profile_image = FileField(
        "Nova foto",
        validators=[
            FileRequired(),
            FileAllowed(["jpg", "jpeg", "png", "gif", "webp"], "Envie uma imagem valida."),
        ],
    )


class DeleteAccountForm(FlaskForm):
    password = PasswordField("Senha atual", validators=[Optional(), Length(min=8, max=128)])
    confirm = StringField("Digite EXCLUIR", validators=[DataRequired(), Length(min=7, max=7)])
