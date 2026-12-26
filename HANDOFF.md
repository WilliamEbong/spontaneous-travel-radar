# Handoff: Spontaneous Travel Radar (state as of 2026-12-23, after the scan moved to William's PC, D-91)

Read this first in a fresh session. Then `docs/notes/decisions.md` (D-01 to D-91, one entry per
judgment call), `docs/ASK.md` (how to answer William's questions from the data), and `SESSION-LOG.md`
(what happened, in order). `BUILD-PLAN-v2.md` and `docs/research/2026-11-09-fare-references.md` are the
design record for v2; `BUILD-PLAN.md` and the design doc in `docs/superpowers/specs/` are v1 background.

## What it is

A $0-to-run deal radar for spontaneous weekend trips from Calgary (YYC) for two adults. A Python
collector on William's PC (GitHub Actions is the fallback, D-91) scans Google Flights daily, scores every trip, checks real lodging for
candidates, and publishes JSON to this public repo; GitHub Pages serves a static dashboard William
checks on his phone; a Claude routine runs once a day to research candidates, write a note, run the
nightly self-tuning step and propose at most one other change. William wants alerts only for deals so
exceptional he books on sight; a quiet dashboard is the system working. It never stops (D-82): the
learning run (`mode: dry-run`, nothing alerts, everything is logged and shown) has no end date, and the
radar tunes its own price judgment every night, autoresearch-style (`docs/TUNING-PLAN.md`). Going live
with email stays William's decision.

## Landed 2026-11-23/24: the maintenance pass (PR 3), the watchdog (PR 4) and the loop that works now (PR 5)

A maintenance pass from 2026-11-22/23 (D-84, D-86, D-87), merged with `origin/main` up to `b62304b`, 157 tests (129 on
`main`). In short: guards on everything Google Flights, SerpApi and Open-Meteo send; atomic writes of the day's
history, the caches and the hit files; the backtest on D-41's formula; a `--cities` re-run keeps the other cities'
history; same-day trips kept out of SerpApi; a failed SerpApi search retried; `--try` held to one step from the
live config; trip cards show the trip's own days; the judging copy uses the live thresholds; README separates the
offline and live scans. William approved three edits directly: the `scan.yml` same-day guard (Calgary date, not
UTC), `table.html` in the Pages push filter, and the weekly prompt's field names. Clean-up: about 50 lines fewer,
config loads 10x faster; graphify scope in `.graphifyignore`, the graph itself local in `graphify-out/` (not
committed; after the merge run `/graphify . --update` in the main checkout).

Self-tuning (D-82, D-89): since 2026-11-24 it judges the history that exists. The replay windows start small and grow,
and the train score is real (27.90 on 15 days, against 0.00 before). A change is kept only if it wins by 1 point and in 90%
of 1,000 redraws of the days. The candidate thresholds' floor follows the data, between 60 and 65 (it supersedes
D-87(1)); the hit line of 80 and dry-run mode are unchanged. The daily improvement step now does the top open item of
`docs/BACKLOG.md` when the data shows nothing more urgent; its first pull request was #6 on 2026-11-24. A watchdog
(D-88) fails the scheduled scan run when a day passes without a daily note or a tuning night. Live evidence is in
`LOOP-HEALTH.md`.

`OVERNIGHT-CHANGES.md` on the branch opens with a plain-words summary, then every commit with how to undo it, the
loop's health, what is still William's call, and the exact merge and rollback steps.

## Everything on `main` is live

Merged and deployed on 2026-11-09/10, newest last: dashboard v2 (D-36), settings panel (D-43 to D-48),
softened departure rule and time curve (D-50/51), two trip classes (D-52 to D-55), price below the bad
line (D-56), the v2 deal model and three passes (D-57 to D-73), schedule hardening (D-74), score
breakdown panel (D-75), components and inputs on every history row (D-76), scoring table and sky words
(D-77), one objective time scale and convenience evidence (D-78), hourly backup scan slots (D-79), the dashboard in
William's archive-of-looking system (D-80, merged and deployed 2026-11-11 16:10 Calgary as `bac6a89`: `DESIGN.md`
holds the tokens, `PRODUCT.md` the product truth, `site/art/README.md` the photograph's provenance), equal cards and
the motion layer (D-81, built unattended on branch `ux-motion`, merged and deployed 16:57 Calgary as `ce8af85`;
`DESIGN.md` Motion describes it), the on-time scan start (D-83). `pytest -q`: 129 tests on `main`, no network.

**Merged to `main` on 2026-11-12 (D-82, pull request 2, merge `8a3927a`; William: "merge it ... loop approved")**: the permanent self-tuning loop. Rolling route
ladders, the replay harness `scripts/backtest.py`, the nightly trial loop `scripts/tune_loop.py` with its switch
file `config/tuning.yaml`, `radar-daily` without an end date, `PROMPT-tune.md` superseded; 129 tests, which read a
frozen copy of the scoring config (`tests/fixtures/scoring.yaml`) because the loop edits the live one. It is
live: `radar-daily` reads `routine/PROMPT-daily.md` from `main`, first run under the new rules 2026-11-13 08:30
Calgary. All merged worktrees and their branches were removed on 2026-11-13 (`tune-loop`, `dashboard-v2`,
`settings-panel`, `v2-deal-model`, `score-breakdown`, `scoring-table`, `time-score`, and earlier `archive-look` and
`ux-motion`); `.claude/worktrees/` is empty and `main` is the only branch, here and on GitHub.

Live: https://williamebong.github.io/spontaneous-travel-radar/ and `table.html` (scoring table).
Verified on the live site at 16:58 Calgary on 2026-11-11 after the D-81 deploy: the sticky frame, the best deal
under the horizon, 20 trays of one height (243 px at 390 and 1440), the breakdown slip on tap, the bar turning to
paper, no console errors, no horizontal scroll; the web fonts only download
where Perpetua, Franklin Gothic and Consolas are not installed (William's phone), so check it there once.

## What runs, and when (Calgary time; the repo and logs use UTC)

- **02:00 daily, on William's PC** (D-91): the scan. The Windows task `SpontaneousTravelRadar` runs
  `scripts/run-scan.ps1` in its own clone, `C:\Users\Owner\radar-scan`, and pushes `data/` and `hits/`; the push
  redeploys the page. About 75 minutes. Log: `C:\Users\Owner\radar-scan.log`. A missed start runs when the PC is
  next on, and a scan cut off by a restart carries on at the next sign-in (D-93). William must be signed in to Windows (a locked screen is fine). Set up or repair it with `powershell -ExecutionPolicy Bypass -File scripts\run-scan.ps1 -Install`.
- **04:17 daily, the fallback**: the same scan on GitHub (`.github/workflows/scan.yml`), which skips itself when the PC
  has already scanned. Google has refused GitHub's servers since 17 Dec, so expect a blocked scan there. Every run
  ends in the job `scan-health`, red when today's scan is missing, blocked, under 80% or not of every city. The routine `radar-scan-kick`
  (`trig_01UQCVfkznWADLkwMBqe77hs`, Haiku 5.5, cron 10:17 UTC) pushes `data/scan-request.txt`, and
  `.github/workflows/scan-kick.yml` dispatches the scan on that push (D-83). The cron slots from 10:17 to
  16:17 UTC stay as a backup (D-79); a second start on the same day skips itself (D-74); manual
  `gh workflow run scan.yml` always runs. About 60 to 80 minutes, 572 to 688 Google Flights fetches,
  cap 900. Commits `data/` and `hits/`, redeploys Pages. GitHub's own scheduler ran the cron 7.5 to
  10 h late every day from 11-09 to 11-12: hence the routine. The routine pushes `HEAD:main`, not `main`: its
  sandbox often has a detached HEAD, which made the start fail on 11-15, 11-16 and 11-19 (fixed 11-19, D-83).
  To check a morning: `gh run list` should show `scan-kick` then a `workflow_dispatch` scan near 10:18 UTC.
- **08:30 daily**: `radar-daily` (Opus 5.6 since D-90, routine `trig_01VGioWFbgQxwEh1iZRypsCw`, cron 14:30 UTC,
  every day with no end date (D-82), instructions in `routine/PROMPT-daily.md`): pass 2's Airbnb step and pass 3 research on
  today's candidates, the self-tuning step (section T: `python scripts/tune_loop.py --date <date>`; a kept
  change goes live as one `tune:` commit), a note to `data/digests/<date>.md` (shown on the page), at most
  one other change a day as a PR on a `radar/iter-*` branch (Codex reviews on open; a reviewer subagent if
  Codex stays silent), merges yesterday's PR after reading its review. Its 12-08 run writes a one-time
  month-one summary that ends nothing.
- **Self-tuning, every night** (D-82, `docs/TUNING-PLAN.md`): starts once 14 scan days exist (about
  2026-11-22; "collecting, N of 14 days" until then). 16 offline trials over the price-judgment settings,
  kept only when the hindsight price score wins by 1 point within the guardrails; every trial in
  `docs/tuning-log.md`, every score with its inputs in `data/tuning/runs.jsonl`. Expect it to keep nothing
  until about 22 scan days, when the rolling ladders reach the train days.
- **2026-12-09 06:00**: `radar-tune` (one-shot `trig_01E542toF6zwmddqDsjRGXeX`) was disabled on 2026-11-12 on
  William's word: the nightly loop replaces it (D-82), and its prompt (`routine/PROMPT-tune.md`) only replies
  "superseded" and stops. Re-enable at https://claude.ai/code/routines/trig_01E542toF6zwmddqDsjRGXeX.
- Disabled: hit reviewer `trig_01TvveuLCRL8QwbwuF52yd9Y` (live mode only), weekly digest
  `trig_01V9gJ6rL1sDuSsqDkE11oxo` (folded into the daily note). Manage all at https://claude.ai/code/routines.
- GitHub Apps installed by William on all his repos: Claude (routine push, PRs, webhooks) and the
  ChatGPT Codex Connector (automatic PR review is ON for this repo; it did not review probe PR #1, so
  the first real `radar/iter-*` PR shows whether it works).

## How a trip is judged (v2, D-57 onward; the formula is `radar/score.py`)

Two classes, kept distinct everywhere (gold border and label for "No day off needed"):
- **Needs a day off**: Fri off, Mon off, stat blocks; scanned 42 to 112 days out (approval lead time);
  departures from 19:30 the evening before through the end of day 1; home in Calgary by 16:00 on the
  last day off (hard).
- **No day off needed**: Fri from 17:30 or Sat morning out, home Sun by 16:00; 3 to 42 days out; near
  non-stop cities only (air time 3 h or less); basic fares allowed in both classes, carry-on priced in.

Pass 1, every trip, no AI. Score out of 100:
- **Price 45**: the complete trip for two (flights + room estimate at the season's good rate + transit)
  as a share of the route's *typical* trip from `config/references.yaml`: 45 points at 60% of typical
  or less, 25 at 75%, 0 at 100%, falling to −10 at 130% and on down (cheaper always ranks higher).
- **Time there 20**: hours awake = landing to take-off − 4.5 h airports − 10 h a night; 31 h = 20
  points for every class (the most a 3-day weekend can give); under 7.75 h the trip is dropped.
- **Convenience 10**: non-stop both ways 10; one stop 5 (layover ≤ 150 min) or 2; −2 airport > 45 min
  from downtown; −3 car needed; −2 outbound lands before 05:00; −3 fringe room after pass 2.
- **City 15**: rank/10 × 15. **Weather 10**: forecast within 15 days, else monthly normals; 10 minus
  1 per 3 °C outside 15–27 °C minus rain%/20, averaged over the days.
Candidate = flights at or under the route's *good* level and score ≥ 70 (per class in config).

Pass 2, candidates (max 3 a scan), SerpApi: Google Hotels and vacation rentals, 4–5 star, rating 4.3+,
listed neighbourhoods or within 6 km of the centre; cheapest acceptable option replaces the estimate;
price term recomputed. SerpApi self-cap 200 lookups a month (free tier 250); counter in
`data/serpapi_usage.json`. Pass 2b (routine): Sonnet subagent looks for Airbnb; a price counts only
with a concrete total and link.

Pass 3, survivors, Opus in `radar-daily`: what is on for those dates against `config/interests.yaml`
(hip-hop, R&B, jazz, Afrobeats; art, history, markets, nightlife, street festivals; concerts under $60
or $100 if famous; the "cannot get this in Calgary" test), each find scored uniqueness × fit ×
affordability, summed and capped at +10; cached 7 days in `data/research/`. Final ≥ 80 (per class)
and real lodging in hand = a hit: `hits/dry-run/` this month, `hits/` live; otherwise
`hits/near-miss/` with the whole breakdown.

## Data and storage (D-76, D-77; details in `docs/ASK.md`)

- `data/history/<date>.jsonl`: every logged trip (cheapest per airport pair plus the winner per
  city-weekend), with `components` and `inputs` behind the score. `<date>.csv`: the same, flat, one
  evidence line and points per criterion; `latest.csv`, `index.json`. About 0.5 MB a day in git.
- `data/latest.json`: what the page shows; every row carries `breakdown`. `data/series.json`: 30-day
  price lines per city and class. `data/weekly-summary.json`.
- `hits/candidates|near-miss|dry-run|`: one JSON per trip with all three passes, options and links.
- `config/references.yaml`: route ladders (typical / good / exceptional flights per person, rooms per
  night by season), with sources; `config/scoring.yaml`: weights, anchors, classes, thresholds, time
  rule; `config/cities.yaml`; `config/days_off.yaml` (from the panel); `config/interests.yaml`.
- Asking: open a Claude Code session in this folder and ask in plain words; `docs/ASK.md` guides it.

## Dashboard and panel

Look: archive-of-looking (D-80, `DESIGN.md`); the first frame is the verdict over the Earth's limb, the rest is
paper; motion as in `DESIGN.md` Motion (D-81, on the `ux-motion` branch until merged). Order: Hits (with brief: flights link to Google Flights for the dates, Google Hotels link, one link per
lodging option, Airbnb link when found, what's on with reasons), Passed (every 70+ trip and the pass it
reached), Every city (best deal by score, the route's typical and exceptional, every weekend on tap,
price history per class), daily note; health behind the pulse button (coverage, requests of 900,
errors, blocked, candidates, lookups of 200); settings behind the gear (GitHub token once, cities on/off
and order, days-off calendar, trips: day-off lead weeks and weekend switch, per-class thresholds,
optional overall cap; Save commits to `config/`). Every score opens its breakdown on hover, focus or
tap. `table.html`: any day's scoring table, sort, filter, download.

## Open questions for William (defaults in place)

1. Weekend-only trips top out at 12.6 of 20 on time (20.5 h awake at best), so they need a
   near-exceptional price to reach 80; the per-class hit line in the panel is the knob if that feels too
   strict (D-78). Replayed over the 584 rows logged before D-78, the 7.75 h floor would drop 155
   trips (29 of 324 winners); `time_floor_share` is the knob.
2. Round-trip repricing is not built: fast-flights cannot price an exact leg pair, so totals are
   one-way sums, 3 to 15% above Google's headline for the same flights (D-61).
3. New Orleans stays on the list (no nonstop, no deal history, low confidence) by William's choice.
4. The 16-week upper bound for day-off trips is config, not in the panel.
5. `TICKETMASTER_KEY` secret is unused and can be deleted on GitHub.
6. Codex review on real PRs is unproven (probe PR got none); the reviewer-subagent fallback covers it.
7. "Would book / Not for me" taps for weight tuning: queued, not built (`data/labels.jsonl`).

## Gotchas

- Windows: `write_text` emits CRLF in a mostly-LF repo; check `git diff --stat` for whole-file changes.
  Backslashes in Bash heredocs get mangled; write scripts with the editor. Check pytest's exit code, not
  its last line.
- An offline scan (`python -m radar.main scan --offline --today 2026-10-08`) writes `data/` and `hits/`
  into the current folder: run it in a scratch copy with `config/` and `tests/fixtures/offline/`.
- The app sometimes says the folder is not a git repository and gives a side session no worktree; it is
  one: `git worktree add .claude/worktrees/<name> -b <name>` from the main checkout. Parallel sessions
  collide only on `docs/notes/decisions.md`, `HANDOFF.md`, `SESSION-LOG.md` (append-only, union-merge
  and renumber the D-entry).
- Playwright MCP is one shared instance (close it when done); its workspace root is
  `C:\Users\Owner\OneDrive\Documents\`, so screenshots land in `Documents\.playwright-mcp\`; open local
  servers as `localhost`, not `127.0.0.1`.
- The panel's GitHub token lives in `localStorage` on `williamebong.github.io`, shared by every project
  page on that account.
- SerpApi responses are cached per scan day by city and dates; after changing a city's neighbourhoods,
  delete that day's cache. The scan drops `data/cache/` before uploading the site.
- Give William times in Calgary local time; the logs and GitHub use UTC.

## Known limits of publishing (accepted 2026-12-23)

- When an unpublished scan from an earlier day is recovered, that day's history is compared by row count. A better PC scan
  can lose to a weaker GitHub scan of the same day when both have the same number of rows.
- If all six publishing attempts fail on GitHub's runner, that fallback scan is lost with the runner.

## How to verify

```
.venv\Scripts\python -m pytest -q                                   # 229 tests; no network
python scripts\backtest.py                                          # the hindsight score now, offline
python scripts\tune_loop.py --surface                               # what the loop may change
gh run list -R WilliamEbong/spontaneous-travel-radar --limit 3       # scan ran? how long? failed?
python scripts\dashboard_fixtures.py <scratch>                       # four data states for the page
python -m http.server 8766 --directory <scratch>                     # then open localhost:8766
```
Then the live page: health (coverage ≥ 80%, no fetch errors, not blocked, scan under 30 h old), a
score panel on tap, the scoring table for today.

## Dates ahead

- Daily: 04:17 scan, 08:30 routine note (Calgary is UTC-6 all year). Mondays the note carries the week's summary.
- About 2026-11-22: 14 scan days; the self-tuning starts and the routes' ladders start rolling.
- About 2026-11-30: 22 scan days; the rolling ladders reach the train days and the loop can first keep a change.
- 2026-12-08: one-time month-one summary in the note; nothing stops. Live mode stays William's call (panel).
- Each December: add that year's holiday range to `ladder_exclude_ranges` in `config/scoring.yaml`.
