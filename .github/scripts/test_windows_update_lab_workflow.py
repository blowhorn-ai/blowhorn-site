#!/usr/bin/env python3
"""Pins the rules windows-product-ci.yml's update lab must keep (issue 5340): dispatch only, on a free GitHub-hosted
Windows runner, no signing secret or environment in reach (the installers are signed by a throwaway certificate the
build script makes and deletes), build output withheld, and only app screenshots kept, for 3 days. The cargo test
stays the default suite."""

import contextlib
import io
import os
import shlex
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "build-dmg"))
sys.path.insert(0, str(HERE / "build-windows"))
import timed_run  # noqa: E402
from command_utils import resolve_bash  # noqa: E402
import update_lab_build  # noqa: E402

WORKFLOW = Path(__file__).resolve().parents[1] / "workflows" / "windows-product-ci.yml"


def leaves(node):
    if isinstance(node, dict):
        for value in node.values():
            yield from leaves(value)
    elif isinstance(node, list):
        for value in node:
            yield from leaves(value)
    else:
        yield str(node)


def argv_after(script, marker):
    tokens = shlex.split(script.replace("\\\n", " "))
    return tokens[next(i for i, token in enumerate(tokens) if token.endswith(marker)) + 1 :]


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
        self.assertEqual(suite["options"], ["cargo-test", "chrome-start-unit", "update-lab"])
        self.assertEqual(self.doc["jobs"]["windows"]["if"],
                         "${{ (inputs.suite || 'cargo-test') == 'cargo-test' || inputs.suite == 'chrome-start-unit' }}")
        self.assertEqual(self.lab["if"], "${{ inputs.suite == 'update-lab' }}")

    def test_it_runs_on_the_free_windows_runner_with_no_signing_secret(self):
        self.assertEqual(self.lab["runs-on"], "windows-latest")
        self.assertNotIn("environment", self.lab)
        values = list(leaves(self.lab))
        for forbidden in ("WINDOWS_PREVIEW", "CSC_LINK", "CSC_KEY_PASSWORD"):
            self.assertFalse([v for v in values if forbidden in v], forbidden)
        self.assertEqual(sum(v.count("secrets.") for v in values), 1)
        checkout = next(step for step in self.lab["steps"] if step.get("uses") == "./.github/actions/checkout-product")
        self.assertEqual(checkout["with"]["token"], "${{ secrets.DMG_SOURCE_TOKEN }}")

    def expand(self, argv):
        return [part.replace("$RUNNER_TEMP", os.environ["RUNNER_TEMP"]) for part in argv]

    def test_build_step_hands_its_log_dir_under_the_runner_temp(self):
        build = self.steps["Build three installers, signed by a throwaway certificate (output withheld)"]
        seen = []
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(
            os.environ, {"RUNNER_TEMP": tmp, "GITHUB_OUTPUT": str(Path(tmp, "github-output"))}
        ), mock.patch.object(
            update_lab_build.sys, "platform", "win32"
        ), mock.patch.object(update_lab_build, "build", lambda *args: seen.append(args) or ["1.0.0", "1.0.1", "1.0.2"]):
            argv = self.expand(argv_after(build["run"], "update_lab_build.py"))
            self.assertEqual(update_lab_build.main(argv), 0)
            self.assertEqual(len(seen), 1)
            logs = seen[0][2]
            self.assertEqual(logs, Path(tmp, "update-lab", "logs").resolve())
            # The lab step reads the three versions from this output line.
            self.assertEqual(Path(tmp, "github-output").read_text(), "versions=1.0.0 1.0.1 1.0.2\n")

    def test_install_step_keeps_the_child_output_in_a_private_log(self):
        install = self.steps["Install the desktop package"]
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(os.environ, {"RUNNER_TEMP": tmp}):
            argv = self.expand(argv_after(install["run"], "timed_run.py"))
            sep = argv.index("--")
            argv = argv[:sep] + ["--", sys.executable, "-c", "print('CHILD-SECRET-LINE')"]
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(timed_run.main(argv), 0)
            self.assertNotIn("CHILD-SECRET-LINE", out.getvalue())
            self.assertIn("CHILD-SECRET-LINE", Path(tmp, "update-lab", "install.log").read_text())

    def lab_argv(self, pass_in_flight):
        """The update_lab.py argv the lab step's script builds, run through bash with a stand-in python function."""
        step = self.steps["Update in place, then roll back"]
        flag = step["env"]["PASS_IN_FLIGHT"]
        # The expression the workflow passes: true only when the dispatch input is true.
        self.assertEqual(flag, "${{ inputs.pass_in_flight && 'true' || 'false' }}")
        with tempfile.TemporaryDirectory() as tmp:
            record = Path(tmp, "argv")
            # A shell function shadows python on every platform; Git Bash on Windows reads forward-slash paths.
            stand_in = 'python() { printf "%s\\n" "$@" > "$ARGV_RECORD"; }\n'
            env = dict(os.environ, ARGV_RECORD=record.as_posix(), RUNNER_TEMP=Path(tmp).as_posix(),
                       VERSIONS="1.0.0 1.0.1 1.0.2", PASS_IN_FLIGHT="true" if pass_in_flight else "false")
            # resolve_bash: on Windows a bare "bash" is the WSL launcher, which has no distribution on the runner.
            # stdin /dev/null: with a socket as stdin bash reads the system bashrc (test_build_dmg.py).
            subprocess.run([resolve_bash(), "-c", stand_in + step["run"]], env=env, stdin=subprocess.DEVNULL, check=True, timeout=60)
            return record.read_text().split()

    # The mid-pass case (WIN-G3): the dispatch input reaches the lab as --pass-in-flight, and only when set.
    def test_the_pass_in_flight_input_reaches_the_lab_only_when_set(self):
        inputs = (self.doc.get(True) or self.doc.get("on"))["workflow_dispatch"]["inputs"]
        self.assertEqual(inputs["pass_in_flight"]["type"], "boolean")
        self.assertIs(inputs["pass_in_flight"]["default"], False)
        self.assertIn("--pass-in-flight", self.lab_argv(True))
        self.assertNotIn("--pass-in-flight", self.lab_argv(False))
        self.assertIn("pass_in_flight", self.doc["concurrency"]["group"])

    def test_only_the_app_screenshots_are_kept_for_three_days(self):
        uploads = [step for step in self.lab["steps"] if str(step.get("uses", "")).startswith("actions/upload-artifact")]
        self.assertEqual(len(uploads), 1)
        self.assertEqual(uploads[0]["with"]["path"], "${{ runner.temp }}/shots/*.png")
        self.assertEqual(uploads[0]["with"]["retention-days"], 3)


if __name__ == "__main__":
    unittest.main()
