# app/api/routes/sync.py
"""Sync routes — full implementation (Phase 06)."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.core.security import verify_api_key
from app.models import AuditLog
from app.schemas.sync import SyncResponse, SyncStatusResponse
from app.services.sync_service import run_full_sync

router = APIRouter(
    prefix="/api/v1/sync",
    tags=["sync"],
    dependencies=[Depends(verify_api_key)],
)


@router.post("", response_model=SyncResponse)
def manual_sync(db: Session = Depends(get_db)):
    """Manual Google Sheets sync — full pipeline."""
    return run_full_sync(db)


@router.get("/status", response_model=SyncStatusResponse)
def sync_status(db: Session = Depends(get_db)):
    """Last sync info — audit log se."""
    last = (
        db.query(AuditLog)
        .filter(AuditLog.action == "sync")
        .order_by(AuditLog.timestamp.desc())
        .first()
    )
    if not last:
        return SyncStatusResponse(
            last_sync=None,
            rows_fetched=0,
            rows_inserted=0,
            rows_skipped=0,
            rows_errors=0,
        )

    details = last.details_json or {}
    return SyncStatusResponse(
        last_sync=last.timestamp.isoformat(),
        rows_fetched=details.get("rows_fetched", 0),
        rows_inserted=details.get("rows_inserted", 0),
        rows_skipped=details.get("rows_skipped", 0),
        rows_errors=details.get("rows_errors", 0),
    )