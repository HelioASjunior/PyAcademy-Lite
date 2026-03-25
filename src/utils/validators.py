from __future__ import annotations

import re

EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def normalize_email(value: str) -> str:
    return (value or "").strip().lower()


def normalize_username(value: str) -> str:
    return " ".join((value or "").strip().split())[:40]


def is_valid_email(value: str) -> bool:
    return bool(EMAIL_REGEX.match(normalize_email(value)))


def is_strong_password(value: str) -> bool:
    raw = value or ""
    if len(raw) < 8:
        return False
    has_upper = any(ch.isupper() for ch in raw)
    has_lower = any(ch.islower() for ch in raw)
    has_digit = any(ch.isdigit() for ch in raw)
    return has_upper and has_lower and has_digit
