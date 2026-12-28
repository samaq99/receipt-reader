CREATE TABLE IF NOT EXISTS receipts (
    id               SERIAL PRIMARY KEY,
    expense_category TEXT NOT NULL,
    receipt_date     DATE NOT NULL,
    amount           NUMERIC(12, 2) NOT NULL CHECK (amount > 0),
    shop_name        TEXT NOT NULL,
    status           TEXT NOT NULL
);

-- Kept outside CREATE TABLE so an existing table also gets the new status words.
ALTER TABLE receipts DROP CONSTRAINT IF EXISTS receipts_status_check;
ALTER TABLE receipts ADD CONSTRAINT receipts_status_check
    CHECK (status IN ('waiting', 'saved', 'approved', 'rejected'));
