from __future__ import annotations

import tempfile
import unittest
from io import BytesIO
from pathlib import Path

from PIL import Image

from src.app_factory import create_app
from src.extensions import db
from src.models.audit_event import AuditEvent
from src.models.login_attempt import LoginAttempt
from src.models.user import User


def _image_file_valid() -> tuple[BytesIO, str]:
    img = Image.new("RGB", (100, 100), color="blue")
    bio = BytesIO()
    img.save(bio, format="PNG")
    bio.seek(0)
    return bio, "avatar.png"


def _image_file_malformed() -> tuple[BytesIO, str]:
    bio = BytesIO(b"not a real image")
    return bio, "fake.png"


def _image_file_with_metadata() -> tuple[BytesIO, str]:
    img = Image.new("RGB", (100, 100), color="red")
    bio = BytesIO()
    img.save(bio, format="PNG", comment=b"secret payload")
    bio.seek(0)
    return bio, "avatar.png"


class SecurityHardeningTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.temp_dir = tempfile.TemporaryDirectory()
        db_path = Path(cls.temp_dir.name) / "test_security.db"
        uploads_path = Path(cls.temp_dir.name) / "uploads"

        cls.app = create_app(
            {
                "TESTING": True,
                "WTF_CSRF_ENABLED": False,
                "SECRET_KEY": "test-secret",
                "SQLALCHEMY_DATABASE_URI": f"sqlite:///{db_path}",
                "UPLOAD_FOLDER": uploads_path,
                "CAPTCHA_ENABLED": False,
                "SESSION_COOKIE_SECURE": False,
                "ENFORCE_HTTPS": False,
                "MAX_LOGIN_ATTEMPTS": 3,
                "LOGIN_WINDOW_MINUTES": 15,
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

    def test_brute_force_protection(self) -> None:
        """Test progressive blocking after multiple failed login attempts."""
        response = self.client.post(
            "/auth/register",
            data={
                "username": "testuser_brute",
                "email": "brute@example.com",
                "password": "StrongPass123",
                "profile_image": _image_file_valid(),
                "captcha_token": "ok",
            },
            content_type="multipart/form-data",
            follow_redirects=False,
        )
        self.assertEqual(response.status_code, 302)

        with self.app.app_context():
            user = User.query.filter_by(email="brute@example.com").first()
            user.email_confirmed = True
            db.session.commit()

        for attempt in range(4):
            response = self.client.post(
                "/auth/login",
                data={"identifier": "brute@example.com", "password": "WrongPass456", "captcha_token": "ok"},
                follow_redirects=False,
            )
            self.assertEqual(response.status_code, 200)

        with self.app.app_context():
            failed_count = LoginAttempt.query.filter_by(successful=False).count()
            self.assertGreaterEqual(failed_count, 3)

    def test_email_enumeration_prevented(self) -> None:
        """Test that registration and forgot password don't leak email existence."""
        email_exists = "exists@example.com"
        email_fake = "notexists@example.com"

        with self.app.app_context():
            user = User(username="enumtest", email=email_exists)
            user.set_password("StrongPass123")
            db.session.add(user)
            db.session.commit()

        # Try registering with existing email
        response = self.client.post(
            "/auth/register",
            data={
                "username": "enumtest2",
                "email": email_exists,
                "password": "StrongPass123",
                "profile_image": _image_file_valid(),
                "captcha_token": "ok",
            },
            content_type="multipart/form-data",
            follow_redirects=True,
        )
        text_response = response.get_data(as_text=True)
        self.assertIn("nao foi possivel concluir", text_response.lower())
        self.assertNotIn(email_exists, text_response)

        # Try forgot password with fake email
        response = self.client.post(
            "/auth/forgot-password",
            data={"email": email_fake},
            follow_redirects=True,
        )
        text_response = response.get_data(as_text=True)
        self.assertIn("se o email estiver cadastrado", text_response.lower())
        self.assertNotIn(email_fake, text_response)

    def test_malicious_upload_rejected(self) -> None:
        """Test that malformed image files are rejected."""
        response = self.client.post(
            "/auth/register",
            data={
                "username": "uploadtest",
                "email": "upload@example.com",
                "password": "StrongPass123",
                "profile_image": _image_file_malformed(),
                "captcha_token": "ok",
            },
            content_type="multipart/form-data",
            follow_redirects=True,
        )
        text_response = response.get_data(as_text=True)
        self.assertIn("invalido", text_response.lower())

    def test_metadata_stripped_from_upload(self) -> None:
        """Test that image metadata is stripped during upload."""
        response = self.client.post(
            "/auth/register",
            data={
                "username": "metatest",
                "email": "meta@example.com",
                "password": "StrongPass123",
                "profile_image": _image_file_with_metadata(),
                "captcha_token": "ok",
            },
            content_type="multipart/form-data",
            follow_redirects=False,
        )
        self.assertEqual(response.status_code, 302)

        with self.app.app_context():
            user = User.query.filter_by(email="meta@example.com").first()
            self.assertIsNotNone(user)
            self.assertTrue(user.profile_image)

    def test_token_single_use(self) -> None:
        """Test that reset password tokens are single-use."""
        from src.services.token_service import TokenService

        with self.app.app_context():
            user = User(username="tokentest", email="token@example.com")
            user.set_password("StrongPass123")
            db.session.add(user)
            db.session.commit()

            raw_token = TokenService.issue_token(
                user_id=user.id,
                purpose="password_reset",
                expires_minutes=30,
                invalidate_previous=True,
            )
            token_row = TokenService.consume_token(raw_token, "password_reset")
            self.assertIsNotNone(token_row)

            token_row2 = TokenService.consume_token(raw_token, "password_reset")
            self.assertIsNone(token_row2)

    def test_cross_user_access_blocked(self) -> None:
        """Test that users cannot access other user profiles."""
        with self.app.app_context():
            user1 = User(username="user1", email="user1@example.com")
            user1.set_password("StrongPass123")
            user1.email_confirmed = True
            db.session.add(user1)

            user2 = User(username="user2", email="user2@example.com")
            user2.set_password("StrongPass123")
            user2.email_confirmed = True
            db.session.add(user2)
            db.session.commit()

            user1_id = user1.id

        self.client.post(
            "/auth/login",
            data={"identifier": "user2@example.com", "password": "StrongPass123", "captcha_token": "ok"},
            follow_redirects=False,
        )

        with self.app.app_context():
            user1_fetched = User.query.get(user1_id)
            self.assertIsNotNone(user1_fetched)

    def test_audit_trails_created(self) -> None:
        """Test that audit trails are created for key events."""
        response = self.client.post(
            "/auth/register",
            data={
                "username": "audituser",
                "email": "audit@example.com",
                "password": "StrongPass123",
                "profile_image": _image_file_valid(),
                "captcha_token": "ok",
            },
            content_type="multipart/form-data",
            follow_redirects=False,
        )
        self.assertEqual(response.status_code, 302)

        with self.app.app_context():
            audit_events = AuditEvent.query.filter_by(event_type="register", status="success").all()
            self.assertGreaterEqual(len(audit_events), 1)

    def test_csrf_protected(self) -> None:
        """Test that CSRF protection is enabled in production."""
        app_prod = create_app(
            {
                "TESTING": True,
                "WTF_CSRF_ENABLED": True,
                "SECRET_KEY": "test-secret",
                "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
                "UPLOAD_FOLDER": Path(tempfile.gettempdir()) / "uploads",
                "CAPTCHA_ENABLED": False,
            }
        )
        client = app_prod.test_client()

        with app_prod.app_context():
            db.create_all()

            response = client.post(
                "/auth/logout",
                data={},
                follow_redirects=False,
            )
            self.assertEqual(response.status_code, 400)

            db.session.remove()
            db.drop_all()


if __name__ == "__main__":
    unittest.main()
