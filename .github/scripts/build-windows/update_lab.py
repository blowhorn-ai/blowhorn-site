#!/usr/bin/env python3
"""The Windows in-app update lab: does an installed Blowhorn update itself in place, and roll back? Run on the runner.

windows-product-ci.yml's "Windows update lab" job builds three installers of one product commit
(update_lab_build.py): version A, version B, and version C, a build that never reports a healthy start. All three
carry one throwaway signer, so the app's signer check passes exactly as it does between two preview releases. Then:

  install   A installs silently into its default per-user folder, as a person's install does, and is started with
            its update check aimed at a loopback feed (BLOWHORN_E2E_UPDATE_FEED_URL, which the app takes only on a
            loopback address) and its DevTools port open (BLOWHORN_REMOTE_DEBUGGING_PORT). A must set its sign-in task and
            register the Chrome host key, so the passes below can show they survive. Both variables are also set
            in the user-profile environment for the lab's run: the new version the installer's --force-run starts
            (through WMI) and a previous version NSIS's interrupted-setup watcher reopens get only that environment,
            not the app's, and every copy must reach the same feed and port.
  update    The feed offers B, with A's own installer as the rollback copy. The lab asks the running app to check and
            to update (the preload's checkForUpdates and installUpdate, what Update now calls). A quits, its helper
            runs B's installer, and B starts: Installed apps lists B, B writes its healthy start, a Blowhorn.exe of
            version B runs from the install folder, the sign-in task is still there, B registers the host key
            again (the installer removes it), and no installer copy is left in the update cache.
  rollback  B is started again the same way and the feed offers C, with B's installer as the rollback copy. C installs
            and never reports healthy, so the helper puts B back: Installed apps lists B again, B runs, the app tells
            the person the previous version was restored, the task survives, the key is registered again, and no
            installer copy is left.
  cleanup   Blowhorn is stopped and uninstalled, the task, the host key and the two user-profile variables are
            removed whatever happened. So the lab refuses to start where Blowhorn is already installed: it is for a
            throwaway runner, never a person's PC. Its screenshots are the app's own page, taken over DevTools.

This site is public and the product is private: each check prints a fixed label and ok or failed. The versions are
the lab's own numbers. Nothing the product prints is echoed; an update refusal is named by one fixed word from
REFUSALS, never by its text.

Usage: update_lab.py --installers <dir> --versions <A> <B> <C>
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import re
import socket
import struct
import subprocess
import sys
import threading
import time
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import chrome_lab  # noqa: E402  (the task name and the host key)

FEED_ENV = "BLOWHORN_E2E_UPDATE_FEED_URL"
DEBUG_PORT_ENV = "BLOWHORN_REMOTE_DEBUGGING_PORT"
UNINSTALL_ROOT = r"HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall"
VERSION = re.compile(r"\d+\.\d+\.\d+")
# How long each wait may take: the helper's setup limit is 300 s and its healthy grace 90 s.
APP_START_S = 120
REGISTRATIONS_S = 180
INSTALL_S = 420
HEALTHY_S = 180
ROLLBACK_S = 900
LEFTOVER_S = 120
OUTCOME_S = 240
# Each of the two app downloads is allowed 900 s. Let them return their own
# failure (plus the two feed checks) before calling it a DevTools timeout.
INSTALL_REPLY_S = 2 * 900 + 60
APP_EXIT_S = 180
EXPECTED_CLOSE_S = 10
FEED_WRITE_IDLE_S = 60
TRANSFER_ROLES = ("offered", "rollback")
# What an update refusal starts with, as one fixed word each. A reply whose text matches none prints "other".
REFUSALS = (
    ("no-sha256", "GitHub states no sha256"),
    ("sha256-mismatch", "does not match the sha256"),
    ("feed-check", "failed the feed's check"),
    ("unsigned", "is not signed"),
    ("signature-broken", "signature does not match its contents"),
    ("signature-not-intact", "signature is not intact"),
    ("other-signer", "not by this Blowhorn's publisher"),
    ("running-unsigned", "carries no signature to compare"),
    ("wrong-version", "installer is version"),
    ("not-newer", "is not newer than this Blowhorn"),
    ("no-rollback-copy", "to restore if the update fails"),
    ("service-unreadable", "couldn't read the background service"),
    ("service-busy", "couldn't stop the background service"),
    ("check-failed", "couldn't confirm the latest version"),
    ("feed-timeout", "the update feed request timed out"),
    ("feed-unreachable", "the update feed request failed"),
    ("feed-invalid", "the update feed did not serve a valid manifest"),
    ("up-to-date", "already up to date"),
    ("not-installed-product", "automatic updates are disabled"),
    ("quit-declined", "installs when you choose Update now again"),
)
# What the app says once a failed update put the previous version back (update-windows-helper.ts outcomeReply).
RESTORED = "the previous version was restored"


def say(label, ok, why=""):
    print(f"update-lab: {label}: {'ok' if ok else 'failed'}{f' ({why})' if why and not ok else ''}", flush=True)
    return ok


def note(text):
    """A line of fixed words and numbers only, such as a probe sample."""
    print(f"update-lab: {text}", flush=True)


def refusal(text):
    """The fixed word for an update refusal, never its text."""
    if not isinstance(text, str) or not text:
        return "none"
    return next((word for word, phrase in REFUSALS if phrase in text), "other")


def run(argv, env=None, timeout=300):
    try:
        return subprocess.run(argv, env=env, capture_output=True, text=True, timeout=timeout, check=False, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired):
        return None


def powershell(script, **values):
    """Run `script` with each value in the environment as BLOWHORN_LAB_<NAME>, never spliced into the script."""
    env = dict(os.environ, **{f"BLOWHORN_LAB_{name.upper()}": str(value) for name, value in values.items()})
    return run(["powershell", "-NoProfile", "-NonInteractive", "-Command", script], env=env)


SET_USER_VARIABLE = "[Environment]::SetEnvironmentVariable($env:BLOWHORN_LAB_NAME, $env:BLOWHORN_LAB_VALUE, 'User')"
CLEAR_USER_VARIABLE = "[Environment]::SetEnvironmentVariable($env:BLOWHORN_LAB_NAME, $null, 'User')"


def lab_variables(feed, port):
    return {FEED_ENV: feed.url, DEBUG_PORT_ENV: str(port)}


def set_user_variables(variables):
    """Put the lab's variables in the user-profile environment, which is all a copy started outside the app gets."""
    done = [powershell(SET_USER_VARIABLE, name=name, value=value) for name, value in variables.items()]
    return say("the feed and the DevTools port are in the user-profile environment", all(d and d.returncode == 0 for d in done))


def clear_user_variables(variables):
    for name in variables:
        powershell(CLEAR_USER_VARIABLE, name=name)


def wait_for(predicate, seconds, step=2.0):
    deadline = time.monotonic() + seconds
    while True:
        value = predicate()
        if value or time.monotonic() >= deadline:
            return value
        time.sleep(step)


# --- where the installed app keeps things --------------------------------------------------------------------------


class Places:
    """The per-user install and the files the update reads and writes, from the runner's own folders."""

    def __init__(self, env=os.environ):
        self.install_dir = Path(env["LOCALAPPDATA"]) / "Programs" / "blowhorn-desktop"
        self.exe = self.install_dir / "Blowhorn.exe"
        self.user_data = Path(env["APPDATA"]) / "Blowhorn"
        self.update_cache = self.user_data / "update-cache"
        self.healthy = Path(env["USERPROFILE"]) / ".config" / "blowhorn" / "update-healthy"


def installed_version(install_dir):
    """The version Installed apps lists for the Blowhorn install in `install_dir`, or ''; the helper's own rule."""
    script = (
        "$prefix = $env:BLOWHORN_LAB_DIR.TrimEnd('\\') + '\\'; "
        "foreach ($key in (Get-ChildItem -LiteralPath $env:BLOWHORN_LAB_ROOT -ErrorAction SilentlyContinue)) { "
        "$item = Get-ItemProperty -LiteralPath $key.PSPath -ErrorAction SilentlyContinue; "
        "if ($item -and ([string]$item.DisplayName).StartsWith('Blowhorn') -and "
        "([string]$item.UninstallString).IndexOf($prefix, [StringComparison]::OrdinalIgnoreCase) -ge 0) { [string]$item.DisplayVersion; break } }"
    )
    done = powershell(script, dir=install_dir, root=UNINSTALL_ROOT)
    text = (done.stdout.strip().splitlines() or [""])[-1].strip() if done and done.returncode == 0 else ""
    return text if VERSION.fullmatch(text) else ""


def existing_install(places):
    """'' on a machine without Blowhorn, else a fixed word for what is there."""
    if places.install_dir.exists():
        return "install folder"
    if installed_version(places.install_dir):
        return "Installed apps"
    return ""


def running_versions(exe):
    """The product versions of the app processes running `exe` (only X.Y.Z words leave here). The engine's own
    blowhorn.exe, which the sign-in task runs from the same install, has another path and is not counted."""
    script = (
        "Get-Process -ErrorAction SilentlyContinue | "
        "Where-Object { $_.Path -and [string]::Equals($_.Path, $env:BLOWHORN_LAB_EXE, [StringComparison]::OrdinalIgnoreCase) } | "
        "ForEach-Object { (Get-Item -LiteralPath $_.Path).VersionInfo.ProductVersion }"
    )
    done = powershell(script, exe=exe)
    found = set()
    for line in done.stdout.splitlines() if done else []:
        match = re.fullmatch(r"(\d+\.\d+\.\d+)(?:\.0)?", line.strip())
        if match:
            found.add(match.group(1))
    return found


def read_healthy(path):
    try:
        return path.read_text(encoding="utf-8-sig").strip()
    except OSError:
        return None


def installer_copies(update_cache):
    """How many installers an update left in the cache."""
    return sum(1 for _ in update_cache.rglob("*.exe")) if update_cache.is_dir() else 0


def cache_files(update_cache):
    """How many files the update cache holds, and their bytes."""
    files = [path for path in update_cache.rglob("*") if path.is_file()] if update_cache.is_dir() else []
    sizes = []
    for path in files:
        try:
            sizes.append(path.stat().st_size)
        except OSError:
            continue
    return len(sizes), sum(sizes)


PROCESS_KINDS = ("main", "renderer", "gpu-process", "utility", "crashpad-handler")


def process_kind(command_line):
    """An Electron process's kind from its command line's --type; only a word from PROCESS_KINDS (or other) leaves."""
    match = re.search(r"--type=([a-z-]+)", command_line or "")
    if match is None:
        return "main"
    return match.group(1) if match.group(1) in PROCESS_KINDS else "other"


def process_cpu(exe):
    """CPU seconds so far per process kind of the app running `exe`; the command line is read here and never printed."""
    script = (
        "Get-CimInstance Win32_Process -Filter \"Name='Blowhorn.exe'\" -ErrorAction SilentlyContinue | "
        "Where-Object { $_.ExecutablePath -and [string]::Equals($_.ExecutablePath, $env:BLOWHORN_LAB_EXE, [StringComparison]::OrdinalIgnoreCase) } | "
        "ForEach-Object { [string]($_.KernelModeTime + $_.UserModeTime) + ' ' + [string]$_.CommandLine }"
    )
    done = powershell(script, exe=exe)
    cpu = {}
    for line in done.stdout.splitlines() if done else []:
        ticks, _, command_line = line.strip().partition(" ")
        if ticks.isdigit():
            kind = process_kind(command_line)
            cpu[kind] = cpu.get(kind, 0.0) + int(ticks) / 1e7
    return cpu


# The update helper's failure sentences (update-windows-helper.ts), as fixed words; joined by "; " when the rollback failed too.
HELPER_FAILURES = (
    ("setup-timeout", "did not finish within"),
    ("setup-installed-nothing", "ended without installing"),
    ("never-healthy", "did not report a healthy start"),
    ("setup-not-started", "could not be started"),
    ("rollback-installed-nothing", "did not put the previous version back"),
    ("rollback-could-not-run", "the previous installer could not run"),
    ("setup-could-not-run", "the installer could not run"),
)


def helper_failure(text):
    """Each part of a helper's failure sentence as its fixed word, never its text."""
    if not isinstance(text, str) or not text:
        return "none"
    words = [next((word for word, phrase in HELPER_FAILURES if phrase in part), "other") for part in text.split("; ")]
    return "+".join(words)


def read_json(path):
    try:
        value = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return None
    return value if isinstance(value, dict) else None


def outcome_words(outcome):
    if outcome is None:
        return "none"
    flag = lambda key: {True: "yes", False: "no"}.get(outcome.get(key), "unreadable")
    return f"ok {flag('ok')} restored {flag('restored')} failure {helper_failure(outcome.get('error'))}"


HELPER_PROCESSES = (
    "$cache = $env:BLOWHORN_LAB_CACHE.TrimEnd('\\') + '\\'; $helper = 0; $setup = 0; "
    "foreach ($w in (Get-CimInstance Win32_Process -ErrorAction SilentlyContinue)) { "
    "if ([string]$w.CommandLine -match 'update\\.ps1') { $helper++ }; "
    "if ($w.ExecutablePath -and ([string]$w.ExecutablePath).StartsWith($cache, [StringComparison]::OrdinalIgnoreCase)) { $setup++ } }; "
    "\"$helper $setup\""
)


def helper_state(places):
    """Where the update helper stands, from its run folders and processes: fixed words and counts only."""
    runs = sorted(places.update_cache.glob("windows-update-*")) if places.update_cache.is_dir() else []
    run = runs[-1] if runs else None
    has = lambda name: "yes" if run is not None and (run / name).is_file() else "no"
    done = powershell(HELPER_PROCESSES, cache=places.update_cache)
    counts = (done.stdout.strip().splitlines() or [""])[-1].split() if done and done.returncode == 0 else []
    helper, setup = (counts + ["?", "?"])[:2] if all(c.isdigit() for c in counts) else ("?", "?")
    previous = "yes" if Path(f"{places.install_dir}.previous").exists() else "no"
    return (
        f"run folders {len(runs)}, plan {has('plan.json')}, script {has('update.ps1')}, outcome {outcome_words(read_json(run / 'outcome.json') if run else None)}, "
        f"result {outcome_words(read_json(places.user_data / 'update-result.json'))}, helper processes {helper}, setup processes {setup}, "
        f"install.previous {previous}, listed {installed_version(places.install_dir) or 'none'}"
    )


def wait_noting(predicate, seconds, places, label):
    """wait_for, noting the helper's state every PROBE_EVERY_S seconds while it waits."""
    started = time.monotonic()
    while True:
        value = wait_for(predicate, min(PROBE_EVERY_S, max(0.0, seconds - (time.monotonic() - started))))
        if value or time.monotonic() - started >= seconds:
            return value
        note(f"{label} at {int(time.monotonic() - started)}s: {helper_state(places)}")


def host_key_present():
    done = run(["reg", "query", chrome_lab.HOST_KEY, "/ve"])
    return bool(done and done.returncode == 0)


def stop_blowhorn(places):
    """Ends the app and everything it started (the image name also matches the engine's blowhorn.exe)."""
    run(["taskkill", "/F", "/IM", "Blowhorn.exe", "/T"])
    wait_for(lambda: not running_versions(places.exe), 30)


# --- the loopback feed ---------------------------------------------------------------------------------------------


def file_entry(base, path, version):
    data = path.read_bytes()
    return {"version": version, "url": f"{base}/files/{path.name}", "sha256": hashlib.sha256(data).hexdigest(), "size": len(data)}


def manifest(base, offered, offered_version, previous, previous_version, released_at="2026-12-19T12:00:00"):
    """The feed the app reads (schemas UpdateFeed): the offered installer, and the running version's own installer as
    the copy a rollback reruns. Each `sha256` and `size` is worked out from the bytes the feed serves."""
    document = file_entry(base, offered, offered_version)
    document["released_at"] = released_at
    document["previous"] = file_entry(base, previous, previous_version)
    return document


class Transfer:
    """Only fixed statuses leave the runner; no path, exception text or product output is logged."""

    def __init__(self):
        self.requested = False
        self.sent = False
        self.state = "not-requested"


class Feed:
    """The fixture records a request separately from sending the complete response."""

    def __init__(self):
        self.document = {}
        self.files = {}
        self.transfers = {}
        self.lock = threading.Lock()
        feed = self

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                path = self.path.split("?", 1)[0]
                if path == "/feed.json":
                    self.answer(json.dumps(feed.document).encode(), "application/json")
                    return
                name = path[len("/files/") :] if path.startswith("/files/") else ""
                with feed.lock:
                    entry = feed.files.get(name)
                    if entry is not None:
                        role, target, size = entry
                        transfer = feed.transfers[role]
                        transfer.requested = True
                        transfer.state = "serving"
                if entry is None:
                    self.send_error(404)
                    return
                state = self.send_installer(target, size)
                with feed.lock:
                    transfer.state = state
                    transfer.sent |= state == "sent"

            def send_installer(self, target, size):
                try:
                    stream = target.open("rb")
                except OSError:
                    self.send_error(500)
                    return "fixture-read-error"
                try:
                    self.connection.settimeout(FEED_WRITE_IDLE_S)
                    self.send_response(200)
                    self.send_header("Content-Type", "application/octet-stream")
                    self.send_header("Content-Length", str(size))
                    self.end_headers()
                    left = size
                    while left:
                        try:
                            chunk = stream.read(min(left, 1024 * 1024))
                        except OSError:
                            return "fixture-read-error"
                        if not chunk:
                            return "fixture-short-read"
                        self.wfile.write(chunk)
                        left -= len(chunk)
                    return "sent"
                except TimeoutError:
                    return "send-timeout"
                except OSError:
                    return "send-disconnected"
                finally:
                    stream.close()

            def answer(self, body, kind):
                self.send_response(200)
                self.send_header("Content-Type", kind)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.base = f"http://127.0.0.1:{self.server.server_address[1]}"
        self.url = f"{self.base}/feed.json"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def offer(self, offered, offered_version, previous, previous_version):
        document = manifest(self.base, offered, offered_version, previous, previous_version)
        with self.lock:
            self.files = {
                offered.name: ("offered", offered, document["size"]),
                previous.name: ("rollback", previous, document["previous"]["size"]),
            }
            self.transfers = {role: Transfer() for role in TRANSFER_ROLES}
            self.document = document

    def transfer_results(self):
        with self.lock:
            return {role: (transfer.requested, transfer.sent, transfer.state) for role, transfer in self.transfers.items()}

    def stop(self):
        self.server.shutdown()
        self.server.server_close()


# --- DevTools over a WebSocket -------------------------------------------------------------------------------------


def encode_frame(payload: bytes, opcode=0x1, mask=None) -> bytes:
    """One final, masked client frame (RFC 6455 5.2)."""
    mask = mask if mask is not None else os.urandom(4)
    head = bytes([0x80 | opcode])
    size = len(payload)
    if size < 126:
        head += bytes([0x80 | size])
    elif size < 1 << 16:
        head += bytes([0x80 | 126]) + struct.pack(">H", size)
    else:
        head += bytes([0x80 | 127]) + struct.pack(">Q", size)
    return head + mask + bytes(byte ^ mask[i % 4] for i, byte in enumerate(payload))


def decode_frame(buffer: bytes):
    """(fin, opcode, payload, rest) for the first whole frame in `buffer`, or None while it is incomplete."""
    if len(buffer) < 2:
        return None
    fin, opcode = buffer[0] & 0x80, buffer[0] & 0x0F
    masked, size = buffer[1] & 0x80, buffer[1] & 0x7F
    at = 2
    if size == 126:
        if len(buffer) < 4:
            return None
        size, at = struct.unpack(">H", buffer[2:4])[0], 4
    elif size == 127:
        if len(buffer) < 10:
            return None
        size, at = struct.unpack(">Q", buffer[2:10])[0], 10
    key = b""
    if masked:
        if len(buffer) < at + 4:
            return None
        key, at = buffer[at : at + 4], at + 4
    if len(buffer) < at + size:
        return None
    payload = buffer[at : at + size]
    if masked:
        payload = bytes(byte ^ key[i % 4] for i, byte in enumerate(payload))
    return bool(fin), opcode, payload, buffer[at + size :]


class DevToolsClosed(OSError):
    pass


class DevTools:
    """One page of the app over its DevTools WebSocket: Runtime.evaluate and Page.captureScreenshot, nothing else."""

    def __init__(self, ws_url, timeout=10):
        match = re.fullmatch(r"ws://127\.0\.0\.1:(\d+)(/.*)", ws_url)
        if not match:
            raise OSError("not a loopback DevTools address")
        self.sock = socket.create_connection(("127.0.0.1", int(match.group(1))), timeout=timeout)
        key = base64.b64encode(os.urandom(16)).decode()
        request = (
            f"GET {match.group(2)} HTTP/1.1\r\nHost: 127.0.0.1:{match.group(1)}\r\nUpgrade: websocket\r\n"
            f"Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n"
        )
        self.sock.sendall(request.encode())
        head = b""
        while b"\r\n\r\n" not in head:
            chunk = self.sock.recv(4096)
            if not chunk:
                raise OSError("the DevTools handshake closed")
            head += chunk
        head, self.buffer = head.split(b"\r\n\r\n", 1)
        if b" 101 " not in head.split(b"\r\n", 1)[0]:
            raise OSError("the DevTools handshake was refused")
        self.next_id = 0

    def receive(self, deadline):
        message = b""
        while True:
            frame = decode_frame(self.buffer)
            if frame is None:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise TimeoutError
                self.sock.settimeout(remaining)
                chunk = self.sock.recv(65536)
                if not chunk:
                    raise DevToolsClosed
                self.buffer += chunk
                continue
            fin, opcode, payload, self.buffer = frame
            if opcode == 0x8:
                raise DevToolsClosed
            if opcode == 0x9:
                self.sock.sendall(encode_frame(payload, opcode=0xA))
                continue
            if opcode in (0x1, 0x0):
                message += payload
                if fin:
                    return json.loads(message)

    def command(self, method, params, timeout=30):
        """Send one DevTools command; return a fixed transport outcome and, only on a reply, its result object."""
        self.next_id += 1
        want = self.next_id
        call = {"id": want, "method": method, "params": params}
        deadline = time.monotonic() + timeout
        try:
            self.sock.settimeout(timeout)
            self.sock.sendall(encode_frame(json.dumps(call).encode()))
            while time.monotonic() < deadline:
                answer = self.receive(deadline)
                if not isinstance(answer, dict):
                    return "protocol-error", None
                if answer.get("id") != want:
                    continue
                if "error" in answer:
                    return "protocol-error", None
                return "reply", answer.get("result") or {}
        except DevToolsClosed:
            return "connection-closed", None
        except TimeoutError:
            return "timeout", None
        except (ValueError, AttributeError):
            return "protocol-error", None
        except OSError:
            return "transport-error", None
        return "timeout", None

    def evaluate_result(self, expression, timeout=30):
        """Return a fixed transport outcome and, only on a reply, its value."""
        outcome, result = self.command("Runtime.evaluate", {"expression": expression, "awaitPromise": True, "returnByValue": True}, timeout)
        if outcome != "reply":
            return outcome, None
        if "exceptionDetails" in result:
            return "script-error", None
        return "reply", (result.get("result") or {}).get("value")

    def evaluate(self, expression, timeout=30):
        return self.evaluate_result(expression, timeout)[1]

    def capture_png(self, timeout=30):
        """The page as the app draws it (Page.captureScreenshot), PNG bytes, or None."""
        outcome, result = self.command("Page.captureScreenshot", {"format": "png"}, timeout)
        try:
            return base64.b64decode(result["data"], validate=True) if outcome == "reply" else None
        except (KeyError, TypeError, ValueError):
            return None

    def close(self):
        try:
            self.sock.close()
        except OSError:
            pass


def page_with_bridge(port, seconds=APP_START_S):
    """A DevTools connection to a page of the app that has the preload's `window.blowhorn`, or None."""

    def find():
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list", timeout=5) as answer:
                targets = json.loads(answer.read())
        except (OSError, ValueError):
            return None
        for target in targets:
            url = target.get("webSocketDebuggerUrl")
            if target.get("type") != "page" or not url:
                continue
            try:
                page = DevTools(url)
            except OSError:
                continue
            if page.evaluate("typeof window.blowhorn?.app?.installUpdate === 'function'", timeout=5) is True:
                return page
            page.close()
        return None

    return wait_for(find, seconds)


def free_port():
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


CHECK = (
    "window.blowhorn.app.checkForUpdates().then(s => ({ current: s.currentVersion ?? null, latest: s.latestVersion ?? null,"
    " available: s.available === true, error: typeof s.error === 'string' ? s.error : null }))"
)
INSTALL = (
    "window.blowhorn.app.installUpdate().then(r => ({ ok: r.ok === true, relaunching: r.relaunching === true,"
    " error: typeof r.error === 'string' ? r.error : null }))"
)
PAGE_TEXT = "document.body ? document.body.innerText : ''"
# What the main process says the update is doing (the preload's updateProgress, an IPC round trip): numbers and a phase.
PROGRESS = (
    "window.blowhorn.app.updateProgress().then(p => p ? { phase: p.phase, received: p.receivedBytes, total: p.totalBytes }"
    " : { phase: null, received: null, total: null })"
)
PHASES = ("downloading", "installing", "setup", "relaunching")
PROBE_EVERY_S = 30


def number(value):
    return str(value) if isinstance(value, int) and not isinstance(value, bool) else "none"


def probe_sample(places, port):
    """One sample, while Update now runs, of which part of the app still answers: the page (a trivial evaluate), the main
    process (an IPC round trip through the preload), the update's phase and bytes, the cache, and CPU per process kind.
    Fixed words and numbers only."""
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/json/version", timeout=5):
            devtools = "reply"
    except OSError:
        devtools = "unreachable"
    page = page_with_bridge(port, seconds=5) if devtools == "reply" else None
    renderer, main, phase, received, total = "unreachable", "unreachable", "none", "none", "none"
    if page is not None:
        renderer = page.evaluate_result("1 + 1", timeout=5)[0]
        main, progress = page.evaluate_result(PROGRESS, timeout=5)
        page.close()
        if isinstance(progress, dict):
            phase = progress.get("phase") if progress.get("phase") in PHASES else ("none" if progress.get("phase") is None else "other")
            received, total = number(progress.get("received")), number(progress.get("total"))
    count, size = cache_files(places.update_cache)
    cpu = " ".join(f"{kind} {seconds:.1f}s" for kind, seconds in sorted(process_cpu(places.exe).items())) or "no process"
    return f"devtools {devtools}, page {renderer}, main {main}, phase {phase} {received}/{total} bytes, cache {count} files {size} bytes, cpu {cpu}"


def install_with_probes(page, places, port):
    """Call Update now on `page` and, until it answers, sample the app every PROBE_EVERY_S seconds."""
    answer = {}
    call = threading.Thread(target=lambda: answer.update(result=page.evaluate_result(INSTALL, INSTALL_REPLY_S)), daemon=True)
    started = time.monotonic()
    call.start()
    while True:
        call.join(PROBE_EVERY_S)
        if not call.is_alive():
            return answer.get("result", ("timeout", None))
        note(f"probe at {int(time.monotonic() - started)}s: {probe_sample(places, port)}")


# --- the passes ----------------------------------------------------------------------------------------------------


def launch(places, feed, port):
    """Start the installed app with its update check on the feed and its DevTools port open; it keeps both for the
    helper it starts, which reopens a restored version with the same environment."""
    env = dict(os.environ, **lab_variables(feed, port))
    return subprocess.Popen([str(places.exe)], env=env, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def ask_for_update(places, feed, port, running, offered):
    """Start `running`, check, and click update; True once the app accepted the update and began to quit."""
    app = launch(places, feed, port)
    page = page_with_bridge(port)
    ok = say(f"the app {running} opens with its DevTools page", page is not None)
    if page is None:
        app.kill()
        return False
    check_outcome, status = page.evaluate_result(CHECK, timeout=60)
    status = status if isinstance(status, dict) else {}
    ok &= say(f"the app runs {running}", status.get("current") == running, check_outcome)
    ok &= say(
        f"the update check offers {offered} from the loopback feed",
        status.get("available") is True and status.get("latest") == offered,
        f"reply {check_outcome}, refusal {refusal(status.get('error'))}",
    )
    if not ok:
        page.close()
        app.kill()
        return False
    outcome, reply = install_with_probes(page, places, port)
    page.close()
    reply = reply if isinstance(reply, dict) else {}
    acknowledged = outcome == "reply" and reply.get("ok") is True and reply.get("relaunching") is True
    if acknowledged or outcome == "connection-closed":
        try:
            app.wait(timeout=APP_EXIT_S if acknowledged else EXPECTED_CLOSE_S)
        except subprocess.TimeoutExpired:
            pass
    exit_code = app.poll()
    if acknowledged or outcome == "connection-closed":
        # The client can consume the last byte before the server thread records the send.
        wait_for(lambda: all(state != "serving" for _, _, state in feed.transfer_results().values()), 2, step=0.05)
    transfers_ok = True
    for role, (requested, sent, state) in feed.transfer_results().items():
        transfers_ok &= say(f"the {role} installer request reached the feed", requested)
        transfers_ok &= say(f"the feed sent the complete {role} installer", sent, state)
    # A deliberate close can beat the reply. It is not a confirmed handoff; only a clean app exit
    # and both completed sends let the subsequent install/version checks prove what happened.
    closed_cleanly = outcome == "connection-closed" and exit_code == 0 and transfers_ok
    if closed_cleanly:
        say("the app exited before the DevTools reply; installed-version proof still required", True)
    else:
        say("the app acknowledged the installer handoff", acknowledged, outcome if outcome != "reply" else refusal(reply.get("error")))
    if exit_code is None:
        probe = page_with_bridge(port, seconds=8)
        say("the renderer answers over a new DevTools connection", probe is not None)
        if probe is not None:
            fresh, value = probe.evaluate_result(CHECK, timeout=5)
            say("the app answers a fresh update check after the handoff check failed", fresh == "reply" and isinstance(value, dict), fresh)
            probe.close()
    quit_ok = say(f"the app {running} exited cleanly", exit_code == 0, "still-running" if exit_code is None else "nonzero-exit")
    if exit_code is None:
        app.kill()
    return (acknowledged or closed_cleanly) and quit_ok and transfers_ok


def survivors(places, label):
    ok = say(f"{label}: the sign-in task survives", chrome_lab.service_task() is not None)
    # The installer deletes the host key before it ends the old version (installer.nsh customCheckAppRunning), and the
    # new version registers it again in its background-service registrar's first pass, 20 s or more after launch and
    # after its healthy start. So the key is waited for, as on A's first start, never read once.
    ok &= say(f"{label}: the Chrome host key is registered again", bool(wait_for(host_key_present, REGISTRATIONS_S, step=4)))
    left = wait_for(lambda: installer_copies(places.update_cache) == 0, LEFTOVER_S, step=5) or installer_copies(places.update_cache) == 0
    ok &= say(f"{label}: no installer copy is left", left, f"{installer_copies(places.update_cache)} left")
    return ok


ENGINE_EXE = "blowhorn.exe"
RAIL_FAILED = "Status can't be read"


def engine_exe(install_dir):
    """The engine's blowhorn.exe in the app's resources, or None. Never a search by name: Windows names are case-blind,
    so the app's own Blowhorn.exe at the top of the install folder matches it too, and running the app with the engine's
    words hands them to the running app and answers nothing."""
    exe = install_dir / "resources" / "engine" / "bin" / ENGINE_EXE
    return exe if exe.is_file() else None


def schedule_status(install_dir):
    """`schedule status --json` as a dict, or None when the engine is missing, fails or prints no JSON."""
    exe = engine_exe(install_dir)
    if exe is None:
        return None
    result = run([str(exe), "schedule", "status", "--json"], timeout=120)
    if result is None or result.returncode != 0:
        return None
    try:
        answer = json.loads(result.stdout)
    except ValueError:
        return None
    return answer if isinstance(answer, dict) else None


def service_block(status):
    """The Windows service block of a status answer: its `service` object, or None."""
    block = (status or {}).get("service")
    return block if isinstance(block, dict) else None


def running_pid(block):
    """The pid of a running task (state is {running: pid}), or None for absent, registered and stopped."""
    state = (block or {}).get("state")
    pid = state.get("running") if isinstance(state, dict) else None
    return pid if isinstance(pid, int) and not isinstance(pid, bool) else None


def recorded_version(user_data):
    """The service version the app recorded beside its data, or ''."""
    try:
        return (user_data / "windows-service-version.txt").read_text(encoding="utf-8").strip()
    except OSError:
        return ""


def update_record_complete(user_data, version):
    """True when the update record has an entry for `version` whose service status is complete."""
    try:
        document = json.loads((user_data / "update-record.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    entries = document.get("entries", []) if isinstance(document, dict) else document
    return any(
        isinstance(entry, dict) and entry.get("version") == version and (entry.get("service") or {}).get("status") == "complete"
        for entry in entries
    )


def rail_reads_failed(page):
    """True when the app's page shows the false 'Status can't be read' line."""
    outcome, text = page.evaluate_result("document.body ? document.body.innerText : ''", timeout=30)
    return outcome == "reply" and isinstance(text, str) and RAIL_FAILED in text


def service_checks(places, page, newer):
    """The service facts an in-place update must leave: the task runs the new version, its loop is not stale, the
    recorded version and the update record agree, and the rail does not read the false line. Returns (ok, pid)."""
    status = schedule_status(places.install_dir)
    block = service_block(status)
    pid = running_pid(block)
    resident = (block or {}).get("resident") or {}
    ok = say("schedule status reads the service running", pid is not None, "no running pid")
    ok &= say(f"the service loop runs {newer}", resident.get("blowhorn_version") == newer, str(resident.get("blowhorn_version")))
    ok &= say("the service loop is not stale", resident.get("running") is True and resident.get("stale") is False)
    ok &= say(f"the recorded service version is {newer}", recorded_version(places.user_data) == newer, recorded_version(places.user_data) or "none")
    ok &= say("the update record says complete", wait_for(lambda: update_record_complete(places.user_data, newer), HEALTHY_S))
    if page is not None:
        ok &= say("the rail does not read the false line", not rail_reads_failed(page))
    return ok, pid


def second_launch_keeps_service(places, feed, port, pid_before):
    """Starts the app a second time and checks the service process id did not change."""
    second = launch(places, feed, port)
    time.sleep(30)
    second.kill()
    pid_after = running_pid(service_block(schedule_status(places.install_dir)))
    return say("a second launch leaves the service process id unchanged", pid_before is not None and pid_after == pid_before, f"{pid_before} then {pid_after}")


def start_pass_in_flight(places):
    """Starts one scheduler pass in the background so the update begins while it is in flight; None when no engine."""
    exe = engine_exe(places.install_dir)
    if exe is None:
        return None
    return subprocess.Popen([str(exe), "schedule", "tick"], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def update_pass(places, feed, port, installers, older, newer, pass_in_flight=False):
    feed.offer(installers[newer], newer, installers[older], older)
    # The mid-pass case: a scheduler pass starts first, so the update must wait for it and still end complete.
    tick = start_pass_in_flight(places) if pass_in_flight else None
    if pass_in_flight:
        say("a scheduler pass is in flight before the update", tick is not None)
    if not ask_for_update(places, feed, port, older, newer):
        return False
    listed = wait_noting(lambda: installed_version(places.install_dir) == newer, INSTALL_S, places, "helper")
    ok = say(f"Installed apps lists {newer}", listed, installed_version(places.install_dir) or "none")
    if not listed:
        note(f"helper after the wait: {helper_state(places)}")
    ok &= say(f"{newer} reports a healthy start", wait_for(lambda: read_healthy(places.healthy) == newer, HEALTHY_S))
    running = wait_for(lambda: running_versions(places.exe) == {newer}, APP_START_S)
    ok &= say(f"only {newer} runs from the install folder", bool(running), ",".join(sorted(running_versions(places.exe))) or "none")
    ok &= survivors(places, "update")
    page = page_with_bridge(port, seconds=30)
    if page is None:
        note("no update screenshot: no page opened")
    else:
        facts_ok, pid = service_checks(places, page, newer)
        ok &= facts_ok
        shot("update", page)
        page.close()
        ok &= second_launch_keeps_service(places, feed, port, pid)
    return ok


def rollback_pass(places, feed, port, installers, kept, broken):
    feed.offer(installers[broken], broken, installers[kept], kept)
    if not ask_for_update(places, feed, port, kept, broken):
        return False
    ok = say(f"Installed apps lists {broken} first", wait_for(lambda: installed_version(places.install_dir) == broken, INSTALL_S))
    healthy_seen = []

    def restored():
        healthy_seen.append(read_healthy(places.healthy))
        return installed_version(places.install_dir) == kept and running_versions(places.exe) == {kept}

    back = wait_noting(restored, ROLLBACK_S, places, "rollback helper")
    ok &= say(f"{broken} never reports a healthy start", broken not in healthy_seen)
    ok &= say(f"the helper puts {kept} back, and it runs", bool(back), f"listed {installed_version(places.install_dir) or 'none'}")
    # The helper reopens the restored version with its own environment; NSIS's watcher may reopen it first, with the
    # user-profile one. Either way it has the feed and the port, so its page is reachable again.
    page = page_with_bridge(port)
    ok &= say(f"the restored {kept} opens its DevTools page", page is not None)
    told = False
    if page is not None:
        told = bool(wait_for(lambda: RESTORED in str(page.evaluate(PAGE_TEXT, timeout=10) or ""), OUTCOME_S, step=3))
        # Taken while the notice shows, from the app's own page: a whole-screen capture can show other windows on top.
        shot("rollback", page)
        page.close()
    ok &= say("the app says the update failed and the previous version was restored", told)
    ok &= survivors(places, "rollback")
    return ok


def shot(name, page):
    """The app's page as it draws it, to LAB_SCREENSHOT_DIR/<name>.png. A missing picture fails no check."""
    folder = os.environ.get("LAB_SCREENSHOT_DIR")
    if not folder:
        return
    png = page.capture_png()
    if png is None:
        note(f"no {name} screenshot: the page did not return one")
        return
    Path(folder).mkdir(parents=True, exist_ok=True)
    (Path(folder) / f"{name}.png").write_bytes(png)


def install_first(places, installer, version):
    done = run([str(installer), "/S"], timeout=600)
    ok = say(f"{version} installs silently", bool(done and done.returncode == 0), "no result" if done is None else f"exit {done.returncode & 0xFFFFFFFF:#x}")
    return ok and say(f"Installed apps lists {version}", installed_version(places.install_dir) == version)


def registrations(places, feed, port, version, installers, offered):
    """A's first start sets the sign-in task and the host key; the lab waits for both, then lets the app go."""
    feed.offer(installers[offered], offered, installers[version], version)
    app = launch(places, feed, port)
    ok = say("the sign-in task is set", bool(wait_for(chrome_lab.service_task, REGISTRATIONS_S, step=4)))
    ok &= say("the Chrome host key is registered", bool(wait_for(host_key_present, REGISTRATIONS_S, step=4)))
    app.kill()
    stop_blowhorn(places)
    return ok


def cleanup(places, variables):
    stop_blowhorn(places)
    clear_user_variables(variables)
    uninstaller = next(iter(sorted(places.install_dir.glob("Uninstall*.exe"))), None)
    if uninstaller:
        done = run([str(uninstaller), "/S", f"_?={places.install_dir}"], timeout=300)
        print(f"update-lab: uninstall exit {'no result' if done is None else f'{done.returncode & 0xFFFFFFFF:#x}'}", flush=True)
    run(["reg", "delete", chrome_lab.HOST_KEY, "/f"])
    task = chrome_lab.service_task()
    if task:
        run(["schtasks", "/Delete", "/TN", task, "/F"])


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--installers", required=True, type=Path)
    parser.add_argument("--versions", required=True, nargs=3, metavar=("A", "B", "C"))
    parser.add_argument("--pass-in-flight", action="store_true", help="start a scheduler pass before the update, the mid-pass case")
    args = parser.parse_args(argv)
    first, second, broken = args.versions
    installers = {version: args.installers / f"Blowhorn-{version}-x64-setup.exe" for version in args.versions}
    missing = [version for version, path in installers.items() if not path.is_file()]
    if missing:
        say("the three installers are built", False, f"missing {', '.join(missing)}")
        return 1
    places = Places()
    # The lab installs into the real per-user folder and its cleanup uninstalls Blowhorn and removes its host key and
    # sign-in task, so it never starts on a machine that already has Blowhorn: only a throwaway runner.
    present = existing_install(places)
    if present:
        say("no Blowhorn is installed before the lab starts", False, present)
        return 1
    feed = Feed()
    port = free_port()
    variables = lab_variables(feed, port)
    ok = True
    try:
        ok = set_user_variables(variables)
        ok = ok and install_first(places, installers[first], first)
        ok = ok and registrations(places, feed, port, first, installers, second)
        ok = ok and update_pass(places, feed, port, installers, first, second, args.pass_in_flight)
        if ok:
            # B was started by the installer's --force-run, with the user-profile environment only; start it again
            # from the lab, as A was, so the helper the next update starts carries the feed and the port.
            stop_blowhorn(places)
            ok = rollback_pass(places, feed, port, installers, second, broken)
    finally:
        feed.stop()
        cleanup(places, variables)
    print(f"update-lab: {'all ok' if ok else 'something failed'}", flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
