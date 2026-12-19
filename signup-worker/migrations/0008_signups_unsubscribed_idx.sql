-- The cron only considers unsubscribed rows. Keep active signups out of this index.
CREATE INDEX IF NOT EXISTS signups_unsubscribed_prune
  ON signups (unsubscribed_at) WHERE unsubscribed_at IS NOT NULL;
