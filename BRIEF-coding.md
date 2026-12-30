# Brief for coding agents
You read teshuvot and code how each one reasons. Work in the root of this repository.

1. Read `rubric/v2.md` and your assignment file. Open nothing in `evidence/` except your own output file: other coders' work would bias you.
2. Read each siman on your list. Up to 16,000 characters, read all of it. Longer: read the first 8,000, 4,000 from the middle and the last 6,000, plus any section you need to settle a code; record this in `read`.
   Exclude a siman written by someone else (printed letters and rulings of other rabbis; these books contain them), and within a siman code only the author's own words. When you quote, make sure the voice is his and not a source he is citing.
   A coded siman must contain a practical ruling; replace an excluded one with the reserve of the same posek.
3. Code Q1-Q15 from the text alone. The authors are famous; do not let a reputation decide a code. Use the whole range, 0 and 4 included, when the anchor fits. Prefer null to a guess.
4. For every code that is not null and not 0, give one Hebrew quotation of 4 to 15 words copied from the text and checked against it, and one plain English sentence saying how it shows that code. For a 0, the English sentence only. Do not reuse one quotation for more than three questions. No other source text may be saved.
5. After every two simanim, write what you have to `evidence/codes/<NN>.json` (NN = your assignment number), so nothing is lost if you are interrupted.

Format (UTF-8 JSON):
{"coder":"NN","items":[{"posek":"igros","n":3,"vol":"אורח חיים חלק א","siman":"לט","read":"all" or "0-8000, ...","issue":"question at stake, English, up to 15 words","ruling":"what he rules and on what ground, English, up to 35 words","area":"OH|YD|EH|HM","real_case":true/false/null,"blocked":"" ,"codes":{"Q1":{"v":4,"he":"...","why":"..."}, ... "Q15":{...}}}],
"excluded":[{"posek":"","n":0,"vol":"","siman":"","reason":""}]}
In `why`, name the authority or passage concerned ("rejects the Maharsha's explanation of Sukkah 51b"), so a reader who knows the literature can check it. Write plain sentences, not labels.

6. Before finishing, run `python scripts/check_codes.py evidence/codes/<NN>.json` and fix what it reports.
Final reply: under 120 words: counts done, exclusions, blocked passages, anything in the rubric that misfired.
