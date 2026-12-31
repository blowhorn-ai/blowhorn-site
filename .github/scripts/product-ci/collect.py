#!/usr/bin/env python3
"""File recorded test results into the product repository's ``test-results`` branch (blowhorn#4592).

Runs on a maintainer's machine that holds the age identity and a product clone:
downloads each new results artifact from this repository's runs, decrypts it,
adds what each case tests (read from the product sources), summarizes the merge
gate's ledger, commits to the data branch (never to master) and pushes. With
--deploy it then starts the internal site build. Prints counts only.

Recording gate runs (product `xtask suites run --record`) reach the data branch
two ways: a push straight to it, or, from a computer whose origin takes no push
to it, one branch per run, ``test-results-inbox/<run>``, holding one file at the
path it takes on the data branch. Each pass copies every inbox file that reads
as a gate run onto the data branch and deletes its inbox branch only after the
data branch push succeeds; a branch holding anything else is kept and named.
"""

from __future__ import annotations

import argparse
import gzip
import io
import json
import re
import subprocess
import tempfile
import textwrap
import tomllib
from datetime import datetime, timedelta, timezone
from pathlib import Path

SITE = "blowhorn-ai/blowhorn-site"
PRODUCT = "blowhorn-ai/blowhorn"
BRANCH = "test-results"
# A recording gate run whose origin takes no push to BRANCH leaves its file on a branch here (product `xtask`).
INBOX = "refs/heads/test-results-inbox/"
INBOX_FILE = re.compile(r"runs/\d{4}-\d{2}/[\w.-]+-gate-[0-9a-f]{10}-[0-9a-f]{8}\.json\.gz")
INBOX_LIMIT = 64 << 20  # unpacked bytes
INBOX_KEYS = {"schema", "at", "platform", "suite", "commit", "on_master", "result", "url", "scope", "counts",
              "targets", "failed", "cases"}
PLATFORMS = ("macos", "windows", "linux")  # internal_quality.py's, which a test holds these to
OUTCOMES = {"pass": "passed", "fail": "failed", "ignored": "ignored"}
STALE_HOURS = 48  # internal_quality.py flags the same age on the page
ARTIFACTS = re.compile(r"^product-ci-(windows|rust|desktop)-results-attempt\d+$")
README = ("Recorded test results for the internal quality dashboard (#4592). Data only; written by "
          "blowhorn-site's product-ci/collect.py and by recording gate runs, directly or through "
          "test-results-inbox/* branches the collector folds in. Never merged into master.\n")


def run(*argv: str, cwd: Path | None = None, data: bytes | None = None) -> bytes:
    done = subprocess.run(argv, cwd=cwd, input=data, capture_output=True, timeout=600)
    if done.returncode != 0:
        raise SystemExit(f"collect: {argv[0]} {argv[1]} failed: {done.stderr.decode()[-300:]}")
    return done.stdout


def pack(path: Path, value) -> bool:
    body = gzip.compress(json.dumps(value, sort_keys=True).encode(), mtime=0)
    if path.exists() and path.read_bytes() == body:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(body)
    return True


def test_index(product: Path) -> dict:
    """fn name -> [(crate, file, doc)] for every Rust test in the engine."""
    index: dict = {}
    root = product / "engine/rust"
    for file in root.rglob("*.rs"):
        if "target" in file.parts:
            continue
        crate = file.relative_to(root).parts[0]
        lines = file.read_text("utf-8", "replace").splitlines()
        for i, line in enumerate(lines):
            if not re.match(r"\s*#\[(tokio::)?test\b", line):
                continue
            start = i
            doc: list[str] = []
            while start > 0 and lines[start - 1].lstrip().startswith(("///", "//", "#[")):
                start -= 1
                if lines[start].lstrip().startswith("//"):
                    doc.insert(0, lines[start].lstrip().lstrip("/").strip())
            for after in lines[i + 1:i + 8]:
                if match := re.match(r"\s*(?:pub )?(?:async )?fn (\w+)", after):
                    index.setdefault(match.group(1), []).append(
                        (crate, str(file.relative_to(product)), textwrap.shorten(" ".join(doc), 400, placeholder=" ...")))
                    break
    return index


def locate(index: dict, target: str, name: str):
    parts = name.split("::")
    found = index.get(parts[-1], [])
    if len(found) > 1:
        crate = target.removeprefix("blowhorn_").removeprefix("doc:blowhorn-")
        narrowed = [f for f in found if f[0].replace("-", "_") == crate] or found
        modules = [m for m in parts[:-1] if m != "tests"]
        found = [f for f in narrowed if all(m in f[1] for m in modules)] or narrowed
    return [found[0][1], found[0][2]] if len(found) == 1 else None


def describe(catalog: dict, index: dict, body: dict) -> None:
    """Note each case's source file and what it tests."""
    for target, case, _ in body["cases"]:
        if target.startswith("desktop:"):
            found = ["desktop/" + target.removeprefix("desktop:"), ""]
        else:
            found = locate(index, target, case)
        if found:
            catalog["about"][f"{target}::{case}"] = found


def master_line(product: Path) -> dict[str, int]:
    """Commit -> position on master's first-parent line. A merged pull request's head is not on it.

    Empty for a shallow clone, whose line is cut short and numbered wrong.
    """
    if run("git", "rev-parse", "--is-shallow-repository", cwd=product).strip() != b"false":
        return {}
    line = run("git", "rev-list", "--first-parent", "origin/master", cwd=product).decode().split()
    return {sha: len(line) - i for i, sha in enumerate(line)}


def place(doc: dict, master: dict[str, int]) -> dict:
    """A CI result with its commit's place on master: its position, or ``on_master: false`` when not on it.

    CI marks nothing itself (it runs pull request heads too). With no history to read, nothing is changed.
    """
    if not master or doc.get("suite") == "gate":  # a gate run marks itself
        return doc
    doc = {key: value for key, value in doc.items() if key not in ("master_seq", "on_master")}
    if doc["commit"] in master:
        return {**doc, "master_seq": master[doc["commit"]]}
    return {**doc, "on_master": False}


def place_filed(data: Path, master: dict[str, int]) -> bool:
    """Place the results already filed, so an older one can be ordered against a newer one."""
    changed = False
    for file in sorted(data.glob("runs/*/*.json.gz")):
        try:
            doc = json.loads(gzip.decompress(file.read_bytes()))
            placed = place(doc, master)
        except Exception:  # noqa: BLE001 - the dashboard lists a bad file; it never stops the collector
            continue
        if placed != doc:
            changed |= pack(file, placed)
    return changed


def gate_rows(product: Path, ref: str) -> list[dict]:
    names = run("git", "ls-tree", "-r", "--name-only", ref, "internal/quality/gate-results",
                "internal/quality/gate-results.jsonl", cwd=product).decode().split()
    rows = []
    for name in names:
        for line in run("git", "show", f"{ref}:{name}", cwd=product).decode().splitlines():
            row = json.loads(line)
            if "os" not in row or ("inputs" not in row and "red" not in row):
                continue
            rows.append({"suite": row["suite"], "os": row["os"], "at": row["at"], "commit": row["commit"],
                         "ok": "red" not in row, **{k: row[k] for k in ("ran", "cases") if k in row}})
    rows.sort(key=lambda r: (r["at"], r["suite"], r["os"]))
    return rows


def pushed_commits(data: Path) -> dict[str, str]:
    """Recorded commit id -> the full SHA of the commit GitHub has for it. The dashboard links only these:
    many local gate runs name commits that were never pushed. Known ones are kept; the rest are asked
    again, 100 to a query. A failed lookup leaves commits unlinked and never stops the collection."""
    recorded = set()
    for file in [data / "gate.json.gz", *data.glob("runs/**/*.json.gz")]:
        try:
            body = json.loads(gzip.decompress(file.read_bytes()))
            recorded.update(r["commit"] for r in (body if isinstance(body, list) else [body]))
        except Exception:  # noqa: BLE001 - the dashboard lists an unreadable file
            pass
    recorded = {c for c in recorded if isinstance(c, str) and re.fullmatch(r"[0-9a-f]{7,40}", c)}
    try:
        known = dict(json.loads(gzip.decompress((data / "pushed.json.gz").read_bytes())))
    except Exception:  # noqa: BLE001 - missing or damaged: ask again
        known = {}
    asking = sorted(recorded - set(known))
    owner, name = PRODUCT.split("/")
    for start in range(0, len(asking), 100):
        chunk = asking[start:start + 100]
        query = "".join(f'c{i}: object(expression: "{c}") {{ ... on Commit {{ oid }} }} ' for i, c in enumerate(chunk))
        try:
            answer = json.loads(run("gh", "api", "graphql", "-f",
                                    f'query=query {{ repository(owner: "{owner}", name: "{name}") {{ {query}}} }}'))
            found = answer["data"]["repository"]
            for i, c in enumerate(chunk):
                oid = (found[f"c{i}"] or {}).get("oid", "")
                if re.fullmatch(r"[0-9a-f]{40}", oid) and oid.startswith(c):
                    known[c] = oid
        except (Exception, SystemExit) as error:  # run() exits on a failed command
            print(f"collect: could not check which commits GitHub has: {error}")
            break
    return {c: known[c] for c in sorted(recorded & set(known))}


def stale(data: Path, now: datetime) -> list[str]:
    """The recorded platform and suite pairs whose newest run is older than STALE_HOURS."""
    newest: dict = {}
    for file in data.glob("runs/*/*.json.gz"):
        run_ = json.loads(gzip.decompress(file.read_bytes()))
        if run_.get("suite") == "gate":  # runs only what a change needs, so its age says nothing
            continue
        key = f"{run_['platform']} {run_.get('suite', 'cargo-test')}"
        newest[key] = max(newest.get(key, ""), run_["at"])
    limit = (now - timedelta(hours=STALE_HOURS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    return sorted(key for key, at in newest.items() if at < limit)


def require(held) -> None:
    """Reject an inbox file. Not ``assert``, which ``-O`` removes."""
    if not held:
        raise ValueError("not a gate run")


def inbox_document(raw: bytes) -> dict | None:
    """An inbox file read as a gate run exactly as `xtask` writes one, else None. A task wrote it."""
    try:
        with gzip.GzipFile(fileobj=io.BytesIO(raw)) as packed:
            body = packed.read(INBOX_LIMIT + 1)
        require(len(body) <= INBOX_LIMIT)
        doc = json.loads(body)
        require(set(doc) == INBOX_KEYS)
        require(doc["schema"] == 1 and doc["suite"] == "gate" and doc["platform"] in PLATFORMS and doc["url"] == "")
        require(re.fullmatch(r"[0-9a-f]{40}", doc["commit"]) and isinstance(doc["on_master"], bool))
        datetime.strptime(doc["at"], "%Y-%m-%dT%H:%M:%SZ")
        require(isinstance(doc["scope"], list) and all(isinstance(suite, str) for suite in doc["scope"]))
        cases = doc["cases"]
        require(all(isinstance(c, list) and len(c) == 3 and all(isinstance(v, str) for v in c) and c[2] in OUTCOMES
                    for c in cases))
        require(len({(c[0], c[1]) for c in cases}) == len(cases))
        require(doc["result"] in (("passed", "failed", "gate-pending") if cases else ("did-not-run",)))
        # Every test passed and the gate still waits, so it cannot list a failure.
        require(doc["result"] != "gate-pending" or all(c[2] != "fail" for c in cases))
        require(doc["failed"] == [f"{t}::{n}" for t, n, o in sorted(cases) if o == "fail"])

        def tally(rows) -> dict:
            return {word: sum(o == outcome for _, _, o in rows) for outcome, word in OUTCOMES.items()}

        require(doc["counts"] == tally(cases))
        require(doc["targets"] == [{**tally([c for c in cases if c[0] == name]), "name": name}
                                   for name in sorted({c[0] for c in cases})])
    except Exception:  # noqa: BLE001 - anything else is not a gate run
        return None
    return doc


def named_for(path: str, doc: dict, blob: str) -> bool:
    """Whether a path is the one `xtask` gives this document with this content."""
    stamp = doc["at"].replace("-", "").replace(":", "")
    return path == (f"runs/{doc['at'][:7]}/{stamp}-{doc['platform']}-gate-{doc['commit'][:10]}-{blob[:8]}.json.gz")


def unpacked(raw: bytes):
    try:
        return json.loads(gzip.decompress(raw))
    except Exception:  # noqa: BLE001
        return None


def same_run(held, doc: dict) -> bool:
    """Whether a held file is this run apart from ``on_master``, which a run pushed straight to the branch sets."""
    return isinstance(held, dict) and {**held, "on_master": None} == {**doc, "on_master": None}


def sweep_inbox(product: Path, data: Path) -> tuple[int, dict]:
    """Copy every inbox branch's run file into the data worktree.

    A task chose what its file says about master, so it is filed as not on master: history only. Returns
    how many files are new there, and the branches with nothing left to file, ref -> (commit,
    {path: the bytes that must be on origin before the branch goes}). A path already taken by the same run
    counts as filed and is left as it is, whatever it says about master. A branch holding anything else, or
    another run for a path already taken, is kept and named.
    """
    copied, done, staged = 0, {}, {}
    for line in run("git", "ls-remote", "origin", INBOX + "*", cwd=product).decode().splitlines():
        ref = line.split("\t")[1]
        try:
            run("git", "fetch", "-q", "origin", ref, cwd=data)
            sha = run("git", "rev-parse", "FETCH_HEAD", cwd=data).decode().strip()
            try:
                base = run("git", "merge-base", "HEAD", sha, cwd=data).decode().strip()
                listed = run("git", "diff", "--name-status", "--no-renames", "-z", base, sha, cwd=data)
                fields = listed.decode().split("\0")[:-1]
                changes = list(zip(fields[::2], fields[1::2]))
            except SystemExit:  # no history shared with the data branch: everything on it is added
                listed = run("git", "ls-tree", "-r", "--name-only", "-z", sha, cwd=data)
                changes = [("A", path) for path in listed.decode().split("\0")[:-1]]
            files, filed = {}, True
            for status, path in changes:
                if status != "A" or not INBOX_FILE.fullmatch(path):
                    filed = False
                    continue
                raw = run("git", "cat-file", "blob", f"{sha}:{path}", cwd=data)
                blob = run("git", "rev-parse", f"{sha}:{path}", cwd=data).decode().strip()
                doc = inbox_document(raw)
                if doc is None or not named_for(path, doc, blob):
                    filed = False
                    continue
                doc["on_master"] = False
                held = staged.get(path)
                if held is None and run("git", "ls-tree", "HEAD", "--", path, cwd=data):
                    held = run("git", "cat-file", "blob", f"HEAD:{path}", cwd=data)
                if held is None:
                    held = gzip.compress(json.dumps(doc, sort_keys=True).encode(), mtime=0)
                    (data / path).parent.mkdir(parents=True, exist_ok=True)
                    (data / path).write_bytes(held)
                    staged[path] = held
                    copied += 1
                elif not same_run(unpacked(held), doc):
                    filed = False
                    continue
                files[path] = held
        except (SystemExit, UnicodeDecodeError) as why:  # one bad branch never stops the collector
            print(f"collect: INBOX {ref} kept: {why}")
            continue
        if filed:
            done[ref] = (sha, files)
        else:
            print(f"collect: INBOX {ref} kept: it holds something that cannot be filed as a new gate run")
    return copied, done


def delete_inbox(data: Path, branch: str, done: dict) -> None:
    """Delete filed inbox branches, each once origin's data branch holds its bytes and while it has not moved."""
    for ref, (sha, files) in done.items():
        try:
            run("git", "fetch", "-q", "origin", branch, cwd=data)
            if any(run("git", "cat-file", "blob", f"FETCH_HEAD:{path}", cwd=data) != body
                   for path, body in files.items()):
                print(f"collect: INBOX {ref} kept: origin's {branch} holds other contents")
                continue
            run("git", "push", "-q", f"--force-with-lease={ref}:{sha}", "origin", f":{ref}", cwd=data)
        except SystemExit as why:  # the next pass finds its file filed and deletes it then
            print(f"collect: INBOX {ref} not deleted: {why}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--product", required=True, type=Path, help="a product clone")
    parser.add_argument("--data", required=True, type=Path, help="a worktree of the clone on the data branch")
    parser.add_argument("--key", default=Path.home() / ".config/blowhorn/ci-log.agekey", type=Path)
    parser.add_argument("--branch", default=BRANCH)
    parser.add_argument("--deploy", action="store_true", help="start the internal site build when something changed")
    args = parser.parse_args(argv)

    run("git", "fetch", "-q", "origin", "master", cwd=args.product)
    if not args.data.exists():
        exists = run("git", "ls-remote", "--heads", "origin", args.branch, cwd=args.product).strip()
        if exists:
            run("git", "fetch", "-q", "origin", args.branch, cwd=args.product)
            run("git", "worktree", "add", "-q", "-B", args.branch, str(args.data), f"origin/{args.branch}", cwd=args.product)
        else:
            run("git", "worktree", "add", "-q", "--orphan", "-b", args.branch, str(args.data), cwd=args.product)
    elif run("git", "ls-remote", "--heads", "origin", args.branch, cwd=args.product).strip():
        # Recording gate runs push here too. The worktree is disposable: anything unpushed is collected again.
        run("git", "fetch", "-q", "origin", args.branch, cwd=args.data)
        run("git", "reset", "-q", "--hard", "FETCH_HEAD", cwd=args.data)

    seen_file = args.data / "artifacts.txt"
    seen = set(seen_file.read_text().split()) if seen_file.exists() else set()
    listed = run("gh", "api", f"repos/{SITE}/actions/artifacts?per_page=100", "--jq",
                 '.artifacts[]|select(.expired|not)|[.id,.name,.workflow_run.id]|@tsv').decode().splitlines()
    index = None
    catalog_file = args.data / "catalog.json.gz"
    catalog = json.loads(gzip.decompress(catalog_file.read_bytes())) if catalog_file.exists() else {"about": {}}
    added = 0
    master = master_line(args.product)
    for line in listed:
        ident, name, run_id = line.split("\t")
        if not ARTIFACTS.match(name) or ident in seen:
            continue
        with tempfile.TemporaryDirectory() as tmp:
            run("gh", "run", "download", run_id, "-R", SITE, "-n", name, "-D", tmp)
            cipher = next(Path(tmp).glob("*.age"))
            body = json.loads(run("age", "--decrypt", "--identity", str(args.key), str(cipher)))
        if not re.fullmatch(r"[0-9a-f]{40}", body["commit"]):
            raise SystemExit("collect: a result document names no commit")
        desktop = body.get("suite") == "desktop-tests"
        body = place(body, master)
        index = index or test_index(args.product)
        describe(catalog, index, body)
        stamp = body["at"].replace("-", "").replace(":", "")
        pack(args.data / "runs" / body["at"][:7] / f"{stamp}-{body['platform']}{'-desktop' if desktop else ''}-{body['commit'][:10]}.json.gz", body)
        seen.add(ident)
        added += 1

    # Recording gate runs (product `xtask suites run --record`) arrive on the branch already filed, or on
    # an inbox branch of their own.
    copied, filed = sweep_inbox(args.product, args.data)
    for file in sorted(args.data.glob("runs/*/*-gate-*.json.gz")):
        if file.name in seen:
            continue
        index = index or test_index(args.product)
        describe(catalog, index, json.loads(gzip.decompress(file.read_bytes())))
        seen.add(file.name)
        added += 1

    suites = tomllib.loads(run("git", "show", "origin/master:tests/suites.toml", cwd=args.product).decode())["suite"]
    catalog["suites"] = {n: {k: s.get(k, [] if k != "about" else "") for k in ("about", "commands", "sources")}
                         for n, s in suites.items()}
    changed = place_filed(args.data, master) or bool(added or copied)
    old = stale(args.data, datetime.now(timezone.utc))
    for key in old:
        print(f"collect: STALE {key}: no run recorded in {STALE_HOURS} hours")
    changed |= pack(args.data / "stale.json.gz", old)  # a change redeploys, so the page shows the flag
    changed |= pack(catalog_file, catalog)
    changed |= pack(args.data / "gate.json.gz", gate_rows(args.product, "origin/master"))
    changed |= pack(args.data / "pushed.json.gz", pushed_commits(args.data))
    if changed:
        seen_file.write_text("".join(f"{i}\n" for i in sorted(seen)))
        (args.data / "README.md").write_text(README)
        run("git", "add", "-A", cwd=args.data)
        run("git", "commit", "-q", "-s", "-m", f"data: {added} test runs recorded [skip ci]", cwd=args.data)
        run("git", "push", "-q", "origin", f"HEAD:{args.branch}", cwd=args.data)
        if args.deploy:
            run("gh", "workflow", "run", "internal-site.yml", "-R", SITE)
    delete_inbox(args.data, args.branch, filed)  # only now are their files on origin's data branch
    print(f"collect: {added} runs added, {'pushed' if changed else 'nothing new'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
