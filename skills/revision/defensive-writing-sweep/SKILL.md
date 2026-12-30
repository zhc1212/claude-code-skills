---
name: defensive-writing-sweep
description: "Sweeps a whole paper draft, a section, or an appendix for defensive and self-weakening writing: boundaries written for an anticipated reviewer, claims and ideas worded below their evidence, contests staged where the paper loses, strengths its tables support but the text never states, and tables, rows, figures, or appendix sections with no claim to support. Use when the user asks about 防御性写作, 边界性写作, 扬长避短, 发布会原则, self-weakening, or over-hedging across a paper or section. Returns a ranked candidate list for the author and edits nothing; a single paragraph goes to oral-paragraph-audit."
---

# Defensive-Writing Sweep

A paper is a **launch**, not a work report: the strongest result leads, each claim stands at the
highest level its evidence carries, and each real limit is told once, in Limitations. Wording
below that level misinforms the reader as much as wording above it, so every candidate starts
from the evidence.

## Rules

**Claim first.** Open the cell, figure, or proof behind the claim a candidate touches. When the
claim is wider than its evidence, or the paper contradicts it, the claim is the problem: list it
under `Check first`, and leave the doubts around it in place until the author settles it.

**Boundary.** Delete the boundary in your head. When the claim stays true on the paper's evidence,
the boundary is defensive; a real limit among them moves to Limitations. When the claim becomes
false, or a reader would now take it for wider than it is, the boundary is scope: it goes inside the
claim as scope words, once in every place where the claim is read alone (abstract, introduction,
section, caption).

**Level.** Word each claim at the highest row its evidence reaches. Evidence from one setting puts
that setting into the claim, at any row.

| Evidence | Wording |
|---|---|
| a proof | "we prove", "exactly", "every" |
| the same result in every setting tested, each beyond the spread across seeds or in every seed | "X outperforms Y on A, B, and C, by …" |
| a controlled ablation or intervention | "removing X costs …", "most of the gain comes from X" |
| an explanation nobody tested | "likely because …", once, or no explanation |

An idea or a design reason is the authors' position and is asserted: "The ranks have to follow the
factors", where "we hypothesize that the ranks may need to" sounds like a result nobody has. A
statement about the world that the paper could have measured and did not ("drivers brake earlier at
night") is the last row.

**Place.** The same words are content in one place and defence in another. The abstract and the
introduction give the idea and the wins, each win with the scope where it holds; losses, costs,
and protocol qualifiers ("in our comparison", "under identical hyperparameters") stay out. The
setup states the protocol once, as fact. Limitations gives each grounded limit once, with what it
means for a user; the conclusion raises no new doubt.

**Losses.** Leading with the wins is the author's right, and a reader who then opens the table
finds nothing the text hid:

- On the paper's main metric, against its own control, the strongest baseline, or the closest
  method: the claim names the settings it wins, and the results text says once, as a fact, where
  it does not win. The main metric is the one the abstract leads with.
- On another metric, in every setting: a sentence in the results or in Limitations. When it is the
  price of the headline win (memory for quality), it stays beside that win, in the abstract too.
- Scattered: the scope of the claim leaves it out and the table shows it. The text owes no sentence.
- A row, column, or cell keeps its place when the paper's method loses there.
- Each loss that a proposed change takes out of the prose is listed under `Losses`, with the place
  where the paper still shows it.

A baseline that does badly is a win, once its run is known to be sound.

## Kinds

- **boundary**: a sentence on what a result does not show; a doubt no evidence raises; a generic
  scope ("in the evaluated settings"); a reading instruction ("should be read as X rather than
  Y"); a qualifier the reader has just seen; a protocol qualifier outside the setup; an untested
  explanation attached to a side result; a caveat that tells only how a protocol choice helps the
  paper's method when its numbers show that it helps the baselines too (give both sides).
- **self-weakening**: a word that grades the paper's own result down ("only 3%", "modest", "still
  trails", "unfortunately", 仅, 遗憾的是); an idea worded as a hypothesis; a claim below its level;
  narration of what was tried in which order; a likeness to prior work ("mirrors X") that the
  paper's own evidence makes needless; a doubt that closes a conclusion. Target: the fact with its
  number, or nothing. "Only" that restricts a set ("tuned on the validation split only") is scope.
- **staging**: prominence for a contest the paper loses (bold, bracket, arrow, value label, caption
  title, heading), and a row, panel, or appendix section that no claim cites or that only answers an
  objection the paper does not raise. Target: the prominence moves to the comparison the paper wins
  and the full grid stays; material without a claim, settings and required statements aside, gets
  the claim it supports, a place in the appendix, or goes.
- **missing strength**: a stronger true statement that the paper's cells support and none of its
  sentences makes: more settings, a further metric, a second baseline, an interval that excludes
  zero. A result the body states is no missing strength because the abstract, the introduction, or
  the conclusion leaves it out: they choose what to carry. The statement compares the same two
  methods under the same budget and protocol, rests on every run or on the interval of the
  difference (one run that lies outside another method's interval shows nothing), and names the
  settings where it fails. Target: the sentence, with its source cell.

**Keep on purpose**, although a rule above would flag it: scope words that make a claim true; a
grounded limit in Limitations; an analysis marked as prespecified or as done afterwards, and a
comparison that found no difference, also when they weaken a claim; a rule for selection, tuning, or
stopping that decides which run is reported, and any reuse of the evaluation set; provenance that
says which run a number comes from; a finding of a cited work that bears on a claim of this paper,
favourable or not.

## Procedure

1. **Precedent.** Look for the project's review notes, decisions log, and evidence log, and grep
   them for 防御, defensive, 扬长避短, "left out", and "moved out". What the author has decided
   stands: a candidate that would reopen it says `reopens: <file:line>` and gives the new evidence,
   or is dropped. A removed item that has come back is a candidate. Without such notes, say so.
2. **Sentences.** Grep the source for the markers, then read in full every paragraph with a hit and
   every abstract, introduction, results, discussion, conclusion, and Limitations paragraph; a
   repeated qualifier carries no marker.
   - boundary: `does not (establish|show|imply|isolate|guarantee)`, `we do not claim`, `in the evaluated`, `in our comparison`, `under identical`, `may not (transfer|generalize|hold)`, `within (our|the) tested`, `rather than`, `should be (read|treated|interpreted) as`, `consistent with`, `caveat`, `note that`, `for completeness`
   - self-weakening: `we (hypothesize|believe|suspect)`, `might`, `could`, `only`, `merely`, `unfortunately`, `trails?`, `lags?`, `falls? behind`, `slowly`, `modest`, `limited`, `slightly`, `preliminary`, `we (asked|tested) whether`, `we have not`, `mirrors`, `like the one`
3. **Structure.** Give every table, figure, and appendix section one line: the claim it supports and
   the section that cites it. Name the contest that each bold cell and figure annotation stages.
4. **Strengths.** For every results table, appendix included, write the strongest statement its
   cells support by the Level table and compare it with the body. A table you cannot read is named
   as unread.
5. **Joint check.** Each deletion can pass alone while the whole misleads. Read the abstract,
   introduction, results, and conclusion with all proposed changes applied, and write in two or
   three sentences what a reader now believes: who wins, by how much, on which metrics and
   settings, over how many runs. Compare this with the main tables, and each rewrite and strength
   with its cells. Withdraw the change that causes a contradiction, and say which it was.

Done when every marker hit and every paragraph of step 2 is listed or passed, every table, figure,
and appendix section has its line, and the joint check stands on the final list. A part you could
not cover is named.

## Output

```
Top changes: [up to five, by number: the candidates that most change how the paper reads, one line each]

Delete / Rewrite / Add strength / Keep on purpose, each a table:
| # | Location | Text | Kind | Test | Proposed action |
|---|---|---|---|---|---|
| 1 | main.tex:175 | "consistent with …" | boundary | claim "worse on WT2" stays true without it | delete |

Losses: [each loss a change takes out of the prose → where the paper still shows it; each loss the results text owes a sentence and lacks → that sentence / none]
Check first: [each claim wider than its evidence: the claim, the line or cell against it, the wording that holds / none]
Verdicts: [one line per table, figure, or appendix section that no claim uses, no section cites, or you could not read; the number of the others]
Joint check: [what the reader now believes; agrees with Table _ / change _ withdrawn]
Candidates: N (boundary _, self-weakening _, staging _, missing strength _)
```

- **Test** names the claim and whether it stays true without the text, or the cells a rewrite or
  strength rests on.
- **Proposed action** is `delete`, the replacement text in the paper's language, or `move to …`.
  Taking out a reported result, a row, or a section starts with `author's call:`.
- `Keep on purpose` lists only what a rule would flag, with the text that establishes its class.
  `Candidates` counts the first three tables.

Write the content in the user's language and keep the labels as they are. Edit nothing until the
author picks candidates. Repeat the joint check on the picked set, since a declined change may have
carried the scope or the loss of an accepted one. Apply text through `/oral-paragraph-audit`, which
re-audits each changed paragraph and ends on its `Recheck:` line, and figures and tables through
`/paper-figure`; record each removed result in the project's
evidence or decisions log if it keeps one.
