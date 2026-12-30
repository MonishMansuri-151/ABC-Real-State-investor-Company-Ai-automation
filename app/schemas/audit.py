# app/schemas/audit.py
"""Audit log schemas."""

from datetime import datetime
from pydantic import BaseModel, ConfigDict


class AuditLogResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    action: str
    entity: str
    entity_id: int | None
    details_json: dict | None
    timestamp: datetime