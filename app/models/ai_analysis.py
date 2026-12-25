# app/models/ai_analysis.py
"""
AIAnalysis table.
AI ke generated results — anomaly explanations, insights, forecasts.
Har result "pending" status se start hota hai — human approval ke baad "approved".
"""

from datetime import datetime
from sqlalchemy import String, JSON, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class AIAnalysis(Base):
    __tablename__ = "ai_analyses"

    id: Mapped[int] = mapped_column(primary_key=True)

    # Type: "anomaly" / "insight" / "forecast"
    analysis_type: Mapped[str] = mapped_column(String(30), nullable=False)

    # Polymorphic reference: "transaction:42" ya "project:3"
    # FK nahi kyunki kabhi transaction, kabhi project ko point karta hai
    subject_ref: Mapped[str] = mapped_column(String(100), nullable=False)

    # AI ka structured output — JSON mein
    result_json: Mapped[dict] = mapped_column(JSON, nullable=False)

    # Kaunsa model use hua: "groq/llama3-8b" ya "openai/gpt-4o-mini"
    ai_model: Mapped[str] = mapped_column(String(50), nullable=True)

    # Status: "pending" / "approved" / "rejected"
    # AI output direct apply nahi hota — human approve karta hai
    status: Mapped[str] = mapped_column(String(20), default="pending")

    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )

    # NO relationships — standalone table