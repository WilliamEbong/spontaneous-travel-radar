# Handoff: radar PWA

Branch `claude/feat-pwa-1b0428`, based on `origin/main` 2c565ae. Not pushed.

- Worker: `sw.js`. Page side: `site/network.js`. Offline wording: `site/app.js`, `site/table.js`. Decision: D-92.
- `scripts/dashboard_fixtures.py` does not copy `sw.js`; copy it by hand next to `index.html` in a fixture folder before testing.
- `DESIGN.md` ("The web faces load from Google Fonts") and `PRODUCT.md` ("web fonts" as an external resource) are out of date. They were outside this piece.
- `scan.yml` line 22 (`on.push.paths`) now conflicts with `fix/flight-scan-unblock`: keep both additions, `"sw.js"` and `"data/latest.json"`.
- After the merge: check that the live `sw.js` contains `travel-radar-shell-` followed by 12 hex characters, not `dev`.
