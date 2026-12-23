# Session log: radar PWA

- 2026-12-23 A manifest, icons and iOS tags already existed (commit 99174f2). Kept the manifest; added the service worker, offline states and new icons.
- 2026-12-23 context7 refused sign-in twice, so the manifest and service worker rules were read from MDN instead.
- 2026-12-23 Fonts copied from the @fontsource packages (OFL) already on this PC. Undo: restore the Google Fonts links in both pages and drop the `@font-face` lines.
- 2026-12-23 Moved the duplicated `getJSON` and `getText` out of `app.js` and `table.js` into `site/network.js`, which also registers the worker.
- 2026-12-23 `scan.yml`: one added step (cache stamp). An edit to the `paths:` line was dropped because `fix/flight-scan-unblock` changes that line.
- 2026-12-23 First offline check showed the table page's message cut off by the sideways scroller; it now sits in the hint line.
- 2026-12-23 Codex pass 1 on 03e9d84. Fixed: the automatic reload could discard unsaved Settings edits; a scan published within 30 minutes of the last open was missed on resume; a refresh skipped behind an open dialog never ran. Rejected: cache clean-up hitting a second copy of the radar under another path, because there is only one copy and other projects' caches are not touched.
- 2026-12-23 Codex pass 2 on 6bc047a. Fixed: one data file that keeps failing no longer makes the page reload every 15 seconds; a page resumed at 29 minutes no longer reloads while it is being read; a reply without a `Last-Modified` header counts as a connection. All refresh cases were run again in the browser after the fix.
- 2026-12-23 Orchestrator review, cycle 1: seven findings, all confirmed and fixed. Each one failed in the browser on e97a19b and passed on the new build. The scan's five JSON files are now saved and shown as one set; `sw.js` no longer handles JSON.
- 2026-12-23 The check for something newer compares the whole set instead of `Last-Modified`, so a new daily note also counts.
- 2026-12-23 Codex pass on e97a19b..60838ee: six findings, all fixed. A list holding an empty row counts as invalid; a new set needs two matching reads; the table clears the previous day while the next one loads and retries a failed day; an HTML page sent in place of a CSV or note is ignored; losing the connection changes the headline and the health sheet as well as the date.
- 2026-12-23 Review cycle 2: a saved CSV is now replaced as soon as a live one loads; the download link starts hidden; a set is accepted only when `scan_date`, `candidates`, the hits index and the history index agree and every row has the fields the page reads. Checked against all 87 complete sets published since 10 November: none rejected. The hits index from before and after pass 3 of the same scan cannot be told apart, so that case is left.
