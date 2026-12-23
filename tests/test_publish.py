"""radar/publish.py against real git: the PC and GitHub both publish, and the better scan must win without losing the other's files."""
import json
import shutil
import subprocess

import pytest

from radar import publish

GOOD, BLOCKED = 97, 0


def git(root, *args):
    return subprocess.run(["git", *args], cwd=root, check=True, capture_output=True, text=True, encoding="utf-8").stdout.strip()


def board(day, pct, host, full=True):
    return {"scan_date": day, "host_mark": host, "health": {
        "full": full, "blocked": pct == BLOCKED, "queries_planned": 100, "queries_answered": pct, "error_status_answers": 0, "host": host}}


def write_scan(root, day, pct, host, full=True, usage=None):
    (root / "data/history").mkdir(parents=True, exist_ok=True)
    (root / "data/latest.json").write_text(json.dumps(board(day, pct, host, full)))
    (root / f"data/history/{day}.jsonl").write_text(f'{{"host": "{host}"}}\n' * pct)
    if usage:
        (root / "data/serpapi_usage.json").write_text(json.dumps(usage))


def push_scan(root, *args, **kw):
    write_scan(root, *args, **kw)
    git(root, "add", "data")
    git(root, "commit", "-qm", "scan")
    git(root, "push", "-q", "origin", "HEAD:main")


@pytest.fixture(scope="module")
def template(tmp_path_factory):
    root = tmp_path_factory.mktemp("hosts")
    git(root, "init", "-q", "--bare", "-b", "main", "origin.git")
    for name in ("rival", "pc"):
        git(root, "clone", "-q", "origin.git", name)
        for k, v in (("user.name", "t"), ("user.email", "t@example.com"), ("remote.origin.url", "../origin.git")):
            git(root / name, "config", k, v)
        git(root / name, "symbolic-ref", "HEAD", "refs/heads/main")
        if name == "rival":
            (root / name / "hits").mkdir()
            (root / name / "hits/old.json").write_text("{}")
            git(root / name, "add", "hits")
            push_scan(root / name, "2026-12-22", GOOD, "start", usage={"2026-12": 80})
    publish.marker(root / "pc").write_text("../origin.git")
    return root


@pytest.fixture
def hosts(template, tmp_path, monkeypatch):
    shutil.copytree(template, tmp_path, dirs_exist_ok=True)
    monkeypatch.setattr(publish, "WAIT_S", 0)
    monkeypatch.setattr(publish, "rebuild", lambda root: None)
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    return tmp_path / "pc", tmp_path / "rival", tmp_path / "origin.git"


def published(origin, path="data/latest.json"):
    return git(origin, "show", f"main:{path}")


def host(origin):
    return json.loads(published(origin))["host_mark"]


def test_a_healthy_scan_beats_a_blocked_one_published_first(hosts):
    pc, rival, origin = hosts
    write_scan(pc, "2026-12-23", GOOD, "pc", usage={"2026-12": 86})
    push_scan(rival, "2026-12-23", BLOCKED, "github", usage={"2026-12": 82})
    assert publish.publish_scan(pc, "chore: data scan") == 0
    assert host(origin) == "pc" and len(published(origin, "data/history/2026-12-23.jsonl").splitlines()) == GOOD
    assert json.loads(published(origin, "data/serpapi_usage.json")) == {"2026-12": 88}   # both hosts' lookups count
    assert not publish.pending(pc)


def test_a_worse_scan_never_replaces_a_better_one(hosts):
    pc, rival, origin = hosts
    write_scan(pc, "2026-12-23", BLOCKED, "pc", usage={"2026-12": 81})
    push_scan(rival, "2026-12-23", GOOD, "github")
    assert publish.publish_scan(pc, "chore: data scan") == 0
    assert host(origin) == "github" and "github" in published(origin, "data/history/2026-12-23.jsonl")
    assert json.loads(published(origin, "data/serpapi_usage.json")) == {"2026-12": 81}


def test_yesterdays_stranded_scan_adds_its_history_but_not_its_board(hosts):
    pc, rival, origin = hosts
    write_scan(pc, "2026-12-23", GOOD, "pc")
    origin.rename(origin.with_name("offline.git"))
    assert publish.publish_scan(pc, "chore: data scan") == 1 and publish.pending(pc)
    origin.with_name("offline.git").rename(origin)
    push_scan(rival, "2026-12-24", GOOD, "github")
    assert publish.sync(pc) == 0
    assert host(origin) == "github" and '"pc"' in published(origin, "data/history/2026-12-23.jsonl")
    assert not publish.pending(pc) and git(pc, "rev-parse", "HEAD") == git(origin, "rev-parse", "main")


def test_a_network_failure_at_any_fetch_keeps_the_stranded_scan(hosts, monkeypatch):
    pc, _, origin = hosts
    write_scan(pc, "2026-12-23", GOOD, "pc")
    origin.rename(origin.with_name("offline.git"))
    assert publish.publish_scan(pc, "chore: data scan") == 1
    kept = publish.pending(pc)
    assert publish.sync(pc) == 1 and publish.pending(pc) == kept
    origin.with_name("offline.git").rename(origin)
    real, calls = publish.fetch, []

    def flaky(root):
        calls.append(1)
        return len(calls) > 2 and real(root)
    monkeypatch.setattr(publish, "fetch", flaky)
    assert publish.sync(pc) == 0 and host(origin) == "pc" and len(calls) == 3


def test_a_push_that_loses_the_race_is_retried_on_the_new_head(hosts, monkeypatch):
    pc, rival, origin = hosts
    write_scan(pc, "2026-12-23", GOOD, "pc")
    real, calls = publish.push, []

    def late(root):
        if not calls:
            (rival / "data/scan-request.txt").write_text("04:17")
            push_scan(rival, "2026-12-22", GOOD, "start")
        calls.append(1)
        return real(root)
    monkeypatch.setattr(publish, "push", late)
    assert publish.publish_scan(pc, "chore: data scan") == 0
    assert len(calls) == 2 and host(origin) == "pc" and published(origin, "data/scan-request.txt") == "04:17"


def test_a_file_the_routine_changed_meanwhile_is_kept(hosts):
    pc, rival, origin = hosts
    (pc / "hits/new.json").write_text("pc")
    (pc / "data/note.txt").write_text("pc")
    write_scan(pc, "2026-12-23", GOOD, "pc")
    (rival / "data/note.txt").write_text("routine")
    push_scan(rival, "2026-12-22", GOOD, "start")
    assert publish.publish_scan(pc, "chore: data scan") == 0
    assert published(origin, "data/note.txt") == "routine" and published(origin, "hits/new.json") == "pc"


def test_a_folder_without_the_marker_is_never_touched(hosts):
    pc, _, _ = hosts
    publish.marker(pc).unlink()
    (pc / "data/latest.json").write_text("unsaved work")
    for call in (lambda: publish.sync(pc), lambda: publish.publish_scan(pc, "x")):
        with pytest.raises(SystemExit, match="not a radar scan clone"):
            call()
    assert (pc / "data/latest.json").read_text() == "unsaved work"


def test_a_clone_whose_remote_changed_is_refused(hosts):
    pc, _, _ = hosts
    marker = publish.marker(pc)
    marker.write_text("https://example.com/other.git")
    with pytest.raises(SystemExit, match="not a radar scan clone"):
        publish.sync(pc)


def test_a_later_scan_of_the_day_replaces_an_equal_one(hosts):
    pc, _, origin = hosts
    write_scan(pc, "2026-12-22", GOOD, "again")
    assert publish.publish_scan(pc, "chore: data scan") == 0
    assert host(origin) == "again" and "again" in published(origin, "data/history/2026-12-22.jsonl")


def test_inherited_git_variables_never_reach_another_checkout(hosts, monkeypatch):
    """A caller's GIT_DIR and GIT_WORK_TREE sent the reset to the owner's folder, which has the same origin."""
    pc, owner, _ = hosts
    (owner / "data/latest.json").write_text("unsaved work")
    monkeypatch.setenv("GIT_DIR", str(owner / ".git"))
    monkeypatch.setenv("GIT_WORK_TREE", str(owner))
    assert publish.sync(pc) == 0
    assert (owner / "data/latest.json").read_text() == "unsaved work"


def test_a_clone_that_points_at_another_folder_is_refused(hosts):
    pc, owner, _ = hosts
    (owner / "data/latest.json").write_text("unsaved work")
    git(pc, "config", "core.worktree", str(owner))
    with pytest.raises(SystemExit, match="not a radar scan clone"):
        publish.sync(pc)
    assert (owner / "data/latest.json").read_text() == "unsaved work"


def test_a_scan_that_could_not_be_staged_is_published_by_the_next_run(hosts):
    pc, _, origin = hosts
    write_scan(pc, "2026-12-23", GOOD, "pc")
    lock = pc / ".git/index.lock"
    lock.touch()
    with pytest.raises(RuntimeError, match="index.lock"):
        publish.publish_scan(pc, "chore: data scan")
    lock.unlink()
    assert publish.sync(pc) == 0 and host(origin) == "pc"


def test_a_scan_that_stopped_before_publishing_is_published_by_the_next_run(hosts):
    pc, _, origin = hosts
    write_scan(pc, "2026-12-23", GOOD, "pc")
    assert publish.sync(pc) == 0
    assert host(origin) == "pc" and git(origin, "log", "-1", "--format=%s", "main").startswith("chore: data scan")
