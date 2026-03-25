# Deploy no Koyeb: PythonTrainer

Este guia coloca o projeto no ar no Koyeb usando Docker.

## Resumo da arquitetura recomendada

- App Flask no Koyeb
- Banco PostgreSQL gerenciado externo
- Upload persistente em Cloudinary ou S3 para produção real

## Importante sobre banco de dados

- Em produção, nao use SQLite.
- O Koyeb pode executar sua aplicacao, mas o banco deve ser PostgreSQL com `DATABASE_URL`.
- Voce pode usar um provedor como Neon, Supabase ou outro PostgreSQL gerenciado.

## Arquivos preparados neste projeto

- `Dockerfile`
- `.dockerignore`
- `wsgi.py`
- `requirements.txt`

O `Dockerfile` ja:

1. instala dependencias
2. roda `flask --app wsgi.py db upgrade`
3. sobe o app com Gunicorn usando a porta do Koyeb (`PORT`)

## 1. Subir o codigo para o GitHub

Na raiz do projeto:

```powershell
git add Dockerfile .dockerignore KOYEB_DEPLOY_PASSO_A_PASSO.md
git commit -m "Prepare deployment for Koyeb"
git push origin on
```

Se for usar outra branch, envie para a branch desejada.

## 2. Criar o banco PostgreSQL

Crie um banco em um provedor PostgreSQL e copie a connection string.

Exemplo esperado em `DATABASE_URL`:

```text
postgresql://usuario:senha@host:5432/banco
```

## 3. Criar a aplicacao no Koyeb

1. Entre no painel do Koyeb.
2. Clique em `Create App`.
3. Escolha `GitHub`.
4. Conecte o repositório `HelioASjunior/PyAcademy-Lite`.
5. Escolha a branch correta.
6. Selecione deploy com `Dockerfile`.

## 4. Configuracoes do service no Koyeb

Use uma Web Service com exposicao HTTP publica.

O Koyeb vai detectar o `Dockerfile`, entao nao precisa informar build/start command manualmente.

## 5. Variaveis de ambiente no Koyeb

Defina pelo menos estas:

- `FLASK_ENV=production`
- `SECRET_KEY=<uma-chave-forte>`
- `DATABASE_URL=<url-do-postgres>`
- `ENFORCE_HTTPS=true`
- `TRUST_PROXY_COUNT=1`
- `LOG_LEVEL=INFO`
- `RATELIMIT_STORAGE_URI=memory://`

Se usar email real:

- `EMAIL_ENABLED=true`
- `MAIL_HOST`
- `MAIL_PORT`
- `MAIL_USERNAME`
- `MAIL_PASSWORD`
- `MAIL_FROM`
- `MAIL_USE_TLS=true`

Se usar captcha:

- `CAPTCHA_ENABLED=true`
- `CAPTCHA_PROVIDER=turnstile` ou `recaptcha`
- chaves correspondentes

## 6. Uploads em producao

Como o filesystem do container nao deve ser usado como persistencia real:

- prefira `UPLOAD_PROVIDER=cloudinary`
- ou `UPLOAD_PROVIDER=s3`

Se mantiver `UPLOAD_PROVIDER=local`, arquivos podem se perder em novo deploy/restart.

## 7. Primeiro deploy

Depois de salvar as variaveis:

1. Clique em `Deploy`.
2. Aguarde o build do Docker.
3. O container vai executar migracoes automaticamente e iniciar Gunicorn.

## 8. Testes apos deploy

Valide na URL publica:

1. abrir home
2. cadastrar conta
3. fazer login
4. executar exercicio
5. confirmar ranking
6. testar logout

## 9. Problemas comuns

### Erro de banco

- `DATABASE_URL` ausente ou incorreta
- banco nao aceita conexao externa
- SSL exigido pelo provedor

Se o provedor exigir SSL, normalmente a URL precisa conter algo como:

```text
?sslmode=require
```

Observacao: o proprio projeto ja adiciona `sslmode=require` quando estiver em `production` para URLs PostgreSQL.

### App sobe mas imagens somem

- `UPLOAD_PROVIDER=local` em producao
- troque para Cloudinary ou S3

### Migrações falham no startup

- confira se o banco foi criado
- confira permissao da `DATABASE_URL`
- veja os logs do deployment no Koyeb

## 10. Configuracao minima recomendada

### Ambiente

```text
FLASK_ENV=production
ENFORCE_HTTPS=true
TRUST_PROXY_COUNT=1
LOG_LEVEL=INFO
RATELIMIT_STORAGE_URI=memory://
```

### Segredo

```text
SECRET_KEY=<valor-forte-e-unico>
```

### Banco

```text
DATABASE_URL=postgresql://usuario:senha@host:5432/banco
```

## 11. O que eu recomendo para seu caso

Para colocar no ar rapido:

1. Koyeb para a aplicacao
2. Neon para o PostgreSQL
3. Cloudinary para imagens

Essa combinacao evita os dois maiores problemas de producao:

- SQLite local
- uploads locais efemeros
