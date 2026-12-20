#!/usr/bin/env python3
"""Fail if a table on the built internal site lacks the Maximize button.

Opens every built page under internal/ that holds a table in headless Chrome,
because a table written as raw HTML gets its button from
assets/js/cmp-table.js. For each table it fails when:

- no Maximize button sits above it, or the button is hidden while the table
  shows;
- pressing the button does not open the dialog with that table's visible rows;
- the dialog has no Full screen button.

A table inside another table's cell belongs to the outer one. Files under
DOWNLOADS are sources a page offers for download, not pages.

Usage: check_internal_tables.py [BUILD_DIR] (default public-internal), after
make site-internal-build. Chrome is found as check_docs_layout.py finds it.

Exit status: 0 when every table holds, 1 when one does not, 2 when the check
cannot run (no build, no page with a table, no Chrome, no harness result).
"""

from __future__ import annotations

import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from check_docs_layout import PROGRESS_PATH, RESULT_PATH, find_chrome, measure

# The break-even model's report templates, listed on the finance page as files.
DOWNLOADS = ("internal/finance/build/",)
# Chrome runs side by side, each with its share of the pages.
CHROMES = 4

HARNESS = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>internal tables</title></head>
<body style="margin:0">
<script>
const PAGES = __PAGES__;
const post = (path, data) => fetch(path, { method: "POST", body: JSON.stringify(data) });
const shown = (el) => el.getClientRects().length > 0;
const rows = (el) => [...el.querySelectorAll("tr")].filter(shown).length;
function check(doc) {
  const problems = [];
  // The page list comes from the source, so a page with no table in the DOM
  // lost them, to an unclosed raw-text tag such as <title> for one.
  const dialog = doc.getElementById("cmp-dialog");
  const tables = [...doc.querySelectorAll("table")].filter((t) => !t.parentElement.closest("table"));
  if (!tables.length) problems.push("the browser shows none of its tables");
  tables.forEach((table, i) => {
    const bad = (text) => problems.push("table " + (i + 1) + " of " + tables.length + ": " + text);
    const block = table.closest("[data-cmp-block]");
    const button = block && block.querySelector("[data-cmp-maximize]");
    if (!button) return bad("no Maximize button");
    if (!shown(table)) return;
    if (!shown(button)) return bad("its Maximize button is hidden");
    const want = rows(table);
    button.click();
    if (!dialog || !dialog.open) return bad("Maximize does not open the dialog");
    const copy = dialog.querySelector("table");
    const got = copy ? rows(copy) : 0;
    if (got !== want) bad("the dialog shows " + got + " of its " + want + " rows");
    const full = dialog.querySelector("[data-cmp-fs]");
    if (!full || !shown(full)) bad("the dialog has no Full screen button");
    dialog.close();
  });
  return { tables: tables.length, problems };
}
(async () => {
  try {
    const out = [];
    const f = document.createElement("iframe");
    f.style.cssText = "display:block;border:0;width:1440px;height:900px";
    document.body.appendChild(f);
    for (const path of PAGES) {
      await post("__PROGRESS__", { path, width: 1440, step: out.length + 1, total: PAGES.length });
      await new Promise((resolve) => { f.onload = resolve; f.src = path; });
      out.push({ path, ...check(f.contentDocument) });
    }
    await post("__RESULT__", { results: out });
  } catch (e) {
    await post("__RESULT__", { error: String(e && e.stack || e) });
  }
})();
</script>
</body></html>
"""


def table_pages(build_dir: Path) -> list[str]:
    """Every built internal page that holds a table, as a site path."""
    pages = []
    for html in sorted((build_dir / "internal").rglob("*.html")):
        path = html.relative_to(build_dir).as_posix()
        if not path.startswith(DOWNLOADS) and "<table" in html.read_text(encoding="utf-8", errors="replace"):
            pages.append("/" + path)
    return pages


def check(build_dir: Path) -> list[dict]:
    """One result per page: its path, how many tables it holds, its problems."""
    pages = table_pages(build_dir)
    if not pages:
        raise FileNotFoundError(f"no page with a table under {build_dir / 'internal'}: run make site-internal-build")
    chrome = find_chrome()

    def run(share: list[str]) -> list[dict]:
        harness = (
            HARNESS.replace("__PAGES__", json.dumps(share))
            .replace("__RESULT__", RESULT_PATH)
            .replace("__PROGRESS__", PROGRESS_PATH)
        )
        return measure(build_dir, share, chrome, harness.encode("utf-8"))

    shares = [pages[i::CHROMES] for i in range(min(CHROMES, len(pages)))]
    with ThreadPoolExecutor(len(shares)) as pool:
        results = [result for part in pool.map(run, shares) for result in part]
    return sorted(results, key=lambda result: result["path"])


def main(argv: list[str]) -> int:
    build_dir = Path(argv[0] if argv else "public-internal").resolve()
    try:
        results = check(build_dir)
    except (FileNotFoundError, RuntimeError) as err:
        print(f"check-internal-tables: {err}", file=sys.stderr)
        return 2
    problems = [f"{r['path']}: {problem}" for r in results for problem in r["problems"]]
    for problem in problems:
        print(problem, file=sys.stderr)
    if problems:
        print(f"check-internal-tables: {len(problems)} problem(s)", file=sys.stderr)
        return 1
    tables = sum(r["tables"] for r in results)
    print(f"check-internal-tables: all {tables} tables on {len(results)} internal pages open full screen")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
