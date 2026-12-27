# Review, duplicates and quality

## Review tags

- A slide the owner has checked gets `data-content-review-hash` and `data-content-review-date` on its `<section>`, set only by `node scripts/manage-slide-review-tags.js tag <deck>.html#slide-N`.
- The hash covers teaching text and link/image targets, not page numbers or generated footers. If the slide changes, `check` reports it as `SCADUTA` and the pre-commit hook blocks the commit until it is reviewed again.
- Title and closing slides never get tags.
- On 25 December 2026 all 180 tags were removed so the whole library is revalidated from zero ([decisions.md](decisions.md)).

## Topic inventory and duplicates

`inventario-argomenti-slide.csv` lists the topics of every slide at three levels: exact wording, linguistic variant, and macro-category. Same macro-category does not mean duplicate. When two decks really teach the same thing, the full treatment stays in one deck and the other links to it. The rules are in `CLAUDE.md` ("Topic inventory and duplicate handling"). The per-area review progress is tracked in `TODO.md`.

## Index score badge

Each card shows one `N/10` score, the mean of two values:

- **Density** (`completeness-index.js`, generated): average words per inner slide, `min(10, words/25)` per slide, rounded once at the end. It measures amount of content, not quality.
- **Quality** (`quality-index.js`, manual): five fields of 0–2 each: `coverage`, `clarity`, `examples`, `correctness`, `freshness`. Update it whenever a deck or card is edited.

Quiz cards have no density, so their score equals their quality.

## Knowledge graph

`REPORT-GRAPHIFY.md` summarises a graphify knowledge graph of the decks (concepts and links between decks); the data is in the ignored `graphify-out/`. Last refreshed in July 2026, before the Chimica e cosmetologia series; run `/graphify` to rebuild it.
