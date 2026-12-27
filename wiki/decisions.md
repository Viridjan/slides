# Decisions

Newest first. `(user)` marks decisions made by the owner.

- **2026-12-27 (user): no intellectual-property comment in the files.** The comment, its check script and its CI workflow were removed; do not add them back. The author name shown on the slides and indexes stays.
- **2026-12-26 (user): wiki lives in `wiki/` in this repo.**
- **2026-12-26 (user): IA01 stays one deck.** An old note asked to split `ia01-concetti-generali.html` from "Come uscire dalla bolla" onward; with the one-deck-per-chapter plan it is not split.
- **2026-12-26 (user): the course provider is called EffeDi** (not FAD). The Informatica decks will follow the EffeDi Word document, section by section; work waits until the document is in the repo.
- **2026-12-25 (user): reset all review tags.** All 180 tags were removed so the library is revalidated from zero.
- **2026-12-25 (user): plan one deck per chapter.** Each index sub-series becomes one deck with redirects from old filenames; pilot proposed on RW01. Plan in `TODO.md`.
- **2026-12-25 (user): warning-signal slides go in RW01.05**, the critical-browsing deck (survivorship bias, the helmet paradox, accuracy vs precision).
- **2026-12-25 (user): email deck teaches contact groups/lists** for writing to many people, not a mail-merge tool.
- **Never an HTTP server for decks:** the browser is HTTPS-Only and breaks on `http://localhost`.
- **reveal.js rejected:** the custom `deck.js` engine stays, because it works through `file://` without a server.
- **Difficulty stars removed** from the index; cards show order and subject, not a synthetic difficulty.
