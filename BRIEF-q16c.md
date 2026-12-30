# Brief: finding and scoring practice-against-the-books cases for the three added poskim
Work in the root of this repository. Read `rubric/q16.md` (when the question applies; direction) and `rubric/q16-v2.md` (the 0-5 scale in force, with its two tests). Open nothing in `evidence/` except your own output file.

**Your lists.** One ordered list of simanim per posek. Books: auerbach מנחת שלמה, uziel משפטי עוזיאל, grodzenski אחיעזר.

**Screen in order.** For each posek go down the list from the top and take the FIRST FOUR simanim that meet both conditions in `q16.md`. Do not skip ahead to a more interesting one. To screen, open the siman and look at the opening and at the text around each mention of a practice.
Doubtful at the screen: read it. He must deal with the conflict in his own voice, at more than a sentence. The grodzenski list is short (six simanim): go through all of it, and if it yields fewer than four, say so.

**Read and score** each accepted siman (all of it up to 16,000 characters; longer: the opening, the whole section on the practice, the end). If a siman has several such practices, take the one that gets the most text.
- `v` 0-5 on the scale in `q16-v2.md`; record your answer to its first test in `same_without` (true | false | null for scores 0-2). The authors are famous: do not let reputation decide.
- `he`: 4-20 consecutive words in HIS OWN voice that show the score, checked against the text.
- `why`: one or two plain English sentences naming the authorities: which text is against the practice and what he does with it.
- `practice` (English, up to 15 words), `against` (up to 10 words), `dir`: lenient | strict | other.

Save after every posek to `evidence/q16/n<N>.json` (UTF-8):
{"reader":"n<N>","items":[{"posek":"uziel","vol":"","siman":"","read":"all","practice":"","against":"","dir":"","v":0,"same_without":null,"he":"","why":""}],"screened_out":[{"posek":"","vol":"","siman":"","reason":"up to 10 words"}]}
Quotations only.
Final reply, under 100 words: scores per posek, how many simanim you screened per posek, anything that misfired.
