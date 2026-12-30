# Output Format

The template of a ¶ audit. SKILL.md, Output Format, names the requests with a shorter report.

## Template

```
Decisions for the author: [none / numbered: what to settle or supply — recommendation]

Section pass: [the table with its claim column, the skeleton when it is due, and the six answers of references/section-pass.md / run earlier in this conversation: open F_ / skipped: only the ¶ was supplied]

Paper pass: [the claim table and the five answers of references/paper-pass.md / run earlier in this conversation: open F_ / skipped: the request covers one section, and no new result enters]
New result: [the line of references/paper-pass.md, one per result / none]

¶ [section / heading]

Section role: [section type, structure; position in it] — this ¶ serves "[the paper's claim]" as [role]; the position asks for [job; content] (references/section-rules.md). [OK / BLOCKING: role mismatch]
Strengths: [what works well]

3a. Structure:  point: "[quoted]" at S_; S1: [states it / MAJOR (F_): what S1 says instead];
                organization of S2 onward: [claim→support / progressive / parallel / setup→derivation];
                overview ¶: [no / part → its sentence, shared or its own; OK / MAJOR (F_): part or order];
                last sentence: [advances / MAJOR (F_): empty]

S1
> [the original sentence, verbatim]
- Job: [what it does for the ¶'s point, in plain words; from S2 on, the Check 2 label of its relation to S1]; [+new / =echo / ~filler]
- True: [what the sentence says as written: who or what acts, the operation, its object, the stage; each number with its quantity and scope → the line, table, or formula opened, and what it says / Needs verification: source / nothing to check: why]
- Checked: gap [N words, "head" … "verb"]; ends on "[last words]"; referents [it → X / none]; premise [none / the unstated fact]; wording [OK / the phrase]; compares [A vs B, or absolute; metric, unit; settings / none]; load [one question / the questions, and where it changes]; symbols [each one → where defined / none]; let pass [none / the candidate: reason]
- → S2: [relation]; opens on "[words]", known from [S1 / earlier ¶]
- [F_: the defect / stays]
- Revised: [the new sentence, only when there is a finding]

S2
...

 1. Sentence level: largest subject→verb gap S_ ("[head]" … "[verb]", N words); [OK / MINOR (F_) at S_]
 2. Transitions: [N pairs named; OK / F_ at S_→S_, or at S_ for a comparison slot]
3b. Density:    [OK / MAJOR (F_): S_ echo/filler]
 4. ¶ bridge:   [relation to previous ¶; what the next ¶ needs from this one / skipped (no adjacent ¶)] [OK / MAJOR]
5a. Consistency: within view: [OK / MINOR (F_)]; cross-section: [each name, and each quantity with what it counts, in which unit → where defined / skipped (single ¶, no other section) / F_: the mismatch]
5b. First use:  [TERM → spelled out / defined in §_ / never / skipped (no other part of the paper)]
5c. Placement:  [OK / S_ belongs in {Experiments/Setup/...} / S_ repeats §_]; longest run shared with the abstract: [N words, "..." / not the Introduction or the Conclusion]
 6. De-AI:      [PASS / MINOR: isolated hits / MAJOR: hits cluster in one sentence]; baseline: [type and file / none]; words: [findings and dismissed candidates / no candidate]; sentences: [same]; ¶: [same]
 7. Section:    [OK / MAJOR: ...]; a Conclusion: [could close on: each finding → what it leaves the reader with; the choice]
 8. Claims:     [OK / MAJOR: "X" unsupported / scope missing / boundary "Y" defensive]
 9. Formulas:   symbols: [each one → defined at _, defined again at _ / once, used later at _ / nowhere]; formulas: [OK / F_]; mechanism claims: [each one → the formula or definition opened, for a contrast one per side; OK / F_ / none]; symbols and formulas skipped outside Method and Appendix

Revised ¶: [the full ¶ / none: no finding]

Re-audit: [skipped: text unchanged / the ledger below, on the revised ¶]
| S | Job (relation to S1) | Info | → next: relation; linking words | True (source opened); Checked (gap; end; referents; compares; load; symbols; let pass) |
|---|---|---|---|---|
| prev | last sentence of the previous ¶ | — | → S1: relation; linking words | |
| S1 | ... | | | |
Length: [N → M words, from K before this conversation's first edit; when longer, F_ names the missing fact; an abstract: sentences too, neither count up]
3a: point at S1: "[quoted]"; overview map: [...]. Checks 1–9 on the revised ¶: [each check whose result changed, with the new result]; new findings: [F_ / none]

F1 [BLOCKING / MAJOR / MINOR] (Checks _, _): [the defect, one line]
   [Why, for Blocking and Major: what the reader would misread or miss]
F2 ...

Finding summary: N Blocking / N Major / N Minor

Added facts: [none / each statement about a cited work, a number, or a mechanism that a Revised text makes and the supplied text does not]
```

## The body as a whole

`Decisions for the author:`, the Paper pass with its claim table, `High-impact passages:` with one
line each, one Section pass per section with subsections, the F-lines, `Finding summary:`, and `Added facts:`.

## Several paragraphs

One `Decisions for the author:` list opens the output, and one `Finding summary:`
and one `Added facts:` close it. Everything between repeats per ¶, from its `¶`
line to its F-lines, and the F-numbers run on from one ¶ to the next.

## Sentence blocks

Each sentence of the ¶ gets its own block, clean ones included: a clean block is
the `True` and `Checked` lines plus "stays". They record what you opened and looked at,
so they hold the actual words, numbers, sources, and antecedents of that sentence. A
displayed equation belongs to the sentence that introduces it. The numbered lines
then give one-line verdicts over the blocks and cite F-numbers.

A finding that moves, merges, or deletes sentences stands in every block it
touches, with the same F-number.

## Re-audit ledger

The ledger has one row per sentence of the revised ¶, unchanged ones included,
and the last row's link points to the next ¶ or "—". A defect found here is fixed
in the Revised ¶ before output, or stands as an F-line marked "in the revised
text". After the author has approved a text and it is in the file, the report on
the applied edit carries this ledger only when the applied text differs from the
one last re-audited, and always the `Recheck:` line.

## Report on an applied edit

It replaces the full template, which belongs to the audit before it, and holds, in
this order: `Decisions for the author:`; the ledger when due; the F-lines, with the
approved ones marked applied; `Finding summary:`; `Added facts:`; and last
`Recheck: <each changed sentence by location> and its neighbours re-passed Checks
1–4; moved into: …; deletion sites: …; first uses: …; siblings: …; blank lines
match; regressions: F… or none`. A sentence that fails is named with its F-number
instead of "re-passed".

## Labels

Emit every labelled line of the template verbatim, including 3a–3b, 5a–5c, and
`Added facts:`, each on its own line, with the colon immediately after the label.
A skipped line still appears, with its reason. Put commentary after the colon,
never between label and colon; the labels are parsed by downstream tooling.

Sentence blocks cite the F-number alone; the severity stands in the check lines and
the F-lines, and only an F-line starts with `F<n> SEVERITY`, since the summary count
reads those. Severity labels BLOCKING/MAJOR/MINOR are valid in any check line; the bracketed
options in the template are examples, not exhaustive.
