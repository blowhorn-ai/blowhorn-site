#!/usr/bin/env python3
"""The selected platform view and action filter stay marked in forced colors (issue #1586).

A source check of assets/css/home-signal.css. Run with `make test-scripts`.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

HOME_SIGNAL_CSS = (
    Path(__file__).resolve().parents[2] / "assets" / "css" / "home-signal.css"
)


class PlatForcedColorsTest(unittest.TestCase):
    def test_selected_view_and_filter_use_system_highlight_colors(self):
        css = HOME_SIGNAL_CSS.read_text(encoding="utf-8")
        for selector in (
            r"\.plat-tab\.is-on,\s*\.plat-tab\[aria-selected=.true.\]",
            r"\.plat-action\.is-on,\s*\.plat-action\[aria-current=.true.\]",
        ):
            rule = re.search(
                r"@media \(forced-colors: active\) \{.*?"
                + selector
                + r"[^{]*\{([^}]*)\}",
                css,
                re.DOTALL,
            )
            self.assertIsNotNone(rule, f"no forced-colors rule for {selector}")
            for declaration in (
                "forced-color-adjust: none;",
                "background: Highlight;",
                "color: HighlightText;",
            ):
                self.assertIn(declaration, rule.group(1))


if __name__ == "__main__":
    unittest.main()
