from typing import Literal

from app.services.rules import is_human_approval_required


class ReceiptNotFoundError(Exception):
    pass


class ReceiptNotWaitingError(Exception):
    pass


def store_receipt(repo, receipt)->int:
    if is_human_approval_required(receipt.amount):
        status = "waiting"
    else:
        status="saved"
    return repo.save_receipt(receipt, status)


def decide_receipt(repo, receipt_id: int, decision: Literal["approved", "rejected"]) -> None:
    receipt = repo.get_receipt(receipt_id)
    if receipt is None:
        raise ReceiptNotFoundError(f"Receipt {receipt_id} does not exist")
    if receipt["status"] != "waiting":
        raise ReceiptNotWaitingError(f"Receipt {receipt_id} is not waiting for approval")
    if not repo.update_status(receipt_id, decision):
        raise ReceiptNotWaitingError(f"Receipt {receipt_id} was just decided by someone else")
