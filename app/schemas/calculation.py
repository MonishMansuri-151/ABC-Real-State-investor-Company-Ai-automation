# app/schemas/calculation.py
"""Calculation schemas — ownership, profit, distribution, cashflow, variance."""

from decimal import Decimal
from pydantic import BaseModel


class OwnershipResponse(BaseModel):
    project_id: int
    total_investment: Decimal
    ownership: dict[int, Decimal]  # investor_id → pct


class ProfitResponse(BaseModel):
    project_id: int
    total_revenue: Decimal
    total_expenses: Decimal
    profit: Decimal


class DistributionRequest(BaseModel):
    project_id: int
    period: str
    profit: Decimal


class DistributionResponse(BaseModel):
    investor_id: int
    ownership_pct: Decimal
    share_amount: Decimal


class CashflowResponse(BaseModel):
    project_id: int
    monthly: list[dict]


class VarianceResponse(BaseModel):
    project_id: int
    categories: list[dict]