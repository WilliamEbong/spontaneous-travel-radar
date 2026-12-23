# Session log: radar fix (2026-12-23, branch fix/flight-scan-unblock)

- Pulled `main` to 2c565ae and created the branch. The untracked files that were already there are untouched.
- Experiment: 30 random queries from today's real plan, run from the home connection with the project's own code. 23 got
  an answer on the first try, 7 got a "Verifying..." page, and none got the short [list 4, list 1] page. The morning's
  GitHub runs (scan 51308250199, probe 51358548355) got no fare. Cause: Google refuses GitHub's addresses.
- Found a cloud session's branch, `claude/google-refusal-and-models` (c3e6763), with the same diagnosis from the GitHub
  side. Took its code, tests and D-90/D-91 instead of writing them twice, and left out its edit to `docs/LEARNING-RUN.md`,
  which is not mine to change. Undo: revert.
- Decision: the PC is the main host and GitHub the fallback. The PC scan gets its own clone in `~\radar-scan`, because
  the working checkout is in OneDrive and other sessions switch its branch. Undo: `Unregister-ScheduledTask`.
- Decision: `coverage_pct` counts only real answers. Google's error page no longer counts.
- Decision: a blocked scan keeps the last real board and its `scan_ts`. `site/` is outside this piece, so the page's
  existing "last scan is N hours old" notice does the telling.
- Decision: the health check is a job of its own. An existing test pins the `watchdog` job to run alone on scheduled runs.
- No scheduled task was created. Only the settings objects were built, to check them.
- Full live scan from the home connection, in an isolated copy with no SerpApi key: 570/578 (98.6%), 8 bot-check pages, 0 error pages, 4,476 s.
- `run-scan.ps1` run from start to finish on those fares against a throwaway origin, with a rival scan pushed in the middle: 578/578,
  0 errors, the PC's board published whole, the rival's other files kept. A second run the same day skipped itself.
- Codex, medium effort, two passes, 12 findings. Eight fixed: overlap between the two hosts (both sides), no health check on the
  PC's push, the custom clone path, lost unpushed scans (three findings), and a board blanked by a scan of error pages only.
- Four left as they are: the board of 23 Dec is already empty and the first PC scan replaces it; the old Haiku 5.5 probe record is
  history; a green check is right once a healthy scan has replaced a blocked one; a dropped scan can lose at most 6 lodging
  lookups from the count, against a margin of 50 under the free quota.
- Found in testing: Python on Windows wrote CRLF, so each push would have rewritten every data file. Fixed, with a test.

## Second round: the orchestrator's nine findings

- All nine confirmed in the code. Tests written first and seen to fail.
- Decision: one publisher, `radar/publish.py`, replaces the rebase logic in both `run-scan.ps1` and `scan.yml` (findings 2, 3, 5
  and the retries in 6). A line-by-line rebase cannot tell which scan is better. Undo: revert the commit.
- Decision: an unhealthy scan no longer replaces the board even when it found some trips. Its rows still go into that day's history,
  unless the day already has a better scan.
- Decision: the task keeps its signed-in logon type. No password is stored.
- The old script, run on a throwaway checkout, destroyed unsaved work. The new one refuses the folder and the work is still there.
- `-Install` rehearsed with the throwaway task `RadarRehearsalThrowaway`: task result 0, 578 of 578, a blocked GitHub scan published
  midway was replaced, the 04:17 request file was kept, the task was deleted. The run asked Google for the 8 missing searches.
- Not proven: Task Scheduler's restart after a non-zero exit. Windows denied access to the small test script, and that was
  left alone.
