CREATE TABLE IF NOT EXISTS receipts (
    id               SERIAL PRIMARY KEY,
    expense_category TEXT NOT NULL,
    receipt_date     DATE NOT NULL,
    amount           NUMERIC(12, 2) NOT NULL CHECK (amount > 0),
    shop_name        TEXT NOT NULL,
    status           TEXT NOT NULL CHECK (status IN ('waiting', 'saved'))
);
