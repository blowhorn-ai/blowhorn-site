#!/usr/bin/env python3
"""Unit tests for cross-platform command resolution and pinned_hugo."""

import os
import unittest
from pathlib import Path
from unittest import mock

import command_utils
import pinned_hugo


class CommandUtilsTest(unittest.TestCase):
    def test_resolve_command_returns_which_result_when_found(self):
        with mock.patch("command_utils.shutil.which", return_value=r"C:\Program Files\nodejs\npx.cmd") as m:
            self.assertEqual(command_utils.resolve_command("npx"), r"C:\Program Files\nodejs\npx.cmd")
            m.assert_called_once_with("npx", path=None)

    def test_resolve_command_falls_back_to_original_name(self):
        with mock.patch("command_utils.shutil.which", return_value=None):
            self.assertEqual(command_utils.resolve_command("nonexistent-tool"), "nonexistent-tool")

    def test_hugo_binary_checks_pinned_bin_before_system_path(self):
        with mock.patch("pinned_hugo.shutil.which", side_effect=[r"C:\repo\node_modules\.bin\hugo.cmd"]) as m:
            self.assertEqual(pinned_hugo.hugo_binary(), r"C:\repo\node_modules\.bin\hugo.cmd")
            m.assert_called_once_with("hugo", path=str(pinned_hugo.BIN))

    def test_hugo_binary_falls_back_to_system_hugo(self):
        with mock.patch("pinned_hugo.shutil.which", side_effect=[None, "/usr/local/bin/hugo"]) as m:
            self.assertEqual(pinned_hugo.hugo_binary(), "/usr/local/bin/hugo")
            self.assertEqual(m.call_count, 2)

    def test_run_hugo_path_order_by_platform(self):
        captured = {}

        def fake_run(cmd, **kwargs):
            captured["cmd"] = cmd
            captured["path"] = kwargs["env"]["PATH"]
            return mock.Mock(returncode=0, stdout="", stderr="")

        with mock.patch("pinned_hugo.hugo_binary", return_value="hugo-bin"), mock.patch(
            "pinned_hugo.subprocess.run", side_effect=fake_run
        ):
            with mock.patch("pinned_hugo.os.name", "nt"):
                pinned_hugo.run_hugo(["version"])
                nt_parts = captured["path"].split(os.pathsep)
                self.assertEqual(nt_parts[0], str(pinned_hugo.BIN))
                self.assertNotIn(str(pinned_hugo.SASS), nt_parts)

            with mock.patch("pinned_hugo.os.name", "posix"):
                pinned_hugo.run_hugo(["version"])
                posix_parts = captured["path"].split(os.pathsep)
                self.assertEqual(posix_parts[0], str(pinned_hugo.SASS))
                self.assertEqual(posix_parts[1], str(pinned_hugo.BIN))

    def test_script_command_selects_interpreter_on_windows(self):
        import tempfile

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            py_script = root / "tool.sh"
            py_script.write_text("#!/usr/bin/env python3\nprint('hi')\n", encoding="utf-8")
            sh_script = root / "run.sh"
            sh_script.write_text("#!/usr/bin/env bash\necho hi\n", encoding="utf-8")
            with mock.patch("command_utils._is_windows", return_value=True), mock.patch(
                "command_utils.resolve_command", return_value="bash.exe"
            ):
                self.assertEqual(command_utils.script_command(py_script)[0], command_utils.sys.executable)
                self.assertEqual(command_utils.script_command(sh_script), ["bash.exe", str(sh_script)])
            with mock.patch("command_utils._is_windows", return_value=False):
                self.assertEqual(command_utils.script_command(str(py_script)), [str(py_script)])
                self.assertEqual(command_utils.script_command(str(sh_script)), [str(sh_script)])

    def test_write_python_stub_creates_cmd_wrapper_on_windows(self):
        import tempfile

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            with mock.patch("command_utils._is_windows", return_value=True):
                stub = command_utils.write_python_stub(root, "fake-gh", "#!/usr/bin/env python3\nprint('ok')\n")
                self.assertEqual(stub, root / "fake-gh.cmd")
                self.assertTrue((root / "fake-gh.py").is_file())
                self.assertIn("fake-gh.py", stub.read_text(encoding="ascii"))
                with mock.patch("command_utils.resolve_command", return_value=str(stub)):
                    self.assertEqual(
                        command_utils.command_argv("fake-gh", "api", "a?x=1&y=2"),
                        [command_utils.sys.executable, str(root / "fake-gh.py"), "api", "a?x=1&y=2"],
                    )


if __name__ == "__main__":
    unittest.main()
