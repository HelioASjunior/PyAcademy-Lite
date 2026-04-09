"""Repositório SQLite para progresso, gamificação e autenticação."""
from __future__ import annotations

import secrets
import sqlite3
from datetime import date, datetime, timedelta, timezone
from typing import Any

from src.config import DB_PATH


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


def init_db() -> None:
    """Cria todas as tabelas e índices necessários."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with get_conn() as conn:
        conn.executescript(
            """
            -- ── Tabelas de progresso (existentes) ──────────────────────────
            CREATE TABLE IF NOT EXISTS users (
                username   TEXT PRIMARY KEY,
                points     INTEGER NOT NULL DEFAULT 0,
                level      INTEGER NOT NULL DEFAULT 1,
                streak     INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS exercise_progress (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                username    TEXT NOT NULL,
                exercise_id TEXT NOT NULL,
                module_id   INTEGER,
                completed   INTEGER NOT NULL DEFAULT 0,
                attempts    INTEGER NOT NULL DEFAULT 0,
                last_code   TEXT,
                updated_at  TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                completed_at TEXT,
                UNIQUE(username, exercise_id)
            );

            CREATE TABLE IF NOT EXISTS code_history (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                username    TEXT NOT NULL,
                context     TEXT NOT NULL,
                exercise_id TEXT,
                code        TEXT NOT NULL,
                stdout      TEXT,
                stderr      TEXT,
                success     INTEGER NOT NULL DEFAULT 0,
                created_at  TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS achievements (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                username    TEXT NOT NULL,
                badge       TEXT NOT NULL,
                description TEXT NOT NULL,
                earned_at   TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(username, badge)
            );

            CREATE TABLE IF NOT EXISTS daily_challenges (
                challenge_date TEXT PRIMARY KEY,
                title          TEXT NOT NULL,
                description    TEXT NOT NULL,
                exercise_id    TEXT,
                points         INTEGER NOT NULL DEFAULT 25
            );

            -- ── Tabelas de autenticação ──────────────────────────────────────
            CREATE TABLE IF NOT EXISTS accounts (
                id             INTEGER PRIMARY KEY AUTOINCREMENT,
                username       TEXT    NOT NULL UNIQUE,
                email          TEXT    NOT NULL UNIQUE,
                password_hash  TEXT    NOT NULL,
                display_name   TEXT    NOT NULL,
                is_verified    INTEGER NOT NULL DEFAULT 0,
                is_active      INTEGER NOT NULL DEFAULT 1,
                login_attempts INTEGER NOT NULL DEFAULT 0,
                locked_until   TEXT,
                created_at     TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at     TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS email_tokens (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                account_id  INTEGER NOT NULL REFERENCES accounts(id) ON DELETE CASCADE,
                token       TEXT    NOT NULL UNIQUE,
                token_type  TEXT    NOT NULL,
                expires_at  TEXT    NOT NULL,
                used        INTEGER NOT NULL DEFAULT 0,
                created_at  TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

            -- ── Índices ──────────────────────────────────────────────────────
            CREATE INDEX IF NOT EXISTS idx_accounts_email
                ON accounts(email);
            CREATE INDEX IF NOT EXISTS idx_email_tokens_token
                ON email_tokens(token);
            CREATE INDEX IF NOT EXISTS idx_users_points
                ON users(points DESC);
            """
        )

    seed_daily_challenge()


# ─── Usuários de progresso ────────────────────────────────────────────────────

def ensure_user(username: str) -> None:
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO users (username) VALUES (?) ON CONFLICT(username) DO NOTHING",
            (username,),
        )


def get_profile(username: str) -> dict[str, Any]:
    ensure_user(username)
    with get_conn() as conn:
        user = conn.execute(
            "SELECT username, points, level, streak FROM users WHERE username = ?",
            (username,),
        ).fetchone()

        account = conn.execute(
            "SELECT display_name FROM accounts WHERE username = ?", (username,)
        ).fetchone()

        completed = conn.execute(
            "SELECT COUNT(*) AS c FROM exercise_progress WHERE username = ? AND completed = 1",
            (username,),
        ).fetchone()["c"]

        attempts = conn.execute(
            "SELECT COALESCE(SUM(attempts), 0) AS c FROM exercise_progress WHERE username = ?",
            (username,),
        ).fetchone()["c"]

        badges = conn.execute(
            "SELECT badge, description, earned_at FROM achievements "
            "WHERE username = ? ORDER BY earned_at DESC",
            (username,),
        ).fetchall()

    return {
        "username":            user["username"],
        "display_name":        account["display_name"] if account else user["username"],
        "points":              int(user["points"]),
        "level":               int(user["level"]),
        "streak":              int(user["streak"]),
        "completed_exercises": int(completed),
        "attempts":            int(attempts),
        "badges":              [dict(b) for b in badges],
    }


def save_execution(
    username: str,
    context: str,
    code: str,
    stdout: str,
    stderr: str,
    success: bool,
    exercise_id: str | None = None,
) -> None:
    ensure_user(username)
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO code_history (username, context, exercise_id, code, stdout, stderr, success) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (username, context, exercise_id, code, stdout, stderr, 1 if success else 0),
        )


def get_history(
    username: str, limit: int = 25, context: str | None = None
) -> list[dict[str, Any]]:
    ensure_user(username)
    query  = (
        "SELECT id, context, exercise_id, code, stdout, stderr, success, created_at "
        "FROM code_history WHERE username = ? "
    )
    params: list[object] = [username]

    if context:
        query += "AND context = ? "
        params.append(context)

    query += "ORDER BY id DESC LIMIT ?"
    params.append(max(1, min(limit, 100)))

    with get_conn() as conn:
        rows = conn.execute(query, params).fetchall()
    return [dict(r) for r in rows]


def upsert_progress(
    username: str,
    exercise_id: str,
    module_id: int | None,
    passed: bool,
    attempts_delta: int,
    last_code: str,
    difficulty: str,
) -> dict[str, Any]:
    ensure_user(username)

    with get_conn() as conn:
        current = conn.execute(
            "SELECT completed, attempts FROM exercise_progress "
            "WHERE username = ? AND exercise_id = ?",
            (username, exercise_id),
        ).fetchone()

        was_completed = bool(current["completed"]) if current else False

        conn.execute(
            """
            INSERT INTO exercise_progress
                (username, exercise_id, module_id, completed, attempts, last_code, completed_at)
            VALUES (?, ?, ?, ?, ?, ?, CASE WHEN ? THEN CURRENT_TIMESTAMP ELSE NULL END)
            ON CONFLICT(username, exercise_id) DO UPDATE SET
                module_id    = excluded.module_id,
                completed    = CASE WHEN excluded.completed = 1 THEN 1 ELSE exercise_progress.completed END,
                attempts     = exercise_progress.attempts + excluded.attempts,
                last_code    = excluded.last_code,
                updated_at   = CURRENT_TIMESTAMP,
                completed_at = CASE
                    WHEN exercise_progress.completed = 0 AND excluded.completed = 1 THEN CURRENT_TIMESTAMP
                    ELSE exercise_progress.completed_at
                END
            """,
            (
                username, exercise_id, module_id,
                1 if passed else 0,
                max(1, attempts_delta),
                last_code,
                1 if passed else 0,
            ),
        )

        points_added = 0
        if passed and not was_completed:
            base      = 20
            bonus_map = {"fácil": 5, "medio": 10, "médio": 10, "difícil": 20}
            points_added = base + bonus_map.get((difficulty or "").lower(), 0)
            conn.execute(
                "UPDATE users SET points = points + ?, updated_at = CURRENT_TIMESTAMP WHERE username = ?",
                (points_added, username),
            )

        points = conn.execute(
            "SELECT points FROM users WHERE username = ?", (username,)
        ).fetchone()["points"]

        level = max(1, 1 + int(points) // 120)
        conn.execute(
            "UPDATE users SET level = ?, updated_at = CURRENT_TIMESTAMP WHERE username = ?",
            (level, username),
        )

    badges = evaluate_badges(username)
    return {
        "points_added": points_added,
        "new_badges":   badges,
        "profile":      get_profile(username),
    }


def evaluate_badges(username: str) -> list[dict[str, Any]]:
    with get_conn() as conn:
        solved = conn.execute(
            "SELECT COUNT(*) AS c FROM exercise_progress WHERE username = ? AND completed = 1",
            (username,),
        ).fetchone()["c"]
        points = conn.execute(
            "SELECT points FROM users WHERE username = ?", (username,)
        ).fetchone()["points"]

    candidates: list[tuple[str, str, str]] = []
    if solved >= 1:
        candidates.append(("primeiro_passo",       "Primeiro Passo",  "Concluiu o primeiro exercício."))
    if solved >= 5:
        candidates.append(("cinco_exercicios",     "Em Ritmo",        "Concluiu 5 exercícios."))
    if solved >= 10:
        candidates.append(("dez_exercicios",       "Ritmo Forte",     "Concluiu 10 exercícios."))
    if solved >= 25:
        candidates.append(("vinte_cinco_exercicios","Determinado",     "Concluiu 25 exercícios."))
    if solved >= 50:
        candidates.append(("cinquenta_exercicios", "Persistente",     "Concluiu 50 exercícios."))
    if solved >= 100:
        candidates.append(("cem_exercicios",       "Centurião",       "Concluiu 100 exercícios."))
    if points >= 100:
        candidates.append(("cem_pontos",           "Centenário",      "Atingiu 100 pontos."))
    if points >= 250:
        candidates.append(("duzentos_pontos",      "Escalador",       "Atingiu 250 pontos."))
    if points >= 500:
        candidates.append(("quinhentos_pontos",    "Elite",           "Atingiu 500 pontos."))
    if points >= 1000:
        candidates.append(("mil_pontos",           "Mestre Python",   "Atingiu 1000 pontos."))

    inserted: list[dict[str, Any]] = []
    with get_conn() as conn:
        for badge, title, description in candidates:
            cur = conn.execute(
                "INSERT INTO achievements (username, badge, description) VALUES (?, ?, ?) "
                "ON CONFLICT(username, badge) DO NOTHING",
                (username, badge, description),
            )
            if cur.rowcount:
                inserted.append({"badge": badge, "title": title, "description": description})
    return inserted


def get_ranking(limit: int = 10) -> list[dict[str, Any]]:
    """Retorna ranking apenas de usuários com conta verificada."""
    with get_conn() as conn:
        rows = conn.execute(
            """
            SELECT u.username, u.points, u.level
            FROM users u
            INNER JOIN accounts a ON a.username = u.username
            WHERE a.is_verified = 1 AND a.is_active = 1
            ORDER BY u.points DESC, u.updated_at ASC
            LIMIT ?
            """,
            (max(1, min(limit, 50)),),
        ).fetchall()
    return [dict(r) for r in rows]


def get_leaderboard(limit: int = 50) -> list[dict[str, Any]]:
    """Retorna leaderboard enriquecido com display_name, badges e exercícios concluídos."""
    with get_conn() as conn:
        rows = conn.execute(
            """
            SELECT
                u.username,
                COALESCE(a.display_name, u.username) AS display_name,
                u.points,
                u.level,
                (
                    SELECT COUNT(*) FROM exercise_progress ep
                    WHERE ep.username = u.username AND ep.completed = 1
                ) AS completed_exercises
            FROM users u
            INNER JOIN accounts a ON a.username = u.username
            WHERE a.is_verified = 1 AND a.is_active = 1
            ORDER BY u.points DESC, u.updated_at ASC
            LIMIT ?
            """,
            (max(1, min(limit, 100)),),
        ).fetchall()

        result = []
        for row in rows:
            badges = conn.execute(
                "SELECT badge, description, earned_at FROM achievements "
                "WHERE username = ? ORDER BY earned_at ASC",
                (row["username"],),
            ).fetchall()
            entry = dict(row)
            entry["badges"] = [dict(b) for b in badges]
            result.append(entry)

    return result


def seed_daily_challenge() -> None:
    challenge_date = date.today().isoformat()
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO daily_challenges (challenge_date, title, description, exercise_id, points) "
            "VALUES (?, ?, ?, ?, ?) ON CONFLICT(challenge_date) DO NOTHING",
            (
                challenge_date,
                "Loop + Condicional",
                "Crie um loop de 1 a 20 e imprima apenas os múltiplos de 3 com a palavra 'Boom'.",
                "ch_daily_loop_boom",
                25,
            ),
        )


def get_daily_challenge() -> dict[str, Any]:
    challenge_date = date.today().isoformat()
    with get_conn() as conn:
        row = conn.execute(
            "SELECT challenge_date, title, description, exercise_id, points "
            "FROM daily_challenges WHERE challenge_date = ?",
            (challenge_date,),
        ).fetchone()
    return dict(row) if row else {}


# ─── Contas / Autenticação ────────────────────────────────────────────────────

def create_account(
    username: str, email: str, password_hash: str, display_name: str
) -> int:
    """Cria uma nova conta e retorna o ID gerado."""
    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO accounts (username, email, password_hash, display_name) "
            "VALUES (?, ?, ?, ?)",
            (username, email.lower(), password_hash, display_name),
        )
        return cur.lastrowid  # type: ignore[return-value]


def get_account_by_id(account_id: int) -> dict[str, Any] | None:
    with get_conn() as conn:
        row = conn.execute(
            "SELECT * FROM accounts WHERE id = ?", (account_id,)
        ).fetchone()
    return dict(row) if row else None


def get_account_by_email(email: str) -> dict[str, Any] | None:
    with get_conn() as conn:
        row = conn.execute(
            "SELECT * FROM accounts WHERE email = ?", (email.lower(),)
        ).fetchone()
    return dict(row) if row else None


def get_account_by_username(username: str) -> dict[str, Any] | None:
    with get_conn() as conn:
        row = conn.execute(
            "SELECT * FROM accounts WHERE username = ?", (username,)
        ).fetchone()
    return dict(row) if row else None


def verify_account(account_id: int) -> None:
    with get_conn() as conn:
        conn.execute(
            "UPDATE accounts SET is_verified = 1, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
            (account_id,),
        )


def update_password(account_id: int, new_hash: str) -> None:
    with get_conn() as conn:
        conn.execute(
            "UPDATE accounts SET password_hash = ?, login_attempts = 0, "
            "locked_until = NULL, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
            (new_hash, account_id),
        )


def record_login_attempt(account_id: int, success: bool) -> None:
    """Atualiza contador de tentativas e aplica bloqueio após 5 falhas."""
    with get_conn() as conn:
        if success:
            conn.execute(
                "UPDATE accounts SET login_attempts = 0, locked_until = NULL, "
                "updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                (account_id,),
            )
        else:
            conn.execute(
                "UPDATE accounts SET login_attempts = login_attempts + 1, "
                "updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                (account_id,),
            )
            row = conn.execute(
                "SELECT login_attempts FROM accounts WHERE id = ?", (account_id,)
            ).fetchone()
            if row and row["login_attempts"] >= 5:
                locked = (
                    datetime.now(timezone.utc) + timedelta(minutes=15)
                ).isoformat()
                conn.execute(
                    "UPDATE accounts SET locked_until = ? WHERE id = ?",
                    (locked, account_id),
                )


# ─── Tokens de e-mail ─────────────────────────────────────────────────────────

def create_email_token(
    account_id: int, token_type: str, hours: int = 24
) -> str:
    """Gera um token seguro, invalida tokens anteriores do mesmo tipo e persiste."""
    token      = secrets.token_urlsafe(48)
    expires_at = (
        datetime.now(timezone.utc) + timedelta(hours=hours)
    ).isoformat()

    with get_conn() as conn:
        # Invalida tokens anteriores do mesmo tipo para a mesma conta
        conn.execute(
            "UPDATE email_tokens SET used = 1 "
            "WHERE account_id = ? AND token_type = ? AND used = 0",
            (account_id, token_type),
        )
        conn.execute(
            "INSERT INTO email_tokens (account_id, token, token_type, expires_at) "
            "VALUES (?, ?, ?, ?)",
            (account_id, token, token_type, expires_at),
        )
    return token


def _token_row_valid(row: sqlite3.Row) -> bool:
    """Verifica se o token não está usado e não expirou."""
    if row["used"]:
        return False
    try:
        exp = datetime.fromisoformat(row["expires_at"])
        if exp.tzinfo is None:
            exp = exp.replace(tzinfo=timezone.utc)
        return datetime.now(timezone.utc) <= exp
    except Exception:
        return False


def peek_email_token(token: str, token_type: str) -> dict[str, Any] | None:
    """Valida o token sem consumi-lo. Retorna dados da conta ou None."""
    with get_conn() as conn:
        row = conn.execute(
            "SELECT et.id, et.account_id, et.expires_at, et.used "
            "FROM email_tokens et WHERE et.token = ? AND et.token_type = ?",
            (token, token_type),
        ).fetchone()

        if not row or not _token_row_valid(row):
            return None

        account = conn.execute(
            "SELECT * FROM accounts WHERE id = ?", (row["account_id"],)
        ).fetchone()
    return dict(account) if account else None


def consume_email_token(token: str, token_type: str) -> dict[str, Any] | None:
    """Valida e consome o token (marca como usado). Retorna dados da conta ou None."""
    with get_conn() as conn:
        row = conn.execute(
            "SELECT et.id, et.account_id, et.expires_at, et.used "
            "FROM email_tokens et WHERE et.token = ? AND et.token_type = ?",
            (token, token_type),
        ).fetchone()

        if not row or not _token_row_valid(row):
            return None

        conn.execute(
            "UPDATE email_tokens SET used = 1 WHERE id = ?", (row["id"],)
        )
        account = conn.execute(
            "SELECT * FROM accounts WHERE id = ?", (row["account_id"],)
        ).fetchone()
    return dict(account) if account else None
