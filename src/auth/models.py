"""Flask-Login user model backed by the accounts table."""
from __future__ import annotations

from flask_login import UserMixin


class AuthUser(UserMixin):
    """Represents an authenticated user session."""

    def __init__(self, row: dict) -> None:
        self.id = str(row["id"])
        self.username: str = row["username"]
        self.email: str = row["email"]
        self.display_name: str = row["display_name"]
        self.is_verified: bool = bool(row["is_verified"])
        self._is_active: bool = bool(row.get("is_active", 1))

    @property
    def is_active(self) -> bool:  # type: ignore[override]
        return self._is_active
