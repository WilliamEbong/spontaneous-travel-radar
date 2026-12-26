---
name: verify
description: Verify a Travel Radar change on the real dashboard with offline test data. Use before saying a change to the scan, scoring, hits, dashboard, scoring table, settings panel or offline copy works. Skip for docs-only changes and the daily data commits.
---

# Verify the radar

Never run a live `scan`, a manual workflow, or `scripts/run-scan.ps1`. Never save settings against the real GitHub or use a real token. Those contact Google or write to the public repository.

## Start (repo root, Git Bash)

1. No `.venv`? `uv venv --python 3.12 .venv && uv pip install --python .venv -e ".[dev]"`
2. `OUT="$(cygpath -m "$TEMP")/radar-verify" && .venv/Scripts/python scripts/dashboard_fixtures.py "$OUT" && cp sw.js "$OUT/hits/"` runs the real pipeline on recorded fares. Expect: `empty` 0 passed, `passed` 3 passed and no hits, `hits` and `live` 8 passed with one hit per trip class.
3. In the background, from `$OUT`: `<repo>/.venv/Scripts/python -m http.server 8765 --bind 127.0.0.1`. Ready when `curl -sI http://127.0.0.1:8765/hits/index.html` says 200. If the port is taken, use another; do not stop a server you did not start.
4. In Playwright run `async (page) => page.clock.setFixedTime(new Date('2026-10-08T18:00:00Z'))` before the first page. Hits vanish once their trip date passes, so the real clock hides them.
5. The app keeps an offline copy of itself, so an earlier run can serve you old code. On `/hits/index.html`, first and at the end, run this (leave out the reload at the end, or the copy comes back):
   `async (page) => { await page.evaluate(async () => { for (const r of await navigator.serviceWorker.getRegistrations()) await r.unregister(); for (const k of await caches.keys()) await caches.delete(k); }); await page.reload(); }`
6. The Playwright browser is shared. If it is in use, wait; do not close someone else's.

## Drive (Playwright, 390 and 1440 px wide)

Compare what the page prints with the files behind it. A page that loads is not a pass. Read `/hits/data/latest.json`, `/hits/hits/index.json` and `/hits/data/history/2026-10-08.csv`.

- **Verdict**, all four states: headline count, top hit and prices match `is_hit` rows, the best of each trip class. The top hit has the highest `final_score`. `empty` and `passed` say nothing is worth booking. The first three say it is a learning run, on top and under health; `live` does not. Open a hit's brief: lodging, events and links match its Markdown file.
- **Scored 70 or more**: 0, 3, 8 and 8 trips across the four states. Each row's stage, score and price match its `hits/index.json` entry, and `passed` shows one near miss (91; this state sets that trip's own hit line to 100).
- **City cards**: each card shows its `best_by_city` row (score, total for two, per-person fare, dates, stops, share, class). Click all four sorts and read the order each time: Score high to low, Price low to high, A to Z, My order as in `config/cities.yaml`. Score and Price agree on this data: change a price or score in `latest.json` so they differ.
- **Open a city**: one row per `windows` entry for it, best score first; the price history matches `data/series.json` (give one city two or more days there, so the chart draws, and check its low and high); the Google Flights link carries that trip's airport and dates.
- **Score**: open several breakdowns, with a tap and with the keyboard (focus alone opens it; Enter then closes it). The points add up to the score shown (rounding aside). Escape closes.
- **Scoring table** (`table.html`): row count equals the CSV, all four sorts order correctly, the filter narrows and its count agrees. Add a shorter `2026-10-07.csv` and its entry to `data/history/index.json`: choosing that day shows its rows, puts `?day=2026-10-07` in the address, survives a reload, and the CSV link points to it.
- **Health and note**: coverage, errors and requests match `latest.json` `health`; the newest daily note renders.
- **Settings save**: on `/hits/index.html` run [settings-save.js](settings-save.js) through `browser_run_code_unsafe` with its absolute path as `filename`. It answers for GitHub, so no request reaches the real one. Expect Las Vegas above Seattle, `disabled` holding only `montreal`, one line added to `cities.yaml`, `mode`, `weekend` `enabled` and `dayoff` `hit_threshold` (85) changed in `scoring.yaml` with comments kept and nothing else, `daysOff` with 14 October extra and 15 October blocked, `blocked` empty and `tokenLeft` null.

## Break it (edit only files in `$OUT`; rebuild after)

- Set a city's name to `<img src=x onerror=alert(1)>` in `latest.json`: it shows as plain text.
- Set `scan_ts` to `2026-10-06T18:00:00Z`: the page says there are no new fares and health turns bad.
- Delete `score` from one `windows` row: the page falls back to the saved scan with a warning, or says the scan could not be loaded. It never shows half a page.
- Rebuild the fixtures, load `/hits/` twice, then `page.context().setOffline(true)` and reload: the saved scan appears, marked Saved. Go back online: within about 20 seconds the page reloads itself and the mark goes.
- With Settings open and a city moved but not saved, change a price in `latest.json` and run `document.dispatchEvent(new Event('visibilitychange'))` in the page: nothing reloads and the edit stays. Reload by hand: the new price shows.
- Then attack whatever the change touched: empty lists, one city, a 4-day trip, a missing lodging price.

## Known faults (report as known; delete the line once fixed)

- 2026-12-26: the headline, hit cards and Scored 70 rows print the weekend window, not the trip's own days, so a trip that leaves the evening before shows a day late (Las Vegas "Fri 20" leaves Thu 19). City cards are right.

## Existing tests (run the three together)

- `.venv/Scripts/python -m pytest -q -p no:cacheprovider --ignore=tests/test_publish.py`
- `.venv/Scripts/python -m pytest -q -p no:cacheprovider tests/test_publish.py -k "stranded or race or blocked"`
- `.venv/Scripts/python -m pytest -q -p no:cacheprovider tests/test_publish.py -k "not (stranded or race or blocked)"`

## Report and clean up

Give a pass or fail per flow with the page value beside the file value, screenshots of `/hits/` at both widths (scroll to the bottom first: cards stay blank until seen), console errors, and test counts. A missing `sw.js` error in the states without a copy is expected. Any mismatch not under Known faults is a fail, even if the tests pass. Close Playwright, stop your server and leave `git status` as you found it. The live Google and SerpApi scan, and a real save to GitHub, are not tested here: say so and leave them to William.
