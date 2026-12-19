#!/usr/bin/env python3
"""Pins the rules windows-product-ci.yml's update lab must keep (issue 5340): dispatch only, on a free GitHub-hosted
Windows runner, no signing secret or environment in reach (the installers are signed by a throwaway certificate the
build script makes and deletes), build output withheld, and only app screenshots kept, for 3 days. The cargo test
stays the default suite."""

import unittest
from pathlib import Path

import yaml

WORKFLOW = Path(__file__).resolve().parents[1] / "workflows" / "windows-product-ci.yml"


class WindowsUpdateLabWorkflowTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = yaml.safe_load(WORKFLOW.read_text())
        cls.lab = cls.doc["jobs"]["update-lab"]
        cls.steps = {step.get("name"): step for step in cls.lab["steps"]}

    def test_only_a_manual_dispatch_starts_it_and_the_cargo_test_stays_the_default(self):
        triggers = self.doc.get(True) or self.doc.get("on")
        self.assertEqual(set(triggers), {"workflow_dispatch"})
        suite = triggers["workflow_dispatch"]["inputs"]["suite"]
        self.assertEqual(suite["default"], "cargo-test")
        self.assertEqual(suite["options"], ["cargo-test", "update-lab"])
        self.assertEqual(self.doc["jobs"]["windows"]["if"], "${{ (inputs.suite || 'cargo-test') == 'cargo-test' }}")
        self.assertEqual(self.lab["if"], "${{ inputs.suite == 'update-lab' }}")

    def test_it_runs_on_the_free_windows_runner_with_no_signing_secret(self):
        self.assertEqual(self.lab["runs-on"], "windows-latest")
        self.assertNotIn("environment", self.lab)
        text = str(self.lab)
        for forbidden in ("WINDOWS_PREVIEW", "CSC_LINK", "CSC_KEY_PASSWORD"):
            self.assertNotIn(forbidden, text)
        self.assertEqual(text.count("secrets."), 1)
        checkout = next(step for step in self.lab["steps"] if step.get("uses") == "./.github/actions/checkout-product")
        self.assertEqual(checkout["with"]["token"], "${{ secrets.DMG_SOURCE_TOKEN }}")

    def test_build_output_goes_to_private_logs(self):
        build = self.steps["Build three installers, signed by a throwaway certificate (output withheld)"]
        self.assertIn('--log-dir "$RUNNER_TEMP/update-lab/logs"', build["run"])
        self.assertIn('--log "$RUNNER_TEMP/update-lab/install.log"', self.steps["Install the desktop package"]["run"])

    def test_only_the_app_screenshots_are_kept_for_three_days(self):
        uploads = [step for step in self.lab["steps"] if str(step.get("uses", "")).startswith("actions/upload-artifact")]
        self.assertEqual(len(uploads), 1)
        self.assertEqual(uploads[0]["with"]["path"], "${{ runner.temp }}/shots/*.png")
        self.assertEqual(uploads[0]["with"]["retention-days"], 3)


if __name__ == "__main__":
    unittest.main()
