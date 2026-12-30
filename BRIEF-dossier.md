# Brief: programmatic statements (the dossier)
A posek sometimes says outright how he rules: "whenever I meet a practice of the community I try to justify it", "I do not rule from digests", "we have accepted the rulings of Maran". This stage collects those statements, in his own words, for one or more poskim. Work in the root of this repository.

Read first: `rubric/v2.md` (questions Q1-Q15), `rubric/q16.md` (Q16, practice against the books). Open nothing else in `evidence/`.

**What counts.** A sentence in the author's own voice that states a general rule, habit or duty of method: about himself ("my way is", "I have never", "as I have written many times") or about how a posek ought to decide. It must reach beyond the case in front of him. Not: a ruling on the case; a rule of halakhah everyone accepts; praise or modesty formulas; words of someone he is quoting; a letter by another rabbi printed in the book.

**Step 1: the introductions.** List every entry in each volume that is not a siman (introductions, openings, essays). Read every introduction the author wrote. Up to 9,000 characters: all of it. Longer: the first 5,000, the last 2,000, and the passages around these words: מנהג|נהגו, להקל|להחמיר|קולא|חומרא, אחרונים|ראשונים|בתראי, לחלוק|חולק, הוראה|להורות|פוסק, דרכי|דרכנו|שיטת, מרן|שו"ע, חידוש|סברא, עגונ|דחק. Much of an introduction is thanks and family history: skip that. If the book has no author's introduction, say so in `intros`.

**Step 2: search.** Search the book for exact phrases. Try at least 25 phrases, among them: דרכי, אין דרכי, כדרכי, מדרכי, שיטתי, מנהגי, כל ימי, מעולם לא, כבר כתבתי כמה פעמים, כמה פעמים כתבתי, כלל גדול, חלילה לנו, אין לנו אלא, מחובתנו, חובה עלינו, ללמד זכות, ליישב המנהג, לקיים המנהג, מנהג ישראל תורה, הנח להם לישראל, פוק חזי, כח דהיתרא, אין לדיין אלא, יפתח בדורו, רשות לחלוק, לחלוק על, הלכה למעשה, מורה הוראה, בעל הוראה, יראת ההוראה, להקל בשעת הדחק, עגונות, לסמוך על, מפי ספרים, קיצורים, בתראי, קבלנו הוראות. Add your own. **Open every hit you mean to use and read around it**: the statement must be his, and general.

**Step 3: look for the other side.** If he states a rule, search for where he limits it or acts against it, and record that too (`against: true`).

**Record** to `evidence/dossier/<posek>.json` after each posek (UTF-8):
{"posek":"","intros":[{"vol":"","label":"","chars":0,"read":"all | parts","found":0}],"searched":["phrases"],"items":[{"topic":"Q16","where":"intro | siman","vol":"","siman":"","he":"8-40 consecutive words, his own, checked against the text","en":"close English translation of those words","note":"one plain sentence: the setting, and how general the claim is","scope":"self | all poskim | his community","against":false}]}
`topic` is the question it bears on (Q1-Q16), or "other" with the subject in `note`. For an introduction, `siman` is the entry label.
Aim for 10 to 16 items per posek, the clearest ones; fewer if that is what there is. One statement per item. Translate closely; do not improve his wording.
Quotations only.
Final reply, under 120 words per posek: the three most telling statements in one line each, what the introductions contained, and anything you looked for and did not find.
