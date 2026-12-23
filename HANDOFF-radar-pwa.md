# Handoff: radar PWA

Branch `claude/feat-pwa-1b0428`, based on `origin/main` 2c565ae. Not pushed.

- Worker: `sw.js`. Page side: `site/network.js`. Offline wording: `site/app.js`, `site/table.js`. Decision: D-92.
- `scripts/dashboard_fixtures.py` does not copy `sw.js`; copy it by hand next to `index.html` in a fixture folder before testing.
- `DESIGN.md` ("The web faces load from Google Fonts") and `PRODUCT.md` ("web fonts" as an external resource) are out of date. They were outside this piece.
- Merging with `fix/flight-scan-unblock` conflicts in two places. `scan.yml`: use the line below. `docs/notes/decisions.md`: keep both sides, D-90, D-91, then D-92.

```yaml
    paths: ["index.html", "table.html", "sw.js", "site/**", "data/digests/**", "data/latest.json"]   # the daily routine's note and the PC's scan (run-scan.ps1) show up the same morning
```
- After the merge: check that the live `sw.js` contains `travel-radar-shell-` followed by 12 hex characters, not `dev`.
