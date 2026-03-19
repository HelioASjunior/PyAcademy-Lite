## [PY-0751] Fibonacci n-esimo #751
- Categoria: polimorfismo
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0751(n):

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
def resolver_0751(n):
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

## [PY-0752] Balanceamento de parenteses #752
- Categoria: otimizacao de algoritmos
- Dificuldade: avancado
- Tipo: completar codigo
- Assinatura: def resolver_0752(texto):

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
def resolver_0752(texto):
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

## [PY-0753] Soma de coluna CSV #753
- Categoria: grandes conjuntos de dados
- Dificuldade: especialista
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0753(csv_texto, coluna):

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
def resolver_0753(csv_texto, coluna):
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

## [PY-0754] Carteira de transacoes #754
- Categoria: logica complexa
- Dificuldade: avancado
- Tipo: prever saida do codigo
- Assinatura: def resolver_0754(transacoes):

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
def resolver_0754(transacoes):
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

## [PY-0755] Ordenar pares primeiro #755
- Categoria: logica de programacao
- Dificuldade: avancado
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0755(valores):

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
def resolver_0755(valores):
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

## [PY-0756] Frequencia de palavras #756
- Categoria: variaveis
- Dificuldade: intermediario
- Tipo: resolver problema logico
- Assinatura: def resolver_0756(texto):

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
def resolver_0756(texto):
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

## [PY-0757] Soma controlada #757
- Categoria: operadores
- Dificuldade: intermediario
- Tipo: escrever funcao
- Assinatura: def resolver_0757(a, b):

Descricao:
Implemente uma funcao que recebe dois inteiros e retorna a soma. Use validacao minima para garantir que a entrada e numerica.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[3, 4], [10, 5]]
Exemplo de saida:
[7, 15]

Restricoes:
- 1 <= tamanho da entrada <= 10^4
- Tempo esperado: O(n log n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0757(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError('entrada invalida')
    return a + b
```

Explicacao:
A solucao aplica validacao de tipo e retorna a soma em O(1).

Casos de teste:
```python
test_cases = [
    {'input': [3, 4], 'expected_output': 7},
    {'input': [10, 5], 'expected_output': 15},
    {'input': [-2, 8], 'expected_output': 6},
]
```

---

## [PY-0758] Contar vogais #758
- Categoria: condicionais
- Dificuldade: intermediario
- Tipo: completar codigo
- Assinatura: def resolver_0758(texto):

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
def resolver_0758(texto):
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

## [PY-0759] Multiplos em lista #759
- Categoria: loops
- Dificuldade: avancado
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0759(valores, k):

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
def resolver_0759(valores, k):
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

## [PY-0760] Remover duplicados preservando ordem #760
- Categoria: controle de fluxo avancado
- Dificuldade: iniciante
- Tipo: prever saida do codigo
- Assinatura: def resolver_0760(valores):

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
def resolver_0760(valores):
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

## [PY-0761] Busca binaria indice #761
- Categoria: listas
- Dificuldade: intermediario
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0761(valores, alvo):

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
def resolver_0761(valores, alvo):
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

## [PY-0762] MDC euclidiano #762
- Categoria: tuplas
- Dificuldade: intermediario
- Tipo: resolver problema logico
- Assinatura: def resolver_0762(a, b):

Descricao:
Implemente o algoritmo de Euclides para retornar o maximo divisor comum entre dois inteiros positivos.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[20, 30]]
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
def resolver_0762(a, b):
    while b:
        a, b = b, a % b
    return abs(a)
```

Explicacao:
O algoritmo de Euclides reduz o problema usando resto, eficiente em O(log min(a,b)).

Casos de teste:
```python
test_cases = [
    {'input': [20, 30], 'expected_output': 10},
    {'input': [54, 24], 'expected_output': 6},
    {'input': [7, 13], 'expected_output': 1},
]
```

---

## [PY-0763] Fibonacci n-esimo #763
- Categoria: dicionarios
- Dificuldade: intermediario
- Tipo: escrever funcao
- Assinatura: def resolver_0763(n):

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
def resolver_0763(n):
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

## [PY-0764] Balanceamento de parenteses #764
- Categoria: conjuntos
- Dificuldade: iniciante
- Tipo: completar codigo
- Assinatura: def resolver_0764(texto):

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
def resolver_0764(texto):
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

## [PY-0765] Soma de coluna CSV #765
- Categoria: strings
- Dificuldade: iniciante
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0765(csv_texto, coluna):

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
def resolver_0765(csv_texto, coluna):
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

## [PY-0766] Carteira de transacoes #766
- Categoria: arquivos
- Dificuldade: intermediario
- Tipo: prever saida do codigo
- Assinatura: def resolver_0766(transacoes):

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
def resolver_0766(transacoes):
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

## [PY-0767] Ordenar pares primeiro #767
- Categoria: parsing de dados
- Dificuldade: iniciante
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0767(valores):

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
def resolver_0767(valores):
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

## [PY-0768] Frequencia de palavras #768
- Categoria: busca
- Dificuldade: intermediario
- Tipo: resolver problema logico
- Assinatura: def resolver_0768(texto):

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
def resolver_0768(texto):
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

## [PY-0769] Soma controlada #769
- Categoria: ordenacao
- Dificuldade: avancado
- Tipo: escrever funcao
- Assinatura: def resolver_0769(a, b):

Descricao:
Implemente uma funcao que recebe dois inteiros e retorna a soma. Use validacao minima para garantir que a entrada e numerica.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[8, 7], [10, 5]]
Exemplo de saida:
[15, 15]

Restricoes:
- 1 <= tamanho da entrada <= 10^5
- Tempo esperado: O(n) ou O(n log n)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0769(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError('entrada invalida')
    return a + b
```

Explicacao:
A solucao aplica validacao de tipo e retorna a soma em O(1).

Casos de teste:
```python
test_cases = [
    {'input': [8, 7], 'expected_output': 15},
    {'input': [10, 5], 'expected_output': 15},
    {'input': [-2, 8], 'expected_output': 6},
]
```

---

## [PY-0770] Contar vogais #770
- Categoria: algoritmos matematicos
- Dificuldade: iniciante
- Tipo: completar codigo
- Assinatura: def resolver_0770(texto):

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
def resolver_0770(texto):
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

## [PY-0771] Multiplos em lista #771
- Categoria: funcoes
- Dificuldade: especialista
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0771(valores, k):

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
def resolver_0771(valores, k):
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

## [PY-0772] Remover duplicados preservando ordem #772
- Categoria: recursao
- Dificuldade: avancado
- Tipo: prever saida do codigo
- Assinatura: def resolver_0772(valores):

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
def resolver_0772(valores):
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

## [PY-0773] Busca binaria indice #773
- Categoria: lambda
- Dificuldade: iniciante
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0773(valores, alvo):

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
def resolver_0773(valores, alvo):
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

## [PY-0774] MDC euclidiano #774
- Categoria: classes
- Dificuldade: iniciante
- Tipo: resolver problema logico
- Assinatura: def resolver_0774(a, b):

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
def resolver_0774(a, b):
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

## [PY-0775] Fibonacci n-esimo #775
- Categoria: heranca
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0775(n):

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
def resolver_0775(n):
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

## [PY-0776] Balanceamento de parenteses #776
- Categoria: encapsulamento
- Dificuldade: iniciante
- Tipo: completar codigo
- Assinatura: def resolver_0776(texto):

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
def resolver_0776(texto):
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

## [PY-0777] Soma de coluna CSV #777
- Categoria: polimorfismo
- Dificuldade: intermediario
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0777(csv_texto, coluna):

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
def resolver_0777(csv_texto, coluna):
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

## [PY-0778] Carteira de transacoes #778
- Categoria: otimizacao de algoritmos
- Dificuldade: avancado
- Tipo: prever saida do codigo
- Assinatura: def resolver_0778(transacoes):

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
def resolver_0778(transacoes):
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

## [PY-0779] Ordenar pares primeiro #779
- Categoria: grandes conjuntos de dados
- Dificuldade: iniciante
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0779(valores):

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
def resolver_0779(valores):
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

## [PY-0780] Frequencia de palavras #780
- Categoria: logica complexa
- Dificuldade: intermediario
- Tipo: resolver problema logico
- Assinatura: def resolver_0780(texto):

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
def resolver_0780(texto):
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

## [PY-0781] Soma controlada #781
- Categoria: logica de programacao
- Dificuldade: iniciante
- Tipo: escrever funcao
- Assinatura: def resolver_0781(a, b):

Descricao:
Implemente uma funcao que recebe dois inteiros e retorna a soma. Use validacao minima para garantir que a entrada e numerica.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[6, 10], [10, 5]]
Exemplo de saida:
[16, 15]

Restricoes:
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0781(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError('entrada invalida')
    return a + b
```

Explicacao:
A solucao aplica validacao de tipo e retorna a soma em O(1).

Casos de teste:
```python
test_cases = [
    {'input': [6, 10], 'expected_output': 16},
    {'input': [10, 5], 'expected_output': 15},
    {'input': [-2, 8], 'expected_output': 6},
]
```

---

## [PY-0782] Contar vogais #782
- Categoria: variaveis
- Dificuldade: intermediario
- Tipo: completar codigo
- Assinatura: def resolver_0782(texto):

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
def resolver_0782(texto):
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

## [PY-0783] Multiplos em lista #783
- Categoria: operadores
- Dificuldade: iniciante
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0783(valores, k):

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
def resolver_0783(valores, k):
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

## [PY-0784] Remover duplicados preservando ordem #784
- Categoria: condicionais
- Dificuldade: intermediario
- Tipo: prever saida do codigo
- Assinatura: def resolver_0784(valores):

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
def resolver_0784(valores):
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

## [PY-0785] Busca binaria indice #785
- Categoria: loops
- Dificuldade: intermediario
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0785(valores, alvo):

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
def resolver_0785(valores, alvo):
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

## [PY-0786] MDC euclidiano #786
- Categoria: controle de fluxo avancado
- Dificuldade: iniciante
- Tipo: resolver problema logico
- Assinatura: def resolver_0786(a, b):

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
- 1 <= tamanho da entrada <= 100
- Tempo esperado: O(n) ou melhor

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0786(a, b):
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

## [PY-0787] Fibonacci n-esimo #787
- Categoria: listas
- Dificuldade: avancado
- Tipo: escrever funcao
- Assinatura: def resolver_0787(n):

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
def resolver_0787(n):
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

## [PY-0788] Balanceamento de parenteses #788
- Categoria: tuplas
- Dificuldade: intermediario
- Tipo: completar codigo
- Assinatura: def resolver_0788(texto):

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
def resolver_0788(texto):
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

## [PY-0789] Soma de coluna CSV #789
- Categoria: dicionarios
- Dificuldade: avancado
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0789(csv_texto, coluna):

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
def resolver_0789(csv_texto, coluna):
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

## [PY-0790] Carteira de transacoes #790
- Categoria: conjuntos
- Dificuldade: especialista
- Tipo: prever saida do codigo
- Assinatura: def resolver_0790(transacoes):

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
- 1 <= tamanho da entrada <= 10^6
- Evite solucoes quadratica O(n^2)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0790(transacoes):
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

## [PY-0791] Ordenar pares primeiro #791
- Categoria: strings
- Dificuldade: avancado
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0791(valores):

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
def resolver_0791(valores):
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

## [PY-0792] Frequencia de palavras #792
- Categoria: arquivos
- Dificuldade: avancado
- Tipo: resolver problema logico
- Assinatura: def resolver_0792(texto):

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
def resolver_0792(texto):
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

## [PY-0793] Soma controlada #793
- Categoria: parsing de dados
- Dificuldade: especialista
- Tipo: escrever funcao
- Assinatura: def resolver_0793(a, b):

Descricao:
Implemente uma funcao que recebe dois inteiros e retorna a soma. Use validacao minima para garantir que a entrada e numerica.

Regras:
- Nao use bibliotecas externas.
- Mantenha a assinatura solicitada.
- Retorne o resultado em vez de imprimir, salvo quando solicitado no enunciado.

Exemplo de entrada:
[[4, 4], [10, 5]]
Exemplo de saida:
[8, 15]

Restricoes:
- 1 <= tamanho da entrada <= 10^6
- Evite solucoes quadratica O(n^2)

Dicas:
- Comece com casos simples antes dos casos de borda.
- Escreva testes pequenos para validar sua logica.

Solucao em Python:
```python
def resolver_0793(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError('entrada invalida')
    return a + b
```

Explicacao:
A solucao aplica validacao de tipo e retorna a soma em O(1).

Casos de teste:
```python
test_cases = [
    {'input': [4, 4], 'expected_output': 8},
    {'input': [10, 5], 'expected_output': 15},
    {'input': [-2, 8], 'expected_output': 6},
]
```

---

## [PY-0794] Contar vogais #794
- Categoria: busca
- Dificuldade: iniciante
- Tipo: completar codigo
- Assinatura: def resolver_0794(texto):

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
def resolver_0794(texto):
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

## [PY-0795] Multiplos em lista #795
- Categoria: ordenacao
- Dificuldade: intermediario
- Tipo: corrigir codigo com erro
- Assinatura: def resolver_0795(valores, k):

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
def resolver_0795(valores, k):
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

## [PY-0796] Remover duplicados preservando ordem #796
- Categoria: algoritmos matematicos
- Dificuldade: iniciante
- Tipo: prever saida do codigo
- Assinatura: def resolver_0796(valores):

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
def resolver_0796(valores):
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

## [PY-0797] Busca binaria indice #797
- Categoria: funcoes
- Dificuldade: intermediario
- Tipo: otimizar algoritmo
- Assinatura: def resolver_0797(valores, alvo):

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
def resolver_0797(valores, alvo):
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

## [PY-0798] MDC euclidiano #798
- Categoria: recursao
- Dificuldade: iniciante
- Tipo: resolver problema logico
- Assinatura: def resolver_0798(a, b):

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
def resolver_0798(a, b):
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

## [PY-0799] Fibonacci n-esimo #799
- Categoria: lambda
- Dificuldade: avancado
- Tipo: escrever funcao
- Assinatura: def resolver_0799(n):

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
def resolver_0799(n):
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

## [PY-0800] Balanceamento de parenteses #800
- Categoria: classes
- Dificuldade: intermediario
- Tipo: completar codigo
- Assinatura: def resolver_0800(texto):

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
def resolver_0800(texto):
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
