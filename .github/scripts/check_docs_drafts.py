#!/usr/bin/env python3
"""Fail if a docs page's draft flag differs from the product's.

The pages under content/en/docs/ are the product's docs, copied by the docs
sync. `draft: true` decides whether a page is published, and the product owns
that flag: the sync records which pages it wrote as drafts in
data/product_docs.json (`drafts`). A flag changed only on the site drifts from
the product. Hiding a page the product still links breaks that link, and
publishing one the product holds back ships a page before it is ready, and
either way the next sync silently undoes the edit.

This is a source check (no build). It fails when:

- a page is a draft here but the product publishes it;
- a page is published here but the product keeps it a draft.

Fix it in the product: change the page's `draft` there, then run the docs sync
(`make docs-sync REF=...`), which updates both the page and the record.

Usage: check_docs_drafts.py
"""

import sys

from product_docs import DATA_FILE, DOCS_DIR, draft_pages, load_data


def drift(site_drafts, product_drafts):
    """One line per page whose flag differs, sorted by page."""
    lines = []
    for page in sorted(set(site_drafts) | set(product_drafts)):
        if page in site_drafts and page not in product_drafts:
            lines.append(f"{DOCS_DIR.as_posix()}/{page}: a draft here, published in the product")
        elif page in product_drafts and page not in site_drafts:
            lines.append(f"{DOCS_DIR.as_posix()}/{page}: published (or missing) here, a draft in the product")
    return lines


def main():
    try:
        data = load_data()
    except (OSError, ValueError) as error:
        print(f"docs drafts: {error}", file=sys.stderr)
        return 1
    if not DOCS_DIR.is_dir():
        print(f"docs drafts: {DOCS_DIR.as_posix()} is not a directory; run from the repository root", file=sys.stderr)
        return 1
    site_drafts = draft_pages(DOCS_DIR)
    lines = drift(site_drafts, data["drafts"])
    for line in lines:
        print(f"draft flag drift: {line}", file=sys.stderr)
    if lines:
        print("The product owns each docs page's draft flag. Change it in the product, then run the docs sync, "
              f"which updates the page and {DATA_FILE.as_posix()} together.", file=sys.stderr)
    print(f"docs drafts: {len(site_drafts)} draft page(s) here, {len(data['drafts'])} in the product's record, "
          f"{len(lines)} differ")
    return 1 if lines else 0


if __name__ == "__main__":
    sys.exit(main())
