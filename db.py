"""PT-BR: Camada de compatibilidade para imports antigos do repositorio SQLite.
EN: Compatibility layer for legacy imports of the SQLite repository.
"""

from src.repositories.progress_repository import (
    ensure_user,
    evaluate_badges,
    get_conn,
    get_daily_challenge,
    get_history,
    get_profile,
    get_ranking,
    init_db,
    save_execution,
    seed_daily_challenge,
    upsert_progress,
)

__all__ = [
    "ensure_user",
    "evaluate_badges",
    "get_conn",
    "get_daily_challenge",
    "get_history",
    "get_profile",
    "get_ranking",
    "init_db",
    "save_execution",
    "seed_daily_challenge",
    "upsert_progress",
]
