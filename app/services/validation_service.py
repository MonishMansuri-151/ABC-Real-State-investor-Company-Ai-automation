# app/services/validation_service.py
"""
Validation service.
Google Sheets se aaye raw dicts ko Pydantic se validate karta hai.
Invalid rows reject — error message ke saath.
"""

import logging
from datetime import date
from decimal import Decimal, InvalidOperation
from typing import Any

from pydantic import BaseModel, Field, ValidationError, field_validator

logger = logging.getLogger(__name__)


# ============================================
# Sheet row schemas — validation ke liye
# ============================================

class InvestorRow(BaseModel):
    """Investors tab ka ek row."""
    name: str = Field(..., min_length=1)
    email: str = Field(..., min_length=3)  # basic check — EmailStr Phase 05 mein hai


class ProjectRow(BaseModel):
    """Projects tab ka ek row."""
    name: str = Field(..., min_length=1)
    description: str | None = None
    budget_total: Decimal = Field(..., gt=0)
    start_date: date

    @field_validator("budget_total", mode="before")
    @classmethod
    def parse_decimal(cls, v):
        """Sheet se string aata hai — Decimal mein convert karo."""
        try:
            return Decimal(str(v).replace(",", "").strip())
        except (InvalidOperation, ValueError):
            raise ValueError(f"Invalid budget_total: {v}")


class TransactionRow(BaseModel):
    """Transactions tab ka ek row."""
    project_name: str = Field(..., min_length=1)
    type: str = Field(..., pattern="^(income|expense)$")
    category: str = Field(..., min_length=1)
    amount: Decimal = Field(..., gt=0)
    date: date
    description: str | None = None

    @field_validator("amount", mode="before")
    @classmethod
    def parse_amount(cls, v):
        """Sheet se string aata hai — Decimal mein convert karo."""
        try:
            return Decimal(str(v).replace(",", "").strip())
        except (InvalidOperation, ValueError):
            raise ValueError(f"Invalid amount: {v}")


class BudgetRow(BaseModel):
    """Budgets tab ka ek row."""
    project_name: str = Field(..., min_length=1)
    category: str = Field(..., min_length=1)
    budgeted_amount: Decimal = Field(..., gt=0)

    @field_validator("budgeted_amount", mode="before")
    @classmethod
    def parse_amount(cls, v):
        try:
            return Decimal(str(v).replace(",", "").strip())
        except (InvalidOperation, ValueError):
            raise ValueError(f"Invalid budgeted_amount: {v}")


# ============================================
# Validation functions
# ============================================

def validate_rows(
    rows: list[dict[str, Any]],
    schema: type[BaseModel],
) -> tuple[list[BaseModel], list[str]]:
    """
    Raw rows ko schema se validate karo.

    Returns: (valid_models, error_messages)
    """
    valid = []
    errors = []

    for i, row in enumerate(rows):
        try:
            model = schema(**row)
            valid.append(model)
        except ValidationError as e:
            # Error message concise banao
            for err in e.errors():
                field = ".".join(str(x) for x in err["loc"])
                errors.append(f"Row {i + 1}: {field} — {err['msg']}")
            logger.warning("Validation failed for row %d: %s", i + 1, e.errors())

    return valid, errors