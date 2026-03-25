from __future__ import annotations

import smtplib
import socket
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from flask import current_app, render_template


class EmailService:
    """Servico desacoplado de envio de emails transacionais.

    Em desenvolvimento, pode apenas registrar logs sem enviar de fato.
    """

    def send_account_confirmation(
        self,
        recipient: str,
        confirmation_url: str,
        confirmation_code: str | None = None,
        confirmation_code_url: str | None = None,
    ) -> None:
        html_body = render_template(
            "emails/confirm_account.html",
            confirmation_url=confirmation_url,
            confirmation_code=confirmation_code,
            confirmation_code_url=confirmation_code_url,
        )
        self._send_html_email(recipient, "Confirme sua conta no PythonTrainer", html_body)

    def send_password_reset(self, recipient: str, reset_url: str) -> None:
        html_body = render_template("emails/reset_password.html", reset_url=reset_url)
        self._send_html_email(recipient, "Recuperacao de senha do PythonTrainer", html_body)

    def _send_html_email(self, recipient: str, subject: str, html_body: str) -> None:
        if not current_app.config.get("EMAIL_ENABLED", False):
            current_app.logger.info("Email desativado em ambiente atual", extra={"event": "email_skipped", "status": "disabled"})
            return

        mail_host = (current_app.config.get("MAIL_HOST") or "").strip()
        mail_from = (current_app.config.get("MAIL_FROM") or "").strip()
        mail_username = (current_app.config.get("MAIL_USERNAME") or "").strip()
        mail_password = current_app.config.get("MAIL_PASSWORD") or ""
        mail_port = int(current_app.config.get("MAIL_PORT", 587))
        mail_use_tls = bool(current_app.config.get("MAIL_USE_TLS", True))

        if not mail_host:
            raise RuntimeError("MAIL_HOST nao configurado.")
        if not mail_from:
            raise RuntimeError("MAIL_FROM nao configurado.")
        if not mail_username or not mail_password:
            raise RuntimeError("MAIL_USERNAME e MAIL_PASSWORD sao obrigatorios quando EMAIL_ENABLED=true.")

        message = MIMEMultipart("alternative")
        message["Subject"] = subject
        message["From"] = mail_from
        message["To"] = recipient
        message.attach(MIMEText(html_body, "html", "utf-8"))

        try:
            with smtplib.SMTP(mail_host, mail_port, timeout=20) as smtp:
                if mail_use_tls:
                    smtp.starttls()
                smtp.login(mail_username, mail_password)
                smtp.sendmail(message["From"], [recipient], message.as_string())
        except (smtplib.SMTPException, socket.error, TimeoutError) as exc:
            raise RuntimeError(f"Falha ao enviar email via SMTP: {exc}") from exc
