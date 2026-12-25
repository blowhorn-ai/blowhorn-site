"""Cross-platform command and test-stub helpers for check scripts and tests."""

import os
import shutil
import sys
from pathlib import Path


def _is_windows() -> bool:
    return os.name == "nt"


def resolve_command(name: str, *, path: str | None = None) -> str:
    """Resolve *name* via shutil.which so Windows .cmd/.bat wrappers work with subprocess.run."""
    return shutil.which(name, path=path) or name


def command_argv(name: str, *args: str, path: str | None = None) -> list[str]:
    """Build argv for *name* + *args*, bypassing cmd.exe for write_python_stub wrappers.

    Windows cmd.exe splits unquoted '&' in query strings (e.g. URLs passed to
    `gh api ...?a=1&b=2`) when running a .cmd wrapper. If *name* resolves to a
    .cmd file with a sibling .py file created by write_python_stub, invoke
    sys.executable on the .py file directly so arguments pass verbatim.
    """
    resolved = resolve_command(name, path=path)
    if _is_windows() and resolved.lower().endswith(".cmd"):
        sibling_py = Path(resolved).with_suffix(".py")
        if sibling_py.is_file():
            return [sys.executable, str(sibling_py), *args]
    return [resolved, *args]


def script_command(path: str | Path) -> list[str]:
    """Build an argv prefix to execute a script on any platform.

    On POSIX, returns [str(path)] so the OS handles the shebang directly.
    On Windows, inspects the shebang line and prepends sys.executable for
    Python scripts or bash for shell scripts.
    """
    if not _is_windows():
        return [str(path)]
    script = Path(path)
    try:
        first_line = script.read_text(encoding="utf-8", errors="replace").splitlines()[0]
    except (OSError, IndexError):
        first_line = ""
    if first_line.startswith("#!"):
        shebang = first_line.lower()
        if "python" in shebang:
            return [sys.executable, str(script)]
        if "bash" in shebang or shebang.rstrip().endswith("/sh") or " sh" in shebang:
            return [resolve_command("bash"), str(script)]
    if script.suffix.lower() == ".py":
        return [sys.executable, str(script)]
    if script.suffix.lower() == ".sh":
        return [resolve_command("bash"), str(script)]
    return [str(script)]


def write_python_stub(directory: Path, name: str, body: str) -> Path:
    """Write an executable Python stub script in *directory*.

    On POSIX, writes *directory / name* with mode 0o755.
    On Windows, writes *directory / f"{name}.py"* plus a *directory / f"{name}.cmd"*
    wrapper so the stub can be invoked both by direct path and via PATH lookup.
    """
    if not _is_windows():
        stub = directory / name
        stub.write_text(body, encoding="utf-8")
        stub.chmod(0o755)
        return stub
    py_path = directory / f"{name}.py"
    py_path.write_text(body, encoding="utf-8")
    cmd_path = directory / f"{name}.cmd"
    cmd_path.write_text(f'@echo off\r\n"{sys.executable}" "%~dp0{name}.py" %*\r\n', encoding="ascii")
    return cmd_path
