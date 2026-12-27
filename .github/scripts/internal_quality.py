#!/usr/bin/env python3
"""Build the internal quality dashboard pages (blowhorn#4592).

Input: the recorded results (the product repository's ``test-results`` branch,
filed by product-ci/collect.py) and the product's registries. Output: Hugo pages
that the internal build mounts under build-release/quality-dashboard/, and
test-map.json, which the feature index reads for its Tests column. No page is
committed anywhere. Missing data renders as "No data", never as a failed build.
"""

from __future__ import annotations

import argparse
import gzip
import json
import re
import shutil
from collections import defaultdict
from fnmatch import fnmatch
from datetime import datetime, timedelta, timezone
from pathlib import Path

PLATFORMS = (("macos", "Mac"), ("windows", "Windows"), ("linux", "Linux"))
STALE_HOURS = 48  # product-ci/collect.py redeploys when a platform crosses it
HISTORY = 12
MARK = {"pass": "✅", "fail": "❌", "ignored": "⏭️"}
BASE = "/internal/engineering/build-release/quality-dashboard/"
REPO = "https://github.com/blowhorn-ai/blowhorn"


def md(text: str) -> str:
    return re.sub(r"([\\`*_{}\[\]<>|#~])", r"\\\1", " ".join(str(text).split()))


def code(text: str) -> str:
    return "`" + str(text).replace("`", "'").replace("|", "\\|") + "`"


def prose(text: str) -> str:
    """A doc comment's sentence: balanced backticks stay code, everything else is literal."""
    parts = " ".join(str(text).split()).split("`")
    if len(parts) % 2 == 0:
        return md(text)
    return "".join(code(p) if i % 2 else re.sub(r"([\\*_{}\[\]<>|#~])", r"\\\1", p) for i, p in enumerate(parts))


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "unknown"


def when(at: str) -> str:
    return f"{at[:10]} {at[11:16]} UTC"


def table(head: list[str], rows: list[list[str]]) -> str:
    if not rows:
        return "No data.\n"
    lines = ["| " + " | ".join(head) + " |", "|" + " --- |" * len(head)]
    lines += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(lines) + "\n"


def page(path: Path, title: str, description: str, body: str, weight: int = 10) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    front = json.dumps({"title": title, "linkTitle": title, "description": description,
                        "weight": weight, "layout": "internal", "edit_link": False}, indent=1)
    path.write_text(f"{front}\n\n> **Internal only.** A view, never a gate.\n\n{body}", "utf-8")


def load(results: Path) -> tuple[list[dict], dict, list[dict], list[str]]:
    runs, problems = [], []
    for file in sorted(results.glob("runs/**/*.json.gz")):
        try:
            run = json.loads(gzip.decompress(file.read_bytes()))
            assert run["schema"] == 1 and run["platform"] in dict(PLATFORMS)
            runs.append(run)
        except Exception:  # noqa: BLE001 - a bad file is listed, never fatal
            problems.append(file.name)
    runs.sort(key=lambda r: r["at"])

    def read(name: str, default):
        try:
            return json.loads(gzip.decompress((results / name).read_bytes()))
        except FileNotFoundError:
            return default
        except Exception:  # noqa: BLE001
            problems.append(name)
            return default

    return runs, read("catalog.json.gz", {"suites": {}, "about": {}}), read("gate.json.gz", []), problems


class Model:
    def __init__(self, runs: list[dict], catalog: dict):
        self.runs = runs
        self.about = catalog.get("about", {})
        self.suites = catalog.get("suites", {})
        # (target, case) -> platform -> [(at, outcome)], oldest first
        self.history: dict = defaultdict(lambda: defaultdict(list))
        # (target, case) -> platform -> newest outcome on master; a branch run never makes a case "failing now"
        self.current: dict = defaultdict(dict)
        for run in runs:
            for target, name, outcome in run.get("cases", []):
                self.history[(target, name)][run["platform"]].append((run["at"], outcome))
                if run.get("on_master", True):
                    self.current[(target, name)][run["platform"]] = outcome

    def info(self, key: tuple[str, str]) -> tuple[str, str]:
        """(source file, what it tests)."""
        entry = self.about.get(f"{key[0]}::{key[1]}")
        sentence = key[1].split("::")[-1].replace("_", " ")
        if not entry:
            return "", sentence
        return entry[0], entry[1] or sentence

    def cell(self, key, platform: str) -> str:
        seen = self.history[key].get(platform)
        if not seen:
            return "-"
        return "".join(MARK[o] for _, o in seen[-HISTORY:])

    def case_rows(self, keys) -> list[list[str]]:
        def order(key):
            failing = any(h and h[-1][1] == "fail" for h in self.history[key].values())
            return (not failing, key)

        rows = []
        for key in sorted(keys, key=order):
            file, about = self.info(key)
            # Plain text with break points: a code span never wraps, and pushed the results off screen.
            name = md(key[1]).replace("::", "::\u200b").replace("\\_", "\\_\u200b")
            if file:
                name = f"[{name}]({REPO}/blob/master/{file})"
            rows.append([name] + [self.cell(key, p) for p, _ in PLATFORMS] + [prose(about)])
        return rows


CASE_HEAD = ["Case"] + [label for _, label in PLATFORMS] + ["What it tests"]


def summary(run: dict | None) -> str:
    if run is None:
        return "No run recorded"
    counts = run.get("counts", {})
    verdict = {"passed": "✅ Passed", "failed": "❌ Failed", "did-not-run": "⚠️ Did not build, or stopped before the tests"}.get(run["result"], run["result"])
    return (f"{verdict}: {counts.get('passed', 0)} passed, {counts.get('failed', 0)} failed, "
            f"{counts.get('ignored', 0)} ignored")


def build(results: Path, product: Path, out: Path, assets: Path, now: datetime | None = None) -> int:
    runs, catalog, gate, problems = load(results)
    model = Model(runs, catalog)
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    def newest(platform: str, suite: str) -> dict | None:
        return next((r for r in reversed(runs)
                     if r["platform"] == platform and r.get("suite", "cargo-test") == suite), None)

    latest = {p: newest(p, "cargo-test") for p, _ in PLATFORMS}
    desktop = {p: newest(p, "desktop-tests") for p, _ in PLATFORMS}

    # ---- overview: the three platforms side by side -------------------------
    head = [""] + [label for _, label in PLATFORMS]
    rows = [["**Latest recorded run**"] + [summary(latest[p]) for p, _ in PLATFORMS]]
    rows.append(["When"] + [when(latest[p]["at"]) if latest[p] else "-" for p, _ in PLATFORMS])
    rows.append(["Commit"] + [f"[`{latest[p]['commit'][:10]}`]({REPO}/commit/{latest[p]['commit']})" if latest[p] else "-" for p, _ in PLATFORMS])
    rows.append(["CI run"] + [f"[open]({latest[p]['url']})" if latest[p] and latest[p].get("url") else "-" for p, _ in PLATFORMS])
    rows.append(["Desktop app tests"] + [f"{summary(desktop[p])}, {when(desktop[p]['at'])}" if desktop[p] else "Not recorded"
                                         for p, _ in PLATFORMS])
    gate_run = {p: newest(p, "gate") for p, _ in PLATFORMS}
    rows.append(["Latest merge-gate run (only the suites that change needed)"] + [
        f"{summary(gate_run[p])}, {when(gate_run[p]['at'])}{'' if gate_run[p].get('on_master') else ', on a branch'}"
        if gate_run[p] else "Not recorded" for p, _ in PLATFORMS])
    rows.append(["Runs recorded"] + [f"[{sum(r['platform'] == p for r in runs)}]({BASE}runs/{p}/)" for p, _ in PLATFORMS])
    body = table(head, rows)
    silent = [label for p, label in PLATFORMS if latest[p] and latest[p]["result"] == "did-not-run"]
    if silent:
        body = (f"**⚠️ The newest {' and '.join(silent)} run did not build or stopped before the tests. "
                "Nothing was tested there in that run.**\n\n" + body)

    limit = ((now or datetime.now(timezone.utc)) - timedelta(hours=STALE_HOURS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    old = [f"{label} {name} ({when(run['at'])})" for p, label in PLATFORMS
           for name, run in (("engine", latest[p]), ("desktop app", desktop[p])) if run and run["at"] < limit]
    if old:
        body = f"**⚠️ Stale: no newer run than {STALE_HOURS} hours for {'; '.join(old)}.**\n\n" + body

    failing = [k for k, v in model.current.items() if "fail" in v.values()]
    body += f"\n## Failing now ({len(failing)})\n\n"
    body += table(CASE_HEAD, model.case_rows(failing)) if failing else ("No recorded case is failing in its latest run.\n" if model.history else "No cases recorded yet.\n")

    targets = sorted({t for t, _ in model.history})
    rows = []
    for target in targets:
        row = [f"[{code(target)}]({BASE}targets/{slug(target)}/)"]
        for p, _ in PLATFORMS:
            last = [v[p] for k, v in model.current.items() if k[0] == target and p in v]
            if not last:
                branch = any(k[0] == target and h.get(p) for k, h in model.history.items())
                row.append("Branch runs only" if branch else "Not recorded")
                continue
            failed = last.count("fail")
            row.append(f"{'❌' if failed else '✅'} {last.count('pass')} passed" + (f", {failed} failed" if failed else ""))
        rows.append(row)
    body += "\n## Test targets (open one for its cases)\n\n" + (table(["Target"] + head[1:], rows) if rows else "No cases recorded yet.\n")

    # ---- merge-gate suites: suite-level history -----------------------------
    by_suite: dict = defaultdict(lambda: defaultdict(list))
    for row in gate:
        by_suite[row["suite"]][row["os"]].append(row)
    rows = []
    for name in sorted(by_suite):
        cells = [f"[{code(name)}]({BASE}suites/{slug(name)}/)"]
        for p, _ in PLATFORMS:
            seen = by_suite[name].get(p, [])
            cells.append(f"{''.join('✅' if r['ok'] else '❌' for r in seen[-HISTORY:])} {seen[-1]['at'][:10]}" if seen else "No data")
        rows.append(cells)
        history = [[when(r["at"]), dict(PLATFORMS).get(r["os"], r["os"]), "✅ green" if r["ok"] else "❌ red",
                    code(r["commit"]), str(r.get("ran", "")), md(", ".join(r.get("cases", [])))]
                   for r in sorted((r for v in by_suite[name].values() for r in v), key=lambda r: r["at"], reverse=True)]
        about = catalog.get("suites", {}).get(name, {}).get("about", "")
        page(out / "suites" / slug(name) / "index.md", f"Suite {name}", about or f"History of the {name} suite.",
             table(["When", "Platform", "Result", "Commit", "Cases run", "Failed cases"], history))
    body += f"\n## Merge-gate suites (last {HISTORY} runs per platform, newest right)\n\n" + table(["Suite"] + head[1:], rows)
    body += f"\n## Registries\n\n- [Features and their tests](/internal/features/) (Tests column)\n- [Actions and their tests]({BASE}actions/)\n"
    body += ("\n## Recording\n\nEvery Windows and Linux Product CI run records each case, the Linux desktop app's included, "
             "and both start on their own for a new product tip. A maintainer's machine files new results every 30 minutes. "
             "A recording merge-gate run (`make tests-suites-run RECORD=1`) on any machine, Macs included, adds its cases too. "
             "Branch runs show in case history but never under Failing now. Bare `make` or `cargo test` runs are not recorded. "
             "Windows covers only the crates the Windows build ships, and no desktop app tests.\n")
    if problems:
        body += "\n## Data problems\n\n" + "".join(f"- {code(p)} could not be read.\n" for p in problems)
    page(out / "_index.md", "Quality dashboard", "Test results on Mac, Windows and Linux, down to each case.", body, weight=1)

    page(out / "suites" / "_index.md", "Gate suites", "Suite history.", "Open a suite from the dashboard.\n")
    page(out / "targets" / "_index.md", "Test targets", "Cases by test target.", "Open a target from the dashboard.\n")
    for target in targets:
        keys = [k for k in model.history if k[0] == target]
        page(out / "targets" / slug(target) / "index.md", f"Target {target}", f"Every case in {target}, failing first.",
             f"Last {HISTORY} runs per platform, newest right. ✅ pass, ❌ fail, ⏭️ ignored.\n\n" + table(CASE_HEAD, model.case_rows(keys)))

    page(out / "runs" / "_index.md", "Run history", "Every recorded run.", "Open a platform from the dashboard.\n")
    for p, label in PLATFORMS:
        rows = [[when(r["at"]), code(r["commit"][:10]), md(r.get("suite", "") + ("" if r.get("on_master", True) else " (branch)")), summary(r),
                 md(", ".join(r.get("failed", [])[:30])), f"[open]({r['url']})" if r.get("url") else "-"]
                for r in reversed(runs) if r["platform"] == p]
        page(out / "runs" / p / "index.md", f"{label} runs", f"Every recorded {label} run.",
             table(["When", "Commit", "Suite", "Result", "Failed cases", "CI run"], rows))

    # ---- registries ----------------------------------------------------------
    files: dict = defaultdict(list)
    for key in model.history:
        file, _ = model.info(key)
        if file:
            files[file].append(key)

    def registry_page(folder: str, ident: str, title: str, suites: list[str], keys: list) -> None:
        body = "Gate suites: " + (", ".join(f"[{code(s)}]({BASE}suites/{slug(s)}/)" for s in suites) or "none") + ".\n\n"
        body += ("Cases are matched by source file: those defined in the files this entry names, or beside them "
                 "under the same name.\n\n")
        body += table(CASE_HEAD, model.case_rows(keys)) if keys else "No recorded case matches these files.\n"
        page(out / folder / slug(ident) / "index.md", title, f"Tests covering {ident}.", body)

    def suites_for(paths: list[str]) -> list[str]:
        return sorted(n for n, s in model.suites.items() if n != "engine-unit" and
                      any(fnmatch(path, g.replace("**", "*")) for path in paths for g in s.get("sources", [])))

    def cases_for(paths: list[str]) -> list:
        stems = [p[:-3] for p in paths if p.endswith(".rs")]
        return sorted({k for f, keys in files.items() for stem in stems
                       if f == stem + ".rs" or f.startswith((stem + "/", stem + "_")) for k in keys})

    test_map = {}
    try:
        features = json.loads((product / "schemas/data/platform-capabilities.json").read_text("utf-8"))["features"]
    except (OSError, ValueError, KeyError):
        features = {"families": []}
    page(out / "features" / "_index.md", "Tests by feature", "Open a feature from the feature index.",
         "Open a feature's Tests link on [the feature index](/internal/features/).\n")
    for family in features.get("families", []):
        for feature in family.get("features", []):
            paths = [p for p in feature.get("source", []) if not p.startswith("blowhorn-mcp:")]
            suites, keys = suites_for(paths), cases_for(paths)
            registry_page("features", feature["id"], f"Tests: {feature['name']}", suites, keys)
            test_map[feature["id"]] = {"url": f"{BASE}features/{slug(feature['id'])}/", "suites": len(suites), "cases": len(keys)}

    try:
        activities = json.loads((product / "schemas/data/activities.json").read_text("utf-8"))
    except (OSError, ValueError):
        activities = {}
    rows = []
    for ident, entry in activities.items():
        if ident.startswith("$") or not isinstance(entry, dict):
            continue
        suites = sorted(n for n, s in model.suites.items() if ident in s.get("commands", []))
        paths = [f for f in files if f.startswith("engine/rust/cli/src/native/") and
                 re.match(rf"{re.escape(ident)}([_/.]|$)", f.removeprefix("engine/rust/cli/src/native/"))]
        keys = sorted({k for f in paths for k in files[f]})
        registry_page("actions", ident, f"Tests: {entry.get('label', ident)}", suites, keys)
        link = f"{BASE}actions/{slug(ident)}/"
        rows.append([code(ident), md(entry.get("label", "")), md(entry.get("tip", "")),
                     f"[{len(keys)} case{'s' * (len(keys) != 1)}, {len(suites)} suite{'s' * (len(suites) != 1)}]({link})"])
    page(out / "actions" / "_index.md", "Actions and their tests", "The activity catalog, with the tests covering each action.",
         table(["Action", "Label", "What it does", "Tests"], rows))

    assets.parent.mkdir(parents=True, exist_ok=True)
    assets.write_text(json.dumps(test_map), "utf-8")
    print(f"internal-quality: {len(runs)} runs, {len(model.history)} cases, {len(gate)} gate rows, {len(problems)} unreadable")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    for name in ("results", "product", "out", "assets"):
        parser.add_argument(f"--{name}", required=True, type=Path)
    args = parser.parse_args(argv)
    return build(args.results, args.product, args.out, args.assets)


if __name__ == "__main__":
    raise SystemExit(main())
