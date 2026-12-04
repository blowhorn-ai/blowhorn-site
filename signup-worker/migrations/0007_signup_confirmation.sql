-- Double opt-in. Rows stored before it existed count as confirmed.
ALTER TABLE signups ADD COLUMN confirmed_at TEXT;
ALTER TABLE signups ADD COLUMN confirmation_sent_at TEXT;
UPDATE signups SET confirmed_at = created_at;
