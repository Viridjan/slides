# Quizzes and exercises

## Area quizzes

- One quiz per teaching area (`RW01`, `RW02`, `HS01`…), all served by `decks/quiz-area.html?area=XX00`.
- `quiz-area-banks.js` holds 50 questions per area, derived from the decks by `scripts/build-area-quiz-banks.js`. Rebuild it after a deck changes substantially.
- Each attempt draws 20 questions without repetition. The draw is kept in `sessionStorage`, so a refresh keeps the same test; a new browser session draws again. There is deliberately no "new questions" button.
- Learners enter `Nome`, `Cognome` and `Corso`.
- In the index, quizzes are grouped by macroarea in collapsed accordions.
- The older `quiz-*.html` files are legacy and not linked.

## Result reporting

`quiz-reporting.js` sends each attempt to a Google Apps Script web app (`google-apps-script/quiz-reporting/Code.gs`), whose URL is in `quiz-reporting-config.js`. The script writes to a private Google Sheet (`Risultati`, plus an `Ultime 48 ore` view). The sheet holds personal data: it stays private to the teaching staff. Setup steps are in `google-apps-script/quiz-reporting/README.md`.

## Exercise decks

- Standalone exercise slides live in `decks/esercizi-<area>.html`, not in lesson decks. Each carries `data-source="<origin deck>.html"`, which wires it to the origin card's `Esercizi` button.
- Exercise boxes inside a teaching slide stay in their deck.
- Exercise decks intentionally have a plain intro slide and no closing slide.
- Title format: `Esercizio N: <obiettivo>`, ending with a `Consegna` note. Rebuild `exercise-index.js` after changes.

## Printable question sheets

`assets/esercizi/` holds Word question sheets for classes, for example `ch01-01-02-domande-esercizi.docx` (CH01.01–CH01.02, exercises and answer key).
