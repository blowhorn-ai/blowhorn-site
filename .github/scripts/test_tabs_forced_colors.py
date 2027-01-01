#!/usr/bin/env python3
"""The selected tab stays marked when forced colors are active (issue #1564).

A source check of assets/css/site.css. Run with `make test-scripts`.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

SITE_CSS = Path(__file__).resolve().parents[2] / "assets" / "css" / "site.css"


class TabsForcedColorsTest(unittest.TestCase):
    def test_selected_tab_uses_system_highlight_colors(self):
        rule = re.search(
            r"@media \(forced-colors: active\) \{\s*"
            r"\.tabs-tab\.is-on,[^{]*\{([^}]*)\}",
            SITE_CSS.read_text(encoding="utf-8"),
        )
        self.assertIsNotNone(rule, "no forced-colors rule for the selected tab")
        for declaration in (
            "forced-color-adjust: none;",
            "background: Highlight;",
            "color: HighlightText;",
        ):
            self.assertIn(declaration, rule.group(1))


if __name__ == "__main__":
    unittest.main()
