# Handoff: radar fix

Branch `fix/flight-scan-unblock`. What and why: D-90 and D-91 in `docs/notes/decisions.md`. Log: `SESSION-LOG-radar-fix.md`.

To make it live, in this order:
1. Merge the branch to `main`, then update the main checkout (`git pull --ff-only`).
2. On the PC, from the repo root: `powershell -ExecutionPolicy Bypass -File scripts\run-scan.ps1 -Install`.
3. First scan: `Start-ScheduledTask SpontaneousTravelRadar`. Then read `C:\Users\Owner\radar-scan.log`.
4. Close `claude/google-refusal-and-models` without merging: its code is in this branch.

The task runs only while William is signed in to Windows (a locked screen is fine). After a restart with nobody signed in,
that night's scan does not run on the PC. GitHub's fallback tries at 04:17, and `scan-health` goes red if it is refused.
Running it signed out would need his Windows password stored in the task, which is his to decide.

If GitHub cannot be reached, the script tries 6 times, a minute apart, both at the start and when it publishes. A finished
scan is kept in the clone (`refs/radar/pending`) and published by the next run. The task is also set to restart 3 times, 15
minutes apart. Whether Windows applies that when the script exits with an error is not proven.

Rehearsal scripts are in the shared notes folder, `radar-rehearsal/`: `make-rig.sh`, `guard.sh`, `install.ps1`,
`offline-start.sh` and `github-side.sh`.

## Known limits of publishing (accepted 2026-12-23)

- When an unpublished scan from an earlier day is recovered, that day's history is compared by row count. A better PC scan
  can lose to a weaker GitHub scan of the same day when both have the same number of rows.
- If all six publishing attempts fail on GitHub's runner, that fallback scan is lost with the runner.
