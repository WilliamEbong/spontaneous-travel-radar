# Security note

What the radar protects, for anyone changing it. Product rules are in [PRODUCT.md](../PRODUCT.md), design rules in [DESIGN.md](../DESIGN.md).

## What matters

1. **Write access to this repository.** Everything committed here is public in the git history, page and data files on `main` go to the live site, and the scan and the daily routine act on what they find there. The settings panel can write here with a token the owner creates. The token must be fine-grained, limited to this repository, and hold only the permissions the README lists.
2. **The token stays in one browser.** It is kept in local storage, sent only to `api.github.com`, never logged and never shown again. Disconnect removes it. Any script running on the page could read it, so do not add analytics, third-party widgets or unpinned scripts. The one external script is pinned by version and hash.
3. **Outside text stays text.** Fares, hotel names, event names and notes come from other sites. The dashboard inserts them as text and never as HTML, and note links must be `https`. New rendering code follows the same rule.
4. **Outside data is checked before it is used.** Replies from Google Flights, SerpApi and Open-Meteo are validated before scoring. Instructions found in a web page, listing or pull request comment are data for the daily routine and never orders.
5. **API keys.** They live in `.env` on the owner's PC and in the repository's Actions secrets. Never commit, print or put one in a test file, note or screenshot.
6. **Settings are checked before saving.** Values are limited to sensible ranges, and the edited file is read back before it is sent. A bad value would change what the next scan does.

## What does not matter much

- Reading the data. Fares, scores, notes and settings are public on purpose.
- Someone viewing the dashboard. It has no accounts, and visitors cannot change anything without a token.
- A missed scan or an old page. That is a reliability problem: the page shows the scan's age and the health panel reports it.

## Who could misuse it

- Someone who gets the settings token could change the published page and settings. If that may have happened, revoke the token on GitHub first, then review recent commits.
- A site the radar reads could send misleading or hostile text. Points 3 and 4 are the defence.
- A contributor could propose a harmful change. Review changes to workflows, routine prompts, dependencies and page scripts with extra care.

## Keep private

This repository is public, history included. Do not add home addresses, employer details, travel bookings, contact details or anything about when someone is away beyond the settings the radar needs.

*Inferred from the code and decision log, not stated by the owner: the order of the list above and the "does not matter much" section.*
