#!/usr/bin/env python3
"""Fail when a Markdown export of the built site is HTML-escaped.

Reads every .md page, llms.txt and llms-full.txt. An export templated as HTML
turns quotes and plus signs into &#34;, &#39; and &#43;, which breaks code such
as JSON. A text template prints "<no value>" for a parameter a page does not
set, so that fails too.

Named entities such as &lt; are left alone: authors write them on purpose.

Usage: check_markdown_exports.py [BUILD_DIR]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

BAD_RE = re.compile(r"&#(?:34|39|43);|<no value>")


def exports(build_dir: Path) -> list[Path]:
    paths = set(build_dir.rglob("*.md")) | set(build_dir.glob("llms*.txt"))
    return sorted(path for path in paths if path.is_file())


def find(build_dir: Path) -> list[str]:
    hits = []
    for path in exports(build_dir):
        matches = BAD_RE.findall(path.read_text(encoding="utf-8"))
        if matches:
            hits.append(f"{path.relative_to(build_dir).as_posix()}: {len(matches)} x, first {matches[0]}")
    return hits


def main(argv: list[str]) -> int:
    build_dir = Path(argv[1] if len(argv) > 1 else "public")
    if not (build_dir / "llms-full.txt").is_file() or not any(build_dir.rglob("*.md")):
        print(f"check_markdown_exports: no Markdown exports in {build_dir}", file=sys.stderr)
        return 2
    hits = find(build_dir)
    for hit in hits:
        print(f"::error::{hit} in a Markdown export; see layouts/_partials/capture-markdown.md")
    if hits:
        return 1
    print(f"check_markdown_exports: {len(exports(build_dir))} exports are not HTML-escaped")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
