from __future__ import annotations

import json
import logging
from typing import Any

from src.extensions import db
from src.models.audit_event import AuditEvent


SENSITIVE_KEYS = {"password", "token", "secret", "authorization", "cookie", "email"}


class AuditService:
    logger = logging.getLogger("auth")

    @classmethod
    def record(
        cls,
        event_type: str,
        status: str,
        user_id: int | None,
        ip_address: str | None,
        user_agent: str | None,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        safe_metadata = cls._sanitize_metadata(metadata or {})
        event = AuditEvent(
            event_type=event_type,
            status=status,
            user_id=user_id,
            ip_address=ip_address,
            user_agent=(user_agent or "")[:255],
            metadata_json=json.dumps(safe_metadata, ensure_ascii=True) if safe_metadata else None,
        )
        db.session.add(event)
        db.session.commit()

        cls.logger.info(
            "audit_event",
            extra={
                "event": event_type,
                "status": status,
                "user_id": user_id,
                "ip": ip_address,
            },
        )

    @staticmethod
    def _sanitize_metadata(metadata: dict[str, Any]) -> dict[str, Any]:
        sanitized: dict[str, Any] = {}
        for key, value in metadata.items():
            lowered = key.lower()
            if any(term in lowered for term in SENSITIVE_KEYS):
                sanitized[key] = "[REDACTED]"
            elif isinstance(value, str):
                sanitized[key] = value[:200]
            else:
                sanitized[key] = value
        return sanitized
