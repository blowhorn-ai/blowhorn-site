#!/usr/bin/env python3
"""Tests for check_product_links.py: hold small built sites to a list of product links.

Intent: a site change that unpublishes, moves or deletes a page the product
links, or renames a linked heading, fails unless the old address still leads to
a published page.

Run with `make test-scripts` (CI runs it too).
"""

import tempfile
import unittest
from pathlib import Path

import check_product_links
from test_published_docs import alias, build, page

PROFILES = {"url": "/docs/reference/profiles/", "from": ["feature profiles docs[0]"]}
EXPORT = {"url": "/docs/how-to/measure/analytics/#export-a-chart", "from": ["feature analytics docs[0]"]}
PRICING = {"url": "/pricing", "from": ["desktop/src/shared/docs-links.ts PRICING_URL"]}

SITE = {
    "pricing/index.html": page('<main id="main"></main>'),
    "docs/reference/profiles/index.html": page('<main id="main"></main>'),
    "docs/how-to/measure/analytics/index.html": page('<h2 id="export-a-chart">Export a chart</h2>'),
}


class CheckProductLinksTest(unittest.TestCase):
    def check(self, files, links, known_broken=None, drafts=()):
        with tempfile.TemporaryDirectory() as tmp:
            return check_product_links.check(build(tmp, files), links, known_broken or {}, set(drafts))

    def test_published_pages_and_anchors_pass(self):
        self.assertEqual(self.check(SITE, [PROFILES, EXPORT, PRICING]), ([], []))

    def test_a_deleted_page_fails_and_names_what_links_it(self):
        files = {k: v for k, v in SITE.items() if "profiles" not in k}
        failures, _ = self.check(files, [PROFILES, EXPORT])
        self.assertEqual(failures, ["/docs/reference/profiles/: is not published (linked by feature profiles docs[0])"])

    def test_an_unpublished_page_is_named_as_a_draft(self):
        files = {k: v for k, v in SITE.items() if "profiles" not in k}
        failures, _ = self.check(files, [PROFILES], drafts=["reference/profiles.md"])
        self.assertEqual(failures, [
            "/docs/reference/profiles/: is not published: content/en/docs/reference/profiles.md is a draft "
            "(linked by feature profiles docs[0])"])

    def test_a_moved_page_passes_once_the_old_path_is_an_alias(self):
        moved = {k: v for k, v in SITE.items() if "profiles" not in k}
        moved["docs/reference/profile-fields/index.html"] = page('<main id="main"></main>')
        failures, _ = self.check(moved, [PROFILES])
        self.assertEqual(len(failures), 1)
        moved["docs/reference/profiles/index.html"] = alias("https://blowhorn.ai/docs/reference/profile-fields/")
        self.assertEqual(self.check(moved, [PROFILES]), ([], []))

    def test_an_alias_to_an_unpublished_page_fails(self):
        files = dict(SITE)
        files["docs/reference/profiles/index.html"] = alias("https://blowhorn.ai/docs/how-to/set-up/add-a-profile/")
        failures, _ = self.check(files, [PROFILES])
        self.assertEqual(failures, [
            "/docs/reference/profiles/: redirects to /docs/how-to/set-up/add-a-profile/, which is not published "
            "(linked by feature profiles docs[0])"])

    def test_a_renamed_heading_fails(self):
        files = dict(SITE)
        files["docs/how-to/measure/analytics/index.html"] = page('<h2 id="download-a-chart">Download a chart</h2>')
        failures, _ = self.check(files, [EXPORT])
        self.assertEqual(failures, [
            "/docs/how-to/measure/analytics/#export-a-chart: /docs/how-to/measure/analytics/ has no #export-a-chart "
            "(linked by feature analytics docs[0])"])

    def test_a_known_broken_address_is_a_note_not_a_failure(self):
        files = {k: v for k, v in SITE.items() if "profiles" not in k}
        failures, notes = self.check(files, [PROFILES], {"/docs/reference/profiles/": "a draft in the product"})
        self.assertEqual(failures, [])
        self.assertEqual(notes, ["/docs/reference/profiles/: is not published (known: a draft in the product)"])

    def test_a_known_broken_address_that_works_again_is_reported_as_removable(self):
        failures, notes = self.check(SITE, [PROFILES], {"/docs/reference/profiles/": "a draft in the product"})
        self.assertEqual(failures, [])
        self.assertEqual(notes, [
            "/docs/reference/profiles/: works again; remove its entry from data/known_broken_links.json "
            "so it stays working"])

    def test_a_known_broken_address_the_product_dropped_is_a_note(self):
        failures, notes = self.check(SITE, [EXPORT], {"/docs/reference/profiles/": "a draft in the product"})
        self.assertEqual(failures, [])
        self.assertEqual(len(notes), 1)
        self.assertIn("no longer links it", notes[0])


if __name__ == "__main__":
    unittest.main()
