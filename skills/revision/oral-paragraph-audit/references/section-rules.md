# Section-Specific Rules (Check 7 Detail)

A ¶ is judged by its position: the section it stands in, and its place inside that
section. For each position below: its job, what it holds, and what belongs elsewhere.

## Abstract

Should cover problem, method, main result, and implication (order may vary). One sentence
per main claim of the paper; a detail the introduction leaves out has no place here.

- **No bare math symbols.** Every symbol must be universally standard ($n$, $k$, $\mathcal{O}$)
  or defined in the same sentence. Replace method-specific symbols with prose. Severity: **MAJOR**.
- **No unexplained method-name jargon.** Opaque names from other papers → descriptive phrases.
  Your own method name is fine. Severity: **MAJOR**.
- **Expand all abbreviations** on first use unless universally standard at the target venue.
- **No section or table references** — the abstract is read in isolation.
- **What the body holds.** Seeds, aggregation, counts of settings, and unit arithmetic stay in the
  body. Their absence is a finding only when the sentence reads false without them (a win stated
  for every ratio that holds at two); here this goes before Check 8.
- **Same length.** A Revised abstract has no more sentences and no more words than its
  Original. Put a missing metric, unit, or link inside the
  sentence that lacks it and cut words that carry less; the introduction does the explaining. A
  finding whose fix does not fit keeps its F-line, and the fix goes under `Decisions for the
  author:` with the words it would replace.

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

One dimension per paragraph, end with gap or positioning. The works closest to the
paper get the most room; a distant line gets a sentence. A brief "In contrast, we..."
is acceptable if it clarifies the gap. Prior-work numbers stay brief; a detailed numerical
comparison goes to Experiments.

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

## Method

- Opening ¶: the problem the method solves, its input and output, and its parts in the
  order of the subsections (Check 3a, Overview ¶), with a pointer to the overview figure. The gap
  that the introduction argued returns as one clause
- Formulation ¶: the objective, what is optimized, what stays fixed, and the constraint, in
  symbols that later lines use
- Component ¶: the need first (the problem this part solves, or the side effect of the part
  before it), then the mechanism with its equation, then the property it gives. One idea per ¶
- Math ¶: definition → equation → interpretation, after an S1 that says what the definition is for
- Training, inference, or export ¶: comes last, and says what differs between the trained and
  the delivered object
- Elsewhere: hyperparameters (lr, optimizer, steps) in Experiments Setup or the appendix;
  results in Experiments, with a pointer at most

## Experiments

Claim-first, not number-first. After the setup, the parts that carry the abstract's claims come
first, in its order; then analysis, comparisons that carry no main claim, ablations, and cost.

- Opening ¶: the one claim the experiments support, then the parts (Check 3a, Overview ¶)
- Setup ¶: what a reader needs to read the main table: data, metrics, what every method shares,
  and how the methods differ. Factual by design, so S1 needs no claim (Check 3a). The settings
  of one baseline, software versions, and tolerances go to the appendix
- Main result ¶: the claim with its comparison and scope, the margin, the reason in one
  sentence, then how far it holds (seeds, data, settings). A trend needs its two ends; the
  values between stay in the table
- Analysis ¶ (what the method changes, or why it works): observation, evidence, and at the end what
  the finding means for the paper's claim. A breakdown that no claim uses goes to the appendix
- Comparison ¶: S1 scoped to the settings where it holds, then one opponent per sentence, named
  first, in one metric and one unit through the ¶
- Ablation ¶: one sentence per design claim of the Method, in the Method's order, each saying what is
  removed and what that costs. It may open with a contrastive finding
- Cost ¶: the whole run against the control first, then the single step

## Dataset (a section of its own)

Factual and enumerative by design. Check 3a (claim-first) does not apply — focus on
completeness and clarity.

## Limitations

Each limit is a constraint of the method or of its evidence, and says what follows from it for
someone who uses the work or reads its results. Candid tone; S1 needs no claim.

- **Method**: what stays expensive, hard, or unavailable when the method works. A cost stands next
  to the reference the paper has for it
- **Evidence**: which conclusions rest on the data, scale, training length, or protocol tested. A
  setup fact stays when it marks such an edge ("winter was tested at one depot"); one that only
  repeats the setup goes
- **Trade-off**: a loss that holds across seeds or settings while the main metric wins (Check 8,
  What else the table shows). To find one, open the tables of the paper's main comparison, secondary
  metrics and per-seed rows included, also when the ¶ cites none of them. The author decides
  whether it enters

A limit the ¶ states stays when it changes how a reader would use the method or read its results, in
one or two sentences with its consequence; limits that overlap are merged. A limit that the paper's
tables and text show and the ¶ lacks is one line under `Decisions for the author`. The setup facts
that go make room for the consequences, so the ¶ stays near its length. A limit and its consequence
are held to Check 9 like a statement in the Method: an error that settles after three months does
not make the method unusable before.

## Discussion

Insight-first, evidence-second. Structure: observation → mechanism → implication.
Numbers should be rare — point to sections/tables instead of re-listing data.

**Unmarked speculation**: if a sentence explains *why* a result occurs, it must be
(a) supported by evidence, (b) cited, or (c) explicitly framed as hypothesis.
Unmarked speculation after a results table is a major source of reader distrust.

## Conclusion

At most as long as the abstract, unless the venue keeps the abstract very short. Contribution →
evidence → finding → closing sentence. No problem restatement at S1. Lead with the insight, not the
method name. No result or claim that the body does not have, and none stated wider than there.

- **What only the body gives.** Take away what the abstract already says; what remains is the reason
  to read the conclusion. When little remains, the finding that explains the main result comes in, and
  a comparison that only repeats the abstract goes. It need not cover every main claim
- **Closing sentence.** List the findings it could close on, those of the body included, and what each leaves the
  reader with. The one that explains the main result, or changes how the reader would approach the
  problem, closes. One more benchmark win is a weak close, also when it is true. The `7. Section`
  line names the candidates and the choice

## Appendix

Each section backs a body sentence that cites it, in the order of the body, and opens with the
claim it backs. It repeats a body number only to add the detail the body left out.

## Captions

The first sentence says what to see. After it come the comparison, its conditions, and any
encoding the picture leaves open. Reasons and discussion stay in the text.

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
- Figure/table captions: sentence case; a caption written in sentences ends with a period.
- Source notes: "Author's construction" / "Author's calculations" (not
  "Calculated by the author"). Single source → "Source:", multiple → "Sources:".
