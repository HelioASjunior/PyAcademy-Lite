# GUIA RÁPIDO DE EXECUÇÃO

## 1️⃣ SETUP LOCAL

```powershell
cd "c:\Users\athed\OneDrive\Documentos\Treinar Python\treinar_python"

# Ativar venv (já existe)
.\venv\Scripts\Activate.ps1

# Instalar/atualizar dependências
pip install -r requirements.txt
```

## 2️⃣ DATABASE

```powershell
# Aplicar migrations (já foi feito, mas para referência)
python -m flask --app wsgi.py db upgrade

# Gerar nova migration (se precisar)
python -m flask --app wsgi.py db migrate -m "descricao"

# Voltar para migration anterior
python -m flask --app wsgi.py db downgrade
```

## 3️⃣ TESTAR LOCALMENTE

```powershell
# Teste completo de segurança (10 domínios)
python test_security_complete.py

# Testes unitários
python -m unittest discover -s tests -v

# Teste específico
python -m unittest tests.test_security_hardening.TestSecurityHardening.test_brute_force_protection

# Validar hardening ativo
python validate_hardening.py
```

## 4️⃣ RODAR APP

```powershell
# Dev server Flask
python app.py
# Acesso: http://127.0.0.1:5000

# Production com Gunicorn (local simulation)
gunicorn --worker-class sync --workers 2 --bind 127.0.0.1:8000 wsgi:app

# Ou via Flask CLI
python -m flask --app wsgi.py run --debug=false
```

## 5️⃣ LOGS & AUDIT

```powershell
# Ver logs auth (JSON)
Get-Content -Path .\logs\auth.log -Tail 20

# Ver logs erro (JSON)
Get-Content -Path .\logs\errors.log -Tail 20

# Query audit events (Python)
python -c "
from src.app_factory import create_app
from src.models import AuditEvent
app = create_app()
with app.app_context():
    events = AuditEvent.query.order_by(AuditEvent.created_at.desc()).limit(10)
    for e in events:
        print(f'{e.event_type} - {e.status} - {e.user_id} - {e.ip_address}')
"
```

## 6️⃣ DEPLOY RENDER

```bash
# 1. Push código
git add -A
git commit -m "Security hardening production-ready"
git push origin main

# 2. Criar em Render Console:
#    - Create Web Service
#    - Select GitHub repo
#    - Build Command: pip install -r requirements.txt
#    - Start Command: gunicorn --worker-class sync --workers 2 --bind 0.0.0.0:10000 wsgi:app
#    - Add Environment Variables:
#        FLASK_ENV=production
#        SECRET_KEY=<gerar via `python -c "import secrets; print(secrets.token_urlsafe(32))"`)
#        DATABASE_URL=postgresql://...
#        ENFORCE_HTTPS=true
#        EMAIL_PROVIDER=sendgrid (ou outro)
#        CAPTCHA_PROVIDER=turnstile (ou recaptcha)

# 3. Deploy & Migrate
# (setup triggers automatically, but if needed manually:)
render-cli deploy --service <service-id>

# SSH into Render instance:
# Then run: flask --app wsgi.py db upgrade

# 4. Test
# https://<seu-app>.onrender.com
```

## 7️⃣ VARIÁVEIS DE AMBIENTE

Copiar `.env.example` para `.env` e configurar:

```env
# APP
FLASK_ENV=production
SECRET_KEY=<gerar novo>
DEBUG=false

# DATABASE
DATABASE_URL=postgresql://user:password@localhost:5432/treinar_python
SQLALCHEMY_ECHO=false

# SESSION
SESSION_LIFETIME_SECONDS=43200
SESSION_COOKIE_NAME=session
REMEMBER_COOKIE_DURATION_SECONDS=1209600
LOGIN_PROGRESSIVE_BLOCK_BASE_SECONDS=30
LOGIN_PROGRESSIVE_BLOCK_CAP_SECONDS=900
LOGIN_HIJACK_IP_PREFIX=24

# TOKEN
EMAIL_CONFIRM_TOKEN_MINUTES=30
PASSWORD_RESET_TOKEN_MINUTES=15

# RATE LIMITING
TRUST_PROXY_COUNT=1
RATELIMIT_STORAGE_URI=memory://
RATELIMIT_HEADERS_ENABLED=true

# LOGGING
LOG_LEVEL=INFO
LOG_DIR=./logs
AUTH_LOG_FILE=auth.log
ERROR_LOG_FILE=errors.log
SENTRY_DSN=https://...@sentry.io/...
SENTRY_TRACES_SAMPLE_RATE=0.1

# EMAIL
EMAIL_PROVIDER=sendgrid
SENDGRID_API_KEY=...
MAIL_FROM=noreply@seu-app.com.br

# CAPTCHA
CAPTCHA_PROVIDER=turnstile
TURNSTILE_SITE_KEY=...
TURNSTILE_SECRET_KEY=...

# UPLOAD
UPLOAD_PROVIDER=cloudinary
UPLOAD_FOLDER=./uploads
MAX_CONTENT_LENGTH=10485760

# CLOUDINARY (if using)
CLOUDINARY_CLOUD_NAME=...
CLOUDINARY_API_KEY=...
CLOUDINARY_API_SECRET=...

# ACCOUNT
ACCOUNT_DELETION_REQUIRES_PASSWORD=true
USER_REGISTRATION_ENABLED=true
```

## 8️⃣ TROUBLESHOOTING

### "Session cookie is missing"
- Limpar cookies (Ctrl+Shift+Delete)
- Verificar SESSION_COOKIE_SAMESITE em config.py

### "Rate limit exceeded"
- Resetar limiter: `from flask_limiter import Limiter; limiter.reset()`
- Ou esperar expiração (padrão: 1 hora)

### "Upload rejected"
- Verificar: arquivo é imagem real (não PDF disfarçado)
- Verificar: < MAX_CONTENT_LENGTH (10MB default)
- Verificar: dimensão < 12M pixels

### "DB migration error"
- Ver migration: `python -m flask --app wsgi.py db history`
- Downgrade se erro: `python -m flask --app wsgi.py db downgrade`
- Reapplicar: `python -m flask --app wspi.py db upgrade`

### "Logs não estão em JSON"
- Verificar: LOG_LEVEL=INFO (ou DEBUG) em config.py
- Verificar: LOG_DIR existe e tem permissão write
- Verificar: logging_utils.configure_logging() foi chamado

### "Audit events não estão sendo gravados"
- Verificar: migration 3b8c0a1d2e4f foi aplicada (check: `python -m flask --app wspi.py db current`)
- Verificar: AuditService.record() é chamado em auth/routes.py
- Verificar: DB context ativo during requests

## 9️⃣ DICAS SEGURANÇA

1. **Nunca commitar** `.env` ou `SECRET_KEY`
2. **Rotate SECRET_KEY** regularmente em produção
3. **Usar PostgreSQL** em produção (not SQLite)
4. **Ativar HTTPS** em produção (ENFORCE_HTTPS=true)
5. **Monitor logs** em Sentry/CloudWatch
6. **Backup audit_events** table regularmente
7. **Test uploads** com diferentes MIME types
8. **Testar rate limits** com Apache Bench ou JMeter

## 🔟 VERIFICAÇÃO PRÉ-PRODUÇÃO

```powershell
# 1. Testes passam?
python test_security_complete.py
# Resultado esperado: 10/10 PASS

# 2. Config de produção OK?
python -c "from src.config import ProductionConfig; print(f'DEBUG={ProductionConfig.DEBUG}')"
# Resultado esperado: DEBUG=False

# 3. Database conexão OK?
python -m flask --app wsgi.py db current
# Resultado esperado: Última migration (3b8c0a1d2e4f)

# 4. App boots?
python app.py
# Resultado esperado: "WARNING in werkzeug: Running on ..." (dev) ou similar production

# 5. Limiter ativo?
curl http://127.0.0.1:5000/auth/login -X POST -d "..." 20x
# Teste com script: for i in {1..30}; do curl ...; done
# Resultado esperado: 429 Too Many Requests após limite

# TODOS OK? Deploy com confiança ✅
```

---

## REFERÊNCIAS

- [HARDENING_PRODUCTION.md](HARDENING_PRODUCTION.md) - Documentação detalhada dos 10 dominios
- [RESUMO_EXECUTIVO.md](RESUMO_EXECUTIVO.md) - Overview técnico completo
- [test_security_complete.py](test_security_complete.py) - Validação de segurança
- [Flask Docs](https://flask.palletsprojects.com/)
- [SQLAlchemy Docs](https://docs.sqlalchemy.org/)
- [Flask-SQLAlchemy](https://flask-sqlalchemy.palletsprojects.com/)
- [Flask-Limiter](https://flask-limiter.readthedocs.io/)

---

**Tudo pronto? Boa sorte no deploy! 🚀**
