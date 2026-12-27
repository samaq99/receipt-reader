import psycopg


class PostgresReceiptRepository:
    def __init__(self, db_url: str):
        self.db_url = db_url

    def save_receipt(self, receipt, status) -> int:
        with psycopg.connect(self.db_url) as conn:
            row = conn.execute(
                "INSERT INTO receipts (expense_category, receipt_date, amount, shop_name, status) "
                "VALUES (%s, %s, %s, %s, %s) RETURNING id",
                (
                    receipt.expense_category,
                    receipt.receipt_date,
                    receipt.amount,
                    receipt.shop_name,
                    status,
                ),
            ).fetchone()
        return row[0]
