# Handoff: radar fix

Branch `fix/flight-scan-unblock`. What and why: D-90 and D-91 in `docs/notes/decisions.md`. Log: `SESSION-LOG-radar-fix.md`.

To make it live, in this order:
1. Merge the branch to `main`, then update the main checkout (`git pull --ff-only`).
2. On the PC, from the repo root: `powershell -ExecutionPolicy Bypass -File scripts\run-scan.ps1 -Install`.
3. First scan: `Start-ScheduledTask SpontaneousTravelRadar`. Then read `C:\Users\Owner\radar-scan.log`.
4. Close `claude/google-refusal-and-models` without merging: its code is in this branch.

The task runs only while William is signed in to Windows (a locked screen is fine).
