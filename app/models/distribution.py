# app/models/distribution.py
"""
Distribution table.
Profit sharing — kis investor ko kitna profit mila, kis period mein.
Ye calculated data store karta hai (financial engine se aata hai).
"""

from datetime import datetime
from decimal import Decimal
from sqlalchemy import String, Numeric, DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Distribution(Base):
    __tablename__ = "distributions"

    id: Mapped[int] = mapped_column(primary_key=True)

    # Kaunsa project?
    project_id: Mapped[int] = mapped_column(
        ForeignKey("projects.id"), nullable=False
    )

    # Kaunsa investor?
    investor_id: Mapped[int] = mapped_column(
        ForeignKey("investors.id"), nullable=False
    )

    # Period: "2024-Q1" ya "2024-01" — string flexible hai
    period: Mapped[str] = mapped_column(String(20), nullable=False)

    # Us period ka total profit
    profit_total: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)

    # Investor ka ownership % — max 100.00, isliye Numeric(5,2)
    ownership_pct: Mapped[Decimal] = mapped_column(Numeric(5, 2), nullable=False)

    # Investor ka share = profit_total × ownership_pct / 100
    share_amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)

    # Status: calculated / approved / paid
    status: Mapped[str] = mapped_column(String(20), default="calculated")

    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )

    # --- Relationships ---
    project = relationship("Project", back_populates="distributions")
    investor = relationship("Investor", back_populates="distributions")