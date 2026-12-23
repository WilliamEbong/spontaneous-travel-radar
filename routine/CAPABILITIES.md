# Claude routine capabilities (probed 2026-11-09)

Routines are created through the `RemoteTrigger` API (environment `Default`). Since v2 `radar-daily` also
runs pass 3 (research of what is on, a Sonnet subagent for Airbnb, `python -m radar.main finalize`) on at most
three candidates a day; the collector's pass 2 uses SerpApi (Google Hotels and vacation rentals) with a
self-cap of 200 lookups a month (free tier 250). Web search and fetch inside the routine were not probed; the
prompt tells it to finalize with no finds and say so in the note if they fail. Month one runs on
`claude-opus-5-5` (D-28), then `claude-opus-5-6` (D-90): `radar-daily` and the weekly digest. The hit routine is on Sonnet, 5.6 since D-90 (it
only runs after go-live). Each routine is limited to the Gmail connector. `radar-daily` and the
GitHub probe carry a one-line prompt that reads their instructions from `routine/PROMPT-*.md` in the
repo, so editing the file is enough (D-35).

## GitHub probe, 2026-11-09 14:38 UTC (before the Claude GitHub App was installed)

Routine `radar-probe-github` (`trig_01NCvvPT6cUDiLLFkr7HN6tv`, Sonnet, no connectors), session
https://claude.ai/code/session_01Gg7wycMRsTfLmpuTs6pkfv. Prompt: `routine/PROMPT-probe-github.md`.

| Check | Result |
|---|---|
| Sandbox | Python 3.11.18 (the package now allows 3.11, D-34); `gh` installed; `GH_TOKEN`/`GITHUB_TOKEN` set; `api.github.com` reachable. |
| GitHub tools | `mcp__github__*` present: `create_pull_request`, `pull_request_read`, `merge_pull_request`, `update_pull_request`, `list_pull_requests` and more. |
| `gh pr ...` | Never works here: "GitHub GraphQL is not available from Claude Code sessions; use the REST API". `gh api` (REST) is the CLI route. |
| (a) push to `main` | **No**, 403: "Claude doesn't have GitHub access to WilliamEbong/spontaneous-travel-radar". |
| (b) branch push and PR | **No**: the branch push got the same 403, and `create_pull_request` returned 403 "Resource not accessible by integration". |
| (c) read PR comments | Not tested (no PR could be opened). Unauthenticated REST reads return 200, so reading comments on a public PR works without the App. |
| Tests | Failed only because `requires-python` was `>=3.12`. Fixed (D-34); 58 pass on 3.11. |

All the failures trace back to the missing Claude GitHub App.

## GitHub probe re-run, 2026-11-09 15:43 UTC (after the App install and Codex review were enabled)

Same routine, session https://claude.ai/code/session_01Gg7wyfFw3xwuy2BJwjMnW8.

| Check | Result |
|---|---|
| (a) push to `main` | **Auth passes.** `git push --dry-run origin main` no longer returns 403; it was rejected only as non-fast-forward (the run's detached checkout was behind). The daily prompt pulls and rebases before every push, and emails the note if a push still fails. |
| (b) branch push and PR | **Yes.** `radar/probe-202611091543` pushed; `create_pull_request` opened PR #1 (author `WilliamEbong`). |
| (c) read PR comments | **Yes.** Unauthenticated REST (`/pulls/1/reviews`, `/pulls/1/comments`, `/issues/1/comments`) and `pull_request_read get_reviews` all return 200. |
| Codex review | **None arrived.** No review, comment or reaction in the 8 minutes before the probe closed the PR, and none since (checked 16:00 UTC). The daily prompt therefore falls back to a fresh-context reviewer subagent whenever a PR has no review (D-37). |
| Close PR | **Yes**, `update_pull_request state: closed`. |
| Delete remote branch | **No.** The git proxy refuses branch deletes and there is no tool for it, so merged `radar/iter-*` branches will stay unless the repo setting "Automatically delete head branches" is turned on. The probe branch was deleted from this PC. |
| Python | `python` is 3.11 but bare `pip` installs into 3.13. The prompt now uses `python -m pip` and `python -m pytest`. 58 tests pass. |

## Probe run

Routine `radar-probe` (one-off, Haiku 5.5, Gmail connector only) ran 2026-11-09 07:47 UTC,
session https://claude.ai/code/session_01Gg7wydvKoz6mxEbeNU18b5.

| Capability | Result |
|---|---|
| Read the repo | **Yes.** The public repo clones fine; README read, `data/latest.json` not there yet (first scan running). |
| Commit / push | **No.** Push to `main` and to a `claude/` branch both returned 403: "Claude doesn't have GitHub access to WilliamEbong/spontaneous-travel-radar". Fix: install the Claude GitHub App on this repo (https://github.com/apps/claude/installations/select_target). |
| Email via Gmail | **Yes.** `mcp__Gmail__send_message` sent the test email to your Gmail (message id 1a1bf476f1da75f3). |

Consequences:
- The weekly digest checks `git push --dry-run` first: if pushing works it commits
  `data/digests/<date>.md` (shown on the dashboard), otherwise it emails the digest. Until the GitHub
  App is installed, digests arrive by email only.
- The hit routine emails its judgment; it appends "Claude's take" to the brief only when it can push.
- The probe is a one-shot routine and has ended; delete it at https://claude.ai/code/routines if you
  like (the API cannot delete).

## Webhook trigger (for the hit routine)

- Shape that passes validation up to the GitHub check:
  `{"routine_trigger_id": "<id>", "hook_type": "app", "source": "github",
  "scope_id": "WilliamEbong/spontaneous-travel-radar", "events": ["push"], "filter": {...}}`
- **Blocked:** "The Claude GitHub App is not installed on williamebong/spontaneous-travel-radar.
  Install it at https://github.com/apps/claude/installations/select_target so GitHub can deliver
  webhook events." Installing an app on your account is yours to do, so the webhook was not created.
- The hit routine (`radar-hit`) exists, **disabled**, with no schedule. It cannot fire.
- Path filtering (`hits/*.json` only, excluding `hits/dry-run/`, `hits/index.json`, `.md`, `data/**`)
  was not confirmed: `filter.added_paths` is rejected, and `filter.paths` was not checked because the
  app check fails first. Since every daily scan pushes to `main`, a push trigger without a path
  filter would fire the routine every day. Do not enable it that way.

## What to do at go-live

1. Install the Claude GitHub App on this repo (link above).
2. Retry `create_webhook_trigger` with the shape above and a path filter. If the API cannot filter
   on paths, keep the hit routine disabled and run it by hand from claude.ai when the dashboard shows
   a live hit: one run per hit, no polling.

## Scan starter (D-83, 2026-11-12)

Routine `radar-scan-kick` (`trig_01UQCVfkznWADLkwMBqe77hs`, Haiku 5.5, cron `17 10 * * *`, Bash only, Gmail
connector attached but unused). Its prompt is inline, not a repo file: four git commands that write the UTC
time to `data/scan-request.txt`, commit `chore: scan request <date>` and push to `main`. The push starts
`.github/workflows/scan-kick.yml`, which dispatches `scan.yml` with `skip_if_done=true` using the workflow
`GITHUB_TOKEN` (`actions: write`). A dispatch made with that token does start a run; this was confirmed in the
test fire of 2026-11-12 19:23 UTC.

Sandbox facts learned in its first week (2026-11-19):
- The repo is often checked out with a detached HEAD and a local `main` left at an old commit. Commit on HEAD and
  push `HEAD:main`; `git push origin main` is rejected as non-fast-forward on those days (11-15, 11-16, 11-19).
- A standalone `sleep N` is blocked by the harness. Waits must sit inside one command, as an `until` loop.
- A routine run reports "succeeded" when its session ended normally, even if the push failed. Judge a morning by
  the `chore: scan request <date>` commit and the `scan-kick` workflow run, not by the routine status.
- The push credential service can return HTTP 503 for some seconds (11-13).
