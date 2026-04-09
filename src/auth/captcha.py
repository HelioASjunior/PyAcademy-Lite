"""Verificação de reCAPTCHA v2 via API do Google."""
from __future__ import annotations

import json
import os
from urllib import request as url_request
from urllib.parse import urlencode

_VERIFY_URL = "https://www.google.com/recaptcha/api/siteverify"


def verify_recaptcha(response_token: str) -> bool:
    """Valida o token reCAPTCHA v2 com o servidor do Google.

    Se RECAPTCHA_SECRET_KEY não estiver configurada, retorna True (modo dev).
    """
    secret = os.getenv("RECAPTCHA_SECRET_KEY", "").strip()
    if not secret:
        return True  # modo desenvolvimento: pular validação

    if not response_token:
        return False

    data = urlencode({"secret": secret, "response": response_token}).encode()
    try:
        with url_request.urlopen(_VERIFY_URL, data=data, timeout=10) as resp:
            result = json.loads(resp.read())
        return bool(result.get("success", False))
    except Exception as exc:
        print(f"[RECAPTCHA ERRO] {exc}")
        return False


def get_site_key() -> str:
    """Retorna a chave pública para renderização do widget."""
    return os.getenv("RECAPTCHA_SITE_KEY", "")
