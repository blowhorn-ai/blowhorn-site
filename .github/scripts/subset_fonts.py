#!/usr/bin/env python3
"""Subset the self-hosted brand fonts to the site's character ranges.

The shipped WOFF2 files in static/assets/brand/fonts/ carry only the ranges
below (ASCII, Latin-1 supplement, common punctuation/dashes/quotes, arrows,
check marks, and the keyboard symbols JetBrains Mono uses in docs), which
covers every character the built site renders in these families. Emoji and
dingbats outside the ranges stay on the system emoji/symbol fonts, exactly as
before subsetting. Variable-font axes survive (pyftsubset keeps fvar when no
instancing options are given); hinting is dropped, as web delivery ignores it.

This is a manual maintenance step, not a CI check. When brand fonts are
re-copied from the brand build, regenerate in place:

    git checkout -- static/assets/brand/fonts/   # restore full fonts first
    pip install fonttools brotli                 # pyftsubset needs brotli
    python3 .github/scripts/subset_fonts.py

Re-running on already-subset files is harmless but pointless: restore first.
Measured at introduction (Dec 2026): 286,140 -> 196,528 bytes total (-31%).
"""

import subprocess
import sys
from pathlib import Path

UNICODES = (
    "U+0020-007E,U+00A0-00FF,U+2010-2027,U+2030-205E,U+2190-2199,"
    "U+2713-2714,U+20AC,U+2122,U+03A3,U+21E7,U+2318"
)

FONTS = [
    "BricolageGrotesque-Variable.woff2",
    "InstrumentSans-Regular.woff2",
    "InstrumentSans-Medium.woff2",
    "InstrumentSans-SemiBold.woff2",
    "JetBrainsMono-Regular.woff2",
    "JetBrainsMono-Medium.woff2",
]

ROOT = Path(__file__).resolve().parents[2]
FONT_DIR = ROOT / "static/assets/brand/fonts"


def main() -> int:
    for name in FONTS:
        src = FONT_DIR / name
        if not src.exists():
            print(f"missing {src}", file=sys.stderr)
            return 1
        before = src.stat().st_size
        tmp = src.with_suffix(".tmp.woff2")
        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "fontTools.subset",
                str(src),
                f"--output-file={tmp}",
                "--flavor=woff2",
                f"--unicodes={UNICODES}",
                "--layout-features=*",
                "--no-hinting",
                "--desubroutinize",
            ],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            print(f"subset failed for {name}:\n{result.stderr}", file=sys.stderr)
            tmp.unlink(missing_ok=True)
            return 1
        after = tmp.stat().st_size
        tmp.replace(src)
        print(f"{name}: {before} -> {after} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
