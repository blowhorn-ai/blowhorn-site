#!/usr/bin/env python3
"""Fail if a field manual page and a docs platform page share a <title>.

Issue #1522: /field-manual/linkedin/ and /docs/reference/platforms/linkedin/
were both titled "LinkedIn: Blowhorn" (and so were Bluesky, Hacker News,
Reddit and YouTube), so tabs, bookmarks and search results could not tell
them apart. The field manual pages now carry a distinct seo_title.

Issue #1547: the articles listing pages (/resources/articles/, /page/2/,
/page/3/) all shared "Articles: Blowhorn". Later pages now carry their page
number and the listing is in scope below.

The check is scoped to /field-manual/, /docs/reference/platforms/ and
/resources/articles/: outside those sections the build repeats titles on
purpose (the alias redirects that all read "Page moved", the /open/ views),
and those are not this bug.

Usage:
  python3 .github/scripts/check_page_titles.py public
"""

from __future__ import annotations

import argparse
import html as htmlmod
import re
import sys
from pathlib import Path

SCOPES = ("field-manual", "docs/reference/platforms", "resources/articles")


def page_title(html_text: str) -> str | None:
    """Return the document <title> text with whitespace collapsed, or None."""
    match = re.search(r"<title>(.*?)</title>", html_text, re.S)
    if not match:
        return None
    title = re.sub(r"\s+", " ", htmlmod.unescape(match.group(1))).strip()
    return title or None


def normalize(title: str) -> str:
    return re.sub(r"\s+", " ", htmlmod.unescape(title)).strip().casefold()


def find_problems(titles: dict[str, str]) -> list[str]:
    """Return one finding per title shared by more than one page."""
    by_title: dict[str, list[str]] = {}
    for label in sorted(titles):
        by_title.setdefault(normalize(titles[label]), []).append(label)
    problems = []
    for key in sorted(by_title):
        labels = by_title[key]
        if len(labels) > 1:
            shown = titles[labels[0]]
            problems.append(
                f"pages share the <title> {shown!r}: {', '.join(labels)}"
            )
    return problems


def check_build(root: Path) -> list[str]:
    if not root.is_dir():
        return [f"{root}: not a directory"]
    findings: list[str] = []
    titles: dict[str, str] = {}
    for scope in SCOPES:
        base = root / scope
        if not base.is_dir():
            findings.append(f"{scope}: not found under {root}; build the site first")
            continue
        for path in sorted(base.rglob("*.html")):
            label = path.relative_to(root).as_posix()
            title = page_title(path.read_text(encoding="utf-8", errors="replace"))
            if title is None:
                findings.append(f"{label}: no <title>")
            else:
                titles[label] = title
    findings.extend(find_problems(titles))
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "build_dir",
        type=Path,
        help="Hugo output directory (public)",
    )
    args = parser.parse_args(argv)
    findings = check_build(args.build_dir)
    if findings:
        print("Duplicate page titles in the built site:", file=sys.stderr)
        for item in findings:
            print(f"  FAIL: {item}", file=sys.stderr)
        return 1
    print("check_page_titles: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
