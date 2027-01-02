#!/usr/bin/env python3
"""Home card sentence-link underline tests (issue #1580).

Plain links inside sentence paragraphs in cards on the home page are
underlined in assets/css/site.css, while classed buttons and whole-card
links, standalone .ways-card and .posture-links lines, and card paragraph
links on other pages keep no underline. Run with `make test-scripts-site`.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE_CSS = ROOT / "assets" / "css" / "site.css"
HOME_SELECTOR = (
    "main.home-signal p a:not([class])"
    ":not(:where(.ways-card *)):not(:where(.posture-links *)):not(.major-says a)"
)


def _find_rule_blocks(css: str) -> list[tuple[list[str], str]]:
    cleaned = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    blocks = []
    for m in re.finditer(r"([^{}@]+)\{([^{}]*)\}", cleaned):
        selectors = [s.strip() for s in m.group(1).split(",") if s.strip()]
        blocks.append((selectors, m.group(2)))
    return blocks


class HomeCardLinksTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.blocks = _find_rule_blocks(SITE_CSS.read_text(encoding="utf-8"))

    def _body_for(self, selector: str) -> str:
        matched = [body for sels, body in self.blocks if selector in sels]
        self.assertTrue(matched, f"Selector {selector!r} not found in site.css")
        return "\n".join(matched)

    def test_home_sentence_links_in_cards_are_underlined(self):
        body = self._body_for(HOME_SELECTOR)
        self.assertRegex(body, r"text-decoration\s*:\s*underline\s*;")
        hover = self._body_for(f"{HOME_SELECTOR}:hover")
        self.assertRegex(hover, r"text-decoration-thickness\s*:\s*2px\s*;")

    def test_card_paragraph_links_elsewhere_stay_excluded(self):
        self._body_for(
            'main p a:not([class]):not(:where([class*="card"] *)):not(.major-says a)'
        )


if __name__ == "__main__":
    unittest.main()
