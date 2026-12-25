# app/services/financial/profit.py
"""
Profit/Loss calculator.
Revenue − Expenses = Profit.
"""

from decimal import Decimal
from typing import Any


def calculate_profit(transactions: list[dict[str, Any]]) -> dict[str, Decimal]:
    """
    Revenue, expenses, aur profit calculate karo.

    Input: transactions list — har item mein type ("income"/"expense") aur amount
    Example:
        [
            {"type": "income", "amount": Decimal("150000")},
            {"type": "expense", "amount": Decimal("50000")},
        ]

    Output:
        {
            "total_revenue": Decimal("150000.00"),
            "total_expenses": Decimal("50000.00"),
            "profit": Decimal("100000.00"),
        }
    """
    total_revenue = Decimal("0")
    total_expenses = Decimal("0")

    for tx in transactions:
        amount = Decimal(str(tx["amount"]))
        if tx["type"] == "income":
            total_revenue += amount
        elif tx["type"] == "expense":
            total_expenses += amount
        # Agar type invalid hai toh ignore — validation Phase 06 mein

    profit = total_revenue - total_expenses

    return {
        "total_revenue": total_revenue.quantize(Decimal("0.01")),
        "total_expenses": total_expenses.quantize(Decimal("0.01")),
        "profit": profit.quantize(Decimal("0.01")),
    }