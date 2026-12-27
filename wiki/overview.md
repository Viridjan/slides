# Overview

A static library of Italian HTML slide decks for the **Educazione digitale** course, plus a separate **Chimica e cosmetologia** course and a **Game Design** series. Author and owner: Francesco Antonio Binetti. Learners are adults in vocational classes; every learner-facing word is Italian.

## Shape

- No build system, no framework, no package manager. Each deck is one self-contained `.html` file in `decks/` that links only `../theme-corsi.css` and `../deck.js`.
- Node scripts in `scripts/` normalise decks and generate the data files the indexes read ([generated-data.md](generated-data.md)).
- Original PPTX/PDF material lives in `corsi/` and is only edited on request.

## Publishing

- GitHub Pages serves `master` at https://viridjan.github.io/slides/. A push to `master` is what updates the online slides.
- Work happens on feature branches (currently `chimica-cosmetologia`), which are merged or pushed to `master` when the owner asks.
- Locally, decks are opened through `file://` in the browser. Never through an HTTP server: the browser is in HTTPS-Only mode and breaks on `http://localhost`. On the owner's PC, `xdg-open` sends `.html` to the Dux editor, so open decks with `brave-origin "file:///…/decks/<deck>.html#slide-N"`.

## Size (26 December 2026)

151 files in `decks/`: 119 cards in `00-indice.html`, 13 in `00-indice-ch.html`, the Game Design index, 9 exercise decks and the quiz pages. See [courses.md](courses.md).
