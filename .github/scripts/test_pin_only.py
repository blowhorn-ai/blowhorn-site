#!/usr/bin/env python3
"""pin_only.py takes the short checks only when the download pin is the whole change."""

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

import pin_only

DISPATCH = {"GITHUB_EVENT_NAME": "workflow_dispatch", "GITHUB_REF": "refs/heads/master"}


def site_run(sha, **over):
    return {"headSha": sha, "event": "push", "workflowName": "site.yml", "headBranch": "master",
            "status": "success", **over}


class PinOnly(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name)
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
                        GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.com",
                        GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.com")
        self.git("init", "-q")
        self.base = self.commit("data/download.json", "hugo.toml")

    def git(self, *args):
        return subprocess.run(("git", *args), cwd=self.repo, env=self.env, capture_output=True, text=True,
                              check=True).stdout.strip()

    def commit(self, *paths):
        for name in paths:
            path = self.repo / name
            path.parent.mkdir(exist_ok=True)
            with path.open("a") as file:
                file.write("change\n")
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", "change")
        return self.git("rev-parse", "HEAD")

    def decide(self, runs, env=DISPATCH, listed=0):
        """runs is the whole history, newest first; the fake gh filters it as `gh run list` does."""

        def run(*args):
            if args[0] != "gh":
                return subprocess.run(args, cwd=self.repo, env=self.env, capture_output=True, text=True,
                                      check=False)
            flags = dict(zip(args[3::2], args[4::2]))
            keys = {"--workflow": "workflowName", "--branch": "headBranch", "--status": "status"}
            found = [r for r in runs if all(r[key] == flags[flag] for flag, key in keys.items() if flag in flags)]
            fields = flags["--json"].split(",")
            shown = [{f: r[f] for f in fields} for r in found[:int(flags.get("--limit", 20))]]
            return subprocess.CompletedProcess(args, listed, json.dumps(shown), "")

        return pin_only.decide(env, run)[0]

    def test_a_dispatch_that_moves_only_the_pin(self):
        self.commit("data/download.json")
        self.assertTrue(self.decide([site_run(self.base)]))

    def test_the_newest_green_run_is_the_base(self):
        self.commit("hugo.toml")
        green = self.commit("data/download.json")
        self.commit("data/download.json")
        self.assertTrue(self.decide([site_run(green), site_run(self.base)]))

    def test_an_untested_commit_before_the_pin_takes_the_full_checks(self):
        untested = self.commit("hugo.toml")
        self.commit("data/download.json")
        proves_nothing = {
            "failed run": {"status": "failure"},
            "another branch": {"headBranch": "x"},
            "another workflow": {"workflowName": "workflow-checks.yml"},
            "pull request run": {"event": "pull_request"},
        }
        for name, over in proves_nothing.items():
            with self.subTest(name):
                self.assertFalse(self.decide([site_run(untested, **over), site_run(self.base)]))

    def test_a_green_commit_that_is_not_an_ancestor_takes_the_full_checks(self):
        self.git("checkout", "-q", "-b", "side")
        side = self.commit()
        self.git("checkout", "-q", "-")
        self.commit("data/download.json")
        self.assertFalse(self.decide([site_run(side)]))

    def test_nothing_changed_takes_the_full_checks(self):
        self.assertFalse(self.decide([site_run(self.base)]))

    def test_no_usable_run_history_takes_the_full_checks(self):
        self.commit("data/download.json")
        self.assertFalse(self.decide([]))
        self.assertFalse(self.decide([site_run(self.base)], listed=1))

    def test_a_push_or_another_branch_takes_the_full_checks(self):
        self.commit("data/download.json")
        for env in ({**DISPATCH, "GITHUB_EVENT_NAME": "push"}, {**DISPATCH, "GITHUB_REF": "refs/heads/x"}):
            self.assertFalse(self.decide([site_run(self.base)], env=env))


if __name__ == "__main__":
    unittest.main()
