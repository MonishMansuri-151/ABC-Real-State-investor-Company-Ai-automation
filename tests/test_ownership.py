# tests/test_ownership.py
"""
Ownership calculation tests.
Interview ka classic: A=100k, B=150k, C=250k → 20%, 30%, 50%.
"""

from decimal import Decimal
import pytest

from app.services.financial.ownership import calculate_ownership


def test_standard_three_investors():
    """Classic example — A=100k, B=150k, C=250k."""
    investments = [
        {"investor_id": 1, "amount": Decimal("100000")},
        {"investor_id": 2, "amount": Decimal("150000")},
        {"investor_id": 3, "amount": Decimal("250000")},
    ]
    result = calculate_ownership(investments)

    assert result[1] == Decimal("20.00")
    assert result[2] == Decimal("30.00")
    assert result[3] == Decimal("50.00")


def test_empty_list():
    """No investments → empty dict."""
    assert calculate_ownership([]) == {}


def test_zero_total():
    """Total = 0 → empty dict (division by zero se bachao)."""
    investments = [{"investor_id": 1, "amount": Decimal("0")}]
    assert calculate_ownership(investments) == {}


def test_single_investor():
    """Ek investor → 100%."""
    investments = [{"investor_id": 1, "amount": Decimal("50000")}]
    result = calculate_ownership(investments)
    assert result[1] == Decimal("100.00")


def test_rounding_half_up():
    """Rounding — ROUND_HALF_UP check."""
    # 1/3 = 33.333... → 33.33
    investments = [
        {"investor_id": 1, "amount": Decimal("1")},
        {"investor_id": 2, "amount": Decimal("2")},
    ]
    result = calculate_ownership(investments)
    assert result[1] == Decimal("33.33")
    assert result[2] == Decimal("66.67")