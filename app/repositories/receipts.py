class ReceiptRepository:
    def __init__(self):
        self.receipts = {}

    def save_receipt(self, receipt, status) ->int:
        receipt_id = len(self.receipts) +1
        self.receipts[receipt_id] = {"receipt": receipt, "status": status}
        return receipt_id

