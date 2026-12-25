# tests/test_profit.py
"""Profit/Loss calculation tests."""

from decimal import Decimal

from app.services.financial.profit import calculate_profit


def test_profit_calculation():
    """Revenue 150k, expense 50k → profit 100k."""
    transactions = [
        {"type": "income", "amount": Decimal("150000")},
        {"type": "expense", "amount": Decimal("50000")},
    ]
    result = calculate_profit(transactions)

    assert result["total_revenue"] == Decimal("150000.00")
    assert result["total_expenses"] == Decimal("50000.00")
    assert result["profit"] == Decimal("100000.00")


def test_loss():
    """Expenses > revenue → negative profit."""
    transactions = [
        {"type": "income", "amount": Decimal("50000")},
        {"type": "expense", "amount": Decimal("80000")},
    ]
    result = calculate_profit(transactions)
    assert result["profit"] == Decimal("-30000.00")


def test_empty_transactions():
    """No transactions → all zeros."""
    result = calculate_profit([])
    assert result["profit"] == Decimal("0.00")