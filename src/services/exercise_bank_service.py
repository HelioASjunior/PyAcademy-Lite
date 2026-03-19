"""PT-BR: Servicos para leitura e avaliacao do banco de exercicios em lotes.
EN: Services for reading and evaluating the batched exercise bank.
"""

from __future__ import annotations

import ast
import json
from typing import Any

from src.config import EXERCISE_BANK_DIR, EXERCISE_BATCH_DIR

_BANK_INDEX: dict[str, dict[str, Any]] | None = None


def load_exercise_batch(batch: int) -> list[dict[str, Any]]:
    """PT-BR: Carrega um lote JSON numerado do banco expandido de exercicios.
    EN: Load a numbered JSON batch from the expanded exercise bank.
    """
    file_path = EXERCISE_BATCH_DIR / f"batch_{batch:03d}.json"
    if not file_path.exists():
        return []
    return json.loads(file_path.read_text(encoding="utf-8"))


def load_bank_index() -> dict[str, dict[str, Any]]:
    """PT-BR: Constroi e reutiliza um indice em memoria por UID de exercicio.
    EN: Build and reuse an in-memory index by exercise UID.
    """
    global _BANK_INDEX
    if _BANK_INDEX is not None:
        return _BANK_INDEX

    index: dict[str, dict[str, Any]] = {}
    for file_path in sorted(EXERCISE_BATCH_DIR.glob("batch_*.json")):
        chunk = json.loads(file_path.read_text(encoding="utf-8"))

        # PT-BR: Cada lote e incorporado ao indice para lookup rapido por UID.
        # EN: Each batch is merged into the index for fast UID-based lookup.
        for exercise in chunk:
            uid = str(exercise.get("uid", "")).strip()
            if uid:
                index[uid] = exercise

    _BANK_INDEX = index
    return index


def get_bank_stats() -> dict[str, Any] | None:
    """PT-BR: Le o arquivo de estatisticas do banco de exercicios, se existir.
    EN: Read the exercise bank statistics file, if it exists.
    """
    stats_path = EXERCISE_BANK_DIR / "stats.json"
    if not stats_path.exists():
        return None
    return json.loads(stats_path.read_text(encoding="utf-8"))


def get_bank_batch_payload(batch: int) -> dict[str, Any] | None:
    """PT-BR: Retorna a estrutura de resposta para um lote especifico do banco.
    EN: Return the response payload structure for a specific bank batch.
    """
    exercises = load_exercise_batch(batch)
    if not exercises:
        return None
    return {
        "batch": batch,
        "batch_size": len(exercises),
        "exercises": exercises,
    }


def extract_function_name(signature: str) -> str | None:
    """PT-BR: Extrai o nome de funcao de uma assinatura simples no formato def.
    EN: Extract the function name from a simple def-style signature.
    """
    sanitized_signature = (signature or "").strip()
    if not sanitized_signature.startswith("def ") or "(" not in sanitized_signature:
        return None
    return sanitized_signature[4:sanitized_signature.index("(")].strip() or None


def parse_last_output_literal(stdout: str) -> Any:
    """PT-BR: Converte a ultima linha da saida para literal Python quando possivel.
    EN: Convert the last output line into a Python literal when possible.
    """
    lines = [line.strip() for line in (stdout or "").splitlines() if line.strip()]
    if not lines:
        return None

    last_line = lines[-1]
    try:
        return ast.literal_eval(last_line)
    except Exception:
        return last_line
