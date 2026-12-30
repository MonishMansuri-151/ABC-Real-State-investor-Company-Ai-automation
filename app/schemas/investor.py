# app/schemas/investor.py
"""Investor schemas."""

from datetime import datetime
from pydantic import BaseModel, EmailStr, ConfigDict


class InvestorCreate(BaseModel):
    """POST /investors — request body."""
    name: str
    email: EmailStr  # Pydantic email validation


class InvestorResponse(BaseModel):
    """Investor response."""
    model_config = ConfigDict(from_attributes=True)  # ORM object se convert

    id: int
    name: str
    email: str
    created_at: datetime