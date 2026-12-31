"""The quality dashboard builds from recorded runs, and says so when there is nothing."""

import gzip
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

import internal_quality

sys.path.insert(0, str(Path(__file__).resolve().parent / "product-ci"))
import collect  # noqa: E402


def pack(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(gzip.compress(json.dumps(value).encode()))


class DashboardTest(unittest.TestCase):
    def build(self, runs, now=datetime(2026, 12, 3, tzinfo=timezone.utc)):
        tmp = Path(tempfile.mkdtemp())
        results, product = tmp / "results", tmp / "product"
        (product / "schemas/data").mkdir(parents=True)
        (product / "schemas/data/platform-capabilities.json").write_text(json.dumps({"features": {"families": [
            {"features": [{"id": "sign-in", "name": "Sign in", "source": ["engine/rust/core/src/auth.rs"]}]}]}}))
        (product / "schemas/data/activities.json").write_text(json.dumps({"post": {"label": "Post"}}))
        for number, run in enumerate(runs):
            pack(results / "runs" / f"{number}.json.gz", run)
        pack(results / "catalog.json.gz", {"suites": {}, "about": {
            "core::auth::tests::signs_in": ["engine/rust/core/src/auth.rs", "A good password signs in."]}})
        internal_quality.build(results, product, tmp / "out", tmp / "assets/test-map.json", now)
        return tmp

    def run_doc(self, at, outcome):
        return {"schema": 1, "at": at, "platform": "windows", "commit": "a" * 40, "result": "passed", "url": "",
                "counts": {"passed": 1}, "cases": [["core", "auth::tests::signs_in", outcome]]}

    def test_a_case_drills_down_with_what_it_tests_and_its_history(self):
        tmp = self.build([self.run_doc("2026-12-01T00:00:00Z", "fail"), self.run_doc("2026-12-02T00:00:00Z", "pass")])
        page = (tmp / "out/targets/core/index.md").read_text("utf-8")
        self.assertIn("A good password signs in.", page)
        self.assertIn("[✅ 1/2 · healthy since Dec 2 (1 run)](", page)
        self.assertIn("history/?t=core&c=auth%3A%3Atests%3A%3Asigns_in)", page)
        runs = json.loads((tmp / "assets/history/core.json").read_text("utf-8"))
        self.assertEqual([o for _, o in runs["cases"]["auth::tests::signs_in"]["results"]], ["fail", "pass"])
        self.assertEqual(json.loads((tmp / "assets/test-map.json").read_text())["sign-in"]["cases"], 1)

    def test_the_trend_takes_the_last_ten_records_and_counts_ignored_ones_apart(self):
        seen = [(f"2026-12-{n:02d}T00:00:00Z", "pass" if n < 5 else "fail") for n in range(1, 13)]
        self.assertEqual(internal_quality.trend(seen), "❌ 2/10 · failing since Dec 5 (8 runs)")
        seen = [("2026-12-01T00:00:00Z", "pass")] * 5 + [(f"2026-12-{n:02d}T00:00:00Z", "ignored") for n in range(2, 12)]
        self.assertEqual(internal_quality.trend(seen), "⏭️ 0/10, 10 ignored · ignored since Dec 2 (10 runs)")

    def test_a_case_that_expired_starts_a_new_streak_and_keeps_its_history(self):
        def full(n, names):
            return {"schema": 1, "at": f"2026-12-0{n}T00:00:00Z", "platform": "linux", "commit": "a" * 40,
                    "result": "passed", "url": "", "master_seq": n, "counts": {"passed": len(names)},
                    "cases": [["core", name, "pass"] for name in names]}
        tmp = self.build([full(1, ["x", "y"]), full(2, ["y"]), full(3, ["x", "y"])])
        self.assertIn("2/2 · healthy since Dec 3 (1 run)", (tmp / "out/targets/core/index.md").read_text("utf-8"))
        history = json.loads((tmp / "assets/history/core.json").read_text("utf-8"))
        self.assertEqual(len(history["cases"]["x"]["results"]), 2)

    def test_two_targets_with_one_slug_keep_separate_histories(self):
        run = self.run_doc("2026-12-01T00:00:00Z", "pass")
        run["cases"] = [["a_b", "same", "pass"], ["a-b", "same", "fail"]]
        tmp = self.build([run])
        files = sorted((tmp / "assets/history").glob("a-b-*.json"))
        self.assertEqual(len(files), 2)
        outcomes = [json.loads(f.read_text("utf-8"))["cases"]["same"]["results"] for f in files]
        self.assertEqual(sorted(o[0][1] for o in outcomes), ["fail", "pass"])
        self.assertEqual(len(list((tmp / "out/targets").glob("a-b-*"))), 2)

    def test_only_a_verified_commit_and_a_recording_workflow_are_linked(self):
        link = internal_quality.commit_link
        full = "b" * 40
        self.assertNotIn("](", link("b" * 8, {}))
        self.assertIn(f"/commit/{full})", link("b" * 8, {"b" * 8: full}))
        self.assertNotIn("](", link("b" * 8, {"b" * 8: "c" * 40}))
        self.assertEqual(link("x`](y){{<", {}), "`xy`")
        good = "https://github.com/blowhorn-ai/blowhorn-site/actions/runs/12"
        self.assertEqual(internal_quality.run_url({"url": good}), good)
        for bad in (good + "/../../x", "https://github.com/other/repo/actions/runs/12", good + ")", None):
            self.assertEqual(internal_quality.run_url({"url": bad}), "")

    def test_the_collector_resolves_full_shas_and_asks_once_for_known_ones(self):
        data = Path(tempfile.mkdtemp())
        pack(data / "gate.json.gz", [{"commit": "a" * 8}, {"commit": "b" * 10}, {"commit": "not a sha"}])
        answer = json.dumps({"data": {"repository": {"c0": {"oid": "a" * 40}, "c1": None}}}).encode()
        with mock.patch.object(collect, "run", return_value=answer) as asked:
            self.assertEqual(collect.pushed_commits(data), {"a" * 8: "a" * 40})
            pack(data / "pushed.json.gz", {"a" * 8: "a" * 40})
            asked.return_value = json.dumps({"data": {"repository": {"c0": None}}}).encode()
            self.assertEqual(collect.pushed_commits(data), {"a" * 8: "a" * 40})
        self.assertNotIn("a" * 8, asked.call_args.args[-1])

    def test_a_failing_gh_or_a_damaged_file_never_stops_the_collection(self):
        data = Path(tempfile.mkdtemp())
        pack(data / "gate.json.gz", [{"commit": "a" * 10}])
        (data / "pushed.json.gz").write_bytes(b"damaged")
        fake = data / "bin" / "gh"
        fake.parent.mkdir()
        fake.write_text("#!/bin/sh\necho 'API rate limit exceeded' >&2\nexit 1\n")
        fake.chmod(0o755)
        with mock.patch.dict(os.environ, {"PATH": f"{fake.parent}{os.pathsep}{os.environ['PATH']}"}):
            self.assertEqual(collect.pushed_commits(data), {})

    def test_an_old_run_is_flagged_stale_and_a_fresh_one_is_not(self):
        runs = [self.run_doc("2026-12-02T00:00:00Z", "pass")]
        self.assertNotIn("Stale", (self.build(runs) / "out/_index.md").read_text("utf-8"))
        later = self.build(runs, datetime(2026, 12, 9, tzinfo=timezone.utc))
        self.assertIn("Stale: no newer run than 48 hours for Windows engine", (later / "out/_index.md").read_text("utf-8"))

    def test_the_collector_redeploys_at_the_age_the_page_flags(self):
        self.assertEqual(collect.STALE_HOURS, internal_quality.STALE_HOURS)
        tmp = self.build([])
        pack(tmp / "results/runs/2026-12/a.json.gz", self.run_doc("2026-12-02T00:00:00Z", "pass"))
        self.assertEqual(collect.stale(tmp / "results", datetime(2026, 12, 3, tzinfo=timezone.utc)), [])
        self.assertEqual(collect.stale(tmp / "results", datetime(2026, 12, 9, tzinfo=timezone.utc)), ["windows cargo-test"])

    def test_a_desktop_run_does_not_replace_the_engine_run(self):
        desktop = {**self.run_doc("2026-12-02T12:00:00Z", "pass"), "suite": "desktop-tests", "counts": {"passed": 7},
                   "cases": []}
        page = (self.build([self.run_doc("2026-12-02T00:00:00Z", "pass"), desktop]) / "out/_index.md").read_text("utf-8")
        self.assertIn("**Latest recorded run** |", page)
        self.assertIn("Desktop app tests", page)
        self.assertLess(page.index("1 passed"), page.index("7 passed"))

    def test_a_branch_gate_run_shows_but_never_fails_the_dashboard(self):
        branch = {**self.run_doc("2026-12-02T00:00:00Z", "fail"), "platform": "macos", "suite": "gate", "on_master": False}
        tmp = self.build([branch])
        overview = (tmp / "out/_index.md").read_text("utf-8")
        self.assertIn("Failing now (0)", overview)
        self.assertIn("on a branch", overview)
        self.assertIn("Branch runs only", overview)
        self.assertIn("[Branch runs only](", (tmp / "out/targets/core/index.md").read_text("utf-8"))
        self.assertIn('"fail"', (tmp / "assets/history/core.json").read_text("utf-8"))
        pack(tmp / "results/runs/2026-12/x-macos-gate-a.json.gz", branch)
        self.assertEqual(collect.stale(tmp / "results", datetime(2026, 12, 9, tzinfo=timezone.utc)), [])

    def master_run(self, at, outcome, seq, **more):
        return {**self.run_doc(at, outcome), "master_seq": seq, **more}

    def without_it(self, at="2026-12-02T00:00:00Z", seq=2, **more):
        return self.master_run(at, "pass", seq, cases=[["other", "still_here", "pass"]], **more)

    def overview(self, *runs):
        return (self.build(list(runs)) / "out/_index.md").read_text("utf-8")

    def test_a_case_a_later_passed_master_run_leaves_out_stops_failing(self):
        failed = self.master_run("2026-12-01T00:00:00Z", "fail", 1)
        tmp = self.build([failed, self.without_it()])
        overview = (tmp / "out/_index.md").read_text("utf-8")
        self.assertIn("Failing now (0)", overview)
        self.assertIn("No longer run", overview)
        self.assertIn("[No longer run](", (tmp / "out/targets/core/index.md").read_text("utf-8"))
        self.assertIn('"fail"', (tmp / "assets/history/core.json").read_text("utf-8"))

    def test_a_run_that_is_not_proof_keeps_the_case_failing(self):
        failed = self.master_run("2026-12-01T00:00:00Z", "fail", 5)
        unmarked = self.without_it(seq=6)
        del unmarked["master_seq"]  # what CI writes for a pull request head: no on_master, no position
        for later in (unmarked, self.without_it(seq=6, suite="gate"), self.without_it(seq=6, result="failed"),
                      self.without_it(seq=6, result="did-not-run"), self.without_it(seq=6, on_master=False),
                      self.without_it(seq=6, suite="desktop-tests"), self.without_it(seq=6, platform="linux"),
                      self.without_it(seq=6, counts={"passed": 2}),  # a case the totals count was not read
                      self.without_it(seq=4),  # an older commit, run later
                      self.without_it(at="2026-12-01T00:00:00Z", seq=6)):  # the same second
            self.assertIn("Failing now (1)", self.overview(failed, later), later)

    def test_a_failure_with_no_position_is_not_dropped_by_a_later_run_of_an_older_commit(self):
        newer_commit = self.run_doc("2026-12-01T00:00:00Z", "fail")  # filed before runs carried master_seq
        older_commit_rerun = self.without_it(seq=1)
        self.assertIn("Failing now (1)", self.overview(newer_commit, older_commit_rerun))

    def test_filed_results_are_placed_so_their_order_is_known(self):
        data = Path(tempfile.mkdtemp())
        master = {"a" * 40: 1, "b" * 40: 2}
        for name, commit in (("newer", "b"), ("older", "a"), ("head", "c")):
            pack(data / f"runs/2026-12/{name}.json.gz", {**self.run_doc("2026-12-01T00:00:00Z", "fail"), "commit": commit * 40})
        pack(data / "runs/2026-12/gate.json.gz", {**self.run_doc("2026-12-01T00:00:00Z", "fail"), "suite": "gate"})

        def read(name):
            return json.loads(gzip.decompress((data / f"runs/2026-12/{name}.json.gz").read_bytes()))

        self.assertFalse(collect.place_filed(data, {}))  # a shallow clone places nothing
        self.assertTrue(collect.place_filed(data, master))
        self.assertEqual((read("newer")["master_seq"], read("older")["master_seq"]), (2, 1))
        self.assertIs(read("head")["on_master"], False)
        self.assertNotIn("master_seq", read("gate"))
        self.assertFalse(collect.place_filed(data, master))
        # A commit the clone had not fetched yet is put back once it is on the line.
        self.assertTrue(collect.place_filed(data, {**master, "c" * 40: 3}))
        self.assertEqual((read("head")["master_seq"], "on_master" in read("head")), (3, False))

    def test_a_pass_keeps_a_failure_another_suite_reported(self):
        first = self.master_run("2026-12-01T00:00:00Z", "pass", 1)
        gate = self.master_run("2026-12-01T12:00:00Z", "fail", 1, suite="gate", result="failed")
        self.assertIn("Failing now (1)", self.overview(first, gate, self.without_it()))

    def test_the_collector_counts_a_pull_request_head_as_off_masters_line(self):
        repo = Path(tempfile.mkdtemp())

        def git(*args):
            return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                                   "-c", "commit.gpgsign=false", *args], cwd=repo, check=True,
                                  capture_output=True, text=True).stdout.strip()

        git("init", "-q", "-b", "master")
        git("commit", "-q", "--allow-empty", "-m", "one")
        git("switch", "-q", "-c", "topic")
        git("commit", "-q", "--allow-empty", "-m", "head")
        head = git("rev-parse", "HEAD")
        git("switch", "-q", "master")
        git("merge", "-q", "--no-ff", "-m", "merge", "topic")
        git("update-ref", "refs/remotes/origin/master", "HEAD")
        line = collect.master_line(repo)
        self.assertEqual(line[git("rev-parse", "HEAD")], 2)
        self.assertNotIn(head, line)

    def test_no_recorded_run_is_said_not_failed(self):
        tmp = self.build([])
        self.assertIn("No run recorded", (tmp / "out/_index.md").read_text("utf-8"))


class InboxTest(unittest.TestCase):
    """Gate runs left on inbox branches reach the data branch, and a branch goes only once its file has."""

    def git(self, cwd, *args) -> str:
        return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()

    def setUp(self):
        tmp = Path(tempfile.mkdtemp())
        self.origin, self.product, self.data = tmp / "origin.git", tmp / "product", tmp / "results"
        self.git(tmp, "init", "-q", "--bare", "-b", "master", str(self.origin))
        self.git(tmp, "init", "-q", "-b", "master", str(self.product))
        for key, value in (("user.name", "t"), ("user.email", "t@example.invalid"), ("commit.gpgsign", "false")):
            self.git(self.product, "config", key, value)
        (self.product / "tests").mkdir()
        (self.product / "tests/suites.toml").write_text('[suite.lint]\nabout = "lint"\n')
        self.git(self.product, "add", "-A")
        self.git(self.product, "commit", "-q", "-m", "one")
        self.git(self.product, "remote", "add", "origin", str(self.origin))
        self.git(self.product, "push", "-q", "origin", "HEAD:refs/heads/master", "HEAD:refs/heads/test-results")
        self.head = self.git(self.product, "rev-parse", "HEAD")

    def leave(self, branch, body: bytes, path=None) -> str:
        """A branch as `xtask` leaves it: one file added on top of the data branch."""
        if path is None:
            blob = hashlib.sha1(b"blob %d\0" % len(body) + body).hexdigest()[:8]
            path = f"runs/2026-12/20261228T000000Z-linux-gate-{self.head[:10]}-{blob}.json.gz"
        self.git(self.product, "checkout", "-q", "--detach", "origin/test-results")
        (self.product / path).parent.mkdir(parents=True, exist_ok=True)
        (self.product / path).write_bytes(body)
        self.git(self.product, "add", path)
        self.git(self.product, "commit", "-q", "-m", branch)
        self.git(self.product, "push", "-q", "origin", f"HEAD:refs/heads/test-results-inbox/{branch}")
        self.git(self.product, "checkout", "-q", "master")
        return path

    def collect(self):
        real = collect.run
        fake = lambda *argv, **kw: b"" if argv[0] == "gh" else real(*argv, **kw)
        with mock.patch.object(collect, "run", fake), mock.patch("builtins.print"):
            collect.main(["--product", str(self.product), "--data", str(self.data)])

    def branches(self):
        return self.git(self.origin, "for-each-ref", "--format=%(refname:lstrip=3)", "refs/heads/test-results-inbox")

    def filed(self):
        return self.git(self.origin, "ls-tree", "-r", "--name-only", "test-results", "runs").splitlines()

    def read(self, path):
        raw = subprocess.run(["git", "cat-file", "blob", f"test-results:{path}"], cwd=self.origin, check=True,
                             capture_output=True).stdout
        return json.loads(gzip.decompress(raw))

    def document(self, **changed) -> bytes:
        return gzip.compress(json.dumps({
            "schema": 1, "at": "2026-12-28T00:00:00Z", "platform": "linux", "suite": "gate", "commit": self.head,
            "on_master": True, "result": "passed", "url": "", "scope": ["lint"],
            "counts": {"passed": 1, "failed": 0, "ignored": 0},
            "targets": [{"name": "t", "passed": 1, "failed": 0, "ignored": 0}],
            "failed": [], "cases": [["t", "a", "pass"]], **changed}).encode(), mtime=0)

    def refuse_data_pushes(self) -> Path:
        hooks = self.origin / "hooks"
        self.git(self.origin, "config", "core.hooksPath", str(hooks))
        hooks.mkdir(exist_ok=True)
        hook = hooks / "update"
        hook.write_text('#!/bin/sh\ntest "$1" != refs/heads/test-results\n', newline="\n")
        hook.chmod(0o755)
        return hook

    def test_a_refused_push_loses_no_file_and_the_next_pass_files_it_and_deletes_the_branch(self):
        path = self.leave("one", self.document())
        hook = self.refuse_data_pushes()
        with self.assertRaises(SystemExit):
            self.collect()
        self.assertEqual(self.branches(), "one")
        self.assertEqual(self.filed(), [])
        hook.unlink()
        self.collect()
        self.assertEqual(self.filed(), [path])
        self.assertEqual(self.branches(), "")

    def test_an_inbox_run_is_history_only_whatever_it_says_about_master(self):
        path = self.leave("one", self.document())
        self.collect()
        self.assertIs(self.read(path)["on_master"], False)

    def test_the_data_branch_readme_names_both_ways_gate_runs_arrive(self):
        self.leave("one", self.document())
        self.collect()
        readme = self.git(self.origin, "show", "test-results:README.md")
        self.assertIn("product-ci/collect.py", readme)
        self.assertIn("test-results-inbox/", readme)

    def test_a_branch_left_behind_after_its_file_was_filed_is_deleted(self):
        self.leave("one", self.document())
        sha = self.git(self.origin, "rev-parse", "test-results-inbox/one")
        self.collect()
        self.git(self.origin, "update-ref", "refs/heads/test-results-inbox/again", sha)
        self.collect()
        self.assertEqual(self.branches(), "")
        self.assertEqual(len(self.filed()), 1)

    def test_a_branch_whose_run_was_also_pushed_straight_to_the_data_branch_is_deleted(self):
        """blowhorn#6221 item 1: the filed copy says on master, the inbox copy is read as not, and they are one run."""
        path = self.leave("one", self.document())
        # The direct push is a commit of its own, so the inbox branch still adds the path.
        direct = self.git(self.product, "commit-tree", "origin/test-results-inbox/one^{tree}",
                          "-p", "origin/test-results", "-m", "direct")
        self.git(self.product, "push", "-q", "origin", f"{direct}:refs/heads/test-results")
        self.collect()
        self.assertEqual(self.branches(), "")
        self.assertIs(self.read(path)["on_master"], True)

    def test_a_branch_sharing_no_history_with_the_data_branch_is_filed(self):
        path = self.leave("one", self.document())
        tree = self.git(self.product, "rev-parse", "origin/test-results-inbox/one^{tree}")
        # The whole tree also holds the data branch's product files, so keep only the run.
        index = str(self.product.parent / "orphan.index")
        blob = self.git(self.product, "rev-parse", f"{tree}:{path}")
        env = {**os.environ, "GIT_INDEX_FILE": index}
        subprocess.run(["git", "update-index", "--add", "--cacheinfo", f"100644,{blob},{path}"],
                       cwd=self.product, env=env, check=True)
        tree = subprocess.run(["git", "write-tree"], cwd=self.product, env=env, check=True,
                              capture_output=True, text=True).stdout.strip()
        orphan = self.git(self.product, "commit-tree", tree, "-m", "orphan")
        self.git(self.product, "push", "-q", "--force", "origin", f"{orphan}:refs/heads/test-results-inbox/one")
        self.collect()
        self.assertEqual(self.filed(), [path])
        self.assertEqual(self.branches(), "")

    def test_a_malformed_run_is_not_filed_and_its_branch_is_kept(self):
        bad = {"gzip": b"not gzip", "outcome": self.document(cases=[["t", "a", "maybe"]]),
               "platform": self.document(platform="plan9"), "counts": self.document(counts={"passed": 2}),
               "schema": self.document(schema=2)}
        for name, body in bad.items():
            self.leave(name, body)
        self.leave("misnamed", self.document(), f"runs/2026-12/20261228T000000Z-linux-gate-{self.head[:10]}-00000000.json.gz")
        self.collect()
        self.assertEqual(self.filed(), [])
        self.assertEqual(sorted(self.branches().splitlines()), sorted([*bad, "misnamed"]))

    def test_a_malformed_run_is_rejected_with_assertions_stripped(self):
        name = "test_internal_quality.InboxTest.test_a_malformed_run_is_not_filed_and_its_branch_is_kept"
        done = subprocess.run([sys.executable, "-O", "-m", "unittest", name], cwd=Path(__file__).resolve().parent,
                              capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)

    def test_two_branches_with_other_contents_for_one_path_lose_neither(self):
        path = f"runs/2026-12/20261228T000000Z-linux-gate-{self.head[:10]}-00000000.json.gz"
        self.leave("first", self.document(), path)
        self.leave("second", self.document(scope=["other"]), path)
        with mock.patch.object(collect, "named_for", lambda *_: True):
            self.collect()
        self.assertEqual(self.filed(), [path])
        self.assertEqual(self.read(path)["scope"], ["lint"])
        self.assertEqual(self.branches(), "second")

    def test_a_run_whose_gate_is_still_pending_is_filed_as_history_and_does_not_read_failed(self):
        path = self.leave("one", self.document(result="gate-pending"))
        self.collect()
        filed = self.read(path)
        self.assertEqual((filed["result"], filed["on_master"]), ("gate-pending", False))
        self.assertIn("Passed, gate pending", internal_quality.summary(filed))
        self.assertNotIn("Failed:", internal_quality.summary(filed))

    def test_a_gate_pending_run_that_lists_a_failure_is_not_filed(self):
        self.leave("one", self.document(
            result="gate-pending", failed=["t::a"], cases=[["t", "a", "fail"]],
            counts={"passed": 0, "failed": 1, "ignored": 0},
            targets=[{"name": "t", "passed": 0, "failed": 1, "ignored": 0}]))
        self.collect()
        self.assertEqual(self.filed(), [])
        self.assertEqual(self.branches(), "one")

    def test_the_inbox_accepts_what_the_dashboard_renders(self):
        self.assertEqual(collect.PLATFORMS, tuple(p for p, _ in internal_quality.PLATFORMS))
        self.assertEqual(set(collect.OUTCOMES), set(internal_quality.MARK))


if __name__ == "__main__":
    unittest.main()
