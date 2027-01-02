#!/usr/bin/env python3
"""Prose list-link underline tests (issue #1581).

Plain links in list items in prose (the legal policies, the Trust Center
body and the Field Manual) share the paragraph-link underline treatment
in assets/css/site.css, while classed links and links inside cards keep
no underline. Navigation sits outside .prose and is not matched by the
selector. Run with `make test-scripts-site`.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE_CSS = ROOT / "assets" / "css" / "site.css"
PROSE_SELECTOR = '.prose li a:not([class]):not(:where([class*="card"] *)):not(.major-says a)'


def _find_rule_blocks(css: str) -> list[tuple[list[str], str]]:
    cleaned = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    blocks = []
    for m in re.finditer(r"([^{}@]+)\{([^{}]*)\}", cleaned):
        selectors = [s.strip() for s in m.group(1).split(",") if s.strip()]
        blocks.append((selectors, m.group(2)))
    return blocks


class ProseListLinksTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.blocks = _find_rule_blocks(SITE_CSS.read_text(encoding="utf-8"))

    def _body_for(self, selector: str) -> str:
        matched = [body for sels, body in self.blocks if selector in sels]
        self.assertTrue(matched, f"Selector {selector!r} not found in site.css")
        return "\n".join(matched)

    def test_prose_list_links_are_underlined(self):
        body = self._body_for(PROSE_SELECTOR)
        self.assertRegex(body, r"text-decoration\s*:\s*underline\s*;")
        hover = self._body_for(f"{PROSE_SELECTOR}:hover")
        self.assertRegex(hover, r"text-decoration-thickness\s*:\s*2px\s*;")

    def test_paragraph_links_outside_cards_stay_underlined(self):
        self._body_for(
            'main p a:not([class]):not(:where([class*="card"] *)):not(.major-says a)'
        )


if __name__ == "__main__":
    unittest.main()
