# app/models/audit_log.py
"""
AuditLog table.
Har important action ka record — sync, calculation, approval, rejection.
Ye table APPEND-ONLY hai — kabhi update/delete nahi.
"""

from datetime import datetime
from sqlalchemy import String, Integer, JSON, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id: Mapped[int] = mapped_column(primary_key=True)

    # Action: "sync" / "calc" / "approve" / "reject"
    action: Mapped[str] = mapped_column(String(50), nullable=False)

    # Entity: "transaction" / "investor" / "project" / "analysis"
    entity: Mapped[str] = mapped_column(String(50), nullable=False)

    # Us entity ka id (nullable — kuch actions mein specific entity nahi)
    entity_id: Mapped[int] = mapped_column(Integer, nullable=True)

    # Extra details — JSON mein (e.g., {"rows_fetched": 5, "skipped": 1})
    details_json: Mapped[dict] = mapped_column(JSON, nullable=True)

    # Kab hua — database timestamp
    timestamp: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )

    # NO relationships — standalone, append-only