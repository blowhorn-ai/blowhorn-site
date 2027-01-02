#!/usr/bin/env python3
"""Tests for the docs-sync self-triggered site checks.

sync-docs.yml pushes the docs-sync branch with github.token, and pushes and
pull requests made with that token never start pull_request or push
workflows, so site.yml would stay silent on the sync PR. The workflow must
therefore start site.yml on that branch itself with workflow_dispatch, behind
the docs-sync-start-checks make target like every other CI step. It must also
merge the PR itself once those checks pass - behind the docs-sync-merge make
target - because master has no branch protection for GitHub's own auto-merge
to wait on, and start the master site run that deploys the merge, which the
token's push would otherwise never start either.

Run with `make test-scripts` (CI runs it too).
"""

import json
import os
import re
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path

from command_utils import resolve_bash

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
WORKFLOW = ROOT / ".github" / "workflows" / "sync-docs.yml"
SITE_WORKFLOW = ROOT / ".github" / "workflows" / "site.yml"
SCRIPT = HERE / "sync-docs-start-checks.sh"
MERGE_SCRIPT = HERE / "sync-docs-merge.sh"
MAKEFILE = ROOT / "Makefile"
README = ROOT / "README.md"
DEPLOY = ROOT / "docs" / "deploy.md"
MERGE_WORKFLOW = ROOT / ".github" / "workflows" / "sync-docs-merge.yml"
MERGE_CALL = "pr merge 7 --squash --match-head-commit abc123"
# The site run a sync starts, as gh run list reports it.
DISPATCHED = {"databaseId": 99, "headSha": "abc123", "event": "workflow_dispatch",
              "status": "completed", "conclusion": "success", "createdAt": "2026-12-30T05:55:39Z"}


class SyncDocsWorkflowTest(unittest.TestCase):
    def test_site_workflow_accepts_dispatch(self):
        text = SITE_WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch", text)

    def test_sync_job_may_start_workflows(self):
        text = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("actions: write", text)

    def test_sync_starts_site_checks_through_make(self):
        text = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("make docs-sync-start-checks", text)
        self.assertNotIn("gh workflow run", text)

    def test_a_failed_sync_fails_its_step(self):
        # Without shell: bash the runner omits pipefail and tee's exit wins.
        steps = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))["jobs"]
        piped = [step for job in steps.values() for step in job["steps"]
                 if "make docs-sync " in step.get("run", "") and "|" in step["run"]]
        self.assertTrue(piped)
        for step in piped:
            self.assertEqual(step.get("shell"), "bash", step.get("name"))

    def test_sync_skips_the_trigger_without_changes(self):
        text = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("changed=false", text)
        self.assertIn("steps.pr.outputs.changed != 'false'", text)

    def test_trigger_script_dispatches_site_checks(self):
        self.assertTrue(SCRIPT.is_file())
        if os.name != "nt":
            mode = os.stat(SCRIPT).st_mode
            self.assertTrue(mode & stat.S_IXUSR, "script must be executable")
        text = SCRIPT.read_text(encoding="utf-8")
        self.assertIn("gh workflow run site.yml --ref", text)

    def test_makefile_defines_the_trigger_target(self):
        text = MAKEFILE.read_text(encoding="utf-8")
        self.assertRegex(text, r"(?m)^docs-sync-start-checks:")
        self.assertIn("sync-docs-start-checks.sh", text)
        self.assertIn("docs-sync-start-checks", text.split(".PHONY:")[-1])

    def test_no_new_secret_or_app(self):
        text = WORKFLOW.read_text(encoding="utf-8")
        secrets = set(re.findall(r"secrets\.([A-Za-z0-9_]+)", text))
        self.assertEqual(secrets, {"DMG_SOURCE_TOKEN"})
        lowered = text.lower()
        self.assertNotIn("personal access token", lowered)
        self.assertNotIn("github app", lowered)

    def test_readme_lists_the_trigger_target(self):
        text = README.read_text(encoding="utf-8")
        self.assertIn("docs-sync-start-checks", text)

    def test_deploy_docs_say_the_sync_starts_the_checks(self):
        text = DEPLOY.read_text(encoding="utf-8")
        self.assertIn("docs-sync-start-checks", text)
        self.assertIn("workflow_dispatch", text)

    def test_sync_merges_through_make(self):
        text = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("make docs-sync-merge", text)

    def test_merge_script_waits_for_checks_then_merges_and_deploys(self):
        self.assertTrue(MERGE_SCRIPT.is_file())
        if os.name != "nt":
            mode = os.stat(MERGE_SCRIPT).st_mode
            self.assertTrue(mode & stat.S_IXUSR, "script must be executable")
        text = MERGE_SCRIPT.read_text(encoding="utf-8")
        # The dispatched site run is the only gate: the script must wait
        # for that check by name (an instant check like DCO registering
        # first must not satisfy the wait), watch it to completion before
        # the merge, and dispatch the master deploy run after it, because
        # the token's merge starts no push workflows.
        self.assertIn("Lint, build and check", text)
        self.assertLess(
            text.index('gh pr checks "$pr" --watch'),
            text.index('gh pr merge "$pr" --squash'),
        )
        self.assertIn("gh workflow run site.yml --ref master", text)
        # GitHub's own auto-merge must not be armed: master has no branch
        # protection, so it would merge before the checks finish.
        self.assertNotRegex(text, r"gh pr merge[^\n]*--auto")

    def run_merge(self, checks_script, mergeable_script='echo MERGEABLE', runs=(DISPATCHED,), draft=False):
        """Run the merge script against a fake gh; return (result, log lines).

        checks_script is the shell body of the fake `gh pr checks`; the fake
        sees "$@" and a per-run call counter in "$n". mergeable_script is the
        shell body answering `gh pr view --json mergeable`. runs is what
        `gh run list` holds, read through the script's own --jq filter by the
        real jq. draft: the pull request is a draft. Every other gh
        call succeeds and is logged, so the log shows whether a merge happened.
        """
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            log = tmp / "gh.log"
            log_posix = log.as_posix()
            runs_file = tmp / "runs.json"
            runs_file.write_text(json.dumps(list(runs)), encoding="utf-8")
            gh = tmp / "gh"
            gh.write_text(
                "#!/usr/bin/env bash\n"
                f'echo "$*" >> "{log_posix}"\n'
                'case "$1 $2" in\n'
                '  "pr view")\n'
                '    case "$*" in\n'
                '      *mergeable*)\n'
                f'        n=$(grep -c "mergeable" "{log_posix}")\n'
                f"{mergeable_script}\n"
                '        ;;\n'
                f'      *) echo "7 OPEN abc123 {str(draft).lower()}" ;;\n'
                '    esac ;;\n'
                '  "run list")\n'
                '    while [ "$1" != "--jq" ]; do shift; done\n'
                f'    jq -r "$2" "{runs_file.as_posix()}" | tr -d "\\r" ;;\n'
                '  "pr checks")\n'
                f'    n=$(grep -c "^pr checks" "{log_posix}")\n'
                f"{checks_script}\n"
                "    ;;\n"
                "esac\n",
                encoding="utf-8",
            )
            sleep = tmp / "sleep"
            sleep.write_text("#!/usr/bin/env bash\nexit 0\n", encoding="utf-8")
            for fake in (gh, sleep):
                fake.chmod(0o755)
            bash = resolve_bash()
            path_parts = [str(tmp)]
            if os.name == "nt":
                path_parts.append(str(Path(bash).parent))
            path_parts.append(os.environ["PATH"])
            env = dict(os.environ, PATH=os.pathsep.join(path_parts))
            env["CHECKS_RECHECK_WAIT"] = "0"
            result = subprocess.run(
                [bash, str(MERGE_SCRIPT), "docs-sync"],
                env=env, capture_output=True, text=True, timeout=60,
            )
            lines = log.read_text(encoding="utf-8").splitlines()
        return result, lines

    def test_merge_proceeds_when_no_checks_are_reported(self):
        result, calls = self.run_merge(
            "    echo \"no checks reported on the 'docs-sync' branch\" >&2; exit 1"
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(MERGE_CALL, calls)
        self.assertIn("workflow run site.yml --ref master", calls)
        self.assertIn("No checks are attached", result.stdout)

    def test_merge_rechecks_so_a_late_check_is_not_skipped(self):
        # First look sees nothing; the next sees DCO failing.
        result, calls = self.run_merge(
            '    if [ "$n" -le 1 ]; then\n'
            "      echo \"no checks reported on the 'docs-sync' branch\" >&2; exit 1\n"
            "    fi\n"
            '    echo "DCO fail"; exit 1'
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn(MERGE_CALL, calls)

    def test_merge_refuses_when_a_check_fails(self):
        result, calls = self.run_merge('    echo "DCO fail 0 https://x"; exit 1')
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn(MERGE_CALL, calls)
        self.assertNotIn("workflow run site.yml --ref master", calls)

    def test_merge_waits_for_pending_checks_then_merges(self):
        # Without --watch gh would exit 8 (pending); with it, gh waits and
        # exits 0 once the check passes.
        result, calls = self.run_merge(
            '    case "$*" in\n'
            '      *--watch*) echo "DCO pass" ;;\n'
            '      *) echo "DCO pending"; exit 8 ;;\n'
            "    esac"
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(MERGE_CALL, calls)

    def test_merge_reports_a_conflict_and_does_not_merge(self):
        result, calls = self.run_merge(
            'echo "DCO pass"', mergeable_script="echo CONFLICTING"
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn(MERGE_CALL, calls)
        self.assertTrue(any(c.startswith("pr comment 7 ") for c in calls))
        self.assertIn("merge conflict", result.stderr)

    def test_merge_waits_for_mergeability_to_settle(self):
        # GitHub reports UNKNOWN right after a push; the first answer must
        # not be taken as a verdict.
        result, calls = self.run_merge(
            'echo "DCO pass"',
            mergeable_script='if [ "$n" -le 1 ]; then echo UNKNOWN; else echo MERGEABLE; fi',
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(MERGE_CALL, calls)

    def test_merge_refuses_an_unknown_mergeability_it_never_resolves(self):
        result, calls = self.run_merge(
            'echo "DCO pass"', mergeable_script="echo UNKNOWN"
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn(MERGE_CALL, calls)

    def test_a_draft_is_on_hold_and_never_merges(self):
        result, calls = self.run_merge('echo "DCO pass"', draft=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn(MERGE_CALL, calls)
        self.assertNotIn("workflow run site.yml --ref master", calls)
        self.assertIn("on hold", result.stdout)

    def test_a_fix_pushed_to_the_branch_merges_on_its_own_site_run(self):
        # A person's push starts a pull_request run, not a workflow_dispatch one.
        pushed = dict(DISPATCHED, event="pull_request")
        result, calls = self.run_merge('echo "DCO pass"', runs=[pushed])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(MERGE_CALL, calls)
        self.assertIn("workflow run site.yml --ref master", calls)

    def test_a_newer_failed_site_run_stops_the_merge(self):
        failed = dict(DISPATCHED, databaseId=100, event="pull_request",
                      conclusion="failure", createdAt="2026-12-30T06:30:00Z")
        result, calls = self.run_merge('echo "DCO pass"', runs=[DISPATCHED, failed])
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn(MERGE_CALL, calls)

    def test_a_run_that_tested_nothing_is_not_a_verdict(self):
        # The bot's own pull request gets a run that waits for approval, a
        # second after the dispatched one (seen live on #1464).
        waiting = dict(DISPATCHED, databaseId=100, event="pull_request",
                       conclusion="action_required", createdAt="2026-12-30T05:55:40Z")
        result, calls = self.run_merge('echo "DCO pass"', runs=[DISPATCHED, waiting])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(MERGE_CALL, calls)
        result, calls = self.run_merge('echo "DCO pass"', runs=[waiting])
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn(MERGE_CALL, calls)

    def test_a_green_run_of_an_older_head_does_not_merge(self):
        result, calls = self.run_merge('echo "DCO pass"', runs=[dict(DISPATCHED, headSha="0ld")])
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn(MERGE_CALL, calls)

    def test_the_merge_workflow_follows_the_site_checks_and_the_draft_state(self):
        workflow = yaml.safe_load(MERGE_WORKFLOW.read_text(encoding="utf-8"))
        site = yaml.safe_load(SITE_WORKFLOW.read_text(encoding="utf-8"))
        sync = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))
        # YAML reads the bare key `on` as true.
        triggers = workflow[True]
        self.assertEqual(triggers["workflow_run"]["workflows"], [site["name"]])
        self.assertEqual(triggers["workflow_run"]["branches"], [sync["jobs"]["sync"]["env"]["SYNC_BRANCH"]])
        self.assertEqual(triggers["pull_request_target"]["types"], ["ready_for_review"])
        job = workflow["jobs"]["merge"]
        self.assertEqual(job["permissions"], {"contents": "write", "pull-requests": "write", "actions": "write"})
        # With a write token, only master's own code may run.
        checkouts = [step for step in job["steps"] if step.get("uses", "").startswith("actions/checkout@")]
        self.assertEqual([step["with"]["ref"] for step in checkouts], ["master"])
        # Sharing the sync's group would let a waiting merge cancel a waiting sync.
        self.assertNotEqual(workflow["concurrency"]["group"], sync["concurrency"]["group"])

    def test_sync_commits_as_the_arjunmehta_git_account(self):
        # Runs the workflow's own commit step in a scratch repository. The
        # oracle is the account's published GitHub noreply address
        # (<user id>+<login>@users.noreply.github.com, id 231106746).
        account = "arjunmehta-git"
        email = "231106746+arjunmehta-git@users.noreply.github.com"
        workflow = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))
        steps = [
            step
            for job in workflow["jobs"].values()
            for step in job.get("steps", [])
            if step.get("name") == "Open or update the sync pull request"
        ]
        self.assertEqual(len(steps), 1)
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            bin_dir = tmp / "bin"
            bin_dir.mkdir()
            gh = bin_dir / "gh"
            gh.write_text("#!/usr/bin/env bash\nexit 0\n", encoding="utf-8")
            gh.chmod(0o755)
            base_env = {
                k: v for k, v in os.environ.items()
                if not k.startswith(("GIT_AUTHOR_", "GIT_COMMITTER_"))
            }
            base_env.update(HOME=str(tmp), GIT_CONFIG_NOSYSTEM="1")
            isolated = dict(
                base_env,
                GIT_AUTHOR_NAME="someone-else",
                GIT_AUTHOR_EMAIL="someone@example.com",
                GIT_COMMITTER_NAME="someone-else",
                GIT_COMMITTER_EMAIL="someone@example.com",
            )

            def git(*args, cwd):
                return subprocess.run(
                    ["git", *args], cwd=cwd, env=isolated, check=True,
                    capture_output=True, text=True,
                ).stdout

            origin = tmp / "origin.git"
            git("init", "--bare", "-q", str(origin), cwd=tmp)
            site = tmp / "site"
            site.mkdir()
            git("init", "-q", "-b", "docs-sync", cwd=site)
            git("remote", "add", "origin", str(origin), cwd=site)
            git("commit", "-q", "--allow-empty", "-m", "base", cwd=site)
            git("push", "-q", "origin", "docs-sync", cwd=site)
            product = site / "product"
            product.mkdir()
            git("init", "-q", cwd=product)
            git("commit", "-q", "--allow-empty", "-m", "product", cwd=product)
            docs = site / "content" / "en" / "docs"
            docs.mkdir(parents=True)
            (docs / "page.md").write_text("synced\n", encoding="utf-8")
            (site / "data").mkdir()
            (site / "data" / "routes.json").write_text("{}\n", encoding="utf-8")
            # The sync's record of the product's links and draft pages (docs/product-links.md).
            (site / "data" / "product_docs.json").write_text('{"links": [], "drafts": []}\n', encoding="utf-8")
            bash = resolve_bash()
            path_parts = [str(bin_dir)]
            if os.name == "nt":
                path_parts.append(str(Path(bash).parent))
            path_parts.append(os.environ["PATH"])
            env = dict(
                base_env,
                PATH=os.pathsep.join(path_parts),
                GITHUB_OUTPUT=(tmp / "github_output").as_posix(),
                SYNC_REF="desktop-1.0.0",
                SYNC_BRANCH="docs-sync",
                OPEN_PR="7",
            )
            result = subprocess.run(
                [bash, "-c", steps[0]["run"]], cwd=site, env=env,
                capture_output=True, text=True, timeout=60,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            fields = git(
                "log", "-1", "--format=%an%n%ae%n%cn%n%ce%n%(trailers:key=Signed-off-by,valueonly)",
                "docs-sync", cwd=origin,
            ).splitlines()
            committed = git("show", "--name-only", "--format=", "docs-sync", cwd=origin).split()
        # The commit carries the pages and both data files the sync writes.
        self.assertEqual(sorted(committed), ["content/en/docs/page.md", "data/product_docs.json", "data/routes.json"])
        self.assertEqual(fields[:4], [account, email, account, email])
        # Sign-off (DCO) stays on every sync commit.
        self.assertEqual(fields[4], f"{account} <{email}>")

    def test_makefile_defines_the_merge_target(self):
        text = MAKEFILE.read_text(encoding="utf-8")
        self.assertRegex(text, r"(?m)^docs-sync-merge:")
        self.assertIn("sync-docs-merge.sh", text)
        self.assertIn("docs-sync-merge", text.split(".PHONY:")[-1])

    def test_readme_lists_the_merge_target(self):
        text = README.read_text(encoding="utf-8")
        self.assertIn("docs-sync-merge", text)

    def test_deploy_docs_say_the_sync_merges(self):
        text = DEPLOY.read_text(encoding="utf-8")
        self.assertIn("docs-sync-merge", text)


if __name__ == "__main__":
    unittest.main()
