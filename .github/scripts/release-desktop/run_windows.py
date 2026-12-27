#!/usr/bin/env python3
"""Start build-windows.yml as its own run for a desktop cut, wait for it, and report its run id.

cut-desktop-release.yml's windows job. The Windows signing secrets live in the
windows-preview-signing environment, and a run that *calls* build-windows.yml
reaches them only by inheriting every secret, which the cut must not do. A
dispatched run reads its own environment, so nothing is passed to it but the
product commit and the version.

The job succeeds only when that run does. The run id is written as soon as it is
known; release-desktop/stage_cut_windows.py checks the run again before it
attaches anything.

Env: PRODUCT_REF (40-character SHA), VERSION (X.Y.Z), GH_TOKEN (actions: write),
GITHUB_REPOSITORY, GITHUB_OUTPUT.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time

WORKFLOW = "build-windows.yml"
REF = re.compile(r"[0-9a-f]{40}")
VERSION = re.compile(r"\d+\.\d+\.\d+(?:-[0-9A-Za-z.]+)?")
FIND_TRIES, POLL_SECONDS = 30, 30
READ_ERRORS = 10


class CutWindowsError(Exception):
    pass


def gh(*args: str) -> str:
    done = subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8")
    if done.returncode != 0:
        raise CutWindowsError(f"gh {' '.join(args[:2])} failed: {done.stderr.strip()[:300]}")
    return done.stdout


def runs(repo: str) -> list[dict]:
    return json.loads(gh("run", "list", "--repo", repo, "--workflow", WORKFLOW, "--branch", "master",
                         "--event", "workflow_dispatch", "--limit", "30", "--json", "databaseId,displayTitle"))


def run(env: dict, sleep=time.sleep) -> str:
    ref, version = env.get("PRODUCT_REF", ""), env.get("VERSION", "")
    repo = env.get("GITHUB_REPOSITORY", "")
    if not REF.fullmatch(ref) or not VERSION.fullmatch(version) or not repo:
        raise CutWindowsError("PRODUCT_REF (40-character SHA), VERSION (X.Y.Z) and GITHUB_REPOSITORY are required")
    title = f"Build Windows preview {version} {ref}"
    before = {item["databaseId"] for item in runs(repo)}
    gh("workflow", "run", WORKFLOW, "--repo", repo, "--ref", "master", "-f", f"ref={ref}", "-f", f"version={version}")

    for _ in range(FIND_TRIES):
        sleep(5)
        new = [item["databaseId"] for item in runs(repo)
               if item["databaseId"] not in before and item["displayTitle"] == title]
        if new:
            run_id = str(min(new))
            break
    else:
        raise CutWindowsError(f"dispatched {WORKFLOW} but no run named '{title}' appeared")
    print(f"windows: waiting for https://github.com/{repo}/actions/runs/{run_id}", flush=True)
    if env.get("GITHUB_OUTPUT"):
        with open(env["GITHUB_OUTPUT"], "a", encoding="utf-8") as out:
            out.write(f"run_id={run_id}\n")

    errors = 0
    while True:  # the job's timeout-minutes bounds the wait
        try:
            state = json.loads(gh("run", "view", run_id, "--repo", repo, "--json", "status,conclusion"))
            errors = 0
        except CutWindowsError:
            errors += 1
            if errors >= READ_ERRORS:
                raise
        else:
            if state["status"] == "completed":
                if state["conclusion"] != "success":
                    raise CutWindowsError(f"run {run_id} concluded {state['conclusion']!r}")
                return run_id
        sleep(POLL_SECONDS)


def main() -> int:
    try:
        run(dict(os.environ))
    except CutWindowsError as error:
        print(f"::error::windows: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
