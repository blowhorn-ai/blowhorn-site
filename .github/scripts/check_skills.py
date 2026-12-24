#!/usr/bin/env python3
"""Fail if a fleet skill is committed here instead of loaded from koopverse/firstmate.

The skills the fleet writes live in one canonical place, koopverse/firstmate
(fleet/skills/), and reach every fleet machine as ~/.agents/skills/<name>
links (fleet/bin/fm-fleet-skills.sh). A repository commits only the
third-party skills pinned in skills-lock.json. Any other entry under
.agents/skills, .claude/skills or .cursor/skills is a stray copy that will
drift, so this check fails on it.

Usage: check_skills.py [REPO_ROOT]   (default: the current directory)
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

SKILL_DIRS = (".agents/skills", ".claude/skills", ".cursor/skills")
CANONICAL = "koopverse/firstmate fleet/skills/"


def allowed(root: Path) -> set[str]:
    """Skill names pinned in skills-lock.json (third-party skills)."""
    lock = root / "skills-lock.json"
    if not lock.is_file():
        return set()
    return set(json.loads(lock.read_text(encoding="utf-8")).get("skills", {}))


def tracked(root: Path) -> list[str]:
    out = subprocess.run(
        ["git", "ls-files", "-z", "--", *SKILL_DIRS],
        cwd=root,
        check=True,
        capture_output=True,
    ).stdout
    return [p for p in out.decode("utf-8").split("\0") if p]


def offenders(root: Path) -> list[str]:
    """Each committed skill entry whose name is not pinned in skills-lock.json."""
    ok = allowed(root)
    bad = set()
    for path in tracked(root):
        parts = path.split("/")
        if len(parts) < 3 or parts[2] not in ok:
            bad.add("/".join(parts[:3]))
    return sorted(bad)


def main(argv: list[str]) -> int:
    root = Path(argv[1] if len(argv) > 1 else ".").resolve()
    bad = offenders(root)
    if bad:
        print(f"Skills committed here instead of loaded from {CANONICAL}:", file=sys.stderr)
        for entry in bad:
            print(f"  {entry}", file=sys.stderr)
        print(
            f"Keep the one copy in {CANONICAL} and delete these. "
            "A third-party skill is allowed once it is pinned in skills-lock.json.",
            file=sys.stderr,
        )
        return 1
    print(f"skills: no fleet skill copies committed ({len(allowed(root))} locked third-party skills allowed)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
