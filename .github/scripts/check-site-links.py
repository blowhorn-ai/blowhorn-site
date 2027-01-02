#!/usr/bin/env python3
"""Fail if any page or stylesheet in the built site references a local file that does not exist.

Checks href, src, poster, srcset and imagesrcset on every element of every
HTML page (and data on <object>), and every url(...) in every stylesheet. A
root-relative reference ("/css/site.css") resolves against the site root,
which is how GitHub Pages serves blowhorn.ai; a relative one resolves against
the directory of the page or stylesheet. Percent-encoding is decoded first,
as a browser does, so "/my%20file.pdf" finds the file "my file.pdf".

A link with an #anchor, to another page or within its own, must also name an
id (or an <a name>) the target page carries, so a renamed heading cannot leave
a link that opens the page at its top. "#" and "#top" always work in a browser
and a text fragment ("#:~:text=...") names no id, so those are not checked.

A missing page whose source under content/en/ is a draft is reported as a link
to a draft page: Hugo never builds a draft, so the fix is to publish the page
or drop the link, not to look for a typo.

data/known_broken_links.json (`site_anchors`) lists the anchors that were
already missing when the anchor check started, each with its reason. They are
notes, not failures, and the list only shrinks: an entry that is no longer
missing is reported as removable.

Run it on the Hugo build output (`make check-links` builds and runs it).

Usage: check-site-links.py [BUILD_DIR [CONTENT_DIR [KNOWN_BROKEN_FILE]]]
"""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

from product_docs import CONTENT_DIR, KNOWN_BROKEN_FILE, is_draft, load_known_broken, source_candidates

CSS_COMMENT = re.compile(r"/\*.*?\*/", re.DOTALL)
CSS_URL = re.compile(r"""url\(\s*(?:"([^"]*)"|'([^']*)'|([^"')\s]*))\s*\)""")


def srcset_urls(value: str) -> list:
    """The image URLs in a srcset value, read the way the HTML spec does.

    A comma ends a candidate only after its URL and descriptor, so a URL may
    contain commas ("/img/a,b.png 1x, /c.png 2x" has two URLs). A URL that
    ends in a comma has no descriptor and the commas are not part of it.
    """
    urls = []
    i, n = 0, len(value)
    while i < n:
        while i < n and (value[i].isspace() or value[i] == ","):
            i += 1
        start = i
        while i < n and not value[i].isspace():
            i += 1
        url = value[start:i]
        if not url:
            break
        if url.endswith(","):
            url = url.rstrip(",")
        else:
            while i < n and value[i] != ",":
                i += 1
        if url:
            urls.append(url)
    return urls


class RefCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if not value:
                continue
            if name == "id" or (name == "name" and tag == "a"):
                self.ids.add(value)
            if name in ("href", "src", "poster") or (name == "data" and tag == "object"):
                self.refs.append(value)
            elif name in ("srcset", "imagesrcset"):
                self.refs.extend(srcset_urls(value))


def read_html(page: Path) -> RefCollector:
    collector = RefCollector()
    collector.feed(page.read_text(encoding="utf-8"))
    return collector


def html_refs(page: Path) -> list:
    return read_html(page).refs


def css_refs(sheet: Path) -> list:
    text = CSS_COMMENT.sub("", sheet.read_text(encoding="utf-8"))
    refs = []
    for match in CSS_URL.finditer(text):
        ref = next(group for group in match.groups() if group is not None).strip()
        if ref:
            refs.append(ref)
    return refs


def is_external(ref: str) -> bool:
    parsed = urlparse(ref)
    return bool(parsed.scheme) or ref.startswith(("//", "mailto:", "tel:"))


def anchor_of(ref: str) -> str:
    """The id a reference's fragment names, or "" when it names none to check."""
    fragment = unquote(urlparse(ref).fragment)
    if fragment in ("", "top") or fragment.startswith(":~:"):
        return ""
    return fragment


def draft_source(root: Path, target: Path, content: Path):
    """The draft page under content/ that would publish a missing target, or None."""
    try:
        path = target.relative_to(root).as_posix()
    except ValueError:
        return None
    for candidate in source_candidates(path):
        source = content / candidate
        if source.is_file() and is_draft(source.read_text(encoding="utf-8", errors="replace")):
            return source
    return None


def resolve(root: Path, source: Path, ref: str) -> Path:
    path = unquote(urlparse(ref).path)
    if "\x00" in path:
        raise ValueError("embedded null byte in path")
    base = root if path.startswith("/") else source.parent
    target = (base / path.lstrip("/")).resolve() if path else source.resolve()
    if target.is_dir():
        target = target / "index.html"
    return target


def check_aria_labelledby(page: Path) -> list[str]:
    text = page.read_text(encoding="utf-8", errors="ignore")
    ids = set(re.findall(r'(?<![a-zA-Z0-9_-])id="([^"]+)"', text))
    dangling = []
    for match in re.finditer(r'(?<![a-zA-Z0-9_-])aria-labelledby="([^"]+)"', text):
        for ref in match.group(1).split():
            if ref not in ids:
                dangling.append(ref)
    return dangling


def main(root: Path, content: Path = CONTENT_DIR, known_file: Path = KNOWN_BROKEN_FILE) -> int:
    root = root.resolve()
    try:
        known_anchors = load_known_broken("site_anchors", known_file)
    except (OSError, ValueError) as error:
        print(f"check-site-links: {error}", file=sys.stderr)
        return 1
    missing = []
    missing_anchors = []
    known_seen = set()
    dangling_aria = []
    pages = sorted(root.rglob("*.html"))
    sheets = sorted(root.rglob("*.css"))
    if not pages:
        print(f"no HTML pages found under {root}", file=sys.stderr)
        return 1
    read = {page.resolve(): read_html(page) for page in pages}
    sources = [(page, read[page.resolve()].refs) for page in pages] + [(sheet, css_refs(sheet)) for sheet in sheets]
    for source, refs in sources:
        for ref in refs:
            if is_external(ref):
                continue
            try:
                target = resolve(root, source, ref)
            except ValueError:
                # A decoded %00 is a null byte, which no file path can hold.
                missing.append(f"{source.relative_to(root).as_posix()}: {ref} (not a valid path)")
                continue
            if not target.exists():
                draft = draft_source(root, target, content)
                note = f" (a draft page, never published: {draft.as_posix()})" if draft else ""
                missing.append(f"{source.relative_to(root).as_posix()}: {ref}{note}")
            elif root not in target.parents and target != root:
                missing.append(f"{source.relative_to(root).as_posix()}: {ref} (outside the site root)")
            elif target in read:
                anchor = anchor_of(ref)
                if anchor and anchor not in read[target].ids:
                    item = f"{source.relative_to(root).as_posix()}: {ref}"
                    if item in known_anchors:
                        known_seen.add(item)
                    else:
                        missing_anchors.append(item)
    for page in pages:
        for ref in check_aria_labelledby(page):
            dangling_aria.append(f"{page.relative_to(root).as_posix()}: aria-labelledby=\"{ref}\"")
    for item in missing:
        print(f"missing local reference: {item}", file=sys.stderr)
    for item in missing_anchors:
        print(f"missing anchor: {item}", file=sys.stderr)
    for item in sorted(known_seen):
        print(f"known missing anchor: {item} ({known_anchors[item]})")
    for item in sorted(set(known_anchors) - known_seen):
        print(f"known missing anchor is no longer missing: {item}; remove its entry from {known_file.as_posix()}")
    for item in dangling_aria:
        print(f"dangling aria-labelledby: {item}", file=sys.stderr)
    print(f"checked {len(pages)} page(s) and {len(sheets)} stylesheet(s), {len(missing)} missing reference(s), {len(missing_anchors)} missing anchor(s), {len(dangling_aria)} dangling aria-labelledby")
    return 1 if (missing or missing_anchors or dangling_aria) else 0


if __name__ == "__main__":
    # The content directory drafts are read from and the known-broken list (tests pass their own).
    sys.exit(main(Path(sys.argv[1] if len(sys.argv) > 1 else "public"),
                  Path(sys.argv[2]) if len(sys.argv) > 2 else CONTENT_DIR,
                  Path(sys.argv[3]) if len(sys.argv) > 3 else KNOWN_BROKEN_FILE))
