# tests/test_budget_variance.py
"""Budget vs actual variance tests."""

from decimal import Decimal

from app.services.financial.budget_variance import calculate_variance


def test_variance_calculation():
    """Budget 50k, actual 55k → +10% variance."""
    budget_items = [{"category": "Labour", "budgeted_amount": Decimal("50000")}]
    transactions = [
        {"category": "Labour", "type": "expense", "amount": Decimal("55000")}
    ]
    result = calculate_variance(budget_items, transactions)

    assert result[0]["variance"] == Decimal("5000.00")
    assert result[0]["variance_pct"] == Decimal("10.00")


def test_zero_budget():
    """Budget 0 → variance_pct 0.00 (division by zero se bachao)."""
    budget_items = [{"category": "Misc", "budgeted_amount": Decimal("0")}]
    transactions = [
        {"category": "Misc", "type": "expense", "amount": Decimal("1000")}
    ]
    result = calculate_variance(budget_items, transactions)
    assert result[0]["variance_pct"] == Decimal("0.00")