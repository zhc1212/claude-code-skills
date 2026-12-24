# Section-Specific Rules (Check 7 Detail)

## Abstract

Should cover problem, method, main result, and implication (order may vary).

- **No bare math symbols.** Every symbol must be universally standard ($n$, $k$, $\mathcal{O}$)
  or defined in the same sentence. Replace method-specific symbols with prose. Severity: **MAJOR**.
- **No unexplained method-name jargon.** Opaque names from other papers → descriptive phrases.
  Your own method name is fine. Severity: **MAJOR**.
- **Expand all abbreviations** on first use unless universally standard at the target venue.
- **No section or table references** — the abstract is read in isolation.

## Introduction

Progressive: problem → challenge → positioning. Each paragraph carries one message.

- Opening ¶: task importance + landscape (not problem + solution mixed)
- Challenge ¶(s): lead to the EXACT technical challenge solved; do not present naive
  baseline then improve it (makes work look incremental). Name each prior method the gap
  covers and say what it does ("X scores …, Y solves …"), in place of "some … others". The
  paper's own finding enters as one sentence with a forward reference; its numbers wait for
  the result sentences or Experiments, because here they pull the reader from the gap to a
  comparison not yet set up
- Solution ¶: open with the method and the change it makes ("In this paper, we propose X,
  which …") so that it answers the gap the previous ¶ ends on; then mechanism, control
  comparison, headline result, finding. When no earlier ¶ states the insight, it goes first
- Contribution titles: each bold title states the contribution or finding itself ("A sampler
  that needs one pass"), where "Three findings on sampling" only names a topic, and it holds
  for every sentence under it
- Final ¶ (or contribution list): Thesis → method sketch → headline number → scope → deepest insight.
  Every contribution claim must be verifiable in Experiments.

## Related Work

One dimension per paragraph, end with gap or positioning. A brief "In contrast, we..."
is acceptable if it clarifies the gap.

**Order within the paragraph**: the cited works of the dimension first, then one
sentence that characterizes them together, then the positioning, once, at the
end. The tell of a broken order is an own-work sentence after each cited work
(A-B-A-B): every delta then answers one paper instead of the dimension. A
synthesis sentence ("These systems all …") placed after the deltas can no longer
set them up; move it before the positioning.

**Baseline description accuracy**: when describing what another method does, verify
against the cited paper if available; otherwise mark "Needs verification — cited
source unavailable". Knowledgeable reviewers may have authored the baseline.

**Delta against the paragraph's own description**: for each positioning claim
("we do X, unlike Y"), reread what the paragraph itself says Y does. If that
description already covers X, the delta names no difference: flag MAJOR and ask
for the real one as `[fill: …]`.

## Limitations

Candid tone expected. Claims need not be contribution-forward. Flag only vague hedging
or missing concrete detail.

## Dataset/Setup

Factual and enumerative by design. Check 3a (claim-first) does not apply — focus on
completeness and clarity.

## Method

Definition → equation → interpretation ordering within each math paragraph, after an S1 that says what the definition is for.
Design paragraphs: motivation → mechanism → advantage. One idea per paragraph.

Hyperparameters (lr, optimizer, steps) do NOT belong here — they go in Experiments Setup.

## Experiments

Claim-first, not number-first. Ablations may open with contrastive finding.
Each experiment paragraph must state what claim it supports and how.

## Discussion

Insight-first, evidence-second. Structure: observation → mechanism → implication.
Numbers should be rare — point to sections/tables instead of re-listing data.

**Unmarked speculation**: if a sentence explains *why* a result occurs, it must be
(a) supported by evidence, (b) cited, or (c) explicitly framed as hypothesis.
Unmarked speculation after a results table is a major source of reader distrust.

## Conclusion

Short. Contribution → evidence → finding → punchline.
No problem restatement at S1. Lead with the insight, not the method name.

## Footnotes (all sections)

- ≤ 3 sentences. Longer footnotes should be in the main text or appendix.
- Must add new information (bibliographic detail, technical aside, dataset note).
  Never repeat a main-text argument in a footnote.
- No forward-references to specific content in later sections (light signposting OK).

## Number, Unit, and Date Formatting (all sections)

- Use % consistently (not "percent" in text and % in tables).
- Spell out one through nine in running text; use digits for 10+.
- Always use digits for years, statistics, data values, and measurements.
- Date and number ranges use an unspaced en-dash: 1840–2010, 3–5 layers
  (not hyphen, not spaced en-dash).
- Spaces around = in inline equations: $x = 5$, not $x=5$.
- Figure/table captions: sentence case, no terminal period.
- Source notes: "Author's construction" / "Author's calculations" (not
  "Calculated by the author"). Single source → "Source:", multiple → "Sources:".
