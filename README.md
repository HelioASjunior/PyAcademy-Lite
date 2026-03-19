# 🐍 PythonTrainer — Plataforma Interativa de Aprendizado Python

Uma mini-plataforma de ensino de Python com editor de código integrado, exercícios, feedback automático e projetos práticos.

Esta versão foi reorganizada para uma arquitetura mais profissional, separando ponto de entrada, rotas web, serviços de domínio, persistência e testes, sem alterar a lógica original de funcionamento.

---

## 📋 Estrutura do Projeto

```
treinar_python/
├── app.py              ← Ponto de entrada fino da aplicação Flask
├── db.py               ← Camada de compatibilidade para imports legados
├── course_data.py      ← Conteúdo estático do curso (módulos, exercícios, projetos)
├── requirements.txt    ← Dependências Python
├── README.md           ← Este arquivo
├── src/
│   ├── app_factory.py  ← Criação da app Flask e banner de inicialização
│   ├── config.py       ← Configurações centrais e caminhos do projeto
│   ├── repositories/
│   │   └── progress_repository.py ← Persistência SQLite e gamificação
│   ├── services/
│   │   ├── code_execution_service.py ← Execução segura de código
│   │   ├── course_service.py         ← Consulta de módulos, exercícios e dicas
│   │   ├── exercise_bank_service.py  ← Banco expandido de exercícios
│   │   └── feedback_service.py       ← Mensagens amigáveis e sugestões
│   └── web/
│       └── routes.py   ← Rotas HTTP e integração entre camadas
├── tests/
│   └── test_app_smoke.py ← Testes básicos de fumaca
├── templates/
│   └── index.html      ← Interface HTML da plataforma
└── static/
    ├── css/
    │   └── style.css   ← Tema escuro estilo VS Code
    └── js/
        └── app.js      ← Lógica do frontend (CodeMirror, navegação, API)
```

---

## 🚀 Como Executar

### 1. Instalar dependências

```bash
cd treinar_python
pip install -r requirements.txt
```

### 2. Rodar o servidor

```bash
python app.py
```

No Windows com ambiente virtual local:

```powershell
cd "c:\Users\athed\OneDrive\Documentos\Treinar Python\treinar_python"
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

### 3. Acessar no navegador

Abra: **http://localhost:5000**

---

## 🎓 Conteúdo do Curso

| # | Módulo                          | Exercícios | Desafios |
|---|---------------------------------|------------|----------|
| 1 | 🐍 Introdução ao Python         | 3          | 1        |
| 2 | 📦 Variáveis e Tipos de Dados   | 3          | 1        |
| 3 | 🔀 Condicionais (if/else)       | 3          | 1        |
| 4 | 🔄 Loops (for e while)          | 3          | 1        |
| 5 | 📋 Listas e Dicionários         | 3          | 1        |
| 6 | ⚙️ Funções                      | 3          | 1        |
| 7 | 🏗️ Orientação a Objetos         | 2          | 1        |
| 8 | 📁 Manipulação de Arquivos      | 2          | 1        |
| 9 | 📚 Bibliotecas Úteis            | 2          | 1        |

**Total: 24 exercícios + 9 desafios**

---

## 🛠️ Projetos Práticos

1. **🧮 Calculadora** — funções, operações, tratamento de erros
2. **👥 Sistema de Cadastro** — POO, dicionários, busca e remoção
3. **🎮 Jogo de Adivinhação** — random, loops, pontuação
4. **📊 Analisador de Dados** — estatísticas, histograma ASCII

---

## 🔒 Segurança da Execução de Código

O código do usuário é executado em um **subprocesso isolado** com:

- ⏱️ **Timeout de 5 segundos** para evitar loops infinitos
- 🚫 **Módulos bloqueados**: `subprocess`, `socket`, `ctypes`, `urllib`, `requests`, etc.
- 🔄 **input() simulado** para exercícios que exigem entradas pré-definidas
- 📁 Execução em diretório temporário do sistema
- 🧹 Limpeza automática dos arquivos temporários

---

## 🎨 Interface

- **Tema escuro** inspirado no VS Code
- **Editor CodeMirror** com syntax highlighting Python, line numbers e autoindent
- **Autocompletar básico** com `Ctrl+Space` e botão de atalho
- **Botões de formatação e reset** no editor livre, exercícios e projetos
- **Histórico de execuções** persistido em SQLite
- **Sistema de abas** por módulo: Lição / Exercícios / Desafios
- **Barra de progresso** com persistência via LocalStorage
- **Feedback automático**: testes unitários mostram saída esperada vs. atual
- **Mensagens de erro amigáveis** (SyntaxError, NameError, TypeError etc.)
- **Sistema de dicas** progressivo (até 3 dicas por exercício)
- **Gamificação**: pontos, nível, badges, desafio diário e ranking
- **8 templates prontos** no Editor Livre
- **Responsivo** para telas menores

---

## 🧱 Nova Organização em Camadas

- **Entrada (`app.py`)**
    Inicializa o servidor e mantém compatibilidade para execução local e WSGI.
- **Web (`src/web/`)**
    Concentra as rotas Flask e a serialização das respostas HTTP.
- **Serviços (`src/services/`)**
    Isola regras de negócio: execução segura, feedback, catálogo do curso e banco de exercícios.
- **Persistência (`src/repositories/`)**
    Centraliza toda a lógica SQLite de usuários, progresso, histórico e badges.
- **Dados estáticos (`course_data.py`, `templates/`, `static/`, `data/`)**
    Mantém conteúdo do curso, interface e arquivos de apoio.
- **Testes (`tests/`)**
    Reúne testes de fumaça para garantir que a aplicação continue subindo corretamente.

---

## ✅ Preservação de Funcionalidade

- As rotas HTTP continuam com os mesmos caminhos e a mesma semântica.
- A lógica de validação de exercícios, pontuação, badges e histórico foi preservada.
- O banco SQLite continua sendo o mesmo arquivo `pythontrainer.db`.
- `db.py` foi mantido como camada de compatibilidade para não quebrar imports antigos.

---

## 🧪 Como Rodar os Testes

```bash
python -m unittest discover -s tests
```

---

## 🔧 Tecnologias Utilizadas

| Camada    | Tecnologia                              |
|-----------|-----------------------------------------|
| Backend   | Python 3 + Flask                        |
| Frontend  | HTML5 + CSS3 + JavaScript (ES2020)      |
| Editor    | CodeMirror 5 (tema Dracula)             |
| Ícones    | Font Awesome 6                          |
| Fontes    | Inter + JetBrains Mono (Google Fonts)   |
| Dados     | SQLite + LocalStorage (cache visual)    |

---

## 🧩 Nova Arquitetura (modular)

- **Interface (`templates/` + `static/`)**
    - Renderização das views
    - Editor de código e UX
    - Painel do usuário e gamificação
- **Execução de código (`app.py`)**
    - Sandbox com bloqueio de imports perigosos
    - Execução isolada em subprocesso com timeout
- **Sistema de exercícios (`course_data.py` + `app.py`)**
    - Catálogo por tema/dificuldade
    - Testes automáticos por exercício
    - Múltiplas soluções válidas via comparação por saída esperada
- **Persistência (`db.py`)**
    - Usuários, progresso, histórico, badges e ranking em SQLite

---

## 📡 Novas APIs

- `GET /api/profile` — perfil, pontos, nível, badges e progresso
- `GET /api/history` — histórico de execuções
- `GET /api/ranking` — ranking global por pontos
- `GET /api/daily_challenge` — desafio diário
- `GET /api/exercises/catalog` — banco expandido de exercícios
- `POST /api/feedback/analyze` — sugestões inteligentes de melhoria

---

## 🏦 Banco de Exercícios em Lotes (1000)

Foi adicionado um gerador que cria até 1000 exercícios com estrutura completa para plataformas de treino.

- Distribuição de dificuldade:
    - 35% iniciante
    - 35% intermediário
    - 20% avançado
    - 10% especialista
- Lotes de 50 exercícios
- Duas versões por lote:
    - JSON para integração
    - Markdown para leitura humana

Arquivos gerados:

- `data/exercise_bank/exercise_bank_1000.json`
- `data/exercise_bank/stats.json`
- `data/exercise_bank/batches/batch_001.json` até `batch_020.json`
- `data/exercise_bank/batches/batch_001.md` até `batch_020.md`

Gerar novamente:

```bash
python scripts/generate_exercise_bank.py
```

APIs do banco:

- `GET /api/exercise-bank/stats`
- `GET /api/exercise-bank?batch=1`

---

## 📌 Requisitos

- Python 3.8 ou superior
- Flask 3.x
- Navegador moderno (Chrome, Firefox, Edge)
- Conexão com internet (para CDNs: CodeMirror, Font Awesome, Google Fonts)

👨🏽‍💻 Criado por Hélio Júnior
