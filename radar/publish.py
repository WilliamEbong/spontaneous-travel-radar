"""Publish a finished scan from the PC or from GitHub, whichever else was published meanwhile.

python -m radar.publish sync                 # publish a scan left over from an earlier run, then match origin/main
python -m radar.publish scan "<message>"     # commit data/ and hits/ and publish them

A finished scan is held under PENDING before anything is reset, and until its push is confirmed. Every attempt starts from the newest origin/main and
adds the scan's files to it: the better scan's board wins, a file someone else changed meanwhile stays theirs, and the
lists and summaries are rebuilt. That reset is allowed only on GitHub or in a clone run-scan.ps1 -Install marked. Standard library only, so it still runs on GitHub when the install step failed.
"""
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path, PurePosixPath

from radar.quality import rank

PENDING = "refs/radar/pending"
REMOTE = "refs/remotes/origin/main"
TRIES, WAIT_S = 6, 60
LATEST, USAGE = "data/latest.json", "data/serpapi_usage.json"
REBUILT = {"data/series.json", "data/weekly-summary.json", "data/history/index.json", "data/digests/index.json", "hits/index.json"}


CHOOSES_A_REPOSITORY = {"GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR", "GIT_OBJECT_DIRECTORY",
                        "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_NAMESPACE", "GIT_PREFIX"}


def run(root, *args, index: str | None = None) -> subprocess.CompletedProcess:
    env = {k: v for k, v in os.environ.items() if k.upper() not in CHOOSES_A_REPOSITORY}
    if index:
        env["GIT_INDEX_FILE"] = index
    return subprocess.run(["git", *args], cwd=root, env=env, capture_output=True)


def git(root, *args, index: str | None = None) -> str:
    done = run(root, *args, index=index)
    if done.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {done.stderr.decode(errors='replace').strip()}")
    return done.stdout.decode().strip()


def marker(root) -> Path:
    return Path(root) / ".git" / "radar-scan-clone"


def require_own_clone(root) -> None:
    if os.environ.get("GITHUB_ACTIONS"):
        return
    m, here = marker(root), Path(root).resolve()
    if (not m.is_file() or m.read_text(encoding="utf-8") != git(root, "remote", "get-url", "origin")
            or Path(git(root, "rev-parse", "--show-toplevel")).resolve() != here
            or Path(git(root, "rev-parse", "--absolute-git-dir")).resolve() != here / ".git"):
        raise SystemExit(f"{Path(root).resolve()} is not a radar scan clone: nothing was changed")


def pending(root) -> str | None:
    done = run(root, "rev-parse", "--verify", "--quiet", PENDING)
    return done.stdout.decode().strip() or None


def fetch(root) -> bool:
    return run(root, "fetch", "origin", f"+refs/heads/main:{REMOTE}").returncode == 0


def push(root) -> bool:
    return run(root, "push", "origin", "HEAD:refs/heads/main").returncode == 0


def blob(root, commit: str, path: str) -> bytes | None:
    done = run(root, "cat-file", "blob", f"{commit}:{path}")
    return None if done.returncode else done.stdout


def merged_usage(base: bytes | None, ours: bytes, theirs: bytes | None) -> bytes:
    """Both hosts' lodging lookups count against the month's cap."""
    b, o, t = (json.loads(x or "{}") for x in (base, ours, theirs))
    return json.dumps({m: t.get(m, 0) + o.get(m, 0) - b.get(m, 0) for m in {*o, *t}}, indent=1, sort_keys=True).encode()


def chosen(path: str, base: bytes | None, ours: bytes, theirs: bytes | None, our_day: str, their_day: str, better: bool) -> bytes | None:
    """What to write over origin/main's copy of one file, or None to leave that copy."""
    p = PurePosixPath(path)
    if path == USAGE:
        return merged_usage(base, ours, theirs)
    if path == LATEST:
        return ours if better else None
    if p.parent == PurePosixPath("data/history") and theirs is not None and theirs != base:
        ours_wins = better if p.stem == our_day == their_day else ours.count(b"\n") > theirs.count(b"\n")
        return ours if ours_wins else None
    return ours if theirs == base else None


def overlay(root, scan: str) -> None:
    base, ours, theirs = (json.loads(blob(root, c, LATEST) or "null") for c in (f"{scan}^", scan, REMOTE))
    better = bool(ours) and (theirs == base or rank(ours) > rank(theirs))
    days = [x["scan_date"] if x else "" for x in (ours, theirs)]
    for path in git(root, "diff", "--name-only", "--no-renames", "--diff-filter=AM", "-z", f"{scan}^", scan).split("\0"):
        if not path or path in REBUILT or path.endswith(".csv"):
            continue
        data = chosen(path, *(blob(root, c, path) for c in (f"{scan}^", scan, REMOTE)), *days, better)
        if data is not None:
            target = Path(root) / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)


def rebuild(root) -> None:
    for command in ("export", "summarize"):
        subprocess.run([sys.executable, "-m", "radar.main", command], cwd=root, check=True)


def publish(root, scan: str | None) -> int:
    for attempt in range(TRIES):
        if attempt:
            time.sleep(WAIT_S)
        if not fetch(root):
            print("could not reach GitHub", file=sys.stderr)
            continue
        git(root, "reset", "--hard", REMOTE)
        if not scan:
            return 0
        overlay(root, scan)
        if git(root, "status", "--porcelain", "--", "data", "hits"):
            rebuild(root)
            git(root, "add", "data", "hits")
            git(root, "commit", "-m", git(root, "log", "-1", "--format=%B", scan))
            if not push(root):
                print("someone else published first", file=sys.stderr)
                continue
        git(root, "update-ref", "-d", PENDING)
        print("published")
        return 0
    print("not published" + (f"; the scan is kept as {PENDING} for the next run" if scan else ""), file=sys.stderr)
    return 1


def hold(root, message: str) -> str | None:
    """Commit data/ and hits/ as they are on disk to PENDING, without the clone's own index or branch."""
    with tempfile.TemporaryDirectory() as folder:
        index = str(Path(folder) / "index")
        git(root, "read-tree", "HEAD", index=index)
        git(root, "add", "data", "hits", index=index)
        tree = git(root, "write-tree", index=index)
    if tree == git(root, "rev-parse", "HEAD^{tree}"):
        return None
    git(root, "update-ref", PENDING, git(root, "commit-tree", tree, "-p", "HEAD", "-m", message))
    return pending(root)


def sync(root=".") -> int:
    require_own_clone(root)
    return publish(root, pending(root) or hold(root, "chore: data scan (recovered)"))


def publish_scan(root, message: str) -> int:
    require_own_clone(root)
    scan = hold(root, message)
    if not scan:
        print("nothing to publish")
        return 0
    return publish(root, scan)


def main(argv: list[str]) -> int:
    match argv:
        case ["sync"]:
            return sync()
        case ["scan", message]:
            return publish_scan(".", message)
    raise SystemExit(__doc__)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
