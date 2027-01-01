#!/usr/bin/env python3
"""Build the update lab's three installers of one product commit, signed by a throwaway certificate. Run on the runner.

The Windows update lab (update_lab.py) needs installers the running app will take: the app refuses an installer
whose signer is not its own (update-installer-windows.ts signerRefusal), and every public release predates the update
code. So it builds its own, from product/desktop:

  1. the build part once (package_part.mjs build: the Rust-only engine and the app), with no certificate in reach;
  2. a throwaway code-signing certificate, made here in the runner user's store, exported to a PFX under RUNNER_TEMP
     with a random password that never leaves this process, and removed from the store with its key at once. It is
     not the preview certificate, and nothing here reads the windows-preview-signing secrets;
  3. the installer part three times, each signed with that PFX: version A (the product's own version), version B
     (A's patch + 1) and version C (A's patch + 2). C's app is built again first with NEVER_HEALTHY_ENV set, the
     product's lab-only switch for a build that never reports a healthy start, which every release build leaves off
     (a rebuild that changes no file under out/ stops the lab: the commit has no such switch);
  4. the PFX is deleted, whatever happened.

Every command's output goes to a private log under --log-dir (build-dmg/timed_run.py), never printed; the step output
is fixed labels, exit statuses, the three versions and the throwaway signer's thumbprint, which is public.
It writes `versions=<A> <B> <C>` to GITHUB_OUTPUT.

Usage: update_lab_build.py --desktop product/desktop --out <dir> --log-dir <dir>
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "build-dmg"))
from timed_run import run_logged  # noqa: E402

PACKAGE_PART = HERE / "package_part.mjs"
# The product's lab-only build switch: an app built with it set never writes its healthy start.
NEVER_HEALTHY_ENV = "BLOWHORN_LAB_NEVER_HEALTHY"
UPDATE_LAB_ENV = "BLOWHORN_WINDOWS_UPDATE_LAB"
SIGNING_ENV = ("CSC_LINK", "CSC_KEY_PASSWORD", "WIN_CSC_LINK", "WIN_CSC_KEY_PASSWORD")
SUBJECT = "CN=Blowhorn Update Lab"
PREFIX = "update-lab-build"
# Made in the user's store, exported, then removed with its private key; the thumbprint is the one line printed.
MAKE_CERT = (
    "$ErrorActionPreference = 'Stop'; "
    "$c = New-SelfSignedCertificate -Type CodeSigningCert -Subject $env:BLOWHORN_LAB_SUBJECT "
    "-CertStoreLocation Cert:\\CurrentUser\\My -KeyExportPolicy Exportable -KeyAlgorithm RSA -KeyLength 3072 "
    "-HashAlgorithm SHA256 -NotAfter (Get-Date).AddDays(2); "
    "try { $pw = ConvertTo-SecureString -String $env:BLOWHORN_LAB_PASSWORD -AsPlainText -Force; "
    "Export-PfxCertificate -Cert $c -FilePath $env:BLOWHORN_LAB_PFX -Password $pw | Out-Null } "
    "finally { Remove-Item -LiteralPath ('Cert:\\CurrentUser\\My\\' + $c.Thumbprint) -DeleteKey }; "
    "$c.Thumbprint"
)
SIGNER = "(Get-AuthenticodeSignature -LiteralPath $env:BLOWHORN_LAB_FILE).SignerCertificate.Thumbprint"


class BuildError(RuntimeError):
    pass


def say(line):
    print(f"{PREFIX}: {line}", flush=True)


def lab_versions(package_json: str) -> list[str]:
    """A, B and C from the product's package.json version X.Y.Z: X.Y.Z, X.Y.(Z+1), X.Y.(Z+2)."""
    version = str(json.loads(package_json).get("version", ""))
    match = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", version)
    if not match:
        raise BuildError(f"the product's desktop version is not X.Y.Z: {version!r}")
    major, minor, patch = (int(part) for part in match.groups())
    return [f"{major}.{minor}.{patch + step}" for step in range(3)]


def without_signing(env: dict) -> dict:
    return {name: value for name, value in env.items() if name not in SIGNING_ENV}


def powershell(script: str, **values) -> subprocess.CompletedProcess:
    env = dict(os.environ, **{f"BLOWHORN_LAB_{name.upper()}": str(value) for name, value in values.items()})
    return subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", script], env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL)


def make_certificate(pfx: Path, password: str) -> str:
    """The throwaway certificate's thumbprint, once its PFX is written and the store holds it no more."""
    pfx.parent.mkdir(parents=True, exist_ok=True)
    done = powershell(MAKE_CERT, subject=SUBJECT, password=password, pfx=pfx)
    thumbprint = (done.stdout.strip().splitlines() or [""])[-1].strip().upper()
    if done.returncode != 0 or not re.fullmatch(r"[0-9A-F]{40}", thumbprint) or not pfx.is_file():
        raise BuildError(f"the throwaway certificate could not be made (exit {done.returncode})")
    return thumbprint


def signer_of(path: Path) -> str:
    done = powershell(SIGNER, file=path)
    return (done.stdout.strip().splitlines() or [""])[-1].strip().upper() if done.returncode == 0 else ""


def app_digest(out: Path) -> str:
    """One sha256 over the built app (electron-vite's out/): every file's path under it and its bytes."""
    digest = hashlib.sha256()
    for path in sorted(p for p in out.rglob("*") if p.is_file()):
        digest.update(path.relative_to(out).as_posix().encode() + b"\0")
        digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def step(cmd: list[str], label: str, desktop: Path, log: Path, minutes: float, env: dict) -> None:
    status, _, _ = run_logged(cmd, label=label, log=log, timeout_s=minutes * 60, cwd=desktop, env=env, prefix=PREFIX)
    if status != 0:
        raise BuildError(f"{label} failed (exit {status}); run pnpm package:win in a local checkout of the same ref to see why")


def build(desktop: Path, out: Path, logs: Path, temp: Path, env: dict) -> list[str]:
    versions = lab_versions((desktop / "package.json").read_text(encoding="utf-8"))
    say(f"versions: {' '.join(versions)}")
    base = dict(without_signing(env), **{UPDATE_LAB_ENV: "1"})
    base.pop(NEVER_HEALTHY_ENV, None)
    node = shutil.which("node") or "node"
    pnpm = shutil.which("pnpm") or "pnpm"
    step([node, str(PACKAGE_PART), "build"], "the engine and the app", desktop, logs / "build.log", 40, dict(base, BUILD_VERSION=versions[0]))
    pfx = temp / "update-lab-signer" / "lab.pfx"
    password = secrets.token_urlsafe(24)
    try:
        thumbprint = make_certificate(pfx, password)
        say(f"throwaway signer: {thumbprint}")
        out.mkdir(parents=True, exist_ok=True)
        release = desktop / "release"
        for index, version in enumerate(versions):
            never_healthy = index == 2
            env_for = dict(base, BUILD_VERSION=version)
            # Each installer carries an engine built as its own version, as a release does (BUILD_VERSION reaches the
            # engine's build script); one engine for all three would report A's version after the update to B.
            if index > 0:
                step([node, str(PACKAGE_PART), "build"], f"the {version} engine and app", desktop, logs / f"build-{version}.log", 40, env_for)
            if never_healthy:
                env_for[NEVER_HEALTHY_ENV] = "1"
                healthy = app_digest(desktop / "out")
                step([pnpm, "build"], "the never-healthy app", desktop, logs / "build-never-healthy.log", 15, env_for)
                if app_digest(desktop / "out") == healthy:
                    raise BuildError(f"the app built with {NEVER_HEALTHY_ENV}=1 is the healthy app; this commit has no such switch")
            shutil.rmtree(release, ignore_errors=True)
            signed = dict(env_for, CSC_LINK=str(pfx), CSC_KEY_PASSWORD=password)
            step([node, str(PACKAGE_PART), "installer"], f"the {version} installer", desktop, logs / f"installer-{version}.log", 25, signed)
            name = f"Blowhorn-{version}-x64-setup.exe"
            if not (release / name).is_file():
                raise BuildError(f"the installer step wrote no {name}")
            shutil.move(str(release / name), out / name)
            if signer_of(out / name) != thumbprint:
                raise BuildError(f"{name} is not signed by the throwaway signer")
            say(f"{name}: built and signed{' (never reports healthy)' if never_healthy else ''}")
    finally:
        shutil.rmtree(pfx.parent, ignore_errors=True)
        say("throwaway signer: deleted")
    return versions


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--desktop", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--log-dir", required=True, type=Path)
    args = parser.parse_args(argv)
    if sys.platform != "win32":
        say("the installers are built on Windows")
        return 1
    temp = Path(os.environ.get("RUNNER_TEMP") or args.log_dir.parent)
    try:
        versions = build(args.desktop.resolve(), args.out.resolve(), args.log_dir.resolve(), temp, dict(os.environ))
    except BuildError as error:
        say(str(error))
        return 1
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
            output.write(f"versions={' '.join(versions)}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
