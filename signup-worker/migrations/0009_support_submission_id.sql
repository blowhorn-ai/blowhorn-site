-- A browser/API submission ID survives retries of the original request.
-- Existing support messages and legacy clients have no submission ID.
ALTER TABLE support_messages ADD COLUMN submission_id TEXT;
CREATE UNIQUE INDEX IF NOT EXISTS idx_support_messages_submission_id
  ON support_messages (submission_id) WHERE submission_id IS NOT NULL;
