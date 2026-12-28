"""A late Windows build goes on a published release, and nothing else about it changes."""

import contextlib
import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import sys

sys.path.insert(0, str(Path(__file__).with_name("publish-dmg")))
import attach_windows  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
EXE = "Blowhorn-1.2.3-x64-setup.exe"
NAMES = (EXE, f"{EXE}.sha256", "Blowhorn-Preview.cer")
MAC = {"name": "Blowhorn-1.2.3-mac-universal.dmg", "digest": "sha256:0", "size": 1}


class AttachTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        staged = Path(tmp.name)
        for name in NAMES:
            (staged / name).write_text(name)
        patch = mock.patch.object(attach_windows, "STAGED", staged)
        patch.start()
        self.addCleanup(patch.stop)
        self.staged = staged
        self.release = {"draft": False, "immutable": False, "assets": [MAC],
                        "body": f"Notes.\n\n{attach_windows.NO_WINDOWS}\nMore."}
        self.writes = []

    def fake_gh(self, *args):
        if args[0] == "api":
            return json.dumps(self.release)
        self.writes.append(args)
        if args[1] == "upload":
            for path in map(Path, args[3:-2]):
                digest, size = attach_windows.fingerprint(path)
                self.release["assets"].append({"name": path.name, "digest": digest, "size": size})
        else:
            self.release["body"] = Path(args[-1]).read_text("utf-8")
        return ""

    def attach(self):
        out = io.StringIO()
        with mock.patch.object(attach_windows, "gh", self.fake_gh), contextlib.redirect_stdout(out):
            attach_windows.attach({"VERSION": "v1.2.3", "GH_REPO": "o/r"})
        return out.getvalue()

    def test_uploads_the_three_files_and_swaps_the_one_notes_line(self):
        self.attach()
        self.assertEqual([w[1] for w in self.writes], ["upload", "edit"])
        self.assertNotIn("--clobber", self.writes[0])
        self.assertEqual([w for w in self.writes[1] if w.startswith("--")], ["--repo", "--notes-file"])
        self.assertIn(EXE, self.release["body"])
        self.assertTrue(self.release["body"].startswith("Notes.\n\n- Windows (preview"))
        self.assertTrue(self.release["body"].endswith("\nMore."))

    def test_a_rerun_writes_nothing(self):
        self.attach()
        self.writes.clear()
        self.attach()
        self.assertEqual(self.writes, [])

    def test_a_digest_that_lags_the_upload_is_re_read_not_refused(self):
        reads = []
        real_fake = self.fake_gh

        def lagging_gh(*args):
            if args[0] != "api":
                return real_fake(*args)
            reads.append(1)
            if len(reads) == 2:  # the read-back right after the upload
                for asset in self.release["assets"]:
                    if asset["name"] in NAMES:
                        asset["digest"] = None
            elif len(reads) == 3:
                for asset in self.release["assets"]:
                    if asset["name"] in NAMES:
                        asset["digest"] = attach_windows.fingerprint(self.staged / asset["name"])[0]
            return json.dumps(self.release)

        with mock.patch.object(attach_windows, "gh", lagging_gh), \
                mock.patch.object(attach_windows.time, "sleep") as sleep:
            attach_windows.attach({"VERSION": "v1.2.3", "GH_REPO": "o/r"})
        sleep.assert_called_once()
        self.assertEqual([w[1] for w in self.writes], ["upload", "edit"])

    def test_notes_without_the_placeholder_say_which_no_op_it_was(self):
        self.release["body"] = f"Notes.\n\n- Windows (preview): `{EXE}`.\nMore."
        self.assertIn("already list the Windows preview", self.attach())
        self.assertEqual([w[1] for w in self.writes], ["upload"])
        self.writes.clear()
        self.release["body"] = "Notes with no Windows line at all."
        self.assertIn('no "no preview build" line', self.attach())
        self.assertEqual(self.writes, [])

    def test_refusals_write_nothing(self):
        for change in ({"draft": True}, {"immutable": True}, {"assets": []},
                       {"assets": [MAC, {"name": EXE, "digest": "sha256:other", "size": 1}]},
                       {"assets": [MAC, {"name": EXE, "digest": None, "size": 1}]}):
            with self.subTest(change=change):
                before = dict(self.release)
                self.release.update(change)
                with self.assertRaises(attach_windows.AttachError):
                    self.attach()
                self.assertEqual(self.writes, [])
                self.release = before


class WorkflowTest(unittest.TestCase):
    def test_master_only_verified_then_attached_then_pinned(self):
        text = (ROOT / ".github/workflows/attach-windows.yml").read_text("utf-8")
        for part in ("workflow_dispatch", "refs/heads/master", "make dmg-windows", "make windows-attach",
                     "make dmg-pin-download", "group: publish-dmg"):
            self.assertIn(part, text)
        self.assertNotIn("secrets: inherit", text)
        # The pin guard: only the version already pinned, and never a prerelease.
        for part in ("!contains(inputs.version, '-')",
                     'pinned="v$(jq -r .version data/download.json)"',
                     'if [ "$pinned" != "$VERSION" ]'):
            self.assertIn(part, text)


if __name__ == "__main__":
    unittest.main()
