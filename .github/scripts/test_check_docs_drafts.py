#!/usr/bin/env python3
"""Tests for check_docs_drafts.py.

Intent: fail when a docs page's draft flag differs between the site's copy and
the product's, as the docs sync recorded it.

Run with `make test-scripts` (CI runs it too).
"""

import unittest

import check_docs_drafts


class CheckDocsDraftsTest(unittest.TestCase):
    def test_matching_flags_pass(self):
        drafts = ["how-to/set-up/add-a-profile.md", "reference/releases.md"]
        self.assertEqual(check_docs_drafts.drift(drafts, list(reversed(drafts))), [])

    def test_a_page_hidden_only_on_the_site_fails(self):
        # The case the request names: the site marked invite-your-team a draft, the product did not.
        self.assertEqual(
            check_docs_drafts.drift(["how-to/set-up/invite-your-team.md"], []),
            ["content/en/docs/how-to/set-up/invite-your-team.md: a draft here, published in the product"])

    def test_a_page_published_only_on_the_site_fails(self):
        self.assertEqual(
            check_docs_drafts.drift([], ["how-to/set-up/add-a-profile.md"]),
            ["content/en/docs/how-to/set-up/add-a-profile.md: published (or missing) here, a draft in the product"])


if __name__ == "__main__":
    unittest.main()
