from app.config import Settings
from app.repositories.postgres_receipts import PostgresReceiptRepository


def get_receipts_repo() -> PostgresReceiptRepository:
    return PostgresReceiptRepository(Settings().database_url)
