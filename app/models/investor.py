# app/models/investor.py
"""
Investor table.
Company mein paisa lagane wale log.
"""

from datetime import datetime
from sqlalchemy import String, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Investor(Base):
    __tablename__ = "investors"

    # Primary key — auto-increment integer
    id: Mapped[int] = mapped_column(primary_key=True)

    # Investor ka naam — mandatory
    name: Mapped[str] = mapped_column(String(150), nullable=False)

    # Email — unique (ek email se ek hi investor)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)

    # Kab banaya gaya — database khud timestamp daalega (server_default)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )

    # --- Relationships ---
    # Ek investor ke multiple investments ho sakte hain
    # back_populates="investor" → Investment model mein `investor` attribute se match
    investments = relationship("Investment", back_populates="investor")

    # Ek investor ko multiple distributions mil sakte hain
    distributions = relationship("Distribution", back_populates="investor")