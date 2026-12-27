#!/usr/bin/env python3
"""Per-case test results of one suite run, for the internal quality dashboard (blowhorn#4592).

Reads libtest output (``cargo test``) or vitest's JSON report (the desktop app) and writes one JSON document: the run's
identity, counts per test target, and every case with its outcome. Test names are
private product information, so this public repository only ever uploads the
document as age ciphertext (run.py); ``collect.py`` decrypts it on a maintainer's
machine and files it in the private product repository.
"""

from __future__ import annotations

import re
import json
from datetime import datetime, timezone

SCHEMA = 1
ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
RUNNING = re.compile(r"^\s*Running .*\((?:[^()]*[\\/])?deps[\\/]([A-Za-z0-9_]+)-[0-9a-f]+(?:\.exe)?\)\s*$")
DOCTESTS = re.compile(r"^\s*Doc-tests ([A-Za-z0-9_-]+)\s*$")
CASE = re.compile(r"^test (.+?) \.\.\. (ok|FAILED|ignored)(?:, .*)?\s*$")
TOTAL = re.compile(r"^test result: (?:ok|FAILED)\. (\d+) passed; (\d+) failed; (\d+) ignored;")
OUTCOME = {"ok": "pass", "FAILED": "fail", "ignored": "ignored"}


def parse_cargo(text: str) -> tuple[list[dict], list[list[str]]]:
    """(targets, cases). A target's counts come from its own ``test result:`` line."""
    targets: list[dict] = []
    cases: list[list[str]] = []
    target = "unknown"
    for line in ANSI.sub("", text).splitlines():
        if match := RUNNING.match(line):
            target = match.group(1)
        elif match := DOCTESTS.match(line):
            target = f"doc:{match.group(1)}"
        elif match := CASE.match(line):
            cases.append([target, match.group(1), OUTCOME[match.group(2)]])
        elif match := TOTAL.match(line):
            passed, failed, ignored = (int(match.group(i)) for i in (1, 2, 3))
            if passed or failed or ignored:
                targets.append({"name": target, "passed": passed, "failed": failed, "ignored": ignored})
    return targets, cases


VITEST = {"passed": "pass", "failed": "fail"}  # skipped, pending and todo count as ignored


def parse_vitest(text: str) -> tuple[list[dict], list[list[str]]]:
    """(targets, cases) from vitest's JSON report; a target is one test file under desktop/.

    A report that is missing or unreadable (the run stopped before the tests) gives nothing.
    """
    try:
        files = json.loads(text)["testResults"]
    except (ValueError, KeyError, TypeError):
        return [], []
    targets: list[dict] = []
    cases: list[list[str]] = []
    for file in files:
        path = str(file.get("name", "")).replace("\\", "/")
        target = "desktop:" + path.rsplit("/desktop/", 1)[-1]
        found = [[target, str(case.get("fullName", "")), VITEST.get(case.get("status"), "ignored")]
                 for case in file.get("assertionResults", [])]
        if not found and file.get("status") == "failed":
            found = [[target, "the test file did not load", "fail"]]
        cases += found
        outcomes = [case[2] for case in found]
        targets.append({"name": target, "passed": outcomes.count("pass"), "failed": outcomes.count("fail"),
                        "ignored": outcomes.count("ignored")})
    return targets, cases


def document(text: str, *, platform: str, suite: str, commit: str, status: int, url: str,
             scope: list[str], at: datetime | None = None) -> dict:
    targets, cases = (parse_vitest if suite == "desktop-tests" else parse_cargo)(text)
    counts = {key: sum(t[key] for t in targets) for key in ("passed", "failed", "ignored")}
    if status == 0:
        result = "passed"
    elif counts["failed"] or (suite == "desktop-tests" and cases):  # desktop: typecheck, lint or build failed
        result = "failed"
    else:
        result = "did-not-run"  # the build or the runner failed before a case could fail
    return {
        "schema": SCHEMA,
        "at": (at or datetime.now(timezone.utc)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "platform": platform,
        "suite": suite,
        "commit": commit,
        "result": result,
        "url": url,
        "scope": scope,
        "counts": counts,
        "targets": targets,
        "failed": [f"{t}::{n}" for t, n, o in cases if o == "fail"],
        "cases": cases,
    }
