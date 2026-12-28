from typing import Literal

from fastapi import APIRouter, Depends, HTTPException

from app.dependencies import get_receipts_repo
from app.schemas import Receipt, ReceiptOut
from app.services.receipts import (
    ReceiptNotFoundError,
    ReceiptNotWaitingError,
    decide_receipt,
    store_receipt,
)

router = APIRouter(prefix="/receipts", tags=["receipts"])


@router.post("", status_code=201)
def create_receipt(body: Receipt, repo=Depends(get_receipts_repo)) -> dict:
    return {"id": store_receipt(repo, body)}


@router.get("/waiting")
def list_waiting_receipts(repo=Depends(get_receipts_repo)) -> list[ReceiptOut]:
    return repo.list_waiting()


def _decide(repo, receipt_id: int, decision: Literal["approved", "rejected"]) -> dict:
    try:
        decide_receipt(repo, receipt_id, decision)
    except ReceiptNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e)) from e
    except ReceiptNotWaitingError as e:
        raise HTTPException(status_code=409, detail=str(e)) from e
    return {"id": receipt_id, "status": decision}


@router.post("/{receipt_id}/approve")
def approve_receipt(receipt_id: int, repo=Depends(get_receipts_repo)) -> dict:
    return _decide(repo, receipt_id, "approved")


@router.post("/{receipt_id}/reject")
def reject_receipt(receipt_id: int, repo=Depends(get_receipts_repo)) -> dict:
    return _decide(repo, receipt_id, "rejected")
