from __future__ import annotations

import os
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit


BASE_DIR = Path(__file__).resolve().parent.parent


class BaseConfig:
	ENVIRONMENT = os.getenv("FLASK_ENV", "development")
	SECRET_KEY = os.getenv("SECRET_KEY", "dev-insecure-change-me")
	DEBUG = False
	TESTING = False

	SQLALCHEMY_TRACK_MODIFICATIONS = False
	SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR / 'pythontrainer.db'}")
	SQLALCHEMY_ENGINE_OPTIONS = {
		"pool_pre_ping": True,
		"pool_recycle": int(os.getenv("DB_POOL_RECYCLE_SECONDS", "1800")),
	}

	MAX_CONTENT_LENGTH = int(os.getenv("MAX_CONTENT_LENGTH", str(2 * 1024 * 1024)))
	UPLOAD_FOLDER = BASE_DIR / "static" / "uploads"
	UPLOAD_PROVIDER = os.getenv("UPLOAD_PROVIDER", "local").lower()
	PUBLIC_UPLOAD_BASE_URL = os.getenv("PUBLIC_UPLOAD_BASE_URL", "")
	ALLOWED_IMAGE_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}

	S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME", "")
	S3_REGION = os.getenv("S3_REGION", "")
	S3_ACCESS_KEY_ID = os.getenv("S3_ACCESS_KEY_ID", "")
	S3_SECRET_ACCESS_KEY = os.getenv("S3_SECRET_ACCESS_KEY", "")
	S3_ENDPOINT_URL = os.getenv("S3_ENDPOINT_URL", "")
	S3_OBJECT_PREFIX = os.getenv("S3_OBJECT_PREFIX", "uploads")

	CLOUDINARY_CLOUD_NAME = os.getenv("CLOUDINARY_CLOUD_NAME", "")
	CLOUDINARY_API_KEY = os.getenv("CLOUDINARY_API_KEY", "")
	CLOUDINARY_API_SECRET = os.getenv("CLOUDINARY_API_SECRET", "")
	CLOUDINARY_FOLDER = os.getenv("CLOUDINARY_FOLDER", "pythontrainer")

	WTF_CSRF_TIME_LIMIT = int(os.getenv("WTF_CSRF_TIME_LIMIT", "3600"))

	SESSION_COOKIE_HTTPONLY = True
	SESSION_COOKIE_SAMESITE = "Lax"
	SESSION_COOKIE_SECURE = False
	SESSION_COOKIE_NAME = os.getenv("SESSION_COOKIE_NAME", "pythontrainer_session")
	PERMANENT_SESSION_LIFETIME = int(os.getenv("SESSION_LIFETIME_SECONDS", str(60 * 60 * 12)))
	SESSION_REFRESH_EACH_REQUEST = True
	REMEMBER_COOKIE_HTTPONLY = True
	REMEMBER_COOKIE_SAMESITE = "Lax"
	REMEMBER_COOKIE_SECURE = False
	REMEMBER_COOKIE_DURATION = int(os.getenv("REMEMBER_COOKIE_DURATION_SECONDS", str(60 * 60 * 24 * 14)))
	PREFERRED_URL_SCHEME = "http"

	MAX_LOGIN_ATTEMPTS = int(os.getenv("MAX_LOGIN_ATTEMPTS", "5"))
	LOGIN_WINDOW_MINUTES = int(os.getenv("LOGIN_WINDOW_MINUTES", "15"))
	LOGIN_PROGRESSIVE_BLOCK_BASE_SECONDS = int(os.getenv("LOGIN_PROGRESSIVE_BLOCK_BASE_SECONDS", "30"))
	LOGIN_PROGRESSIVE_BLOCK_CAP_SECONDS = int(os.getenv("LOGIN_PROGRESSIVE_BLOCK_CAP_SECONDS", "900"))
	LOGIN_HIJACK_IP_PREFIX = int(os.getenv("LOGIN_HIJACK_IP_PREFIX", "24"))

	EMAIL_CONFIRM_TOKEN_MINUTES = int(os.getenv("EMAIL_CONFIRM_TOKEN_MINUTES", "30"))
	PASSWORD_RESET_TOKEN_MINUTES = int(os.getenv("PASSWORD_RESET_TOKEN_MINUTES", "15"))

	EMAIL_ENABLED = os.getenv("EMAIL_ENABLED", "false").lower() == "true"
	MAIL_HOST = os.getenv("MAIL_HOST", "")
	MAIL_PORT = int(os.getenv("MAIL_PORT", "587"))
	MAIL_USERNAME = os.getenv("MAIL_USERNAME", "")
	MAIL_PASSWORD = os.getenv("MAIL_PASSWORD", "")
	MAIL_FROM = os.getenv("MAIL_FROM", "noreply@pythontrainer.local")
	MAIL_USE_TLS = os.getenv("MAIL_USE_TLS", "true").lower() == "true"

	CAPTCHA_ENABLED = os.getenv("CAPTCHA_ENABLED", "false").lower() == "true"
	CAPTCHA_PROVIDER = os.getenv("CAPTCHA_PROVIDER", "turnstile")
	TURNSTILE_SITE_KEY = os.getenv("TURNSTILE_SITE_KEY", "")
	TURNSTILE_SECRET_KEY = os.getenv("TURNSTILE_SECRET_KEY", "")
	RECAPTCHA_SITE_KEY = os.getenv("RECAPTCHA_SITE_KEY", "")
	RECAPTCHA_SECRET_KEY = os.getenv("RECAPTCHA_SECRET_KEY", "")

	TRUST_PROXY_COUNT = int(os.getenv("TRUST_PROXY_COUNT", "1"))
	ENFORCE_HTTPS = os.getenv("ENFORCE_HTTPS", "false").lower() == "true"
	RATELIMIT_STORAGE_URI = os.getenv("RATELIMIT_STORAGE_URI", "memory://")
	RATELIMIT_HEADERS_ENABLED = os.getenv("RATELIMIT_HEADERS_ENABLED", "true").lower() == "true"

	LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
	LOG_DIR = os.getenv("LOG_DIR", str(BASE_DIR / "logs"))
	AUTH_LOG_FILE = os.getenv("AUTH_LOG_FILE", "auth.log")
	ERROR_LOG_FILE = os.getenv("ERROR_LOG_FILE", "errors.log")
	SENTRY_DSN = os.getenv("SENTRY_DSN", "")
	SENTRY_TRACES_SAMPLE_RATE = float(os.getenv("SENTRY_TRACES_SAMPLE_RATE", "0.0"))

	ACCOUNT_DELETION_REQUIRES_PASSWORD = os.getenv("ACCOUNT_DELETION_REQUIRES_PASSWORD", "true").lower() == "true"


class DevelopmentConfig(BaseConfig):
	ENVIRONMENT = "development"
	DEBUG = True
	SESSION_COOKIE_SECURE = False
	REMEMBER_COOKIE_SECURE = False


class ProductionConfig(BaseConfig):
	ENVIRONMENT = "production"
	DEBUG = False
	SESSION_COOKIE_SECURE = True
	REMEMBER_COOKIE_SECURE = True
	ENFORCE_HTTPS = True
	PREFERRED_URL_SCHEME = "https"


class TestingConfig(BaseConfig):
	ENVIRONMENT = "testing"
	DEBUG = False
	TESTING = True
	WTF_CSRF_ENABLED = False
	SESSION_COOKIE_SECURE = False
	REMEMBER_COOKIE_SECURE = False


def resolve_config() -> type[BaseConfig]:
	env = os.getenv("FLASK_ENV", "development").lower()
	if env == "testing":
		return TestingConfig
	if env == "production":
		return ProductionConfig
	return DevelopmentConfig


def build_database_uri(raw_uri: str, enforce_ssl: bool = False) -> str:
	if not raw_uri:
		return raw_uri

	uri = raw_uri
	if uri.startswith("postgres://"):
		uri = uri.replace("postgres://", "postgresql://", 1)
	if uri.startswith("postgresql://"):
		uri = uri.replace("postgresql://", "postgresql+psycopg://", 1)

	if not enforce_ssl or not uri.startswith("postgresql+psycopg://"):
		return uri

	parts = urlsplit(uri)
	query = dict(parse_qsl(parts.query, keep_blank_values=True))
	query.setdefault("sslmode", "require")
	return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(query), parts.fragment))


HOST = os.getenv("HOST", "127.0.0.1")
PORT = int(os.getenv("PORT", "5000"))

# Compatibilidade com módulos legados ainda presentes no repositório.
STATIC_DIR = BASE_DIR / "static"
TEMPLATES_DIR = BASE_DIR / "templates"
DATA_DIR = BASE_DIR / "data"
EXERCISE_BANK_DIR = DATA_DIR / "exercise_bank"
EXERCISE_BATCH_DIR = EXERCISE_BANK_DIR / "batches"
DB_PATH = BASE_DIR / "pythontrainer.db"
UPLOADS_DIR = STATIC_DIR / "uploads"
DEFAULT_USERNAME = "user"
EXECUTION_TIMEOUT_SECONDS = 5
MAX_CODE_LENGTH = 20_000
MAX_PROFILE_IMAGE_SIZE = 2 * 1024 * 1024
ALLOWED_IMAGE_EXTENSIONS = BaseConfig.ALLOWED_IMAGE_EXTENSIONS
SECRET_KEY = BaseConfig.SECRET_KEY
