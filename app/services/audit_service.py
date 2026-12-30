# app/services/audit_service.py
"""
Audit logging service.
Har important action ka record — sync, calculation, approval, rejection.
Append-only — kabhi update/delete nahi.
"""

import logging
from typing import Any

from sqlalchemy.orm import Session

from app.models import AuditLog

logger = logging.getLogger(__name__)


def log_action(
    db: Session,
    action: str,
    entity: str,
    entity_id: int | None = None,
    details: dict[str, Any] | None = None,
) -> AuditLog:
    """
    Audit log entry banao aur save karo.

    Args:
        db: DB session
        action: "sync" / "calc" / "approve" / "reject"
        entity: "transaction" / "investor" / "project" / "analysis"
        entity_id: us entity ka id (optional)
        details: extra info JSON mein (optional)

    Returns: created AuditLog object
    """
    entry = AuditLog(
        action=action,
        entity=entity,
        entity_id=entity_id,
        details_json=details,
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)

    logger.info(
        "Audit: action=%s entity=%s entity_id=%s",
        action, entity, entity_id
    )
    return entry