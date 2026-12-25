# app/models/transaction.py
"""
Transaction table.
Project ka operational cash flow — income (rent, sale) aur expense (labour, material).
Ye P&L calculation ka base hai.
"""

from datetime import date as date_type, datetime
from decimal import Decimal
from sqlalchemy import String, Numeric, Date, Boolean, DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id: Mapped[int] = mapped_column(primary_key=True)

    # Kaunsa project? — FK
    project_id: Mapped[int] = mapped_column(
        ForeignKey("projects.id"), nullable=False
    )

    # Type: "income" ya "expense"
    type: Mapped[str] = mapped_column(String(20), nullable=False)

    # Category: "Rent", "Labour", "Material", etc.
    category: Mapped[str] = mapped_column(String(100), nullable=False)

    # Amount — DECIMAL exact (float nahi)
    amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)

    # Transaction ki date
    date: Mapped[date_type] = mapped_column(Date, nullable=False)

    # Description — optional
    description: Mapped[str] = mapped_column(String(500), nullable=True)

    # Google Sheets row ID — dedup key. UNIQUE = DB-level guarantee.
    sheet_row_id: Mapped[str] = mapped_column(
        String(100), unique=True, nullable=False
    )

    # Validation flag: False = Sheets se aaya, abhi validate nahi hua
    # True = validation pipeline pass kar gaya
    validated: Mapped[bool] = mapped_column(Boolean, default=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )

    # --- Relationship ---
    # Ye transaction kis project ka? (Project.transactions se back_populates)
    project = relationship("Project", back_populates="transactions")