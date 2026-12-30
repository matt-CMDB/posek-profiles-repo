# Posek profiles

A set of questions for describing how a posek reasons, and what came of asking them of ten poskim of the late nineteenth and twentieth centuries.

| Posek | Work |
|---|---|
| R. David Zvi Hoffmann (1843–1921) | Melamed LeHo'il |
| R. Chaim Ozer Grodzenski (1863–1940) | Achiezer |
| R. Ben-Zion Meir Hai Uziel (1880–1953) | Mishpetei Uziel |
| R. Yechiel Yaakov Weinberg (1884–1966) | Seridei Esh |
| R. Moshe Feinstein (1895–1986) | Igrot Moshe |
| R. Shalom Messas (1909–2003) | Tevuot Shemesh |
| R. Shlomo Zalman Auerbach (1910–1995) | Minchat Shlomo |
| R. Eliezer Waldenberg (1915–2006) | Tzitz Eliezer |
| R. Ovadia Yosef (1920–2013) | Yabia Omer |
| R. Moshe Shternbuch (b. 1926) | Teshuvot VeHanhagot |

The report is one self-contained page, `How-ten-poskim-reason.html`. Everything it shows is built from the files in this repository.

## What was done

1. **Questions.** Twelve were written before any responsum was opened, revised after a pilot in which three readers scored the same teshuvot, and tested after the full run. There are now sixteen. Ten are used to compare the poskim: what the ruling rests on, how many opinions he collects, whether precedent or his own reasoning comes first, new readings of his own and the weight he gives them, open disagreement, stacking of grounds, trying to satisfy several opinions, certainty of tone, and leniency. The wording is in `rubric/`.
2. **Sample.** For each book, simanim were drawn at random from the full list. Those with no practical ruling, or written by someone else, were set aside and counted. Twenty-three to twenty-five teshuvot per posek were read whole and scored 0 to 4 on each question, with a quotation for nearly every score: 240 teshuvot in all.
3. **Practice against the books.** A sixteenth question asks how far he goes to justify a practice that observant people commonly keep when it seems to run against the sources. Its cases were found by going down a shuffled list of every siman that mentions a practice, and each was scored 0 to 5 by two readers who did not see each other's score: 110 cases.
4. **In their own words.** For each posek, every author's introduction available was read, and the book was searched for statements of method ("my way is", "leave Israel be", "permission to disagree" and the like). Each hit was opened and read in context. Statements that limit or cut against his others are flagged.
5. **Checks.** Forty teshuvot were scored a second time, blind. Eighteen were scored again in the second round to see that the two rounds agree. Ninety-four quotations were checked against the text (93 exact, one with a letter wrong, since corrected).

## What to keep in mind

- **Every reader was Claude**, an AI model, working from written instructions (`BRIEF-*.md`). Agreement between readers shows that the questions are clear. It does not show that a talmid ḥakham would score the same way. The readers knew whose teshuvah they were reading.
- **The samples are small.** A gap of one point out of ten between two poskim usually means nothing. Some questions rest on a handful of cases; the page says where.
- **The books are not the whole man.** Only the works listed were read, in digital editions. The edition of Mishpetei Uziel used has no Even HaEzer volume. Half of Achiezer is study with no ruling.
- **"Not found" means not found** by these searches in these books.

## Files

| Path | Contents |
|---|---|
| `How-ten-poskim-reason.html` | The report. |
| `rubric/` | The questions: `v0-armchair.md` (before reading), `v1.md`, `v2.md` (wording in force for questions 1–15), `v3.md` (which questions held up; how to score another posek), `q16.md` and `q16-v2.md` (practice against the books). |
| `BRIEF-*.md` | The instructions the readers worked from. The technical steps for opening the texts are left out. |
| `evidence/codes/` | Scores with quotations. Files 01–12 and 15: first seven poskim. 16–21 and 23: the three added later (in 16–21 the teshuvot of the first seven are unmarked repeats, used only to compare the two rounds). 13, 14 and 22: blind second readings. |
| `evidence/q16/` | The practice cases: `cases.json`, and two scores for each (`A1`, `A2`, `B1`, `B2`, `lateA`, `C`; `n1`–`n3` are first scores for the three added poskim). `round1/` is an earlier round on a coarser scale, kept for the record. |
| `evidence/dossier/` | Statements of method, one file per posek. |
| `evidence/targeted/` | Statements and practice on particular questions, found by search. |
| `evidence/counts/` | Machine counts of the authorities named in a sample of teshuvot, and of certain phrases in each book. |
| `evidence/pilot/`, `evidence/audit2.json` | The three-reader pilot; the second quotation audit. |
| `assignments/` | Which reader was given which teshuvot. |
| `results.json` | Scores, ranges, agreement, correlations and spread, as computed by `scripts/analyze.py`. |
| `scripts/` | `analyze.py` (statistics), `build_page.py` with `page_text.py` and `page.template.html` (the page), and the sampling and checking helpers. |

To rebuild: `python scripts/analyze.py`, then `python scripts/build_page.py` (Python 3 with numpy and scipy).

## Sources and quotations

The teshuvot were read in digital editions. This repository does not hold the texts. It holds short quotations, a few words to a few lines each, given as evidence for a score or a statement, with the volume and siman so that anyone with the book can check them.

Translations of the quotations were made by the readers and have not been edited.
