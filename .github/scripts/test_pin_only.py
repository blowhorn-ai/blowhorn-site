#!/usr/bin/env python3
"""pin_only.py takes the short checks only when the download pin is the whole change."""

import json
import subprocess
import unittest

import pin_only

DISPATCH = {"GITHUB_EVENT_NAME": "workflow_dispatch", "GITHUB_REF": "refs/heads/master"}


def world(changed="data/download.json\n", runs=None, listed=0, ancestor=0):
    runs = [{"headSha": "a" * 40, "event": "push"}] if runs is None else runs

    def run(*args):
        if args[0] == "gh":
            return subprocess.CompletedProcess(args, listed, json.dumps(runs), "")
        if args[1] == "merge-base":
            return subprocess.CompletedProcess(args, ancestor, "", "")
        return subprocess.CompletedProcess(args, 0, changed, "")

    return run


class PinOnly(unittest.TestCase):
    def test_a_dispatch_that_moves_only_the_pin(self):
        self.assertTrue(pin_only.decide(DISPATCH, world())[0])

    def test_everything_else_takes_the_full_checks(self):
        cases = {
            "another file": world(changed="data/download.json\nhugo.toml\n"),
            "nothing changed": world(changed=""),
            "no successful run": world(runs=[]),
            "only pull request runs": world(runs=[{"headSha": "a" * 40, "event": "pull_request"}]),
            "runs unreadable": world(listed=1),
            "not an ancestor": world(ancestor=1),
        }
        for name, run in cases.items():
            with self.subTest(name):
                self.assertFalse(pin_only.decide(DISPATCH, run)[0])

    def test_a_push_or_another_branch_takes_the_full_checks(self):
        for env in ({**DISPATCH, "GITHUB_EVENT_NAME": "push"}, {**DISPATCH, "GITHUB_REF": "refs/heads/x"}):
            self.assertFalse(pin_only.decide(env, world())[0])


if __name__ == "__main__":
    unittest.main()
