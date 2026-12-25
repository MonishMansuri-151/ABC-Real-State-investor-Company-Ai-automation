# app/services/financial/budget_variance.py
"""
Budget vs Actual variance calculator.
Category-wise: budgeted amount vs actual spent.
Variance % > 20% → anomaly flag (Phase 08 mein).
"""

from decimal import Decimal, ROUND_HALF_UP
from typing import Any


def calculate_variance(
    budget_items: list[dict[str, Any]],
    transactions: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """
    Category-wise budget vs actual variance.

    Input:
        budget_items: [{"category": "Labour", "budgeted_amount": Decimal("50000")}]
        transactions: [{"category": "Labour", "type": "expense", "amount": Decimal("55000")}]

    Output:
        [
            {
                "category": "Labour",
                "budgeted": Decimal("50000.00"),
                "actual": Decimal("55000.00"),
                "variance": Decimal("5000.00"),
                "variance_pct": Decimal("10.00"),  # +10% over budget
            }
        ]
    """
    # Actual expenses category-wise
    actual_by_category = {}
    for tx in transactions:
        if tx["type"] != "expense":
            continue
        cat = tx["category"]
        actual_by_category[cat] = actual_by_category.get(cat, Decimal("0")) + Decimal(
            str(tx["amount"])
        )

    result = []
    for item in budget_items:
        category = item["category"]
        budgeted = Decimal(str(item["budgeted_amount"]))
        actual = actual_by_category.get(category, Decimal("0"))
        variance = actual - budgeted

        # Variance % = (actual - budgeted) / budgeted × 100
        # Budgeted 0 ho toh division error — handle karo
        if budgeted != 0:
            variance_pct = (variance / budgeted) * Decimal("100")
            variance_pct = variance_pct.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        else:
            variance_pct = Decimal("0.00")

        result.append({
            "category": category,
            "budgeted": budgeted.quantize(Decimal("0.01")),
            "actual": actual.quantize(Decimal("0.01")),
            "variance": variance.quantize(Decimal("0.01")),
            "variance_pct": variance_pct,
        })

    return result