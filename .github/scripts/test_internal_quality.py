"""The quality dashboard builds from recorded runs, and says so when there is nothing."""

import gzip
import json
import tempfile
import unittest
from pathlib import Path

import internal_quality


def pack(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(gzip.compress(json.dumps(value).encode()))


class DashboardTest(unittest.TestCase):
    def build(self, runs):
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
        internal_quality.build(results, product, tmp / "out", tmp / "assets/test-map.json")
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

    def test_no_recorded_run_is_said_not_failed(self):
        tmp = self.build([])
        self.assertIn("No run recorded", (tmp / "out/_index.md").read_text("utf-8"))


if __name__ == "__main__":
    unittest.main()
