## [PY-0601] Soma controlada #601
- Categoria: operadores
- Dificuldade: avancado
- Tipo: escrever funcao
- Assinatura: def resolver_0601(a, b):

Descricao:
Implemente uma funcao que recebe dois inteiros e retorna a soma. Use validacao minima para garantir que a entrada e numerica.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[8, 10], [10, 5]]
Exemplo de saida:
[18, 15]

Restricoes:
- 1 <= tamanho da entrada <= 10^5
- Tempo esperado: O(n) ou O(n log n)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0601(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError('entrada invalida')
    return a + b
```

Explicacao:
A solucao aplica validacao de tipo e retorna a soma em O(1).

Casos de teste:
```python
test_cases = [
    {'input': [8, 10], 'expected_output': 18},
    {'input': [10, 5], 'expected_output': 15},
    {'input': [-2, 8], 'expected_output': 6},
]
```

---

## [PY-0602] Contar vogais #602
- Categoria: condicionais
- Dificuldade: iniciante
- Tipo: completar codigo
- Assinatura: def resolver_0602(texto):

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
def resolver_0602(texto):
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

## [PY-0603] Multiplos em lista #603
- Categoria: loops
- Dificuldade: iniciante
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0603(valores, k):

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
def resolver_0603(valores, k):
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

## [PY-0604] Remover duplicados preservando ordem #604
- Categoria: controle de fluxo avancado
- Dificuldade: especialista
- Tipo: prever saida do codigo
- Assinatura: def resolver_0604(valores):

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
def resolver_0604(valores):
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

## [PY-0605] Busca binaria indice #605
- Categoria: listas
- Dificuldade: intermediario
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0605(valores, alvo):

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
def resolver_0605(valores, alvo):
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

## [PY-0606] MDC euclidiano #606
- Categoria: tuplas
- Dificuldade: iniciante
- Tipo: resolver problema logico
- Assinatura: def resolver_0606(a, b):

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
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0606(a, b):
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

## [PY-0607] Fibonacci n-esimo #607
- Categoria: dicionarios
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0607(n):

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
def resolver_0607(n):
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

## [PY-0608] Balanceamento de parenteses #608
- Categoria: conjuntos
- Dificuldade: avancado
- Tipo: completar codigo
- Assinatura: def resolver_0608(texto):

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
def resolver_0608(texto):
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

## [PY-0609] Soma de coluna CSV #609
- Categoria: strings
- Dificuldade: avancado
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0609(csv_texto, coluna):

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
def resolver_0609(csv_texto, coluna):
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

## [PY-0610] Carteira de transacoes #610
- Categoria: arquivos
- Dificuldade: iniciante
- Tipo: prever saida do codigo
- Assinatura: def resolver_0610(transacoes):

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
def resolver_0610(transacoes):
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

## [PY-0611] Ordenar pares primeiro #611
- Categoria: parsing de dados
- Dificuldade: intermediario
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0611(valores):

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
def resolver_0611(valores):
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

## [PY-0612] Frequencia de palavras #612
- Categoria: busca
- Dificuldade: iniciante
- Tipo: resolver problema logico
- Assinatura: def resolver_0612(texto):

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
def resolver_0612(texto):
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

## [PY-0613] Soma controlada #613
- Categoria: ordenacao
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0613(a, b):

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
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0613(a, b):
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

## [PY-0614] Contar vogais #614
- Categoria: algoritmos matematicos
- Dificuldade: avancado
- Tipo: completar codigo
- Assinatura: def resolver_0614(texto):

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
- 1 <= tamanho da entrada <= 10^5
- Tempo esperado: O(n) ou O(n log n)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0614(texto):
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

## [PY-0615] Multiplos em lista #615
- Categoria: funcoes
- Dificuldade: intermediario
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0615(valores, k):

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
def resolver_0615(valores, k):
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

## [PY-0616] Remover duplicados preservando ordem #616
- Categoria: recursao
- Dificuldade: intermediario
- Tipo: prever saida do codigo
- Assinatura: def resolver_0616(valores):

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
def resolver_0616(valores):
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

## [PY-0617] Busca binaria indice #617
- Categoria: lambda
- Dificuldade: avancado
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0617(valores, alvo):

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
def resolver_0617(valores, alvo):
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

## [PY-0618] MDC euclidiano #618
- Categoria: classes
- Dificuldade: especialista
- Tipo: resolver problema logico
- Assinatura: def resolver_0618(a, b):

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
- 1 <= tamanho da entrada <= 10^6
- Evite solucoes quadratica O(n^2)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0618(a, b):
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

## [PY-0619] Fibonacci n-esimo #619
- Categoria: heranca
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0619(n):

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
def resolver_0619(n):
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

## [PY-0620] Balanceamento de parenteses #620
- Categoria: encapsulamento
- Dificuldade: iniciante
- Tipo: completar codigo
- Assinatura: def resolver_0620(texto):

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
def resolver_0620(texto):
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

## [PY-0621] Soma de coluna CSV #621
- Categoria: polimorfismo
- Dificuldade: intermediario
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0621(csv_texto, coluna):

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
def resolver_0621(csv_texto, coluna):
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

## [PY-0622] Carteira de transacoes #622
- Categoria: otimizacao de algoritmos
- Dificuldade: intermediario
- Tipo: prever saida do codigo
- Assinatura: def resolver_0622(transacoes):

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
def resolver_0622(transacoes):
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

## [PY-0623] Ordenar pares primeiro #623
- Categoria: grandes conjuntos de dados
- Dificuldade: avancado
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0623(valores):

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
def resolver_0623(valores):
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

## [PY-0624] Frequencia de palavras #624
- Categoria: logica complexa
- Dificuldade: intermediario
- Tipo: resolver problema logico
- Assinatura: def resolver_0624(texto):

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
def resolver_0624(texto):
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

## [PY-0625] Soma controlada #625
- Categoria: logica de programacao
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0625(a, b):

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
def resolver_0625(a, b):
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

## [PY-0626] Contar vogais #626
- Categoria: variaveis
- Dificuldade: intermediario
- Tipo: completar codigo
- Assinatura: def resolver_0626(texto):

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
def resolver_0626(texto):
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

## [PY-0627] Multiplos em lista #627
- Categoria: operadores
- Dificuldade: iniciante
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0627(valores, k):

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
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0627(valores, k):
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

## [PY-0628] Remover duplicados preservando ordem #628
- Categoria: condicionais
- Dificuldade: avancado
- Tipo: prever saida do codigo
- Assinatura: def resolver_0628(valores):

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
def resolver_0628(valores):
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

## [PY-0629] Busca binaria indice #629
- Categoria: loops
- Dificuldade: intermediario
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0629(valores, alvo):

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
def resolver_0629(valores, alvo):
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

## [PY-0630] MDC euclidiano #630
- Categoria: controle de fluxo avancado
- Dificuldade: avancado
- Tipo: resolver problema logico
- Assinatura: def resolver_0630(a, b):

Descricao:
Implemente o algoritmo de Euclides para retornar o maximo divisor comum entre dois inteiros positivos.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[18, 24]]
Exemplo de saida:
[6]

Restricoes:
- 1 <= tamanho da entrada <= 10^5
- Tempo esperado: O(n) ou O(n log n)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0630(a, b):
    while b:
        a, b = b, a % b
    return abs(a)
```

Explicacao:
O algoritmo de Euclides reduz o problema usando resto, eficiente em O(log min(a,b)).

Casos de teste:
```python
test_cases = [
    {'input': [18, 24], 'expected_output': 6},
    {'input': [54, 24], 'expected_output': 6},
    {'input': [7, 13], 'expected_output': 1},
]
```

---

## [PY-0631] Fibonacci n-esimo #631
- Categoria: listas
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0631(n):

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
def resolver_0631(n):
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

## [PY-0632] Balanceamento de parenteses #632
- Categoria: tuplas
- Dificuldade: iniciante
- Tipo: completar codigo
- Assinatura: def resolver_0632(texto):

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
def resolver_0632(texto):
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

## [PY-0633] Soma de coluna CSV #633
- Categoria: dicionarios
- Dificuldade: intermediario
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0633(csv_texto, coluna):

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
def resolver_0633(csv_texto, coluna):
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

## [PY-0634] Carteira de transacoes #634
- Categoria: conjuntos
- Dificuldade: avancado
- Tipo: prever saida do codigo
- Assinatura: def resolver_0634(transacoes):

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
def resolver_0634(transacoes):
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

## [PY-0635] Ordenar pares primeiro #635
- Categoria: strings
- Dificuldade: avancado
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0635(valores):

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
def resolver_0635(valores):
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

## [PY-0636] Frequencia de palavras #636
- Categoria: arquivos
- Dificuldade: avancado
- Tipo: resolver problema logico
- Assinatura: def resolver_0636(texto):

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
def resolver_0636(texto):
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

## [PY-0637] Soma controlada #637
- Categoria: parsing de dados
- Dificuldade: intermediario
- Tipo: escrever funcao
- Assinatura: def resolver_0637(a, b):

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
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0637(a, b):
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

## [PY-0638] Contar vogais #638
- Categoria: busca
- Dificuldade: intermediario
- Tipo: completar codigo
- Assinatura: def resolver_0638(texto):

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
def resolver_0638(texto):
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

## [PY-0639] Multiplos em lista #639
- Categoria: ordenacao
- Dificuldade: avancado
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0639(valores, k):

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
def resolver_0639(valores, k):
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

## [PY-0640] Remover duplicados preservando ordem #640
- Categoria: algoritmos matematicos
- Dificuldade: intermediario
- Tipo: prever saida do codigo
- Assinatura: def resolver_0640(valores):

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
def resolver_0640(valores):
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

## [PY-0641] Busca binaria indice #641
- Categoria: funcoes
- Dificuldade: iniciante
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0641(valores, alvo):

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
def resolver_0641(valores, alvo):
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

## [PY-0642] MDC euclidiano #642
- Categoria: recursao
- Dificuldade: iniciante
- Tipo: resolver problema logico
- Assinatura: def resolver_0642(a, b):

Descricao:
Implemente o algoritmo de Euclides para retornar o maximo divisor comum entre dois inteiros positivos.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[20, 29]]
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
def resolver_0642(a, b):
    while b:
        a, b = b, a % b
    return abs(a)
```

Explicacao:
O algoritmo de Euclides reduz o problema usando resto, eficiente em O(log min(a,b)).

Casos de teste:
```python
test_cases = [
    {'input': [20, 29], 'expected_output': 1},
    {'input': [54, 24], 'expected_output': 6},
    {'input': [7, 13], 'expected_output': 1},
]
```

---

## [PY-0643] Fibonacci n-esimo #643
- Categoria: lambda
- Dificuldade: intermediario
- Tipo: escrever funcao
- Assinatura: def resolver_0643(n):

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
def resolver_0643(n):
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

## [PY-0644] Balanceamento de parenteses #644
- Categoria: classes
- Dificuldade: intermediario
- Tipo: completar codigo
- Assinatura: def resolver_0644(texto):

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
def resolver_0644(texto):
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

## [PY-0645] Soma de coluna CSV #645
- Categoria: heranca
- Dificuldade: intermediario
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0645(csv_texto, coluna):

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
def resolver_0645(csv_texto, coluna):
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

## [PY-0646] Carteira de transacoes #646
- Categoria: encapsulamento
- Dificuldade: avancado
- Tipo: prever saida do codigo
- Assinatura: def resolver_0646(transacoes):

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
def resolver_0646(transacoes):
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

## [PY-0647] Ordenar pares primeiro #647
- Categoria: polimorfismo
- Dificuldade: iniciante
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0647(valores):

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
def resolver_0647(valores):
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

## [PY-0648] Frequencia de palavras #648
- Categoria: otimizacao de algoritmos
- Dificuldade: iniciante
- Tipo: resolver problema logico
- Assinatura: def resolver_0648(texto):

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
def resolver_0648(texto):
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

## [PY-0649] Soma controlada #649
- Categoria: grandes conjuntos de dados
- Dificuldade: avancado
- Tipo: escrever funcao
- Assinatura: def resolver_0649(a, b):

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
- 1 <= tamanho da entrada <= 10^5
- Tempo esperado: O(n) ou O(n log n)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0649(a, b):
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

## [PY-0650] Contar vogais #650
- Categoria: logica complexa
- Dificuldade: iniciante
- Tipo: completar codigo
- Assinatura: def resolver_0650(texto):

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
def resolver_0650(texto):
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
