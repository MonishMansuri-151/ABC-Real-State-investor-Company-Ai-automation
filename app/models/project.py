# app/models/project.py
"""
Project table.
Real estate projects — jisme paisa invest hota hai aur kharch hota hai.
"""

from datetime import date, datetime
from decimal import Decimal
from sqlalchemy import String, Numeric, Date, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Project(Base):
    __tablename__ = "projects"

    id: Mapped[int] = mapped_column(primary_key=True)

    # Project ka naam
    name: Mapped[str] = mapped_column(String(200), nullable=False)

    # Description — optional
    description: Mapped[str] = mapped_column(String(1000), nullable=True)

    # Total budget — DECIMAL(15,2) = exact decimal, float nahi
    budget_total: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)

    # Project kab shuru hua
    start_date: Mapped[date] = mapped_column(Date, nullable=False)

    # Status: active / completed / on_hold
    status: Mapped[str] = mapped_column(String(50), default="active")

    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )

    # --- Relationships ---
    # Ek project ke multiple transactions (income/expense)
    transactions = relationship("Transaction", back_populates="project")

    # Ek project mein multiple investors ne invest kiya (via investments table)
    investments = relationship("Investment", back_populates="project")

    # Ek project ke multiple distributions (profit sharing)
    distributions = relationship("Distribution", back_populates="project")

    # Ek project ke multiple budget categories
    budget_items = relationship("BudgetItem", back_populates="project")