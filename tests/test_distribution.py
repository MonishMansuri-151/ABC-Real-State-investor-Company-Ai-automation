# tests/test_distribution.py
"""
Distribution tests.
INTERVIEW KA CLASSIC: Profit $100k → A=$20k, B=$30k, C=$50k.
"""

from decimal import Decimal

from app.services.financial.distribution import calculate_distribution


def test_classic_interview_case():
    """Profit $100k, ownership 20/30/50 → shares 20k/30k/50k."""
    profit = Decimal("100000")
    ownership = {
        1: Decimal("20.00"),
        2: Decimal("30.00"),
        3: Decimal("50.00"),
    }
    result = calculate_distribution(profit, ownership)

    # Result list ko investor_id se map karo
    by_investor = {d["investor_id"]: d for d in result}

    assert by_investor[1]["share_amount"] == Decimal("20000.00")
    assert by_investor[2]["share_amount"] == Decimal("30000.00")
    assert by_investor[3]["share_amount"] == Decimal("50000.00")


def test_zero_profit():
    """Profit 0 → sab shares 0."""
    profit = Decimal("0")
    ownership = {1: Decimal("50.00"), 2: Decimal("50.00")}
    result = calculate_distribution(profit, ownership)
    for d in result:
        assert d["share_amount"] == Decimal("0.00")


def test_negative_profit():
    """Loss → negative shares."""
    profit = Decimal("-10000")
    ownership = {1: Decimal("50.00"), 2: Decimal("50.00")}
    result = calculate_distribution(profit, ownership)
    for d in result:
        assert d["share_amount"] == Decimal("-5000.00")