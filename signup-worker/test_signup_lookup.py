"""Offline SQLite plan and uniqueness regression for the signup lookup."""
import sqlite3
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOOKUP = "SELECT * FROM signups WHERE email = ?1 AND kind = ?2 AND topic IS ?3"


class SignupLookupTest(unittest.TestCase):
    def test_index_keeps_both_topic_shapes_and_constraints(self):
        self.assertIn(LOOKUP, (ROOT / "src/worker.js").read_text())
        with sqlite3.connect(":memory:") as db:
            for name in ("0001_init.sql", "0007_signups_email_kind_idx.sql"):
                db.executescript((ROOT / "migrations" / name).read_text())
            insert = "INSERT INTO signups (email,kind,topic,token,created_at) VALUES (?,?,?,?,?)"
            for kind, topic in (("newsletter", None), ("waitlist", "preview")):
                keys = ("sample@example.invalid", kind, topic)
                bindings = dict(zip(("1", "2", "3"), keys))
                db.execute(insert, (*keys, kind, "2026-01-01"))
                self.assertEqual(len(db.execute(LOOKUP, bindings).fetchall()), 1)
                plan = db.execute("EXPLAIN QUERY PLAN " + LOOKUP, bindings).fetchall()
                self.assertTrue(any("SEARCH signups" in row[3] and "signups_email_kind_lookup" in row[3] for row in plan), plan)
                with self.assertRaises(sqlite3.IntegrityError):
                    db.execute(insert, (*keys, kind + "-duplicate", "2026-01-01"))


    def test_prune_uses_a_partial_index_and_keeps_active_and_recent_rows(self):
        query = "DELETE FROM signups WHERE unsubscribed_at IS NOT NULL AND unsubscribed_at <= ?1"
        self.assertIn(query, (ROOT / "src/worker.js").read_text())
        with sqlite3.connect(":memory:") as db:
            for migration in sorted((ROOT / "migrations").glob("*.sql")):
                db.executescript(migration.read_text())
            insert = "INSERT INTO signups (email,kind,token,created_at,unsubscribed_at) VALUES (?,?,?,?,?)"
            rows = {"active": None, "expired": "2026-01-01", "cutoff": "2026-02-01", "recent": "2026-02-02"}
            db.executemany(insert, [(f"{token}@example.invalid", "newsletter", token, "2025-01-01", at)
                                    for token, at in rows.items()])
            cutoff = {"1": "2026-02-01"}
            plan = db.execute("EXPLAIN QUERY PLAN " + query, cutoff).fetchall()
            self.assertTrue(any("SEARCH signups" in row[3] and "signups_unsubscribed_prune" in row[3]
                                for row in plan), plan)
            self.assertEqual(db.execute(query, cutoff).rowcount, 2)
            self.assertEqual(db.execute("SELECT token FROM signups ORDER BY token").fetchall(),
                             [("active",), ("recent",)])


if __name__ == "__main__":
    unittest.main()
