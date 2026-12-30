# Brief: scoring practice against the books (Q16, 0-5)
Work in the root of this repository. Read `rubric/q16.md` (when the question applies, direction), then `rubric/q16-v2.md` (the scale in force). Open nothing in `evidence/` except your own output file: earlier scores would bias you.

Your cases: `assignments/q16-<ID>.json`. Each gives posek, book, volume, siman, the practice and the text it seems to conflict with. For each case, in order:
1. Read the siman: all of it up to 16,000 characters; if longer, the opening, the whole section on this practice, and the end.
2. `fit`: "yes" | "weak" | "no" - does the case really meet both conditions of the rubric as he presents it? "no" if the text against the practice is not a Gemara, Rishon, Shulchan Aruch/Rema or widely accepted acharon, if he hardly deals with it, or if it is only one person's or a few people's habit. Give a reason in up to 12 words when not "yes". Score it all the same.
3. `v` 0-5, for the named practice only. Apply the two tests and record your answer to the first one in `same_without` (true | false | null for scores 0-2).
4. `he`: 4-20 consecutive words in HIS OWN voice that show the score best, checked against the text; not a source he quotes.
5. `why`: one or two plain English sentences, naming the authorities, that would let someone who knows the literature check the score.
6. `dir`: lenient | strict | other.
The authors are famous: do not let reputation decide. Use the whole range.

Save after every six cases to `evidence/q16/<ID>.json` (UTF-8): {"reader":"<ID>","items":[{"id":1,"fit":"yes","fit_why":"","v":0,"same_without":null,"dir":"","he":"","why":""}]}. If you write a helper script, put it in your scratch directory, not in evidence/.
Quotations only.
Final reply, under 100 words: count, how many of each score, cases you marked "no", anything in the scale that misfired.
