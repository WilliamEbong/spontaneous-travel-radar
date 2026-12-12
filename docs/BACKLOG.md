# Improvement backlog

These are the daily routine's improvements (`routine/PROMPT-daily.md`, section C), most valuable first. When the day's data turns up nothing more urgent, C does the top open item as that day's one change. It works on a `radar/iter-<date>` branch, adds a test where the item says so, and in the same pull request marks the item `done (iter <date>)`.

Each item lists:
- **Who notices:** who sees the problem, and how often.
- **Where:** the files to change.
- **Done when:** the check that proves it is finished.

Every item stays inside section C's allowed files; none touches anything on C's "Never" list. Add a new item only when it is real, with its "who notices" line, and keep the list ranked.

## 1. Same-day trips must not take a lodging-check slot (done (iter 2026-11-24))

**Who notices:** the scan, on any day a same-day trip qualifies as a candidate. That is now possible, because D-89 lets the candidate thresholds come down towards 60, and the history has 19 same-day trips, 6 of which were their weekend's best. `check_lodging` skips such a trip ("day trip", no lookups). But `scan` has already counted it as one of the 3 lodging checks of the day (`MAX_CANDIDATES_PER_SCAN`). D-66 does not count a skipped check as done, so it takes a slot again on every scan and can crowd out a real overnight candidate.

**Where:** `radar/main.py`, the pass-2 loop. Leave out `x.trip.nights < 1` before the slot is counted, and print why to stderr.

**Done when:** a test in `tests/test_main_offline.py` shows a same-day candidate takes no slot, while an overnight candidate still gets its check. `python -m pytest -q` passes.

## 2. The breakdown says "central room" when pass 2 found no room (done (iter 2026-11-25))

**Who notices:** William, reading a candidate's brief on a day when pass 2 found nothing acceptable within 6 km. The convenience line then ends "… · central room", while the lodging line says "nothing acceptable within 6 km" (D-78: the room part is added only once pass 2 has found one).

**Where:** `radar/score.py` (`convenience_line` and `breakdown`) and `radar/hits.py` (`pass2`, and `finalize`'s estimate path). Pass `room=` only when a room was chosen. The score itself does not change.

**Done when:** a test in `tests/test_hotels_hits.py` shows the line has no "central room" when `LodgingCheck((), None, 2)` finds nothing, and keeps it when a room is chosen.

## 3. `docs/ASK.md`: the storage numbers are out of date (done (iter 2026-11-26))

**Who notices:** an ASK session telling William how big the history is. ASK.md says each day is "about 300 rows, ~250 KB". Recent days are 65 to 227 rows and 87 to 378 KB.

**Where:** `docs/ASK.md`, "Storage plan". Measure the last 7 days of `data/history/` and write the range.

**Done when:** the numbers match the files, stated as a range with the date measured.

## 4. README: the local commands have no macOS or Linux form (done (iter 2026-11-27))

**Who notices:** anyone setting the project up outside Windows. The "Run locally" commands use `.venv\Scripts\python` only.

**Where:** `README.md`, "Run locally". Add one line with the `.venv/bin/python` form.

**Done when:** both forms are shown and no other README line changes.

## 5. README: the two scan commands have no macOS or Linux form (done (iter 2026-11-29))

**Who notices:** anyone running a scan outside Windows. Item 4 added the `.venv/bin/python` form for the tests only; the offline and live scan commands under "Run locally" still use `.venv\Scripts\python` alone (noted in the 2026-11-28 review of PR #11).

**Where:** `README.md`, "Run locally". Add the `.venv/bin/python` form under each scan command.

**Done when:** both scan commands show both forms and no other README line changes.

## 6. Pause the scan when Google answers with its error page (done (iter 2026-12-08))

**Who notices:** William, on most days since 4 Dec: trips found fell from about 175 a day (1-3 Dec) to 27, 67, 26 and 70 (4-7 Dec), while coverage stayed at 99-100%. The first scan to count them (7 Dec, after #14) shows 426 of the 443 empty flight answers were Google's error-status page (`errorHasStatus`), not real empty days; the weekend class found 0 trips. Today `fetch_leg` treats that page as a normal answer and goes straight on to the next query, 3-7 s later.

**Where:** `radar/flights.py`, `fetch_leg` (not the Day-1 query or the window rule). After a fresh page that was an error status, sleep longer before the next query (for example 20-40 s, growing while error pages come in a row and resetting on a good page), with a total extra-pause cap per scan of about 30 minutes so the scan (55-86 min from 3 to 8 Dec) stays well inside the workflow's 150-minute limit. No extra requests: the page is not fetched again and the budget is untouched.

**Done when:** a test in `tests/` shows an error-status page triggers the longer pause, a good page resets it, and the per-scan cap stops further pauses; `python -m pytest -q` passes; the next scans' `error_status_answers` in `data/latest.json` show whether it helped (if not, retrying error pages costs requests and is William's call).

## 7. Retry waits can push the scan past its deadline (done (iter 2026-12-12))

**Who notices:** William, on 11 Dec: coverage fell from 99.5% to 55.7% and trips logged from 232 to 130, the first time the scan hit its 110-minute deadline (`--deadline-min`, `radar/main.py`); 262 queries were skipped, all on the farthest weekends. The scan made 520 attempts for 371 answers: about 116 first attempts failed ("no data script in page") and each retry waits 30 s (`retry_wait`, `fetch_leg`), so roughly 58 of the 111 minutes went on retry waits, plus 7 minutes of error-page pauses (item 6). On 30 Nov to 10 Dec retries ran 6-44 a scan and scans took 55-87 minutes. It happened again on 12 Dec: coverage 54.4%, 272 queries skipped, 496 attempts for 360 answers, 13.7 minutes of error-page pauses, 111 minutes in all.

**Where:** `radar/flights.py`, `fetch_leg` (not the Day-1 query or the window rule), or `radar/main.py`'s scan loop. One option: cap the total retry waiting per scan (like `ERROR_PAUSE_CAP_S`), or wait less once past a share of the deadline, so a bad day costs retries rather than whole weekends. No extra requests, no change to `--budget` or the deadline itself.

**Done when:** a test in `tests/` shows the retry-wait cap stops further waits within a scan, and `python -m pytest -q` passes; the next scans' `budget_skipped` in `data/latest.json` show whether it helped. (The deadline was hit two days running, 11 and 12 Dec, so this is no longer conditional.)
