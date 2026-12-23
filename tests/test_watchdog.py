"""The loops' watchdog (scripts/watchdog.py): a day without a daily note or a tuning night must fail loudly."""
import json
from datetime import date

from scripts.watchdog import main, problems, scan_problems


def _repo(tmp_path, note_days=(), run_days=(), scan_days=15, first_scan=9):
    (tmp_path / "data/digests").mkdir(parents=True)
    (tmp_path / "data/tuning").mkdir(parents=True)
    (tmp_path / "data/history").mkdir(parents=True)
    for d in note_days:
        (tmp_path / f"data/digests/{d}.md").write_text("note", encoding="utf-8")
    (tmp_path / "data/tuning/runs.jsonl").write_text("".join(json.dumps({"date": d}) + "\n" for d in run_days), encoding="utf-8")
    for i in range(scan_days):
        (tmp_path / f"data/history/2026-11-{first_scan + i:02d}.jsonl").write_text("", encoding="utf-8")
    return tmp_path


def test_a_healthy_morning_has_no_problems(tmp_path):
    root = _repo(tmp_path, note_days=["2026-11-22", "2026-11-23"], run_days=["2026-11-22", "2026-11-23"])
    assert problems(date(2026, 11, 24), root) == []        # before today's routine: yesterday's note is the newest
    assert problems(date(2026, 11, 23), root) == []


def test_a_missed_day_of_the_routine_is_reported(tmp_path):
    root = _repo(tmp_path, note_days=["2026-11-21"], run_days=["2026-11-22"])
    out = problems(date(2026, 11, 24), root)
    assert len(out) == 2 and "daily note" in out[0] and "2026-11-21" in out[0] and "tuning" in out[1]


def test_tuning_is_not_expected_while_it_is_still_collecting(tmp_path):
    root = _repo(tmp_path, note_days=["2026-11-23"], run_days=[], scan_days=13)
    assert problems(date(2026, 11, 24), root) == []         # under 14 scan days the loop writes nothing (D-82)
    assert problems(date(2026, 11, 24), _repo(tmp_path / "b", note_days=["2026-11-23"], scan_days=14))   # from 14 it must


def test_the_start_guard_matches_the_tuning_loop():
    from scripts import tune_loop
    from scripts.watchdog import MIN_DAYS
    assert MIN_DAYS == tune_loop.MIN_DAYS


def test_a_skipped_day_is_reported_even_after_the_routine_resumes(tmp_path):
    """Codex: Monday missed, Tuesday ran before the (late) check: a newer note must not hide Monday."""
    root = _repo(tmp_path, note_days=["2026-11-22", "2026-11-24"], run_days=["2026-11-22", "2026-11-24"])
    out = problems(date(2026, 11, 24), root)
    assert len(out) == 2 and "2026-11-23" in out[0] and "2026-11-23" in out[1]


def test_no_tuning_night_is_due_before_the_14th_scan_day(tmp_path):
    """Codex: the 14th history file landing this morning makes tonight eligible, not yesterday."""
    root = _repo(tmp_path, note_days=["2026-11-23"], scan_days=14, first_scan=11)   # 11-11 to 11-24
    assert problems(date(2026, 11, 24), root) == []


def _scan(tmp_path, scan_date="2026-12-23", **health):
    (tmp_path / "data").mkdir(exist_ok=True)
    health = {"full": True, "blocked": False, "queries_planned": 584, "queries_answered": 580, "error_status_answers": 0, "host": "local", **health}
    (tmp_path / "data/latest.json").write_text(json.dumps({"scan_date": scan_date, "health": health}), encoding="utf-8")
    return tmp_path


def test_a_healthy_scan_passes(tmp_path):
    assert scan_problems(date(2026, 12, 23), _scan(tmp_path)) == []


def test_the_coverage_line_is_not_rounded(tmp_path):
    """467 of 584 is 79.97%, which used to round to 80.0 and pass."""
    today = date(2026, 12, 23)
    assert scan_problems(today, _scan(tmp_path, queries_answered=467))
    assert scan_problems(today, _scan(tmp_path, queries_answered=468)) == []
    assert scan_problems(today, _scan(tmp_path, queries_answered=468, error_status_answers=1))
    assert scan_problems(today, _scan(tmp_path, queries_planned=0, queries_answered=0))


def test_a_blocked_thin_partial_or_missing_scan_fails_the_run(tmp_path, monkeypatch, capsys):
    """17 to 23 Dec: seven blocked scans in a row, every run green."""
    today = date(2026, 12, 23)
    assert "blocked" in scan_problems(today, _scan(tmp_path, queries_answered=2, blocked=True))[0]
    assert "318 of 584" in scan_problems(today, _scan(tmp_path, queries_answered=532, error_status_answers=214))[0]
    assert "some cities" in scan_problems(today, _scan(tmp_path, full=False))[0]
    assert "2026-12-22" in scan_problems(today, _scan(tmp_path, scan_date="2026-12-22"))[0]
    monkeypatch.chdir(_scan(tmp_path, queries_answered=2, blocked=True))
    assert main(["--scan", "--date", "2026-12-23"]) == 1 and "::error::" in capsys.readouterr().out
