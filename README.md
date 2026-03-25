# PythonTrainer (Flask Production Auth)

Aplicação Flask com autenticação segura, estrutura modular e pronta para deploy no Render.

## Stack

- Flask + Application Factory
- Flask-SQLAlchemy
- Flask-Migrate
- Flask-Login
- Flask-WTF (CSRF)
- PostgreSQL em produção (SQLite local)
- Gunicorn

## Estrutura

```text
treinar_python/
├── app.py
├── wsgi.py
├── Procfile
├── render.yaml
├── .env.example
├── requirements.txt
├── src/
│   ├── app_factory.py
│   ├── config.py
│   ├── extensions.py
│   ├── error_handlers.py
│   ├── auth/
│   │   ├── __init__.py
│   │   ├── forms.py
│   │   └── routes.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── auth_token.py
│   │   └── login_attempt.py
│   ├── services/
│   │   ├── captcha_service.py
│   │   ├── email_service.py
│   │   ├── login_security_service.py
│   │   └── token_service.py
│   ├── utils/
│   │   ├── security.py
│   │   ├── uploads.py
│   │   └── validators.py
│   └── web/
│       └── main_routes.py
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── auth/
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── profile.html
│   │   ├── forgot_password.html
│   │   ├── reset_password.html
│   │   └── resend_confirmation.html
│   ├── emails/
│   │   ├── confirm_account.html
│   │   └── reset_password.html
│   └── errors/
│       ├── 403.html
│       ├── 404.html
│       ├── 413.html
│       └── 500.html
└── static/
    ├── css/auth.css
    └── uploads/
```

## Segurança implementada

- Senhas com hash seguro (`werkzeug.security`)
- CSRF em formulários com Flask-WTF
- Login com email ou username
- Sessão com cookies seguros (`HttpOnly`, `SameSite`, `Secure` em produção)
- Limite de tentativas de login por IP/identificador
- Headers de segurança (CSP, X-Frame-Options, X-Content-Type-Options, Referrer-Policy)
- Suporte a HTTPS obrigatório em produção
- Tokens de confirmação e reset com expiração e uso único
- Recuperação de senha sem revelar se email existe
- Upload de imagem validado com Pillow, tamanho máximo e nome único
- Mensagens de erro genéricas sem vazar detalhes internos
- Páginas de erro amigáveis (403, 404, 413, 500)
- Consentimento de cookies essenciais de autenticação
- Verificação anti-bot configurável (Turnstile/reCAPTCHA)

## Modelo principal de usuário

Tabela `users`:

- id
- username (único)
- email (único)
- password_hash
- profile_image
- email_confirmed
- email_confirmed_at
- created_at
- updated_at
- last_login_at

## Configuração local

1. Criar e ativar venv:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Instalar dependências:

```powershell
pip install -r requirements.txt
```

3. Configurar ambiente:

```powershell
copy .env.example .env
```

4. Rodar migrations:

```powershell
flask --app wsgi.py db upgrade
```

5. Iniciar app:

```powershell
python app.py
```

Acesse: `http://127.0.0.1:5000`

## Deploy no Render

1. Suba o projeto no GitHub
2. Crie um novo Web Service no Render
3. Use o `render.yaml` (Blueprint) ou configure manualmente:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn wsgi:app --workers 2 --threads 4 --timeout 120`
4. Crie banco PostgreSQL no Render e injete `DATABASE_URL`
5. Configure variáveis sensíveis:
   - `SECRET_KEY`
   - `FLASK_ENV=production`
   - `DATABASE_URL`
   - SMTP (`MAIL_*`) para emails
   - CAPTCHA (`CAPTCHA_*`) quando habilitar
6. Após deploy, execute migrations:

```bash
flask --app wsgi.py db upgrade
```

## Staging no Render (recomendado)

Use um ambiente separado para staging e valide tudo antes de promover para produção.

1. Crie um serviço `pythontrainer-staging` no Render (Blueprint ou manual).
2. Conecte um PostgreSQL dedicado de staging e injete `DATABASE_URL`.
3. Defina variáveis de staging:
   - `FLASK_ENV=production`
   - `SECRET_KEY`
   - `ENFORCE_HTTPS=true`
   - `EMAIL_ENABLED=true` (com SMTP de sandbox)
   - `CAPTCHA_ENABLED=true` (com chaves de teste)
4. Execute migrations no serviço de staging:

```bash
flask --app wsgi.py db upgrade
```

5. Verifique se o boot finaliza sem erro e se o app responde em `https`.

## Validação ponta a ponta (staging)

Checklist recomendado:

1. `register`:
   - Criar conta com username/email únicos e imagem válida.
   - Confirmar que usuário entra com `email_confirmed=false`.
2. `confirm email`:
   - Abrir link recebido por email e confirmar ativação.
   - Repetir o link para validar token de uso único/expirado.
3. `login`:
   - Login com email e com username.
   - Forçar tentativas inválidas para validar limite anti brute force.
4. `forgot/reset password`:
   - Solicitar reset para email existente e não existente.
   - Confirmar que resposta não revela existência de conta.
   - Trocar senha via token e validar login com nova senha.
5. `captcha`:
   - Validar bloqueio com token ausente/inválido.
   - Validar envio com token válido do provider configurado.
6. `email`:
   - Confirmar envio de confirmação e reset no provedor SMTP.
   - Validar conteúdo/link dos templates e domínio de origem.

## Upload externo para produção real

O upload agora suporta provedores externos por variável `UPLOAD_PROVIDER`:

- `local` (default): salva em `static/uploads`.
- `s3`: salva em bucket S3 (ou compatível).
- `cloudinary`: salva em Cloudinary.

### Exemplo S3

- `UPLOAD_PROVIDER=s3`
- `S3_BUCKET_NAME`, `S3_REGION`, `S3_ACCESS_KEY_ID`, `S3_SECRET_ACCESS_KEY`
- Opcional: `S3_ENDPOINT_URL` (S3 compatível), `S3_OBJECT_PREFIX`, `PUBLIC_UPLOAD_BASE_URL`

### Exemplo Cloudinary

- `UPLOAD_PROVIDER=cloudinary`
- `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`, `CLOUDINARY_API_SECRET`
- Opcional: `CLOUDINARY_FOLDER`

## Observação sobre uploads

Em Render, filesystem local é efêmero. Para produção, use `s3` ou `cloudinary` para persistência real.
