from datetime import date

from app.repositories.receipts import ReceiptRepository
from app.schemas import Receipt
from app.services.receipts import store_receipt


def make_receipt(amount: str) -> Receipt:
    return Receipt(expense_category="fuel", receipt_date=date.today(), amount=amount, shop_name="PSO")


def test_small_receipt_is_saved():
    repo = ReceiptRepository()

    receipt_id = store_receipt(repo, make_receipt("100"))

    assert repo.receipts[receipt_id]["status"] == "saved"


def test_large_receipt_waits_for_a_human():
    repo = ReceiptRepository()

    receipt_id = store_receipt(repo, make_receipt("5000.01"))

    assert repo.receipts[receipt_id]["status"] == "waiting"
