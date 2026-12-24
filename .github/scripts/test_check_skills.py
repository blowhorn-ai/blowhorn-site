"""Tests for check_skills.py: only skills pinned in skills-lock.json may be committed."""

from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

import check_skills


def repo_with(files: dict[str, str], lock: list[str] | None = None) -> Path:
    root = Path(tempfile.mkdtemp())
    subprocess.run(["git", "init", "-q"], cwd=root, check=True)
    if lock is not None:
        files = {**files, "skills-lock.json": json.dumps({"version": 1, "skills": {n: {} for n in lock}})}
    for rel, body in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")
    subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    return root


class CheckSkillsTest(unittest.TestCase):
    def test_locked_third_party_skill_passes(self) -> None:
        root = repo_with({".agents/skills/gh-axi/SKILL.md": "x"}, lock=["gh-axi"])
        self.assertEqual(check_skills.offenders(root), [])
        self.assertEqual(check_skills.main(["check_skills.py", str(root)]), 0)

    def test_fleet_skill_copy_fails_in_every_skill_dir(self) -> None:
        root = repo_with(
            {
                ".agents/skills/ux-audit/SKILL.md": "x",
                ".claude/skills/brand-identity-review/SKILL.md": "x",
                ".cursor/skills/verify/SKILL.md": "x",
            },
            lock=["gh-axi"],
        )
        self.assertEqual(
            check_skills.offenders(root),
            [
                ".agents/skills/ux-audit",
                ".claude/skills/brand-identity-review",
                ".cursor/skills/verify",
            ],
        )
        self.assertEqual(check_skills.main(["check_skills.py", str(root)]), 1)

    def test_no_lock_file_allows_nothing(self) -> None:
        root = repo_with({".agents/skills/gh-axi/SKILL.md": "x"})
        self.assertEqual(check_skills.offenders(root), [".agents/skills/gh-axi"])

    def test_product_skills_outside_agent_dirs_are_ignored(self) -> None:
        root = repo_with({"skills/blowhorn/SKILL.md": "x", "plugins/claude/skills/blowhorn/SKILL.md": "x"})
        self.assertEqual(check_skills.offenders(root), [])


if __name__ == "__main__":
    unittest.main()
