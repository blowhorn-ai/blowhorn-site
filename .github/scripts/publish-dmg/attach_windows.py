#!/usr/bin/env python3
"""Attach a late Windows preview build to an already published vX.Y.Z release.

attach-windows.yml step `make windows-attach`, after `make dmg-windows` has
verified the build-windows.yml run and staged dist/windows/. This is the only
path that touches a published release, and it does two things to it:

- uploads the installer, its .sha256 and Blowhorn-Preview.cer, never with
  --clobber;
- replaces the "no preview build" line release.sh wrote in the notes with the
  Windows lines. Notes without that line are left as they are.

It refuses a draft (publish-dmg.yml and the desktop cut own drafts), an
immutable release, a release without this version's Mac DMG, and a release
holding any of the three names with different bytes. A rerun after a partial
upload adds only what is missing.

Env: VERSION (vX.Y.Z), GH_TOKEN (contents: write), GH_REPO.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

VERSION = re.compile(r"v(\d+\.\d+\.\d+(?:-[0-9A-Za-z.]+)?)")
STAGED = Path("dist/windows")
CERTIFICATE = "Blowhorn-Preview.cer"
NO_WINDOWS = "- Windows: no preview build in this release."
DIGEST_RETRIES = 5
DIGEST_DELAY_SECONDS = 2


class AttachError(Exception):
    pass


def gh(*args: str) -> str:
    done = subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8")
    if done.returncode != 0:
        raise AttachError(f"gh {' '.join(args[:2])} failed: {done.stderr.strip()[:300]}")
    return done.stdout


def fingerprint(path: Path) -> tuple[str, int]:
    data = path.read_bytes()
    return "sha256:" + hashlib.sha256(data).hexdigest(), len(data)


def read_release(tag: str, repo: str) -> dict:
    release = json.loads(gh("api", f"repos/{repo}/releases/tags/{tag}"))
    if release.get("draft") is not False:
        raise AttachError(f"release {tag} is not published; attach to a draft through the publish or the cut")
    if release.get("immutable"):
        raise AttachError(f"release {tag} is immutable; GitHub takes no new assets on it")
    return release


def classify_files(release: dict, files: list[Path]) -> tuple[list[Path], list[Path]]:
    """(missing, digest-pending) staged files; a different file under one of the names refuses.

    GitHub can list a just-uploaded asset before it computes the digest. A
    held asset with no digest yet and the staged size is pending, not
    different; the caller re-reads the release until the digest appears.
    """
    held = {asset["name"]: (asset.get("digest"), asset.get("size")) for asset in release.get("assets", [])}
    missing, pending = [], []
    for file in files:
        if file.name not in held:
            missing.append(file)
        elif held[file.name] == fingerprint(file):
            continue
        elif held[file.name][0] is None and held[file.name][1] == fingerprint(file)[1]:
            pending.append(file)
        else:
            raise AttachError(f"release already holds a different {file.name}; refusing to replace it")
    return missing, pending


def windows_notes(body: str, repo: str, tag: str, installer: str) -> str:
    """body with only the "no preview build" line replaced."""
    lines = (
        f"- Windows (preview, 64-bit Windows 10 or 11): `{installer}`. It is signed with our own preview "
        f"certificate (`CN=Blowhorn Preview`, attached as `{CERTIFICATE}`), so Windows SmartScreen asks once: "
        "choose **More info**, then **Run anyway**. Install guide: "
        "https://blowhorn.ai/docs/how-to/set-up/install-on-windows-preview/\n"
        f"- Download: https://github.com/{repo}/releases/download/{tag}/{installer}"
    )
    return body.replace(NO_WINDOWS, lines, 1)


def attach(env: dict) -> None:
    match = VERSION.fullmatch(env.get("VERSION", ""))
    repo = env.get("GH_REPO", "")
    if not match or not repo:
        raise AttachError("VERSION (vX.Y.Z) and GH_REPO are required")
    tag, bare = env["VERSION"], match.group(1)
    installer = f"Blowhorn-{bare}-x64-setup.exe"
    files = [STAGED / installer, STAGED / f"{installer}.sha256", STAGED / CERTIFICATE]
    absent = [file.name for file in files if not file.is_file() or not file.stat().st_size]
    if absent:
        raise AttachError(f"{STAGED} lacks {', '.join(absent)}; run make dmg-windows with WINDOWS_RUN_ID first")

    release = read_release(tag, repo)
    mac = f"Blowhorn-{bare}-mac-universal.dmg"
    if mac not in {asset["name"] for asset in release.get("assets", [])}:
        raise AttachError(f"release {tag} has no {mac}; it is not this version's desktop release")
    missing, _pending = classify_files(release, files)
    if missing:
        gh("release", "upload", tag, *[str(file) for file in missing], "--repo", repo)

    for attempt in range(DIGEST_RETRIES + 1):
        release = read_release(tag, repo)
        missing, pending = classify_files(release, files)
        if not missing and not pending:
            break
        if missing:
            raise AttachError(f"release {tag} still lacks a Windows file after the upload")
        if attempt == DIGEST_RETRIES:
            names = ", ".join(file.name for file in pending)
            raise AttachError(f"release {tag} holds {names} with the staged size but no digest yet; rerun to verify")
        time.sleep(DIGEST_DELAY_SECONDS)
    print(f"windows-attach: {tag} holds {', '.join(file.name for file in files)} with the staged digests")

    body = release.get("body") or ""
    notes = windows_notes(body, repo, tag, installer)
    if notes != body:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "notes.md"
            path.write_text(notes, encoding="utf-8")
            gh("release", "edit", tag, "--repo", repo, "--notes-file", str(path))
        print("windows-attach: the notes now list the Windows preview")
    elif installer in body:
        print("windows-attach: the notes already list the Windows preview; unchanged")
    else:
        print("windows-attach: no \"no preview build\" line in the notes and no Windows installer listed; notes unchanged")


def main() -> int:
    try:
        attach(dict(os.environ))
    except AttachError as error:
        print(f"::error::windows-attach: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
