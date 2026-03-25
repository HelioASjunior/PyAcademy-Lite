from __future__ import annotations

import logging
from pathlib import Path

from flask import Flask, g, redirect, request, session
from flask_login import current_user, logout_user
from werkzeug.middleware.proxy_fix import ProxyFix

from src.auth import auth_bp
from src.config import HOST, PORT, build_database_uri, resolve_config
from src.error_handlers import register_error_handlers
from src.extensions import csrf, db, limiter, login_manager, migrate
from src.models import User
from src.repositories.progress_repository import init_db as init_progress_db
from src.services.audit_service import AuditService
from src.utils.logging_utils import configure_logging, init_sentry
from src.utils.security import build_security_headers
from src.utils.session_security import build_session_fingerprint, clear_authenticated_session, ip_prefix
from src.web.main_routes import main_bp
from src.web.routes import web


def create_app(test_config: dict | None = None) -> Flask:
    app = Flask(__name__, template_folder="../templates", static_folder="../static")
    app.config.from_object(resolve_config())
    if test_config:
        app.config.update(test_config)

    db_uri = str(app.config.get("SQLALCHEMY_DATABASE_URI", ""))
    enforce_db_ssl = bool(app.config.get("ENVIRONMENT") == "production")
    app.config["SQLALCHEMY_DATABASE_URI"] = build_database_uri(db_uri, enforce_ssl=enforce_db_ssl)

    proxy_count = int(app.config.get("TRUST_PROXY_COUNT", 1))
    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=proxy_count, x_proto=proxy_count, x_host=proxy_count)

    Path(app.config["UPLOAD_FOLDER"]).mkdir(parents=True, exist_ok=True)
    configure_logging(app)
    init_sentry(app)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    csrf.init_app(app)
    limiter.init_app(app)
    csrf.exempt(web)

    login_manager.login_view = "auth.login"
    login_manager.login_message = "Faça login para acessar esta página."

    @login_manager.user_loader
    def load_user(user_id: str) -> User | None:
        return User.query.get(int(user_id))

    @app.before_request
    def enforce_https_in_production():
        if app.config.get("ENFORCE_HTTPS", False) and not request.is_secure:
            if request.headers.get("X-Forwarded-Proto", "http") != "https":
                return redirect(request.url.replace("http://", "https://", 1), code=301)
        return None

    @app.before_request
    def protect_authenticated_session():
        g.client_ip_prefix = ip_prefix(request.remote_addr or "0.0.0.0", app.config.get("LOGIN_HIJACK_IP_PREFIX", 24))
        if not current_user.is_authenticated:
            return None

        expected = str(session.get("session_fingerprint", ""))
        current = build_session_fingerprint(request)
        if expected and expected != current:
            app.logger.warning("Session fingerprint mismatch", extra={"event": "session_hijack_blocked"})
            AuditService.record(
                event_type="session_hijack_blocked",
                user_id=current_user.id,
                status="blocked",
                ip_address=request.remote_addr,
                user_agent=request.user_agent.string,
            )
            clear_authenticated_session()
            logout_user()
            return redirect(request.url_root.rstrip("/") + "/auth/login")
        return None

    @app.after_request
    def apply_security_headers(response):
        for header, value in build_security_headers().items():
            response.headers[header] = value
        if app.config.get("ENFORCE_HTTPS", False):
            response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
        response.headers["Cache-Control"] = "no-store"
        return response

    @app.context_processor
    def inject_security_context():
        return {
            "captcha_enabled": app.config.get("CAPTCHA_ENABLED", False),
            "captcha_provider": app.config.get("CAPTCHA_PROVIDER", "turnstile"),
            "turnstile_site_key": app.config.get("TURNSTILE_SITE_KEY", ""),
            "recaptcha_site_key": app.config.get("RECAPTCHA_SITE_KEY", ""),
        }

    app.register_blueprint(auth_bp)
    app.register_blueprint(web)
    app.register_blueprint(main_bp)
    register_error_handlers(app)

    with app.app_context():
        init_progress_db()

    app.logger.info(
        "Application booted",
        extra={
            "event": "app_start",
            "environment": app.config.get("ENVIRONMENT"),
            "https_enforced": bool(app.config.get("ENFORCE_HTTPS", False)),
        },
    )

    return app


def print_startup_banner() -> None:
    logging.getLogger("app").info(
        "Startup",
        extra={
            "event": "startup",
            "host": HOST,
            "port": PORT,
        },
    )
