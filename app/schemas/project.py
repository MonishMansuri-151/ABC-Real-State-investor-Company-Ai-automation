# app/schemas/project.py
"""Project schemas."""

from datetime import date, datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict


class ProjectCreate(BaseModel):
    name: str
    description: str | None = None
    budget_total: Decimal
    start_date: date
    status: str = "active"


class ProjectResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None
    budget_total: Decimal
    start_date: date
    status: str
    created_at: datetime