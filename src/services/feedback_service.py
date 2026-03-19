"""PT-BR: Servicos auxiliares para mensagens de erro e sugestoes de melhoria.
EN: Helper services for error messages and improvement suggestions.
"""

from __future__ import annotations


def friendly_error(stderr: str) -> str:
    """PT-BR: Traduz erros tecnicos comuns em mensagens mais amigaveis.
    EN: Translate common technical errors into friendlier messages.
    """
    text = stderr or ""
    if "SyntaxError" in text:
        return "Erro de sintaxe: verifique parenteses, aspas e indentacao."
    if "NameError" in text:
        return "Nome nao definido: confira variaveis e funcoes digitadas."
    if "TypeError" in text:
        return "Tipo invalido em alguma operacao. Revise os tipos usados."
    if "IndentationError" in text:
        return "Indentacao incorreta: em Python, o bloco deve estar alinhado."
    if "ZeroDivisionError" in text:
        return "Divisao por zero detectada."
    return "O codigo apresentou erro de execucao. Revise e tente novamente."


def suggest_improvements(code: str, stderr: str = "") -> list[str]:
    """PT-BR: Gera um conjunto pequeno de sugestoes heuristicas de melhoria.
    EN: Generate a small set of heuristic suggestions for improvement.
    """
    suggestions: list[str] = []
    if "print(" not in code:
        suggestions.append("Adicione prints para inspecionar valores intermediarios.")
    if "==" not in code and "if " in code:
        suggestions.append("Verifique suas condicoes if; comparacoes costumam usar ==, >=, <= etc.")
    if "for " in code and "range(" in code and "enumerate(" not in code:
        suggestions.append("Considere enumerate() para obter indice e valor no loop.")
    if len(code.splitlines()) > 25 and "def " not in code:
        suggestions.append("Seu codigo esta grande; tente extrair partes em funcoes.")
    if stderr and "SyntaxError" in stderr:
        suggestions.append("Comece corrigindo a linha indicada no erro de sintaxe.")
    return suggestions[:4]
