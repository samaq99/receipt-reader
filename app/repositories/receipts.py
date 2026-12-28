class ReceiptRepository:
    def __init__(self):
        self.receipts = {}

    def save_receipt(self, receipt, status) ->int:
        receipt_id = len(self.receipts) +1
        self.receipts[receipt_id] = {"receipt": receipt, "status": status}
        return receipt_id

    def get_receipt(self, receipt_id: int) -> dict | None:
        stored = self.receipts.get(receipt_id)
        if stored is None:
            return None
        return {"id": receipt_id, **stored["receipt"].model_dump(), "status": stored["status"]}

    def list_waiting(self) -> list[dict]:
        return [
            self.get_receipt(receipt_id)
            for receipt_id, stored in self.receipts.items()
            if stored["status"] == "waiting"
        ]

    def update_status(self, receipt_id: int, status: str) -> bool:
        if self.receipts[receipt_id]["status"] != "waiting":
            return False
        self.receipts[receipt_id]["status"] = status
        return True

