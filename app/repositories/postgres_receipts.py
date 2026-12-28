import psycopg
from psycopg.rows import dict_row

SELECT_RECEIPT = "SELECT id, expense_category, receipt_date, amount, shop_name, status FROM receipts"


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

    def get_receipt(self, receipt_id: int) -> dict | None:
        with psycopg.connect(self.db_url, row_factory=dict_row) as conn:
            return conn.execute(f"{SELECT_RECEIPT} WHERE id = %s", (receipt_id,)).fetchone()

    def list_waiting(self) -> list[dict]:
        with psycopg.connect(self.db_url, row_factory=dict_row) as conn:
            return conn.execute(f"{SELECT_RECEIPT} WHERE status = 'waiting' ORDER BY id").fetchall()

    def update_status(self, receipt_id: int, status: str) -> bool:
        with psycopg.connect(self.db_url) as conn:
            cursor = conn.execute(
                "UPDATE receipts SET status = %s WHERE id = %s AND status = 'waiting'",
                (status, receipt_id),
            )
        return cursor.rowcount == 1
