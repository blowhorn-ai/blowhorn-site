#!/usr/bin/env python3
"""Fail if a docs page grows a long block or a long sentence.

Walks content/en/docs and counts, per page, the prose blocks (one paragraph or
one list item) longer than `max_block_words` and the sentences longer than
`max_sentence_words`, both from data/docs_readability.json. A page may have no
more of either than its `baseline` entry allows (a page with no entry is
allowed none), so the existing debt cannot grow and a new page starts clean.

The baseline is a ratchet. `--update` rewrites it with the current counts but
never raises a count and never adds a page, so it only ever tightens. The
docs copy is synced from the product repository's docs/: fix a long block or
sentence there, sync, then run `--update` to bank the improvement
(docs/docs-readability.md).

Excluded from counting: front matter, fenced code, tables, headings, HTML
lines, Hugo shortcode lines, images, and pages with `draft: true`. Link
targets, emphasis markers and shortcode tags are stripped first and each
inline code span counts as one word.

Usage:
  python3 .github/scripts/check_docs_readability.py [--update] [REPO_ROOT]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from check_tips import front_matter, is_draft

DOCS = Path("content/en/docs")
RULES = Path("data/docs_readability.json")

FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
LIST_ITEM = re.compile(r"^(\s*)(?:[-*+]|\d+[.)])\s+(.*)$")
SHORTCODE_OPEN = re.compile(r"^\s*\{\{[<%]")
SHORTCODE_CLOSE = re.compile(r"[>%]\}\}")
SENTENCE_END = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9\"'“(\[])")


def clean(text: str) -> str:
    """Strip markup so only countable words remain."""
    text = re.sub(r"\{\{[<%].*?[>%]\}\}", " ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"`+[^`]*`+", " CODE ", text)
    text = re.sub(r"<https?://[^>]*>", " LINK ", text)
    text = re.sub(r"</?[A-Za-z][^>]*>", " ", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]*)\]\[[^\]]*\]", r"\1", text)
    text = re.sub(r"\*+", "", text)
    text = re.sub(r"(?<!\w)_+|_+(?!\w)", "", text)
    return re.sub(r"\s+", " ", text).strip()


def word_count(text: str) -> int:
    return sum(1 for token in text.split() if re.search(r"\w", token))


def blocks_of(body: str) -> list[tuple[int, str]]:
    """The prose blocks of a Markdown body as (1-based line, raw text)."""
    blocks: list[tuple[int, str]] = []
    current: list[str] = []
    start = 0
    fence: str | None = None
    in_shortcode = False
    in_list = False

    def flush() -> None:
        nonlocal current
        if current:
            blocks.append((start, " ".join(current)))
        current = []

    for number, line in enumerate(body.split("\n"), 1):
        if fence is not None:
            if line.strip().startswith(fence):
                fence = None
            continue
        match = FENCE.match(line)
        if match:
            flush()
            fence = match.group(1)[0] * 3
            continue
        if in_shortcode:
            if SHORTCODE_CLOSE.search(line):
                in_shortcode = False
            continue
        stripped = line.strip()
        if not stripped:
            flush()
            continue
        if SHORTCODE_OPEN.match(line):
            flush()
            in_shortcode = not SHORTCODE_CLOSE.search(line)
            continue
        if stripped.startswith(("#", "<", "|", "![")):
            flush()
            continue
        item = LIST_ITEM.match(line)
        if item:
            flush()
            in_list = True
            start = number
            current = [item.group(2)]
            continue
        indented = len(line) - len(line.lstrip(" "))
        if current:
            current.append(stripped.lstrip(">").strip())
            continue
        if indented >= 4 and not in_list:
            continue  # indented code
        if not line.startswith(" "):
            in_list = False
        start = number
        current = [stripped.lstrip(">").strip()]
    flush()
    return blocks


def sentences_of(text: str) -> list[str]:
    return [s for s in SENTENCE_END.split(text) if s.strip()]


def analyze(text: str, max_block: int, max_sentence: int) -> dict[str, list]:
    """Over-limit blocks and sentences of one page's source, as
    (line, words, first twelve words). A sentence reports its block's line."""
    result: dict[str, list] = {"blocks": [], "sentences": []}
    head = front_matter(text)
    if head is None:
        body, offset = text, 0
    else:
        if is_draft(head):
            return result
        body = text.split("---", 2)[2]
        offset = text.count("\n", 0, len(text) - len(body))
    for line, raw in blocks_of(body):
        cleaned = clean(raw)
        words = word_count(cleaned)
        if words > max_block:
            result["blocks"].append((line + offset, words, " ".join(cleaned.split()[:12])))
        for sentence in sentences_of(cleaned):
            n = word_count(sentence)
            if n > max_sentence:
                result["sentences"].append((line + offset, n, " ".join(sentence.split()[:12])))
    return result


def scan(root: Path, rules: dict) -> dict[str, dict[str, list]]:
    docs = root / DOCS
    found: dict[str, dict[str, list]] = {}
    for path in sorted(docs.rglob("*.md")):
        key = path.relative_to(docs).as_posix()
        found[key] = analyze(
            path.read_text(encoding="utf-8"),
            rules["max_block_words"],
            rules["max_sentence_words"],
        )
    return found


def check(found: dict[str, dict[str, list]], baseline: dict[str, dict[str, int]]) -> tuple[list[str], list[str]]:
    """Failures and shrink notes."""
    failures: list[str] = []
    notes: list[str] = []
    for page, result in found.items():
        allowed = baseline.get(page, {})
        for kind in ("blocks", "sentences"):
            now, base = len(result[kind]), allowed.get(kind, 0)
            if now > base:
                failures.append(
                    f"{DOCS}/{page}: {now} over-limit {kind} (baseline {base}):"
                )
                for line, words, first in result[kind]:
                    failures.append(f"    line {line}: {words} words: {first} ...")
            elif now < base:
                notes.append(
                    f"{DOCS}/{page}: {now} over-limit {kind}, baseline {base}; "
                    "the baseline can shrink (run with --update)"
                )
    for page in baseline:
        if page not in found:
            notes.append(f"{DOCS}/{page}: page is gone; its baseline entry can be removed (run with --update)")
    return failures, notes


def tightened(found: dict[str, dict[str, list]], baseline: dict[str, dict[str, int]]) -> dict[str, dict[str, int]]:
    """The baseline with every count lowered to today's, never raised, and no
    page added. A page at zero blocks and zero sentences is dropped."""
    out: dict[str, dict[str, int]] = {}
    for page, allowed in baseline.items():
        now = found.get(page, {"blocks": [], "sentences": []})
        entry = {
            kind: min(allowed.get(kind, 0), len(now[kind])) for kind in ("blocks", "sentences")
        }
        if entry["blocks"] or entry["sentences"]:
            out[page] = entry
    return out


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--update", action="store_true", help="tighten the baseline to the current counts (never raises, never adds a page)")
    args = parser.parse_args(argv)
    rules_path = args.root / RULES
    rules = json.loads(rules_path.read_text(encoding="utf-8"))
    found = scan(args.root, rules)
    if args.update:
        rules["baseline"] = dict(sorted(tightened(found, rules["baseline"]).items()))
        rules_path.write_text(json.dumps(rules, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"baseline tightened: {len(rules['baseline'])} page(s) remain")
    failures, notes = check(found, rules["baseline"])
    for note in notes:
        print(f"note: {note}")
    if failures:
        print("Docs readability regressed (limits in data/docs_readability.json):", file=sys.stderr)
        for item in failures:
            print(f"  {item}" if not item.startswith(" ") else item, file=sys.stderr)
        print(
            "Fix the copy in the product repository's docs/ and sync it; see docs/docs-readability.md.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
