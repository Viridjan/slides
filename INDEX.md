<!-- Proprietà intellettuale di Francesco Antonio Binetti -->
# Repo index

Map of every top-level path. Read it before searching the repo. Update it when you add, move or delete a top-level file or folder. Rules for editing live in `CLAUDE.md`. For relations between files, see the knowledge graph in `graphify-out/` (`GRAPH_REPORT.md`, `graph.html`), refreshed with `/graphify` when the structure changes.

## Top-level paths

| Path | What it is |
| --- | --- |
| `00-indice.html` | Main course index: one card per deck, search, quizzes, exercise buttons |
| `00-indice-gd.html` | Game Design index (arcade style) |
| `00-indice-ch.html` | Chimica e cosmetologia index |
| `index.html` | Redirects to `00-indice.html` |
| `decks/` | Every published deck, `esercizi-*.html` exercise decks, `quiz-area.html` and legacy `quiz-*.html` |
| `deck.js` | Shared slide engine: scaling, navigation, `#slide-N`, reader mode, feedback mode |
| `theme-corsi.css` | Shared theme: palettes per `course-*`, typography, shared components |
| `search-index.js` | Generated: index search data (`scripts/build-search-index.js`) |
| `exercise-index.js` | Generated: index exercise buttons (`scripts/build-exercise-index.js`) |
| `completeness-index.js` | Generated: content density per deck (`scripts/build-completeness.js`) |
| `agenda-index.json` / `agenda-index.js` | Chapter overviews shown as card tooltips; the `.js` is generated (`scripts/build-agenda-index.js`) |
| `quality-index.js` | Manual editorial quality scores per card |
| `quiz-area-banks.js` | Generated: 50-question bank per area (`scripts/build-area-quiz-banks.js`) |
| `quiz-reporting.js` / `quiz-reporting-config.js` | Sends quiz results to the reporting sheet |
| `google-apps-script/` | Apps Script that receives quiz results (`quiz-reporting/`) |
| `strumenti-docente.html` | Private teacher tools: which deck was taught to which class, lesson diary and hours |
| `inventario-argomenti-slide.csv` | Generated topic inventory for duplicate review (`scripts/build-slide-topic-inventory.js`); never edit by hand |
| `inventario-supermercato.csv` | Sample dataset used in spreadsheet lessons |
| `mappa-concettuale.mmd` | Mermaid concept map of the course |
| `scripts/` | All build, check and normalisation tools; `scripts/hooks/pre-commit` |
| `assets/` | `esercizi/` question sheets (.docx), `legacy-slides/` curated screenshots, `vendor/` (KaTeX), `programmi/` course programmes |
| `corsi/` | Original PPTX/PDF source material; do not edit unless asked |
| `proposte-merge-programma/` | Implemented merge proposals (history) |
| `TODO.md` | Open work, grouped by topic |
| `README.md` | Short repo description |
| `CLAUDE.md` / `AGENTS.md` | Rules for Claude Code and Codex (same content) |
| `PROMPT-REVISIONE-CONTENUTI-SLIDE.md` | Prompt for slide content review |
| `PERCORSO-DIDATTICO-SU03.txt` | Planned learning path of the SU03 spreadsheet block |
| `REPORT-GRAPHIFY.md` / `REPORT-LEZIONE-CONTENUTI-DIGITALI.md` | Past reports |
| `graphify-out/` | Knowledge graph of the repo |
| `.claude/` | Project skills: slide skills and `qwen-loop` (Qwen drafts, Claude verifies) |
| `.agents/`, `.codex-plugins/` | Codex plugins |
| `.github/` | CI workflow `verify-ip-notice.yml` |
| `.gitignore` | Ignored paths |

## To change X, edit Y

| To change | Edit | Then run |
| --- | --- | --- |
| Slide content | `decks/<deck>.html` | `build-search-index.js`, `build-slide-topic-inventory.js`, `build-completeness.js` |
| A deck's card, order or code | `00-indice.html` (or `-gd`, `-ch`), `quality-index.js` | `build-search-index.js` |
| Colours, fonts, shared components | `theme-corsi.css` | `check-shared-styles.js` |
| Navigation, reader or feedback mode | `deck.js` | open a deck with `xdg-open` |
| Official source links | `SOURCES`/`WIKI`/`FUNCTION_SOURCES` in `scripts/add-official-source-links.js` | that script, then the index builds |
| Cross-reference footers | the slide, then | `normalize-cross-reference-footers.js` |
| Closing slides | the slide | `normalize-closing-slides.js` |
| Standalone exercises | `decks/esercizi-<area>.html` | `build-exercise-index.js` |
| Quiz questions | the decks (banks derive from them) | `build-area-quiz-banks.js` |
| Card overview tooltips | `agenda-index.json` | `build-agenda-index.js` |
| Slide validation | owner reviews, then | `manage-slide-review-tags.js tag <deck>.html#slide-N` |
| IP notice | never remove it | `manage-ip-notice.js check` before committing |
