"""PT-BR: Configuracoes centralizadas de caminho e execucao da aplicacao.
EN: Centralized application path and runtime settings.
"""

from __future__ import annotations

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"
DATA_DIR = BASE_DIR / "data"
EXERCISE_BANK_DIR = DATA_DIR / "exercise_bank"
EXERCISE_BATCH_DIR = EXERCISE_BANK_DIR / "batches"
DB_PATH = BASE_DIR / "pythontrainer.db"

DEFAULT_USERNAME = "helio"
EXECUTION_TIMEOUT_SECONDS = 5
MAX_CODE_LENGTH = 20_000
HOST = "127.0.0.1"
PORT = 5000
