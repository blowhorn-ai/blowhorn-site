#!/usr/bin/env python3
"""Fail if a logo on the home page's platform deck strays while the deck moves.

The deck (layouts/_partials/home/platform-deck.html) moves and scales its
cards on every step. This check opens the built home page in headless Chrome
at each viewport, steps the deck forward and back through its real buttons,
freezes the transitions at SAMPLES points and reads the geometry the browser
computed. It fails when, at any point (issue #1350):

- a logo that shows reaches outside its own card;
- a logo moves across its card by more than its own width: a card shows its
  logo at one edge or the other, and cross-fades between the two, so a logo
  never travels over the platform's name;

or when, once a step has settled, a card in view shows no logo or two, or,
from FAN_BREAKPOINT up, a card in view reaches outside the stage.

Chrome is found and run as check_docs_layout.py does it, but with motion on:
under reduced motion the deck is a static grid.

Usage: check_platform_deck.py [BUILD_DIR]

Exit status: 0 when the deck holds, 1 when it breaks a rule, 2 when the check
cannot run (no build, no Chrome, no deck, or a step that starts no transition).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from check_docs_layout import PROGRESS_PATH, RESULT_PATH, find_chrome, measure

HOME = "/index.html"
# Phones, both sides of the 820px breakpoint, an iPad Pro in portrait, laptops.
VIEWPORTS = ((320, 568), (390, 844), (819, 1180), (820, 1180), (1024, 1366), (1440, 900))
# From this width the deck is an overlapping fan that stops at the stage's
# edge (assets/css/home-signal.css, Platform deck).
FAN_BREAKPOINT = 820
# Points of each transition to measure, both ends included.
SAMPLES = 11

HARNESS = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>platform deck</title></head>
<body style="margin:0">
<script>
const VIEWPORTS = __VIEWPORTS__;
const SAMPLES = __SAMPLES__;
const post = (path, data) => fetch(path, { method: "POST", body: JSON.stringify(data) });
// Below this opacity nobody sees it; half a pixel is rounding.
const SEEN = 0.02;
const SLACK = 0.5;

function visibleLogos(win, card) {
  if (Number(win.getComputedStyle(card).opacity) < SEEN) return [];
  return [...card.querySelectorAll(".logo-tile")].filter((tile) => {
    const style = win.getComputedStyle(tile);
    return style.display !== "none" && Number(style.opacity) >= SEEN;
  });
}

function measureDeck(win, doc, width) {
  const deck = doc.querySelector("[data-plat-deck]");
  if (!deck) throw new Error("the home page has no platform deck");
  const stage = deck.querySelector("[data-plat-deck-stage]");
  const cards = [...deck.querySelectorAll("[data-plat-deck-card]")];
  const problems = new Set();
  // The first step is taken from the served position, the next ones wrap the
  // deck around both ends.
  for (const way of ["next", "next", "next", "prev", "prev", "prev", "prev"]) {
    deck.querySelector(`[data-plat-deck-${way}]`).click();
    const moves = deck.getAnimations({ subtree: true });
    if (!moves.length) throw new Error(`"${way}" started no transition at ${width}px`);
    moves.forEach((m) => m.pause());
    const end = Math.max(...moves.map((m) => m.effect.getComputedTiming().endTime));
    const spans = new Map();
    for (let i = 0; i < SAMPLES; i++) {
      moves.forEach((m) => { m.currentTime = (end * i) / (SAMPLES - 1); });
      for (const card of cards) {
        const name = card.dataset.plat;
        const face = card.querySelector(".plat-deck-face").getBoundingClientRect();
        for (const tile of visibleLogos(win, card)) {
          const box = tile.getBoundingClientRect();
          const out = Math.max(face.left - box.left, box.right - face.right, face.top - box.top, box.bottom - face.bottom);
          if (out > SLACK) problems.add(`the ${name} logo leaves its card on "${way}"`);
          // Its place in the card's own pixels, so the card's scale is not
          // counted as movement.
          const at = ((box.left - face.left) / face.width) * card.offsetWidth;
          const span = spans.get(tile) || { name, low: at, high: at, size: tile.offsetWidth };
          span.low = Math.min(span.low, at);
          span.high = Math.max(span.high, at);
          spans.set(tile, span);
        }
      }
    }
    for (const { name, low, high, size } of spans.values()) {
      if (high - low > size) problems.add(`the ${name} logo travels ${Math.round(high - low)}px across its card on "${way}"`);
    }
    moves.forEach((m) => m.finish());
    const edge = stage.getBoundingClientRect();
    for (const card of cards) {
      if (Number(win.getComputedStyle(card).opacity) < SEEN) continue;
      const shown = visibleLogos(win, card).length;
      if (shown !== 1) problems.add(`the ${card.dataset.plat} card at rest shows ${shown} logos`);
      const box = card.getBoundingClientRect();
      if (width >= __FAN__ && Math.max(edge.left - box.left, box.right - edge.right) > SLACK) {
        problems.add(`the ${card.dataset.plat} card at rest reaches outside the stage`);
      }
    }
  }
  return [...problems];
}

(async () => {
  try {
    const results = [];
    for (const [width, height] of VIEWPORTS) {
      await post("__PROGRESS__", { path: "__HOME__", width, step: results.length + 1, total: VIEWPORTS.length });
      const f = document.createElement("iframe");
      f.style.cssText = `display:block;border:0;width:${width}px;height:${height}px`;
      const loaded = new Promise((resolve) => { f.onload = resolve; });
      f.src = "__HOME__";
      document.body.appendChild(f);
      await loaded;
      await f.contentDocument.fonts.ready;
      results.push({ width, problems: measureDeck(f.contentWindow, f.contentDocument, width) });
      f.remove();
    }
    await post("__RESULT__", { results });
  } catch (err) {
    await post("__RESULT__", { error: String((err && err.message) || err) });
  }
})();
</script>
</body></html>
"""


def harness_html() -> bytes:
    return (
        HARNESS.replace("__VIEWPORTS__", json.dumps([list(v) for v in VIEWPORTS]))
        .replace("__SAMPLES__", str(SAMPLES))
        .replace("__FAN__", str(FAN_BREAKPOINT))
        .replace("__HOME__", HOME)
        .replace("__RESULT__", RESULT_PATH)
        .replace("__PROGRESS__", PROGRESS_PATH)
        .encode("utf-8")
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("build_dir", nargs="?", default="public")
    args = parser.parse_args(argv)
    build_dir = Path(args.build_dir).resolve()
    try:
        if not (build_dir / HOME.lstrip("/")).is_file():
            raise FileNotFoundError(f"{build_dir}{HOME} does not exist: build the site first")
        results = measure(build_dir, [HOME], find_chrome(), harness=harness_html(), reduced_motion=False)
    except (FileNotFoundError, RuntimeError) as err:
        print(f"check-platform-deck: {err}", file=sys.stderr)
        return 2
    problems = [f"{r['width']}px: {p}" for r in results for p in r["problems"]]
    if problems:
        print("\n".join(problems), file=sys.stderr)
        print(f"check-platform-deck: {len(problems)} problem(s) on the home page's platform deck", file=sys.stderr)
        return 1
    print(f"check-platform-deck: every logo stays in place on its card at {', '.join(str(w) for w, _ in VIEWPORTS)}px")
    return 0


if __name__ == "__main__":
    sys.exit(main())
