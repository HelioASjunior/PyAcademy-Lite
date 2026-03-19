## [PY-0351] Multiplos em lista #351
- Categoria: parsing de dados
- Dificuldade: especialista
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0351(valores, k):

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
def resolver_0351(valores, k):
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

## [PY-0352] Remover duplicados preservando ordem #352
- Categoria: busca
- Dificuldade: intermediario
- Tipo: prever saida do codigo
- Assinatura: def resolver_0352(valores):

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
def resolver_0352(valores):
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

## [PY-0353] Busca binaria indice #353
- Categoria: ordenacao
- Dificuldade: avancado
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0353(valores, alvo):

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
- 1 <= tamanho da entrada <= 10^5
- Tempo esperado: O(n) ou O(n log n)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0353(valores, alvo):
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

## [PY-0354] MDC euclidiano #354
- Categoria: algoritmos matematicos
- Dificuldade: iniciante
- Tipo: resolver problema logico
- Assinatura: def resolver_0354(a, b):

Descricao:
Implemente o algoritmo de Euclides para retornar o maximo divisor comum entre dois inteiros positivos.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[22, 28]]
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
def resolver_0354(a, b):
    while b:
        a, b = b, a % b
    return abs(a)
```

Explicacao:
O algoritmo de Euclides reduz o problema usando resto, eficiente em O(log min(a,b)).

Casos de teste:
```python
test_cases = [
    {'input': [22, 28], 'expected_output': 2},
    {'input': [54, 24], 'expected_output': 6},
    {'input': [7, 13], 'expected_output': 1},
]
```

---

## [PY-0355] Fibonacci n-esimo #355
- Categoria: funcoes
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0355(n):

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
def resolver_0355(n):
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

## [PY-0356] Balanceamento de parenteses #356
- Categoria: recursao
- Dificuldade: iniciante
- Tipo: completar codigo
- Assinatura: def resolver_0356(texto):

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
def resolver_0356(texto):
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

## [PY-0357] Soma de coluna CSV #357
- Categoria: lambda
- Dificuldade: avancado
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0357(csv_texto, coluna):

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
def resolver_0357(csv_texto, coluna):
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

## [PY-0358] Carteira de transacoes #358
- Categoria: classes
- Dificuldade: avancado
- Tipo: prever saida do codigo
- Assinatura: def resolver_0358(transacoes):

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
def resolver_0358(transacoes):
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

## [PY-0359] Ordenar pares primeiro #359
- Categoria: heranca
- Dificuldade: iniciante
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0359(valores):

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
def resolver_0359(valores):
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

## [PY-0360] Frequencia de palavras #360
- Categoria: encapsulamento
- Dificuldade: intermediario
- Tipo: resolver problema logico
- Assinatura: def resolver_0360(texto):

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
def resolver_0360(texto):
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

## [PY-0361] Soma controlada #361
- Categoria: polimorfismo
- Dificuldade: especialista
- Tipo: escrever funcao
- Assinatura: def resolver_0361(a, b):

Descricao:
Implemente uma funcao que recebe dois inteiros e retorna a soma. Use validacao minima para garantir que a entrada e numerica.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[6, 4], [10, 5]]
Exemplo de saida:
[10, 15]

Restricoes:
- 1 <= tamanho da entrada <= 10^6
- Evite solucoes quadratica O(n^2)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0361(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError('entrada invalida')
    return a + b
```

Explicacao:
A solucao aplica validacao de tipo e retorna a soma em O(1).

Casos de teste:
```python
test_cases = [
    {'input': [6, 4], 'expected_output': 10},
    {'input': [10, 5], 'expected_output': 15},
    {'input': [-2, 8], 'expected_output': 6},
]
```

---

## [PY-0362] Contar vogais #362
- Categoria: otimizacao de algoritmos
- Dificuldade: intermediario
- Tipo: completar codigo
- Assinatura: def resolver_0362(texto):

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
def resolver_0362(texto):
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

## [PY-0363] Multiplos em lista #363
- Categoria: grandes conjuntos de dados
- Dificuldade: intermediario
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0363(valores, k):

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
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0363(valores, k):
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

## [PY-0364] Remover duplicados preservando ordem #364
- Categoria: logica complexa
- Dificuldade: iniciante
- Tipo: prever saida do codigo
- Assinatura: def resolver_0364(valores):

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
def resolver_0364(valores):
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

## [PY-0365] Busca binaria indice #365
- Categoria: logica de programacao
- Dificuldade: intermediario
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0365(valores, alvo):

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
def resolver_0365(valores, alvo):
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

## [PY-0366] MDC euclidiano #366
- Categoria: variaveis
- Dificuldade: avancado
- Tipo: resolver problema logico
- Assinatura: def resolver_0366(a, b):

Descricao:
Implemente o algoritmo de Euclides para retornar o maximo divisor comum entre dois inteiros positivos.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[19, 26]]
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
def resolver_0366(a, b):
    while b:
        a, b = b, a % b
    return abs(a)
```

Explicacao:
O algoritmo de Euclides reduz o problema usando resto, eficiente em O(log min(a,b)).

Casos de teste:
```python
test_cases = [
    {'input': [19, 26], 'expected_output': 1},
    {'input': [54, 24], 'expected_output': 6},
    {'input': [7, 13], 'expected_output': 1},
]
```

---

## [PY-0367] Fibonacci n-esimo #367
- Categoria: operadores
- Dificuldade: especialista
- Tipo: escrever funcao
- Assinatura: def resolver_0367(n):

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
def resolver_0367(n):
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

## [PY-0368] Balanceamento de parenteses #368
- Categoria: condicionais
- Dificuldade: intermediario
- Tipo: completar codigo
- Assinatura: def resolver_0368(texto):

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
def resolver_0368(texto):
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

## [PY-0369] Soma de coluna CSV #369
- Categoria: loops
- Dificuldade: especialista
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0369(csv_texto, coluna):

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
def resolver_0369(csv_texto, coluna):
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

## [PY-0370] Carteira de transacoes #370
- Categoria: controle de fluxo avancado
- Dificuldade: avancado
- Tipo: prever saida do codigo
- Assinatura: def resolver_0370(transacoes):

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
def resolver_0370(transacoes):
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

## [PY-0371] Ordenar pares primeiro #371
- Categoria: listas
- Dificuldade: iniciante
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0371(valores):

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
def resolver_0371(valores):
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

## [PY-0372] Frequencia de palavras #372
- Categoria: tuplas
- Dificuldade: avancado
- Tipo: resolver problema logico
- Assinatura: def resolver_0372(texto):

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
def resolver_0372(texto):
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

## [PY-0373] Soma controlada #373
- Categoria: dicionarios
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0373(a, b):

Descricao:
Implemente uma funcao que recebe dois inteiros e retorna a soma. Use validacao minima para garantir que a entrada e numerica.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[4, 7], [10, 5]]
Exemplo de saida:
[11, 15]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0373(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError('entrada invalida')
    return a + b
```

Explicacao:
A solucao aplica validacao de tipo e retorna a soma em O(1).

Casos de teste:
```python
test_cases = [
    {'input': [4, 7], 'expected_output': 11},
    {'input': [10, 5], 'expected_output': 15},
    {'input': [-2, 8], 'expected_output': 6},
]
```

---

## [PY-0374] Contar vogais #374
- Categoria: conjuntos
- Dificuldade: especialista
- Tipo: completar codigo
- Assinatura: def resolver_0374(texto):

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
- 1 <= tamanho da entrada <= 10^6
- Evite solucoes quadratica O(n^2)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0374(texto):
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

## [PY-0375] Multiplos em lista #375
- Categoria: strings
- Dificuldade: iniciante
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0375(valores, k):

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
def resolver_0375(valores, k):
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

## [PY-0376] Remover duplicados preservando ordem #376
- Categoria: arquivos
- Dificuldade: avancado
- Tipo: prever saida do codigo
- Assinatura: def resolver_0376(valores):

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
def resolver_0376(valores):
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

## [PY-0377] Busca binaria indice #377
- Categoria: parsing de dados
- Dificuldade: avancado
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0377(valores, alvo):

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
- 1 <= tamanho da entrada <= 10^5
- Tempo esperado: O(n) ou O(n log n)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0377(valores, alvo):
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

## [PY-0378] MDC euclidiano #378
- Categoria: busca
- Dificuldade: iniciante
- Tipo: resolver problema logico
- Assinatura: def resolver_0378(a, b):

Descricao:
Implemente o algoritmo de Euclides para retornar o maximo divisor comum entre dois inteiros positivos.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[21, 24]]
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
def resolver_0378(a, b):
    while b:
        a, b = b, a % b
    return abs(a)
```

Explicacao:
O algoritmo de Euclides reduz o problema usando resto, eficiente em O(log min(a,b)).

Casos de teste:
```python
test_cases = [
    {'input': [21, 24], 'expected_output': 3},
    {'input': [54, 24], 'expected_output': 6},
    {'input': [7, 13], 'expected_output': 1},
]
```

---

## [PY-0379] Fibonacci n-esimo #379
- Categoria: ordenacao
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0379(n):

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
def resolver_0379(n):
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

## [PY-0380] Balanceamento de parenteses #380
- Categoria: algoritmos matematicos
- Dificuldade: avancado
- Tipo: completar codigo
- Assinatura: def resolver_0380(texto):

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
def resolver_0380(texto):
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

## [PY-0381] Soma de coluna CSV #381
- Categoria: funcoes
- Dificuldade: especialista
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0381(csv_texto, coluna):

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
def resolver_0381(csv_texto, coluna):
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

## [PY-0382] Carteira de transacoes #382
- Categoria: recursao
- Dificuldade: iniciante
- Tipo: prever saida do codigo
- Assinatura: def resolver_0382(transacoes):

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
def resolver_0382(transacoes):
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

## [PY-0383] Ordenar pares primeiro #383
- Categoria: lambda
- Dificuldade: iniciante
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0383(valores):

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
def resolver_0383(valores):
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

## [PY-0384] Frequencia de palavras #384
- Categoria: classes
- Dificuldade: intermediario
- Tipo: resolver problema logico
- Assinatura: def resolver_0384(texto):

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
def resolver_0384(texto):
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

## [PY-0385] Soma controlada #385
- Categoria: heranca
- Dificuldade: especialista
- Tipo: escrever funcao
- Assinatura: def resolver_0385(a, b):

Descricao:
Implemente uma funcao que recebe dois inteiros e retorna a soma. Use validacao minima para garantir que a entrada e numerica.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[2, 10], [10, 5]]
Exemplo de saida:
[12, 15]

Restricoes:
- 1 <= tamanho da entrada <= 10^6
- Evite solucoes quadratica O(n^2)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0385(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError('entrada invalida')
    return a + b
```

Explicacao:
A solucao aplica validacao de tipo e retorna a soma em O(1).

Casos de teste:
```python
test_cases = [
    {'input': [2, 10], 'expected_output': 12},
    {'input': [10, 5], 'expected_output': 15},
    {'input': [-2, 8], 'expected_output': 6},
]
```

---

## [PY-0386] Contar vogais #386
- Categoria: encapsulamento
- Dificuldade: iniciante
- Tipo: completar codigo
- Assinatura: def resolver_0386(texto):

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
def resolver_0386(texto):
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

## [PY-0387] Multiplos em lista #387
- Categoria: polimorfismo
- Dificuldade: intermediario
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0387(valores, k):

Descricao:
Receba uma lista de inteiros e um divisor k. Retorne quantos elementos sao multiplos de k.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[[1, 2, 3, 4, 5, 6], 4]]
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
def resolver_0387(valores, k):
    if k == 0:
        raise ValueError('k nao pode ser zero')
    return sum(1 for v in valores if v % k == 0)
```

Explicacao:
Varre a lista uma vez, custo O(n).

Casos de teste:
```python
test_cases = [
    {'input': [[1, 2, 3, 4, 5, 6], 4], 'expected_output': 1},
    {'input': [[10, 20, 25, 40], 5], 'expected_output': 4},
    {'input': [[7, 11, 13], 2], 'expected_output': 0},
]
```

---

## [PY-0388] Remover duplicados preservando ordem #388
- Categoria: otimizacao de algoritmos
- Dificuldade: iniciante
- Tipo: prever saida do codigo
- Assinatura: def resolver_0388(valores):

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
def resolver_0388(valores):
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

## [PY-0389] Busca binaria indice #389
- Categoria: grandes conjuntos de dados
- Dificuldade: iniciante
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0389(valores, alvo):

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
def resolver_0389(valores, alvo):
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

## [PY-0390] MDC euclidiano #390
- Categoria: logica complexa
- Dificuldade: iniciante
- Tipo: resolver problema logico
- Assinatura: def resolver_0390(a, b):

Descricao:
Implemente o algoritmo de Euclides para retornar o maximo divisor comum entre dois inteiros positivos.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[18, 29]]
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
def resolver_0390(a, b):
    while b:
        a, b = b, a % b
    return abs(a)
```

Explicacao:
O algoritmo de Euclides reduz o problema usando resto, eficiente em O(log min(a,b)).

Casos de teste:
```python
test_cases = [
    {'input': [18, 29], 'expected_output': 1},
    {'input': [54, 24], 'expected_output': 6},
    {'input': [7, 13], 'expected_output': 1},
]
```

---

## [PY-0391] Fibonacci n-esimo #391
- Categoria: logica de programacao
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0391(n):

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
def resolver_0391(n):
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

## [PY-0392] Balanceamento de parenteses #392
- Categoria: variaveis
- Dificuldade: avancado
- Tipo: completar codigo
- Assinatura: def resolver_0392(texto):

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
def resolver_0392(texto):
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

## [PY-0393] Soma de coluna CSV #393
- Categoria: operadores
- Dificuldade: iniciante
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0393(csv_texto, coluna):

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
def resolver_0393(csv_texto, coluna):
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

## [PY-0394] Carteira de transacoes #394
- Categoria: condicionais
- Dificuldade: iniciante
- Tipo: prever saida do codigo
- Assinatura: def resolver_0394(transacoes):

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
def resolver_0394(transacoes):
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

## [PY-0395] Ordenar pares primeiro #395
- Categoria: loops
- Dificuldade: iniciante
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0395(valores):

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
def resolver_0395(valores):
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

## [PY-0396] Frequencia de palavras #396
- Categoria: controle de fluxo avancado
- Dificuldade: intermediario
- Tipo: resolver problema logico
- Assinatura: def resolver_0396(texto):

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
def resolver_0396(texto):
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

## [PY-0397] Soma controlada #397
- Categoria: listas
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0397(a, b):

Descricao:
Implemente uma funcao que recebe dois inteiros e retorna a soma. Use validacao minima para garantir que a entrada e numerica.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[7, 4], [10, 5]]
Exemplo de saida:
[11, 15]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0397(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError('entrada invalida')
    return a + b
```

Explicacao:
A solucao aplica validacao de tipo e retorna a soma em O(1).

Casos de teste:
```python
test_cases = [
    {'input': [7, 4], 'expected_output': 11},
    {'input': [10, 5], 'expected_output': 15},
    {'input': [-2, 8], 'expected_output': 6},
]
```

---

## [PY-0398] Contar vogais #398
- Categoria: tuplas
- Dificuldade: intermediario
- Tipo: completar codigo
- Assinatura: def resolver_0398(texto):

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
def resolver_0398(texto):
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

## [PY-0399] Multiplos em lista #399
- Categoria: dicionarios
- Dificuldade: intermediario
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0399(valores, k):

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
def resolver_0399(valores, k):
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

## [PY-0400] Remover duplicados preservando ordem #400
- Categoria: conjuntos
- Dificuldade: especialista
- Tipo: prever saida do codigo
- Assinatura: def resolver_0400(valores):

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
def resolver_0400(valores):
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
