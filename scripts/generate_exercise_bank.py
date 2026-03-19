"""Gera banco de exercicios Python em lotes para plataforma de treino."""

from __future__ import annotations

import json
import math
import random
from pathlib import Path

TOTAL = 1000
BATCH_SIZE = 50

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "data" / "exercise_bank"
BATCH_DIR = OUT_DIR / "batches"

CATEGORIES = [
    "logica de programacao",
    "variaveis",
    "operadores",
    "condicionais",
    "loops",
    "controle de fluxo avancado",
    "listas",
    "tuplas",
    "dicionarios",
    "conjuntos",
    "strings",
    "arquivos",
    "parsing de dados",
    "busca",
    "ordenacao",
    "algoritmos matematicos",
    "funcoes",
    "recursao",
    "lambda",
    "classes",
    "heranca",
    "encapsulamento",
    "polimorfismo",
    "otimizacao de algoritmos",
    "grandes conjuntos de dados",
    "logica complexa",
]

CHALLENGE_TYPES = [
    "escrever funcao",
    "completar codigo",
    "corrigir codigo com erro",
    "prever saida do codigo",
    "otimizar algoritmo",
    "resolver problema logico",
]

DIFFICULTY_COUNTS = {
    "iniciante": 350,
    "intermediario": 350,
    "avancado": 200,
    "especialista": 100,
}


def build_difficulty_pool() -> list[str]:
    pool: list[str] = []
    for level, count in DIFFICULTY_COUNTS.items():
        pool.extend([level] * count)
    rnd = random.Random(42)
    rnd.shuffle(pool)
    return pool


def calc(a: int, b: int, op: str) -> int:
    if op == "sum":
        return a + b
    if op == "diff":
        return abs(a - b)
    if op == "gcd":
        return math.gcd(a, b)
    raise ValueError(op)


def base_rules() -> list[str]:
    return [
        "Nao use bibliotecas externas.",
        "Mantenha a assinatura solicitada.",
        "Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.",
    ]


def constraints_by_level(level: str) -> list[str]:
    if level == "iniciante":
        return ["1 <= tamanho da entrada <= 100", "Tempo esperado: O(n) ou melhor"]
    if level == "intermediario":
        return ["1 <= tamanho da entrada <= 10^4", "Tempo esperado: O(n log n) ou melhor"]
    if level == "avancado":
        return ["1 <= tamanho da entrada <= 10^5", "Tempo esperado: O(n) ou O(n log n)"]
    return ["1 <= tamanho da entrada <= 10^6", "Evite solucoes quadratica O(n^2)"]


def family_sum(ex_id: int) -> dict:
    a = 2 + (ex_id % 7)
    b = 3 + (ex_id % 9)
    fname = f"resolver_{ex_id:04d}"
    return {
        "title": f"Soma controlada #{ex_id}",
        "description": (
            "Implemente uma funcao que recebe dois inteiros e retorna a soma. "
            "Use validacao minima para garantir que a entrada e numerica."
        ),
        "function_signature": f"def {fname}(a, b):",
        "solution": (
            f"def {fname}(a, b):\n"
            "    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):\n"
            "        raise TypeError('entrada invalida')\n"
            "    return a + b\n"
        ),
        "explanation": "A solucao aplica validacao de tipo e retorna a soma em O(1).",
        "input_examples": [[a, b], [10, 5]],
        "output_examples": [a + b, 15],
        "test_cases": [
            {"input": [a, b], "expected_output": a + b},
            {"input": [10, 5], "expected_output": 15},
            {"input": [-2, 8], "expected_output": 6},
        ],
    }


def family_count_vowels(ex_id: int) -> dict:
    fname = f"resolver_{ex_id:04d}"
    return {
        "title": f"Contar vogais #{ex_id}",
        "description": "Crie uma funcao que conte vogais (a,e,i,o,u) em uma string, ignorando maiusculas/minusculas.",
        "function_signature": f"def {fname}(texto):",
        "solution": (
            f"def {fname}(texto):\n"
            "    vogais = set('aeiouAEIOU')\n"
            "    return sum(1 for ch in texto if ch in vogais)\n"
        ),
        "explanation": "Usa comprehension para percorrer a string em O(n).",
        "input_examples": [["Python"], ["Educacao"]],
        "output_examples": [1, 4],
        "test_cases": [
            {"input": ["Python"], "expected_output": 1},
            {"input": ["Educacao"], "expected_output": 4},
            {"input": ["xyz"], "expected_output": 0},
        ],
    }


def family_count_multiples(ex_id: int) -> dict:
    k = 2 + (ex_id % 5)
    fname = f"resolver_{ex_id:04d}"
    return {
        "title": f"Multiplos em lista #{ex_id}",
        "description": "Receba uma lista de inteiros e um divisor k. Retorne quantos elementos sao multiplos de k.",
        "function_signature": f"def {fname}(valores, k):",
        "solution": (
            f"def {fname}(valores, k):\n"
            "    if k == 0:\n"
            "        raise ValueError('k nao pode ser zero')\n"
            "    return sum(1 for v in valores if v % k == 0)\n"
        ),
        "explanation": "Varre a lista uma vez, custo O(n).",
        "input_examples": [[[1, 2, 3, 4, 5, 6], k]],
        "output_examples": [len([v for v in [1, 2, 3, 4, 5, 6] if v % k == 0])],
        "test_cases": [
            {"input": [[1, 2, 3, 4, 5, 6], k], "expected_output": len([v for v in [1, 2, 3, 4, 5, 6] if v % k == 0])},
            {"input": [[10, 20, 25, 40], 5], "expected_output": 4},
            {"input": [[7, 11, 13], 2], "expected_output": 0},
        ],
    }


def family_remove_duplicates(ex_id: int) -> dict:
    fname = f"resolver_{ex_id:04d}"
    return {
        "title": f"Remover duplicados preservando ordem #{ex_id}",
        "description": "Dada uma lista, remova duplicados mantendo a primeira ocorrencia de cada elemento.",
        "function_signature": f"def {fname}(valores):",
        "solution": (
            f"def {fname}(valores):\n"
            "    vistos = set()\n"
            "    saida = []\n"
            "    for v in valores:\n"
            "        if v not in vistos:\n"
            "            vistos.add(v)\n"
            "            saida.append(v)\n"
            "    return saida\n"
        ),
        "explanation": "Set para rastrear vistos e lista para manter ordem, O(n).",
        "input_examples": [[[1, 2, 2, 3, 1, 4]]],
        "output_examples": [[1, 2, 3, 4]],
        "test_cases": [
            {"input": [[1, 2, 2, 3, 1, 4]], "expected_output": [1, 2, 3, 4]},
            {"input": [["a", "b", "a", "c"]], "expected_output": ["a", "b", "c"]},
            {"input": [[]], "expected_output": []},
        ],
    }


def family_binary_search(ex_id: int) -> dict:
    fname = f"resolver_{ex_id:04d}"
    return {
        "title": f"Busca binaria indice #{ex_id}",
        "description": "Implemente busca binaria em lista ordenada e retorne o indice do alvo ou -1 se nao existir.",
        "function_signature": f"def {fname}(valores, alvo):",
        "solution": (
            f"def {fname}(valores, alvo):\n"
            "    ini, fim = 0, len(valores) - 1\n"
            "    while ini <= fim:\n"
            "        meio = (ini + fim) // 2\n"
            "        if valores[meio] == alvo:\n"
            "            return meio\n"
            "        if valores[meio] < alvo:\n"
            "            ini = meio + 1\n"
            "        else:\n"
            "            fim = meio - 1\n"
            "    return -1\n"
        ),
        "explanation": "Busca binaria divide o espaco pela metade, O(log n).",
        "input_examples": [[[1, 3, 5, 7, 9], 7]],
        "output_examples": [3],
        "test_cases": [
            {"input": [[1, 3, 5, 7, 9], 7], "expected_output": 3},
            {"input": [[2, 4, 6, 8], 5], "expected_output": -1},
            {"input": [[10], 10], "expected_output": 0},
        ],
    }


def family_gcd(ex_id: int) -> dict:
    a = 18 + (ex_id % 5)
    b = 24 + (ex_id % 7)
    fname = f"resolver_{ex_id:04d}"
    g = math.gcd(a, b)
    return {
        "title": f"MDC euclidiano #{ex_id}",
        "description": "Implemente o algoritmo de Euclides para retornar o maximo divisor comum entre dois inteiros positivos.",
        "function_signature": f"def {fname}(a, b):",
        "solution": (
            f"def {fname}(a, b):\n"
            "    while b:\n"
            "        a, b = b, a % b\n"
            "    return abs(a)\n"
        ),
        "explanation": "O algoritmo de Euclides reduz o problema usando resto, eficiente em O(log min(a,b)).",
        "input_examples": [[a, b]],
        "output_examples": [g],
        "test_cases": [
            {"input": [a, b], "expected_output": g},
            {"input": [54, 24], "expected_output": 6},
            {"input": [7, 13], "expected_output": 1},
        ],
    }


def family_fibonacci(ex_id: int) -> dict:
    fname = f"resolver_{ex_id:04d}"
    return {
        "title": f"Fibonacci n-esimo #{ex_id}",
        "description": "Retorne o n-esimo numero de Fibonacci considerando F(0)=0 e F(1)=1.",
        "function_signature": f"def {fname}(n):",
        "solution": (
            f"def {fname}(n):\n"
            "    if n < 0:\n"
            "        raise ValueError('n deve ser >= 0')\n"
            "    a, b = 0, 1\n"
            "    for _ in range(n):\n"
            "        a, b = b, a + b\n"
            "    return a\n"
        ),
        "explanation": "Implementacao iterativa evita custo exponencial da recursao pura.",
        "input_examples": [[7]],
        "output_examples": [13],
        "test_cases": [
            {"input": [0], "expected_output": 0},
            {"input": [1], "expected_output": 1},
            {"input": [7], "expected_output": 13},
        ],
    }


def family_parentheses(ex_id: int) -> dict:
    fname = f"resolver_{ex_id:04d}"
    return {
        "title": f"Balanceamento de parenteses #{ex_id}",
        "description": "Dada uma string com parenteses, colchetes e chaves, retorne True se estiver balanceada.",
        "function_signature": f"def {fname}(texto):",
        "solution": (
            f"def {fname}(texto):\n"
            "    pares = {')': '(', ']': '[', '}': '{'}\n"
            "    pilha = []\n"
            "    for ch in texto:\n"
            "        if ch in '([{':\n"
            "            pilha.append(ch)\n"
            "        elif ch in pares:\n"
            "            if not pilha or pilha[-1] != pares[ch]:\n"
            "                return False\n"
            "            pilha.pop()\n"
            "    return not pilha\n"
        ),
        "explanation": "A pilha modela a abertura/fechamento em ordem, O(n).",
        "input_examples": [["([]){}"], ["([)]"]],
        "output_examples": [True, False],
        "test_cases": [
            {"input": ["([]){}"], "expected_output": True},
            {"input": ["([)]"], "expected_output": False},
            {"input": ["((()))"], "expected_output": True},
        ],
    }


def family_parse_csv(ex_id: int) -> dict:
    fname = f"resolver_{ex_id:04d}"
    return {
        "title": f"Soma de coluna CSV #{ex_id}",
        "description": "Receba uma string CSV simples e some os valores da coluna numerica indicada.",
        "function_signature": f"def {fname}(csv_texto, coluna):",
        "solution": (
            f"def {fname}(csv_texto, coluna):\n"
            "    linhas = [ln for ln in csv_texto.strip().split('\\n') if ln]\n"
            "    cab = linhas[0].split(',')\n"
            "    idx = cab.index(coluna)\n"
            "    total = 0\n"
            "    for ln in linhas[1:]:\n"
            "        partes = ln.split(',')\n"
            "        total += float(partes[idx])\n"
            "    return total\n"
        ),
        "explanation": "Parsing manual sem biblioteca externa. Complexidade O(n*m) para n linhas e m colunas.",
        "input_examples": [["nome,valor\\nA,10\\nB,7", "valor"]],
        "output_examples": [17.0],
        "test_cases": [
            {"input": ["nome,valor\\nA,10\\nB,7", "valor"], "expected_output": 17.0},
            {"input": ["x,y\\n1,2\\n3,4", "y"], "expected_output": 6.0},
            {"input": ["item,preco\\nP1,2.5\\nP2,1.5", "preco"], "expected_output": 4.0},
        ],
    }


def family_class_wallet(ex_id: int) -> dict:
    fname = f"resolver_{ex_id:04d}"
    return {
        "title": f"Carteira de transacoes #{ex_id}",
        "description": "Implemente uma funcao que recebe lista de transacoes (+/-) e retorna saldo final usando classe interna Carteira.",
        "function_signature": f"def {fname}(transacoes):",
        "solution": (
            f"def {fname}(transacoes):\n"
            "    class Carteira:\n"
            "        def __init__(self):\n"
            "            self._saldo = 0\n"
            "        def aplicar(self, valor):\n"
            "            self._saldo += valor\n"
            "        @property\n"
            "        def saldo(self):\n"
            "            return self._saldo\n"
            "    c = Carteira()\n"
            "    for t in transacoes:\n"
            "        c.aplicar(t)\n"
            "    return c.saldo\n"
        ),
        "explanation": "Exercicio de encapsulamento com atributo protegido por property.",
        "input_examples": [[[10, -3, 5, -2]]],
        "output_examples": [10],
        "test_cases": [
            {"input": [[10, -3, 5, -2]], "expected_output": 10},
            {"input": [[100, -50, -10]], "expected_output": 40},
            {"input": [[]], "expected_output": 0},
        ],
    }


def family_sort_even_first(ex_id: int) -> dict:
    fname = f"resolver_{ex_id:04d}"
    return {
        "title": f"Ordenar pares primeiro #{ex_id}",
        "description": "Retorne uma nova lista com numeros pares em ordem crescente seguidos dos impares em ordem crescente.",
        "function_signature": f"def {fname}(valores):",
        "solution": (
            f"def {fname}(valores):\n"
            "    pares = sorted(v for v in valores if v % 2 == 0)\n"
            "    impares = sorted(v for v in valores if v % 2 != 0)\n"
            "    return pares + impares\n"
        ),
        "explanation": "Separacao em duas listas + ordenacao independente.",
        "input_examples": [[[5, 2, 7, 4, 3]]],
        "output_examples": [[2, 4, 3, 5, 7]],
        "test_cases": [
            {"input": [[5, 2, 7, 4, 3]], "expected_output": [2, 4, 3, 5, 7]},
            {"input": [[8, 6, 4]], "expected_output": [4, 6, 8]},
            {"input": [[9, 1, 3]], "expected_output": [1, 3, 9]},
        ],
    }


def family_word_frequency(ex_id: int) -> dict:
    fname = f"resolver_{ex_id:04d}"
    return {
        "title": f"Frequencia de palavras #{ex_id}",
        "description": "Conte quantas vezes cada palavra aparece e retorne dicionario com chaves em minusculo.",
        "function_signature": f"def {fname}(texto):",
        "solution": (
            f"def {fname}(texto):\n"
            "    freq = {}\n"
            "    for w in texto.split():\n"
            "        k = w.lower()\n"
            "        freq[k] = freq.get(k, 0) + 1\n"
            "    return freq\n"
        ),
        "explanation": "Uso de dict.get para atualizacao em O(n).",
        "input_examples": [["Python python dados"]],
        "output_examples": [{"python": 2, "dados": 1}],
        "test_cases": [
            {"input": ["Python python dados"], "expected_output": {"python": 2, "dados": 1}},
            {"input": ["a a b"], "expected_output": {"a": 2, "b": 1}},
            {"input": [""], "expected_output": {}},
        ],
    }


FAMILIES = [
    family_sum,
    family_count_vowels,
    family_count_multiples,
    family_remove_duplicates,
    family_binary_search,
    family_gcd,
    family_fibonacci,
    family_parentheses,
    family_parse_csv,
    family_class_wallet,
    family_sort_even_first,
    family_word_frequency,
]


def make_exercise(ex_id: int, difficulty: str, category: str, challenge_type: str) -> dict:
    base = FAMILIES[(ex_id - 1) % len(FAMILIES)](ex_id)
    return {
        "id": ex_id,
        "uid": f"PY-{ex_id:04d}",
        "title": base["title"],
        "category": category,
        "difficulty": difficulty,
        "challenge_type": challenge_type,
        "description": base["description"],
        "rules": base_rules(),
        "input_examples": base["input_examples"],
        "output_examples": base["output_examples"],
        "constraints": constraints_by_level(difficulty),
        "hints": [
            "Comece com casos simples antes dos casos de borda.",
            "Escreva testes pequenos para validar sua logica.",
        ],
        "function_signature": base["function_signature"],
        "solution": base["solution"],
        "explanation": base["explanation"],
        "test_cases": base["test_cases"],
    }


def to_human_text(exercises: list[dict]) -> str:
    lines: list[str] = []
    for ex in exercises:
        lines.append(f"## [{ex['uid']}] {ex['title']}")
        lines.append(f"- Categoria: {ex['category']}")
        lines.append(f"- Dificuldade: {ex['difficulty']}")
        lines.append(f"- Tipo: {ex['challenge_type']}")
        lines.append(f"- Assinatura: {ex['function_signature']}")
        lines.append("")
        lines.append("Descricao:")
        lines.append(ex["description"])
        lines.append("")
        lines.append("Regras:")
        for rule in ex["rules"]:
            lines.append(f"- {rule}")
        lines.append("")
        lines.append("Exemplo de entrada:")
        lines.append(str(ex["input_examples"]))
        lines.append("Exemplo de saida:")
        lines.append(str(ex["output_examples"]))
        lines.append("")
        lines.append("Restricoes:")
        for c in ex["constraints"]:
            lines.append(f"- {c}")
        lines.append("")
        lines.append("Dicas:")
        for hint in ex["hints"]:
            lines.append(f"- {hint}")
        lines.append("")
        lines.append("Solucao em Python:")
        lines.append("```python")
        lines.append(ex["solution"].rstrip())
        lines.append("```")
        lines.append("")
        lines.append("Explicacao:")
        lines.append(ex["explanation"])
        lines.append("")
        lines.append("Casos de teste:")
        lines.append("```python")
        lines.append("test_cases = [")
        for case in ex["test_cases"]:
            lines.append(f"    {case},")
        lines.append("]")
        lines.append("```")
        lines.append("\n---\n")
    return "\n".join(lines)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    BATCH_DIR.mkdir(parents=True, exist_ok=True)

    levels = build_difficulty_pool()

    exercises: list[dict] = []
    for ex_id in range(1, TOTAL + 1):
        level = levels[ex_id - 1]
        category = CATEGORIES[(ex_id - 1) % len(CATEGORIES)]
        challenge_type = CHALLENGE_TYPES[(ex_id - 1) % len(CHALLENGE_TYPES)]
        exercises.append(make_exercise(ex_id, level, category, challenge_type))

    all_json = OUT_DIR / "exercise_bank_1000.json"
    all_json.write_text(json.dumps(exercises, ensure_ascii=False, indent=2), encoding="utf-8")

    batches = math.ceil(TOTAL / BATCH_SIZE)
    for batch_idx in range(batches):
        start = batch_idx * BATCH_SIZE
        end = start + BATCH_SIZE
        chunk = exercises[start:end]

        batch_json = BATCH_DIR / f"batch_{batch_idx + 1:03d}.json"
        batch_human = BATCH_DIR / f"batch_{batch_idx + 1:03d}.md"

        batch_json.write_text(json.dumps(chunk, ensure_ascii=False, indent=2), encoding="utf-8")
        batch_human.write_text(to_human_text(chunk), encoding="utf-8")

    stats = {
        "total": TOTAL,
        "batch_size": BATCH_SIZE,
        "batches": batches,
        "difficulty_distribution": DIFFICULTY_COUNTS,
        "categories": CATEGORIES,
        "challenge_types": CHALLENGE_TYPES,
    }
    (OUT_DIR / "stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Gerado: {TOTAL} exercicios em {batches} lotes de {BATCH_SIZE}.")


if __name__ == "__main__":
    main()
