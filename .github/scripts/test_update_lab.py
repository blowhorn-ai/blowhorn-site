#!/usr/bin/env python3
"""The Windows update lab's pure parts (issue 5340): the loopback feed it serves, the WebSocket frames it speaks to the
app's DevTools page, how it names an update refusal without printing it, and the versions it builds. The lab itself
runs only on the Windows runner (windows-product-ci.yml's update-lab job)."""

from __future__ import annotations

import base64
import contextlib
import hashlib
import io
import json
import socket
import subprocess
import sys
import tempfile
import unittest
import urllib.error
import urllib.request
from http.client import IncompleteRead
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "build-windows"))
import update_lab  # noqa: E402
import update_lab_build  # noqa: E402


class FeedTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        folder = Path(self.tmp.name)
        self.offered = folder / "Blowhorn-3.0.30-x64-setup.exe"
        self.previous = folder / "Blowhorn-3.0.29-x64-setup.exe"
        self.offered.write_bytes(b"MZ new installer")
        self.previous.write_bytes(b"MZ the running version's installer")

    def test_the_manifest_states_each_installer_s_sha256_and_size_from_the_bytes_served(self):
        document = update_lab.manifest("http://127.0.0.1:5", self.offered, "3.0.30", self.previous, "3.0.29")
        self.assertEqual(document["version"], "3.0.30")
        self.assertEqual(document["url"], "http://127.0.0.1:5/files/Blowhorn-3.0.30-x64-setup.exe")
        self.assertEqual(document["sha256"], hashlib.sha256(b"MZ new installer").hexdigest())
        self.assertEqual(document["size"], 16)
        self.assertEqual(
            document["previous"],
            {
                "version": "3.0.29",
                "url": "http://127.0.0.1:5/files/Blowhorn-3.0.29-x64-setup.exe",
                "sha256": hashlib.sha256(b"MZ the running version's installer").hexdigest(),
                "size": 34,
            },
        )

    def test_the_manifest_matches_the_desktop_contract_fixture(self):
        self.offered.write_bytes(b"lab installer 3.0.30")
        self.previous.write_bytes(b"lab installer 3.0.29")
        expected = json.loads((HERE / "fixtures" / "windows-update-lab-feed.json").read_text())
        actual = update_lab.manifest("http://127.0.0.1:32123", self.offered, "3.0.30", self.previous, "3.0.29")
        self.assertEqual(actual, expected)

    def test_the_feed_serves_its_manifest_and_both_installers_on_loopback_and_counts_them(self):
        feed = update_lab.Feed()
        self.addCleanup(feed.stop)
        self.assertTrue(feed.url.startswith("http://127.0.0.1:"))
        feed.offer(self.offered, "3.0.30", self.previous, "3.0.29")
        with urllib.request.urlopen(feed.url) as answer:
            served = json.loads(answer.read())
        self.assertEqual(served["version"], "3.0.30")
        for url, body in ((served["url"], b"MZ new installer"), (served["previous"]["url"], b"MZ the running version's installer")):
            with urllib.request.urlopen(url) as answer:
                self.assertEqual(answer.read(), body)
        expected = {role: (True, True, "sent") for role in update_lab.TRANSFER_ROLES}
        self.assertTrue(update_lab.wait_for(lambda: feed.transfer_results() == expected, 2, step=0.01))
        with self.assertRaises(urllib.error.HTTPError) as refused:
            urllib.request.urlopen(f"{feed.base}/files/other.exe")
        self.assertEqual(refused.exception.code, 404)


    def test_an_incomplete_fixture_send_is_not_a_completed_transfer(self):
        feed = update_lab.Feed()
        self.addCleanup(feed.stop)
        feed.offer(self.offered, "3.0.30", self.previous, "3.0.29")
        self.offered.write_bytes(b"")
        with urllib.request.urlopen(feed.document["url"]) as response:
            with self.assertRaises(IncompleteRead):
                response.read()
        expected = {"offered": (True, False, "fixture-short-read"), "rollback": (False, False, "not-requested")}
        self.assertTrue(update_lab.wait_for(lambda: feed.transfer_results() == expected, 2, step=0.01))


class FrameTest(unittest.TestCase):
    def test_a_masked_hello_frame_matches_rfc_6455_section_5_7(self):
        frame = update_lab.encode_frame(b"Hello", mask=bytes([0x37, 0xFA, 0x21, 0x3D]))
        self.assertEqual(frame, bytes([0x81, 0x85, 0x37, 0xFA, 0x21, 0x3D, 0x7F, 0x9F, 0x4D, 0x51, 0x58]))
        self.assertEqual(update_lab.decode_frame(frame), (True, 0x1, b"Hello", b""))

    def test_an_unmasked_server_frame_decodes_and_keeps_what_follows(self):
        self.assertEqual(update_lab.decode_frame(bytes([0x81, 0x05]) + b"Hello" + b"\x81"), (True, 0x1, b"Hello", b"\x81"))

    def test_a_frame_still_arriving_reads_as_incomplete(self):
        self.assertIsNone(update_lab.decode_frame(bytes([0x81, 0x05]) + b"Hel"))
        self.assertIsNone(update_lab.decode_frame(bytes([0x81])))

    def test_a_payload_of_300_bytes_uses_the_16_bit_length(self):
        frame = update_lab.encode_frame(b"x" * 300, mask=b"\0\0\0\0")
        self.assertEqual(frame[1], 0x80 | 126)
        self.assertEqual(update_lab.decode_frame(frame)[2], b"x" * 300)


class DevToolsOutcomeTest(unittest.TestCase):
    def evaluate(self, frame):
        local, server = socket.socketpair()
        with local, server:
            page = update_lab.DevTools.__new__(update_lab.DevTools)
            page.sock, page.next_id, page.buffer = local, 0, b""
            if frame is not None:
                server.sendall(frame)
            return page.evaluate_result("1", timeout=0.1)

    def test_a_timeout_is_not_a_closed_connection_or_a_reply(self):
        self.assertEqual(self.evaluate(None), ("timeout", None))
        self.assertEqual(self.evaluate(b"\x88\x00"), ("connection-closed", None))
        for answer, expected in (
            ({"id": 1, "result": {"result": {"value": 1}}}, ("reply", 1)),
            ({"id": 1, "result": {"exceptionDetails": {"text": "not for logs"}}}, ("script-error", None)),
            ({"id": 1, "error": {"message": "not for logs"}}, ("protocol-error", None)),
        ):
            data = json.dumps(answer).encode()
            with self.subTest(answer=expected[0]):
                self.assertEqual(self.evaluate(bytes([0x81, len(data)]) + data), expected)


    def test_a_page_screenshot_is_the_png_the_page_returned_or_none(self):
        # The kept screenshots come from the app's own page, not the whole screen, where other windows can cover it.
        png = b"\x89PNG\r\n\x1a\n lab picture"
        for answer, expected in (
            ({"id": 1, "result": {"data": base64.b64encode(png).decode()}}, png),
            ({"id": 1, "result": {"data": "not base64!"}}, None),
            ({"id": 1, "error": {"message": "not for logs"}}, None),
        ):
            data = json.dumps(answer).encode()
            local, server = socket.socketpair()
            with local, server, self.subTest(expected=expected):
                page = update_lab.DevTools.__new__(update_lab.DevTools)
                page.sock, page.next_id, page.buffer = local, 0, b""
                server.sendall(bytes([0x81, len(data)]) + data)
                self.assertEqual(page.capture_png(timeout=0.5), expected)


class ExistingInstallTest(unittest.TestCase):
    """The lab installs into the real per-user folder and its cleanup removes Blowhorn, so it refuses a machine that
    already has Blowhorn."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.installers = root / "installers"
        self.installers.mkdir()
        for version in ("3.0.30", "3.0.31", "3.0.32"):
            (self.installers / f"Blowhorn-{version}-x64-setup.exe").write_bytes(b"MZ")
        env = {"LOCALAPPDATA": str(root / "local"), "APPDATA": str(root / "roaming"), "USERPROFILE": str(root / "home")}
        self.places = update_lab.Places(env)

    def run_lab(self):
        log = io.StringIO()
        with mock.patch.object(update_lab, "Places", return_value=self.places), mock.patch.object(
            update_lab, "installed_version", return_value=""
        ), mock.patch.object(update_lab, "set_user_variables") as variables, mock.patch.object(
            update_lab, "cleanup"
        ) as cleanup, mock.patch.object(update_lab, "install_first", return_value=False), contextlib.redirect_stdout(log):
            code = update_lab.main(["--installers", str(self.installers), "--versions", "3.0.30", "3.0.31", "3.0.32"])
        return code, variables, cleanup, log.getvalue()

    def test_a_machine_with_a_blowhorn_install_folder_is_refused_before_anything_changes(self):
        self.places.install_dir.mkdir(parents=True)
        code, variables, cleanup, log = self.run_lab()
        self.assertEqual(code, 1)
        self.assertIn("no Blowhorn is installed before the lab starts: failed (install folder)", log)
        variables.assert_not_called()
        cleanup.assert_not_called()

    def test_a_machine_without_blowhorn_goes_on_to_the_install(self):
        code, variables, cleanup, log = self.run_lab()
        self.assertNotIn("no Blowhorn is installed", log)
        variables.assert_called_once()
        cleanup.assert_called_once()


class HandoffTest(unittest.TestCase):
    def ask(self, outcome, transfers, exit_code=None):
        app = mock.Mock()
        app.poll.return_value = exit_code
        page = mock.Mock()
        page.evaluate_result.side_effect = [
            ("reply", {"current": "3.0.29", "latest": "3.0.30", "available": True}), outcome,
        ]
        feed = mock.Mock()
        feed.transfer_results.return_value = transfers
        log = io.StringIO()
        with mock.patch.object(update_lab, "launch", return_value=app), mock.patch.object(
            update_lab, "page_with_bridge", side_effect=[page, None]
        ), contextlib.redirect_stdout(log):
            accepted = update_lab.ask_for_update(None, feed, 1, "3.0.29", "3.0.30")
        return accepted, log.getvalue()

    def test_does_not_count_a_missing_reply_as_a_handoff(self):
        accepted, log = self.ask(("timeout", None), {
            "offered": (True, False, "send-timeout"), "rollback": (False, False, "not-requested"),
        })
        self.assertFalse(accepted)
        self.assertIn("offered installer request reached the feed: ok", log)
        self.assertIn("sent the complete offered installer: failed (send-timeout)", log)
        self.assertIn("rollback installer request reached the feed: failed", log)
        self.assertIn("acknowledged the installer handoff: failed (timeout)", log)
        self.assertIn("exited cleanly: failed (still-running)", log)

    def test_an_app_that_closes_before_reply_needs_both_sends_and_clean_exit(self):
        both = {role: (True, True, "sent") for role in update_lab.TRANSFER_ROLES}
        for outcome, code, transfers, expected in (
            ("connection-closed", 0, both, True),
            ("connection-closed", None, both, False),
            ("connection-closed", 1, both, False),
            ("timeout", 0, both, False),
            ("connection-closed", 0, {**both, "rollback": (False, False, "not-requested")}, False),
        ):
            with self.subTest(outcome=outcome, code=code, expected=expected):
                accepted, log = self.ask((outcome, None), transfers, code)
                self.assertEqual(accepted, expected)
                self.assertNotIn("acknowledged the installer handoff: ok", log)
        self.assertTrue(self.ask(("reply", {"ok": True, "relaunching": True}), both, 0)[0])


class RefusalTest(unittest.TestCase):
    def test_a_refusal_is_named_by_its_fixed_word_never_its_text(self):
        # Sentences as update-installer-windows.ts and update-checker.ts write them.
        cases = {
            "update not started: GitHub states no sha256 for the new installer, so it cannot be checked · nothing was installed": "no-sha256",
            "update not started: the new installer is signed by Someone, not by this Blowhorn's publisher · nothing was installed": "other-signer",
            "the update feed did not serve a valid manifest": "feed-invalid",
            "the update feed request failed: 404": "feed-unreachable",
            "the update feed request timed out": "feed-timeout",
            "a sentence no update step writes": "other",
            "update not started: couldn't get a copy of Blowhorn 3.0.29 to restore if the update fails · x": "no-rollback-copy",
        }
        for text, word in cases.items():
            with self.subTest(word=word):
                self.assertEqual(update_lab.refusal(text), word)
        self.assertEqual(update_lab.refusal(None), "none")

    def test_a_failing_machine_never_leaks_child_output_into_the_public_log(self):
        sentinel = "PRODUCT-SECRET-SENTINEL"
        leaked = subprocess.CompletedProcess([], 3, stdout=sentinel, stderr=sentinel)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            installers = root / "installers"
            installers.mkdir()
            for version in ("3.0.30", "3.0.31", "3.0.32"):
                (installers / f"Blowhorn-{version}-x64-setup.exe").write_bytes(b"MZ")
            places = update_lab.Places(
                {"LOCALAPPDATA": str(root / "local"), "APPDATA": str(root / "roaming"), "USERPROFILE": str(root / "home")}
            )
            places.install_dir.mkdir(parents=True)
            (places.install_dir / "Uninstall Blowhorn.exe").write_bytes(b"MZ")
            log = io.StringIO()
            with mock.patch.object(update_lab, "Places", return_value=places), mock.patch.object(
                update_lab, "existing_install", return_value=""
            ), mock.patch.object(update_lab, "run", return_value=leaked), mock.patch.object(
                update_lab, "stop_blowhorn"
            ), contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
                code = update_lab.main(["--installers", str(installers), "--versions", "3.0.30", "3.0.31", "3.0.32"])
        self.assertEqual(code, 1)
        self.assertNotIn(sentinel, log.getvalue())
        lines = log.getvalue().splitlines()
        self.assertIn("update-lab: something failed", lines)
        self.assertTrue(any(line.startswith("update-lab: uninstall exit") for line in lines))
        for line in lines:
            self.assertRegex(line, r"^update-lab: ")


class ProbeTest(unittest.TestCase):
    # A probe line is public: an Electron process is named only by a fixed kind, never by its command line.
    def test_a_process_is_named_by_its_electron_type_and_nothing_else(self):
        cases = {
            r'"C:\\Users\\runneradmin\\AppData\\Local\\Programs\\blowhorn-desktop\\Blowhorn.exe"': "main",
            r'"C:\\x\\Blowhorn.exe" --type=renderer --user-data-dir="C:\\x" --app-path="C:\\x\\app.asar"': "renderer",
            r'"C:\\x\\Blowhorn.exe" --type=gpu-process --gpu-preferences=UAAAAAAAAADgAAAEAAAAAAAAAAAAAAAAAABgAAEAAAAAAAAA': "gpu-process",
            r'"C:\\x\\Blowhorn.exe" --type=utility --utility-sub-type=network.mojom.NetworkService': "utility",
            r'"C:\\x\\Blowhorn.exe" --type=secret-sauce': "other",
        }
        for command_line, kind in cases.items():
            with self.subTest(kind=kind):
                self.assertEqual(update_lab.process_kind(command_line), kind)

    def test_a_number_prints_only_when_it_is_an_integer(self):
        self.assertEqual(update_lab.number(104857600), "104857600")
        self.assertEqual(update_lab.number(None), "none")
        self.assertEqual(update_lab.number("C:\\Users"), "none")
        self.assertEqual(update_lab.number(True), "none")


class HelperStateTest(unittest.TestCase):
    # The helper's failure sentences as update-windows-helper.ts writes them; a probe prints only their fixed words.
    def test_a_helper_failure_is_named_by_its_fixed_words_never_its_text(self):
        cases = {
            "the installer ended without installing Blowhorn 3.0.31": "setup-installed-nothing",
            "the installer did not finish within 300 seconds": "setup-timeout",
            "the new version did not report a healthy start within 90 seconds": "never-healthy",
            "the installer could not run: Access to C:\\Users\\runneradmin is denied": "setup-could-not-run",
            "the new version did not report a healthy start within 90 seconds; the previous installer did not put the previous version back": "never-healthy+rollback-installed-nothing",
            "the installer could not run: the installer could not be started (code 9)": "setup-not-started",
            "a sentence the helper never writes": "other",
        }
        for text, words in cases.items():
            with self.subTest(words=words):
                self.assertEqual(update_lab.helper_failure(text), words)
        self.assertEqual(update_lab.helper_failure(None), "none")

    def test_an_outcome_prints_its_flags_and_failure_words_only(self):
        outcome = {"ok": False, "version": "3.0.32", "restored": True, "error": "the new version did not report a healthy start within 90 seconds"}
        self.assertEqual(update_lab.outcome_words(outcome), "ok no restored yes failure never-healthy")
        self.assertEqual(update_lab.outcome_words({"ok": "true"}), "ok unreadable restored unreadable failure none")
        self.assertEqual(update_lab.outcome_words(None), "none")


class VersionsTest(unittest.TestCase):
    def test_the_lab_builds_the_product_version_and_the_next_two_patches(self):
        self.assertEqual(update_lab_build.lab_versions(json.dumps({"version": "3.0.29"})), ["3.0.29", "3.0.30", "3.0.31"])

    def test_a_version_that_is_not_x_y_z_is_refused(self):
        with self.assertRaises(update_lab_build.BuildError):
            update_lab_build.lab_versions(json.dumps({"version": "3.0.29-beta.1"}))

    def test_the_app_digest_changes_with_any_built_file_and_only_then(self):
        # The never-healthy rebuild must change the built app; a switch the product ignores leaves it as it was.
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "main").mkdir()
            (out / "main" / "index.js").write_text("healthy()")
            (out / "preload.js").write_text("bridge()")
            first = update_lab_build.app_digest(out)
            (out / "main" / "index.js").write_text("healthy()")
            self.assertEqual(update_lab_build.app_digest(out), first)
            (out / "main" / "index.js").write_text("never()")
            self.assertNotEqual(update_lab_build.app_digest(out), first)

    def test_the_build_part_never_holds_a_certificate(self):
        env = {"PATH": "p", "CSC_LINK": "x", "CSC_KEY_PASSWORD": "y", "WIN_CSC_LINK": "z", "WIN_CSC_KEY_PASSWORD": "w"}
        self.assertEqual(update_lab_build.without_signing(env), {"PATH": "p"})


class BuildEnvTest(unittest.TestCase):
    """build() with its process runner and signer faked at the boundary: the env each build step is handed."""

    def run_build(self, inherited, never_healthy_changes_app=True):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        desktop = root / "desktop"
        (desktop / "out").mkdir(parents=True)
        (desktop / "package.json").write_text(json.dumps({"version": "3.0.29"}))
        calls = []

        def fake_run_logged(cmd, *, label, log, timeout_s, cwd, env, prefix):
            calls.append((label, dict(env)))
            if env.get("BLOWHORN_LAB_NEVER_HEALTHY") == "1" and never_healthy_changes_app:
                (desktop / "out" / "main.js").write_text("never healthy")
            if label.endswith("installer"):
                release = desktop / "release"
                release.mkdir(exist_ok=True)
                (release / f"Blowhorn-{env['BUILD_VERSION']}-x64-setup.exe").write_bytes(b"MZ")
            return 0, "", ""

        with mock.patch.object(update_lab_build, "run_logged", fake_run_logged), mock.patch.object(
            update_lab_build, "make_certificate", return_value="A" * 40
        ), mock.patch.object(update_lab_build, "signer_of", return_value="A" * 40):
            update_lab_build.build(desktop, root / "installers", root / "logs", root / "temp", inherited)
        return calls

    def test_every_step_sets_the_lab_flag_and_only_the_c_app_build_sets_never_healthy(self):
        calls = self.run_build({"BLOWHORN_LAB_NEVER_HEALTHY": "1", "PATH": "x"})
        self.assertTrue(calls)
        for label, env in calls:
            self.assertEqual(env["BLOWHORN_WINDOWS_UPDATE_LAB"], "1", label)
        never_healthy = [label for label, env in calls if env.get("BLOWHORN_LAB_NEVER_HEALTHY") == "1"]
        self.assertEqual(never_healthy, ["the never-healthy app", "the 3.0.31 installer"])

    def test_signing_secrets_reach_only_the_installer_steps(self):
        calls = self.run_build({"CSC_LINK": "inherited", "WIN_CSC_KEY_PASSWORD": "inherited"})
        for label, env in calls:
            signed = "CSC_LINK" in env
            self.assertEqual(signed, label.endswith("installer"), label)
            self.assertNotIn("WIN_CSC_KEY_PASSWORD", env, label)

    def test_each_installer_is_packed_right_after_an_engine_build_of_its_own_version(self):
        # Fix for the update lab reporting A's engine version after the update to B: one engine served all three.
        calls = self.run_build({})
        engine = "the engine and the app"
        for version in ("3.0.29", "3.0.30", "3.0.31"):
            index = [label for label, _ in calls].index(f"the {version} installer")
            builds = [(label, env) for label, env in calls[:index] if label == engine or label.endswith("engine and app")]
            self.assertEqual(builds[-1][1].get("BUILD_VERSION"), version, version)

    def test_a_never_healthy_rebuild_that_changes_nothing_stops_the_lab(self):
        with self.assertRaisesRegex(update_lab_build.BuildError, "no such switch"):
            self.run_build({}, never_healthy_changes_app=False)


class ServiceFactsTest(unittest.TestCase):
    """The service facts the update lab asserts after an in-place update (issue 6459 and the update-on-duty part)."""

    def test_running_pid_reads_only_a_running_task(self):
        self.assertEqual(update_lab.running_pid({"state": {"running": 4242}}), 4242)
        self.assertIsNone(update_lab.running_pid({"state": "registered"}))
        self.assertIsNone(update_lab.running_pid({"state": "stopped"}))
        self.assertIsNone(update_lab.running_pid({"state": {"running": True}}))
        self.assertIsNone(update_lab.running_pid(None))

    def test_service_block_needs_an_object(self):
        self.assertEqual(update_lab.service_block({"service": {"state": "absent"}}), {"state": "absent"})
        self.assertIsNone(update_lab.service_block({"service": "running"}))
        self.assertIsNone(update_lab.service_block(None))

    def test_update_record_complete_needs_the_version_and_complete(self):
        with tempfile.TemporaryDirectory() as folder:
            user_data = Path(folder)
            record = {"entries": [
                {"version": "3.0.30", "service": {"status": "pending"}},
                {"version": "3.0.31", "service": {"status": "complete", "at": "2026-12-21T12:00:00Z", "task": "running", "loopVersion": "3.0.31"}},
            ]}
            (user_data / "update-record.json").write_text(json.dumps(record), encoding="utf-8")
            self.assertTrue(update_lab.update_record_complete(user_data, "3.0.31"))
            self.assertFalse(update_lab.update_record_complete(user_data, "3.0.30"))
            self.assertFalse(update_lab.update_record_complete(user_data, "3.0.32"))

    def test_update_record_missing_is_not_complete(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertFalse(update_lab.update_record_complete(Path(folder), "3.0.31"))

    def test_recorded_version_reads_the_service_version_file(self):
        with tempfile.TemporaryDirectory() as folder:
            user_data = Path(folder)
            (user_data / "windows-service-version.txt").write_text("3.0.31\n", encoding="utf-8")
            self.assertEqual(update_lab.recorded_version(user_data), "3.0.31")
            self.assertEqual(update_lab.recorded_version(user_data / "missing"), "")



class EngineExeTest(unittest.TestCase):
    # Fix for the lab running the app's own Blowhorn.exe with engine arguments: the engine is read from resources only.
    def test_the_engine_is_the_resources_copy_never_the_apps_exe(self):
        with tempfile.TemporaryDirectory() as tmp:
            install = Path(tmp)
            (install / "Blowhorn.exe").write_bytes(b"MZ")
            self.assertIsNone(update_lab.engine_exe(install))
            engine = install / "resources" / "engine" / "bin" / "blowhorn.exe"
            engine.parent.mkdir(parents=True)
            engine.write_bytes(b"MZ")
            self.assertEqual(update_lab.engine_exe(install), engine)

if __name__ == "__main__":
    unittest.main()
