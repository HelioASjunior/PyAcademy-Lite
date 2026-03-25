"""PT-BR: Repositorio SQLite para autenticacao e dados do usuario.
EN: SQLite repository for authentication and user data.
"""

from __future__ import annotations

from typing import Any

from src.repositories.progress_repository import get_conn


def get_user_by_id(user_id: int) -> dict[str, Any] | None:
    with get_conn() as conn:
        row = conn.execute(
            """
            SELECT id, username, email, password_hash, profile_image, created_at, points, level, streak
            FROM users
            WHERE id = ?
            """,
            (user_id,),
        ).fetchone()
    return dict(row) if row else None


def get_user_by_username(username: str) -> dict[str, Any] | None:
    with get_conn() as conn:
        row = conn.execute(
            """
            SELECT id, username, email, password_hash, profile_image, created_at, points, level, streak
            FROM users
            WHERE username = ?
            """,
            (username,),
        ).fetchone()
    return dict(row) if row else None


def get_user_by_email(email: str) -> dict[str, Any] | None:
    with get_conn() as conn:
        row = conn.execute(
            """
            SELECT id, username, email, password_hash, profile_image, created_at, points, level, streak
            FROM users
            WHERE email = ?
            """,
            (email,),
        ).fetchone()
    return dict(row) if row else None


def get_user_by_login(identifier: str) -> dict[str, Any] | None:
    with get_conn() as conn:
        row = conn.execute(
            """
            SELECT id, username, email, password_hash, profile_image, created_at, points, level, streak
            FROM users
            WHERE username = ? OR email = ?
            LIMIT 1
            """,
            (identifier, identifier),
        ).fetchone()
    return dict(row) if row else None


def create_or_activate_user(
    username: str,
    email: str,
    password_hash: str,
    profile_image: str,
) -> tuple[dict[str, Any] | None, str | None]:
    existing_username = get_user_by_username(username)
    existing_email = get_user_by_email(email)

    if existing_email and existing_email["username"] != username:
        return None, "email_exists"

    with get_conn() as conn:
        if existing_username:
            if existing_username.get("password_hash"):
                return None, "username_exists"

            conn.execute(
                """
                UPDATE users
                SET email = ?, password_hash = ?, profile_image = ?, updated_at = CURRENT_TIMESTAMP
                WHERE username = ?
                """,
                (email, password_hash, profile_image, username),
            )
        else:
            conn.execute(
                """
                INSERT INTO users (username, email, password_hash, profile_image)
                VALUES (?, ?, ?, ?)
                """,
                (username, email, password_hash, profile_image),
            )

    return get_user_by_username(username), None


def update_profile_image(user_id: int, profile_image: str) -> dict[str, Any] | None:
    with get_conn() as conn:
        conn.execute(
            """
            UPDATE users
            SET profile_image = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (profile_image, user_id),
        )
    return get_user_by_id(user_id)