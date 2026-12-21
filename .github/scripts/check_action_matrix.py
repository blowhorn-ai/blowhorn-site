#!/usr/bin/env python3
"""Fail if a link in the action matrix or the docs all-actions table is dead.

Both views render from layouts/_partials/action-matrix.html, which reads the
registry (data/routes.json), so there is no second copy that could drift.
What a build can still get wrong is a link: every one inside the two views
must resolve to a built page and, with a #fragment, to an element with that
id there.

Usage: check_action_matrix.py [BUILD_DIR]
"""

from __future__ import annotations

import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
REGIONS = ("data-action-matrix", "data-action-table")
VOID = ("img", "input", "col", "br", "meta", "link", "hr", "source", "wbr")


class Collector(HTMLParser):
    """Collect a page's ids and the links inside the two view regions."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.hrefs: list[str] = []
        self._depth = 0
        self._region_depth: int | None = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if tag in VOID:
            return
        self._depth += 1
        if self._region_depth is None and any(r in a for r in REGIONS):
            self._region_depth = self._depth
        if tag == "a" and a.get("href") and self._region_depth is not None:
            self.hrefs.append(a["href"])

    def handle_startendtag(self, tag, attrs):
        if dict(attrs).get("id"):
            self.ids.add(dict(attrs)["id"])

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if self._region_depth == self._depth:
            self._region_depth = None
        self._depth -= 1


def built_file(build_dir: Path, path: str) -> Path:
    path = path.strip("/")
    if not path:
        return build_dir / "index.html"
    if path.endswith(".html"):
        return build_dir / path
    return build_dir / path / "index.html"


def parse(path: Path) -> Collector:
    c = Collector()
    c.feed(path.read_text(encoding="utf-8"))
    return c


def check_built(build_dir: Path, root: Path = ROOT) -> list[str]:
    data = json.loads((root / "data" / "integrations.json").read_text(encoding="utf-8"))
    matrix = data["matrix"]
    problems: list[str] = []
    ids: dict[Path, set[str]] = {}
    for view in (matrix["path"], matrix["docsPath"]):
        page = built_file(build_dir, view)
        if not page.is_file():
            problems.append(f"{view} was not built")
            continue
        hrefs = parse(page).hrefs
        if not hrefs:
            problems.append(f"{view} renders no link in its action view")
        for href in dict.fromkeys(hrefs):
            parts = urlsplit(href)
            if parts.scheme or parts.netloc:
                problems.append(f"{view} links off-site to {href}")
                continue
            target = built_file(build_dir, parts.path or view)
            if not target.is_file():
                problems.append(f"{view} links to {href}, which has no built page")
                continue
            if not parts.fragment:
                continue
            if target not in ids:
                ids[target] = parse(target).ids
            if parts.fragment not in ids[target]:
                problems.append(f"{view} links to {href}, but that page has no id={parts.fragment!r}")
    return problems


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    build_dir = Path(argv[0]) if argv else ROOT / "public"
    if build_dir.is_dir():
        problems = check_built(build_dir)
    else:
        problems = [f"build dir {build_dir} is missing; run make site-build first"]
    for item in problems:
        print(f"action-matrix: {item}", file=sys.stderr)
    print(f"checked action matrix links, {len(problems)} broken")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
