# Deploy no Render: PythonTrainer (Passo a Passo)

Este guia coloca o projeto no ar no Render com o setup correto para produção.

## Colocar no ar agora (resumo rapido)

1. Suba as alteracoes para o GitHub (incluindo `render.yaml`).
2. No Render, clique em `New` -> `Blueprint` e selecione o repositorio.
3. Confirme a criacao de:
   - 1 Web Service (`pythontrainer`)
   - 1 PostgreSQL (`pythontrainer-db`)
4. No Web Service, confira as variaveis:
   - `FLASK_ENV=production`
   - `DATABASE_URL` (vinda do banco do Render)
   - `SECRET_KEY` (gerada)
   - `ENFORCE_HTTPS=true`
5. Clique em `Deploy`.
6. Acesse a URL publica gerada pelo Render e valide login/execucao de exercicios.

Observacao: o `render.yaml` deste projeto ja esta com `preDeployCommand` para rodar migracoes automaticamente em cada deploy.

## Resumo importante (SQLite no Render)

- Localmente você pode usar SQLite normalmente.
- Em produção no Render, **não é recomendado usar SQLite** como banco principal.
- Motivo: o filesystem do Web Service é efêmero (reinícios/deploys podem perder dados locais).
- Para produção, use **PostgreSQL do Render** com `DATABASE_URL`.

## 1. Pré-requisitos

- Repositório no GitHub com este projeto.
- Conta no Render.
- Projeto já funcionando localmente.

## 2. Estrutura já existente no projeto

Este projeto já possui:

- `render.yaml`
- `Procfile`
- `wsgi.py`
- dependências para Postgres em `requirements.txt` (`psycopg[binary]`)

## 3. Criar banco PostgreSQL no Render

1. No painel do Render, clique em `New` -> `PostgreSQL`.
2. Defina nome, região e plano.
3. Após criado, copie a `Internal Database URL` (ou use referência automática no Blueprint).

## 4. Criar Web Service no Render

### Opção A (recomendada): Blueprint com `render.yaml`

1. Clique em `New` -> `Blueprint`.
2. Selecione seu repositório.
3. O Render lerá o `render.yaml` e criará os serviços.

### Opção B: Web Service manual

1. Clique em `New` -> `Web Service`.
2. Selecione o repositório.
3. Configure:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn wsgi:app --workers 2 --threads 4 --timeout 120`

## 5. Variáveis de ambiente no Render

No serviço web, configure:

- `FLASK_ENV=production`
- `SECRET_KEY=<uma-chave-forte>`
- `DATABASE_URL=<url-postgres-do-render>`
- `ENFORCE_HTTPS=true`

Se usar email real:

- `EMAIL_ENABLED=true`
- `MAIL_HOST`, `MAIL_PORT`, `MAIL_USERNAME`, `MAIL_PASSWORD`, `MAIL_FROM`, `MAIL_USE_TLS`

Se usar captcha:

- `CAPTCHA_ENABLED=true`
- `CAPTCHA_PROVIDER=turnstile` (ou `recaptcha`)
- chaves correspondentes (`TURNSTILE_*` ou `RECAPTCHA_*`)

## 6. Migrações de banco (obrigatório)

Após o primeiro deploy:

1. Abra o Shell do serviço no Render (ou use job/command one-off).
2. Execute:

```bash
flask --app wsgi.py db upgrade
```

Sem isso, tabelas da autenticação podem não existir.

## 7. Verificações pós-deploy

- Abrir a URL do app e validar `200`.
- Testar cadastro/login/logout.
- Testar execução de exercício na plataforma.
- Confirmar envio de email (se habilitado).
- Confirmar que dados persistem entre reinícios (Postgres).

## 8. Ajustes para dados de desafios

- Os arquivos de desafios na pasta `data/` vão com o código no deploy.
- Se você pretende editar esses arquivos em runtime, use armazenamento externo (não local do serviço).

## 9. Erros comuns

### App sobe, mas login dá erro

- `DATABASE_URL` ausente/incorreta.
- Migrações não executadas (`flask db upgrade`).

### Funciona local e quebra no Render

- Dependência faltando no `requirements.txt`.
- Variável de ambiente não configurada.
- Tentativa de depender de arquivo local persistente (SQLite/uploads locais em produção).

### Upload de imagem em produção

- Em produção, prefira `UPLOAD_PROVIDER=s3` ou `UPLOAD_PROVIDER=cloudinary` para persistência real.

## 10. Checklist final

- [ ] Banco Postgres criado no Render
- [ ] `DATABASE_URL` configurada no Web Service
- [ ] `SECRET_KEY` forte configurada
- [ ] `FLASK_ENV=production`
- [ ] `flask --app wsgi.py db upgrade` executado
- [ ] Login, execução e ranking testados em produção

---

Se quiser, no próximo passo eu reviso seu `render.yaml` atual e já te devolvo uma versão pronta para produção com valores recomendados para esse projeto.
