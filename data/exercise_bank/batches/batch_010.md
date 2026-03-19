## [PY-0451] Fibonacci n-esimo #451
- Categoria: dicionarios
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0451(n):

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
def resolver_0451(n):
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

## [PY-0452] Balanceamento de parenteses #452
- Categoria: conjuntos
- Dificuldade: intermediario
- Tipo: completar codigo
- Assinatura: def resolver_0452(texto):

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
def resolver_0452(texto):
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

## [PY-0453] Soma de coluna CSV #453
- Categoria: strings
- Dificuldade: especialista
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0453(csv_texto, coluna):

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
def resolver_0453(csv_texto, coluna):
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

## [PY-0454] Carteira de transacoes #454
- Categoria: arquivos
- Dificuldade: intermediario
- Tipo: prever saida do codigo
- Assinatura: def resolver_0454(transacoes):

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
def resolver_0454(transacoes):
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

## [PY-0455] Ordenar pares primeiro #455
- Categoria: parsing de dados
- Dificuldade: intermediario
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0455(valores):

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
def resolver_0455(valores):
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

## [PY-0456] Frequencia de palavras #456
- Categoria: busca
- Dificuldade: iniciante
- Tipo: resolver problema logico
- Assinatura: def resolver_0456(texto):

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
def resolver_0456(texto):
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

## [PY-0457] Soma controlada #457
- Categoria: ordenacao
- Dificuldade: intermediario
- Tipo: escrever funcao
- Assinatura: def resolver_0457(a, b):

Descricao:
Implemente uma funcao que recebe dois inteiros e retorna a soma. Use validacao minima para garantir que a entrada e numerica.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[4, 10], [10, 5]]
Exemplo de saida:
[14, 15]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0457(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError('entrada invalida')
    return a + b
```

Explicacao:
A solucao aplica validacao de tipo e retorna a soma em O(1).

Casos de teste:
```python
test_cases = [
    {'input': [4, 10], 'expected_output': 14},
    {'input': [10, 5], 'expected_output': 15},
    {'input': [-2, 8], 'expected_output': 6},
]
```

---

## [PY-0458] Contar vogais #458
- Categoria: algoritmos matematicos
- Dificuldade: iniciante
- Tipo: completar codigo
- Assinatura: def resolver_0458(texto):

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
def resolver_0458(texto):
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

## [PY-0459] Multiplos em lista #459
- Categoria: funcoes
- Dificuldade: avancado
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0459(valores, k):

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
- 1 <= tamanho da entrada <= 10^5
- Tempo esperado: O(n) ou O(n log n)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0459(valores, k):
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

## [PY-0460] Remover duplicados preservando ordem #460
- Categoria: recursao
- Dificuldade: especialista
- Tipo: prever saida do codigo
- Assinatura: def resolver_0460(valores):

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
- 1 <= tamanho da entrada <= 10^6
- Evite solucoes quadratica O(n^2)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0460(valores):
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

## [PY-0461] Busca binaria indice #461
- Categoria: lambda
- Dificuldade: intermediario
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0461(valores, alvo):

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
def resolver_0461(valores, alvo):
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

## [PY-0462] MDC euclidiano #462
- Categoria: classes
- Dificuldade: iniciante
- Tipo: resolver problema logico
- Assinatura: def resolver_0462(a, b):

Descricao:
Implemente o algoritmo de Euclides para retornar o maximo divisor comum entre dois inteiros positivos.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[20, 24]]
Exemplo de saida:
[4]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0462(a, b):
    while b:
        a, b = b, a % b
    return abs(a)
```

Explicacao:
O algoritmo de Euclides reduz o problema usando resto, eficiente em O(log min(a,b)).

Casos de teste:
```python
test_cases = [
    {'input': [20, 24], 'expected_output': 4},
    {'input': [54, 24], 'expected_output': 6},
    {'input': [7, 13], 'expected_output': 1},
]
```

---

## [PY-0463] Fibonacci n-esimo #463
- Categoria: heranca
- Dificuldade: intermediario
- Tipo: escrever funcao
- Assinatura: def resolver_0463(n):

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
def resolver_0463(n):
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

## [PY-0464] Balanceamento de parenteses #464
- Categoria: encapsulamento
- Dificuldade: iniciante
- Tipo: completar codigo
- Assinatura: def resolver_0464(texto):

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
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0464(texto):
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

## [PY-0465] Soma de coluna CSV #465
- Categoria: polimorfismo
- Dificuldade: iniciante
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0465(csv_texto, coluna):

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
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0465(csv_texto, coluna):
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

## [PY-0466] Carteira de transacoes #466
- Categoria: otimizacao de algoritmos
- Dificuldade: intermediario
- Tipo: prever saida do codigo
- Assinatura: def resolver_0466(transacoes):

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
def resolver_0466(transacoes):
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

## [PY-0467] Ordenar pares primeiro #467
- Categoria: grandes conjuntos de dados
- Dificuldade: iniciante
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0467(valores):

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
def resolver_0467(valores):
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

## [PY-0468] Frequencia de palavras #468
- Categoria: logica complexa
- Dificuldade: avancado
- Tipo: resolver problema logico
- Assinatura: def resolver_0468(texto):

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
def resolver_0468(texto):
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

## [PY-0469] Soma controlada #469
- Categoria: logica de programacao
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0469(a, b):

Descricao:
Implemente uma funcao que recebe dois inteiros e retorna a soma. Use validacao minima para garantir que a entrada e numerica.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[2, 4], [10, 5]]
Exemplo de saida:
[6, 15]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0469(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError('entrada invalida')
    return a + b
```

Explicacao:
A solucao aplica validacao de tipo e retorna a soma em O(1).

Casos de teste:
```python
test_cases = [
    {'input': [2, 4], 'expected_output': 6},
    {'input': [10, 5], 'expected_output': 15},
    {'input': [-2, 8], 'expected_output': 6},
]
```

---

## [PY-0470] Contar vogais #470
- Categoria: variaveis
- Dificuldade: iniciante
- Tipo: completar codigo
- Assinatura: def resolver_0470(texto):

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
def resolver_0470(texto):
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

## [PY-0471] Multiplos em lista #471
- Categoria: operadores
- Dificuldade: especialista
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0471(valores, k):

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
def resolver_0471(valores, k):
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

## [PY-0472] Remover duplicados preservando ordem #472
- Categoria: condicionais
- Dificuldade: iniciante
- Tipo: prever saida do codigo
- Assinatura: def resolver_0472(valores):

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
def resolver_0472(valores):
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

## [PY-0473] Busca binaria indice #473
- Categoria: loops
- Dificuldade: intermediario
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0473(valores, alvo):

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
def resolver_0473(valores, alvo):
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

## [PY-0474] MDC euclidiano #474
- Categoria: controle de fluxo avancado
- Dificuldade: intermediario
- Tipo: resolver problema logico
- Assinatura: def resolver_0474(a, b):

Descricao:
Implemente o algoritmo de Euclides para retornar o maximo divisor comum entre dois inteiros positivos.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[22, 29]]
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
def resolver_0474(a, b):
    while b:
        a, b = b, a % b
    return abs(a)
```

Explicacao:
O algoritmo de Euclides reduz o problema usando resto, eficiente em O(log min(a,b)).

Casos de teste:
```python
test_cases = [
    {'input': [22, 29], 'expected_output': 1},
    {'input': [54, 24], 'expected_output': 6},
    {'input': [7, 13], 'expected_output': 1},
]
```

---

## [PY-0475] Fibonacci n-esimo #475
- Categoria: listas
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0475(n):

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
def resolver_0475(n):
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

## [PY-0476] Balanceamento de parenteses #476
- Categoria: tuplas
- Dificuldade: avancado
- Tipo: completar codigo
- Assinatura: def resolver_0476(texto):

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
def resolver_0476(texto):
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

## [PY-0477] Soma de coluna CSV #477
- Categoria: dicionarios
- Dificuldade: avancado
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0477(csv_texto, coluna):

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
def resolver_0477(csv_texto, coluna):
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

## [PY-0478] Carteira de transacoes #478
- Categoria: conjuntos
- Dificuldade: avancado
- Tipo: prever saida do codigo
- Assinatura: def resolver_0478(transacoes):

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
- 1 <= tamanho da entrada <= 10^5
- Tempo esperado: O(n) ou O(n log n)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0478(transacoes):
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

## [PY-0479] Ordenar pares primeiro #479
- Categoria: strings
- Dificuldade: avancado
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0479(valores):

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
- 1 <= tamanho da entrada <= 10^5
- Tempo esperado: O(n) ou O(n log n)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0479(valores):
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

## [PY-0480] Frequencia de palavras #480
- Categoria: arquivos
- Dificuldade: avancado
- Tipo: resolver problema logico
- Assinatura: def resolver_0480(texto):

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
def resolver_0480(texto):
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

## [PY-0481] Soma controlada #481
- Categoria: parsing de dados
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0481(a, b):

Descricao:
Implemente uma funcao que recebe dois inteiros e retorna a soma. Use validacao minima para garantir que a entrada e numerica.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[7, 7], [10, 5]]
Exemplo de saida:
[14, 15]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0481(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError('entrada invalida')
    return a + b
```

Explicacao:
A solucao aplica validacao de tipo e retorna a soma em O(1).

Casos de teste:
```python
test_cases = [
    {'input': [7, 7], 'expected_output': 14},
    {'input': [10, 5], 'expected_output': 15},
    {'input': [-2, 8], 'expected_output': 6},
]
```

---

## [PY-0482] Contar vogais #482
- Categoria: busca
- Dificuldade: iniciante
- Tipo: completar codigo
- Assinatura: def resolver_0482(texto):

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
def resolver_0482(texto):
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

## [PY-0483] Multiplos em lista #483
- Categoria: ordenacao
- Dificuldade: especialista
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0483(valores, k):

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
- 1 <= tamanho da entrada <= 10^6
- Evite solucoes quadratica O(n^2)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0483(valores, k):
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

## [PY-0484] Remover duplicados preservando ordem #484
- Categoria: algoritmos matematicos
- Dificuldade: intermediario
- Tipo: prever saida do codigo
- Assinatura: def resolver_0484(valores):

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
def resolver_0484(valores):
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

## [PY-0485] Busca binaria indice #485
- Categoria: funcoes
- Dificuldade: intermediario
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0485(valores, alvo):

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
def resolver_0485(valores, alvo):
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

## [PY-0486] MDC euclidiano #486
- Categoria: recursao
- Dificuldade: iniciante
- Tipo: resolver problema logico
- Assinatura: def resolver_0486(a, b):

Descricao:
Implemente o algoritmo de Euclides para retornar o maximo divisor comum entre dois inteiros positivos.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[19, 27]]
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
def resolver_0486(a, b):
    while b:
        a, b = b, a % b
    return abs(a)
```

Explicacao:
O algoritmo de Euclides reduz o problema usando resto, eficiente em O(log min(a,b)).

Casos de teste:
```python
test_cases = [
    {'input': [19, 27], 'expected_output': 1},
    {'input': [54, 24], 'expected_output': 6},
    {'input': [7, 13], 'expected_output': 1},
]
```

---

## [PY-0487] Fibonacci n-esimo #487
- Categoria: lambda
- Dificuldade: intermediario
- Tipo: escrever funcao
- Assinatura: def resolver_0487(n):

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
def resolver_0487(n):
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

## [PY-0488] Balanceamento de parenteses #488
- Categoria: classes
- Dificuldade: especialista
- Tipo: completar codigo
- Assinatura: def resolver_0488(texto):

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
def resolver_0488(texto):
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

## [PY-0489] Soma de coluna CSV #489
- Categoria: heranca
- Dificuldade: avancado
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0489(csv_texto, coluna):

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
def resolver_0489(csv_texto, coluna):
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

## [PY-0490] Carteira de transacoes #490
- Categoria: encapsulamento
- Dificuldade: intermediario
- Tipo: prever saida do codigo
- Assinatura: def resolver_0490(transacoes):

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
def resolver_0490(transacoes):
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

## [PY-0491] Ordenar pares primeiro #491
- Categoria: polimorfismo
- Dificuldade: intermediario
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0491(valores):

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
def resolver_0491(valores):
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

## [PY-0492] Frequencia de palavras #492
- Categoria: otimizacao de algoritmos
- Dificuldade: intermediario
- Tipo: resolver problema logico
- Assinatura: def resolver_0492(texto):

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
def resolver_0492(texto):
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

## [PY-0493] Soma controlada #493
- Categoria: grandes conjuntos de dados
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0493(a, b):

Descricao:
Implemente uma funcao que recebe dois inteiros e retorna a soma. Use validacao minima para garantir que a entrada e numerica.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[5, 10], [10, 5]]
Exemplo de saida:
[15, 15]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0493(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError('entrada invalida')
    return a + b
```

Explicacao:
A solucao aplica validacao de tipo e retorna a soma em O(1).

Casos de teste:
```python
test_cases = [
    {'input': [5, 10], 'expected_output': 15},
    {'input': [10, 5], 'expected_output': 15},
    {'input': [-2, 8], 'expected_output': 6},
]
```

---

## [PY-0494] Contar vogais #494
- Categoria: logica complexa
- Dificuldade: iniciante
- Tipo: completar codigo
- Assinatura: def resolver_0494(texto):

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
def resolver_0494(texto):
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

## [PY-0495] Multiplos em lista #495
- Categoria: logica de programacao
- Dificuldade: iniciante
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0495(valores, k):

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
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0495(valores, k):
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

## [PY-0496] Remover duplicados preservando ordem #496
- Categoria: variaveis
- Dificuldade: intermediario
- Tipo: prever saida do codigo
- Assinatura: def resolver_0496(valores):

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
def resolver_0496(valores):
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

## [PY-0497] Busca binaria indice #497
- Categoria: operadores
- Dificuldade: intermediario
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0497(valores, alvo):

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
def resolver_0497(valores, alvo):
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

## [PY-0498] MDC euclidiano #498
- Categoria: condicionais
- Dificuldade: intermediario
- Tipo: resolver problema logico
- Assinatura: def resolver_0498(a, b):

Descricao:
Implemente o algoritmo de Euclides para retornar o maximo divisor comum entre dois inteiros positivos.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[21, 25]]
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
def resolver_0498(a, b):
    while b:
        a, b = b, a % b
    return abs(a)
```

Explicacao:
O algoritmo de Euclides reduz o problema usando resto, eficiente em O(log min(a,b)).

Casos de teste:
```python
test_cases = [
    {'input': [21, 25], 'expected_output': 1},
    {'input': [54, 24], 'expected_output': 6},
    {'input': [7, 13], 'expected_output': 1},
]
```

---

## [PY-0499] Fibonacci n-esimo #499
- Categoria: loops
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0499(n):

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
def resolver_0499(n):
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

## [PY-0500] Balanceamento de parenteses #500
- Categoria: controle de fluxo avancado
- Dificuldade: intermediario
- Tipo: completar codigo
- Assinatura: def resolver_0500(texto):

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
def resolver_0500(texto):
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
