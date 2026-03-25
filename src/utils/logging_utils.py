from __future__ import annotations

import json
import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
from typing import Any

from flask import Flask


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "timestamp": self.formatTime(record, "%Y-%m-%dT%H:%M:%S%z"),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }

        for key in ("event", "status", "ip", "user_id", "request_id"):
            value = getattr(record, key, None)
            if value is not None:
                payload[key] = value

        if record.exc_info:
            payload["exception"] = self.formatException(record.exc_info)
        return json.dumps(payload, ensure_ascii=True)


def configure_logging(app: Flask) -> None:
    log_level_name = str(app.config.get("LOG_LEVEL", "INFO")).upper()
    log_level = getattr(logging, log_level_name, logging.INFO)

    logs_dir = Path(app.config.get("LOG_DIR"))
    logs_dir.mkdir(parents=True, exist_ok=True)

    formatter = JsonFormatter()

    root_logger = logging.getLogger()
    root_logger.setLevel(log_level)
    root_logger.handlers.clear()

    stream_handler = logging.StreamHandler()
    stream_handler.setLevel(log_level)
    stream_handler.setFormatter(formatter)
    root_logger.addHandler(stream_handler)

    error_file = logs_dir / str(app.config.get("ERROR_LOG_FILE", "errors.log"))
    error_handler = RotatingFileHandler(error_file, maxBytes=5 * 1024 * 1024, backupCount=5, encoding="utf-8")
    error_handler.setLevel(logging.WARNING)
    error_handler.setFormatter(formatter)
    root_logger.addHandler(error_handler)

    auth_logger = logging.getLogger("auth")
    auth_logger.setLevel(logging.INFO)
    auth_logger.handlers.clear()

    auth_file = logs_dir / str(app.config.get("AUTH_LOG_FILE", "auth.log"))
    auth_handler = RotatingFileHandler(auth_file, maxBytes=5 * 1024 * 1024, backupCount=10, encoding="utf-8")
    auth_handler.setLevel(logging.INFO)
    auth_handler.setFormatter(formatter)
    auth_logger.addHandler(auth_handler)
    auth_logger.addHandler(stream_handler)
    auth_logger.propagate = False


def init_sentry(app: Flask) -> None:
    dsn = str(app.config.get("SENTRY_DSN", "")).strip()
    if not dsn:
        return

    sentry_sdk = __import__("sentry_sdk")
    flask_integration = __import__("sentry_sdk.integrations.flask", fromlist=["FlaskIntegration"])

    sentry_sdk.init(
        dsn=dsn,
        integrations=[flask_integration.FlaskIntegration()],
        traces_sample_rate=float(app.config.get("SENTRY_TRACES_SAMPLE_RATE", 0.0)),
        send_default_pii=False,
        environment=app.config.get("ENVIRONMENT", "development"),
    )
