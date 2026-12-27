# Scripts and generated data

All scripts are plain Node with no dependencies: `node scripts/<name>.js`. Generated files are never edited by hand.

## Generators

| Script | Writes | Run after |
| --- | --- | --- |
| `build-search-index.js` | `search-index.js` (index search; links to the first matching `#slide-N`) | any deck text or card change |
| `build-slide-topic-inventory.js` | `inventario-argomenti-slide.csv` | visible text, headings, codes or filenames change |
| `build-completeness.js` | `completeness-index.js` (content density 0–10) | deck text change |
| `build-exercise-index.js` | `exercise-index.js` (index `Esercizi` buttons) | exercise slides or boxes change |
| `build-area-quiz-banks.js` | `quiz-area-banks.js` (50 questions per area) | a deck is added, renamed or substantially changed |
| `build-agenda-index.js` | `agenda-index.js` from `agenda-index.json` | an overview changes |

Usual sequence after content work:

```bash
node scripts/add-official-source-links.js
node scripts/normalize-cross-reference-footers.js
node scripts/build-completeness.js
node scripts/build-search-index.js
node scripts/build-slide-topic-inventory.js
node scripts/build-exercise-index.js
node scripts/build-area-quiz-banks.js
```

## Normalisers (rewrite decks)

| Script | Does |
| --- | --- |
| `add-official-source-links.js` | Places official-source links from its `SOURCES`, `WIKI` and `FUNCTION_SOURCES` maps, once per deck, and lists them on the closing slide |
| `normalize-cross-reference-footers.js` | Moves bare `deck.html#slide-N` references into the `Rimandi interni` footer |
| `normalize-closing-slides.js` | Rebuilds every closing slide to the shared structure |
| `add-deck-author.js` | Adds the author line to the first and last slide of each deck |
| `apply-feedback-diff.js` | Applies feedback-mode text edits |

## Checks

| Script | Checks | Where it runs |
| --- | --- | --- |
| `check-shared-styles.js` | `course-*` palette, shared theme, no inline overrides of shared properties | pre-commit hook |
| `manage-slide-review-tags.js check` | Reviewed slides unchanged since review | pre-commit hook |

The hook lives in `scripts/hooks/pre-commit`; install it once per clone with `cp scripts/hooks/pre-commit .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit`.
