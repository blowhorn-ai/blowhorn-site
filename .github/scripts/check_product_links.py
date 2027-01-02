#!/usr/bin/env python3
"""Fail if the built site no longer publishes a page the product links.

The desktop app, the side panel, the CLI and the engine open blowhorn.ai pages,
and the copies people installed keep opening them. data/product_docs.json
(written by the docs sync from the product's own list) names every such
address and what links it. This holds the build to that list:

- the page must be in the build, or be an alias page (`aliases:` front matter)
  that leads to a page that is;
- a linked #anchor must be an id on the page the address lands on.

So a change that unpublishes (draft: true), moves, renames or deletes a linked
page, or renames a linked heading, fails until the old address works again:
add the old path to the new page's `aliases:`, keep the old anchor with
`### New wording {#old-anchor}`, or publish the page. Changing what the product
links is a change to the product; the next docs sync brings its new list.

data/known_broken_links.json (`product_links`) lists the addresses that were
already broken when this check started, each with its reason. They are notes,
not failures. The list only shrinks: a new entry is never the fix, and an entry
that works again or that the product no longer links is reported as removable.

Usage: check_product_links.py BUILD_DIR
"""

import sys
from pathlib import Path

from product_docs import (
    DATA_FILE, DOCS_DIR, KNOWN_BROKEN_FILE, draft_pages, load_data, load_known_broken,
    resolve_built, source_candidates, split_anchor,
)


def problem(root, url, drafts):
    """Why a linked address does not work in the build, or None when it does."""
    path, anchor = split_anchor(url)
    final, reader, reason = resolve_built(root, path)
    if reason:
        draft = next((page for page in source_candidates(path)
                      if page.startswith("docs/") and page[len("docs/"):] in drafts), None)
        if draft:
            return f"{reason}: content/en/{draft} is a draft"
        return reason
    if anchor and anchor not in reader.ids:
        where = path if final == path else f"{path} (which lands on {final})"
        return f"{where} has no #{anchor}"
    return None


def check(root, links, known_broken, drafts):
    """(failures, notes) for the build at root."""
    failures, notes = [], []
    linked = {link["url"] for link in links}
    for link in links:
        url = link["url"]
        reason = problem(root, url, drafts)
        by = ", ".join(link["from"]) or "the product"
        if reason and url in known_broken:
            notes.append(f"{url}: {reason} (known: {known_broken[url]})")
        elif reason:
            failures.append(f"{url}: {reason} (linked by {by})")
        elif url in known_broken:
            notes.append(f"{url}: works again; remove its entry from {KNOWN_BROKEN_FILE.as_posix()} "
                         "so it stays working")
    for url in sorted(set(known_broken) - linked):
        notes.append(f"{url}: the product no longer links it; its entry in "
                     f"{KNOWN_BROKEN_FILE.as_posix()} can be removed")
    return failures, notes


def main(argv):
    root = Path(argv[1] if len(argv) > 1 else "public")
    if not root.is_dir():
        print(f"product links: {root} is not a directory; build the site first", file=sys.stderr)
        return 1
    try:
        data = load_data()
        known_broken = load_known_broken("product_links")
    except (OSError, ValueError) as error:
        print(f"product links: {error}", file=sys.stderr)
        return 1
    if not data["links"]:
        print(f"product links: {DATA_FILE.as_posix()} lists no links, so nothing would be checked; "
              "run the docs sync to fill it", file=sys.stderr)
        return 1
    drafts = set(draft_pages(DOCS_DIR))
    failures, notes = check(root, data["links"], known_broken, drafts)
    for note in notes:
        print(f"product links note: {note}")
    for failure in failures:
        print(f"product link broken: {failure}", file=sys.stderr)
    if failures:
        print("A page the product links must stay published. Add the old path to the new page's aliases:, "
              "keep the old anchor with {#old-anchor}, or publish the page. To change what the product links, "
              "change the product; the next docs sync updates the list.", file=sys.stderr)
    print(f"product links: checked {len(data['links'])} address(es) the product links, "
          f"{len(failures)} broken, {len(notes)} note(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
