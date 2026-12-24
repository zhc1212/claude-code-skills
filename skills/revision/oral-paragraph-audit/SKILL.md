---
name: oral-paragraph-audit
description: "Audits or rewrites one to several paragraphs of an ML/NLP paper draft against the top-venue ('oral') prose bar: sentence clarity, transitions, paragraph structure, consistency with the rest of the paper, and claim–evidence boundaries. Use when the user asks to check a paper paragraph or whether it reads well or flows (检查一下这段, 帮我看看这段写的怎么样, 一句一句看, 衔接顺不顺, audit or review this paragraph), or to rewrite one (帮我改段落, 改一下这段). Not for grammar-only proofreading, translation, whole-paper outlining, full-section drafting, abstract/intro structure (abstract-intro-audit), or a whole-paper defensive-writing sweep (defensive-writing-sweep)."
---

# Oral-Level Paragraph Audit

Audit a paper paragraph against the oral bar: a reader understands every
sentence on first read, with no re-reading, looking back, or guessing. Checks
1–5 zoom out one reading scale at a time: sentence, sentence pair, paragraph,
adjacent paragraphs, whole paper. Checks 6–9 apply at every scale: register,
section conventions, claims, and formulas. The principles behind the checks,
with sources, are in `references/writing-philosophy.md`.

## Scope

Audit one paragraph, or several paragraphs in turn. Checks 4 and 5 read the
other paragraphs and sections as context; when auditing a paragraph from a
file, read the paragraphs before and after it.

**Minimal-change rule**: prefer the smallest edit that fixes the issue. Do not
rewrite wholesale unless sentence order or claim structure is broken. When a
fix changes the paragraph count or a heading, show it as `Restructure
(proposal):` an old → new outline, and keep each Revised text within the
current paragraph.

**Standard check**: every request gets the same full check, whatever its wording:
the structure of the ¶ first, then one block per sentence, then all nine check
lines, and the same check again on the revised ¶. Every check shows its work. A
pass names what was assessed ("Claims: no strong claim detected; assessed S1–S3.
OK"); a bare "OK" is a failed audit. A check that does not apply says "skipped"
and why. Skipped is valid, silence is not. The one shorter output is a quick look
the user asks for (Edge Cases, Light review), which runs the same check.

## Procedure

1. Write the Section role line and settle Check 3a before reading for sentences:
   a ¶ whose sentences all pass can still be built wrong, and sentence fixes on
   a wrong structure are thrown away. Then take the sentences one at a time, in
   order, through Checks 1, 2, 3b, 8, and 9, and finish the remaining checks.
   Done when: every sentence has its own block, and all nine checks have a line.
2. Classify every finding by the Severity section below.
3. Provide replacement text with reasoning for Blocking and Major issues. For
   a Minor issue a one-line note suffices when the fix is obvious. Flag every
   Minor even when you don't rewrite it: at oral level they accumulate into
   reader friction. Build every Revised text only from facts in the supplied
   text and in sources you read; a fact the fix needs but the text lacks goes
   in as `[fill: what is needed]`. Keep what the text supplies: a `[fill]`
   stands only for a missing fact, never for content the text already has.
4. Check every Revised text against its Original before output: no claim,
   mechanism, cause, or scope that neither the paragraph nor a source you read
   gives; no boundary the claim does not need (Check 8, Boundaries); the same
   negations, except those in a deleted boundary or in a sentence moved to another ¶; each number, citation, and
   macro still attached to its noun. When a Revised text replaces a whole sentence or more, write
   the Original and the final Revised to temp files, run `python3 <this skill's
   directory>/../deai-latex/scripts/audit_style.py compare ORIGINAL REVISED`,
   and resolve each difference and review signal; rerun it after any change. A
   flagged item may stay when it comes from a source you opened (then list it
   under `Added facts:`) or when the text already states it elsewhere.
   A statement that fails the check becomes `[fill: …]`.
   Then re-audit the whole revised ¶ as if another author had submitted it: all
   nine checks again, 3a first, every sentence and its neighbours, unchanged ones
   included. Fix what this finds and repeat until nothing new appears. A rewrite
   removes the defect it aims at and brings its own: a dropped linking phrase,
   two comparisons merged into one sentence, a phrase that parses two ways, a
   second name for a concept. Done when: the output carries the re-audit ledger
   of the revised ¶ (`references/audit-format.md`).
5. Whenever you apply Revised texts to a file, in this turn or after the
   author approves them later, read the ¶ back from the file and recheck before
   reporting. The `compare` report covers protected spans and new content words only; it
   cannot see a lost blank line, a subject–verb gap that grew, or an anaphor
   that now binds to the wrong sentence. Done when: every changed sentence and
   the sentence on each side of it re-pass Checks 1–4; every sentence a clause
   was moved or deleted *out of* still holds for each item it describes; text
   moved *into* another paragraph keeps its numbers, scope, and conditions and
   relates to that paragraph's S1; every acronym expansion, definition, and
   citation the edit deleted still stands where the paper first needs it (grep
   the source); the sentences that make the same claim elsewhere (abstract,
   introduction, contributions, captions, conclusion) agree with the edited one,
   and any that share its defect are listed as siblings; and the blank lines
   around the edited span match the original. A regression gets its own F-line.
   When the applied text differs from the text last re-audited, repeat the step-4
   re-audit and print its ledger.
   This report replaces the full template, which belongs to the audit before it:
   `Decisions for the author:`, the ledger when due, the F-lines with the approved
   ones marked applied, `Finding summary:`, `Added facts:`, and last `Recheck: <each changed sentence by location> and
   its neighbours re-passed Checks 1–4; moved into: …; deletion sites: …;
   first uses: …; siblings: …; blank lines match; regressions: F… or none`; a
   sentence that fails is named with its F-number instead of "re-passed". A
   report without this line has skipped the step.

## Severity

Give each distinct defect one F-number and one severity, however many checks
it surfaces in. A check line that finds a defect cites its F-number with the
severity ("MAJOR (F2)"); a defect that already has an F-number is cited again,
not re-rated. The Finding summary, written after the F-lines, counts them by
severity.

- **Blocking**: harms the reader's understanding, the paper's credibility, or
  its perceived contribution.
- **Major**: weakens clarity, evidence, or flow but does not invalidate.
- **Minor**: style or polish with low effect on how the paper is judged.

**Severity test**: rate what leaving the text unchanged costs the reader, not
the size of the fix. A Major must name what the reader would misread or fail
to find; a one-word fix is Major when the word changes the claim or the
computation.

**Calibration**: do not invent defects to satisfy a check — an evidence-backed
PASS is a successful audit result. A clean paragraph ends with `0 Blocking /
0 Major` plus the evidence lines. A missing citation for a background technique
is a finding only when the text claims novelty or priority (Check 8); a
technical description that could be read as an implicit claim ("we whiten
before truncation, reducing the error from A to B") is audited for
well-formedness under Check 9, not as an unsupported claim under Check 8.

**Defaults by check.** Rate each finding from its check's row. A case the
table does not list, and a number-first opening the reader can map to a claim,
are rated by the severity test.

| Check | Blocking | Major | Minor |
|---|---|---|---|
| Section role | a ¶ that does another section's job; a `\paragraph{}` heading naming a job the body does not do | | |
| 1 Sentence | | a misreading that changes the claim or the computation; a hidden premise the paper later contradicts or a later ¶ relies on | other reorder, wording, referent, and hidden-premise findings |
| 2 Transitions | | a connector masking a genuine gap; a baseline or metric that changes between result sentences without the text saying so | |
| 3a Structure | | the ¶'s point in a later sentence than S1; an overview ¶ that leaves out a part or takes the parts in another order; a sentence with no relation to S1; two messages in one ¶; an empty final sentence | an S1 that states the point but under-scopes a later step |
| 3b Density | | a sentence that is echo or filler | a filler phrase inside a sentence that earns its place |
| 4 ¶ bridge | | consecutive ¶s that read as a list; a gap or claim resting on a premise no earlier ¶ states | |
| 5a Consistency | | a word whose two senses change a number's object | a word with two senses in the reader's view |
| 5b First use | | a term the reader cannot resolve anywhere in the paper; a lost citation for borrowed work | a term defined only after this ¶ uses it |
| 5c Placement | | an argument of several sentences that another section already states | a repeated sentence |
| 6 De-AI | | hits that cluster in one sentence | isolated hits |
| 7 Section | an Experiments or Discussion ¶ that opens on numbers whose metric or claim the reader cannot tell | an Introduction gap ¶ that faults unnamed methods ("some … others") or carries the paper's own result numbers | |
| 8 Claims | a strong claim the supplied text neither supports nor scopes ("outperforms all", "significantly", "the primary cause"), or one whose only evidence is an absent or pending cell | an evidence pointer to cells that are absent, pending, or show another quantity, when other evidence still carries the claim; a class that includes the paper's own method; a citation assigned to the wrong category; a standalone defensive boundary, or one that retreats from a supported claim | one citation list shared by several adjectives; a redundant qualifier inside a correct sentence |
| 9 Formulas | a symbol undefined at first use or carrying two meanings | an ambiguity that changes what is computed (a dimension that does not match its use, an unstated domain or constraint that alters the result) | a convention or wording the reader can resolve from context (factor orientation, sum vs. mean normalization) |

**Anchors**:
| Case | Severity |
|---|---|
| A dropped "not", a wrong dimension, a number attached to the wrong model, setting, or aggregation (a range across settings readable as a range across seeds) | Major or Blocking, though the fix is one word |
| "reducing the error from A to B" where A and B are different objectives | Minor (Check 9) |
| A claim unscoped in S1 that later sentences of the ¶ narrow | Minor |
| A detail the ¶ lacks that another part of the paper may give (seed, split, harness) | Needs verification (Edge Cases), not a finding |
| A clear, correct paragraph | 0 Blocking / 0 Major, with the evidence lines |

## Edge Cases

- **Unavailable evidence (uniform policy)**: when a claim references a table,
  figure, cited paper, or other-section content you cannot access, mark as
  "Needs verification — [source] not available" rather than flagging as
  unsupported. Reserve "unsupported" for claims the *supplied text* fails to
  back. The same holds for a detail the ¶ omits that a part of the paper you
  have not read may give; once that part is read and lacks it, it is a finding.
- **Light review**: if the user asks for a quick look ("快速看一下", "top issues
  only"), run all checks but present only the top 3 highest-severity findings.
- **Long excerpts (>5 paragraphs)**: audit every paragraph, then run Check 5
  once over the whole excerpt. Sample only when the user explicitly asks. If
  output limits prevent completing every paragraph, say exactly which
  paragraphs/checks remain unaudited — never silently sample.
- **LaTeX-heavy input**: preserve all macros, `\cite{}`, `\ref{}`, `\label{}`,
  custom commands, and math environments in revised text. Rewrite only the
  prose within them.

## The Checks

### Section role (before Check 1)

Name the section type (abstract, intro, related work, method, experiments,
discussion, conclusion; if unstated, infer it from content and say so), the
section's structure (progressive, parallel, claim→evidence, setup→derivation),
and this ¶'s role in it. The section type selects Check 7's rules and the
exceptions in Check 3a, so this line comes first. Flag a paragraph that does
another section's job (a Method mechanism inside Related Work, a result in the
Introduction's opening), and a `\paragraph{}` heading that names a job the
body does not do.

### 1. Sentence

Within each sentence:
- **Subject–verb gap**: report the largest gap between a main subject's head
  noun and its verb, and flag every gap over seven words. For a coordinated
  subject, count from the first conjunct's head noun; for a clause as subject
  ("What the cache saves is …"), from its first word.
- **Stress position**: the sentence end carries its new information. Flag an
  end that holds old information, a bare citation tail, or a modifier attached
  to the wrong noun.
- **"this"**: use it only as an adjective ("this bound").
- **Wording**: the verb fits its object ("score weights *with* proxies" is a
  stretch; "rank by a proxy computed on weights" is not); no content word
  appears twice in one sentence ("differentiable gates make the loss
  differentiable"); a quantity named in prose carries the right unit ("rank
  shares that sum to the parameter budget" adds ranks to parameters — a wrong
  dimension, rated by the Anchors); every phrase parses one way on first read
  ("what training during warm-up gains" first reads as "warm-up gains").
- **Referents**: name the antecedent of each anaphor ("it", "them", "both",
  "there", "the same setting", "the methods above") and what "also" or "too"
  adds to. It binds to the candidate a first-time reader would pick: usually the
  nearest, unless its meaning rules it out ("their size" after "models … tasks").
  When that candidate is the wrong one, or the only one sits inside a
  parenthesis, flag it.
- **Hidden premise**: the sentence reads correctly only if the reader already
  holds an unstated fact ("Even per-matrix optimal truncation…" presumes
  Eckart–Young). A contrast by negation ("needs neither the retry loop of X nor
  the reserve of Y") presumes the reader knows what those cost; state the cost.

### 2. Transitions (sentence pair)

Name the relation of every S(n)→S(n+1) pair; a 7-sentence paragraph has six
pairs, and each unnamed pair is a skipped check. Use only these nine labels,
which Check 3a also uses: **Setup, Evidence, Mechanism, Cause, Consequence,
Refinement, Extension, Contrast, Limitation**.

**Topic position**: S(n+1) opens on information the reader already has,
usually what S(n) ended on. A cited work named as an instance of a category S1
introduced counts as known. When S(n+1) opens on new material and the link to
S(n) arrives later, flag it and move the linking phrase to the front.

**Comparison frame**: for each result sentence, note what is compared with
what, on which metric, in which settings. A sentence that changes one of these
names the new one before its verb, and one that changes two names both there: "On
German error, it is better than no augmentation" announces the metric and slips
the new baseline in after the verb. A sentence with two comparisons on different
metrics is split. The control behind the paper's main comparison gets its own sentence
before its first number.

**Gap-masking connectors**: Furthermore, Additionally, Moreover, In addition
assert a relation without naming it. Remove the connector and read the pair:
if the relation is real, replace the connector with it; if not, the sentences
need restructuring. Flag the connector when it masks a genuine gap.

This check flags a missing or masked relation, not narration order. A sentence
that states its own temporal or logical position ("Before truncation, we…",
"Given this bound, …") has named the relation.

### 3. Paragraph

**3a Structure (总分).** S1 states the ¶'s point and every later sentence
supports it.
- **Step A** — Find the point: quote the one sentence the reader should
  remember, the one that says what the ¶ claims or what its setup is for. It
  has to be S1, so that a reader who stops after S1 knows why the ¶ exists.
  When it stands later, often in the last sentence, move it to S1. These S1s
  leave the point out: a form without its use ("we solve one constrained
  problem"), conditions before the claim ("Given X and Y, we …"), the first
  step of a procedure, raw data, a recap of the previous ¶. Two S1s state the
  point in their own way and pass: a need that names the specific problem this ¶
  solves, with S2 answering it ("A fixed batch size wastes memory on short jobs. We
  therefore learn it per job."), and a definition that says what is defined and what for.
- **Organization** — name how the support is ordered: claim→support,
  progressive chain (each sentence starts from the previous one's end; 递进),
  parallel list, or setup→derivation. The name orders S2 onward and never
  excuses S1: a chain, a list, or the steps of a procedure pass only when S1
  already states the point they reach.
- **Overview ¶ (总启段)** — a ¶ that opens a section or subsection with parts.
  S1 is the one claim of the whole section. After it comes one sentence per
  part, in the order of the parts, each saying how that part serves the claim.
  Write the map (§2.1 → S2, §2.2 → S3, …). A part without its own sentence, a
  different order, or a sentence without a part is a finding.
- **Step B** — Label each S(i>1) by its relation to S1, using Check 2's nine
  labels. Flag a sentence that has no relation to S1.
- **Step C** — Two claims that cannot be unified under S1 are mixed messages:
  split. Claims are distinct when they need different evidence or
  lead to different conclusions. Consecutive steps of one procedure, or a
  definition followed by the mechanism that refines it, are one message: when
  S1 names only the first step, widen S1 rather than splitting the paragraph.
- **Step D** — The final sentence interprets, concludes, or advances. An empty
  conclusion ("this contributes to our understanding of X" without saying
  what) is a finding.

Dataset/Setup and Limitations paragraphs are factual or enumerative by design:
S1 need not state a claim, and Step D is relaxed. A contribution list is audited
item by item instead: the bold title is that item's S1, Step C applies to the
item, and the title covers every sentence under it.

**3b Density.** Tag every sentence `+new` (adds information), `=echo`
(restates an earlier sentence), or `~filler` (adds nothing). A sentence earns
its place by advancing the argument, introducing evidence, or specifying a
mechanism; one that does none is deletable. Red flags:
- Participial tails that echo the main clause
- Boilerplate formalisms (move to the appendix)
- Discussion with >3 inline numbers
- **Mechanical signposts**: "In what follows…", "Having established X, we now
  turn to Y", "This section discusses…", "This raises the question of…" —
  they narrate the paper's structure instead of advancing the argument
- **Throat-clearing**: "It is important to note that…", "It should be
  mentioned that…", "Worth highlighting is…"
- **Same-paragraph repetition**: a point made 1–2 sentences earlier, restated
  in different words

### 4. ¶ bridge (adjacent paragraphs)

Compare S1 with the last sentence of the previous paragraph. Name the relation
(contrast, specification, deepening, mechanism) and check that the argument
moves forward rather than resetting or circling. Flag consecutive
paragraphs that read as a list ("one paragraph on A, one on B, Together these…")
with no relation between them. A `\paragraph{}` heading marks a topic switch;
no bridge needed. Skip when no adjacent paragraph is available.

When the next ¶ is available, also look forward: the sentence that states the
next ¶'s gap or main claim must not rest on a premise that neither this ¶ nor
an earlier one states (a gap "chosen during recovery" when no ¶ has said that a
recovery stage exists). A term the next ¶ uses before defining
it stays with 5b.

### 5. Paper (across paragraphs and sections)

**5a Consistency.** One name per concept across paragraphs and sections,
modifiers included ("soft prefix gates" here, "differentiable prefix gates" in
the abstract), and one concept per word within the reader's view: adjacent
sentences and the items of one list ("frozen" profile in one item, "frozen"
factors in the next); flag a word with two senses there. Also: no
contradiction between paragraphs, and each acronym used only within the scope
where it is defined. Match every name this ¶ gives the paper's own system or
one of its parts (checker, evaluator, agent, loop) to the name the other
sections use, and report each mismatch. With a single ¶ and no other section,
run only the within-view part and mark the cross-section part skipped.

**5b First use** (runs when other sections are supplied, or when the paragraph
came from a file, in which case grep the source): for each acronym, say where
the paper first spells it out, for each coined name, where the paper first
defines it, and for each symbol or clipped term in a non-technical section ("ρ"
or "pre-clip" in an Introduction), where it is defined. A sentence that uses the acronym without its expansion does not
spell it out. Flag a term never spelled out or defined, or one defined only
after this paragraph uses it.

**5c Placement.** Each sentence has one right place in the paper. Flag a
sentence that belongs in another section: Method content in Experiments,
hyperparameters in Method (they go in Experiments Setup), detailed numerical
comparisons in Related Work (brief prior-work numbers for context are fine).
When other sections are supplied or the paragraph came from a file, also flag
a sentence or argument that another section already states: name both
locations and keep the copy where the claim does its work. An Introduction
preview, a contribution or findings list, a Limitations item, or a Conclusion
that restates the argument in a sentence is not a repeat. A repeated argument
takes page space the argument needs.

### 6. De-AI Pass (delegated)

`/deai-latex` owns the full pattern catalogue (inflation, staging, rhythm by
rule, punctuation and connectives against the author's baseline, edit residue,
chat leftovers) and the list of what is not a tell, which keeps the pass from
gutting good prose. Do not restate it here.

**Procedure.** Load `/deai-latex` in embedded mode before the first ¶ of a
conversation, and again when its catalogue is no longer in this window; on later
paragraphs apply the catalogue already here. Its script counts marks and compares
wording, which covers part of step 1 and step 5 only: the audit itself is your
three readings of the ¶ (words, sentences, whole ¶), on the original and again on
the revised ¶. Apply it to this
paragraph yourself — invoking a skill loads its instructions into your own
context, so this is you doing the work, not a call that hands back a result.
Record each finding with its family and the phrase that triggered it, and each
dismissed candidate with its reason.
Those phrases are the evidence; a tally or a clean script report is not. Done
when: the 6. line names the baseline (or "none") and gives, for each of the three
readings, its findings and dismissed candidates or the words "no candidate".

**Clustering.** A single em dash is nothing, but em dashes plus a forced triple
plus an unsupported booster inside one sentence is a confession. Judge whether the hits pile into the
same sentence or scatter across the paragraph, not how many there are.

**Guardrail.** `/deai-latex`'s adjudication step decides which candidates are
findings; a pattern that reads clearly in context is dismissed there, not here.
Its limits on merging and reordering sentences bind de-AI fixes only; a Check 3a
fix may do both.

### 7. Section-Specific Rules

Apply the rules for the identified section type. Read the applicable section's
subsection in `references/section-rules.md` plus the two *(all sections)*
subsections at its end (Footnotes; Number, Unit, and Date Formatting) — not the
rest of the file.

Key patterns: Abstract (no bare symbols, no jargon, self-contained), Intro
(progressive: problem→challenge→positioning; the gap names its methods), Related Work (one dimension/¶,
gap at end), Method (definition→equation→interpretation), Experiments
(claim-first, not number-first), Discussion (insight-first, no unmarked
speculation), Conclusion (short, no problem restatement at S1).

### 8. Claim-Evidence Alignment

Every strong claim needs support within or near the paragraph. Check:
- "X outperforms Y" → table/figure ref or inline number
- "significantly improves" → quantified, not just the word
- "X is the first/novel" → citation gap or novelty argument
- "all / every / never / none / each / existing methods" → test it against the
  paragraph's own examples first, then against each cited work, using the
  paper's own comparison table or Related Work when the cited source is
  unavailable; one example that breaks it is a contradiction the reader sees on
  first read. A class the sentence describes ("differentiable allocators") must
  exclude the method the paper proposes; when it includes it, the sentence is
  false as written
- "increasingly / growing / more and more" → evidence of change over time; a
  list of instances shows only that the thing exists

**Evidence pointers**: open the table, figure, or section a sentence points to
and find the cells that carry the claim, since a reader who follows the pointer
and finds an empty cell stops trusting the sentence. Recount every "N of M"
from those cells by the criterion the sentence states.

**Unstated strength**: with the table open, check whether the same comparison
also wins on a further metric or in more settings than the text says. Offer
such a result under `Decisions for the author:`, with the settings where it
fails.

**Boundaries**: a claim is as wide as its evidence. Its boundary is the scope
words that make the sentence true ("optimal for this surrogate", "on WT2 in
every seed"), stated once, inside the claim. A sentence the evidence supports
for one model, setting, or metric but states generally is unscoped: add the
scope words. A number whose model, setting, metric, or aggregation the reader
cannot tell from its sentence and ¶ is a finding; when it is attached to the
wrong one, the Anchors rate it.

Everything beyond that writes for an anticipated reviewer instead of the
reader: a sentence on what the result does not show ("does not establish", "we
do not claim"), a doubt the evidence does not raise, a generic scope ("in the
evaluated settings"), "should be read as X rather than Y", a qualifier that
repeats a scope the ¶ already states, an unfavourable side result the claim's scope already excludes,
or an untested explanation attached to one. Such a boundary leaves the reader's
understanding unchanged and lowers their confidence in a result the evidence
supports. Test each boundary by deleting it. If the claim it qualifies stays
true on the paper's evidence, the boundary is defensive: delete it. If that
claim becomes false, the boundary is part of the claim: fold it into the
claim's scope words, once in the reader's view. Dropping a reported result is the author's call:
the F-line names the result. A Limitations ¶ states grounded limits by design
and is exempt.

**Refutable claims** ([SPJ](https://simon.peytonjones.org/great-research-paper/)):
a claim must be specific enough that a reader can tell whether it is true.

**Narrative arc**: if S1 frames a question, the paragraph must answer it by
the final sentence. A question posed for later (an Introduction's research
questions) instead names, or is answered by, the contribution item or section
that answers it.

**Baseline accuracy**: verify descriptions of other methods against the cited
paper when it is available; otherwise report "Needs verification — cited source
unavailable" (do not flag as unsupported). Each citation sits on the category
or adjective it supports: one citation list shared by several adjectives leaves
the reader unable to map them; once split, each assignment must match the
paper's own description of that work.

### 9. Formula Rigor (Method/Appendix only)

Symbol hygiene (defined near first use, no dual meanings, consistent
subscripts), dimensional consistency of the formulas (units named in prose are
Check 1's Wording), completeness (explicit min/sum/domain),
notation consistency with rest of paper.

Skip for non-technical sections.

## Output Format

Every audit gets one format; the report on applying approved edits is the one
exception (Procedure step 5). Read `references/audit-format.md` and emit its
template, every labelled line included: decisions, structure, one block per
sentence, the nine check lines, the revised ¶ with its re-audit ledger, the
F-lines, and the summary. Write the content in the user's language and keep the
labels as they are. The request's wording changes only the order: when the user
asks to change the text (改, 帮我改, 改一下, rewrite, fix, polish), the revised ¶
comes right after the decisions, and its re-audit ledger stays after the check lines.

The output opens with `Decisions for the author:`, a numbered list of what only
the author can settle or supply, each with your recommendation, or `none`. A
result added or dropped, a claim widened or narrowed, a missing fact, and
anything still open from earlier turns on this text go here, the most
consequential first; wording fixes stay in the F-lines, and a Needs-verification
item stays in its check line unless a Revised text or the ¶'s main claim depends on it. An author who
has to dig for the question answers late or answers the wrong one.

The F-lines have this form, and the summary line counts them:

```
F1 [BLOCKING / MAJOR / MINOR] (Checks _, _): [the defect, one line]
Finding summary: N Blocking / N Major / N Minor
```

The output closes with `Added facts:` followed by `none`, or by each statement
about a cited work, a number, or a mechanism that a Revised text makes and the
supplied text does not, so the author can verify it.

See `references/examples.md` for good vs bad audit examples.

## After the Audit: Handoff

- **De-AI escalation**: Check 6 already runs `/deai-latex` on this paragraph. If
  the tells cluster across 2+ paragraphs, the problem is the section rather than
  the paragraph — recommend a full-section `/deai-latex` pass.
- **Reflow**: if a rewrite changed length in a page-capped or near-final paper,
  build a temporary copy with the Revised text and report where the body ends,
  or recommend a rebuild when you cannot. A length change reflows every later page.
- **Figure/table issues**: if Check 8 reveals claim-data mismatches involving
  figures, recommend `/figure-audit` for a visual inspection.
- **Full-paper sweep**: if multiple paragraphs have Blocking issues, suggest
  `/paper-presubmit-audit` for a holistic pass.

Do not auto-invoke other skills. Present findings, let the user decide.

## Reference Files

- `references/audit-format.md` — the output template, the sentence block, the re-audit ledger, and the label rules
- `references/writing-philosophy.md` — the eleven principles behind the checks, with academic sources
- `references/section-rules.md` — detailed per-section conventions (Abstract, Intro, Method, etc.)
- `references/examples.md` — good vs bad audit examples with severity labels
