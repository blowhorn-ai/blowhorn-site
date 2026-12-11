#!/usr/bin/env python3
"""Tests that the internal-site targets accept a blowhorn checkout whose path has a space.

make's abspath splits its argument on spaces, so BLOWHORN_DIR=".../Application
Support/blowhorn" once became two paths and check-blowhorn (the first step of
site-internal-build and site-internal) failed on a real clone. These run
check-blowhorn against a fake clone under a folder with a space.

Run with `make test-scripts` (CI runs it too).
"""

import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
# The folder check-blowhorn looks for in a blowhorn clone.
MARKER = Path("marketing", "strategy", "hugo", "strategy")


def check_blowhorn(blowhorn_dir):
    return subprocess.run(["make", "--no-print-directory", "-s", "check-blowhorn", f"BLOWHORN_DIR={blowhorn_dir}"],
                          cwd=ROOT, capture_output=True, text=True, timeout=60)


class BlowhornDirWithSpace(unittest.TestCase):
    def test_absolute_path_with_a_space_finds_the_clone(self):
        with tempfile.TemporaryDirectory() as tmp:
            clone = Path(tmp, "Application Support", "blowhorn")
            (clone / MARKER).mkdir(parents=True)
            result = check_blowhorn(clone)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_missing_clone_names_the_whole_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            clone = Path(tmp, "Application Support", "blowhorn")
            result = check_blowhorn(clone)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(f"({clone})", result.stdout)


if __name__ == "__main__":
    unittest.main()
