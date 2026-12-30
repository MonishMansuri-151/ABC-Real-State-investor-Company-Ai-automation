# app/schemas/transaction.py
"""Transaction schemas."""

from datetime import date, datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field


class TransactionCreate(BaseModel):
    project_id: int
    type: str = Field(..., pattern="^(income|expense)$")  # sirf ye 2 allowed
    category: str
    amount: Decimal = Field(..., gt=0)  # amount > 0
    date: date
    description: str | None = None
    sheet_row_id: str


class TransactionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    project_id: int
    type: str
    category: str
    amount: Decimal
    date: date
    description: str | None
    sheet_row_id: str
    validated: bool
    created_at: datetime