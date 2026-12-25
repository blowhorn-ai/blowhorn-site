"""Cross-platform command resolution helpers for check scripts and tests."""

import shutil


def resolve_command(name: str, *, path: str | None = None) -> str:
    """Resolve *name* via shutil.which so Windows .cmd/.bat wrappers work with subprocess.run."""
    return shutil.which(name, path=path) or name
