#!/usr/bin/env python3
"""Fail if DESIGN.md's Foundations tables drifted from the site's brand tokens.

DESIGN.md publishes the design system's foundations (color, type, spacing,
radius, shadow, stroke) so a contributor reads them in one place. The values
are not hand-kept: the block between the two FOUNDATIONS markers is rendered
from `static/assets/brand/tokens.json`, the file the stylesheet and
`check_brand_tokens.py` already hold to the product's tokens. Edit the tokens,
then run `make design-foundations` to rewrite the block.

Usage: check_design_foundations.py [--tokens PATH] [--design PATH] [--write]

  --tokens  site tokens file; default static/assets/brand/tokens.json
  --design  the design rules page; default DESIGN.md
  --write   rewrite the block instead of checking it

Exits 1 when the block differs from the tokens (or a marker is missing),
2 on a missing file.
"""

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TOKENS = ROOT / "static" / "assets" / "brand" / "tokens.json"
DESIGN = ROOT / "DESIGN.md"

BEGIN = "<!-- FOUNDATIONS:BEGIN generated from static/assets/brand/tokens.json by `make design-foundations`; do not edit by hand -->"
END = "<!-- FOUNDATIONS:END -->"


def cell(text):
    """A Markdown table cell: pipes escaped, newlines folded."""
    return " ".join(str(text).split()).replace("|", "\\|")


def table(header, rows):
    lines = ["| " + " | ".join(header) + " |", "| " + " | ".join("---" for _ in header) + " |"]
    lines += ["| " + " | ".join(cell(c) for c in row) + " |" for row in rows]
    return "\n".join(lines)


def color_value(value):
    """A theme value as written: a hex, or a {reference} as its token name."""
    value = str(value)
    if value.startswith("{") and value.endswith("}"):
        return f"`{value[1:-1]}`"
    return value


def render(tokens):
    """The Foundations block, markers excluded, from a tokens document."""
    colors = tokens["color"]["tokens"]
    fixed = [c for c in colors if isinstance(c["value"], str)]
    themed = [c for c in colors if isinstance(c["value"], dict)]
    families = tokens["type"]["families"]
    parts = [
        "### Color",
        "Theme-independent colors:",
        table(("Token", "Value", "Use"), [(f"`{c['name']}`", c["value"], c.get("usage", "")) for c in fixed]),
        "Theme colors (light is the default; dark follows the OS):",
        table(("Token", "Light", "Dark", "Use"),
              [(f"`{c['name']}`", color_value(c["value"]["light"]), color_value(c["value"]["dark"]), c.get("usage", ""))
               for c in themed]),
        "### Type",
        "Families (self-hosted, OFL; never loaded from another host):",
        table(("Role", "Stack"), [(f"`{name}`", f"`{stack}`") for name, stack in families.items()]),
        "Styles:",
        table(("Style", "Family", "Size / line", "Weight", "Tracking", "Use"),
              [(f"`{s['name']}`", g["family"], f"{s['fontSize']} / {s['lineHeight']}", s["fontWeight"],
                s.get("letterSpacing", "0"), s.get("usage", ""))
               for g in tokens["type"]["groups"] for s in g["styles"]]),
    ]
    for group, title in (("spacing", "Spacing"), ("radius", "Radius"), ("stroke", "Stroke")):
        parts += [f"### {title}",
                  table(("Token", "Value", "Use"),
                        [(f"`{t['name']}`", t["value"], t.get("usage", "")) for t in tokens[group]["tokens"]])]
    parts += ["### Shadow",
              table(("Token", "Light", "Dark", "Use"),
                    [(f"`{t['name']}`", f"`{t['value']['light']}`", f"`{t['value']['dark']}`", t.get("usage", ""))
                     for t in tokens["shadow"]["tokens"]])]
    return "\n\n".join(parts)


def split(design):
    """(before, block, after) around the markers, or None when either is missing or out of order."""
    start = design.find(BEGIN)
    end = design.find(END)
    if start < 0 or end < 0 or end < start:
        return None
    return design[:start + len(BEGIN)], design[start + len(BEGIN):end], design[end:]


def check(tokens, design):
    """Problems with the block, as sentences; empty when it matches the tokens."""
    parts = split(design)
    if parts is None:
        return [f"DESIGN.md: the Foundations markers are missing or out of order ({BEGIN!r} ... {END!r})"]
    if parts[1].strip() != render(tokens).strip():
        return ["DESIGN.md: the Foundations tables differ from static/assets/brand/tokens.json; "
                "run `make design-foundations` and commit the result"]
    return []


def write(tokens, design):
    """The page with its block rewritten from the tokens."""
    parts = split(design)
    if parts is None:
        raise ValueError(check(tokens, design)[0])
    return parts[0] + "\n\n" + render(tokens) + "\n\n" + parts[2]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--tokens", default=str(TOKENS))
    parser.add_argument("--design", default=str(DESIGN))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    for path in (args.tokens, args.design):
        if not Path(path).is_file():
            print(f"check-design-foundations: {path} is not a file", file=sys.stderr)
            return 2
    tokens = json.loads(Path(args.tokens).read_text(encoding="utf-8"))
    design = Path(args.design).read_text(encoding="utf-8")
    if args.write:
        try:
            Path(args.design).write_text(write(tokens, design), encoding="utf-8")
        except ValueError as error:
            print(f"check-design-foundations: {error}", file=sys.stderr)
            return 1
        print(f"check-design-foundations: rewrote the Foundations block in {args.design}")
        return 0
    problems = check(tokens, design)
    for problem in problems:
        print(f"::error::{problem}")
    if problems:
        return 1
    print("check-design-foundations: DESIGN.md's Foundations tables match the brand tokens")
    return 0


if __name__ == "__main__":
    sys.exit(main())
