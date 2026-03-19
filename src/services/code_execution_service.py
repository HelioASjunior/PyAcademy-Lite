"""PT-BR: Servico de execucao segura de codigo Python enviado pelo usuario.
EN: Service responsible for safe execution of user-submitted Python code.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import textwrap
from typing import Any

from src.config import EXECUTION_TIMEOUT_SECONDS

BLOCKED_MODULES = {
    "subprocess", "ctypes", "socket", "ftplib", "smtplib",
    "telnetlib", "http", "urllib", "requests", "httpx",
    "multiprocessing", "threading", "concurrent",
    "pty", "tty", "termios", "signal", "mmap",
}

SAFETY_WRAPPER = textwrap.dedent(
    """
import builtins as _builtins

_mock_inputs = {mock_inputs}
_input_idx = [0]


def _safe_input(prompt=''):
    if prompt:
        print(str(prompt), end='', flush=True)
    if _input_idx[0] < len(_mock_inputs):
        val = str(_mock_inputs[_input_idx[0]])
        _input_idx[0] += 1
        print(val)
        return val
    return ''


_builtins.input = _safe_input

_orig_import = _builtins.__import__
_BLOCKED = {blocked}


def _safe_import(name, *args, **kwargs):
    base_name = name.split('.')[0]
    if base_name in _BLOCKED:
        raise ImportError(
            f"Modulo '{{name}}' nao esta disponivel neste ambiente. "
            f"Use o editor livre para experimentar modulos do sistema."
        )
    return _orig_import(name, *args, **kwargs)


_builtins.__import__ = _safe_import
"""
)


def build_safe_code(code: str, mock_inputs: list[str], restrict: bool = True) -> str:
    """PT-BR: Encapsula o codigo com protecoes e simulacao de input quando necessario.
    EN: Wrap code with safety guards and mocked input when required.
    """
    if not restrict:
        return code

    wrapper = SAFETY_WRAPPER.format(
        mock_inputs=json.dumps(mock_inputs),
        blocked=str(BLOCKED_MODULES),
    )
    return wrapper + "\n" + code


def clean_stderr(stderr: str) -> str:
    """PT-BR: Remove detalhes internos do sandbox para exibir erros mais amigaveis.
    EN: Remove internal sandbox details to display friendlier errors.
    """
    lines = stderr.splitlines()
    clean_lines: list[str] = []

    # PT-BR: Substitui referencias internas por um nome neutro para o codigo do usuario.
    # EN: Replace internal references with a neutral name for the user code.
    for line in lines:
        if "_safe_import" in line or "SAFETY_WRAPPER" in line:
            continue
        if 'File "' in line and ".py" in line:
            line = '  File "seu_codigo.py"' + line.split('.py"', 1)[-1]
        clean_lines.append(line)

    return "\n".join(clean_lines).strip()


def run_code(
    code: str,
    mock_inputs: list[str] | None = None,
    timeout: int = EXECUTION_TIMEOUT_SECONDS,
    restrict: bool = True,
) -> dict[str, Any]:
    """PT-BR: Executa codigo Python em arquivo temporario isolado e retorna stdout/stderr.
    EN: Execute Python code in an isolated temporary file and return stdout/stderr.
    """
    if mock_inputs is None:
        mock_inputs = []

    safe_code = build_safe_code(code, mock_inputs, restrict)
    tmp_path: str | None = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".py", delete=False, encoding="utf-8"
        ) as tmp:
            tmp.write(safe_code)
            tmp_path = tmp.name

        result = subprocess.run(
            [sys.executable, tmp_path],
            capture_output=True,
            text=True,
            timeout=timeout,
            cwd=tempfile.gettempdir(),
        )

        return {
            "stdout": result.stdout,
            "stderr": clean_stderr(result.stderr),
            "returncode": result.returncode,
            "success": result.returncode == 0,
        }
    except subprocess.TimeoutExpired:
        return {
            "stdout": "",
            "stderr": (
                f"Tempo limite excedido ({timeout}s). "
                "Verifique se ha loop infinito ou processamento muito pesado."
            ),
            "returncode": -1,
            "success": False,
        }
    except Exception as exc:
        return {
            "stdout": "",
            "stderr": f"Erro interno ao executar codigo: {exc}",
            "returncode": -2,
            "success": False,
        }
    finally:
        if tmp_path and os.path.exists(tmp_path):
            os.unlink(tmp_path)
