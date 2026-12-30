# Brief: common practice against the books (Q16)
Work in the root of this repository. Read `rubric/q16.md` first. Open nothing in `evidence/` except your own output file.

**Your lists.** Seven ordered lists of simanim (one per posek) are given to you. Books: melamed מלמד להועיל, seridei שרידי אש, igros אגרות משה, shalom_messas תבואות שמ"ש, ovadia יביע אומר, tzitz ציץ אליעזר, shternbuch תשובות והנהגות.

**Screen in order.** For each posek go down the list from the top and take the FIRST TWO simanim that meet both conditions in the rubric. Do not skip ahead to a more interesting one, and do not pass one over because the score is hard. To screen quickly, open the siman and look at 500 characters around each occurrence of מנהג, נהגו, נוהג, plus the first 1,200 characters.
Doubtful at the screen: read it. The conflict may be the subject of the siman or one real section of it, but he must actually deal with it in his own voice; a sentence in passing does not count. If a list runs out, stop there and say so.

**Read and score.** Read each accepted siman (all of it up to 16,000 characters; longer: the opening, the whole section on the practice, and the end). Then record it. If one siman has several such practices, take the one that gets the most text.
- `v` 0-4 from the rubric. The authors are famous: do not let reputation decide. Use the whole range.
- `he`: 4-20 consecutive words in HIS OWN voice that show the score, checked against the text. Not a source he is quoting.
- `why`: one or two plain English sentences: which text is against the practice, and what he does with it. Name the authorities.
- `practice`: the practice, English, up to 15 words. `against`: the text it conflicts with, up to 10 words. `dir`: lenient | strict | other.
- `end`: a second short quotation (4-15 words) of his closing word on whether people may continue, if there is one; otherwise "".

Save after every posek to `evidence/q16/r<N>.json` (UTF-8):
{"reader":N,"items":[{"posek":"igros","vol":"","siman":"","read":"all","practice":"","against":"","dir":"","v":0,"he":"","end":"","why":""}],"screened_out":[{"posek":"","vol":"","siman":"","reason":"up to 10 words"}]}
No other source text may be saved.

Final reply, under 120 words: scores per posek, how many simanim you screened per posek, anything in the rubric that misfired.
