"""PT-BR: Repositorio SQLite para progresso, historico e gamificacao.
EN: SQLite repository for progress, history, and gamification.
"""

from __future__ import annotations

import sqlite3
from datetime import date
from typing import Any

from src.config import DB_PATH


def get_conn() -> sqlite3.Connection:
    """PT-BR: Abre uma conexao SQLite configurada para retornar linhas nomeadas.
    EN: Open a SQLite connection configured to return named rows.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """PT-BR: Cria as tabelas necessarias e semeia o desafio diario.
    EN: Create required tables and seed the daily challenge.
    """
    with get_conn() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                points INTEGER NOT NULL DEFAULT 0,
                level INTEGER NOT NULL DEFAULT 1,
                streak INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS exercise_progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                exercise_id TEXT NOT NULL,
                module_id INTEGER,
                completed INTEGER NOT NULL DEFAULT 0,
                attempts INTEGER NOT NULL DEFAULT 0,
                last_code TEXT,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                completed_at TEXT,
                UNIQUE(username, exercise_id)
            );

            CREATE TABLE IF NOT EXISTS code_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                context TEXT NOT NULL,
                exercise_id TEXT,
                code TEXT NOT NULL,
                stdout TEXT,
                stderr TEXT,
                success INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS achievements (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                badge TEXT NOT NULL,
                description TEXT NOT NULL,
                earned_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(username, badge)
            );

            CREATE TABLE IF NOT EXISTS daily_challenges (
                challenge_date TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                exercise_id TEXT,
                points INTEGER NOT NULL DEFAULT 25
            );
            """
        )

    seed_daily_challenge()


def ensure_user(username: str) -> None:
    """PT-BR: Garante que o usuario exista antes de registrar progresso.
    EN: Ensure the user exists before storing progress.
    """
    with get_conn() as conn:
        conn.execute(
            """
            INSERT INTO users (username)
            VALUES (?)
            ON CONFLICT(username) DO NOTHING
            """,
            (username,),
        )


def get_profile(username: str) -> dict[str, Any]:
    """PT-BR: Retorna perfil consolidado com pontos, nivel, tentativas e badges.
    EN: Return a consolidated profile with points, level, attempts, and badges.
    """
    ensure_user(username)
    with get_conn() as conn:
        user = conn.execute(
            "SELECT username, points, level, streak FROM users WHERE username = ?",
            (username,),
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
            "SELECT badge, description, earned_at FROM achievements WHERE username = ? ORDER BY earned_at DESC",
            (username,),
        ).fetchall()

    return {
        "username": user["username"],
        "points": int(user["points"]),
        "level": int(user["level"]),
        "streak": int(user["streak"]),
        "completed_exercises": int(completed),
        "attempts": int(attempts),
        "badges": [dict(badge) for badge in badges],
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
    """PT-BR: Persiste o historico bruto de uma execucao de codigo.
    EN: Persist the raw history of a code execution.
    """
    ensure_user(username)
    with get_conn() as conn:
        conn.execute(
            """
            INSERT INTO code_history (username, context, exercise_id, code, stdout, stderr, success)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (username, context, exercise_id, code, stdout, stderr, 1 if success else 0),
        )


def get_history(username: str, limit: int = 25, context: str | None = None) -> list[dict[str, Any]]:
    """PT-BR: Lista o historico do usuario com filtro opcional por contexto.
    EN: List the user history with an optional context filter.
    """
    ensure_user(username)
    query = (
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

    return [dict(row) for row in rows]


def upsert_progress(
    username: str,
    exercise_id: str,
    module_id: int | None,
    passed: bool,
    attempts_delta: int,
    last_code: str,
    difficulty: str,
) -> dict[str, Any]:
    """PT-BR: Atualiza progresso, calcula pontos e retorna o perfil resultante.
    EN: Update progress, compute points, and return the resulting profile.
    """
    ensure_user(username)

    with get_conn() as conn:
        current = conn.execute(
            """
            SELECT completed, attempts
            FROM exercise_progress
            WHERE username = ? AND exercise_id = ?
            """,
            (username, exercise_id),
        ).fetchone()

        was_completed = bool(current["completed"]) if current else False

        conn.execute(
            """
            INSERT INTO exercise_progress
                (username, exercise_id, module_id, completed, attempts, last_code, completed_at)
            VALUES (?, ?, ?, ?, ?, ?, CASE WHEN ? THEN CURRENT_TIMESTAMP ELSE NULL END)
            ON CONFLICT(username, exercise_id)
            DO UPDATE SET
                module_id = excluded.module_id,
                completed = CASE WHEN excluded.completed = 1 THEN 1 ELSE exercise_progress.completed END,
                attempts = exercise_progress.attempts + excluded.attempts,
                last_code = excluded.last_code,
                updated_at = CURRENT_TIMESTAMP,
                completed_at = CASE
                    WHEN exercise_progress.completed = 0 AND excluded.completed = 1 THEN CURRENT_TIMESTAMP
                    ELSE exercise_progress.completed_at
                END
            """,
            (
                username,
                exercise_id,
                module_id,
                1 if passed else 0,
                max(1, attempts_delta),
                last_code,
                1 if passed else 0,
            ),
        )

        points_added = 0
        if passed and not was_completed:
            base = 20
            bonus_map = {"fácil": 5, "medio": 10, "médio": 10, "difícil": 20}
            points_added = base + bonus_map.get((difficulty or "").lower(), 0)
            conn.execute(
                "UPDATE users SET points = points + ?, updated_at = CURRENT_TIMESTAMP WHERE username = ?",
                (points_added, username),
            )

        points = conn.execute(
            "SELECT points FROM users WHERE username = ?",
            (username,),
        ).fetchone()["points"]

        level = max(1, 1 + int(points) // 120)
        conn.execute(
            "UPDATE users SET level = ?, updated_at = CURRENT_TIMESTAMP WHERE username = ?",
            (level, username),
        )

    badges = evaluate_badges(username)
    return {
        "points_added": points_added,
        "new_badges": badges,
        "profile": get_profile(username),
    }


def evaluate_badges(username: str) -> list[dict[str, Any]]:
    """PT-BR: Avalia conquistas liberadas pelo usuario e persiste apenas as novas.
    EN: Evaluate unlocked achievements for the user and persist only the new ones.
    """
    with get_conn() as conn:
        solved = conn.execute(
            "SELECT COUNT(*) AS c FROM exercise_progress WHERE username = ? AND completed = 1",
            (username,),
        ).fetchone()["c"]
        points = conn.execute(
            "SELECT points FROM users WHERE username = ?",
            (username,),
        ).fetchone()["points"]

    candidates: list[tuple[str, str, str]] = []
    if solved >= 1:
        candidates.append(("primeiro_passo", "Primeiro Passo", "Concluiu o primeiro exercício."))
    if solved >= 10:
        candidates.append(("dez_exercicios", "Ritmo Forte", "Concluiu 10 exercícios."))
    if points >= 100:
        candidates.append(("cem_pontos", "Centenário", "Atingiu 100 pontos."))

    inserted: list[dict[str, Any]] = []
    with get_conn() as conn:
        for badge, title, description in candidates:
            cur = conn.execute(
                """
                INSERT INTO achievements (username, badge, description)
                VALUES (?, ?, ?)
                ON CONFLICT(username, badge) DO NOTHING
                """,
                (username, badge, description),
            )
            if cur.rowcount:
                inserted.append({"badge": badge, "title": title, "description": description})

    return inserted


def get_ranking(limit: int = 10) -> list[dict[str, Any]]:
    """PT-BR: Retorna ranking ordenado por pontos e data de atualizacao.
    EN: Return a ranking ordered by points and update timestamp.
    """
    with get_conn() as conn:
        rows = conn.execute(
            """
            SELECT username, points, level
            FROM users
            ORDER BY points DESC, updated_at ASC
            LIMIT ?
            """,
            (max(1, min(limit, 50)),),
        ).fetchall()
    return [dict(row) for row in rows]


def seed_daily_challenge() -> None:
    """PT-BR: Garante que exista um desafio diario para a data corrente.
    EN: Ensure that a daily challenge exists for the current date.
    """
    challenge_date = date.today().isoformat()
    with get_conn() as conn:
        conn.execute(
            """
            INSERT INTO daily_challenges (challenge_date, title, description, exercise_id, points)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(challenge_date) DO NOTHING
            """,
            (
                challenge_date,
                "Loop + Condicional",
                "Crie um loop de 1 a 20 e imprima apenas os múltiplos de 3 com a palavra 'Boom'.",
                "ch_daily_loop_boom",
                25,
            ),
        )


def get_daily_challenge() -> dict[str, Any]:
    """PT-BR: Retorna o desafio diario do dia atual.
    EN: Return the daily challenge for the current day.
    """
    challenge_date = date.today().isoformat()
    with get_conn() as conn:
        row = conn.execute(
            """
            SELECT challenge_date, title, description, exercise_id, points
            FROM daily_challenges
            WHERE challenge_date = ?
            """,
            (challenge_date,),
        ).fetchone()
    return dict(row) if row else {}
