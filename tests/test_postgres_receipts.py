from datetime import date
from decimal import Decimal

import psycopg
import pytest

from app.repositories.postgres_receipts import PostgresReceiptRepository
from app.schemas import Receipt
from app.services.receipts import store_receipt


def read_test_db_url() -> str:
    with open(".env", encoding="utf-8-sig") as file:
        env = dict(line.strip().split("=", 1) for line in file if "=" in line)
    return (
        f"postgresql://{env['POSTGRES_USER']}:{env['POSTGRES_PASSWORD']}"
        "@localhost:5432/receipts_test"
    )


@pytest.fixture
def db_url() -> str:
    url = read_test_db_url()
    with psycopg.connect(url) as conn:
        conn.execute("TRUNCATE receipts RESTART IDENTITY")
    return url


def test_receipt_is_written_to_the_table(db_url):
    receipt = Receipt(expense_category="fuel", receipt_date=date.today(), amount="5000.01", shop_name="PSO")

    receipt_id = store_receipt(PostgresReceiptRepository(db_url), receipt)

    with psycopg.connect(db_url) as conn:
        row = conn.execute(
            "SELECT amount, shop_name, status FROM receipts WHERE id = %s", (receipt_id,)
        ).fetchone()
    assert row == (Decimal("5000.01"), "PSO", "waiting")


def test_database_refuses_a_negative_amount(db_url):
    with pytest.raises(psycopg.errors.CheckViolation):
        with psycopg.connect(db_url) as conn:
            conn.execute(
                "INSERT INTO receipts (expense_category, receipt_date, amount, shop_name, status) "
                "VALUES ('fuel', CURRENT_DATE, -500, 'PSO', 'saved')"
            )
