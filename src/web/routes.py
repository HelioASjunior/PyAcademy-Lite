"""PT-BR: Definicao das rotas HTTP e orquestracao entre servicos e persistencia.
EN: HTTP route definitions and orchestration between services and persistence.
"""

from __future__ import annotations

from functools import wraps
from typing import Any

from flask import Blueprint, jsonify, redirect, render_template, request, session, url_for
from flask_login import current_user, login_user, logout_user

from src.config import EXECUTION_TIMEOUT_SECONDS, MAX_CODE_LENGTH
from src.models.user import User
from src.repositories.auth_repository import get_user_by_id
from src.repositories.progress_repository import (
    get_daily_challenge,
    get_history,
    get_profile,
    get_ranking,
    save_execution,
    upsert_progress,
)
from src.services.auth_service import (
    authenticate_user,
    build_profile_image_url,
    register_user,
    replace_profile_image,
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


def _sync_flask_login_from_user_id(user_id: int | None) -> None:
    if not user_id:
        return
    if current_user.is_authenticated and int(getattr(current_user, "id", 0)) == int(user_id):
        return
    user_model = User.query.get(int(user_id))
    if user_model is not None:
        login_user(user_model, remember=False)


def _sync_legacy_session_from_flask_login() -> int | None:
    if not current_user.is_authenticated:
        return None
    user_id = int(current_user.id)
    if session.get("user_id") != user_id:
        session["user_id"] = user_id
    return user_id


def _current_auth_user() -> dict[str, Any] | None:
    user_id = session.get("user_id") or _sync_legacy_session_from_flask_login()
    if not user_id:
        return None
    return get_user_by_id(int(user_id))


def _login_required(view_func):
    @wraps(view_func)
    def wrapper(*args, **kwargs):
        user = _current_auth_user()
        if not user:
            return jsonify({"error": "Autenticacao necessaria."}), 401
        return view_func(user, *args, **kwargs)

    return wrapper


def _build_profile_payload(user: dict[str, Any]) -> dict[str, Any]:
    profile = get_profile(user["username"])
    profile["email"] = user.get("email") or ""
    profile["profile_image"] = user.get("profile_image")
    profile["profile_image_url"] = build_profile_image_url(user.get("profile_image"))
    profile["is_authenticated"] = True
    return profile


def _auth_error_message(error_code: str) -> str:
    messages = {
        "username_required": "Informe um username valido.",
        "email_invalid": "Informe um email valido.",
        "password_too_short": "A senha deve ter pelo menos 6 caracteres.",
        "profile_image_required": "Envie uma imagem de perfil.",
        "username_exists": "Esse nome de usuario ja esta em uso.",
        "email_exists": "Esse email ja esta cadastrado.",
        "invalid_image": "Envie apenas arquivos de imagem validos.",
        "empty_image": "A imagem enviada esta vazia.",
    }
    return messages.get(error_code, "Nao foi possivel concluir a operacao.")


@web.route("/")
def index() -> str:
    """PT-BR: Renderiza a interface principal do PythonTrainer.
    EN: Render the main PythonTrainer interface.
    """
    return render_template("index.html")


@web.route("/api/auth/session")
def api_auth_session() -> Any:
    user = _current_auth_user()
    if not user:
        return jsonify({"authenticated": False})
    return jsonify({"authenticated": True, "user": _build_profile_payload(user)})


@web.route("/api/auth/register", methods=["POST"])
def api_auth_register() -> Any:
    try:
        user, error = register_user(
            username=request.form.get("username", ""),
            email=request.form.get("email", ""),
            password=request.form.get("password", ""),
            image_file=request.files.get("profile_image"),
        )
    except ValueError as exc:
        return jsonify({"error": _auth_error_message(str(exc))}), 400

    if error or not user:
        return jsonify({"error": _auth_error_message(error or "")}), 400

    session.clear()
    session["user_id"] = user["id"]
    _sync_flask_login_from_user_id(user["id"])
    return jsonify({"message": "Cadastro realizado com sucesso.", "user": _build_profile_payload(user)}), 201


@web.route("/api/auth/login", methods=["POST"])
def api_auth_login() -> Any:
    data = request.get_json(silent=True) or {}
    user = authenticate_user(data.get("identifier", ""), data.get("password", ""))
    if not user:
        return jsonify({"error": "Login invalido. Use email ou username com a senha correta."}), 401

    session.clear()
    session["user_id"] = user["id"]
    _sync_flask_login_from_user_id(user["id"])
    return jsonify({"message": "Login realizado com sucesso.", "user": _build_profile_payload(user)})


@web.route("/api/auth/logout", methods=["GET", "POST"])
def api_auth_logout() -> Any:
    if current_user.is_authenticated:
        logout_user()
    session.clear()

    if request.method == "GET":
        next_url = request.args.get("next", "").strip()
        if next_url.startswith("/") and not next_url.startswith("//"):
            return redirect(next_url)
        return redirect(url_for("auth.login"))

    return jsonify({"message": "Sessao encerrada com sucesso."})


@web.route("/api/modules")
def get_modules() -> Any:
    """PT-BR: Retorna o resumo dos modulos do curso.
    EN: Return the summary of course modules.
    """
    return jsonify(get_module_summaries())


@web.route("/api/module/<int:module_id>")
def get_module(module_id: int) -> Any:
    """PT-BR: Retorna o conteudo completo de um modulo especifico.
    EN: Return the full content of a specific module.
    """
    module = get_module_by_id(module_id)
    if not module:
        return jsonify({"error": "Modulo nao encontrado"}), 404
    return jsonify(module)


@web.route("/api/projects")
def get_projects() -> Any:
    """PT-BR: Retorna o catalogo de projetos praticos.
    EN: Return the practical projects catalog.
    """
    return jsonify(get_projects_catalog())


@web.route("/api/exercises/catalog")
def get_exercise_catalog() -> Any:
    """PT-BR: Retorna um catalogo plano com exercicios e desafios.
    EN: Return a flat catalog containing exercises and challenges.
    """
    return jsonify(build_exercise_catalog())


@web.route("/api/exercise-bank/stats")
def get_exercise_bank_stats() -> Any:
    """PT-BR: Retorna as estatisticas do banco expandido de exercicios.
    EN: Return statistics for the expanded exercise bank.
    """
    stats = get_bank_stats()
    if stats is None:
        return jsonify({"error": "Banco de exercicios ainda nao foi gerado."}), 404
    return jsonify(stats)


@web.route("/api/exercise-bank")
def get_exercise_bank() -> Any:
    """PT-BR: Retorna um lote do banco de exercicios conforme o parametro batch.
    EN: Return an exercise bank batch based on the batch query parameter.
    """
    batch = int(request.args.get("batch", 1))
    if batch < 1:
        batch = 1

    payload = get_bank_batch_payload(batch)
    if payload is None:
        return jsonify({"error": "Lote nao encontrado", "batch": batch}), 404
    return jsonify(payload)


@web.route("/api/execute", methods=["POST"])
@_login_required
def execute_code(user: dict[str, Any]) -> Any:
    """PT-BR: Executa codigo livre no sandbox e registra a tentativa do usuario.
    EN: Execute free-form code in the sandbox and record the user attempt.
    """
    data = request.get_json(silent=True) or {}
    context = data.get("context", "free")
    exercise_id = data.get("exercise_id")
    code = (data.get("code") or "").rstrip()
    inputs = data.get("inputs", [])

    if not code:
        return jsonify({"stdout": "", "stderr": "", "success": True})

    if len(code) > MAX_CODE_LENGTH:
        return jsonify(
            {
                "stdout": "",
                "stderr": f"Codigo muito longo (maximo {MAX_CODE_LENGTH:,} caracteres).".replace(",", "."),
                "success": False,
            }
        )

    result = run_code(code, mock_inputs=inputs, timeout=EXECUTION_TIMEOUT_SECONDS, restrict=True)
    save_execution(
        username=user["username"],
        context=context,
        code=code,
        stdout=result["stdout"],
        stderr=result["stderr"],
        success=result["success"],
        exercise_id=exercise_id,
    )
    result["friendly_error"] = friendly_error(result.get("stderr", "")) if not result["success"] else ""
    return jsonify(result)


@web.route("/api/check_exercise", methods=["POST"])
@_login_required
def check_exercise(user: dict[str, Any]) -> Any:
    """PT-BR: Valida exercicios do curso com testes definidos ou desafio aberto.
    EN: Validate course exercises with defined tests or as open-ended challenges.
    """
    data = request.get_json(silent=True) or {}
    code = (data.get("code") or "").rstrip()
    exercise_id = (data.get("exercise_id") or "").strip()

    if not code or not exercise_id:
        return jsonify({"error": "Parametros invalidos"}), 400

    exercise, module_id = find_exercise_with_module(exercise_id)
    if not exercise:
        return jsonify({"error": "Exercicio nao encontrado"}), 404

    # PT-BR: Desafios abertos validam apenas execucao sem erro e com alguma saida.
    # EN: Open challenges validate only successful execution with some output.
    if exercise.get("is_open"):
        result = run_code(code, timeout=EXECUTION_TIMEOUT_SECONDS)
        passed = result["success"] and bool(result["stdout"].strip())
        save_execution(user["username"], "challenge", code, result["stdout"], result["stderr"], result["success"], exercise_id)
        progress_data = upsert_progress(
            username=user["username"],
            exercise_id=exercise_id,
            module_id=module_id,
            passed=passed,
            attempts_delta=1,
            last_code=code,
            difficulty=exercise.get("difficulty", "medio"),
        )

        return jsonify(
            {
                "all_passed": passed,
                "message": (
                    "Codigo executado com sucesso! Desafio livre validado pela execucao."
                    if passed
                    else "Seu codigo precisa gerar saida sem erros para validar este desafio."
                ),
                "stdout": result["stdout"],
                "stderr": result["stderr"],
                "friendly_error": friendly_error(result.get("stderr", "")) if not passed else "",
                "profile": progress_data["profile"],
                "new_badges": progress_data["new_badges"],
                "points_added": progress_data["points_added"],
            }
        )

    tests = exercise.get("tests", [])
    if not tests:
        return jsonify({"error": "Exercicio sem testes definidos"}), 400

    results: list[dict[str, Any]] = []
    all_passed = True

    # PT-BR: Cada caso de teste reaproveita o mesmo codigo base, anexando o trecho necessario.
    # EN: Each test case reuses the same base code and appends the required snippet.
    for index, test in enumerate(tests, 1):
        append_code = test.get("append_code", "")
        full_code = code + ("\n" + append_code if append_code else "")
        expected = test.get("expected", "")

        result = run_code(full_code, mock_inputs=test.get("inputs", []), timeout=EXECUTION_TIMEOUT_SECONDS)
        save_execution(
            username=user["username"],
            context="exercise",
            code=full_code,
            stdout=result["stdout"],
            stderr=result["stderr"],
            success=result["success"],
            exercise_id=exercise_id,
        )

        if not result["success"]:
            all_passed = False
            results.append(
                {
                    "test": index,
                    "passed": False,
                    "actual": result["stdout"],
                    "expected": expected,
                    "stderr": result["stderr"],
                    "friendly_error": friendly_error(result["stderr"]),
                }
            )
            continue

        actual = normalize(result["stdout"])
        expected_norm = normalize(expected)
        passed = actual == expected_norm
        if not passed:
            all_passed = False

        results.append(
            {
                "test": index,
                "passed": passed,
                "actual": result["stdout"],
                "expected": expected,
                "stderr": result["stderr"],
                "friendly_error": "",
            }
        )

    progress_data = upsert_progress(
        username=user["username"],
        exercise_id=exercise_id,
        module_id=module_id,
        passed=all_passed,
        attempts_delta=1,
        last_code=code,
        difficulty=exercise.get("difficulty", "medio"),
    )

    if all_passed:
        message = f"Parabens! Todos os {len(tests)} teste(s) passaram."
    else:
        failed = sum(1 for row in results if not row["passed"])
        message = f"{failed} de {len(tests)} teste(s) falharam. Revise seu codigo e tente novamente."

    return jsonify(
        {
            "all_passed": all_passed,
            "message": message,
            "results": results,
            "explanation": exercise.get("explanation", ""),
            "solution": exercise.get("solution", "") if not all_passed else "",
            "profile": progress_data["profile"],
            "new_badges": progress_data["new_badges"],
            "points_added": progress_data["points_added"],
            "suggestions": suggest_improvements(code, results[0].get("stderr", "") if results else ""),
        }
    )


@web.route("/api/check_bank_exercise", methods=["POST"])
@_login_required
def check_bank_exercise(user: dict[str, Any]) -> Any:
    """PT-BR: Valida exercicios do banco expandido a partir da assinatura da funcao.
    EN: Validate expanded bank exercises using the declared function signature.
    """
    data = request.get_json(silent=True) or {}
    code = (data.get("code") or "").rstrip()
    uid = (data.get("exercise_uid") or data.get("exercise_id") or "").strip()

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

    # PT-BR: A funcao do aluno e chamada dinamicamente com repr() para comparacao segura.
    # EN: The student function is invoked dynamically with repr() for safe comparison.
    for index, test in enumerate(tests, 1):
        raw_input = test.get("input", [])
        args = raw_input if isinstance(raw_input, list) else [raw_input]
        expected = test.get("expected_output")

        append_code = f"\nprint(repr({function_name}(*{repr(args)})))"
        full_code = code + append_code
        result = run_code(full_code, timeout=EXECUTION_TIMEOUT_SECONDS, restrict=True)

        save_execution(
            username=user["username"],
            context="bank",
            code=full_code,
            stdout=result["stdout"],
            stderr=result["stderr"],
            success=result["success"],
            exercise_id=uid,
        )

        if not result["success"]:
            all_passed = False
            results.append(
                {
                    "test": index,
                    "passed": False,
                    "actual": result["stdout"],
                    "expected": repr(expected),
                    "stderr": result["stderr"],
                    "friendly_error": friendly_error(result["stderr"]),
                }
            )
            continue

        actual_object = parse_last_output_literal(result["stdout"])
        passed = actual_object == expected
        if not passed:
            all_passed = False

        results.append(
            {
                "test": index,
                "passed": passed,
                "actual": repr(actual_object),
                "expected": repr(expected),
                "stderr": result["stderr"],
                "friendly_error": "",
            }
        )

    progress_data = upsert_progress(
        username=user["username"],
        exercise_id=uid,
        module_id=None,
        passed=all_passed,
        attempts_delta=1,
        last_code=code,
        difficulty=exercise.get("difficulty", "intermediario"),
    )

    if all_passed:
        message = f"Excelente! Todos os {len(tests)} teste(s) passaram."
    else:
        failed = sum(1 for row in results if not row["passed"])
        message = f"{failed} de {len(tests)} teste(s) falharam. Ajuste e tente novamente."

    return jsonify(
        {
            "all_passed": all_passed,
            "message": message,
            "results": results,
            "exercise_uid": uid,
            "profile": progress_data["profile"],
            "new_badges": progress_data["new_badges"],
            "points_added": progress_data["points_added"],
            "suggestions": suggest_improvements(code),
        }
    )


@web.route("/api/hint/<exercise_id>")
def get_hint(exercise_id: str) -> Any:
    """PT-BR: Retorna uma dica progressiva para o exercicio solicitado.
    EN: Return a progressive hint for the requested exercise.
    """
    payload = get_hint_payload(exercise_id, int(request.args.get("index", 0)))
    if payload is None:
        return jsonify({"error": "Exercicio nao encontrado"}), 404
    return jsonify(payload)


@web.route("/api/profile")
@_login_required
def api_profile(user: dict[str, Any]) -> Any:
    """PT-BR: Retorna o perfil consolidado do usuario.
    EN: Return the user's consolidated profile.
    """
    return jsonify(_build_profile_payload(user))


@web.route("/api/profile/image", methods=["POST"])
@_login_required
def api_profile_update_image(user: dict[str, Any]) -> Any:
    try:
        updated_user, error = replace_profile_image(
            user_id=int(user["id"]),
            current_image=user.get("profile_image"),
            image_file=request.files.get("profile_image"),
        )
    except ValueError as exc:
        return jsonify({"error": _auth_error_message(str(exc))}), 400

    if error or not updated_user:
        return jsonify({"error": _auth_error_message(error or "")}), 400
    return jsonify({"message": "Foto de perfil atualizada com sucesso.", "user": _build_profile_payload(updated_user)})


@web.route("/api/history")
@_login_required
def api_history(user: dict[str, Any]) -> Any:
    """PT-BR: Retorna o historico de execucoes do usuario.
    EN: Return the user's execution history.
    """
    context = request.args.get("context")
    limit = int(request.args.get("limit", 25))
    return jsonify(get_history(user["username"], limit=limit, context=context))


@web.route("/api/ranking")
def api_ranking() -> Any:
    """PT-BR: Retorna o ranking global de usuarios.
    EN: Return the global user ranking.
    """
    limit = int(request.args.get("limit", 10))
    return jsonify(get_ranking(limit=limit))


@web.route("/api/daily_challenge")
def api_daily_challenge() -> Any:
    """PT-BR: Retorna o desafio diario disponivel no dia.
    EN: Return the daily challenge available for the day.
    """
    return jsonify(get_daily_challenge())


@web.route("/api/feedback/analyze", methods=["POST"])
def api_feedback_analyze() -> Any:
    """PT-BR: Gera feedback heuristico rapido para codigo e erro informados.
    EN: Generate quick heuristic feedback for the provided code and error.
    """
    data = request.get_json(silent=True) or {}
    code = data.get("code", "")
    stderr = data.get("stderr", "")
    return jsonify(
        {
            "suggestions": suggest_improvements(code, stderr),
            "common_errors": [
                "Indentacao inconsistente em blocos if/for/while/def",
                "Variavel usada antes de ser definida",
                "Esquecimento de parenteses no print()",
            ],
        }
    )
