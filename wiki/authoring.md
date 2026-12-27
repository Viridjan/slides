# Authoring workflow

## Editing a slide

1. Read the deck from disk right before editing: Codex may have changed it ([agents.md](agents.md)).
2. Edit the `<section class="slide">` directly. Reuse shared classes; pick the layout by the slide's teaching job (comparison, table, steps…) and avoid two adjacent slides with the same layout. Rules: `CLAUDE.md` ("Layout differentiation strategy", "Overflow prevention").
3. Inserting or removing a slide shifts every later `#slide-N`. Search other decks for links into the deck (`grep -rn '<deck>.html#slide-' decks/`) and fix the numbers.
4. Teach each topic once. Elsewhere, link to the canonical slide through the `Rimandi interni` footer, then run `normalize-cross-reference-footers.js`.
5. Do not hand-place source links: add the source to `scripts/add-official-source-links.js` and run it.
6. Rebuild the generated data ([generated-data.md](generated-data.md)) and run the checks.
7. Open the slide in the browser and check it for overflow before committing.

## Adding a deck

Create it in `decks/` with the correct code-based filename, add its card to the right index, add a three-item overview to `agenda-index.json`, add a `quality-index.js` entry, update the previous deck's `Prossimo` action, then rebuild the indexes. Checklist: `CLAUDE.md` ("Index maintenance").

## Slide rules that are easy to forget

- Slide 2 starts the lesson; no agenda or "Cosa vedremo" after the title.
- No `.tag` labels above headings, no `.tape` bars, no chips on title slides, no `.deck-tab`.
- Closing slide: one headline, one summary, one action. Shared geometry, no local overrides.
- Emoji only in icon slots, title illustrations, and `⚠️` / `💡` note labels.
- Examples use fictional domains such as `www.azienda.it`.

## Owner feedback

The owner reviews slides in feedback mode and pastes the **Copia** payload into the chat. Apply direct edits with `node scripts/apply-feedback-diff.js payload.txt` (unique matches only; the rest is reported), then handle the notes by hand.
