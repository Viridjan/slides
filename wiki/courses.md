# Courses, series and codes

## Three indexes

| Index | Course | Notes |
| --- | --- | --- |
| `00-indice.html` | Educazione digitale | Main index; `index.html` redirects here. Searchable, with quiz groups and exercise buttons |
| `00-indice-ch.html` | Chimica e cosmetologia | Own search box over the same `search-index.js` |
| `00-indice-gd.html` | Game Design | Arcade style, no search |

Each deck's `↩ Indice` button returns to its own index with `?from=<deck>.html`, so the index reopens the right accordion and scrolls to the card.

## Codes and filenames

The index card code is the source of truth: `SU03.14` means `decks/su03-14-vba.html`. Two letters name the area (initials of its words), then a flat number (`hs01`) or a block and a number (`rw02-01`). The full prefix table and the current inventory are in `CLAUDE.md` ("Series and naming", "Current published inventory").

| Area | Prefix | Decks |
| --- | --- | --- |
| Hardware e Software | `hs` | 6 |
| Reti e Web | `rw` | 17 (RW01 6, RW02 6, RW03 5) |
| Contenuti digitali | `cd` | 5 |
| Sicurezza Digitale | `sd` | 6 |
| Smartphones | `sm` | 11 |
| Suite Ufficio | `su` | 27 (SU01 4, SU02 5, SU03 17, SU04 1) |
| Intelligenza Artificiale | `ia` | 5 |
| Project Management | `pm` | 4 |
| Programmare | `pr` | 25 (PR01 theory 7, Scratch 2, Micro:bit 2, tools 5, HTML/CSS 4, Python 4) |
| Modellazione e stampa 3D | `ms` | 4 |
| Game Design | `gd` | 8 |
| Chimica e cosmetologia | `ch` | 13 (CH01 3, CH02 5, CH03 1, CH04 4); formulas use local KaTeX |

## Chains

Every deck ends with one `Prossimo →` action to the next deck of its chain; the last deck of a chain goes back to its index. When a deck is added, the previous deck's closing action is updated.

## Planned change

A one-deck-per-chapter restructure is planned in `TODO.md` (section "Ristrutturazione"): each index sub-series would become one deck, with redirects from the old filenames. Nothing is merged yet; see [decisions.md](decisions.md).
