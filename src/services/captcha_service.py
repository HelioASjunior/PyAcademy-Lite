from __future__ import annotations

from typing import Any

import requests
from flask import current_app


class CaptchaService:
    def verify(self, token: str, remote_ip: str | None = None) -> bool:
        if not current_app.config.get("CAPTCHA_ENABLED", False):
            return True

        provider = current_app.config.get("CAPTCHA_PROVIDER", "turnstile").lower()
        if provider == "turnstile":
            return self._verify_turnstile(token, remote_ip)
        if provider == "recaptcha":
            return self._verify_recaptcha(token, remote_ip)
        return False

    def _verify_turnstile(self, token: str, remote_ip: str | None) -> bool:
        secret = current_app.config.get("TURNSTILE_SECRET_KEY", "")
        if not secret or not token:
            return False

        payload: dict[str, Any] = {"secret": secret, "response": token}
        if remote_ip:
            payload["remoteip"] = remote_ip

        response = requests.post(
            "https://challenges.cloudflare.com/turnstile/v0/siteverify",
            data=payload,
            timeout=8,
        )
        data = response.json()
        return bool(data.get("success"))

    def _verify_recaptcha(self, token: str, remote_ip: str | None) -> bool:
        secret = current_app.config.get("RECAPTCHA_SECRET_KEY", "")
        if not secret or not token:
            return False

        payload: dict[str, Any] = {"secret": secret, "response": token}
        if remote_ip:
            payload["remoteip"] = remote_ip

        response = requests.post(
            "https://www.google.com/recaptcha/api/siteverify",
            data=payload,
            timeout=8,
        )
        data = response.json()
        return bool(data.get("success"))
