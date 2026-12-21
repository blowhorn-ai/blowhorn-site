#!/usr/bin/env python3
"""A dead link in the action matrix or the docs all-actions table fails.

Intent (the task that moved the site onto the routes registry): make
check-action-matrix keeps only its dead-link check.
"""

import json
import shutil
import tempfile
import unittest
from pathlib import Path

import check_action_matrix as check

ROOT = Path(__file__).resolve().parents[2]
MATRIX = json.loads((ROOT / "data/integrations.json").read_text(encoding="utf-8"))["matrix"]
DOCS = "/docs/reference/platforms/linkedin/"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


class ActionMatrixLinkTest(unittest.TestCase):
    def setUp(self):
        self.build = Path(tempfile.mkdtemp())
        for view, marker in ((MATRIX["path"], "data-action-matrix"), (MATRIX["docsPath"], "data-action-table")):
            write(
                check.built_file(self.build, view),
                f'<main><div {marker}><a href="{DOCS}#action-post"><svg><circle/></svg>Post</a></div></main>',
            )
        write(check.built_file(self.build, DOCS), '<section id="action-post"></section>')

    def tearDown(self):
        shutil.rmtree(self.build)

    def test_live_links_pass(self):
        self.assertEqual(check.check_built(self.build), [])

    def test_missing_anchor_fails(self):
        write(check.built_file(self.build, DOCS), "<main></main>")
        found = check.check_built(self.build)
        self.assertEqual(len(found), 2, found)
        self.assertIn("has no id='action-post'", found[0])

    def test_missing_page_fails(self):
        check.built_file(self.build, DOCS).unlink()
        found = check.check_built(self.build)
        self.assertTrue(any("has no built page" in p for p in found), found)

    def test_link_outside_the_view_is_not_followed(self):
        page = check.built_file(self.build, MATRIX["path"])
        page.write_text(page.read_text(encoding="utf-8") + '<a href="/gone/">x</a>', encoding="utf-8")
        self.assertEqual(check.check_built(self.build), [])


if __name__ == "__main__":
    unittest.main()
