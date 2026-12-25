# app/models/investment.py
"""
Investment table.
Investor ne kis project mein kitna paisa lagaya — capital contribution.
Ye ownership % calculation ka base hai.
"""

from datetime import date, datetime
from decimal import Decimal
from sqlalchemy import String, Numeric, Date, DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Investment(Base):
    __tablename__ = "investments"

    id: Mapped[int] = mapped_column(primary_key=True)

    # Kaun investor? — FK to investors.id
    investor_id: Mapped[int] = mapped_column(
        ForeignKey("investors.id"), nullable=False
    )

    # Kaunsa project? — FK to projects.id
    project_id: Mapped[int] = mapped_column(
        ForeignKey("projects.id"), nullable=False
    )

    # Kitna paisa lagaya — DECIMAL exact
    amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)

    # Kab invest kiya
    date: Mapped[date] = mapped_column(Date, nullable=False)

    # Google Sheets row ID — dedup key. UNIQUE = DB-level duplicate protection.
    sheet_row_id: Mapped[str] = mapped_column(
        String(100), unique=True, nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )

    # --- Relationships ---
    # Ye investment kis investor ki? (Investor.investments se back_populates)
    investor = relationship("Investor", back_populates="investments")

    # Ye investment kis project ki? (Project.investments se back_populates)
    project = relationship("Project", back_populates="investments")