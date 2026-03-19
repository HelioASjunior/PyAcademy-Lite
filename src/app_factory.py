"""PT-BR: Fabrica da aplicacao Flask e banner de inicializacao.
EN: Flask application factory and startup banner.
"""

from __future__ import annotations

from flask import Flask

from course_data import MODULES, PROJECTS
from src.config import HOST, PORT, STATIC_DIR, TEMPLATES_DIR
from src.repositories.progress_repository import init_db
from src.web.routes import web


def create_app() -> Flask:
    """PT-BR: Cria a aplicacao Flask com templates, estaticos e rotas registradas.
    EN: Create the Flask app with templates, static files, and registered routes.
    """
    app = Flask(
        __name__,
        template_folder=str(TEMPLATES_DIR),
        static_folder=str(STATIC_DIR),
    )
    app.config["JSON_ENSURE_ASCII"] = False
    init_db()
    app.register_blueprint(web)
    return app


def print_startup_banner() -> None:
    """PT-BR: Imprime o banner de inicializacao usado no modo local.
    EN: Print the startup banner used for local execution.
    """
    print("=" * 50)
    print("  PythonTrainer -- Plataforma de Aprendizado")
    print("=" * 50)
    print(f"  Modulos de curso : {len(MODULES)}")
    print(f"  Projetos praticos: {len(PROJECTS)}")
    print("  Banco SQLite     : pronto")
    print()
    print(f"  Acesse: http://{HOST}:{PORT}")
    print("=" * 50)
