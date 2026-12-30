# Brief: a posek's own statements about method
The random sample shows what each posek does. This stage collects what he says about it, and fills the questions that rarely come up at random. Work in the root of this repository.

1. Read `rubric/v2.md`. Searches are for exact phrases.
2. For each posek given to you, look for passages in his own voice on these questions, aiming at the number shown:
   - Q2 earlier or later authorities (5): e.g. כבתראי, לא ראו דברי, אילו ראה, אם ראו האחרונים, הראשונים, אין לנו אלא
   - Q5 how far he trusts his own reading in practice (4): e.g. לא למעשה, להלכה, מסתפינא, לולי דברי, אם יסכימו, חידוש, לסמוך על זה
   - Q9 custom (5): e.g. המנהג, מנהג טעות, לבטל המנהג, לשנות המנהג, מנהג ישראל, לעז
   - Q11 the right to disagree (3): e.g. לחלוק, ראיות, גאון, תמוה, אין נושאין פנים
   - Q7 or Q8 leniency, strictness, hardship as principles (3): e.g. להקל, להחמיר, עגונה, שעת הדחק, חומרות, הפסד
   Vary spellings and abbreviations. Prefer different volumes and subjects.
3. **Never use a hit without opening the siman and reading around it.** These books print other rabbis' letters and long quotations. The passage must be his own statement or his own handling of a case.
4. Look equally hard for passages that go against what you have found so far. Record them. A list with no counter-evidence must say what you searched for it.
5. Write `evidence/targeted/<posek>.json` after each posek:
{"posek":"","searched":["phrases"],"items":[{"q":"Q2","v":0-4,"vol":"","siman":"","he":"his words, 5-25 words, checked against the text","why":"one or two plain English sentences: the case, and what he says or does","kind":"statement|practice","against":true/false}]}
`v` uses the rubric's scale. `against` = true if it cuts against the pattern in the rest of your list.
Quotations only, no longer extracts. Do not open evidence/codes.
Final reply: under 150 words per posek: what the statements show, and the strongest counter-example.
