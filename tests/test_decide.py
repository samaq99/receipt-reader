from datetime import date

import pytest

from app.repositories.receipts import ReceiptRepository
from app.schemas import Receipt
from app.services.receipts import (
    ReceiptNotFoundError,
    ReceiptNotWaitingError,
    decide_receipt,
    store_receipt,
)


def add_receipt(repo, amount: str) -> int:
    receipt = Receipt(expense_category="fuel", receipt_date=date.today(), amount=amount, shop_name="PSO")
    return store_receipt(repo, receipt)


@pytest.mark.parametrize("decision", ["approved", "rejected"])
def test_waiting_receipt_can_be_decided(decision):
    repo = ReceiptRepository()
    receipt_id = add_receipt(repo, "6000")

    decide_receipt(repo, receipt_id, decision)

    assert repo.get_receipt(receipt_id)["status"] == decision
    assert repo.list_waiting() == []


def test_rejected_receipt_cannot_be_approved_later():
    repo = ReceiptRepository()
    receipt_id = add_receipt(repo, "6000")
    decide_receipt(repo, receipt_id, "rejected")

    with pytest.raises(ReceiptNotWaitingError):
        decide_receipt(repo, receipt_id, "approved")

    assert repo.get_receipt(receipt_id)["status"] == "rejected"


def test_saved_receipt_cannot_be_decided():
    repo = ReceiptRepository()
    receipt_id = add_receipt(repo, "100")

    with pytest.raises(ReceiptNotWaitingError):
        decide_receipt(repo, receipt_id, "approved")


def test_unknown_receipt_is_an_error():
    with pytest.raises(ReceiptNotFoundError):
        decide_receipt(ReceiptRepository(), 99, "approved")


def test_second_decision_changes_nothing():
    repo = ReceiptRepository()
    receipt_id = add_receipt(repo, "6000")

    assert repo.update_status(receipt_id, "approved") is True
    assert repo.update_status(receipt_id, "rejected") is False
    assert repo.get_receipt(receipt_id)["status"] == "approved"
