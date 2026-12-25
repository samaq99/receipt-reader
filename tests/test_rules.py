from decimal import Decimal

from app.services.rules import is_human_approval_required


def test_amount_at_limit_needs_no_approval():
    assert is_human_approval_required(Decimal("5000")) is False


def test_amount_just_above_limit_needs_approval():
    assert is_human_approval_required(Decimal("5000.01")) is True
