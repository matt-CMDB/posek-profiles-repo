# Brief: quotation audit
Work in the root of this repository. Your list is `assignments/audit2.json`: Hebrew quotations recorded by earlier readers, each with book, volume and siman (or, where `kind` is "intro", the label of an introduction entry). The list is sorted so that each siman is opened once.

For each siman: open it (for `kind: "intro"` the `siman` field is the label of the entry), then check every quotation listed for it against the text.
- It matches: record `ok: true`.
- It does not: find out why. Search the open text for the quotation's first three or four words and its last three or four, then read around the hit. Record `ok: false`, and `fix`: the exact wording as it stands in the text (the same span, 4-25 words, checked again), plus `diff`: "spelling/abbreviation" | "words missing or added" | "not found in this siman" | "found, but he is quoting someone else". If it is not there at all, `fix` is "".
- If the passage is there but is plainly another author's words that he is citing, record that under `diff` even when the words match.

Save after every ten quotations to `evidence/audit2.json` (UTF-8): {"items":[{"id":1,"ok":true,"fix":"","diff":""}]}.
Quotations only.
Final reply, under 100 words: how many checked, how many true, and the ids that failed with the kind of failure.
