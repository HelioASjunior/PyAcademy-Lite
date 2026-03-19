"""PT-BR: Servicos de leitura e consulta do catalogo de modulos e exercicios.
EN: Services for reading and querying the course and exercise catalog.
"""

from __future__ import annotations

from typing import Any

from course_data import MODULES, PROJECTS


def normalize(text: str) -> str:
    """PT-BR: Normaliza saidas de texto para comparacao deterministica.
    EN: Normalize text output for deterministic comparison.
    """
    return text.replace("\r\n", "\n").replace("\r", "\n").strip()


def find_exercise_with_module(exercise_id: str) -> tuple[dict[str, Any] | None, int | None]:
    """PT-BR: Localiza um exercicio ou desafio e retorna tambem o modulo pai.
    EN: Find an exercise or challenge and also return its parent module.
    """
    for module in MODULES:
        for exercise in module.get("exercises", []):
            if exercise["id"] == exercise_id:
                return exercise, module["id"]
        for challenge in module.get("challenges", []):
            if challenge["id"] == exercise_id:
                return challenge, module["id"]
    return None, None


def get_module_summaries() -> list[dict[str, Any]]:
    """PT-BR: Retorna a visao resumida dos modulos exibida na navegacao.
    EN: Return the summarized module view displayed in navigation.
    """
    summaries: list[dict[str, Any]] = []
    for module in MODULES:
        summaries.append(
            {
                "id": module["id"],
                "slug": module["slug"],
                "title": module["title"],
                "icon": module["icon"],
                "description": module["description"],
                "num_exercises": len(module.get("exercises", [])),
                "num_challenges": len(module.get("challenges", [])),
            }
        )
    return summaries


def get_module_by_id(module_id: int) -> dict[str, Any] | None:
    """PT-BR: Busca um modulo pelo identificador numerico.
    EN: Look up a module by its numeric identifier.
    """
    return next((module for module in MODULES if module["id"] == module_id), None)


def get_projects_catalog() -> list[dict[str, Any]]:
    """PT-BR: Expõe a lista de projetos praticos sem transformacao adicional.
    EN: Expose the practical projects list without extra transformation.
    """
    return PROJECTS


def build_exercise_catalog() -> list[dict[str, Any]]:
    """PT-BR: Consolida exercicios e desafios em um catalogo plano para o frontend.
    EN: Flatten exercises and challenges into a single catalog for the frontend.
    """
    catalog: list[dict[str, Any]] = []
    for module in MODULES:
        theme = module["title"]
        for exercise in module.get("exercises", []):
            catalog.append(
                {
                    "id": exercise["id"],
                    "title": exercise["title"],
                    "difficulty": exercise.get("difficulty", "medio"),
                    "theme": theme,
                    "module_id": module["id"],
                    "module_slug": module["slug"],
                    "multiple_solutions": True,
                    "type": "exercise",
                }
            )
        for challenge in module.get("challenges", []):
            catalog.append(
                {
                    "id": challenge["id"],
                    "title": challenge["title"],
                    "difficulty": challenge.get("difficulty", "medio"),
                    "theme": theme,
                    "module_id": module["id"],
                    "module_slug": module["slug"],
                    "multiple_solutions": True,
                    "type": "challenge",
                }
            )
    return catalog


def get_hint_payload(exercise_id: str, index: int) -> dict[str, Any] | None:
    """PT-BR: Monta a resposta de dicas progressivas para um exercicio.
    EN: Build the progressive hint response for an exercise.
    """
    exercise, _ = find_exercise_with_module(exercise_id)
    if not exercise:
        return None

    hints = exercise.get("hints", [])
    if not hints:
        return {
            "hint": "Sem dicas disponiveis para este exercicio.",
            "index": 0,
            "total": 0,
            "has_more": False,
        }

    hint_index = max(0, min(index, len(hints) - 1))
    return {
        "hint": hints[hint_index],
        "index": hint_index,
        "total": len(hints),
        "has_more": hint_index < len(hints) - 1,
    }
