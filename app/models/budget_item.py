# app/models/budget_item.py
"""
BudgetItem table.
Project ke andar har category ka budgeted amount.
Budget vs actual variance calculation ke liye.
"""

from decimal import Decimal
from sqlalchemy import String, Numeric, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class BudgetItem(Base):
    __tablename__ = "budget_items"

    id: Mapped[int] = mapped_column(primary_key=True)

    # Kaunsa project?
    project_id: Mapped[int] = mapped_column(
        ForeignKey("projects.id"), nullable=False
    )

    # Category: "Labour", "Material", "Marketing", etc.
    category: Mapped[str] = mapped_column(String(100), nullable=False)

    # Is category ka budgeted amount
    budgeted_amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)

    # --- Relationship ---
    project = relationship("Project", back_populates="budget_items")