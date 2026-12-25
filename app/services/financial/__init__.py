# app/services/financial/__init__.py
"""
Financial Engine — pure Python calculations.
NO AI, NO DB. Sirf functions.
"""

from app.services.financial.ownership import calculate_ownership
from app.services.financial.profit import calculate_profit
from app.services.financial.distribution import calculate_distribution
from app.services.financial.cashflow import calculate_cashflow
from app.services.financial.budget_variance import calculate_variance

__all__ = [
    "calculate_ownership",
    "calculate_profit",
    "calculate_distribution",
    "calculate_cashflow",
    "calculate_variance",
]