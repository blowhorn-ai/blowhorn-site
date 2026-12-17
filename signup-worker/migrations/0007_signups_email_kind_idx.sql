-- getSignup and updateSignup filter on `topic IS ?`, which neither partial unique
-- index from 0001 can serve, so they scanned the table. This index serves both.
CREATE INDEX IF NOT EXISTS idx_signups_email_kind ON signups (email, kind);
