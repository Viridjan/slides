# Shared engine: deck.js and theme-corsi.css

Every deck links the same two files. A change to either one changes all decks at once, so check several decks after editing them.

## deck.js

- **Stage:** slides are authored at 1920×1080; the stage scales uniformly to the window. No reflow inside it.
- **Navigation:** arrow keys, touch swipe, and the `‹ ›` buttons at the bottom centre. Ctrl+wheel zooms; the wheel pans while zoomed. Clicking the slide does nothing, by design.
- **Deep links:** `deck.html#slide-N` (1-based) opens slide N. Search results, cross-references and chat links all rely on it.
- **Page numbers and home button:** filled automatically; the home link carries `?from=` back to the index.
- **Reference-aware centring:** measures the source and `Rimandi interni` footers and reserves their height, so content is centred in the space left.
- **Reader mode:** under about 820px width, the slides are re-rendered as a scrollable document so text stays readable on phones. A `📖 Leggi` / `🖼️ Slide` toggle switches back.
- **Feedback mode:** `F` or `?feedback` in the URL. Click to pin a note to an element; double-click a plain text element to edit it in place. Nothing is written to files: **Copia** exports notes and edits, and `scripts/apply-feedback-diff.js` applies the edits to the HTML. Details in `CLAUDE.md` ("Feedback mode").
- **RTF export:** index checkboxes collect decks into one `.rtf` through `?export`.

## theme-corsi.css

- **Palettes:** one per area, selected by the `course-*` class on `<body>`. Shared components take colours from semantic tokens (`--course-dark`, `--accent`…), never from a hard-coded palette.
- **Typography scale and shared components:** `.card`, `.split`, `.grid2/3/4`, `.note`, `.analogy`, `.illu`, `.agenda-item`, tables, code blocks, closing slide geometry. The full list and the rules for using them are in `CLAUDE.md` ("Reusable authoring styles").
- `scripts/check-shared-styles.js` rejects decks that override shared properties inline; the pre-commit hook runs it.
