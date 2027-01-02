#!/usr/bin/env python3
"""Write published-docs.json: every page the built site publishes, with its aliases and anchors.

The product links blowhorn.ai pages from the desktop app, the side panel, the
CLI and the engine. Its tests can only see that a linked page has a source
file, and a draft page still has one. This list is what the site really
publishes, so a check can hold a link against it without asking the live site:

  {
    "version": 1,
    "pages": {
      "/docs/reference/profiles/": {
        "aliases": ["/docs/reference/profile/"],
        "anchors": ["fields", "main", ...]
      }
    }
  }

A page is every HTML file in the build that is not a redirect; drafts and the
pages the docs sync holds back are never built, so they are never listed. An
alias is a path whose page redirects (Hugo's `aliases:` front matter) to the
page it is listed under. An anchor is an id inside the page's <main>: its
headings and sections, without the ids the navigation around it carries (the
docs sidebar alone has one per docs page). Everything is sorted and there is no
date in it, so the same build writes the same file.

The production build writes it (`npm run build:production`), and it is served
at https://blowhorn.ai/published-docs.json.

Usage: published_docs.py BUILD_DIR
"""

import json
import sys
from pathlib import Path

from product_docs import file_path, read_page, resolve_built

OUTPUT = "published-docs.json"
VERSION = 1
# Built HTML that is not a page anyone can link: the not-found page.
NOT_PAGES = {"/404.html"}


def published(root):
    root = Path(root)
    pages = {}
    redirects = []
    for file in sorted(root.rglob("*.html")):
        path = file_path(root, file)
        if path in NOT_PAGES:
            continue
        reader = read_page(file.read_text(encoding="utf-8", errors="replace"))
        if reader.refresh is None:
            pages[path] = {"aliases": [], "anchors": sorted(reader.anchors())}
        else:
            redirects.append(path)
    for path in redirects:
        final, _, _ = resolve_built(root, path)
        # A redirect that leads nowhere on the site is not an alias of a page.
        if final in pages and final != path:
            pages[final]["aliases"].append(path)
    for page in pages.values():
        page["aliases"].sort()
    return {"version": VERSION, "pages": dict(sorted(pages.items()))}


def main(argv):
    root = Path(argv[1] if len(argv) > 1 else "public")
    if not root.is_dir():
        print(f"published-docs: {root} is not a directory; build the site first", file=sys.stderr)
        return 1
    data = published(root)
    if not data["pages"]:
        print(f"published-docs: no HTML pages found under {root}", file=sys.stderr)
        return 1
    (root / OUTPUT).write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    aliases = sum(len(page["aliases"]) for page in data["pages"].values())
    print(f"published-docs: listed {len(data['pages'])} page(s) and {aliases} alias(es) in {root / OUTPUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
