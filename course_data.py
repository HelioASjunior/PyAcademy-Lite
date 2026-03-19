# course_data.py — Conteúdo completo dos módulos e projetos do PythonTrainer

MODULES = [
    # ─────────────────────────── MÓDULO 1 ───────────────────────────
    {
        "id": 1,
        "slug": "introducao",
        "title": "Introdução ao Python",
        "icon": "🐍",
        "description": "Dê seus primeiros passos: entenda o que é Python, como funciona e escreva seu primeiro programa.",
        "content": """
<h2>O que é Python?</h2>
<p>Python é uma linguagem de programação de alto nível, criada por <strong>Guido van Rossum</strong> em 1991.
É conhecida por sua sintaxe simples e legível, parecida com o inglês, o que a torna ideal para iniciantes.</p>

<h3>Por que aprender Python?</h3>
<ul>
  <li>🌐 <strong>Versatilidade</strong> — web, ciência de dados, IA, automação, scripts</li>
  <li>📖 <strong>Fácil de aprender</strong> — sintaxe limpa e intuitiva</li>
  <li>💼 <strong>Alta demanda no mercado</strong> — uma das linguagens mais requisitadas</li>
  <li>🤝 <strong>Comunidade enorme</strong> — muitas bibliotecas e suporte</li>
</ul>

<h3>Seu primeiro programa</h3>
<p>A função <code>print()</code> exibe texto no console. É a primeira ferramenta de todo programador Python.</p>

<h3>Comentários</h3>
<p>Linhas que começam com <code>#</code> são comentários — o Python as ignora. Use-os para explicar seu código.</p>

<h3>Operações aritméticas</h3>
<p>Python suporta as operações matemáticas básicas diretamente:</p>
<table style="width:100%; border-collapse:collapse; margin:10px 0;">
  <tr style="background:#2a2a3e"><th>Operador</th><th>Operação</th><th>Exemplo</th><th>Resultado</th></tr>
  <tr><td><code>+</code></td><td>Adição</td><td><code>3 + 2</code></td><td>5</td></tr>
  <tr style="background:#2a2a3e"><td><code>-</code></td><td>Subtração</td><td><code>10 - 4</code></td><td>6</td></tr>
  <tr><td><code>*</code></td><td>Multiplicação</td><td><code>3 * 4</code></td><td>12</td></tr>
  <tr style="background:#2a2a3e"><td><code>/</code></td><td>Divisão</td><td><code>10 / 3</code></td><td>3.333...</td></tr>
  <tr><td><code>//</code></td><td>Divisão inteira</td><td><code>10 // 3</code></td><td>3</td></tr>
  <tr style="background:#2a2a3e"><td><code>%</code></td><td>Módulo (resto)</td><td><code>10 % 3</code></td><td>1</td></tr>
  <tr><td><code>**</code></td><td>Potenciação</td><td><code>2 ** 8</code></td><td>256</td></tr>
</table>
""",
        "code_example": """# ═══════════════════════════════════════
# Módulo 1 — Introdução ao Python
# ═══════════════════════════════════════

# Seu PRIMEIRO programa!
print("Hello, World!")
print("Seja bem-vindo ao Python!")

# Comentários explicam o código (não são executados)
# Esta linha é um comentário

# ── Operações aritméticas ──
print(5 + 3)      # 8  — adição
print(10 - 4)     # 6  — subtração
print(3 * 7)      # 21 — multiplicação
print(15 / 4)     # 3.75 — divisão
print(15 // 4)    # 3   — divisão inteira
print(15 % 4)     # 3   — resto da divisão
print(2 ** 10)    # 1024 — 2 elevado a 10

# ── print() pode exibir vários valores ──
print("A soma de 2 + 3 é:", 2 + 3)
print("Python", "é", "incrível!")
""",
        "exercises": [
            {
                "id": "ex_1_1",
                "title": "Hello, World!",
                "difficulty": "fácil",
                "description": "Escreva um programa que imprima exatamente:\n<pre>Hello, World!</pre>",
                "starter_code": "# Imprima 'Hello, World!' aqui\n",
                "tests": [{"append_code": "", "inputs": [], "expected": "Hello, World!\n"}],
                "hints": [
                    "Use a função <code>print()</code> para imprimir texto",
                    "O texto vai entre aspas: <code>print(\"texto\")</code>",
                    "Atenção: maiúsculas em 'H' e 'W', vírgula, espaço e ponto de exclamação"
                ],
                "solution": 'print("Hello, World!")',
                "explanation": "A função <code>print()</code> exibe o que está dentro dos parênteses. Texto (strings) deve estar entre aspas simples <code>'...'</code> ou duplas <code>\"...\"</code>."
            },
            {
                "id": "ex_1_2",
                "title": "Apresentação",
                "difficulty": "fácil",
                "description": "Imprima três linhas:\n<pre>Nome: Python\nVersão: 3\nLinguagem favorita: Python</pre>",
                "starter_code": "# Use três chamadas de print()\n",
                "tests": [{"append_code": "", "inputs": [], "expected": "Nome: Python\nVersão: 3\nLinguagem favorita: Python\n"}],
                "hints": [
                    "Use <code>print()</code> três vezes, uma para cada linha",
                    "Cada <code>print()</code> cria uma nova linha automaticamente"
                ],
                "solution": 'print("Nome: Python")\nprint("Versão: 3")\nprint("Linguagem favorita: Python")',
                "explanation": "Cada chamada de <code>print()</code> exibe uma linha. O caractere de nova linha é inserido automaticamente ao final."
            },
            {
                "id": "ex_1_3",
                "title": "Calculadora Simples",
                "difficulty": "fácil",
                "description": "Calcule e imprima o resultado de:\n<pre>100 + 25\n200 - 73\n12 * 8\n100 / 4</pre>",
                "starter_code": "# Calcule as quatro operações\n",
                "tests": [{"append_code": "", "inputs": [], "expected": "125\n127\n96\n25.0\n"}],
                "hints": [
                    "Use <code>print(100 + 25)</code> para a primeira operação",
                    "Divisão com <code>/</code> sempre retorna float: <code>100 / 4</code> = <code>25.0</code>"
                ],
                "solution": "print(100 + 25)\nprint(200 - 73)\nprint(12 * 8)\nprint(100 / 4)",
                "explanation": "O Python avalia expressões matemáticas antes de imprimir. A divisão com <code>/</code> retorna sempre um número decimal (float)."
            }
        ],
        "challenges": [
            {
                "id": "ch_1_1",
                "title": "Arte ASCII",
                "difficulty": "médio",
                "description": "Crie uma arte ASCII usando <code>print()</code>. Deve ter pelo menos 5 linhas e formar um desenho reconhecível (casa, rosto, árvore, etc.).",
                "starter_code": '# Crie sua arte ASCII aqui!\n# Exemplo de início de rosto:\nprint("  .....  ")\n',
                "is_open": True,
                "hints": [
                    "Use caracteres como: <code>* / \\ | _ ^ ( ) . :</code>",
                    "Uma casa pode ser feita com um triângulo no topo e um retângulo embaixo"
                ],
                "solution": 'print("    *    ")\nprint("   ***   ")\nprint("  *****  ")\nprint(" ******* ")\nprint("   | |   ")\nprint("   | |   ")'
            }
        ]
    },

    # ─────────────────────────── MÓDULO 2 ───────────────────────────
    {
        "id": 2,
        "slug": "variaveis",
        "title": "Variáveis e Tipos de Dados",
        "icon": "📦",
        "description": "Aprenda a armazenar dados em variáveis e conheça os tipos básicos: números, texto e booleanos.",
        "content": """
<h2>O que são variáveis?</h2>
<p>Variáveis são como <strong>caixas com nome</strong> onde você armazena dados. Em Python, você cria uma variável simplesmente atribuindo um valor a ela com <code>=</code>.</p>

<h3>Tipos de dados em Python</h3>
<ul>
  <li><code>int</code> — números inteiros: <code>42</code>, <code>-7</code>, <code>0</code></li>
  <li><code>float</code> — números decimais: <code>3.14</code>, <code>-0.5</code></li>
  <li><code>str</code> — texto (string): <code>"Olá"</code>, <code>'Python'</code></li>
  <li><code>bool</code> — verdadeiro/falso: <code>True</code>, <code>False</code></li>
</ul>

<h3>Descobrindo o tipo</h3>
<p>Use <code>type(variavel)</code> para ver o tipo de uma variável.</p>

<h3>Conversão de tipos</h3>
<p>Converta entre tipos com: <code>int(x)</code>, <code>float(x)</code>, <code>str(x)</code>, <code>bool(x)</code></p>

<h3>Operações com strings</h3>
<ul>
  <li><strong>Concatenação:</strong> <code>"Olá" + " Mundo"</code> → <code>"Olá Mundo"</code></li>
  <li><strong>Repetição:</strong> <code>"abc" * 3</code> → <code>"abcabcabc"</code></li>
  <li><strong>f-strings:</strong> <code>f"Olá, {nome}!"</code> — forma moderna de formatar strings</li>
  <li><strong>len():</strong> <code>len("Python")</code> → <code>6</code></li>
</ul>

<h3>Regras para nomes de variáveis</h3>
<ul>
  <li>✅ Pode conter letras, números e underscore (<code>_</code>)</li>
  <li>✅ Deve começar com letra ou underscore</li>
  <li>❌ Não pode começar com número</li>
  <li>❌ Não pode ter espaços</li>
  <li>❌ Não pode ser uma palavra reservada (<code>if</code>, <code>for</code>, <code>class</code>...)</li>
  <li>📝 Convenção: use <code>snake_case</code> (ex: <code>meu_nome</code>)</li>
</ul>
""",
        "code_example": """# ═══════════════════════════════════════
# Módulo 2 — Variáveis e Tipos de Dados
# ═══════════════════════════════════════

# ── Criando variáveis ──
nome = "Ana"
idade = 25
altura = 1.68
ativo = True

print(nome)    # Ana
print(idade)   # 25
print(altura)  # 1.68
print(ativo)   # True

# ── Verificando tipos ──
print(type(nome))    # <class 'str'>
print(type(idade))   # <class 'int'>
print(type(altura))  # <class 'float'>
print(type(ativo))   # <class 'bool'>

# ── f-strings (forma moderna!) ──
print(f"Nome: {nome}, Idade: {idade}, Altura: {altura}m")

# ── Conversão de tipos ──
numero_str = "42"
numero_int = int(numero_str)
print(numero_int + 8)   # 50

pi_str = str(3.14159)
print("Pi é " + pi_str)

# ── Operações com strings ──
saudacao = "Olá"
nome2 = "Python"
print(saudacao + ", " + nome2 + "!")  # Olá, Python!
print("=" * 30)                        # ══════════════════════════════
print(len("Programação"))              # 11
""",
        "exercises": [
            {
                "id": "ex_2_1",
                "title": "Meu Perfil",
                "difficulty": "fácil",
                "description": "Crie variáveis e imprima:\n<pre>Nome: Maria\nIdade: 30\nAltura: 1.65\nEstudante: True</pre>",
                "starter_code": "# Crie as variáveis e use print() para exibir cada uma\nnome = \nidade = \naltura = \nestudante = \n",
                "tests": [{"append_code": "", "inputs": [], "expected": "Nome: Maria\nIdade: 30\nAltura: 1.65\nEstudante: True\n"}],
                "hints": [
                    "Strings ficam entre aspas: <code>nome = \"Maria\"</code>",
                    "Para imprimir com rótulo: <code>print(\"Nome:\", nome)</code> ou <code>print(f\"Nome: {nome}\")</code>"
                ],
                "solution": 'nome = "Maria"\nidade = 30\naltura = 1.65\nestudante = True\nprint("Nome:", nome)\nprint("Idade:", idade)\nprint("Altura:", altura)\nprint("Estudante:", estudante)',
                "explanation": "Em Python, a atribuição usa <code>=</code>. O tipo é inferido automaticamente pelo valor: aspas → string, número com ponto → float, sem ponto → int."
            },
            {
                "id": "ex_2_2",
                "title": "Cálculo de IMC",
                "difficulty": "médio",
                "description": "Calcule o IMC com peso=70 e altura=1.75 e imprima:\n<pre>IMC: 22.86</pre>\nFórmula: IMC = peso / (altura ** 2), arredondado para 2 decimais com <code>round()</code>",
                "starter_code": "peso = 70\naltura = 1.75\n# Calcule o IMC e imprima\n",
                "tests": [{"append_code": "", "inputs": [], "expected": "IMC: 22.86\n"}],
                "hints": [
                    "Use <code>peso / (altura ** 2)</code> para calcular",
                    "Use <code>round(valor, 2)</code> para arredondar",
                    "Use f-string: <code>print(f\"IMC: {imc}\")</code>"
                ],
                "solution": "peso = 70\naltura = 1.75\nimc = round(peso / (altura ** 2), 2)\nprint(f\"IMC: {imc}\")",
                "explanation": "<code>round(número, decimais)</code> arredonda um número para o número de casas decimais especificado."
            },
            {
                "id": "ex_2_3",
                "title": "Conversor de Temperatura",
                "difficulty": "médio",
                "description": "Converta 100°C para Fahrenheit e imprima:\n<pre>100°C = 212.0°F</pre>\nFórmula: F = C * 9/5 + 32",
                "starter_code": "celsius = 100\n# Calcule fahrenheit e imprima\n",
                "tests": [{"append_code": "", "inputs": [], "expected": "100°C = 212.0°F\n"}],
                "hints": [
                    "Calcule: <code>fahrenheit = celsius * 9/5 + 32</code>",
                    "Use f-string com os valores das variáveis"
                ],
                "solution": 'celsius = 100\nfahrenheit = celsius * 9/5 + 32\nprint(f"{celsius}°C = {fahrenheit}°F")',
                "explanation": "Operações aritméticas podem ser mescladas e o resultado armazenado em variáveis para uso posterior."
            }
        ],
        "challenges": [
            {
                "id": "ch_2_1",
                "title": "Segundos para Horas, Minutos e Segundos",
                "difficulty": "difícil",
                "description": "Dado <code>total_segundos = 7384</code>, calcule e imprima:\n<pre>2h 3m 4s</pre>",
                "starter_code": "total_segundos = 7384\n# Calcule horas, minutos e segundos\n",
                "is_open": False,
                "tests": [{"append_code": "", "inputs": [], "expected": "2h 3m 4s\n"}],
                "hints": [
                    "Horas: <code>total_segundos // 3600</code>",
                    "Minutos: <code>(total_segundos % 3600) // 60</code>",
                    "Segundos: <code>total_segundos % 60</code>"
                ],
                "solution": "total_segundos = 7384\nhoras = total_segundos // 3600\nminutos = (total_segundos % 3600) // 60\nsegs = total_segundos % 60\nprint(f\"{horas}h {minutos}m {segs}s\")"
            }
        ]
    },

    # ─────────────────────────── MÓDULO 3 ───────────────────────────
    {
        "id": 3,
        "slug": "condicionais",
        "title": "Condicionais (if / else)",
        "icon": "🔀",
        "description": "Aprenda a tomar decisões no código usando if, elif e else.",
        "content": """
<h2>Tomando decisões com if/else</h2>
<p>Condicionais permitem que o programa execute diferentes blocos de código dependendo de uma condição.</p>

<h3>Estrutura básica</h3>
<pre><code>if condição:
    # executado se condição for True
elif outra_condição:
    # executado se a segunda condição for True
else:
    # executado se nenhuma condição for True</code></pre>

<h3>⚠️ Indentação é obrigatória em Python!</h3>
<p>Use 4 espaços (ou 1 tab) para indentar o bloco do <code>if</code>.</p>

<h3>Operadores de comparação</h3>
<table style="width:100%; border-collapse:collapse; margin:10px 0;">
  <tr style="background:#2a2a3e"><th>Operador</th><th>Significado</th><th>Exemplo</th></tr>
  <tr><td><code>==</code></td><td>Igual a</td><td><code>x == 5</code></td></tr>
  <tr style="background:#2a2a3e"><td><code>!=</code></td><td>Diferente de</td><td><code>x != 5</code></td></tr>
  <tr><td><code>&gt;</code></td><td>Maior que</td><td><code>x &gt; 5</code></td></tr>
  <tr style="background:#2a2a3e"><td><code>&lt;</code></td><td>Menor que</td><td><code>x &lt; 5</code></td></tr>
  <tr><td><code>&gt;=</code></td><td>Maior ou igual</td><td><code>x &gt;= 5</code></td></tr>
  <tr style="background:#2a2a3e"><td><code>&lt;=</code></td><td>Menor ou igual</td><td><code>x &lt;= 5</code></td></tr>
</table>

<h3>Operadores lógicos</h3>
<ul>
  <li><code>and</code> — ambas as condições devem ser True</li>
  <li><code>or</code> — pelo menos uma condição deve ser True</li>
  <li><code>not</code> — inverte a condição</li>
</ul>

<h3>Operador Ternário</h3>
<p>Forma compacta de escrever if/else em uma linha:</p>
<pre><code>resultado = "par" if numero % 2 == 0 else "ímpar"</code></pre>
""",
        "code_example": """# ═══════════════════════════════════════
# Módulo 3 — Condicionais
# ═══════════════════════════════════════

numero = 15

# ── if / elif / else ──
if numero > 0:
    print("Positivo")
elif numero < 0:
    print("Negativo")
else:
    print("Zero")

# ── Verificar se é par ou ímpar ──
if numero % 2 == 0:
    print(f"{numero} é par")
else:
    print(f"{numero} é ímpar")

# ── Operadores lógicos ──
idade = 20
tem_carteira = True

if idade >= 18 and tem_carteira:
    print("Pode dirigir!")
else:
    print("Não pode dirigir.")

# ── Operador ternário ──
status = "maior de idade" if idade >= 18 else "menor de idade"
print(f"Status: {status}")

# ── Classificador de notas ──
nota = 7.5
if nota >= 9:
    conceito = "A"
elif nota >= 7:
    conceito = "B"
elif nota >= 5:
    conceito = "C"
else:
    conceito = "F"
print(f"Nota {nota} → Conceito {conceito}")
""",
        "exercises": [
            {
                "id": "ex_3_1",
                "title": "Positivo, Negativo ou Zero",
                "difficulty": "fácil",
                "description": "Com <code>numero = -8</code>, imprima:\n<pre>Negativo</pre>",
                "starter_code": "numero = -8\n# Verifique se é positivo, negativo ou zero\n",
                "tests": [{"append_code": "", "inputs": [], "expected": "Negativo\n"}],
                "hints": [
                    "Use <code>if numero > 0</code>, <code>elif numero < 0</code> e <code>else</code>",
                    "Lembre-se da indentação (4 espaços) dentro do if"
                ],
                "solution": "numero = -8\nif numero > 0:\n    print(\"Positivo\")\nelif numero < 0:\n    print(\"Negativo\")\nelse:\n    print(\"Zero\")",
                "explanation": "O <code>elif</code> é uma combinação de <code>else if</code> — só é verificado se a condição anterior for False."
            },
            {
                "id": "ex_3_2",
                "title": "FizzBuzz",
                "difficulty": "médio",
                "description": "Para <code>n = 15</code>: se divisível por 3 e 5 → <code>FizzBuzz</code>; só por 3 → <code>Fizz</code>; só por 5 → <code>Buzz</code>; senão → o número.\nSaída esperada: <pre>FizzBuzz</pre>",
                "starter_code": "n = 15\n# Implemente o FizzBuzz\n",
                "tests": [{"append_code": "", "inputs": [], "expected": "FizzBuzz\n"}],
                "hints": [
                    "Verifique <code>n % 15 == 0</code> ou <code>n % 3 == 0 and n % 5 == 0</code> primeiro",
                    "Ordem importa! Teste a condição mais específica (divisível por 3 E 5) antes"
                ],
                "solution": "n = 15\nif n % 3 == 0 and n % 5 == 0:\n    print(\"FizzBuzz\")\nelif n % 3 == 0:\n    print(\"Fizz\")\nelif n % 5 == 0:\n    print(\"Buzz\")\nelse:\n    print(n)",
                "explanation": "Sempre teste a condição mais específica primeiro. Se verificar <code>% 3</code> antes de <code>% 15</code>, o FizzBuzz nunca seria alcançado."
            },
            {
                "id": "ex_3_3",
                "title": "Classificador de IMC",
                "difficulty": "médio",
                "description": "Com <code>imc = 26.5</code>, imprima a classificação:\n<pre>Sobrepeso</pre>\n(Abaixo: &lt;18.5 | Normal: 18.5–24.9 | Sobrepeso: 25–29.9 | Obeso: ≥30)",
                "starter_code": "imc = 26.5\n# Classifique o IMC\n",
                "tests": [{"append_code": "", "inputs": [], "expected": "Sobrepeso\n"}],
                "hints": [
                    "Use if/elif/else com os limites de cada categoria",
                    "Exemplo: <code>if imc < 18.5:</code>"
                ],
                "solution": "imc = 26.5\nif imc < 18.5:\n    print(\"Abaixo do peso\")\nelif imc < 25:\n    print(\"Normal\")\nelif imc < 30:\n    print(\"Sobrepeso\")\nelse:\n    print(\"Obeso\")",
                "explanation": "Como os elifs são avaliados em ordem, podemos usar <code>imc < 25</code> em vez de <code>18.5 <= imc < 25</code> — se chegou ao segundo elif, já sabemos que imc >= 18.5."
            }
        ],
        "challenges": [
            {
                "id": "ch_3_1",
                "title": "Calculadora de Desconto",
                "difficulty": "difícil",
                "description": "Compra de <code>valor = 350</code>. Regras: ≥500 → 20% desconto; ≥200 → 10%; senão → 5%.\nImprima:\n<pre>Desconto: 10%\nValor final: 315.0</pre>",
                "starter_code": "valor = 350\n# Calcule o desconto e o valor final\n",
                "is_open": False,
                "tests": [{"append_code": "", "inputs": [], "expected": "Desconto: 10%\nValor final: 315.0\n"}],
                "hints": [
                    "Determine o percentual de desconto com if/elif/else",
                    "Calcule: <code>valor_final = valor * (1 - desconto/100)</code>"
                ],
                "solution": "valor = 350\nif valor >= 500:\n    desconto = 20\nelif valor >= 200:\n    desconto = 10\nelse:\n    desconto = 5\nvalor_final = valor * (1 - desconto/100)\nprint(f\"Desconto: {desconto}%\")\nprint(f\"Valor final: {valor_final}\")"
            }
        ]
    },

    # ─────────────────────────── MÓDULO 4 ───────────────────────────
    {
        "id": 4,
        "slug": "loops",
        "title": "Loops (for e while)",
        "icon": "🔄",
        "description": "Automatize tarefas repetitivas com os laços de repetição for e while.",
        "content": """
<h2>Repetição com loops</h2>
<p>Loops executam um bloco de código repetidamente, economizando tempo e evitando código duplicado.</p>

<h3>Loop for</h3>
<p>Itera sobre uma sequência (lista, string, range...):</p>
<pre><code>for item in sequência:
    # código executado para cada item</code></pre>

<h3>range()</h3>
<ul>
  <li><code>range(5)</code> → 0, 1, 2, 3, 4</li>
  <li><code>range(1, 6)</code> → 1, 2, 3, 4, 5</li>
  <li><code>range(0, 10, 2)</code> → 0, 2, 4, 6, 8 (passo 2)</li>
  <li><code>range(10, 0, -1)</code> → 10, 9, ..., 1 (decrescente)</li>
</ul>

<h3>Loop while</h3>
<p>Executa enquanto uma condição for verdadeira:</p>
<pre><code>while condição:
    # código executado enquanto condição for True</code></pre>
<p>⚠️ Cuidado com loops infinitos! Sempre garanta que a condição se tornará False.</p>

<h3>break e continue</h3>
<ul>
  <li><code>break</code> — interrompe o loop completamente</li>
  <li><code>continue</code> — pula para a próxima iteração</li>
</ul>

<h3>enumerate()</h3>
<p>Obtém o índice e o valor ao mesmo tempo:</p>
<pre><code>for i, valor in enumerate(lista):
    print(i, valor)</code></pre>
""",
        "code_example": """# ═══════════════════════════════════════
# Módulo 4 — Loops
# ═══════════════════════════════════════

# ── for com range ──
print("Contagem de 1 a 5:")
for i in range(1, 6):
    print(i, end=" ")
print()  # nova linha

# ── for em uma string ──
print("Letras de 'Python':")
for letra in "Python":
    print(letra, end="-")
print()

# ── Acumulador ──
soma = 0
for n in range(1, 11):  # 1 até 10
    soma += n
print(f"Soma de 1 a 10 = {soma}")  # 55

# ── while ──
contador = 1
print("Potências de 2:")
while contador <= 512:
    print(contador, end=" ")
    contador *= 2
print()

# ── break e continue ──
print("Números de 1 a 10, pulando múltiplos de 3:")
for i in range(1, 11):
    if i % 3 == 0:
        continue  # pula múltiplos de 3
    print(i, end=" ")
print()

# ── enumerate ──
frutas = ["maçã", "banana", "uva"]
for idx, fruta in enumerate(frutas, start=1):
    print(f"{idx}. {fruta}")
""",
        "exercises": [
            {
                "id": "ex_4_1",
                "title": "Tabuada do 7",
                "difficulty": "fácil",
                "description": "Imprima a tabuada do 7 de 1 a 5:\n<pre>7 x 1 = 7\n7 x 2 = 14\n7 x 3 = 21\n7 x 4 = 28\n7 x 5 = 35</pre>",
                "starter_code": "# Use um loop for para imprimir a tabuada do 7\n",
                "tests": [{"append_code": "", "inputs": [], "expected": "7 x 1 = 7\n7 x 2 = 14\n7 x 3 = 21\n7 x 4 = 28\n7 x 5 = 35\n"}],
                "hints": [
                    "Use <code>for i in range(1, 6):</code>",
                    "Dentro do loop: <code>print(f\"7 x {i} = {7*i}\")</code>"
                ],
                "solution": "for i in range(1, 6):\n    print(f\"7 x {i} = {7*i}\")",
                "explanation": "<code>range(1, 6)</code> gera os números 1, 2, 3, 4, 5. O 6 não é incluído (limite exclusivo)."
            },
            {
                "id": "ex_4_2",
                "title": "Soma dos Pares",
                "difficulty": "médio",
                "description": "Some todos os números pares de 1 a 20 e imprima:\n<pre>Soma dos pares de 1 a 20: 110</pre>",
                "starter_code": "# Some os números pares de 1 a 20\n",
                "tests": [{"append_code": "", "inputs": [], "expected": "Soma dos pares de 1 a 20: 110\n"}],
                "hints": [
                    "Use <code>range(2, 21, 2)</code> para gerar só pares",
                    "Ou use <code>if n % 2 == 0</code> dentro do loop",
                    "Inicie <code>soma = 0</code> antes do loop"
                ],
                "solution": "soma = 0\nfor n in range(2, 21, 2):\n    soma += n\nprint(f\"Soma dos pares de 1 a 20: {soma}\")",
                "explanation": "<code>range(2, 21, 2)</code> começa em 2, vai até 20 (inclusive) com passo 2, gerando apenas números pares."
            },
            {
                "id": "ex_4_3",
                "title": "Triângulo de Asteriscos",
                "difficulty": "médio",
                "description": "Imprima um triângulo de 4 linhas:\n<pre>*\n**\n***\n****</pre>",
                "starter_code": "# Use loop aninhado ou multiplicação de string\n",
                "tests": [{"append_code": "", "inputs": [], "expected": "*\n**\n***\n****\n"}],
                "hints": [
                    "Use <code>for i in range(1, 5):</code>",
                    "Dentro do loop: <code>print(\"*\" * i)</code>",
                    "Multiplicar string por número repete a string"
                ],
                "solution": "for i in range(1, 5):\n    print(\"*\" * i)",
                "explanation": "Em Python, <code>\"*\" * 3</code> resulta em <code>\"***\"</code>. Isso é chamado de repetição de string."
            }
        ],
        "challenges": [
            {
                "id": "ch_4_1",
                "title": "Números Primos",
                "difficulty": "difícil",
                "description": "Imprima todos os primos até 30:\n<pre>2 3 5 7 11 13 17 19 23 29</pre>",
                "starter_code": "# Imprima todos os números primos até 30\n",
                "is_open": False,
                "tests": [{"append_code": "", "inputs": [], "expected": "2 3 5 7 11 13 17 19 23 29\n"}],
                "hints": [
                    "Para cada número n, verifique se tem divisor entre 2 e n-1",
                    "Use um flag <code>eh_primo = True</code> e mude para False se achar divisor",
                    "No final: <code>print(*primos)</code> imprime com espaços"
                ],
                "solution": "primos = []\nfor n in range(2, 31):\n    eh_primo = True\n    for d in range(2, n):\n        if n % d == 0:\n            eh_primo = False\n            break\n    if eh_primo:\n        primos.append(n)\nprint(*primos)"
            }
        ]
    },

    # ─────────────────────────── MÓDULO 5 ───────────────────────────
    {
        "id": 5,
        "slug": "listas_dicionarios",
        "title": "Listas e Dicionários",
        "icon": "📋",
        "description": "Aprenda a trabalhar com coleções de dados: listas ordenadas e dicionários chave-valor.",
        "content": """
<h2>Listas</h2>
<p>Uma lista armazena múltiplos valores em uma sequência ordenada.</p>
<pre><code>numeros = [1, 2, 3, 4, 5]
frutas = ["maçã", "banana", "uva"]
mista = [42, "texto", True, 3.14]</code></pre>

<h3>Operações com listas</h3>
<ul>
  <li><code>lista[0]</code> — acessa elemento (índice começa em 0)</li>
  <li><code>lista[-1]</code> — último elemento</li>
  <li><code>lista[1:3]</code> — fatiamento (slice)</li>
  <li><code>lista.append(x)</code> — adiciona ao final</li>
  <li><code>lista.insert(i, x)</code> — insere na posição i</li>
  <li><code>lista.remove(x)</code> — remove primeira ocorrência</li>
  <li><code>lista.pop()</code> — remove e retorna o último</li>
  <li><code>lista.sort()</code> — ordena</li>
  <li><code>len(lista)</code> — tamanho</li>
  <li><code>x in lista</code> — verifica se x está na lista</li>
</ul>

<h2>Dicionários</h2>
<p>Armazena pares <strong>chave: valor</strong>. Ideal para dados estruturados.</p>
<pre><code>pessoa = {"nome": "Ana", "idade": 25, "cidade": "SP"}</code></pre>

<h3>Operações com dicionários</h3>
<ul>
  <li><code>d["chave"]</code> — acessa valor pela chave</li>
  <li><code>d.get("chave", padrão)</code> — acessa sem erro se não existir</li>
  <li><code>d["chave"] = valor</code> — adiciona/atualiza</li>
  <li><code>d.keys()</code> — todas as chaves</li>
  <li><code>d.values()</code> — todos os valores</li>
  <li><code>d.items()</code> — pares (chave, valor)</li>
  <li><code>"chave" in d</code> — verifica se chave existe</li>
</ul>
""",
        "code_example": """# ═══════════════════════════════════════
# Módulo 5 — Listas e Dicionários
# ═══════════════════════════════════════

# ── LISTAS ──
frutas = ["maçã", "banana", "uva", "morango"]
print(frutas[0])      # maçã (primeiro)
print(frutas[-1])     # morango (último)
print(frutas[1:3])    # ['banana', 'uva']

frutas.append("abacaxi")
print(f"Com abacaxi: {frutas}")

frutas.remove("banana")
print(f"Sem banana: {frutas}")

numeros = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"Ordenado: {sorted(numeros)}")
print(f"Max: {max(numeros)}, Min: {min(numeros)}, Soma: {sum(numeros)}")

# ── Iterando ──
print("\\nFrutas disponíveis:")
for i, fruta in enumerate(frutas, 1):
    print(f"  {i}. {fruta}")

# ── DICIONÁRIOS ──
aluno = {
    "nome": "Carlos",
    "idade": 22,
    "notas": [8.5, 9.0, 7.5],
    "ativo": True
}
print(f"\\nAluno: {aluno['nome']}")
print(f"Média: {sum(aluno['notas'])/len(aluno['notas']):.1f}")

# Iterando dicionário
print("\\nDados do aluno:")
for chave, valor in aluno.items():
    print(f"  {chave}: {valor}")
""",
        "exercises": [
            {
                "id": "ex_5_1",
                "title": "Operações com Lista",
                "difficulty": "fácil",
                "description": "Com a lista <code>[10, 20, 30, 40, 50]</code>, imprima:\n<pre>Primeiro: 10\nÚltimo: 50\nTotal: 5\nSoma: 150</pre>",
                "starter_code": "numeros = [10, 20, 30, 40, 50]\n# Acesse e imprima as informações pedidas\n",
                "tests": [{"append_code": "", "inputs": [], "expected": "Primeiro: 10\nÚltimo: 50\nTotal: 5\nSoma: 150\n"}],
                "hints": [
                    "<code>numeros[0]</code> acessa o primeiro elemento",
                    "<code>numeros[-1]</code> acessa o último",
                    "<code>len()</code> retorna o tamanho, <code>sum()</code> a soma"
                ],
                "solution": "numeros = [10, 20, 30, 40, 50]\nprint(f\"Primeiro: {numeros[0]}\")\nprint(f\"Último: {numeros[-1]}\")\nprint(f\"Total: {len(numeros)}\")\nprint(f\"Soma: {sum(numeros)}\")",
                "explanation": "Índices negativos contam a partir do final: <code>-1</code> é o último, <code>-2</code> o penúltimo, etc."
            },
            {
                "id": "ex_5_2",
                "title": "Dicionário Pessoal",
                "difficulty": "médio",
                "description": "Crie um dicionário <code>produto</code> com chaves 'nome', 'preco' e 'estoque', e imprima:\n<pre>Produto: Teclado\nPreço: R$ 150.00\nEstoque: 25 unidades</pre>",
                "starter_code": "# Crie o dicionário produto e imprima\n",
                "tests": [{"append_code": "", "inputs": [], "expected": "Produto: Teclado\nPreço: R$ 150.00\nEstoque: 25 unidades\n"}],
                "hints": [
                    "Crie: <code>produto = {\"nome\": \"Teclado\", ...}</code>",
                    "Acesse: <code>produto[\"nome\"]</code>",
                    "Para formatar preço: <code>f\"R$ {produto['preco']:.2f}\"</code>"
                ],
                "solution": "produto = {\"nome\": \"Teclado\", \"preco\": 150.00, \"estoque\": 25}\nprint(f\"Produto: {produto['nome']}\")\nprint(f\"Preço: R$ {produto['preco']:.2f}\")\nprint(f\"Estoque: {produto['estoque']} unidades\")",
                "explanation": "<code>:.2f</code> dentro de f-strings formata um número com 2 casas decimais."
            },
            {
                "id": "ex_5_3",
                "title": "Contagem de Palavras",
                "difficulty": "difícil",
                "description": "Conte quantas vezes cada palavra aparece e imprima em ordem alfabética:\n<pre>Input: ['python', 'java', 'python', 'c', 'java', 'python']</pre>\n<pre>c: 1\njava: 2\npython: 3</pre>",
                "starter_code": "palavras = ['python', 'java', 'python', 'c', 'java', 'python']\n# Conte as palavras usando um dicionário\n",
                "tests": [{"append_code": "", "inputs": [], "expected": "c: 1\njava: 2\npython: 3\n"}],
                "hints": [
                    "Use um dicionário vazio: <code>contagem = {}</code>",
                    "Para cada palavra: <code>contagem[p] = contagem.get(p, 0) + 1</code>",
                    "Para ordenar: <code>sorted(contagem.items())</code>"
                ],
                "solution": "palavras = ['python', 'java', 'python', 'c', 'java', 'python']\ncontagem = {}\nfor p in palavras:\n    contagem[p] = contagem.get(p, 0) + 1\nfor chave, valor in sorted(contagem.items()):\n    print(f\"{chave}: {valor}\")",
                "explanation": "<code>dict.get(chave, padrão)</code> retorna o valor se a chave existe, ou o padrão (0) se não existe — evitando KeyError."
            }
        ],
        "challenges": [
            {
                "id": "ch_5_1",
                "title": "Pilha (Stack)",
                "difficulty": "difícil",
                "description": "Implemente uma pilha com lista. Faça: push(1), push(2), push(3), pop(), imprima o topo.\n<pre>Empilhado: 1\nEmpilhado: 2\nEmpilhado: 3\nRemovido: 3\nTopo: 2</pre>",
                "starter_code": "pilha = []\n# Implemente push e pop com lista\n",
                "is_open": False,
                "tests": [{"append_code": "", "inputs": [], "expected": "Empilhado: 1\nEmpilhado: 2\nEmpilhado: 3\nRemovido: 3\nTopo: 2\n"}],
                "hints": [
                    "Push = <code>pilha.append(x)</code>",
                    "Pop = <code>pilha.pop()</code>",
                    "Topo = <code>pilha[-1]</code>"
                ],
                "solution": "pilha = []\nfor v in [1, 2, 3]:\n    pilha.append(v)\n    print(f\"Empilhado: {v}\")\nremovido = pilha.pop()\nprint(f\"Removido: {removido}\")\nprint(f\"Topo: {pilha[-1]}\")"
            }
        ]
    },

    # ─────────────────────────── MÓDULO 6 ───────────────────────────
    {
        "id": 6,
        "slug": "funcoes",
        "title": "Funções",
        "icon": "⚙️",
        "description": "Organize e reutilize código com funções — blocos nomeados que executam tarefas específicas.",
        "content": """
<h2>O que são funções?</h2>
<p>Funções são blocos de código reutilizáveis que realizam uma tarefa específica. Elas tornam o código mais organizado, legível e fácil de manter.</p>

<h3>Definindo funções</h3>
<pre><code>def nome_da_funcao(parametro1, parametro2):
    # corpo da função
    return resultado</code></pre>

<h3>Tipos de parâmetros</h3>
<ul>
  <li><strong>Posicionais:</strong> <code>def soma(a, b)</code></li>
  <li><strong>Com padrão:</strong> <code>def saudar(nome, msg="Olá")</code></li>
  <li><strong>*args:</strong> aceita qualquer número de argumentos posicionais</li>
  <li><strong>**kwargs:</strong> aceita qualquer número de argumentos nomeados</li>
</ul>

<h3>Escopo de variáveis</h3>
<p>Variáveis criadas dentro de uma função são <strong>locais</strong> — só existem enquanto a função está executando.</p>

<h3>Lambda (funções anônimas)</h3>
<p>Funções de uma linha para uso rápido:</p>
<pre><code>dobrar = lambda x: x * 2
quadrado = lambda x: x ** 2</code></pre>

<h3>Boas práticas</h3>
<ul>
  <li>Nome descritivo (verbo + substantivo): <code>calcular_area()</code></li>
  <li>Uma função = uma responsabilidade</li>
  <li>Docstring para documentar: <code>\'\'\'Descrição da função\'\'\'</code></li>
</ul>
""",
        "code_example": """# ═══════════════════════════════════════
# Módulo 6 — Funções
# ═══════════════════════════════════════

# ── Função básica ──
def saudar(nome):
    return f"Olá, {nome}!"

print(saudar("Maria"))
print(saudar("Python"))

# ── Parâmetro com valor padrão ──
def apresentar(nome, cargo="Estudante"):
    return f"{nome} — {cargo}"

print(apresentar("Carlos"))
print(apresentar("Ana", "Desenvolvedora"))

# ── Múltiplos retornos ──
def calcular(a, b):
    return a + b, a - b, a * b

soma, dif, prod = calcular(10, 3)
print(f"Soma: {soma}, Diferença: {dif}, Produto: {prod}")

# ── *args (quantidade variável de argumentos) ──
def somar_tudo(*numeros):
    return sum(numeros)

print(somar_tudo(1, 2, 3))        # 6
print(somar_tudo(10, 20, 30, 40)) # 100

# ── Lambda ──
dobrar = lambda x: x * 2
quadrado = lambda x: x ** 2

print(list(map(dobrar, [1, 2, 3, 4, 5])))     # [2, 4, 6, 8, 10]
print(list(filter(lambda x: x % 2 == 0, range(10))))  # pares

# ── Função recursiva ──
def fatorial(n):
    if n <= 1:
        return 1
    return n * fatorial(n - 1)

print(f"5! = {fatorial(5)}")   # 120
""",
        "exercises": [
            {
                "id": "ex_6_1",
                "title": "Função de Saudação",
                "difficulty": "fácil",
                "description": "Crie uma função <code>saudar(nome)</code> que retorne <code>\"Olá, {nome}!\"</code> e imprima:\n<pre>Olá, Ana!\nOlá, João!</pre>",
                "starter_code": "# Defina a função saudar e chame-a duas vezes\ndef saudar(nome):\n    pass  # substitua por seu código\n",
                "tests": [{"append_code": "print(saudar('Ana'))\nprint(saudar('João'))", "inputs": [], "expected": "Olá, Ana!\nOlá, João!\n"}],
                "hints": [
                    "Use <code>return f\"Olá, {nome}!\"</code>",
                    "Após definir a função, chame com <code>print(saudar(\"Ana\"))</code>"
                ],
                "solution": "def saudar(nome):\n    return f\"Olá, {nome}!\"",
                "explanation": "A função recebe um parâmetro e retorna um valor usando <code>return</code>. O valor retornado é passado para <code>print()</code>."
            },
            {
                "id": "ex_6_2",
                "title": "Área do Círculo",
                "difficulty": "médio",
                "description": "Crie <code>area_circulo(raio)</code> usando <code>math.pi</code> e imprima:\n<pre>Área com raio 5: 78.54</pre>",
                "starter_code": "import math\n\ndef area_circulo(raio):\n    pass  # calcule e retorne a área\n",
                "tests": [{"append_code": "resultado = area_circulo(5)\nprint(f\"Área com raio 5: {resultado:.2f}\")", "inputs": [], "expected": "Área com raio 5: 78.54\n"}],
                "hints": [
                    "Fórmula: <code>math.pi * raio ** 2</code>",
                    "Retorne o resultado com <code>return</code>"
                ],
                "solution": "import math\n\ndef area_circulo(raio):\n    return math.pi * raio ** 2",
                "explanation": "<code>math.pi</code> fornece o valor de π com alta precisão. <code>:.2f</code> na f-string formata com 2 casas decimais."
            },
            {
                "id": "ex_6_3",
                "title": "Fibonacci",
                "difficulty": "difícil",
                "description": "Crie <code>fibonacci(n)</code> que retorne os primeiros n números de Fibonacci em uma lista. Para n=7:\n<pre>[0, 1, 1, 2, 3, 5, 8]</pre>",
                "starter_code": "def fibonacci(n):\n    pass  # retorne lista com n primeiros de Fibonacci\n",
                "tests": [{"append_code": "print(fibonacci(7))", "inputs": [], "expected": "[0, 1, 1, 2, 3, 5, 8]\n"}],
                "hints": [
                    "Comece com <code>seq = [0, 1]</code>",
                    "Cada próximo elemento é a soma dos dois anteriores: <code>seq[-1] + seq[-2]</code>",
                    "Use um loop para gerar os elementos restantes"
                ],
                "solution": "def fibonacci(n):\n    if n <= 0:\n        return []\n    if n == 1:\n        return [0]\n    seq = [0, 1]\n    while len(seq) < n:\n        seq.append(seq[-1] + seq[-2])\n    return seq",
                "explanation": "Fibonacci: cada número é a soma dos dois anteriores. <code>seq[-1]</code> e <code>seq[-2]</code> acessam os dois últimos elementos, tornando o código elegante."
            }
        ],
        "challenges": [
            {
                "id": "ch_6_1",
                "title": "Decorador de Texto",
                "difficulty": "difícil",
                "description": "Crie <code>decorar(texto, char='*', largura=20)</code> que centralize o texto entre caracteres. Resultado para <code>decorar('Python')</code>:\n<pre>****** Python ******</pre>",
                "starter_code": "def decorar(texto, char='*', largura=20):\n    pass\n",
                "is_open": False,
                "tests": [{"append_code": "print(decorar('Python'))", "inputs": [], "expected": "****** Python ******\n"}],
                "hints": [
                    "Total de chars = largura - len(texto) - 2 (espaços)",
                    "Cada lado = total // 2",
                    "Resultado: <code>char * cada_lado + \" \" + texto + \" \" + char * cada_lado</code>"
                ],
                "solution": "def decorar(texto, char='*', largura=20):\n    total = largura - len(texto) - 2\n    cada = total // 2\n    return char * cada + ' ' + texto + ' ' + char * cada"
            }
        ]
    },

    # ─────────────────────────── MÓDULO 7 ───────────────────────────
    {
        "id": 7,
        "slug": "poo",
        "title": "Programação Orientada a Objetos",
        "icon": "🏗️",
        "description": "Modele o mundo real com classes e objetos — o paradigma mais usado em Python profissional.",
        "content": """
<h2>Programação Orientada a Objetos (POO)</h2>
<p>POO organiza o código em <strong>objetos</strong> que combinam dados (atributos) e comportamentos (métodos).</p>

<h3>Conceitos fundamentais</h3>
<ul>
  <li><strong>Classe</strong> — o molde/blueprint para criar objetos</li>
  <li><strong>Objeto (instância)</strong> — uma criação específica da classe</li>
  <li><strong>Atributo</strong> — dado armazenado no objeto</li>
  <li><strong>Método</strong> — função que pertence à classe</li>
</ul>

<h3>Criando uma classe</h3>
<pre><code>class NomeDaClasse:
    def __init__(self, parametros):
        self.atributo = valor   # atributo de instância
    
    def meu_metodo(self):
        return self.atributo</code></pre>

<h3>__init__ e self</h3>
<ul>
  <li><code>__init__</code> é o <strong>construtor</strong> — chamado ao criar o objeto</li>
  <li><code>self</code> representa o próprio objeto — sempre é o primeiro parâmetro</li>
</ul>

<h3>Herança</h3>
<p>Uma classe pode herdar de outra, reutilizando e estendendo seu comportamento:</p>
<pre><code>class Animal:
    def falar(self):
        return "..."

class Cachorro(Animal):
    def falar(self):
        return "Au au!"</code></pre>

<h3>Encapsulamento</h3>
<p>Convenção: atributos com <code>_</code> são "protegidos", com <code>__</code> são "privados".</p>
""",
        "code_example": """# ═══════════════════════════════════════
# Módulo 7 — POO
# ═══════════════════════════════════════

class ContaBancaria:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self._saldo = saldo       # atributo protegido
    
    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
            print(f"Depósito de R${valor:.2f}. Saldo: R${self._saldo:.2f}")
    
    def sacar(self, valor):
        if valor > self._saldo:
            print("Saldo insuficiente!")
        else:
            self._saldo -= valor
            print(f"Saque de R${valor:.2f}. Saldo: R${self._saldo:.2f}")
    
    def ver_saldo(self):
        return f"Conta de {self.titular}: R${self._saldo:.2f}"
    
    def __str__(self):  # representação textual
        return self.ver_saldo()

# ── Herança ──
class ContaPoupanca(ContaBancaria):
    def __init__(self, titular, taxa=0.005):
        super().__init__(titular)
        self.taxa = taxa
    
    def aplicar_rendimento(self):
        rendimento = self._saldo * self.taxa
        self._saldo += rendimento
        print(f"Rendimento: R${rendimento:.2f}")

# ── Usando as classes ──
conta = ContaBancaria("Carlos", 1000)
conta.depositar(500)
conta.sacar(200)
print(conta)

poupanca = ContaPoupanca("Maria", taxa=0.01)
poupanca.depositar(2000)
poupanca.aplicar_rendimento()
print(poupanca)
""",
        "exercises": [
            {
                "id": "ex_7_1",
                "title": "Classe Pessoa",
                "difficulty": "fácil",
                "description": "Crie uma classe <code>Pessoa</code> com atributos <code>nome</code> e <code>idade</code>, e método <code>apresentar()</code>. O teste chamará:\n<pre>p = Pessoa('Ana', 30)\nprint(p.apresentar())</pre>\nSaída esperada:\n<pre>Olá, sou Ana e tenho 30 anos.</pre>",
                "starter_code": "class Pessoa:\n    def __init__(self, nome, idade):\n        pass  # inicialize os atributos\n    \n    def apresentar(self):\n        pass  # retorne a string de apresentação\n",
                "tests": [{"append_code": "p = Pessoa('Ana', 30)\nprint(p.apresentar())", "inputs": [], "expected": "Olá, sou Ana e tenho 30 anos.\n"}],
                "hints": [
                    "No <code>__init__</code>: <code>self.nome = nome</code>",
                    "No método: <code>return f\"Olá, sou {self.nome}...\"</code>"
                ],
                "solution": "class Pessoa:\n    def __init__(self, nome, idade):\n        self.nome = nome\n        self.idade = idade\n    \n    def apresentar(self):\n        return f\"Olá, sou {self.nome} e tenho {self.idade} anos.\"",
                "explanation": "O <code>__init__</code> é chamado automaticamente quando você cria um objeto com <code>Pessoa('Ana', 30)</code>. Os atributos guardados com <code>self.</code> ficam disponíveis em todos os métodos."
            },
            {
                "id": "ex_7_2",
                "title": "Herança: Animal e Cachorro",
                "difficulty": "médio",
                "description": "Crie <code>Animal</code> com <code>nome</code> e <code>falar()</code> retornando '...', e <code>Cachorro(Animal)</code> sobrescrevendo <code>falar()</code> com 'Au au!'.\n<pre>a = Animal('Gato')\nd = Cachorro('Rex')\nprint(a.nome, a.falar())\nprint(d.nome, d.falar())</pre>\nSaída:\n<pre>Gato ...\nRex Au au!</pre>",
                "starter_code": "class Animal:\n    def __init__(self, nome):\n        pass\n    def falar(self):\n        pass\n\nclass Cachorro(Animal):\n    def falar(self):\n        pass\n",
                "tests": [{"append_code": "a = Animal('Gato')\nd = Cachorro('Rex')\nprint(a.nome, a.falar())\nprint(d.nome, d.falar())", "inputs": [], "expected": "Gato ...\nRex Au au!\n"}],
                "hints": [
                    "Animal.__init__ seta <code>self.nome = nome</code>",
                    "Cachorro herda de Animal: <code>class Cachorro(Animal):</code>",
                    "Sobrescreva apenas o método <code>falar()</code> em Cachorro"
                ],
                "solution": "class Animal:\n    def __init__(self, nome):\n        self.nome = nome\n    def falar(self):\n        return '...'\n\nclass Cachorro(Animal):\n    def falar(self):\n        return 'Au au!'",
                "explanation": "Herança: <code>Cachorro</code> herda <code>__init__</code> e <code>nome</code> de <code>Animal</code> sem precisar redefinir. Sobrescrever (override) um método substitui apenas o comportamento diferente."
            }
        ],
        "challenges": [
            {
                "id": "ch_7_1",
                "title": "Inventário",
                "difficulty": "difícil",
                "description": "Crie classe <code>Inventario</code> com: adicionar item, remover item e listar itens ordenados. Teste:\n<code>inv.adicionar('Mouse'); inv.adicionar('Teclado'); inv.remover('Mouse'); print(inv.listar())</code>\n<pre>['Teclado']</pre>",
                "starter_code": "class Inventario:\n    def __init__(self):\n        self.itens = []\n    \n    def adicionar(self, item):\n        pass\n    \n    def remover(self, item):\n        pass\n    \n    def listar(self):\n        pass\n",
                "is_open": False,
                "tests": [{"append_code": "inv = Inventario()\ninv.adicionar('Mouse')\ninv.adicionar('Teclado')\ninv.remover('Mouse')\nprint(inv.listar())", "inputs": [], "expected": "['Teclado']\n"}],
                "hints": [
                    "adicionar: <code>self.itens.append(item)</code>",
                    "remover: <code>self.itens.remove(item)</code>",
                    "listar: <code>return sorted(self.itens)</code>"
                ],
                "solution": "class Inventario:\n    def __init__(self):\n        self.itens = []\n    def adicionar(self, item):\n        self.itens.append(item)\n    def remover(self, item):\n        if item in self.itens:\n            self.itens.remove(item)\n    def listar(self):\n        return sorted(self.itens)"
            }
        ]
    },

    # ─────────────────────────── MÓDULO 8 ───────────────────────────
    {
        "id": 8,
        "slug": "arquivos",
        "title": "Manipulação de Arquivos",
        "icon": "📁",
        "description": "Aprenda a ler e escrever arquivos de texto, CSV e JSON — essencial para qualquer aplicação real.",
        "content": """
<h2>Trabalhando com Arquivos</h2>
<p>Python torna simples a leitura e escrita de arquivos. Use sempre o gerenciador de contexto <code>with</code>.</p>

<h3>Abrindo arquivos</h3>
<pre><code>with open("arquivo.txt", modo) as f:
    # trabalhe com o arquivo aqui
# arquivo é fechado automaticamente</code></pre>

<h3>Modos de abertura</h3>
<table style="width:100%; border-collapse:collapse; margin:10px 0;">
  <tr style="background:#2a2a3e"><th>Modo</th><th>Descrição</th></tr>
  <tr><td><code>'r'</code></td><td>Leitura (padrão) — arquivo deve existir</td></tr>
  <tr style="background:#2a2a3e"><td><code>'w'</code></td><td>Escrita — cria ou sobrescreve</td></tr>
  <tr><td><code>'a'</code></td><td>Append — adiciona ao final</td></tr>
  <tr style="background:#2a2a3e"><td><code>'r+'</code></td><td>Leitura e escrita</td></tr>
</table>

<h3>Métodos de leitura</h3>
<ul>
  <li><code>f.read()</code> — lê o arquivo inteiro como string</li>
  <li><code>f.readlines()</code> — lê todas as linhas em uma lista</li>
  <li><code>for linha in f:</code> — itera linha por linha (eficiente)</li>
</ul>

<h3>JSON com Python</h3>
<pre><code>import json
# Escrever JSON
json.dump(dados, arquivo, indent=2)
# Ler JSON
dados = json.load(arquivo)
# String → objeto: json.loads(string)
# Objeto → string: json.dumps(objeto)</code></pre>

<h3>io.StringIO — arquivo em memória</h3>
<p>Para testes, use <code>io.StringIO</code> para simular arquivos sem criar arquivos reais.</p>
""",
        "code_example": """# ═══════════════════════════════════════
# Módulo 8 — Manipulação de Arquivos
# ═══════════════════════════════════════
import io
import json

# ── Simulando arquivo com StringIO ──
conteudo = "Python\\nJava\\nC++\\nJavaScript"
arquivo_virtual = io.StringIO(conteudo)

print("Lendo linha a linha:")
for linha in arquivo_virtual:
    print(f"  → {linha.strip()}")

# ── JSON ──
dados = {
    "alunos": [
        {"nome": "Ana", "nota": 9.5},
        {"nome": "Carlos", "nota": 8.0},
        {"nome": "Maria", "nota": 7.5}
    ],
    "turma": "Python Avançado",
    "ano": 2024
}

# Converter para string JSON
json_str = json.dumps(dados, indent=2, ensure_ascii=False)
print("\\nDados em JSON:")
print(json_str[:100] + "...")  # primeiros 100 chars

# Converter string JSON de volta para objeto
dados_lidos = json.loads(json_str)
print(f"\\nTurma: {dados_lidos['turma']}")
print("Alunos com nota >= 8.5:")
for aluno in dados_lidos["alunos"]:
    if aluno["nota"] >= 8.5:
        print(f"  {aluno['nome']}: {aluno['nota']}")

# ── Parsing simples de CSV ──
csv_dados = "nome,idade,cidade\\nAna,25,SP\\nBruno,30,RJ\\nCarla,22,BH"
linhas = csv_dados.strip().split("\\n")
cabecalho = linhas[0].split(",")
print(f"\\nColunas: {cabecalho}")
for linha in linhas[1:]:
    valores = linha.split(",")
    registro = dict(zip(cabecalho, valores))
    print(f"  {registro}")
""",
        "exercises": [
            {
                "id": "ex_8_1",
                "title": "Processar String como Arquivo",
                "difficulty": "médio",
                "description": "Use <code>io.StringIO</code> para ler o texto abaixo linha a linha, e imprima cada linha numerada:\n<pre>1: Python\n2: Java\n3: Rust</pre>",
                "starter_code": "import io\ntexto = 'Python\\nJava\\nRust'\narquivo = io.StringIO(texto)\n# Leia linha a linha e numere\n",
                "tests": [{"append_code": "", "inputs": [], "expected": "1: Python\n2: Java\n3: Rust\n"}],
                "hints": [
                    "Use <code>enumerate(arquivo, 1)</code> para enumerar a partir de 1",
                    "Use <code>.strip()</code> para remover o \\n no final de cada linha"
                ],
                "solution": "import io\ntexto = 'Python\\nJava\\nRust'\narquivo = io.StringIO(texto)\nfor i, linha in enumerate(arquivo, 1):\n    print(f\"{i}: {linha.strip()}\")",
                "explanation": "<code>enumerate(iterável, início)</code> retorna pares (índice, valor). <code>strip()</code> remove espaços e quebras de linha."
            },
            {
                "id": "ex_8_2",
                "title": "JSON: Parse e Acesso",
                "difficulty": "médio",
                "description": "Parse o JSON abaixo e imprima o nome e e-mail de cada usuário:\n<pre>Ana - ana@email.com\nBruno - bruno@email.com</pre>",
                "starter_code": "import json\ndados_json = '{\"usuarios\": [{\"nome\": \"Ana\", \"email\": \"ana@email.com\"}, {\"nome\": \"Bruno\", \"email\": \"bruno@email.com\"}]}'\n# Parse o JSON e imprima\n",
                "tests": [{"append_code": "", "inputs": [], "expected": "Ana - ana@email.com\nBruno - bruno@email.com\n"}],
                "hints": [
                    "Use <code>json.loads(dados_json)</code> para parsear",
                    "Acesse <code>dados['usuarios']</code> e itere"
                ],
                "solution": "import json\ndados_json = '{\"usuarios\": [{\"nome\": \"Ana\", \"email\": \"ana@email.com\"}, {\"nome\": \"Bruno\", \"email\": \"bruno@email.com\"}]}'\ndados = json.loads(dados_json)\nfor u in dados['usuarios']:\n    print(f\"{u['nome']} - {u['email']}\")",
                "explanation": "<code>json.loads()</code> converte uma string JSON em um dicionário/lista Python. <code>json.dumps()</code> faz o inverso."
            }
        ],
        "challenges": [
            {
                "id": "ch_8_1",
                "title": "Analisador de CSV",
                "difficulty": "difícil",
                "description": "Parse o CSV: <code>\"produto,preco,qtd\\nLaptop,3500,5\\nMouse,80,20\\nTeclado,150,15\"</code> e imprima o produto mais caro e o total em estoque (soma de qtd).\n<pre>Mais caro: Laptop (R$ 3500.0)\nTotal em estoque: 40 itens</pre>",
                "starter_code": "csv_texto = 'produto,preco,qtd\\nLaptop,3500,5\\nMouse,80,20\\nTeclado,150,15'\n# Analise o CSV\n",
                "is_open": False,
                "tests": [{"append_code": "", "inputs": [], "expected": "Mais caro: Laptop (R$ 3500.0)\nTotal em estoque: 40 itens\n"}],
                "hints": [
                    "Divida por \\n e depois cada linha por ,",
                    "Converta preco e qtd para números com float() e int()",
                    "Use max() com key= para encontrar o mais caro"
                ],
                "solution": "csv_texto = 'produto,preco,qtd\\nLaptop,3500,5\\nMouse,80,20\\nTeclado,150,15'\nlinhas = csv_texto.strip().split('\\n')\ncabecalho = linhas[0].split(',')\nprodutos = []\nfor linha in linhas[1:]:\n    v = linha.split(',')\n    produtos.append({'produto': v[0], 'preco': float(v[1]), 'qtd': int(v[2])})\nmais_caro = max(produtos, key=lambda p: p['preco'])\ntotal = sum(p['qtd'] for p in produtos)\nprint(f\"Mais caro: {mais_caro['produto']} (R$ {mais_caro['preco']})\")\nprint(f\"Total em estoque: {total} itens\")"
            }
        ]
    },

    # ─────────────────────────── MÓDULO 9 ───────────────────────────
    {
        "id": 9,
        "slug": "bibliotecas",
        "title": "Bibliotecas Úteis",
        "icon": "📚",
        "description": "Explore bibliotecas padrão do Python: math, random, datetime, collections e mais.",
        "content": """
<h2>Bibliotecas da Biblioteca Padrão</h2>
<p>Python vem com centenas de bibliotecas prontas. Aqui estão as mais usadas no dia a dia.</p>

<h3>math — Matemática</h3>
<pre><code>import math
math.sqrt(16)      # 4.0 — raiz quadrada
math.pi            # 3.14159...
math.floor(3.7)    # 3 — arredonda para baixo
math.ceil(3.2)     # 4 — arredonda para cima
math.log(100, 10)  # 2.0 — logaritmo</code></pre>

<h3>random — Aleatoriedade</h3>
<pre><code>import random
random.random()           # float entre 0 e 1
random.randint(1, 10)     # int entre 1 e 10
random.choice([1,2,3])    # elemento aleatório da lista
random.shuffle(lista)     # embaralha in-place
random.sample(lista, k)   # k elementos únicos</code></pre>

<h3>datetime — Datas e Horas</h3>
<pre><code>from datetime import datetime, date, timedelta
hoje = date.today()
agora = datetime.now()
delta = timedelta(days=30)
futuro = hoje + delta</code></pre>

<h3>collections — Coleções Especiais</h3>
<pre><code>from collections import Counter, defaultdict, deque
Counter([1,1,2,3,3,3])  # Counter({3:3, 1:2, 2:1})
defaultdict(list)        # dict que cria lista para chaves novas</code></pre>

<h3>itertools — Iteradores Poderosos</h3>
<pre><code>import itertools
list(itertools.combinations([1,2,3], 2))  # [(1,2),(1,3),(2,3)]
list(itertools.permutations([1,2,3], 2))  # todas permutações</code></pre>
""",
        "code_example": """# ═══════════════════════════════════════
# Módulo 9 — Bibliotecas Úteis
# ═══════════════════════════════════════
import math
import random
from datetime import date, timedelta
from collections import Counter

# ── math ──
print("=== MATH ===")
print(f"√144 = {math.sqrt(144)}")
print(f"π = {math.pi:.4f}")
print(f"ceil(3.2) = {math.ceil(3.2)}")
print(f"floor(3.9) = {math.floor(3.9)}")
print(f"log10(1000) = {math.log10(1000)}")

# ── random ──
print("\\n=== RANDOM ===")
random.seed(42)  # seed para resultados reproduzíveis
print(f"Número aleatório (1-10): {random.randint(1, 10)}")
print(f"Float aleatório: {random.random():.3f}")
opcoes = ["Python", "Java", "C++", "Rust"]
print(f"Linguagem sorteada: {random.choice(opcoes)}")

# ── datetime ──
print("\\n=== DATETIME ===")
hoje = date.today()
print(f"Hoje: {hoje}")
print(f"Daqui a 30 dias: {hoje + timedelta(days=30)}")
print(f"Dia da semana: {hoje.strftime('%A')}")

# ── collections.Counter ──
print("\\n=== COUNTER ===")
texto = "programacao em python"
freq = Counter(texto.replace(" ", ""))
print(f"3 letras mais comuns: {freq.most_common(3)}")

# ── List comprehension avançado ──
print("\\n=== LIST COMPREHENSION ===")
quadrados_pares = [x**2 for x in range(1, 11) if x % 2 == 0]
print(f"Quadrados pares: {quadrados_pares}")
""",
        "exercises": [
            {
                "id": "ex_9_1",
                "title": "Calculadora com math",
                "difficulty": "fácil",
                "description": "Use <code>math</code> para imprimir:\n<pre>Raiz de 256: 16.0\nLog base 2 de 64: 6.0\nSeno de 90°: 1.0</pre>",
                "starter_code": "import math\n# Use math para calcular\n",
                "tests": [{"append_code": "", "inputs": [], "expected": "Raiz de 256: 16.0\nLog base 2 de 64: 6.0\nSeno de 90°: 1.0\n"}],
                "hints": [
                    "<code>math.sqrt(256)</code> para raiz",
                    "<code>math.log(64, 2)</code> para log base 2",
                    "<code>round(math.sin(math.radians(90)), 1)</code> para seno de 90°"
                ],
                "solution": "import math\nprint(f\"Raiz de 256: {math.sqrt(256)}\")\nprint(f\"Log base 2 de 64: {math.log(64, 2)}\")\nprint(f\"Seno de 90°: {round(math.sin(math.radians(90)), 1)}\")",
                "explanation": "<code>math.radians()</code> converte graus para radianos. As funções trigonométricas de Python trabalham com radianos."
            },
            {
                "id": "ex_9_2",
                "title": "Análise de Frequência",
                "difficulty": "médio",
                "description": "Use <code>Counter</code> para encontrar as 3 palavras mais comuns:\n<pre>python: 3\njava: 2\nc: 1</pre>",
                "starter_code": "from collections import Counter\npalavras = ['python','java','python','c','java','python','rust']\n# Use Counter para análise\n",
                "tests": [{"append_code": "", "inputs": [], "expected": "python: 3\njava: 2\nc: 1\n"}],
                "hints": [
                    "<code>c = Counter(palavras)</code>",
                    "<code>c.most_common(3)</code> retorna os 3 mais comuns",
                    "Itere o resultado para imprimir"
                ],
                "solution": "from collections import Counter\npalavras = ['python','java','python','c','java','python','rust']\nc = Counter(palavras)\nfor palavra, freq in c.most_common(3):\n    print(f\"{palavra}: {freq}\")",
                "explanation": "<code>Counter.most_common(n)</code> retorna os n elementos mais frequentes como lista de tuplas (elemento, contagem)."
            }
        ],
        "challenges": [
            {
                "id": "ch_9_1",
                "title": "Gerador de Senhas",
                "difficulty": "difícil",
                "description": "Use <code>random</code> e <code>string</code> para gerar uma senha aleatória com seed(0):\n<pre>Senha: &lt;8 caracteres alfanuméricos&gt;</pre>Deve ter exatamente 8 caracteres, letras e números.",
                "starter_code": "import random\nimport string\nrandom.seed(0)\n# Gere uma senha de 8 caracteres\n",
                "is_open": False,
                "tests": [{"append_code": "", "inputs": [], "expected": "Senha: WKJIFuAc\n"}],
                "hints": [
                    "<code>string.ascii_letters + string.digits</code> = todos os caracteres",
                    "<code>random.choices(chars, k=8)</code> escolhe 8 caracteres",
                    "<code>''.join(lista)</code> une a lista em string"
                ],
                "solution": "import random\nimport string\nrandom.seed(0)\nchars = string.ascii_letters + string.digits\nsenha = ''.join(random.choices(chars, k=8))\nprint(f\"Senha: {senha}\")"
            }
        ]
    }
]

# ─────────────────────────── PROJETOS PRÁTICOS ───────────────────────────

PROJECTS = [
    {
        "id": "proj_calculadora",
        "title": "Calculadora",
        "icon": "🧮",
        "description": "Crie uma calculadora funcional com as quatro operações e tratamento de erros.",
        "difficulty": "iniciante",
        "estimated_time": "30 min",
        "starter_code": """# ═══════════════════════════════════════
# PROJETO 1 — Calculadora
# ═══════════════════════════════════════
# Complete as funções e o programa principal

def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Erro: divisão por zero!"
    return a / b

def calcular(a, operacao, b):
    \"\"\"
    Executa a operação entre a e b.
    operacao pode ser: '+', '-', '*', '/'
    \"\"\"
    operacoes = {
        '+': somar,
        '-': subtrair,
        '*': multiplicar,
        '/': dividir
    }
    if operacao not in operacoes:
        return f"Operação '{operacao}' inválida!"
    return operacoes[operacao](a, b)

# ── Teste sua calculadora ──
print(calcular(10, '+', 5))    # 15
print(calcular(10, '-', 3))    # 7
print(calcular(4,  '*', 6))    # 24
print(calcular(15, '/', 4))    # 3.75
print(calcular(10, '/', 0))    # Erro: divisão por zero!
print(calcular(5,  '%', 2))    # Operação '%' inválida!
""",
        "steps": [
            "Implemente as funções somar, subtrair, multiplicar e dividir",
            "Adicione a função calcular() que recebe a, operação e b",
            "Trate o caso de divisão por zero",
            "Adicione suporte a operações extras (% e **)",
            "Crie um histórico de operações"
        ]
    },
    {
        "id": "proj_cadastro",
        "title": "Sistema de Cadastro",
        "icon": "👥",
        "description": "Sistema de cadastro de pessoas com busca, listagem e remoção.",
        "difficulty": "intermediário",
        "estimated_time": "45 min",
        "starter_code": """# ═══════════════════════════════════════
# PROJETO 2 — Sistema de Cadastro
# ═══════════════════════════════════════

class SistemaCadastro:
    def __init__(self):
        self.contatos = {}
    
    def cadastrar(self, nome, email, telefone):
        \"\"\"Cadastra um novo contato\"\"\"
        if email in self.contatos:
            return f"Email '{email}' já cadastrado!"
        self.contatos[email] = {
            "nome": nome,
            "email": email,
            "telefone": telefone
        }
        return f"✅ {nome} cadastrado com sucesso!"
    
    def buscar(self, email):
        \"\"\"Busca por email\"\"\"
        contato = self.contatos.get(email)
        if contato:
            return f"Nome: {contato['nome']} | Tel: {contato['telefone']}"
        return f"Contato '{email}' não encontrado."
    
    def remover(self, email):
        \"\"\"Remove um contato\"\"\"
        if email in self.contatos:
            nome = self.contatos.pop(email)["nome"]
            return f"🗑️ {nome} removido."
        return "Contato não encontrado."
    
    def listar_todos(self):
        \"\"\"Lista todos os contatos em ordem alfabética\"\"\"
        if not self.contatos:
            return "Nenhum contato cadastrado."
        resultado = []
        for c in sorted(self.contatos.values(), key=lambda x: x["nome"]):
            resultado.append(f"  {c['nome']} <{c['email']}> | {c['telefone']}")
        return "\\n".join(resultado)

# ── Teste o sistema ──
sistema = SistemaCadastro()
print(sistema.cadastrar("Ana Silva",   "ana@email.com",    "(11) 99999-1111"))
print(sistema.cadastrar("Bruno Costa", "bruno@email.com",  "(21) 88888-2222"))
print(sistema.cadastrar("Carla Lima",  "carla@email.com",  "(31) 77777-3333"))
print(sistema.cadastrar("Ana Silva",   "ana@email.com",    "(11) 11111-0000"))  # duplicado

print("\\n📋 Todos os contatos:")
print(sistema.listar_todos())

print("\\n🔍 Busca:")
print(sistema.buscar("bruno@email.com"))
print(sistema.buscar("invalido@x.com"))

print("\\n🗑️ Remoção:")
print(sistema.remover("ana@email.com"))
print("\\n📋 Após remoção:")
print(sistema.listar_todos())
""",
        "steps": [
            "Implemente o método cadastrar com validação de duplicatas",
            "Implemente buscar por email",
            "Implemente remover contato",
            "Adicione busca por nome (parcial)",
            "Adicione exportação para JSON"
        ]
    },
    {
        "id": "proj_jogo",
        "title": "Jogo de Advinhação",
        "icon": "🎮",
        "description": "Jogo de adivinhar o número com dicas e placar de pontuação.",
        "difficulty": "iniciante",
        "estimated_time": "30 min",
        "starter_code": """# ═══════════════════════════════════════
# PROJETO 3 — Jogo de Adivinhação
# ═══════════════════════════════════════
import random

def jogar_rodada(minimo=1, maximo=100, max_tentativas=7):
    \"\"\"Uma rodada do jogo. Retorna True se ganhou, False se perdeu.\"\"\"
    secreto = random.randint(minimo, maximo)
    print(f"\\n🎯 Adivinhe o número entre {minimo} e {maximo}!")
    print(f"Você tem {max_tentativas} tentativas.\\n")
    
    for tentativa in range(1, max_tentativas + 1):
        try:
            chute = int(input(f"Tentativa {tentativa}/{max_tentativas}: "))
        except ValueError:
            print("❌ Digite um número válido!")
            continue
        
        if chute == secreto:
            pontos = (max_tentativas - tentativa + 1) * 10
            print(f"\\n🎉 ACERTOU! O número era {secreto}!")
            print(f"Tentativas usadas: {tentativa} | Pontos: {pontos}")
            return True, pontos
        elif chute < secreto:
            print(f"📈 Muito baixo! {'Quente 🔥' if abs(chute-secreto) <= 10 else 'Frio 🧊'}")
        else:
            print(f"📉 Muito alto! {'Quente 🔥' if abs(chute-secreto) <= 10 else 'Frio 🧊'}")
    
    print(f"\\n😞 Perdeu! O número era {secreto}.")
    return False, 0

def main():
    print("=" * 40)
    print("   JOGO DE ADIVINHAÇÃO PYTHON")
    print("=" * 40)
    
    placar = {"vitorias": 0, "derrotas": 0, "pontos_total": 0}
    
    # Simule uma rodada para testar (sem input real)
    random.seed(42)
    secreto = random.randint(1, 100)
    print(f"(Debug: número secreto = {secreto})")
    print("Execute o jogo completo com input() interativo!")
    print("\\n📊 Funções implementadas:")
    print("  ✅ jogar_rodada()")
    print("  ✅ Sistema de pontuação")
    print("  ✅ Dicas quente/frio")

main()
""",
        "steps": [
            "Implemente a lógica de adivinhar com dicas de quente/frio",
            "Adicione sistema de pontuação (menos tentativas = mais pontos)",
            "Implemente múltiplas rodadas com placar",
            "Adicione níveis de dificuldade (fácil/médio/difícil)",
            "Salve recordes em JSON"
        ]
    },
    {
        "id": "proj_dados",
        "title": "Analisador de Dados",
        "icon": "📊",
        "description": "Analise conjuntos de dados e gere estatísticas e relatórios automáticos.",
        "difficulty": "intermediário",
        "estimated_time": "60 min",
        "starter_code": """# ═══════════════════════════════════════
# PROJETO 4 — Analisador de Dados
# ═══════════════════════════════════════

def analisar(dados):
    \"\"\"Retorna estatísticas de uma lista de números.\"\"\"
    if not dados:
        return None
    
    n = len(dados)
    media = sum(dados) / n
    ordenados = sorted(dados)
    
    # Mediana
    meio = n // 2
    if n % 2 == 0:
        mediana = (ordenados[meio - 1] + ordenados[meio]) / 2
    else:
        mediana = ordenados[meio]
    
    # Moda (valor mais frequente)
    from collections import Counter
    contagem = Counter(dados)
    moda = contagem.most_common(1)[0][0]
    
    # Desvio padrão
    variancia = sum((x - media) ** 2 for x in dados) / n
    import math
    desvio_padrao = math.sqrt(variancia)
    
    return {
        "n":             n,
        "soma":          sum(dados),
        "min":           min(dados),
        "max":           max(dados),
        "amplitude":     max(dados) - min(dados),
        "media":         round(media, 2),
        "mediana":       round(mediana, 2),
        "moda":          moda,
        "desvio_padrao": round(desvio_padrao, 2)
    }

def relatorio(titulo, dados):
    \"\"\"Imprime relatório formatado.\"\"\"
    stats = analisar(dados)
    print(f"\\n{'='*40}")
    print(f"  📊 {titulo}")
    print(f"{'='*40}")
    print(f"  Amostras  : {stats['n']}")
    print(f"  Mín / Máx : {stats['min']} / {stats['max']}")
    print(f"  Amplitude  : {stats['amplitude']}")
    print(f"  Média      : {stats['media']}")
    print(f"  Mediana    : {stats['mediana']}")
    print(f"  Moda       : {stats['moda']}")
    print(f"  Desvio Pad.: {stats['desvio_padrao']}")
    
    # Mini gráfico de barras ASCII
    print(f"\\n  Distribuição (histograma):")
    bucket = stats['amplitude'] / 5 if stats['amplitude'] > 0 else 1
    buckets = [0] * 5
    for v in dados:
        idx = min(int((v - stats['min']) / bucket), 4)
        buckets[idx] += 1
    for i, count in enumerate(buckets):
        inicio = round(stats['min'] + i * bucket, 1)
        barra = "█" * count
        print(f"  {inicio:6.1f} | {barra} ({count})")

# ── Conjuntos de dados de exemplo ──
notas = [7.5, 8.0, 9.5, 6.0, 8.5, 9.0, 7.0, 8.0, 5.5, 9.5]
relatorio("Notas da Turma", notas)

vendas = [150, 230, 180, 90, 310, 275, 195, 220, 140, 260]
relatorio("Vendas Mensais (R$)", vendas)
""",
        "steps": [
            "Implemente analisar() com média, mediana e moda",
            "Adicione desvio padrão e variância",
            "Crie o relatório formatado com relatorio()",
            "Adicione histograma ASCII",
            "Leia dados de string CSV"
        ]
    }
]
