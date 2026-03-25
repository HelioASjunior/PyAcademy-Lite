from __future__ import annotations

from datetime import UTC, datetime

from src.extensions import db
from src.models.login_attempt import LoginAttempt
from src.models.user import User


class AccountService:
    @staticmethod
    def delete_user_account(user: User) -> None:
        marker = int(datetime.now(UTC).timestamp())
        masked_identifier = f"deleted-user-{user.id}-{marker}"

        LoginAttempt.query.filter(LoginAttempt.identifier.in_([user.email, user.username])).update(
            {"identifier": masked_identifier},
            synchronize_session=False,
        )

        db.session.delete(user)
        db.session.commit()
