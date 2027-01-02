#!/usr/bin/env python3
"""Tests for published_docs.py and the page reading in product_docs.py.

Intent: the site publishes a list of every page it really publishes, with each
page's aliases and anchors, so the product can hold its links against it
(a draft page has a source file but is never in this list).

Run with `make test-scripts` (CI runs it too).
"""

import json
import tempfile
import unittest
from pathlib import Path

import product_docs
import published_docs


def page(body=""):
    return f'<!DOCTYPE html><html lang="en"><head><title>t</title></head><body>{body}</body></html>'


def alias(target):
    """What Hugo writes for an `aliases:` entry."""
    return (f'<!DOCTYPE html><html lang="en"><head><title>{target}</title>'
            f'<link rel="canonical" href="{target}"><meta name="robots" content="noindex">'
            f'<meta charset="utf-8"><meta http-equiv="refresh" content="0; url={target}"></head></html>')


def build(tmp, files):
    root = Path(tmp) / "public"
    for name, text in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return root


SITE = {
    "index.html": page('<nav id="site-nav"><a id="m-docsreferenceprofiles" href="/docs/">Docs</a></nav>'
                       '<main id="main"><h2 id="platforms">Platforms</h2></main><footer id="footer"></footer>'),
    "pricing/index.html": page('<main id="main"></main>'),
    "docs/reference/profiles/index.html": page('<main id="main"><h2 id="fields">Fields</h2><a name="legacy"></a></main>'),
    "docs/reference/profile/index.html": alias("https://blowhorn.ai/docs/reference/profiles/"),
    "docs/how-to/add-a-profile/index.html": alias("https://blowhorn.ai/docs/how-to/set-up/add-a-profile/"),
    "privacy.html": alias("https://blowhorn.ai/legal/privacy/"),
    "legal/privacy/index.html": page('<main id="main"></main>'),
    "404.html": page('<main id="main"></main>'),
}


class PublishedDocsTest(unittest.TestCase):
    def test_lists_each_published_page_with_its_anchors_and_aliases(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = published_docs.published(build(tmp, SITE))
        self.assertEqual(data, {
            "version": 1,
            "pages": {
                "/": {"aliases": [], "anchors": ["main", "platforms"]},
                "/docs/reference/profiles/": {
                    "aliases": ["/docs/reference/profile/"], "anchors": ["fields", "legacy", "main"]},
                "/legal/privacy/": {"aliases": ["/privacy.html"], "anchors": ["main"]},
                "/pricing/": {"aliases": [], "anchors": ["main"]},
            },
        })

    def test_a_page_without_a_main_lists_every_id(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = published_docs.published(build(tmp, {"plain/index.html": page('<h1 id="title">x</h1>')}))
        self.assertEqual(data["pages"]["/plain/"]["anchors"], ["title"])

    def test_an_alias_of_an_unpublished_page_is_not_listed(self):
        # /docs/how-to/add-a-profile/ redirects to a draft, which the build lacks:
        # the address that opened a 404 from the Profiles tooltip.
        with tempfile.TemporaryDirectory() as tmp:
            data = published_docs.published(build(tmp, SITE))
        listed = set(data["pages"]) | {a for entry in data["pages"].values() for a in entry["aliases"]}
        self.assertNotIn("/docs/how-to/add-a-profile/", listed)
        self.assertNotIn("/docs/how-to/set-up/add-a-profile/", listed)

    def test_writes_the_same_file_for_the_same_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = build(tmp, SITE)
            self.assertEqual(published_docs.main(["published_docs.py", str(root)]), 0)
            first = (root / "published-docs.json").read_text(encoding="utf-8")
            self.assertEqual(published_docs.main(["published_docs.py", str(root)]), 0)
            second = (root / "published-docs.json").read_text(encoding="utf-8")
        self.assertEqual(first, second)
        self.assertEqual(sorted(json.loads(first)["pages"]), ["/", "/docs/reference/profiles/", "/legal/privacy/", "/pricing/"])

    def test_a_build_with_no_pages_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = build(tmp, {"css/site.css": "body{}"})
            self.assertEqual(published_docs.main(["published_docs.py", str(root)]), 1)
            self.assertFalse((root / "published-docs.json").exists())


class ProductDocsTest(unittest.TestCase):
    def test_draft_flag_is_read_from_front_matter_only(self):
        self.assertTrue(product_docs.is_draft('---\ntitle: "Add a profile"\ndraft: true\n---\n\nBody.\n'))
        self.assertTrue(product_docs.is_draft('---\r\ntitle: x\r\ndraft: true\r\n---\r\n'))
        self.assertFalse(product_docs.is_draft('---\ntitle: "Profile reference"\ndraft: false\n---\n'))
        self.assertFalse(product_docs.is_draft('---\ntitle: x\n---\n\ndraft: true\n'))
        self.assertFalse(product_docs.is_draft("draft: true\n"))

    def test_site_path_keeps_the_anchor_and_drops_other_sites(self):
        self.assertEqual(product_docs.site_path("https://blowhorn.ai/docs/reference/profiles/#fields"),
                         "/docs/reference/profiles/#fields")
        self.assertEqual(product_docs.site_path("https://blowhorn.ai/pricing"), "/pricing")
        self.assertIsNone(product_docs.site_path("https://cloud.blowhorn.ai/login"))

    def test_an_alias_chain_longer_than_the_limit_is_broken(self):
        files = {f"a{i}/index.html": alias(f"https://blowhorn.ai/a{i + 1}/") for i in range(5)}
        files["a5/index.html"] = page()
        with tempfile.TemporaryDirectory() as tmp:
            final, _, reason = product_docs.resolve_built(build(tmp, files), "/a0/")
        self.assertIsNone(final)
        self.assertEqual(reason, "goes through more than 3 redirects")


if __name__ == "__main__":
    unittest.main()
