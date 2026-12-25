# app/models/__init__.py
"""
Saare models yahan se export hote hain.
Alembic autogenerate `Base.metadata` use karta hai — isliye
har model ka yahan import hona MANDATORY hai.
"""

from app.models.investor import Investor
from app.models.project import Project
from app.models.investment import Investment
from app.models.transaction import Transaction
from app.models.distribution import Distribution
from app.models.budget_item import BudgetItem
from app.models.ai_analysis import AIAnalysis
from app.models.audit_log import AuditLog

__all__ = [
    "Investor",
    "Project",
    "Investment",
    "Transaction",
    "Distribution",
    "BudgetItem",
    "AIAnalysis",
    "AuditLog",
]