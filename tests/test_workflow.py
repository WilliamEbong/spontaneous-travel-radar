"""The scan workflow's "Already scanned today?" guard must use the Calgary date, the one the scan writes."""
import json
import re
import sys
import types
from datetime import datetime, timezone
from pathlib import Path

import yaml

import radar.windows  # noqa: F401  (loaded before the snippet swaps the datetime module)

WORKFLOW = Path(__file__).parent.parent / ".github" / "workflows" / "scan.yml"


def _guard_step() -> dict:
    steps = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))["jobs"]["scan"]["steps"]
    return next(s for s in steps if s.get("id") == "done")


def test_guard_date_is_calgary_not_utc(monkeypatch, capsys):
    step = _guard_step()
    assert "date -u" not in step["run"]
    assert step["env"]["PYTHONTZPATH"] == ""   # same zone data as the Scan step
    snippet = re.search(r'\$\(python -c "([^"]*CALGARY[^"]*)"\)', step["run"]).group(1)

    class Frozen(datetime):   # 02:00 UTC on 24 Nov = 19:00 on 23 Nov in Calgary: the two dates differ
        @classmethod
        def now(cls, tz=None):
            return datetime(2026, 11, 24, 2, 0, tzinfo=timezone.utc).astimezone(tz)

    monkeypatch.setitem(sys.modules, "datetime", types.SimpleNamespace(datetime=Frozen))
    exec(snippet, {})
    assert capsys.readouterr().out.strip() == "2026-11-23"


def test_every_page_redeploys_the_site_when_pushed():
    """A push that changes only table.html (D-77's scoring table) waited for the next scan to deploy."""
    on = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))[True]   # YAML 1.1 reads the key `on` as true
    pages = {p.name for p in WORKFLOW.parents[2].glob("*.html")}
    assert pages and pages <= set(on["push"]["paths"])


def test_scheduled_runs_watch_the_daily_routine():
    """The routine has no alert of its own; the scheduled scan runs the watchdog in a job of its own (never blocking the scan)."""
    job = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))["jobs"]["watchdog"]
    assert job["if"] == "github.event_name == 'schedule'" and "needs" not in job
    assert job["steps"][-1]["run"] == "python3 scripts/watchdog.py"


def test_the_daily_note_commit_names_only_paths_that_exist():
    """`git add` with a missing path adds nothing and fails, so the commit after it never runs. `data/research` (made
    by the first researched candidate) did that on every radar-daily run, and the agent had to retry without it."""
    root = WORKFLOW.parents[2]
    delivery = (root / "routine" / "PROMPT-daily.md").read_text(encoding="utf-8").split("## Delivery", 1)[1]
    paths = re.search(r"`git add ([^`]+)`", delivery).group(1).split()
    assert [p for p in paths if not (root / p).exists()] == []


def test_every_scan_run_ends_in_a_health_check():
    """A blocked scan must turn its run red, after the data is committed and without stopping the deploy."""
    jobs = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))["jobs"]
    job = jobs["scan-health"]
    assert job["needs"] == "scan" and "!cancelled()" in job["if"]
    assert "github.event_name != 'push' || startsWith(github.event.head_commit.message, 'chore: data scan')" in job["if"]
    assert '"chore: data scan' in (WORKFLOW.parents[2] / "scripts/run-scan.ps1").read_text(encoding="utf-8")
    assert job["steps"][0]["with"]["ref"] == "main"
    assert job["steps"][-1]["run"] == "python3 scripts/watchdog.py --scan"
    assert jobs["deploy"]["needs"] == "scan"


def test_a_scan_pushed_from_the_pc_deploys_the_page():
    on = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))[True]
    assert "data/latest.json" in on["push"]["paths"]


def test_only_a_full_scan_stops_todays_scan(tmp_path, monkeypatch, capsys):
    """A manual --cities scan of one city used to make every later start of the day skip."""
    snippet = re.search(r'd=\$\(python -c "([^"]*)"\)', _guard_step()["run"]).group(1)
    monkeypatch.chdir(tmp_path)
    (tmp_path / "data").mkdir()
    for full, seen in ((True, "2026-12-23"), (False, "")):
        (tmp_path / "data/latest.json").write_text(json.dumps({"scan_date": "2026-12-23", "health": {"full": full}}))
        exec(snippet, {})
        assert capsys.readouterr().out.strip() == seen


def test_github_publishes_through_the_shared_publisher():
    steps = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))["jobs"]["scan"]["steps"]
    run = next(s for s in steps if s.get("name") == "Commit data")["run"]
    assert "python -m radar.publish scan" in run and "git push" not in run and "rebase" not in run



def test_the_pc_scan_starts_again_when_the_owner_signs_in():
    """On 2026-12-26 a restart at 02:15 killed the 02:00 scan, and nothing started it again until the next night.
    Read as text: running -Install in a test registers the real Windows task."""
    script = (WORKFLOW.parents[2] / "scripts/run-scan.ps1").read_text(encoding="utf-8")
    assert re.search(r"\$atSignIn = New-ScheduledTaskTrigger -AtLogOn -User ", script)
    assert re.search(r"\$triggers = \(New-ScheduledTaskTrigger -Daily -At \$At\), \$atSignIn\s", script)
    assert re.search(r"Register-ScheduledTask .*-Trigger \$triggers", script)
