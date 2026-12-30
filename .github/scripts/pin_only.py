#!/usr/bin/env python3
"""Whether this site.yml run only moves the download pin.

A release pins data/download.json on master and dispatches site.yml, and the download page is not
live until that run deploys. Such a run skips the site script tests and the two slow browser checks,
which read nothing the pin changes (site-check-pin).

It is a pin only when a person or a release job dispatched the run on master, the newest successful
site.yml run on master is an ancestor of HEAD, and data/download.json is the one file that differs
from it. Anything else, or any answer that cannot be read, takes the full checks.

Prints pin_only=true or pin_only=false, for $GITHUB_OUTPUT. Needs GH_TOKEN with actions: read and a
full checkout.
"""

import json
import os
import subprocess
import sys

PIN_FILE = "data/download.json"


def run(*args):
    return subprocess.run(args, capture_output=True, text=True, check=False)


def decide(env, run=run):
    """(pin_only, reason)."""
    if env.get("GITHUB_EVENT_NAME") != "workflow_dispatch" or env.get("GITHUB_REF") != "refs/heads/master":
        return False, "not a dispatch on master"
    listed = run("gh", "run", "list", "--workflow", "site.yml", "--branch", "master", "--status", "success",
                 "--limit", "20", "--json", "headSha,event")
    if listed.returncode != 0:
        return False, "the earlier runs could not be read"
    try:
        # A pull request run deploys nothing, so it proves nothing about what is live.
        base = next((r["headSha"] for r in json.loads(listed.stdout) if r["event"] != "pull_request"), None)
    except (ValueError, KeyError, TypeError):
        return False, "the earlier runs could not be read"
    if not base:
        return False, "no successful run on master"
    if run("git", "merge-base", "--is-ancestor", base, "HEAD").returncode != 0:
        return False, f"{base[:12]} is not an ancestor of HEAD"
    diff = run("git", "diff", "--name-only", "--no-renames", base, "HEAD")
    if diff.returncode != 0:
        return False, f"the diff from {base[:12]} could not be read"
    changed = diff.stdout.split()
    if changed != [PIN_FILE]:
        return False, f"{len(changed)} file(s) differ from {base[:12]}, not only {PIN_FILE}"
    return True, f"only {PIN_FILE} differs from {base[:12]}"


def main():
    pin_only, reason = decide(os.environ)
    print(f"pin-only: {reason}", file=sys.stderr)
    print(f"pin_only={'true' if pin_only else 'false'}")


if __name__ == "__main__":
    main()
