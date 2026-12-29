#!/usr/bin/env python3
"""check_platform_deck.py: runs the real check in headless Chrome against small
home pages: a deck whose logos stay beside their names, and decks that break
each rule, two of them the ways the home page did in issue #1350 (a logo that
slides to the other side, and a second logo there).

The tests that open a page need Google Chrome or Chromium. CI's runner has it;
without it they fail under CI and are skipped, with the reason, elsewhere. Run
with `make test-scripts`.
"""

from __future__ import annotations

import contextlib
import io
import os
import tempfile
import unittest
from pathlib import Path

import check_platform_deck as deck
from check_docs_layout import find_chrome

try:
    find_chrome()
    NO_CHROME = ""
except FileNotFoundError as err:
    NO_CHROME = str(err)

# Three cards in a 300px stage: the front card and one on each side.
PAGE = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>deck</title><style>
body { margin: 0; }
[data-plat-deck-stage] { position: relative; width: 300px; height: 100px; margin: auto; }
[data-plat-deck-card] { position: absolute; left: 100px; width: 100px; height: 100px; transition: transform 0.5s linear; }
[data-o="1"] { transform: translateX(100px); }
[data-o="-1"] { transform: translateX(-100px); }
.plat-deck-face { position: relative; height: 100%%; }
.logo-tile { position: absolute; top: 0; left: 4px; width: 20px; height: 20px; transition: transform 0.5s linear, opacity 0.2s linear; }
.end { left: auto; right: 4px; display: none; }
.plat-deck-name { position: absolute; top: 0; left: 28px; margin: 0; font: 12px sans-serif; }
%s
</style></head><body><div data-plat-deck>
<div data-plat-deck-stage>%s</div>
<button data-plat-deck-prev>prev</button><button data-plat-deck-next>next</button>
</div><script>
const cards = [...document.querySelectorAll("[data-plat-deck-card]")];
let focus = 0;
const go = (by) => {
  focus = (focus + by + 3) %% 3;
  cards.forEach((c, i) => { c.dataset.o = ((i - focus + 4) %% 3) - 1; });
};
document.querySelector("[data-plat-deck-next]").onclick = () => go(1);
document.querySelector("[data-plat-deck-prev]").onclick = () => go(-1);
</script></body></html>
"""
CARDS = "".join(
    f'<div data-plat-deck-card data-plat="{name}" data-o="{o}"><div class="plat-deck-face">'
    '<span class="logo-tile"></span><h3 class="plat-deck-name">Name</h3><span class="logo-tile end"></span></div></div>'
    for name, o in (("one", 0), ("two", 1), ("three", -1))
)


def run_check(html: str | None) -> tuple[int, str]:
    with tempfile.TemporaryDirectory() as tmp:
        if html is not None:
            (Path(tmp) / "index.html").write_text(html, encoding="utf-8")
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = deck.main([tmp])
    return code, out.getvalue()


class NoBuildTest(unittest.TestCase):
    def test_a_missing_build_cannot_pass(self):
        code, out = run_check(None)
        self.assertEqual(code, 2, out)
        self.assertIn("build the site first", out)


@unittest.skipIf(NO_CHROME and not os.environ.get("CI"), NO_CHROME)
class PlatformDeckTest(unittest.TestCase):
    def broken(self, css: str, message: str) -> None:
        code, out = run_check(PAGE % (css, CARDS))
        self.assertEqual(code, 1, out)
        self.assertIn(message, out)

    def test_logos_that_stay_beside_their_names_pass(self):
        code, out = run_check(PAGE % ("", CARDS))
        self.assertEqual(code, 0, out)

    def test_a_logo_that_changes_sides_fails(self):
        self.broken(
            '[data-o="1"] .logo-tile { transform: translateX(72px); }',
            "logo is not left of its name",
        )

    def test_a_logo_outside_its_card_fails(self):
        self.broken('[data-o="-1"] .logo-tile { transform: translateX(-12px); }', "logo leaves its card")

    def test_a_card_with_two_logos_or_none_fails(self):
        self.broken('[data-o="1"] .end { display: block; }', "card shows 2 logos")
        self.broken('[data-o="1"] .logo-tile { opacity: 0; }', "card shows 0 logos")

    def test_a_card_outside_the_stage_fails(self):
        self.broken('[data-o="1"] { transform: translateX(120px); }', "card at rest reaches outside the stage")

    def test_a_page_the_check_cannot_measure_is_an_error(self):
        code, out = run_check("<!DOCTYPE html><title>none</title>")
        self.assertEqual(code, 2, out)
        self.assertIn("has no platform deck", out)
        code, out = run_check(PAGE % ("* { transition: none !important; }", CARDS))
        self.assertEqual(code, 2, out)
        self.assertIn("started no transition", out)


if __name__ == "__main__":
    unittest.main()
