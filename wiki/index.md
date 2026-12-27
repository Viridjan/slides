# Wiki: slides repo

How the Educazione digitale slide library works, explained for people and agents. `CLAUDE.md` holds the binding editing rules; `INDEX.md` maps every top-level path. These pages explain the why and the workflows that tie them together, and link to the rule sections instead of copying them.

## Pages

| Page | What it covers |
| --- | --- |
| [overview.md](overview.md) | What the repo is, who uses it, how it is published, branches |
| [courses.md](courses.md) | Areas, series, codes, the three indexes and how decks chain |
| [engine.md](engine.md) | `deck.js` and `theme-corsi.css`: stage, navigation, reader mode, feedback mode |
| [authoring.md](authoring.md) | From an idea to a published slide: the edit, rebuild and check cycle |
| [generated-data.md](generated-data.md) | Every script and generated file, and when to run it |
| [quizzes-exercises.md](quizzes-exercises.md) | Area quizzes, result reporting, exercise decks, question sheets |
| [review-quality.md](review-quality.md) | Review tags, topic inventory, duplicates, density and quality scores |
| [teacher-tools.md](teacher-tools.md) | `strumenti-docente.html`: lesson register, diary and hours |
| [agents.md](agents.md) | Claude Code, Codex and Qwen working in the repo; hooks |
| [decisions.md](decisions.md) | Dated decisions and their reasons |
| [log.md](log.md) | Changes to this wiki |

## Upkeep

- When a session changes something a page describes, update that page in the same commit (`/sync` does it at the end of a session).
- Correct or delete wrong claims; do not append contradictions.
- Mark decisions the owner made with `(user)` and a date in [decisions.md](decisions.md).
- Add every new page to the table above and record it in [log.md](log.md).
