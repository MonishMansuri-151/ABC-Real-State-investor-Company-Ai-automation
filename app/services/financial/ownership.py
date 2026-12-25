# app/services/financial/ownership.py
"""
Ownership percentage calculator.
Pure function — no DB, no AI. Input: investments, output: percentages.
"""

from decimal import Decimal, ROUND_HALF_UP
from typing import Any


def calculate_ownership(investments: list[dict[str, Any]]) -> dict[int, Decimal]:
    """
    Investor-wise ownership % calculate karo.

    Input: investments list — har item mein investor_id aur amount
    Example:
        [
            {"investor_id": 1, "amount": Decimal("100000")},
            {"investor_id": 2, "amount": Decimal("150000")},
            {"investor_id": 3, "amount": Decimal("250000")},
        ]

    Output: {investor_id: ownership_pct}
    Example:
        {1: Decimal("20.00"), 2: Decimal("30.00"), 3: Decimal("50.00")}

    Formula: (investor_amount / total_amount) × 100
    """
    if not investments:
        return {}

    # Total investment — sab amounts ka sum
    total = sum(Decimal(str(inv["amount"])) for inv in investments)

    if total == 0:
        return {}

    ownership = {}
    for inv in investments:
        investor_id = inv["investor_id"]
        amount = Decimal(str(inv["amount"]))
        # Percentage = amount / total × 100
        pct = (amount / total) * Decimal("100")
        # 2 decimal places tak round karo — ROUND_HALF_UP (standard financial rounding)
        ownership[investor_id] = pct.quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )

    return ownership