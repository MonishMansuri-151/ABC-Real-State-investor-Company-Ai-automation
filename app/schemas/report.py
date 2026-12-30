# app/schemas/report.py
"""Report schemas."""

from decimal import Decimal
from pydantic import BaseModel


class SummaryResponse(BaseModel):
    total_investors: int
    total_projects: int
    total_investment: Decimal
    total_revenue: Decimal
    total_expenses: Decimal
    total_profit: Decimal
    total_cash_balance: Decimal


class InvestorReportResponse(BaseModel):
    investor_id: int
    name: str
    total_investment: Decimal
    ownership: dict[int, Decimal]
    distributions: list[dict]


class ChartResponse(BaseModel):
    charts: list[dict]  # [{"name": "investment_pie", "path": "reports/..."}]
    
# app/schemas/report.py
"""Report schemas."""

from decimal import Decimal
from pydantic import BaseModel


class SummaryResponse(BaseModel):
    total_investors: int
    total_projects: int
    total_investment: Decimal
    total_revenue: Decimal
    total_expenses: Decimal
    total_profit: Decimal
    total_cash_balance: Decimal


class InvestorReportResponse(BaseModel):
    investor_id: int
    name: str
    email: str
    total_investment: float
    ownership: dict[str, float]
    generated_at: str


class ChartResponse(BaseModel):
    charts: list[dict[str, str]]