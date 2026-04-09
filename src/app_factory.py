"""Fábrica da aplicação Flask, configuração do Flask-Login e banner de inicialização."""
from __future__ import annotations

from flask import Flask
from flask_login import LoginManager

from course_data import MODULES, PROJECTS
from src.auth.models import AuthUser
from src.config import HOST, PORT, SECRET_KEY, STATIC_DIR, TEMPLATES_DIR
from src.repositories.progress_repository import get_account_by_id, init_db
from src.web.routes import web


def create_app() -> Flask:
    app = Flask(
        __name__,
        template_folder=str(TEMPLATES_DIR),
        static_folder=str(STATIC_DIR),
    )

    app.config["JSON_ENSURE_ASCII"] = False
    app.config["SECRET_KEY"]        = SECRET_KEY

    # ── Flask-Login ──────────────────────────────────────────────────────────
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view          = "auth.login"   # type: ignore[assignment]
    login_manager.login_message       = "Faça login para acessar o PythonTrainer."
    login_manager.login_message_category = "warning"

    @login_manager.user_loader
    def load_user(user_id: str) -> AuthUser | None:
        account = get_account_by_id(int(user_id))
        return AuthUser(account) if account else None

    # ── Blueprints ───────────────────────────────────────────────────────────
    from src.auth.routes import auth as auth_bp  # importação local para evitar circular

    app.register_blueprint(auth_bp)
    app.register_blueprint(web)

    # ── Banco de dados ───────────────────────────────────────────────────────
    init_db()

    return app


def print_startup_banner() -> None:
    print("=" * 50)
    print("  PythonTrainer — Plataforma de Aprendizado")
    print("=" * 50)
    print(f"  Módulos de curso : {len(MODULES)}")
    print(f"  Projetos práticos: {len(PROJECTS)}")
    print("  Banco SQLite     : pronto")
    print("  Autenticação     : ativa")
    print()
    print(f"  Acesse: http://{HOST}:{PORT}")
    print("=" * 50)
