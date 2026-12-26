from datetime import date, timedelta

import pytest
from pydantic import ValidationError

from app.schemas import Receipt


def make_receipt(**changes):
    data = {
        "expense_category": "fuel",
        "receipt_date": date.today(),
        "amount": "100",
        "shop_name": "Ali Store",
    }
    data.update(changes)
    return Receipt(**data)


def test_good_receipt_is_accepted():
    assert make_receipt().shop_name == "Ali Store"


@pytest.mark.parametrize(
    "changes",
    [
        {"is_approved": True},
        {"expense_category": "banana"},
        {"receipt_date": date.today() + timedelta(days=1)},
        {"amount": "-500"},
        {"shop_name": "   "},
    ],
)
def test_bad_receipt_is_rejected(changes):
    with pytest.raises(ValidationError):
        make_receipt(**changes)
