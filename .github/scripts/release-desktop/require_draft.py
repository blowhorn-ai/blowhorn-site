#!/usr/bin/env python3
"""Refuse to cut against a missing, unreadable, or already published release."""

import os
import subprocess
import sys


def main(env=None):
    env = os.environ if env is None else env
    tag, repo = env.get("SITE_TAG"), env.get("GITHUB_REPOSITORY")
    if not tag or not repo:
        print("Set SITE_TAG and GITHUB_REPOSITORY before checking the draft.", file=sys.stderr)
        return 1
    try:
        result = subprocess.run(
            ["gh", "release", "view", tag, "--repo", repo, "--json", "isDraft", "--jq", ".isDraft"],
            capture_output=True,
            text=True,
            check=False,
            timeout=30,
        )
        if result.returncode == 0 and result.stdout.strip() == "true":
            return 0
        if result.returncode == 0 and result.stdout.strip() == "false":
            print("The release is published and cannot take installers. Use an unpublished draft.", file=sys.stderr)
            return 1
    except (OSError, subprocess.TimeoutExpired):
        pass
    print("Could not confirm the release draft. Check the tag and repository access before cutting.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
