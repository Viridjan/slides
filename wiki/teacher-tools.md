# Teacher tools

`strumenti-docente.html` is a private page for the teacher. It is not linked from the public index and asks for an access check when opened.

## Lesson register

For each class, the teacher ticks which decks were taught. Classes and ticks are stored in the browser's `localStorage` (key `docente-registro-lezioni-v2`).

## Lesson diary and hours

Added 25 December 2026. Each entry records class, date, start time, end time and what was done; the page computes the minutes and shows the total hours. Entries live in the same stored state (`state.__diario`).

## Keeping the data

`localStorage` is lost when the browser cache is cleared, so the page offers:

- **Esporta registro (.json):** the full register and diary, to keep or move to another PC.
- **Importa registro (.json):** loads a file back; diary entries are merged by id instead of replaced.
- **Esporta diario e ore (.csv):** the diary as a `;`-separated CSV for spreadsheets.
- **Reset registro:** clears everything.

## Planned

`TODO.md` plans to extend the diary so each lesson records which decks, slides and quizzes were used per course.
