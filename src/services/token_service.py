from __future__ import annotations

import hashlib
import secrets
import string
from datetime import datetime, timedelta, UTC

from src.extensions import db
from src.models.auth_token import AuthToken


class TokenService:
    @staticmethod
    def issue_token(user_id: int, purpose: str, expires_minutes: int, invalidate_previous: bool = True) -> str:
        if invalidate_previous:
            TokenService.invalidate_user_tokens(user_id, purpose)

        raw_token = secrets.token_urlsafe(48)
        token_hash = hashlib.sha256(raw_token.encode("utf-8")).hexdigest()
        token = AuthToken(
            user_id=user_id,
            purpose=purpose,
            token_hash=token_hash,
            expires_at=datetime.now(UTC) + timedelta(minutes=expires_minutes),
        )
        db.session.add(token)
        db.session.commit()
        return raw_token

    @staticmethod
    def issue_numeric_code(
        user_id: int,
        purpose: str,
        expires_minutes: int,
        digits: int = 6,
        invalidate_previous: bool = True,
    ) -> str:
        if invalidate_previous:
            TokenService.invalidate_user_tokens(user_id, purpose)

        code = "".join(secrets.choice(string.digits) for _ in range(max(4, digits)))
        token_hash = hashlib.sha256(code.encode("utf-8")).hexdigest()
        token = AuthToken(
            user_id=user_id,
            purpose=purpose,
            token_hash=token_hash,
            expires_at=datetime.now(UTC) + timedelta(minutes=expires_minutes),
        )
        db.session.add(token)
        db.session.commit()
        return code

    @staticmethod
    def consume_token(raw_token: str, purpose: str) -> AuthToken | None:
        token_hash = hashlib.sha256((raw_token or "").encode("utf-8")).hexdigest()
        token = AuthToken.query.filter_by(token_hash=token_hash, purpose=purpose).first()
        if not token or not token.is_active:
            return None

        token.used_at = datetime.now(UTC)
        TokenService.invalidate_user_tokens(token.user_id, purpose)
        db.session.commit()
        return token

    @staticmethod
    def invalidate_user_tokens(user_id: int, purpose: str) -> None:
        tokens = AuthToken.query.filter_by(user_id=user_id, purpose=purpose).all()
        now = datetime.now(UTC)
        changed = False
        for item in tokens:
            if item.used_at is None and item.invalidated_at is None:
                item.invalidated_at = now
                changed = True
        if changed:
            db.session.commit()
