#!/usr/bin/env python3
"""What the site knows about the product's links into it, and how a built page is read.

The desktop app, the side panel, the CLI and the engine open blowhorn.ai pages:
each feature's Learn more, the pages the app links by hand and each error
code's reference page. A page that is unpublished, moved or renamed on the site
breaks those links in software people already installed, so the site keeps the
product's own list of them and checks itself against it.

data/product_docs.json is written by the docs sync (sync-docs.py), never by hand:

  links   every blowhorn.ai address the product links, as a site path with its
          #anchor, and what links it. The product's own reader prints them
          (`node desktop/scripts/docs-links-live.mjs --list`).
  drafts  the docs pages the sync wrote with `draft: true`, relative to
          content/en/docs/. These are the product's draft flags.

data/known_broken_links.json is the hand-kept list of links that were already
broken when these checks started: `product_links` (addresses the product
links) and `site_anchors` (anchors the site's own pages link). It only shrinks.

Shared by published_docs.py, check_product_links.py, check_docs_drafts.py,
product_links_live.py, check-site-links.py and sync-docs.py.
"""

import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

SITE_ORIGIN = "https://blowhorn.ai"
DATA_FILE = Path("data/product_docs.json")
KNOWN_BROKEN_FILE = Path("data/known_broken_links.json")
CONTENT_DIR = Path("content/en")
DOCS_DIR = CONTENT_DIR / "docs"
# How many alias pages in a row are followed before the chain counts as broken.
MAX_ALIAS_HOPS = 3

DRAFT_LINE = re.compile(r"^draft:\s*true\s*(?:#.*)?$", re.IGNORECASE)
REFRESH_URL = re.compile(r"^\s*\d+\s*;\s*url\s*=\s*(.+?)\s*$", re.IGNORECASE)


def load_data(path=DATA_FILE):
    """The sync's record, with both lists present and well formed."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    links = data.get("links")
    drafts = data.get("drafts")
    if not isinstance(links, list) or not isinstance(drafts, list):
        raise ValueError(f"{path}: needs a links list and a drafts list")
    for link in links:
        if (not isinstance(link, dict) or not isinstance(link.get("url"), str)
                or not link["url"].startswith("/") or not isinstance(link.get("from"), list)):
            raise ValueError(f"{path}: every link needs a url that starts with / and a from list")
    return data


def write_data(links, drafts, path=DATA_FILE):
    """Write the record the same way every time, so a sync that changes nothing leaves no diff."""
    data = {
        "links": sorted(({"url": link["url"], "from": sorted(link["from"])} for link in links),
                        key=lambda link: link["url"]),
        "drafts": sorted(drafts),
    }
    Path(path).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def load_known_broken(kind, path=KNOWN_BROKEN_FILE):
    """One list of the known-broken file: link -> why it was already broken.

    `kind` is "product_links" (keyed by the linked address) or "site_anchors"
    (keyed by "<built page>: <reference>", as check-site-links.py prints it).
    A missing file means none.
    """
    path = Path(path)
    if not path.is_file():
        return {}
    known = json.loads(path.read_text(encoding="utf-8")).get(kind, {})
    if not isinstance(known, dict) or not all(isinstance(reason, str) for reason in known.values()):
        raise ValueError(f"{path}: {kind} must map a link to its reason")
    return known


def site_path(url):
    """A blowhorn.ai address as a site path with its #anchor, or None for another site."""
    parts = urlsplit(url)
    if parts.scheme or parts.netloc:
        if f"{parts.scheme}://{parts.netloc}" != SITE_ORIGIN:
            return None
    path = parts.path or "/"
    return path + (f"#{parts.fragment}" if parts.fragment else "")


def split_anchor(url):
    """('/docs/x/', 'anchor') from '/docs/x/#anchor'; the anchor is decoded as a browser does."""
    path, _, fragment = url.partition("#")
    return path, unquote(fragment)


def is_draft(text):
    """Whether a Markdown page's YAML front matter says draft: true."""
    if not text.startswith("---"):
        return False
    lines = text.split("\n")
    for line in lines[1:]:
        if line.strip() in ("---", "..."):
            return False
        if DRAFT_LINE.match(line.rstrip("\r")):
            return True
    return False


def draft_pages(root=CONTENT_DIR):
    """Every draft Markdown page under root, as posix paths relative to it."""
    root = Path(root)
    if not root.is_dir():
        return []
    return sorted(path.relative_to(root).as_posix() for path in root.rglob("*.md")
                  if is_draft(path.read_text(encoding="utf-8", errors="replace")))


def source_candidates(path):
    """The content files, relative to content/en/, that could publish a site path."""
    clean = unquote(path).strip("/")
    if clean.endswith("/index.html"):
        clean = clean[:-len("/index.html")]
    elif clean.endswith(".html"):
        clean = clean[:-len(".html")]
    if not clean:
        return ["_index.md"]
    return [f"{clean}.md", f"{clean}/_index.md", f"{clean}/index.md"]


class PageReader(HTMLParser):
    """The ids a built page carries and, for an alias page, where it redirects."""

    def __init__(self):
        super().__init__()
        self.ids = set()
        # The ids inside <main>: the page's own content, without the ids the
        # navigation around it carries (the docs sidebar has one per docs page).
        self.content_ids = set()
        self.has_main = False
        self.main_depth = 0
        self.refresh = None

    def add_id(self, value):
        self.ids.add(value)
        if self.main_depth:
            self.content_ids.add(value)

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "main":
            self.has_main = True
            self.main_depth += 1
        if values.get("id"):
            self.add_id(values["id"])
        # An <a name> is an anchor too, and still what some generated pages use.
        if tag == "a" and values.get("name"):
            self.add_id(values["name"])
        if tag == "meta" and (values.get("http-equiv") or "").lower() == "refresh" and self.refresh is None:
            found = REFRESH_URL.match(values.get("content") or "")
            if found:
                self.refresh = found.group(1).strip("'\"")


    def handle_endtag(self, tag):
        if tag == "main" and self.main_depth:
            self.main_depth -= 1

    def anchors(self):
        """The ids worth linking: the content's when the page has a <main>, else all."""
        return self.content_ids if self.has_main else self.ids


def read_page(html):
    reader = PageReader()
    reader.feed(html)
    return reader


def page_file(root, path):
    """The built file a site path is served from, or None when the build has none."""
    root = Path(root)
    target = root / unquote(path).lstrip("/")
    if target.is_dir():
        target = target / "index.html"
    if not target.is_file() or root.resolve() not in target.resolve().parents:
        return None
    return target


def file_path(root, file):
    """The site path a built HTML file is served at: /docs/x/ for docs/x/index.html."""
    rel = Path(file).relative_to(root).as_posix()
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[:-len("index.html")]
    return "/" + rel


def resolve_built(root, path):
    """Follow a site path through the build's alias pages.

    Returns (final_path, reader, None) for a page that is published, or
    (None, None, reason) when the path, or the page an alias leads to, is not.
    """
    current = path
    for hop in range(MAX_ALIAS_HOPS + 1):
        file = page_file(root, current)
        if file is None:
            if hop == 0:
                return None, None, "is not published"
            return None, None, f"redirects to {current}, which is not published"
        if file.suffix != ".html":
            return current, PageReader(), None
        reader = read_page(file.read_text(encoding="utf-8", errors="replace"))
        if reader.refresh is None:
            return file_path(root, file), reader, None
        target = site_path_any_host(reader.refresh)
        current = target
    return None, None, f"goes through more than {MAX_ALIAS_HOPS} redirects"


def site_path_any_host(url):
    """The path an alias page's target names. Hugo writes it absolute, with the
    build's own base URL, so the host is the site's whatever the build was for."""
    return urlsplit(url).path or "/"
