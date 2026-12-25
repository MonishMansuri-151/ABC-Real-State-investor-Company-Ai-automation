# tests/test_cashflow.py
"""Cash flow calculation tests."""

from decimal import Decimal

from app.services.financial.cashflow import calculate_cashflow


def test_monthly_cashflow():
    """Do months ka cash flow."""
    transactions = [
        {"date": "2024-01-20", "type": "expense", "amount": Decimal("5000")},
        {"date": "2024-01-25", "type": "income", "amount": Decimal("12000")},
        {"date": "2024-02-10", "type": "expense", "amount": Decimal("3000")},
    ]
    result = calculate_cashflow(transactions)

    assert len(result) == 2
    assert result[0]["month"] == "2024-01"
    assert result[0]["balance"] == Decimal("7000.00")
    assert result[1]["month"] == "2024-02"
    assert result[1]["balance"] == Decimal("-3000.00")


def test_empty():
    """No transactions → empty list."""
    assert calculate_cashflow([]) == []