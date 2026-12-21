#!/usr/bin/env python3
"""Every table on the internal site has the Maximize and Full screen control.

Intent: the request that each internal table open full screen the way the
assistant comparison matrix does. Builds the internal site with the real
config, layouts and scripts over a small stand-in for the private product
repository, one page per way a table reaches the site, then opens each page
in headless Chrome and presses each button (check_internal_tables.py). The
deploy runs the same check on the real pages (make check-internal-tables).

Needs Hugo, Go and Chrome. CI's runner has them; without them the test fails
under CI and is skipped elsewhere. Run with `make test-scripts`.
"""

import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import check_internal_tables
from check_docs_layout import find_chrome
from pinned_hugo import ROOT, hugo_binary, run_hugo

# The site path of each page, and how many tables it holds.
TABLES = {
    "/internal/design/markdown/index.html": 2,
    "/internal/design/raw-html/index.html": 2,
    "/internal/engineering/build-release/browser-quality/index.html": 2,
    "/internal/features/index.html": 2,
    "/internal/finance/report/index.html": 2,
    "/internal/messaging/index.html": 1,
    "/internal/strategy/compare/index.html": 1,
    "/internal/strategy/persona-matrix/index.html": 1,
    "/internal/strategy/segment-matrix/index.html": 1,
}


def page(title, body, layout="internal"):
    return f"---\ntitle: {title}\nlayout: {layout}\n---\n\n{body}\n"


def feature(id, name):
    return {
        "id": id,
        "name": name,
        "summary": "One line about it.",
        "surfaces": ["desktop", "cli"],
        "status": "shipped",
        "source": ["cli/src/main.rs"],
        "docs": ["/docs/"],
        "field_manual": [],
    }


# The product repository's files the internal build mounts
# (config/internal/hugo.toml), each in the shape of the real one.
PRODUCT = {
    "go.mod": "module github.com/blowhorn-ai/blowhorn\n",
    "internal/design/markdown.md": page(
        "Markdown tables",
        "| Option | Cost |\n| --- | --- |\n| Keep | None |\n\n"
        "| Tool | X |\n| --- | --- |\n| Blowhorn | Y |\n{.coverage}",
    ),
    "internal/design/raw-html.md": page(
        "Raw HTML tables",
        "<table><thead><tr><th>Key</th></tr></thead><tbody><tr><td>Alone</td></tr></tbody></table>\n\n"
        '<style>.filtered:has(#shown:checked) tr.off { display: none; }</style>\n'
        '<section class="filtered"><input type="checkbox" id="shown" checked><div class="box"><table><tbody><tr><td>Shown</td></tr>'
        '<tr class="off"><td>Filtered out</td></tr></tbody></table></div></section>',
    ),
    "internal/features/hugo/features/_index.md": page("Features", "{{< internal-features >}}"),
    "schemas/data/platform-capabilities.json": json.dumps(
        {
            "platform_labels": {"linkedin": "LinkedIn"},
            "routes": {
                "platforms": {
                    "linkedin": {"post": [{"route": "extension", "status": "shipped", "feature": "publishing-one"}]}
                }
            },
            "features": {
                "videos": [],
                "families": [
                    {"id": id, "name": name, "summary": "What it covers.", "features": [feature(f"{id}-one", f"{name} one")]}
                    for id, name in (("publishing", "Publishing"), ("fleet", "Fleet"))
                ],
            },
        }
    ),
    "internal/quality/hugo/browser-quality/index.md": page(
        "Browser quality",
        '{{< internal-browser-quality "by-chrome" >}}\n\n{{< internal-browser-quality "runs" >}}',
    ),
    "internal/quality/browser-results/3.0.30/2026-12-18T050000Z-1a2b3c4d.json": json.dumps(
        {
            "schema": 1,
            "at": "2026-12-18T05:00:00Z",
            "suite": "extension",
            "blowhorn_version": "3.0.30",
            "chrome": {"version": "157.0.7600.1"},
            "counts": {"passed": 7},
        }
    ),
    "marketing/brand/hugo/messaging/index.md": page(
        "Messaging", '{{< internal-markdown file="internal/core-messaging.md" repo_dir="marketing/brand" >}}'
    ),
    "marketing/brand/core-messaging.md": "# Messaging\n\n| Line | Use |\n| --- | --- |\n| Tagline | Home |\n",
    "marketing/strategy/hugo/strategy/compare.md": page("Compare", "{{< internal-compare >}}"),
    "marketing/strategy/hugo/strategy/persona-matrix.md": page("Personas", "{{< internal-personas >}}"),
    "marketing/strategy/hugo/strategy/segment-matrix.md": page("Segments", "{{< internal-segments >}}"),
    "marketing/capability-comparison/compare-assistants.csv": (
        "Category,Feature,Blowhorn,Muse,Muse notes\nPublishing,Publish a text post,Highly efficient,Inefficient,One at a time\n"
    ),
    "marketing/capability-comparison/compare-personas.csv": "Category,Persona,Blowhorn\nGeneral,Everyday consumer,Primary\n",
    "marketing/capability-comparison/compare-segments.csv": "Segment,Definition,Blowhorn\nSolo,One person,Primary\n",
    "marketing/strategy/hugo/finance/report/index.md": (
        "---\ntitle: Report\nlayout: internal-raw\n"
        "report: internal/finance/blowhorn-breakeven.html\noutputs: [HTML]\n---\n"
    ),
    "marketing/strategy/finance/blowhorn-breakeven.html": (
        '<!doctype html><html lang="en"><head><title>Report</title></head><body><main>'
        '<div class="tw"><table><tbody><tr><td>ARPU</td></tr></tbody></table></div>'
        '<div class="tw"><table><tbody><tr><td>COGS</td></tr></tbody></table></div>'
        "</main></body></html>"
    ),
}


def find_tools():
    """Chrome, or the reason this machine cannot run the test."""
    if not hugo_binary() or not shutil.which("go"):
        return "Hugo and Go are needed to build the internal site"
    try:
        find_chrome()
    except FileNotFoundError as err:
        return str(err)
    return ""


MISSING = find_tools()


@unittest.skipIf(MISSING and not os.environ.get("CI"), MISSING)
class InternalTablesTest(unittest.TestCase):
    def test_every_table_opens_full_screen(self):
        with tempfile.TemporaryDirectory() as directory:
            product = Path(directory) / "blowhorn"
            for name, text in PRODUCT.items():
                (product / name).parent.mkdir(parents=True, exist_ok=True)
                (product / name).write_text(text, encoding="utf-8")
            build = Path(directory) / "public-internal"
            replacement = f"github.com/blowhorn-ai/blowhorn -> {product}"
            with mock.patch.dict(os.environ, {"HUGO_MODULE_REPLACEMENTS": replacement}):
                result = run_hugo(["--source", str(ROOT), "--environment", "internal", "--destination", str(build)])
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            pages = check_internal_tables.check(build)
        self.assertEqual({p["path"]: p["tables"] for p in pages}, TABLES)
        self.assertEqual([(p["path"], p["problems"]) for p in pages if p["problems"]], [])


if __name__ == "__main__":
    unittest.main()
