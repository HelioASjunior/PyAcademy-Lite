"""PT-BR: Testes basicos de fumaca para validar as principais rotas da aplicacao.
EN: Basic smoke tests to validate the application's main routes.
"""

from __future__ import annotations

import unittest

from src.app_factory import create_app


class AppSmokeTestCase(unittest.TestCase):
    """PT-BR: Valida que a aplicacao sobe e responde nas rotas principais.
    EN: Validate that the application boots and responds on key routes.
    """

    @classmethod
    def setUpClass(cls) -> None:
        """PT-BR: Cria um client Flask compartilhado para os testes de fumaca.
        EN: Create a shared Flask client for smoke tests.
        """
        app = create_app()
        app.config["TESTING"] = True
        cls.client = app.test_client()

    def test_home_page_renders(self) -> None:
        """PT-BR: Garante que a pagina inicial renderiza com sucesso.
        EN: Ensure the home page renders successfully.
        """
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_modules_endpoint_returns_data(self) -> None:
        """PT-BR: Garante que o endpoint de modulos retorna uma lista JSON.
        EN: Ensure the modules endpoint returns a JSON list.
        """
        response = self.client.get("/api/modules")
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(response.get_json(), list)
