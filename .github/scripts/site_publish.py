"""Publish the validated production tree while preserving PR previews."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time

from site_preview import git


def validate_build(public):
    if public.is_symlink() or not (public / "index.html").is_file():
        raise ValueError("missing production build")
    if (public / "pr-preview").exists():
        raise ValueError("production build must not contain PR previews")
    for path in public.rglob("*"):
        if path.is_symlink() or path.name.lower() == ".git" or not (path.is_file() or path.is_dir()):
            raise ValueError(f"unsafe file in production build: {path.relative_to(public)}")


def deployed_source(repo):
    # Preview pushes share the branch. The last production commit on the
    # first-parent history records the source SHA in its subject.
    log_args = ("log", "-1", "--first-parent", "--format=%s", "--extended-regexp",
                "--grep=^deploy: [0-9a-f]{40}$", "HEAD")
    subject = git(repo, *log_args)
    if not subject and git(repo, "rev-parse", "--is-shallow-repository") == "true":
        # Read history behind the exact tip we checked out, even if a concurrent
        # push has moved the remote branch. Only commit objects are needed.
        tip = git(repo, "rev-parse", "HEAD")
        git(repo, "fetch", "--quiet", "--no-tags", "--unshallow", "--filter=tree:0",
            "origin", tip)
        subject = git(repo, *log_args)
    return subject.removeprefix("deploy: ")


def publish(public, remote, source, attempts=5):
    validate_build(public)
    for attempt in range(1, attempts + 1):
        # A disposable checkout keeps the source tree and artifact untouched.
        # Start from the latest remote tip on every attempt so a concurrent
        # preview addition or removal is included in the new commit.
        with tempfile.TemporaryDirectory(prefix="site-publish-") as directory:
            repo = Path(directory)
            git(repo, "init", "--quiet")
            git(repo, "remote", "add", "origin", remote)
            exists = subprocess.run(["git", "-C", str(repo), "ls-remote", "--exit-code",
                                     "origin", "refs/heads/gh-pages"], check=False)
            deployed = ""
            if exists.returncode == 0:
                git(repo, "fetch", "--quiet", "--depth=1", "origin", "gh-pages")
                git(repo, "checkout", "--quiet", "--detach", "FETCH_HEAD")
                deployed = deployed_source(repo)
                if deployed and deployed != source:
                    git(repo, "fetch", "--quiet", "--no-tags", "--filter=tree:0",
                        "origin", "refs/heads/master")
                    ancestor = git(repo, "merge-base", deployed, source)
                    if ancestor == source:
                        print(f"Skipping production build {source}: {deployed} is already deployed.")
                        return
                    if ancestor != deployed:
                        raise ValueError(f"Cannot deploy {source}: it diverges from deployed source {deployed}")
            elif exists.returncode != 2:
                exists.check_returncode()

            previews = repo / "pr-preview"
            if previews.is_symlink() or (previews.exists() and not previews.is_dir()):
                raise ValueError("unsafe preview umbrella directory")
            for path in repo.iterdir():
                if path.name in {".git", "pr-preview"}:
                    continue
                if path.is_dir() and not path.is_symlink():
                    shutil.rmtree(path)
                else:
                    path.unlink()
            shutil.copytree(public, repo, dirs_exist_ok=True)
            (repo / "CNAME").write_text("blowhorn.ai\n", encoding="utf-8")
            (repo / ".nojekyll").write_text("", encoding="utf-8")
            git(repo, "add", "--all", "--force", "--", ".", ":!pr-preview")
            if deployed == source and not git(repo, "status", "--porcelain"):
                print("Production is already up to date.")
                return
            # Record newer source commits even if they render identical files,
            # so a run for an intermediate source cannot deploy later.
            git(repo, "-c", "user.name=github-actions[bot]", "-c",
                "user.email=41898282+github-actions[bot]@users.noreply.github.com",
                "commit", "--quiet", "--allow-empty", "--signoff", "-m", f"deploy: {source}")
            pushed = subprocess.run(["git", "-C", str(repo), "push", "origin", "HEAD:gh-pages"],
                                    check=False)
            if pushed.returncode == 0:
                return
        if attempt < attempts:
            print(f"Production push failed ({attempt}/{attempts}); retrying fresh gh-pages", flush=True)
            time.sleep(attempt * 5)
    raise RuntimeError("Production deployment failed after repeated push attempts")


if __name__ == "__main__":
    publish(Path("public"), f"{os.environ['GITHUB_SERVER_URL']}/{os.environ['GITHUB_REPOSITORY']}.git",
            os.environ["GITHUB_SHA"])
