# app/services/financial/distribution.py
"""
Profit distribution calculator.
Proportional distribution — ownership % ke hisaab se profit share.

Example (interview ka classic):
    Profit = $100,000
    A (20%) = $20,000
    B (30%) = $30,000
    C (50%) = $50,000
"""

from decimal import Decimal, ROUND_HALF_UP
from typing import Any


def calculate_distribution(
    profit: Decimal,
    ownership: dict[int, Decimal],
) -> list[dict[str, Any]]:
    """
    Profit ko investors mein baanto — ownership % ke hisaab se.

    Input:
        profit: Decimal — total profit (e.g., Decimal("100000"))
        ownership: {investor_id: pct} — ownership.py se aaya

    Output: list of dicts
        [
            {"investor_id": 1, "ownership_pct": Decimal("20.00"), "share_amount": Decimal("20000.00")},
            {"investor_id": 2, "ownership_pct": Decimal("30.00"), "share_amount": Decimal("30000.00")},
            {"investor_id": 3, "ownership_pct": Decimal("50.00"), "share_amount": Decimal("50000.00")},
        ]

    Formula: share = profit × (ownership_pct / 100)
    """
    profit = Decimal(str(profit))
    distributions = []

    for investor_id, pct in ownership.items():
        # share = profit × pct / 100
        share = profit * (pct / Decimal("100"))
        share = share.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

        distributions.append({
            "investor_id": investor_id,
            "ownership_pct": pct,
            "share_amount": share,
        })

    return distributions