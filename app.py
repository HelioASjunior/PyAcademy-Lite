"""PT-BR: Ponto de entrada fino da aplicacao Flask.
EN: Thin entry point for the Flask application.
"""

from __future__ import annotations

import os
import sys

from dotenv import load_dotenv

load_dotenv()

from src.app_factory import create_app, print_startup_banner
from src.config import HOST, PORT

app = create_app()


def main() -> None:
    """PT-BR: Inicializa codificacao no Windows, imprime banner e sobe o servidor.
    EN: Initialize Windows encoding, print the banner, and start the server.
    """
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    print_startup_banner()
    app.run(
        debug=False,
        host=os.getenv("HOST", HOST),
        port=int(os.getenv("PORT", str(PORT))),
    )


if __name__ == "__main__":
    main()
