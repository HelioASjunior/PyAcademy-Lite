from __future__ import annotations

from datetime import UTC, datetime, timedelta

from sqlalchemy import or_

from src.extensions import db
from src.models.login_attempt import LoginAttempt


class LoginSecurityService:
    @staticmethod
    def can_attempt_login(
        identifier: str,
        ip_address: str,
        max_attempts: int,
        window_minutes: int,
        base_block_seconds: int,
        max_block_seconds: int,
    ) -> tuple[bool, int]:
        threshold = datetime.now(UTC) - timedelta(minutes=window_minutes)
        failed_attempts = (
            LoginAttempt.query.filter(
                LoginAttempt.successful.is_(False),
                LoginAttempt.created_at >= threshold,
                or_(LoginAttempt.identifier == identifier, LoginAttempt.ip_address == ip_address),
            )
            .order_by(LoginAttempt.created_at.desc())
            .all()
        )

        failed_count = len(failed_attempts)
        if failed_count < max_attempts:
            return True, 0

        latest_failure = failed_attempts[0]
        overflow = failed_count - max_attempts + 1
        penalty_seconds = min(max_block_seconds, base_block_seconds * (2 ** max(0, overflow - 1)))
        lock_until = latest_failure.created_at + timedelta(seconds=penalty_seconds)
        retry_after = int((lock_until - datetime.now(UTC)).total_seconds())
        if retry_after > 0:
            return False, retry_after
        return True, 0

    @staticmethod
    def register_attempt(identifier: str, ip_address: str, successful: bool) -> None:
        attempt = LoginAttempt(identifier=identifier, ip_address=ip_address, successful=successful)
        db.session.add(attempt)
        db.session.commit()
