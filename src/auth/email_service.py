"""Serviço de e-mail via SMTP padrão (smtplib built-in)."""
from __future__ import annotations

import logging
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

log = logging.getLogger(__name__)


def _cfg() -> dict:
    return {
        "server":   os.getenv("MAIL_SERVER",   "smtp.gmail.com"),
        "port":     int(os.getenv("MAIL_PORT", "587")),
        "use_tls":  os.getenv("MAIL_USE_TLS",  "true").lower() == "true",
        "username": os.getenv("MAIL_USERNAME",  ""),
        "password": os.getenv("MAIL_PASSWORD",  ""),
        "sender":   os.getenv("MAIL_DEFAULT_SENDER", os.getenv("MAIL_USERNAME", "")),
    }


def _send(to_email: str, subject: str, html_body: str, text_body: str) -> bool:
    """Envia um e-mail. Retorna True em caso de sucesso."""
    log.info("[EMAIL] _send() chamado | para=%s | assunto=%s", to_email, subject)

    cfg = _cfg()
    log.debug(
        "[EMAIL] Configuração | server=%s | port=%s | use_tls=%s | username=%s | sender=%s",
        cfg["server"], cfg["port"], cfg["use_tls"],
        cfg["username"] or "<não definido>",
        cfg["sender"]   or "<não definido>",
    )

    if not cfg["username"] or not cfg["password"]:
        log.warning(
            "[EMAIL] Abortado — MAIL_USERNAME ou MAIL_PASSWORD não configurados "
            "| para=%s | assunto=%s",
            to_email, subject,
        )
        return False

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"]    = cfg["sender"]
    msg["To"]      = to_email

    msg.attach(MIMEText(text_body, "plain", "utf-8"))
    msg.attach(MIMEText(html_body, "html",  "utf-8"))

    try:
        log.info(
            "[EMAIL] Conectando ao SMTP | server=%s | port=%s",
            cfg["server"], cfg["port"],
        )
        with smtplib.SMTP(cfg["server"], cfg["port"], timeout=15) as smtp:
            if cfg["use_tls"]:
                log.debug("[EMAIL] Enviando EHLO inicial")
                smtp.ehlo()
                log.debug("[EMAIL] Iniciando STARTTLS")
                smtp.starttls()
                log.debug("[EMAIL] Enviando EHLO pós-TLS")
                smtp.ehlo()

            log.debug("[EMAIL] Autenticando | username=%s", cfg["username"])
            smtp.login(cfg["username"], cfg["password"])
            log.debug("[EMAIL] Autenticação bem-sucedida")

            log.info(
                "[EMAIL] Enviando mensagem | de=%s | para=%s",
                cfg["sender"], to_email,
            )
            smtp.sendmail(cfg["sender"], [to_email], msg.as_string())

        log.info("[EMAIL] Mensagem enviada com sucesso | para=%s | assunto=%s", to_email, subject)
        return True

    except smtplib.SMTPAuthenticationError as exc:
        log.error(
            "[EMAIL] Falha de autenticação SMTP | username=%s | erro=%s",
            cfg["username"], exc,
        )
    except smtplib.SMTPConnectError as exc:
        log.error(
            "[EMAIL] Falha ao conectar ao servidor SMTP | server=%s | port=%s | erro=%s",
            cfg["server"], cfg["port"], exc,
        )
    except smtplib.SMTPServerDisconnected as exc:
        log.error("[EMAIL] Servidor SMTP desconectou inesperadamente | erro=%s", exc)
    except smtplib.SMTPException as exc:
        log.error("[EMAIL] Erro SMTP | erro=%s", exc)
    except OSError as exc:
        # Captura "Network is unreachable", timeouts e erros de socket
        log.error(
            "[EMAIL] Erro de rede/OS ao conectar | server=%s | port=%s | erro=%s",
            cfg["server"], cfg["port"], exc,
        )
    except Exception as exc:
        log.exception("[EMAIL] Erro inesperado ao enviar e-mail | erro=%s", exc)

    return False


def _layout(content: str) -> str:
    """Envolve o conteúdo em um template HTML minimalista com o tema do sistema."""
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
  body{{font-family:'Inter',Arial,sans-serif;background:#1e1e1e;color:#d4d4d4;margin:0;padding:20px}}
  .wrap{{max-width:560px;margin:0 auto}}
  .card{{background:#252526;border-radius:8px;padding:32px;border:1px solid #333}}
  .head{{text-align:center;margin-bottom:24px}}
  .logo{{font-size:36px}}
  .brand{{font-size:20px;color:#d4d4d4;font-weight:700}}
  .brand span{{color:#4ec9b0}}
  h2{{color:#fff;margin:0 0 12px}}
  p{{color:#9d9d9d;line-height:1.6;margin:8px 0}}
  .btn{{display:inline-block;background:#4ec9b0;color:#1e1e1e;padding:12px 28px;
        border-radius:6px;text-decoration:none;font-weight:700;margin:20px 0}}
  .warn{{color:#cca700;font-size:13px;margin-top:12px}}
  .foot{{margin-top:20px;font-size:12px;color:#6a6a6a;text-align:center}}
</style>
</head>
<body>
<div class="wrap">
  <div class="card">
    <div class="head">
      <div class="logo">🐍</div>
      <div class="brand">Python<span>Trainer</span></div>
    </div>
    {content}
    <div class="foot">Você recebeu este e-mail porque se cadastrou no PythonTrainer.</div>
  </div>
</div>
</body>
</html>"""


def send_verification_email(
    to_email: str, display_name: str, token: str, base_url: str
) -> bool:
    url = f"{base_url.rstrip('/')}/auth/verify/{token}"
    html = _layout(f"""
        <h2>Olá, {display_name}!</h2>
        <p>Obrigado por se cadastrar no <strong>PythonTrainer</strong>.
           Clique no botão abaixo para ativar sua conta:</p>
        <div style="text-align:center">
          <a href="{url}" class="btn">✅ Verificar minha conta</a>
        </div>
        <p class="warn">⏰ Este link expira em <strong>24 horas</strong>.</p>
        <p>Se você não se cadastrou, ignore este e-mail.</p>
    """)
    text = (
        f"Olá, {display_name}!\n\n"
        f"Ative sua conta do PythonTrainer acessando:\n{url}\n\n"
        "Este link expira em 24 horas.\n"
    )
    return _send(to_email, "Verifique seu e-mail — PythonTrainer", html, text)


def send_reset_email(
    to_email: str, display_name: str, token: str, base_url: str
) -> bool:
    url = f"{base_url.rstrip('/')}/auth/reset-password/{token}"
    html = _layout(f"""
        <h2>Redefinição de senha</h2>
        <p>Olá, {display_name}! Recebemos uma solicitação para redefinir a sua senha.</p>
        <div style="text-align:center">
          <a href="{url}" class="btn">🔑 Redefinir minha senha</a>
        </div>
        <p class="warn">⏰ Este link expira em <strong>1 hora</strong>.</p>
        <p>Se não foi você, ignore este e-mail. Sua senha permanece inalterada.</p>
    """)
    text = (
        f"Olá, {display_name}!\n\n"
        f"Redefina sua senha do PythonTrainer acessando:\n{url}\n\n"
        "Este link expira em 1 hora.\n"
        "Se não foi você, ignore este e-mail.\n"
    )
    return _send(to_email, "Redefinição de senha — PythonTrainer", html, text)
