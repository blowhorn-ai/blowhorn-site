"""Run the browser-quality shortcode against a mixed, synthetic mount."""

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from pinned_hugo import hugo_binary, run_hugo

ROOT = Path(__file__).resolve().parents[2]
SHORTCODE = Path("layouts/_shortcodes/internal-browser-quality.html")
BROWSER_RUN = {
    "schema": 1,
    "suite": "browser-fixture",
    "chrome": {"version": "157.0"},
    "counts": {"passed": 7},
}
TELLS_RUN = {"tool": "tells-gate", "cells": {}, "at": "2099-01-03T05:00:00Z"}


@unittest.skipUnless(hugo_binary(), "Hugo required for shortcode render test")
class InternalBrowserQualityTest(unittest.TestCase):
    def render(self, records):
        with tempfile.TemporaryDirectory() as directory:
            site = Path(directory)
            (site / SHORTCODE).parent.mkdir(parents=True)
            shutil.copyfile(ROOT / SHORTCODE, site / SHORTCODE)
            (site / "hugo.toml").write_text('baseURL = "https://example.test/"\n')
            (site / "layouts/home.html").write_text("{{ .Content }}\n")
            (site / "content").mkdir()
            (site / "content/_index.md").write_text('---\ntitle: "Browser quality"\n---\n{{< internal-browser-quality "runs" >}}\n')
            assets = site / "assets/internal/browser-results/1.0.0"
            assets.mkdir(parents=True)
            for name, payload in records.items():
                (assets / name).write_text(json.dumps(payload))
            result = run_hugo(["--source", str(site)])
            html = site / "public/index.html"
            return result, html.read_text() if html.is_file() else ""

    def test_prints_browser_results_and_leaves_tells_out(self):
        result, html = self.render({"browser.json": BROWSER_RUN, "tells-new.json": TELLS_RUN})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("browser-fixture", html)
        self.assertIn("157.0", html)
        self.assertIn(">7<", html)
        self.assertNotIn("2099-01-03", html)

    def test_unrecognized_or_wrong_schema_records_still_fail(self):
        for name, payload in (
            ("tells-not-a-report.json", {"tool": "unknown"}),
            ("browser-missing-schema.json", {"tool": "tells-gate"}),
            ("browser-wrong-schema.json", {"schema": 2}),
        ):
            with self.subTest(name=name):
                result, _ = self.render({"browser.json": BROWSER_RUN, name: payload})
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("this shortcode reads schema 1", result.stderr)

    def test_only_tells_report_is_not_a_browser_quality_mount(self):
        result, _ = self.render({"tells-new.json": TELLS_RUN})
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("no browser run records", result.stderr)
