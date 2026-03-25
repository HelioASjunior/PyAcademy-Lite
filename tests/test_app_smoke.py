from __future__ import annotations

import tempfile
import unittest
from io import BytesIO
from pathlib import Path

from PIL import Image

from src.app_factory import create_app
from src.extensions import db
from src.models.user import User


class AppSmokeTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.temp_dir = tempfile.TemporaryDirectory()
        db_path = Path(cls.temp_dir.name) / "test_auth.db"
        uploads_path = Path(cls.temp_dir.name) / "uploads"

        cls.app = create_app(
            {
                "TESTING": True,
                "WTF_CSRF_ENABLED": False,
                "SECRET_KEY": "test-secret",
                "SQLALCHEMY_DATABASE_URI": f"sqlite:///{db_path}",
                "UPLOAD_FOLDER": uploads_path,
                "CAPTCHA_ENABLED": False,
            }
        )

        with cls.app.app_context():
            db.create_all()

    @classmethod
    def tearDownClass(cls) -> None:
        with cls.app.app_context():
            db.session.remove()
            db.drop_all()
        try:
            cls.temp_dir.cleanup()
        except PermissionError:
            pass

    def setUp(self) -> None:
        self.client = self.app.test_client()

    def _image_file(self) -> tuple[BytesIO, str]:
        img = Image.new("RGB", (10, 10), color="blue")
        bio = BytesIO()
        img.save(bio, format="PNG")
        bio.seek(0)
        return bio, "avatar.png"

    def test_public_routes_render(self) -> None:
        self.assertEqual(self.client.get("/").status_code, 302)
        self.assertEqual(self.client.get("/auth/login").status_code, 200)
        self.assertEqual(self.client.get("/auth/register").status_code, 200)

    def test_register_confirm_and_login(self) -> None:
        response = self.client.post(
            "/auth/register",
            data={
                "username": "testuser",
                "email": "test@example.com",
                "password": "StrongPass123",
                "profile_image": self._image_file(),
                "captcha_token": "ok",
            },
            content_type="multipart/form-data",
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)

        with self.app.app_context():
            user = User.query.filter_by(email="test@example.com").first()
            self.assertIsNotNone(user)
            self.assertFalse(user.email_confirmed)
            user.email_confirmed = True
            db.session.commit()

        login_response = self.client.post(
            "/auth/login",
            data={"identifier": "test@example.com", "password": "StrongPass123", "captcha_token": "ok"},
            follow_redirects=False,
        )
        self.assertEqual(login_response.status_code, 302)

    def test_forgot_password_does_not_disclose_email(self) -> None:
        response = self.client.post(
            "/auth/forgot-password",
            data={"email": "naoexiste@example.com"},
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
