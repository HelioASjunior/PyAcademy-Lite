"""Definição das rotas HTTP e orquestração entre serviços e persistência."""
from __future__ import annotations

from typing import Any

from flask import Blueprint, jsonify, render_template, request
from flask_login import current_user, login_required

from src.config import DEFAULT_USERNAME, EXECUTION_TIMEOUT_SECONDS, MAX_CODE_LENGTH
from src.repositories.progress_repository import (
    get_daily_challenge,
    get_history,
    get_leaderboard,
    get_profile,
    get_ranking,
    save_execution,
    upsert_progress,
)
from src.services.code_execution_service import run_code
from src.services.course_service import (
    build_exercise_catalog,
    find_exercise_with_module,
    get_hint_payload,
    get_module_by_id,
    get_module_summaries,
    get_projects_catalog,
    normalize,
)
from src.services.exercise_bank_service import (
    extract_function_name,
    get_bank_batch_payload,
    get_bank_stats,
    load_bank_index,
    parse_last_output_literal,
)
from src.services.feedback_service import friendly_error, suggest_improvements

web = Blueprint("web", __name__)


def _resolve_username(raw: str | None) -> str:
    """Usa o nome fornecido, depois o usuário da sessão, depois o padrão."""
    if raw and raw.strip():
        return raw.strip()
    if current_user.is_authenticated:
        return current_user.username
    return DEFAULT_USERNAME


# ─── Páginas ─────────────────────────────────────────────────────────────────

@web.route("/")
@login_required
def index() -> str:
    return render_template("index.html")


# ─── API: usuário atual ───────────────────────────────────────────────────────

@web.route("/api/me")
@login_required
def api_me() -> Any:
    return jsonify({
        "username":     current_user.username,
        "display_name": current_user.display_name,
        "email":        current_user.email,
        "is_verified":  current_user.is_verified,
    })


# ─── API: módulos e projetos ──────────────────────────────────────────────────

@web.route("/api/modules")
def get_modules() -> Any:
    return jsonify(get_module_summaries())


@web.route("/api/module/<int:module_id>")
def get_module(module_id: int) -> Any:
    module = get_module_by_id(module_id)
    if not module:
        return jsonify({"error": "Modulo nao encontrado"}), 404
    return jsonify(module)


@web.route("/api/projects")
def get_projects() -> Any:
    return jsonify(get_projects_catalog())


@web.route("/api/exercises/catalog")
def get_exercise_catalog() -> Any:
    return jsonify(build_exercise_catalog())


@web.route("/api/exercise-bank/stats")
def get_exercise_bank_stats() -> Any:
    stats = get_bank_stats()
    if stats is None:
        return jsonify({"error": "Banco de exercicios ainda nao foi gerado."}), 404
    return jsonify(stats)


@web.route("/api/exercise-bank")
def get_exercise_bank() -> Any:
    batch = max(1, int(request.args.get("batch", 1)))
    payload = get_bank_batch_payload(batch)
    if payload is None:
        return jsonify({"error": "Lote nao encontrado", "batch": batch}), 404
    return jsonify(payload)


# ─── API: execução de código ──────────────────────────────────────────────────

@web.route("/api/execute", methods=["POST"])
def execute_code() -> Any:
    data       = request.get_json(silent=True) or {}
    username   = _resolve_username(data.get("username"))
    context    = data.get("context", "free")
    exercise_id = data.get("exercise_id")
    code       = (data.get("code") or "").rstrip()
    inputs     = data.get("inputs", [])

    if not code:
        return jsonify({"stdout": "", "stderr": "", "success": True})

    if len(code) > MAX_CODE_LENGTH:
        return jsonify({
            "stdout":  "",
            "stderr":  f"Código muito longo (máximo {MAX_CODE_LENGTH:,} caracteres).",
            "success": False,
        })

    result = run_code(code, mock_inputs=inputs, timeout=EXECUTION_TIMEOUT_SECONDS, restrict=True)
    save_execution(
        username=username, context=context, code=code,
        stdout=result["stdout"], stderr=result["stderr"],
        success=result["success"], exercise_id=exercise_id,
    )
    result["friendly_error"] = (
        friendly_error(result.get("stderr", "")) if not result["success"] else ""
    )
    return jsonify(result)


@web.route("/api/check_exercise", methods=["POST"])
def check_exercise() -> Any:
    data       = request.get_json(silent=True) or {}
    code       = (data.get("code")        or "").rstrip()
    exercise_id = (data.get("exercise_id") or "").strip()
    username   = _resolve_username(data.get("username"))

    if not code or not exercise_id:
        return jsonify({"error": "Parametros invalidos"}), 400

    exercise, module_id = find_exercise_with_module(exercise_id)
    if not exercise:
        return jsonify({"error": "Exercicio nao encontrado"}), 404

    if exercise.get("is_open"):
        result = run_code(code, timeout=EXECUTION_TIMEOUT_SECONDS)
        passed = result["success"] and bool(result["stdout"].strip())
        save_execution(username, "challenge", code, result["stdout"], result["stderr"], result["success"], exercise_id)
        progress_data = upsert_progress(
            username=username, exercise_id=exercise_id, module_id=module_id,
            passed=passed, attempts_delta=1, last_code=code,
            difficulty=exercise.get("difficulty", "medio"),
        )
        return jsonify({
            "all_passed":    passed,
            "message":       (
                "Código executado com sucesso! Desafio livre validado pela execução."
                if passed else
                "Seu código precisa gerar saída sem erros para validar este desafio."
            ),
            "stdout":        result["stdout"],
            "stderr":        result["stderr"],
            "friendly_error": friendly_error(result.get("stderr", "")) if not passed else "",
            "profile":       progress_data["profile"],
            "new_badges":    progress_data["new_badges"],
            "points_added":  progress_data["points_added"],
        })

    tests = exercise.get("tests", [])
    if not tests:
        return jsonify({"error": "Exercicio sem testes definidos"}), 400

    results: list[dict[str, Any]] = []
    all_passed = True

    for index, test in enumerate(tests, 1):
        append_code = test.get("append_code", "")
        full_code   = code + ("\n" + append_code if append_code else "")
        expected    = test.get("expected", "")

        result = run_code(full_code, mock_inputs=test.get("inputs", []), timeout=EXECUTION_TIMEOUT_SECONDS)
        save_execution(username, "exercise", full_code, result["stdout"], result["stderr"], result["success"], exercise_id)

        if not result["success"]:
            all_passed = False
            results.append({
                "test": index, "passed": False,
                "actual": result["stdout"], "expected": expected,
                "stderr": result["stderr"],
                "friendly_error": friendly_error(result["stderr"]),
            })
            continue

        actual  = normalize(result["stdout"])
        exp_n   = normalize(expected)
        passed  = actual == exp_n
        if not passed:
            all_passed = False

        results.append({
            "test": index, "passed": passed,
            "actual": result["stdout"], "expected": expected,
            "stderr": result["stderr"], "friendly_error": "",
        })

    progress_data = upsert_progress(
        username=username, exercise_id=exercise_id, module_id=module_id,
        passed=all_passed, attempts_delta=1, last_code=code,
        difficulty=exercise.get("difficulty", "medio"),
    )

    if all_passed:
        message = f"Parabéns! Todos os {len(tests)} teste(s) passaram."
    else:
        failed  = sum(1 for r in results if not r["passed"])
        message = f"{failed} de {len(tests)} teste(s) falharam. Revise seu código."

    return jsonify({
        "all_passed":  all_passed,
        "message":     message,
        "results":     results,
        "explanation": exercise.get("explanation", ""),
        "solution":    exercise.get("solution", "") if not all_passed else "",
        "profile":     progress_data["profile"],
        "new_badges":  progress_data["new_badges"],
        "points_added": progress_data["points_added"],
        "suggestions": suggest_improvements(code, results[0].get("stderr", "") if results else ""),
    })


@web.route("/api/check_bank_exercise", methods=["POST"])
def check_bank_exercise() -> Any:
    data       = request.get_json(silent=True) or {}
    code       = (data.get("code") or "").rstrip()
    uid        = (data.get("exercise_uid") or data.get("exercise_id") or "").strip()
    username   = _resolve_username(data.get("username"))

    if not code or not uid:
        return jsonify({"error": "Parametros invalidos"}), 400

    exercise = load_bank_index().get(uid)
    if not exercise:
        return jsonify({"error": "Desafio do banco nao encontrado"}), 404

    function_name = extract_function_name(exercise.get("function_signature", ""))
    if not function_name:
        return jsonify({"error": "Assinatura de funcao invalida no desafio."}), 400

    tests = exercise.get("test_cases", [])
    if not tests:
        return jsonify({"error": "Desafio sem casos de teste"}), 400

    results: list[dict[str, Any]] = []
    all_passed = True

    for index, test in enumerate(tests, 1):
        raw_input = test.get("input", [])
        args      = raw_input if isinstance(raw_input, list) else [raw_input]
        expected  = test.get("expected_output")

        append_code = f"\nprint(repr({function_name}(*{repr(args)})))"
        full_code   = code + append_code
        result      = run_code(full_code, timeout=EXECUTION_TIMEOUT_SECONDS, restrict=True)

        save_execution(username, "bank", full_code, result["stdout"], result["stderr"], result["success"], uid)

        if not result["success"]:
            all_passed = False
            results.append({
                "test": index, "passed": False,
                "actual": result["stdout"], "expected": repr(expected),
                "stderr": result["stderr"],
                "friendly_error": friendly_error(result["stderr"]),
            })
            continue

        actual_obj = parse_last_output_literal(result["stdout"])
        passed     = actual_obj == expected
        if not passed:
            all_passed = False

        results.append({
            "test": index, "passed": passed,
            "actual": repr(actual_obj), "expected": repr(expected),
            "stderr": result["stderr"], "friendly_error": "",
        })

    progress_data = upsert_progress(
        username=username, exercise_id=uid, module_id=None,
        passed=all_passed, attempts_delta=1, last_code=code,
        difficulty=exercise.get("difficulty", "intermediario"),
    )

    if all_passed:
        message = f"Excelente! Todos os {len(tests)} teste(s) passaram."
    else:
        failed  = sum(1 for r in results if not r["passed"])
        message = f"{failed} de {len(tests)} teste(s) falharam. Ajuste e tente novamente."

    return jsonify({
        "all_passed":   all_passed,
        "message":      message,
        "results":      results,
        "exercise_uid": uid,
        "profile":      progress_data["profile"],
        "new_badges":   progress_data["new_badges"],
        "points_added": progress_data["points_added"],
        "suggestions":  suggest_improvements(code),
    })


# ─── API: outros ──────────────────────────────────────────────────────────────

@web.route("/api/hint/<exercise_id>")
def get_hint(exercise_id: str) -> Any:
    payload = get_hint_payload(exercise_id, int(request.args.get("index", 0)))
    if payload is None:
        return jsonify({"error": "Exercicio nao encontrado"}), 404
    return jsonify(payload)


@web.route("/api/profile")
def api_profile() -> Any:
    username = _resolve_username(request.args.get("username"))
    return jsonify(get_profile(username))


@web.route("/api/history")
def api_history() -> Any:
    username = _resolve_username(request.args.get("username"))
    context  = request.args.get("context")
    limit    = int(request.args.get("limit", 25))
    return jsonify(get_history(username, limit=limit, context=context))


@web.route("/api/ranking")
def api_ranking() -> Any:
    limit = int(request.args.get("limit", 10))
    return jsonify(get_ranking(limit=limit))


@web.route("/api/leaderboard")
def api_leaderboard() -> Any:
    limit = int(request.args.get("limit", 50))
    return jsonify(get_leaderboard(limit=limit))


@web.route("/api/daily_challenge")
def api_daily_challenge() -> Any:
    return jsonify(get_daily_challenge())


@web.route("/api/feedback/analyze", methods=["POST"])
def api_feedback_analyze() -> Any:
    data   = request.get_json(silent=True) or {}
    code   = data.get("code",   "")
    stderr = data.get("stderr", "")
    return jsonify({
        "suggestions":   suggest_improvements(code, stderr),
        "common_errors": [
            "Indentação inconsistente em blocos if/for/while/def",
            "Variável usada antes de ser definida",
            "Esquecimento de parênteses no print()",
        ],
    })
