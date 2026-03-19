## [PY-0151] Fibonacci n-esimo #151
- Categoria: heranca
- Dificuldade: avancado
- Tipo: escrever funcao
- Assinatura: def resolver_0151(n):

Descricao:
Retorne o n-esimo numero de Fibonacci considerando F(0)=0 e F(1)=1.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[7]]
Exemplo de saida:
[13]

Restricoes:
- 1 <= tamanho da entrada <= 10^5
- Tempo esperado: O(n) ou O(n log n)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0151(n):
    if n < 0:
        raise ValueError('n deve ser >= 0')
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```

Explicacao:
Implementacao iterativa evita custo exponencial da recursao pura.

Casos de teste:
```python
test_cases = [
    {'input': [0], 'expected_output': 0},
    {'input': [1], 'expected_output': 1},
    {'input': [7], 'expected_output': 13},
]
```

---

## [PY-0152] Balanceamento de parenteses #152
- Categoria: encapsulamento
- Dificuldade: especialista
- Tipo: completar codigo
- Assinatura: def resolver_0152(texto):

Descricao:
Dada uma string com parenteses, colchetes e chaves, retorne True se estiver balanceada.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[['([]){}'], ['([)]']]
Exemplo de saida:
[True, False]

Restricoes:
- 1 <= tamanho da entrada <= 10^6
- Evite solucoes quadratica O(n^2)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0152(texto):
    pares = {')': '(', ']': '[', '}': '{'}
    pilha = []
    for ch in texto:
        if ch in '([{':
            pilha.append(ch)
        elif ch in pares:
            if not pilha or pilha[-1] != pares[ch]:
                return False
            pilha.pop()
    return not pilha
```

Explicacao:
A pilha modela a abertura/fechamento em ordem, O(n).

Casos de teste:
```python
test_cases = [
    {'input': ['([]){}'], 'expected_output': True},
    {'input': ['([)]'], 'expected_output': False},
    {'input': ['((()))'], 'expected_output': True},
]
```

---

## [PY-0153] Soma de coluna CSV #153
- Categoria: polimorfismo
- Dificuldade: intermediario
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0153(csv_texto, coluna):

Descricao:
Receba uma string CSV simples e some os valores da coluna numerica indicada.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[['nome,valor\\nA,10\\nB,7', 'valor']]
Exemplo de saida:
[17.0]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0153(csv_texto, coluna):
    linhas = [ln for ln in csv_texto.strip().split('\n') if ln]
    cab = linhas[0].split(',')
    idx = cab.index(coluna)
    total = 0
    for ln in linhas[1:]:
        partes = ln.split(',')
        total += float(partes[idx])
    return total
```

Explicacao:
Parsing manual sem biblioteca externa. Complexidade O(n*m) para n linhas e m colunas.

Casos de teste:
```python
test_cases = [
    {'input': ['nome,valor\\nA,10\\nB,7', 'valor'], 'expected_output': 17.0},
    {'input': ['x,y\\n1,2\\n3,4', 'y'], 'expected_output': 6.0},
    {'input': ['item,preco\\nP1,2.5\\nP2,1.5', 'preco'], 'expected_output': 4.0},
]
```

---

## [PY-0154] Carteira de transacoes #154
- Categoria: otimizacao de algoritmos
- Dificuldade: intermediario
- Tipo: prever saida do codigo
- Assinatura: def resolver_0154(transacoes):

Descricao:
Implemente uma funcao que recebe lista de transacoes (+/-) e retorna saldo final usando classe interna Carteira.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[10, -3, 5, -2]]]
Exemplo de saida:
[10]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0154(transacoes):
    class Carteira:
        def __init__(self):
            self._saldo = 0
        def aplicar(self, valor):
            self._saldo += valor
        @property
        def saldo(self):
            return self._saldo
    c = Carteira()
    for t in transacoes:
        c.aplicar(t)
    return c.saldo
```

Explicacao:
Exercicio de encapsulamento com atributo protegido por property.

Casos de teste:
```python
test_cases = [
    {'input': [[10, -3, 5, -2]], 'expected_output': 10},
    {'input': [[100, -50, -10]], 'expected_output': 40},
    {'input': [[]], 'expected_output': 0},
]
```

---

## [PY-0155] Ordenar pares primeiro #155
- Categoria: grandes conjuntos de dados
- Dificuldade: intermediario
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0155(valores):

Descricao:
Retorne uma nova lista com numeros pares em ordem crescente seguidos dos impares em ordem crescente.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[5, 2, 7, 4, 3]]]
Exemplo de saida:
[[2, 4, 3, 5, 7]]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0155(valores):
    pares = sorted(v for v in valores if v % 2 == 0)
    impares = sorted(v for v in valores if v % 2 != 0)
    return pares + impares
```

Explicacao:
Separacao em duas listas + ordenacao independente.

Casos de teste:
```python
test_cases = [
    {'input': [[5, 2, 7, 4, 3]], 'expected_output': [2, 4, 3, 5, 7]},
    {'input': [[8, 6, 4]], 'expected_output': [4, 6, 8]},
    {'input': [[9, 1, 3]], 'expected_output': [1, 3, 9]},
]
```

---

## [PY-0156] Frequencia de palavras #156
- Categoria: logica complexa
- Dificuldade: intermediario
- Tipo: resolver problema logico
- Assinatura: def resolver_0156(texto):

Descricao:
Conte quantas vezes cada palavra aparece e retorne dicionario com chaves em minusculo.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[['Python python dados']]
Exemplo de saida:
[{'python': 2, 'dados': 1}]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0156(texto):
    freq = {}
    for w in texto.split():
        k = w.lower()
        freq[k] = freq.get(k, 0) + 1
    return freq
```

Explicacao:
Uso de dict.get para atualizacao em O(n).

Casos de teste:
```python
test_cases = [
    {'input': ['Python python dados'], 'expected_output': {'python': 2, 'dados': 1}},
    {'input': ['a a b'], 'expected_output': {'a': 2, 'b': 1}},
    {'input': [''], 'expected_output': {}},
]
```

---

## [PY-0157] Soma controlada #157
- Categoria: logica de programacao
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0157(a, b):

Descricao:
Implemente uma funcao que recebe dois inteiros e retorna a soma. Use validacao minima para garantir que a entrada e numerica.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[5, 7], [10, 5]]
Exemplo de saida:
[12, 15]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0157(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError('entrada invalida')
    return a + b
```

Explicacao:
A solucao aplica validacao de tipo e retorna a soma em O(1).

Casos de teste:
```python
test_cases = [
    {'input': [5, 7], 'expected_output': 12},
    {'input': [10, 5], 'expected_output': 15},
    {'input': [-2, 8], 'expected_output': 6},
]
```

---

## [PY-0158] Contar vogais #158
- Categoria: variaveis
- Dificuldade: iniciante
- Tipo: completar codigo
- Assinatura: def resolver_0158(texto):

Descricao:
Crie uma funcao que conte vogais (a,e,i,o,u) em uma string, ignorando maiusculas/minusculas.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[['Python'], ['Educacao']]
Exemplo de saida:
[1, 4]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0158(texto):
    vogais = set('aeiouAEIOU')
    return sum(1 for ch in texto if ch in vogais)
```

Explicacao:
Usa comprehension para percorrer a string em O(n).

Casos de teste:
```python
test_cases = [
    {'input': ['Python'], 'expected_output': 1},
    {'input': ['Educacao'], 'expected_output': 4},
    {'input': ['xyz'], 'expected_output': 0},
]
```

---

## [PY-0159] Multiplos em lista #159
- Categoria: operadores
- Dificuldade: intermediario
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0159(valores, k):

Descricao:
Receba uma lista de inteiros e um divisor k. Retorne quantos elementos sao multiplos de k.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[1, 2, 3, 4, 5, 6], 6]]
Exemplo de saida:
[1]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0159(valores, k):
    if k == 0:
        raise ValueError('k nao pode ser zero')
    return sum(1 for v in valores if v % k == 0)
```

Explicacao:
Varre a lista uma vez, custo O(n).

Casos de teste:
```python
test_cases = [
    {'input': [[1, 2, 3, 4, 5, 6], 6], 'expected_output': 1},
    {'input': [[10, 20, 25, 40], 5], 'expected_output': 4},
    {'input': [[7, 11, 13], 2], 'expected_output': 0},
]
```

---

## [PY-0160] Remover duplicados preservando ordem #160
- Categoria: condicionais
- Dificuldade: avancado
- Tipo: prever saida do codigo
- Assinatura: def resolver_0160(valores):

Descricao:
Dada uma lista, remova duplicados mantendo a primeira ocorrencia de cada elemento.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[1, 2, 2, 3, 1, 4]]]
Exemplo de saida:
[[1, 2, 3, 4]]

Restricoes:
- 1 <= tamanho da entrada <= 10^5
- Tempo esperado: O(n) ou O(n log n)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0160(valores):
    vistos = set()
    saida = []
    for v in valores:
        if v not in vistos:
            vistos.add(v)
            saida.append(v)
    return saida
```

Explicacao:
Set para rastrear vistos e lista para manter ordem, O(n).

Casos de teste:
```python
test_cases = [
    {'input': [[1, 2, 2, 3, 1, 4]], 'expected_output': [1, 2, 3, 4]},
    {'input': [['a', 'b', 'a', 'c']], 'expected_output': ['a', 'b', 'c']},
    {'input': [[]], 'expected_output': []},
]
```

---

## [PY-0161] Busca binaria indice #161
- Categoria: loops
- Dificuldade: intermediario
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0161(valores, alvo):

Descricao:
Implemente busca binaria em lista ordenada e retorne o indice do alvo ou -1 se nao existir.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[1, 3, 5, 7, 9], 7]]
Exemplo de saida:
[3]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0161(valores, alvo):
    ini, fim = 0, len(valores) - 1
    while ini <= fim:
        meio = (ini + fim) // 2
        if valores[meio] == alvo:
            return meio
        if valores[meio] < alvo:
            ini = meio + 1
        else:
            fim = meio - 1
    return -1
```

Explicacao:
Busca binaria divide o espaco pela metade, O(log n).

Casos de teste:
```python
test_cases = [
    {'input': [[1, 3, 5, 7, 9], 7], 'expected_output': 3},
    {'input': [[2, 4, 6, 8], 5], 'expected_output': -1},
    {'input': [[10], 10], 'expected_output': 0},
]
```

---

## [PY-0162] MDC euclidiano #162
- Categoria: controle de fluxo avancado
- Dificuldade: iniciante
- Tipo: resolver problema logico
- Assinatura: def resolver_0162(a, b):

Descricao:
Implemente o algoritmo de Euclides para retornar o maximo divisor comum entre dois inteiros positivos.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[20, 25]]
Exemplo de saida:
[5]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0162(a, b):
    while b:
        a, b = b, a % b
    return abs(a)
```

Explicacao:
O algoritmo de Euclides reduz o problema usando resto, eficiente em O(log min(a,b)).

Casos de teste:
```python
test_cases = [
    {'input': [20, 25], 'expected_output': 5},
    {'input': [54, 24], 'expected_output': 6},
    {'input': [7, 13], 'expected_output': 1},
]
```

---

## [PY-0163] Fibonacci n-esimo #163
- Categoria: listas
- Dificuldade: intermediario
- Tipo: escrever funcao
- Assinatura: def resolver_0163(n):

Descricao:
Retorne o n-esimo numero de Fibonacci considerando F(0)=0 e F(1)=1.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[7]]
Exemplo de saida:
[13]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0163(n):
    if n < 0:
        raise ValueError('n deve ser >= 0')
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```

Explicacao:
Implementacao iterativa evita custo exponencial da recursao pura.

Casos de teste:
```python
test_cases = [
    {'input': [0], 'expected_output': 0},
    {'input': [1], 'expected_output': 1},
    {'input': [7], 'expected_output': 13},
]
```

---

## [PY-0164] Balanceamento de parenteses #164
- Categoria: tuplas
- Dificuldade: intermediario
- Tipo: completar codigo
- Assinatura: def resolver_0164(texto):

Descricao:
Dada uma string com parenteses, colchetes e chaves, retorne True se estiver balanceada.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[['([]){}'], ['([)]']]
Exemplo de saida:
[True, False]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0164(texto):
    pares = {')': '(', ']': '[', '}': '{'}
    pilha = []
    for ch in texto:
        if ch in '([{':
            pilha.append(ch)
        elif ch in pares:
            if not pilha or pilha[-1] != pares[ch]:
                return False
            pilha.pop()
    return not pilha
```

Explicacao:
A pilha modela a abertura/fechamento em ordem, O(n).

Casos de teste:
```python
test_cases = [
    {'input': ['([]){}'], 'expected_output': True},
    {'input': ['([)]'], 'expected_output': False},
    {'input': ['((()))'], 'expected_output': True},
]
```

---

## [PY-0165] Soma de coluna CSV #165
- Categoria: dicionarios
- Dificuldade: especialista
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0165(csv_texto, coluna):

Descricao:
Receba uma string CSV simples e some os valores da coluna numerica indicada.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[['nome,valor\\nA,10\\nB,7', 'valor']]
Exemplo de saida:
[17.0]

Restricoes:
- 1 <= tamanho da entrada <= 10^6
- Evite solucoes quadratica O(n^2)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0165(csv_texto, coluna):
    linhas = [ln for ln in csv_texto.strip().split('\n') if ln]
    cab = linhas[0].split(',')
    idx = cab.index(coluna)
    total = 0
    for ln in linhas[1:]:
        partes = ln.split(',')
        total += float(partes[idx])
    return total
```

Explicacao:
Parsing manual sem biblioteca externa. Complexidade O(n*m) para n linhas e m colunas.

Casos de teste:
```python
test_cases = [
    {'input': ['nome,valor\\nA,10\\nB,7', 'valor'], 'expected_output': 17.0},
    {'input': ['x,y\\n1,2\\n3,4', 'y'], 'expected_output': 6.0},
    {'input': ['item,preco\\nP1,2.5\\nP2,1.5', 'preco'], 'expected_output': 4.0},
]
```

---

## [PY-0166] Carteira de transacoes #166
- Categoria: conjuntos
- Dificuldade: intermediario
- Tipo: prever saida do codigo
- Assinatura: def resolver_0166(transacoes):

Descricao:
Implemente uma funcao que recebe lista de transacoes (+/-) e retorna saldo final usando classe interna Carteira.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[10, -3, 5, -2]]]
Exemplo de saida:
[10]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0166(transacoes):
    class Carteira:
        def __init__(self):
            self._saldo = 0
        def aplicar(self, valor):
            self._saldo += valor
        @property
        def saldo(self):
            return self._saldo
    c = Carteira()
    for t in transacoes:
        c.aplicar(t)
    return c.saldo
```

Explicacao:
Exercicio de encapsulamento com atributo protegido por property.

Casos de teste:
```python
test_cases = [
    {'input': [[10, -3, 5, -2]], 'expected_output': 10},
    {'input': [[100, -50, -10]], 'expected_output': 40},
    {'input': [[]], 'expected_output': 0},
]
```

---

## [PY-0167] Ordenar pares primeiro #167
- Categoria: strings
- Dificuldade: intermediario
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0167(valores):

Descricao:
Retorne uma nova lista com numeros pares em ordem crescente seguidos dos impares em ordem crescente.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[5, 2, 7, 4, 3]]]
Exemplo de saida:
[[2, 4, 3, 5, 7]]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0167(valores):
    pares = sorted(v for v in valores if v % 2 == 0)
    impares = sorted(v for v in valores if v % 2 != 0)
    return pares + impares
```

Explicacao:
Separacao em duas listas + ordenacao independente.

Casos de teste:
```python
test_cases = [
    {'input': [[5, 2, 7, 4, 3]], 'expected_output': [2, 4, 3, 5, 7]},
    {'input': [[8, 6, 4]], 'expected_output': [4, 6, 8]},
    {'input': [[9, 1, 3]], 'expected_output': [1, 3, 9]},
]
```

---

## [PY-0168] Frequencia de palavras #168
- Categoria: arquivos
- Dificuldade: avancado
- Tipo: resolver problema logico
- Assinatura: def resolver_0168(texto):

Descricao:
Conte quantas vezes cada palavra aparece e retorne dicionario com chaves em minusculo.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[['Python python dados']]
Exemplo de saida:
[{'python': 2, 'dados': 1}]

Restricoes:
- 1 <= tamanho da entrada <= 10^5
- Tempo esperado: O(n) ou O(n log n)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0168(texto):
    freq = {}
    for w in texto.split():
        k = w.lower()
        freq[k] = freq.get(k, 0) + 1
    return freq
```

Explicacao:
Uso de dict.get para atualizacao em O(n).

Casos de teste:
```python
test_cases = [
    {'input': ['Python python dados'], 'expected_output': {'python': 2, 'dados': 1}},
    {'input': ['a a b'], 'expected_output': {'a': 2, 'b': 1}},
    {'input': [''], 'expected_output': {}},
]
```

---

## [PY-0169] Soma controlada #169
- Categoria: parsing de dados
- Dificuldade: intermediario
- Tipo: escrever funcao
- Assinatura: def resolver_0169(a, b):

Descricao:
Implemente uma funcao que recebe dois inteiros e retorna a soma. Use validacao minima para garantir que a entrada e numerica.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[3, 10], [10, 5]]
Exemplo de saida:
[13, 15]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0169(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError('entrada invalida')
    return a + b
```

Explicacao:
A solucao aplica validacao de tipo e retorna a soma em O(1).

Casos de teste:
```python
test_cases = [
    {'input': [3, 10], 'expected_output': 13},
    {'input': [10, 5], 'expected_output': 15},
    {'input': [-2, 8], 'expected_output': 6},
]
```

---

## [PY-0170] Contar vogais #170
- Categoria: busca
- Dificuldade: iniciante
- Tipo: completar codigo
- Assinatura: def resolver_0170(texto):

Descricao:
Crie uma funcao que conte vogais (a,e,i,o,u) em uma string, ignorando maiusculas/minusculas.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[['Python'], ['Educacao']]
Exemplo de saida:
[1, 4]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0170(texto):
    vogais = set('aeiouAEIOU')
    return sum(1 for ch in texto if ch in vogais)
```

Explicacao:
Usa comprehension para percorrer a string em O(n).

Casos de teste:
```python
test_cases = [
    {'input': ['Python'], 'expected_output': 1},
    {'input': ['Educacao'], 'expected_output': 4},
    {'input': ['xyz'], 'expected_output': 0},
]
```

---

## [PY-0171] Multiplos em lista #171
- Categoria: ordenacao
- Dificuldade: especialista
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0171(valores, k):

Descricao:
Receba uma lista de inteiros e um divisor k. Retorne quantos elementos sao multiplos de k.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[1, 2, 3, 4, 5, 6], 3]]
Exemplo de saida:
[2]

Restricoes:
- 1 <= tamanho da entrada <= 10^6
- Evite solucoes quadratica O(n^2)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0171(valores, k):
    if k == 0:
        raise ValueError('k nao pode ser zero')
    return sum(1 for v in valores if v % k == 0)
```

Explicacao:
Varre a lista uma vez, custo O(n).

Casos de teste:
```python
test_cases = [
    {'input': [[1, 2, 3, 4, 5, 6], 3], 'expected_output': 2},
    {'input': [[10, 20, 25, 40], 5], 'expected_output': 4},
    {'input': [[7, 11, 13], 2], 'expected_output': 0},
]
```

---

## [PY-0172] Remover duplicados preservando ordem #172
- Categoria: algoritmos matematicos
- Dificuldade: intermediario
- Tipo: prever saida do codigo
- Assinatura: def resolver_0172(valores):

Descricao:
Dada uma lista, remova duplicados mantendo a primeira ocorrencia de cada elemento.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[1, 2, 2, 3, 1, 4]]]
Exemplo de saida:
[[1, 2, 3, 4]]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0172(valores):
    vistos = set()
    saida = []
    for v in valores:
        if v not in vistos:
            vistos.add(v)
            saida.append(v)
    return saida
```

Explicacao:
Set para rastrear vistos e lista para manter ordem, O(n).

Casos de teste:
```python
test_cases = [
    {'input': [[1, 2, 2, 3, 1, 4]], 'expected_output': [1, 2, 3, 4]},
    {'input': [['a', 'b', 'a', 'c']], 'expected_output': ['a', 'b', 'c']},
    {'input': [[]], 'expected_output': []},
]
```

---

## [PY-0173] Busca binaria indice #173
- Categoria: funcoes
- Dificuldade: intermediario
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0173(valores, alvo):

Descricao:
Implemente busca binaria em lista ordenada e retorne o indice do alvo ou -1 se nao existir.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[1, 3, 5, 7, 9], 7]]
Exemplo de saida:
[3]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0173(valores, alvo):
    ini, fim = 0, len(valores) - 1
    while ini <= fim:
        meio = (ini + fim) // 2
        if valores[meio] == alvo:
            return meio
        if valores[meio] < alvo:
            ini = meio + 1
        else:
            fim = meio - 1
    return -1
```

Explicacao:
Busca binaria divide o espaco pela metade, O(log n).

Casos de teste:
```python
test_cases = [
    {'input': [[1, 3, 5, 7, 9], 7], 'expected_output': 3},
    {'input': [[2, 4, 6, 8], 5], 'expected_output': -1},
    {'input': [[10], 10], 'expected_output': 0},
]
```

---

## [PY-0174] MDC euclidiano #174
- Categoria: recursao
- Dificuldade: iniciante
- Tipo: resolver problema logico
- Assinatura: def resolver_0174(a, b):

Descricao:
Implemente o algoritmo de Euclides para retornar o maximo divisor comum entre dois inteiros positivos.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[22, 30]]
Exemplo de saida:
[2]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0174(a, b):
    while b:
        a, b = b, a % b
    return abs(a)
```

Explicacao:
O algoritmo de Euclides reduz o problema usando resto, eficiente em O(log min(a,b)).

Casos de teste:
```python
test_cases = [
    {'input': [22, 30], 'expected_output': 2},
    {'input': [54, 24], 'expected_output': 6},
    {'input': [7, 13], 'expected_output': 1},
]
```

---

## [PY-0175] Fibonacci n-esimo #175
- Categoria: lambda
- Dificuldade: intermediario
- Tipo: escrever funcao
- Assinatura: def resolver_0175(n):

Descricao:
Retorne o n-esimo numero de Fibonacci considerando F(0)=0 e F(1)=1.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[7]]
Exemplo de saida:
[13]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0175(n):
    if n < 0:
        raise ValueError('n deve ser >= 0')
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```

Explicacao:
Implementacao iterativa evita custo exponencial da recursao pura.

Casos de teste:
```python
test_cases = [
    {'input': [0], 'expected_output': 0},
    {'input': [1], 'expected_output': 1},
    {'input': [7], 'expected_output': 13},
]
```

---

## [PY-0176] Balanceamento de parenteses #176
- Categoria: classes
- Dificuldade: avancado
- Tipo: completar codigo
- Assinatura: def resolver_0176(texto):

Descricao:
Dada uma string com parenteses, colchetes e chaves, retorne True se estiver balanceada.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[['([]){}'], ['([)]']]
Exemplo de saida:
[True, False]

Restricoes:
- 1 <= tamanho da entrada <= 10^5
- Tempo esperado: O(n) ou O(n log n)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0176(texto):
    pares = {')': '(', ']': '[', '}': '{'}
    pilha = []
    for ch in texto:
        if ch in '([{':
            pilha.append(ch)
        elif ch in pares:
            if not pilha or pilha[-1] != pares[ch]:
                return False
            pilha.pop()
    return not pilha
```

Explicacao:
A pilha modela a abertura/fechamento em ordem, O(n).

Casos de teste:
```python
test_cases = [
    {'input': ['([]){}'], 'expected_output': True},
    {'input': ['([)]'], 'expected_output': False},
    {'input': ['((()))'], 'expected_output': True},
]
```

---

## [PY-0177] Soma de coluna CSV #177
- Categoria: heranca
- Dificuldade: intermediario
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0177(csv_texto, coluna):

Descricao:
Receba uma string CSV simples e some os valores da coluna numerica indicada.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[['nome,valor\\nA,10\\nB,7', 'valor']]
Exemplo de saida:
[17.0]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0177(csv_texto, coluna):
    linhas = [ln for ln in csv_texto.strip().split('\n') if ln]
    cab = linhas[0].split(',')
    idx = cab.index(coluna)
    total = 0
    for ln in linhas[1:]:
        partes = ln.split(',')
        total += float(partes[idx])
    return total
```

Explicacao:
Parsing manual sem biblioteca externa. Complexidade O(n*m) para n linhas e m colunas.

Casos de teste:
```python
test_cases = [
    {'input': ['nome,valor\\nA,10\\nB,7', 'valor'], 'expected_output': 17.0},
    {'input': ['x,y\\n1,2\\n3,4', 'y'], 'expected_output': 6.0},
    {'input': ['item,preco\\nP1,2.5\\nP2,1.5', 'preco'], 'expected_output': 4.0},
]
```

---

## [PY-0178] Carteira de transacoes #178
- Categoria: encapsulamento
- Dificuldade: iniciante
- Tipo: prever saida do codigo
- Assinatura: def resolver_0178(transacoes):

Descricao:
Implemente uma funcao que recebe lista de transacoes (+/-) e retorna saldo final usando classe interna Carteira.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[10, -3, 5, -2]]]
Exemplo de saida:
[10]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0178(transacoes):
    class Carteira:
        def __init__(self):
            self._saldo = 0
        def aplicar(self, valor):
            self._saldo += valor
        @property
        def saldo(self):
            return self._saldo
    c = Carteira()
    for t in transacoes:
        c.aplicar(t)
    return c.saldo
```

Explicacao:
Exercicio de encapsulamento com atributo protegido por property.

Casos de teste:
```python
test_cases = [
    {'input': [[10, -3, 5, -2]], 'expected_output': 10},
    {'input': [[100, -50, -10]], 'expected_output': 40},
    {'input': [[]], 'expected_output': 0},
]
```

---

## [PY-0179] Ordenar pares primeiro #179
- Categoria: polimorfismo
- Dificuldade: intermediario
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0179(valores):

Descricao:
Retorne uma nova lista com numeros pares em ordem crescente seguidos dos impares em ordem crescente.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[5, 2, 7, 4, 3]]]
Exemplo de saida:
[[2, 4, 3, 5, 7]]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0179(valores):
    pares = sorted(v for v in valores if v % 2 == 0)
    impares = sorted(v for v in valores if v % 2 != 0)
    return pares + impares
```

Explicacao:
Separacao em duas listas + ordenacao independente.

Casos de teste:
```python
test_cases = [
    {'input': [[5, 2, 7, 4, 3]], 'expected_output': [2, 4, 3, 5, 7]},
    {'input': [[8, 6, 4]], 'expected_output': [4, 6, 8]},
    {'input': [[9, 1, 3]], 'expected_output': [1, 3, 9]},
]
```

---

## [PY-0180] Frequencia de palavras #180
- Categoria: otimizacao de algoritmos
- Dificuldade: especialista
- Tipo: resolver problema logico
- Assinatura: def resolver_0180(texto):

Descricao:
Conte quantas vezes cada palavra aparece e retorne dicionario com chaves em minusculo.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[['Python python dados']]
Exemplo de saida:
[{'python': 2, 'dados': 1}]

Restricoes:
- 1 <= tamanho da entrada <= 10^6
- Evite solucoes quadratica O(n^2)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0180(texto):
    freq = {}
    for w in texto.split():
        k = w.lower()
        freq[k] = freq.get(k, 0) + 1
    return freq
```

Explicacao:
Uso de dict.get para atualizacao em O(n).

Casos de teste:
```python
test_cases = [
    {'input': ['Python python dados'], 'expected_output': {'python': 2, 'dados': 1}},
    {'input': ['a a b'], 'expected_output': {'a': 2, 'b': 1}},
    {'input': [''], 'expected_output': {}},
]
```

---

## [PY-0181] Soma controlada #181
- Categoria: grandes conjuntos de dados
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0181(a, b):

Descricao:
Implemente uma funcao que recebe dois inteiros e retorna a soma. Use validacao minima para garantir que a entrada e numerica.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[8, 4], [10, 5]]
Exemplo de saida:
[12, 15]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0181(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError('entrada invalida')
    return a + b
```

Explicacao:
A solucao aplica validacao de tipo e retorna a soma em O(1).

Casos de teste:
```python
test_cases = [
    {'input': [8, 4], 'expected_output': 12},
    {'input': [10, 5], 'expected_output': 15},
    {'input': [-2, 8], 'expected_output': 6},
]
```

---

## [PY-0182] Contar vogais #182
- Categoria: logica complexa
- Dificuldade: iniciante
- Tipo: completar codigo
- Assinatura: def resolver_0182(texto):

Descricao:
Crie uma funcao que conte vogais (a,e,i,o,u) em uma string, ignorando maiusculas/minusculas.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[['Python'], ['Educacao']]
Exemplo de saida:
[1, 4]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0182(texto):
    vogais = set('aeiouAEIOU')
    return sum(1 for ch in texto if ch in vogais)
```

Explicacao:
Usa comprehension para percorrer a string em O(n).

Casos de teste:
```python
test_cases = [
    {'input': ['Python'], 'expected_output': 1},
    {'input': ['Educacao'], 'expected_output': 4},
    {'input': ['xyz'], 'expected_output': 0},
]
```

---

## [PY-0183] Multiplos em lista #183
- Categoria: logica de programacao
- Dificuldade: iniciante
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0183(valores, k):

Descricao:
Receba uma lista de inteiros e um divisor k. Retorne quantos elementos sao multiplos de k.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[1, 2, 3, 4, 5, 6], 5]]
Exemplo de saida:
[1]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0183(valores, k):
    if k == 0:
        raise ValueError('k nao pode ser zero')
    return sum(1 for v in valores if v % k == 0)
```

Explicacao:
Varre a lista uma vez, custo O(n).

Casos de teste:
```python
test_cases = [
    {'input': [[1, 2, 3, 4, 5, 6], 5], 'expected_output': 1},
    {'input': [[10, 20, 25, 40], 5], 'expected_output': 4},
    {'input': [[7, 11, 13], 2], 'expected_output': 0},
]
```

---

## [PY-0184] Remover duplicados preservando ordem #184
- Categoria: variaveis
- Dificuldade: iniciante
- Tipo: prever saida do codigo
- Assinatura: def resolver_0184(valores):

Descricao:
Dada uma lista, remova duplicados mantendo a primeira ocorrencia de cada elemento.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[1, 2, 2, 3, 1, 4]]]
Exemplo de saida:
[[1, 2, 3, 4]]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0184(valores):
    vistos = set()
    saida = []
    for v in valores:
        if v not in vistos:
            vistos.add(v)
            saida.append(v)
    return saida
```

Explicacao:
Set para rastrear vistos e lista para manter ordem, O(n).

Casos de teste:
```python
test_cases = [
    {'input': [[1, 2, 2, 3, 1, 4]], 'expected_output': [1, 2, 3, 4]},
    {'input': [['a', 'b', 'a', 'c']], 'expected_output': ['a', 'b', 'c']},
    {'input': [[]], 'expected_output': []},
]
```

---

## [PY-0185] Busca binaria indice #185
- Categoria: operadores
- Dificuldade: iniciante
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0185(valores, alvo):

Descricao:
Implemente busca binaria em lista ordenada e retorne o indice do alvo ou -1 se nao existir.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[1, 3, 5, 7, 9], 7]]
Exemplo de saida:
[3]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0185(valores, alvo):
    ini, fim = 0, len(valores) - 1
    while ini <= fim:
        meio = (ini + fim) // 2
        if valores[meio] == alvo:
            return meio
        if valores[meio] < alvo:
            ini = meio + 1
        else:
            fim = meio - 1
    return -1
```

Explicacao:
Busca binaria divide o espaco pela metade, O(log n).

Casos de teste:
```python
test_cases = [
    {'input': [[1, 3, 5, 7, 9], 7], 'expected_output': 3},
    {'input': [[2, 4, 6, 8], 5], 'expected_output': -1},
    {'input': [[10], 10], 'expected_output': 0},
]
```

---

## [PY-0186] MDC euclidiano #186
- Categoria: condicionais
- Dificuldade: intermediario
- Tipo: resolver problema logico
- Assinatura: def resolver_0186(a, b):

Descricao:
Implemente o algoritmo de Euclides para retornar o maximo divisor comum entre dois inteiros positivos.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[19, 28]]
Exemplo de saida:
[1]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0186(a, b):
    while b:
        a, b = b, a % b
    return abs(a)
```

Explicacao:
O algoritmo de Euclides reduz o problema usando resto, eficiente em O(log min(a,b)).

Casos de teste:
```python
test_cases = [
    {'input': [19, 28], 'expected_output': 1},
    {'input': [54, 24], 'expected_output': 6},
    {'input': [7, 13], 'expected_output': 1},
]
```

---

## [PY-0187] Fibonacci n-esimo #187
- Categoria: loops
- Dificuldade: especialista
- Tipo: escrever funcao
- Assinatura: def resolver_0187(n):

Descricao:
Retorne o n-esimo numero de Fibonacci considerando F(0)=0 e F(1)=1.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[7]]
Exemplo de saida:
[13]

Restricoes:
- 1 <= tamanho da entrada <= 10^6
- Evite solucoes quadratica O(n^2)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0187(n):
    if n < 0:
        raise ValueError('n deve ser >= 0')
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```

Explicacao:
Implementacao iterativa evita custo exponencial da recursao pura.

Casos de teste:
```python
test_cases = [
    {'input': [0], 'expected_output': 0},
    {'input': [1], 'expected_output': 1},
    {'input': [7], 'expected_output': 13},
]
```

---

## [PY-0188] Balanceamento de parenteses #188
- Categoria: controle de fluxo avancado
- Dificuldade: avancado
- Tipo: completar codigo
- Assinatura: def resolver_0188(texto):

Descricao:
Dada uma string com parenteses, colchetes e chaves, retorne True se estiver balanceada.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[['([]){}'], ['([)]']]
Exemplo de saida:
[True, False]

Restricoes:
- 1 <= tamanho da entrada <= 10^5
- Tempo esperado: O(n) ou O(n log n)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0188(texto):
    pares = {')': '(', ']': '[', '}': '{'}
    pilha = []
    for ch in texto:
        if ch in '([{':
            pilha.append(ch)
        elif ch in pares:
            if not pilha or pilha[-1] != pares[ch]:
                return False
            pilha.pop()
    return not pilha
```

Explicacao:
A pilha modela a abertura/fechamento em ordem, O(n).

Casos de teste:
```python
test_cases = [
    {'input': ['([]){}'], 'expected_output': True},
    {'input': ['([)]'], 'expected_output': False},
    {'input': ['((()))'], 'expected_output': True},
]
```

---

## [PY-0189] Soma de coluna CSV #189
- Categoria: listas
- Dificuldade: avancado
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0189(csv_texto, coluna):

Descricao:
Receba uma string CSV simples e some os valores da coluna numerica indicada.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[['nome,valor\\nA,10\\nB,7', 'valor']]
Exemplo de saida:
[17.0]

Restricoes:
- 1 <= tamanho da entrada <= 10^5
- Tempo esperado: O(n) ou O(n log n)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0189(csv_texto, coluna):
    linhas = [ln for ln in csv_texto.strip().split('\n') if ln]
    cab = linhas[0].split(',')
    idx = cab.index(coluna)
    total = 0
    for ln in linhas[1:]:
        partes = ln.split(',')
        total += float(partes[idx])
    return total
```

Explicacao:
Parsing manual sem biblioteca externa. Complexidade O(n*m) para n linhas e m colunas.

Casos de teste:
```python
test_cases = [
    {'input': ['nome,valor\\nA,10\\nB,7', 'valor'], 'expected_output': 17.0},
    {'input': ['x,y\\n1,2\\n3,4', 'y'], 'expected_output': 6.0},
    {'input': ['item,preco\\nP1,2.5\\nP2,1.5', 'preco'], 'expected_output': 4.0},
]
```

---

## [PY-0190] Carteira de transacoes #190
- Categoria: tuplas
- Dificuldade: intermediario
- Tipo: prever saida do codigo
- Assinatura: def resolver_0190(transacoes):

Descricao:
Implemente uma funcao que recebe lista de transacoes (+/-) e retorna saldo final usando classe interna Carteira.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[10, -3, 5, -2]]]
Exemplo de saida:
[10]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0190(transacoes):
    class Carteira:
        def __init__(self):
            self._saldo = 0
        def aplicar(self, valor):
            self._saldo += valor
        @property
        def saldo(self):
            return self._saldo
    c = Carteira()
    for t in transacoes:
        c.aplicar(t)
    return c.saldo
```

Explicacao:
Exercicio de encapsulamento com atributo protegido por property.

Casos de teste:
```python
test_cases = [
    {'input': [[10, -3, 5, -2]], 'expected_output': 10},
    {'input': [[100, -50, -10]], 'expected_output': 40},
    {'input': [[]], 'expected_output': 0},
]
```

---

## [PY-0191] Ordenar pares primeiro #191
- Categoria: dicionarios
- Dificuldade: iniciante
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0191(valores):

Descricao:
Retorne uma nova lista com numeros pares em ordem crescente seguidos dos impares em ordem crescente.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[5, 2, 7, 4, 3]]]
Exemplo de saida:
[[2, 4, 3, 5, 7]]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0191(valores):
    pares = sorted(v for v in valores if v % 2 == 0)
    impares = sorted(v for v in valores if v % 2 != 0)
    return pares + impares
```

Explicacao:
Separacao em duas listas + ordenacao independente.

Casos de teste:
```python
test_cases = [
    {'input': [[5, 2, 7, 4, 3]], 'expected_output': [2, 4, 3, 5, 7]},
    {'input': [[8, 6, 4]], 'expected_output': [4, 6, 8]},
    {'input': [[9, 1, 3]], 'expected_output': [1, 3, 9]},
]
```

---

## [PY-0192] Frequencia de palavras #192
- Categoria: conjuntos
- Dificuldade: iniciante
- Tipo: resolver problema logico
- Assinatura: def resolver_0192(texto):

Descricao:
Conte quantas vezes cada palavra aparece e retorne dicionario com chaves em minusculo.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[['Python python dados']]
Exemplo de saida:
[{'python': 2, 'dados': 1}]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0192(texto):
    freq = {}
    for w in texto.split():
        k = w.lower()
        freq[k] = freq.get(k, 0) + 1
    return freq
```

Explicacao:
Uso de dict.get para atualizacao em O(n).

Casos de teste:
```python
test_cases = [
    {'input': ['Python python dados'], 'expected_output': {'python': 2, 'dados': 1}},
    {'input': ['a a b'], 'expected_output': {'a': 2, 'b': 1}},
    {'input': [''], 'expected_output': {}},
]
```

---

## [PY-0193] Soma controlada #193
- Categoria: strings
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0193(a, b):

Descricao:
Implemente uma funcao que recebe dois inteiros e retorna a soma. Use validacao minima para garantir que a entrada e numerica.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[6, 7], [10, 5]]
Exemplo de saida:
[13, 15]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0193(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError('entrada invalida')
    return a + b
```

Explicacao:
A solucao aplica validacao de tipo e retorna a soma em O(1).

Casos de teste:
```python
test_cases = [
    {'input': [6, 7], 'expected_output': 13},
    {'input': [10, 5], 'expected_output': 15},
    {'input': [-2, 8], 'expected_output': 6},
]
```

---

## [PY-0194] Contar vogais #194
- Categoria: arquivos
- Dificuldade: intermediario
- Tipo: completar codigo
- Assinatura: def resolver_0194(texto):

Descricao:
Crie uma funcao que conte vogais (a,e,i,o,u) em uma string, ignorando maiusculas/minusculas.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[['Python'], ['Educacao']]
Exemplo de saida:
[1, 4]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0194(texto):
    vogais = set('aeiouAEIOU')
    return sum(1 for ch in texto if ch in vogais)
```

Explicacao:
Usa comprehension para percorrer a string em O(n).

Casos de teste:
```python
test_cases = [
    {'input': ['Python'], 'expected_output': 1},
    {'input': ['Educacao'], 'expected_output': 4},
    {'input': ['xyz'], 'expected_output': 0},
]
```

---

## [PY-0195] Multiplos em lista #195
- Categoria: parsing de dados
- Dificuldade: intermediario
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0195(valores, k):

Descricao:
Receba uma lista de inteiros e um divisor k. Retorne quantos elementos sao multiplos de k.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[1, 2, 3, 4, 5, 6], 2]]
Exemplo de saida:
[3]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0195(valores, k):
    if k == 0:
        raise ValueError('k nao pode ser zero')
    return sum(1 for v in valores if v % k == 0)
```

Explicacao:
Varre a lista uma vez, custo O(n).

Casos de teste:
```python
test_cases = [
    {'input': [[1, 2, 3, 4, 5, 6], 2], 'expected_output': 3},
    {'input': [[10, 20, 25, 40], 5], 'expected_output': 4},
    {'input': [[7, 11, 13], 2], 'expected_output': 0},
]
```

---

## [PY-0196] Remover duplicados preservando ordem #196
- Categoria: busca
- Dificuldade: intermediario
- Tipo: prever saida do codigo
- Assinatura: def resolver_0196(valores):

Descricao:
Dada uma lista, remova duplicados mantendo a primeira ocorrencia de cada elemento.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[1, 2, 2, 3, 1, 4]]]
Exemplo de saida:
[[1, 2, 3, 4]]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0196(valores):
    vistos = set()
    saida = []
    for v in valores:
        if v not in vistos:
            vistos.add(v)
            saida.append(v)
    return saida
```

Explicacao:
Set para rastrear vistos e lista para manter ordem, O(n).

Casos de teste:
```python
test_cases = [
    {'input': [[1, 2, 2, 3, 1, 4]], 'expected_output': [1, 2, 3, 4]},
    {'input': [['a', 'b', 'a', 'c']], 'expected_output': ['a', 'b', 'c']},
    {'input': [[]], 'expected_output': []},
]
```

---

## [PY-0197] Busca binaria indice #197
- Categoria: ordenacao
- Dificuldade: intermediario
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0197(valores, alvo):

Descricao:
Implemente busca binaria em lista ordenada e retorne o indice do alvo ou -1 se nao existir.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[1, 3, 5, 7, 9], 7]]
Exemplo de saida:
[3]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0197(valores, alvo):
    ini, fim = 0, len(valores) - 1
    while ini <= fim:
        meio = (ini + fim) // 2
        if valores[meio] == alvo:
            return meio
        if valores[meio] < alvo:
            ini = meio + 1
        else:
            fim = meio - 1
    return -1
```

Explicacao:
Busca binaria divide o espaco pela metade, O(log n).

Casos de teste:
```python
test_cases = [
    {'input': [[1, 3, 5, 7, 9], 7], 'expected_output': 3},
    {'input': [[2, 4, 6, 8], 5], 'expected_output': -1},
    {'input': [[10], 10], 'expected_output': 0},
]
```

---

## [PY-0198] MDC euclidiano #198
- Categoria: algoritmos matematicos
- Dificuldade: iniciante
- Tipo: resolver problema logico
- Assinatura: def resolver_0198(a, b):

Descricao:
Implemente o algoritmo de Euclides para retornar o maximo divisor comum entre dois inteiros positivos.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[21, 26]]
Exemplo de saida:
[1]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0198(a, b):
    while b:
        a, b = b, a % b
    return abs(a)
```

Explicacao:
O algoritmo de Euclides reduz o problema usando resto, eficiente em O(log min(a,b)).

Casos de teste:
```python
test_cases = [
    {'input': [21, 26], 'expected_output': 1},
    {'input': [54, 24], 'expected_output': 6},
    {'input': [7, 13], 'expected_output': 1},
]
```

---

## [PY-0199] Fibonacci n-esimo #199
- Categoria: funcoes
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0199(n):

Descricao:
Retorne o n-esimo numero de Fibonacci considerando F(0)=0 e F(1)=1.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[7]]
Exemplo de saida:
[13]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0199(n):
    if n < 0:
        raise ValueError('n deve ser >= 0')
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```

Explicacao:
Implementacao iterativa evita custo exponencial da recursao pura.

Casos de teste:
```python
test_cases = [
    {'input': [0], 'expected_output': 0},
    {'input': [1], 'expected_output': 1},
    {'input': [7], 'expected_output': 13},
]
```

---

## [PY-0200] Balanceamento de parenteses #200
- Categoria: recursao
- Dificuldade: intermediario
- Tipo: completar codigo
- Assinatura: def resolver_0200(texto):

Descricao:
Dada uma string com parenteses, colchetes e chaves, retorne True se estiver balanceada.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[['([]){}'], ['([)]']]
Exemplo de saida:
[True, False]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0200(texto):
    pares = {')': '(', ']': '[', '}': '{'}
    pilha = []
    for ch in texto:
        if ch in '([{':
            pilha.append(ch)
        elif ch in pares:
            if not pilha or pilha[-1] != pares[ch]:
                return False
            pilha.pop()
    return not pilha
```

Explicacao:
A pilha modela a abertura/fechamento em ordem, O(n).

Casos de teste:
```python
test_cases = [
    {'input': ['([]){}'], 'expected_output': True},
    {'input': ['([)]'], 'expected_output': False},
    {'input': ['((()))'], 'expected_output': True},
]
```

---
