# app/schemas/sync.py
"""Sync schemas — detailed sync report."""

from pydantic import BaseModel


class SyncResponse(BaseModel):
    """Manual sync ka result."""
    rows_fetched: int
    rows_inserted: int
    rows_skipped: int
    rows_errors: int
    errors: list[str]


class SyncStatusResponse(BaseModel):
    """Last sync ka status."""
    last_sync: str | None
    rows_fetched: int
    rows_inserted: int
    rows_skipped: int
    rows_errors: int