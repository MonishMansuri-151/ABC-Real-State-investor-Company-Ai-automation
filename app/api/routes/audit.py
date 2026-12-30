# app/api/routes/audit.py
"""Audit log routes."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.core.security import verify_api_key
from app.models import AuditLog
from app.schemas.audit import AuditLogResponse

router = APIRouter(
    prefix="/api/v1/audit-logs",
    tags=["audit"],
    dependencies=[Depends(verify_api_key)],
)


@router.get("", response_model=list[AuditLogResponse])
def list_audit_logs(db: Session = Depends(get_db)):
    """Audit trail — latest first."""
    return db.query(AuditLog).order_by(AuditLog.timestamp.desc()).all()