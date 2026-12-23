# Session log: radar PWA

- 2026-12-23 A manifest, icons and iOS tags already existed (commit 99174f2). Kept the manifest; added the service worker, offline states and new icons.
- 2026-12-23 context7 refused sign-in twice, so the manifest and service worker rules were read from MDN instead.
- 2026-12-23 Fonts copied from the @fontsource packages (OFL) already on this PC. Undo: restore the Google Fonts links in both pages and drop the `@font-face` lines.
- 2026-12-23 Moved the duplicated `getJSON` and `getText` out of `app.js` and `table.js` into `site/network.js`, which also registers the worker.
- 2026-12-23 `scan.yml`: one added step (cache stamp). An edit to the `paths:` line was dropped because `fix/flight-scan-unblock` changes that line.
- 2026-12-23 First offline check showed the table page's message cut off by the sideways scroller; it now sits in the hint line.
- 2026-12-23 Codex pass 1 on 03e9d84. Fixed: the automatic reload could discard unsaved Settings edits; a scan published within 30 minutes of the last open was missed on resume; a refresh skipped behind an open dialog never ran. Rejected: cache clean-up hitting a second copy of the radar under another path, because there is only one copy and other projects' caches are not touched.
