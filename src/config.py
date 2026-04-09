"""Configurações centralizadas de caminho, execução e variáveis de ambiente."""
from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

# Carrega .env se existir (ignorado em produção com variáveis já definidas no sistema)
load_dotenv(BASE_DIR / ".env")

TEMPLATES_DIR = BASE_DIR / "templates"
STATIC_DIR    = BASE_DIR / "static"
DATA_DIR      = BASE_DIR / "data"
EXERCISE_BANK_DIR  = DATA_DIR / "exercise_bank"
EXERCISE_BATCH_DIR = EXERCISE_BANK_DIR / "batches"
DB_PATH = Path(os.getenv("DB_PATH", str(BASE_DIR / "pythontrainer.db")))

# ─── Aplicação ───────────────────────────────────────────────────────────────
DEFAULT_USERNAME = "helio"
EXECUTION_TIMEOUT_SECONDS = 5
MAX_CODE_LENGTH = 20_000
HOST = "127.0.0.1"
PORT = 5000

# ─── Segurança ───────────────────────────────────────────────────────────────
# IMPORTANTE: defina SECRET_KEY no arquivo .env antes de usar em produção
SECRET_KEY = os.getenv(
    "SECRET_KEY",
    "dev-insecure-change-me-please-set-SECRET_KEY-in-env",
)

BASE_URL = os.getenv("BASE_URL", f"http://{HOST}:{PORT}")
