"""Run the pinned Hugo from a test the way `npm run` runs it.

`make setup` installs hugo-extended and Dart Sass (sass-embedded) into
node_modules/.bin. Hugo finds postcss there by itself, but it looks for the
`sass` binary only on PATH, and Docsy's stylesheet needs it. `npm run` puts
node_modules/.bin on PATH; a test that calls Hugo directly has to do the same,
or every build that renders a docs page fails with "Dart Sass not found".
"""

import os
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BIN = ROOT / "node_modules" / ".bin"


def hugo_binary():
    """The pinned hugo, else a system one, else None."""
    pinned = BIN / "hugo"
    return str(pinned) if pinned.is_file() else shutil.which("hugo")


def run_hugo(args):
    """Run hugo with args, node_modules/.bin first on PATH, capturing text output."""
    env = dict(os.environ)
    env["PATH"] = os.pathsep.join(filter(None, (str(BIN), env.get("PATH"))))
    return subprocess.run([hugo_binary(), *args], capture_output=True, text=True, check=False, env=env)
