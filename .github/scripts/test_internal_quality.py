"""The quality dashboard builds from recorded runs, and says so when there is nothing."""

import gzip
import json
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

import internal_quality

sys.path.insert(0, str(Path(__file__).resolve().parent / "product-ci"))
import collect  # noqa: E402


def pack(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(gzip.compress(json.dumps(value).encode()))


class DashboardTest(unittest.TestCase):
    def build(self, runs, now=datetime(2026, 12, 3, tzinfo=timezone.utc)):
        tmp = Path(tempfile.mkdtemp())
        results, product = tmp / "results", tmp / "product"
        (product / "schemas/data").mkdir(parents=True)
        (product / "schemas/data/platform-capabilities.json").write_text(json.dumps({"features": {"families": [
            {"features": [{"id": "sign-in", "name": "Sign in", "source": ["engine/rust/core/src/auth.rs"]}]}]}}))
        (product / "schemas/data/activities.json").write_text(json.dumps({"post": {"label": "Post"}}))
        for number, run in enumerate(runs):
            pack(results / "runs" / f"{number}.json.gz", run)
        pack(results / "catalog.json.gz", {"suites": {}, "about": {
            "core::auth::tests::signs_in": ["engine/rust/core/src/auth.rs", "A good password signs in."]}})
        internal_quality.build(results, product, tmp / "out", tmp / "assets/test-map.json", now)
        return tmp

    def run_doc(self, at, outcome):
        return {"schema": 1, "at": at, "platform": "windows", "commit": "a" * 40, "result": "passed", "url": "",
                "counts": {"passed": 1}, "cases": [["core", "auth::tests::signs_in", outcome]]}

    def test_a_case_drills_down_with_what_it_tests_and_its_history(self):
        tmp = self.build([self.run_doc("2026-12-01T00:00:00Z", "fail"), self.run_doc("2026-12-02T00:00:00Z", "pass")])
        page = (tmp / "out/targets/core/index.md").read_text("utf-8")
        self.assertIn("A good password signs in.", page)
        self.assertIn("❌✅", page)
        self.assertEqual(json.loads((tmp / "assets/test-map.json").read_text())["sign-in"]["cases"], 1)

    def test_an_old_run_is_flagged_stale_and_a_fresh_one_is_not(self):
        runs = [self.run_doc("2026-12-02T00:00:00Z", "pass")]
        self.assertNotIn("Stale", (self.build(runs) / "out/_index.md").read_text("utf-8"))
        later = self.build(runs, datetime(2026, 12, 9, tzinfo=timezone.utc))
        self.assertIn("Stale: no newer run than 48 hours for Windows engine", (later / "out/_index.md").read_text("utf-8"))

    def test_the_collector_redeploys_at_the_age_the_page_flags(self):
        self.assertEqual(collect.STALE_HOURS, internal_quality.STALE_HOURS)
        tmp = self.build([])
        pack(tmp / "results/runs/2026-12/a.json.gz", self.run_doc("2026-12-02T00:00:00Z", "pass"))
        self.assertEqual(collect.stale(tmp / "results", datetime(2026, 12, 3, tzinfo=timezone.utc)), [])
        self.assertEqual(collect.stale(tmp / "results", datetime(2026, 12, 9, tzinfo=timezone.utc)), ["windows cargo-test"])

    def test_a_desktop_run_does_not_replace_the_engine_run(self):
        desktop = {**self.run_doc("2026-12-02T12:00:00Z", "pass"), "suite": "desktop-tests", "counts": {"passed": 7},
                   "cases": []}
        page = (self.build([self.run_doc("2026-12-02T00:00:00Z", "pass"), desktop]) / "out/_index.md").read_text("utf-8")
        self.assertIn("**Latest recorded run** |", page)
        self.assertIn("Desktop app tests", page)
        self.assertLess(page.index("1 passed"), page.index("7 passed"))

    def test_a_branch_gate_run_shows_but_never_fails_the_dashboard(self):
        branch = {**self.run_doc("2026-12-02T00:00:00Z", "fail"), "platform": "macos", "suite": "gate", "on_master": False}
        tmp = self.build([branch])
        overview = (tmp / "out/_index.md").read_text("utf-8")
        self.assertIn("Failing now (0)", overview)
        self.assertIn("on a branch", overview)
        self.assertIn("Branch runs only", overview)
        self.assertIn("❌", (tmp / "out/targets/core/index.md").read_text("utf-8"))
        pack(tmp / "results/runs/2026-12/x-macos-gate-a.json.gz", branch)
        self.assertEqual(collect.stale(tmp / "results", datetime(2026, 12, 9, tzinfo=timezone.utc)), [])

    def test_no_recorded_run_is_said_not_failed(self):
        tmp = self.build([])
        self.assertIn("No run recorded", (tmp / "out/_index.md").read_text("utf-8"))


if __name__ == "__main__":
    unittest.main()
