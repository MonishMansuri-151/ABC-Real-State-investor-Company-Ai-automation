# app/services/financial/cashflow.py
"""
Cash flow tracker.
Money in − Money out = Balance.
Monthly breakdown ke saath.

IMPORTANT: Cash flow ≠ Profit.
- Profit = accounting concept (revenue - expenses)
- Cash flow = actual paisa movement
Example: $100k profit book mein, par $300k construction mein laga — cash negative.
"""

from decimal import Decimal
from collections import defaultdict
from typing import Any


def calculate_cashflow(transactions: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """
    Monthly cash flow calculate karo.

    Input: transactions list — har item mein date, type, amount
    Example:
        [
            {"date": "2024-01-20", "type": "expense", "amount": Decimal("5000")},
            {"date": "2024-01-25", "type": "income", "amount": Decimal("12000")},
        ]

    Output: monthly list
        [
            {
                "month": "2024-01",
                "money_in": Decimal("12000.00"),
                "money_out": Decimal("5000.00"),
                "balance": Decimal("7000.00"),
            }
        ]
    """
    # Month-wise aggregation — defaultdict se
    monthly = defaultdict(lambda: {"in": Decimal("0"), "out": Decimal("0")})

    for tx in transactions:
        # Date string "2024-01-20" → month "2024-01"
        month = str(tx["date"])[:7]
        amount = Decimal(str(tx["amount"]))

        if tx["type"] == "income":
            monthly[month]["in"] += amount
        elif tx["type"] == "expense":
            monthly[month]["out"] += amount

    # Sorted months — chronological order
    result = []
    for month in sorted(monthly.keys()):
        money_in = monthly[month]["in"]
        money_out = monthly[month]["out"]
        balance = money_in - money_out

        result.append({
            "month": month,
            "money_in": money_in.quantize(Decimal("0.01")),
            "money_out": money_out.quantize(Decimal("0.01")),
            "balance": balance.quantize(Decimal("0.01")),
        })

    return result