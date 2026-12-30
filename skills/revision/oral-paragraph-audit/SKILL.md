---
name: oral-paragraph-audit
description: "Audits or rewrites one to several paragraphs of an ML/NLP paper draft against the top-venue ('oral') prose bar: sentence clarity, transitions, paragraph structure, consistency with the rest of the paper, and claim–evidence boundaries. Use when the user asks to check a paper paragraph or whether it reads well or flows (检查一下这段, 帮我看看这段写的怎么样, 一句一句看, 衔接顺不顺, audit or review this paragraph), or to rewrite one (帮我改段落, 改一下这段); to check the whole body of a written paper for repetition, order and buried results (正文整体看一下, 重复); or to place a new result in a written paper. Not for grammar-only proofreading, translation, whole-paper outlining, full-section drafting, abstract/intro structure (abstract-intro-audit), or a whole-paper defensive-writing sweep (defensive-writing-sweep)."
---

# Oral-Level Paragraph Audit

Audit a paper paragraph against the oral bar: a reader understands every
sentence on first read, with no re-reading, looking back, or guessing.

## Scope

Audit one paragraph, or several paragraphs in turn. Checks 4 and 5 read the
other paragraphs and sections as context; when auditing a paragraph from a
file, read the paragraphs before and after it.

**Minimal-change rule**: prefer the smallest edit that fixes the issue. When a fix changes the
paragraph count or a heading, show it as `Restructure (proposal):` an old → new outline, and
keep each Revised text within the current paragraph.

**Editorial judgment**: the rules on organization and wording (Checks 1–4 and 7) are strong
defaults. Before flagging a departure, name what the reader would misunderstand, have to recover,
or fail to notice. A departure that serves the argument better stays, with the reason (Procedure
step 2). Truth, the bounds of the evidence, the point in S1 (Check 3a), and what the author has
asked for stay binding.

**Section pass**: a ¶ audit takes the ¶'s existence, place, and length as given, so it
cannot see a section whose setup outweighs its findings, a ¶ that no claim needs, or a
reason that comes last. Before the first ¶ audit in a section, even when the request
names one ¶, and after the section's last ¶ is revised, run `references/section-pass.md`
on the whole section. Skip it only when nothing but the ¶ was supplied.

**Paper pass**: a section audit cannot see that another section already makes the point. Run
`references/paper-pass.md` when the request covers more than one section, and before a new
result enters a written paper, whichever skill writes the text. A request about the body as a
whole gets the Paper pass and the Section passes; ¶ audits follow for the ¶s the author picks.

**Standard check**: every request for a ¶ gets the full Procedure, whatever its wording.
Every check shows its work. A pass names what was assessed ("Claims: no strong claim
detected; assessed S1–S3. OK"); a bare "OK" is a failed audit. A check that does not
apply says "skipped" and why. A quick look (Edge Cases) shortens the report only.

## Procedure

1. Write the Section role line and settle Check 3a before reading for sentences:
   a ¶ whose sentences all pass can still be built wrong, and sentence fixes on
   a wrong structure are thrown away. Then take the sentences one at a time, in
   order: first whether the sentence is true as written (Checks 8 and 9, the `True` line,
   from sources you opened), then whether it earns its place (3b), then how it reads (1 and 2).
   Finish the remaining checks.
   Done when: every sentence has its own block, and all nine checks have a line.
2. Classify every finding by the Severity section below. A candidate you noticed and let
   pass goes on its sentence's `Checked` line with the reason in a few words. A sentence that
   another reader calls false gets an F-line until the source settles it, also when they marked the
   point optional; a fix taken in part leaves the F-line open for the rest.
3. Provide replacement text with reasoning for Blocking and Major issues. Every
   Minor issue gets at least a one-line note. Build every Revised text only from facts in the supplied
   text and in sources you read; a fact the fix needs but the text lacks goes
   in as `[fill: what is needed]`. Keep what the text supplies: a `[fill]`
   stands only for a missing fact, never for content the text already has.
4. For every result a Revised text states or rewords, compare with the source each part that
   applies: quantity and unit, metric, baseline, denominator (a share *of what*), scope, and
   aggregation (a mean of losses is not a ratio of mean perplexities). The digits can stay
   right while the claim changes: "80% of the loss gain" is not "80% of the drop in
   perplexity", and no script sees it. A part that no source you read gives stays open inside
   the text as `[fill: …]`; a note after the text does not repair it.
   Then check every Revised text against its Original before output: no claim,
   mechanism, cause, or scope that neither the paragraph nor a source you read
   gives; no boundary the claim does not need (Check 8, Boundaries); the same
   negations, except those in a deleted boundary or in a sentence moved to another ¶; each number, citation, and
   macro still attached to its noun, and each verb and object to its subject and stage (a phrase moved
   to another subject is a new claim, and `compare` shows no new word). When a Revised text replaces a whole sentence or more, write
   the Original and the final Revised to temp files, run `python3 <this skill's
   directory>/../deai-latex/scripts/audit_style.py compare ORIGINAL REVISED`,
   and resolve each difference, each count that rose, and each review signal; rerun it after any change. A
   flagged item may stay when it comes from a source you opened (then list it
   under `Added facts:`) or when the text already states it elsewhere.
   A statement that fails the check becomes `[fill: …]`.
   Then re-audit the whole revised ¶ as if another author had submitted it, also when a
   reviewer's comment or a page limit asked for the change: all
   nine checks again, 3a first, every sentence and its neighbours, unchanged ones
   included. Fix what this finds and repeat until nothing new appears. A rewrite
   brings defects of its own, length among them: a Revised ¶ longer than its Original, or
   than it was before the first edit of this conversation (`scripts/round_check.py`),
   needs an F-line that names the missing fact the words carry (an abstract may not grow:
   `references/section-rules.md`). Before a Revised text adds a
   sentence, search the other sections for its point; when one argues it in full, a clause or a
   pointer is enough, also when a reader asked for it here. Done when: the output
   carries the re-audit ledger of the revised ¶ (`references/audit-format.md`).
5. Whenever you apply Revised texts to a file, in this turn or after the
   author approves them later, first copy the paper's `.tex` files to a temp directory, once per
   conversation (`scripts/round_check.py` compares with this copy). Then read the ¶ back from the file and recheck before
   reporting. The `compare` report covers protected spans and new content words only; it
   cannot see a lost blank line, a subject–verb gap that grew, or an anaphor
   that now binds to the wrong sentence. Done when: every changed sentence and
   the sentence on each side of it re-pass Checks 1–4; every sentence a clause
   was moved or deleted *out of* still holds for each item it describes; text
   moved *into* another paragraph keeps its numbers, scope, and conditions and
   relates to that paragraph's S1; every acronym expansion, definition, and
   citation the edit deleted still stands where the paper first needs it (grep
   the source); the sentences that make the same claim elsewhere (abstract,
   introduction, contributions, captions, conclusion) agree with the edited one in words of their own
   (overlap, Check 5c), and any that share its defect are listed as siblings; and the blank lines
   around the edited span match the original. A regression gets its own F-line.
   When the applied text differs from the text last re-audited, repeat the step-4
   re-audit and print its ledger.
   Report in the applied-edit format of `references/audit-format.md`, which ends on
   the `Recheck:` line; a report without that line has skipped the step.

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

**Severity test**: rate what leaving the text unchanged costs the reader, not the size of
the fix. A Major must name what the reader would misread or fail to find; when you cannot
name it, the finding is Minor, whatever the table or a reference file says. A one-word fix
is Major when the word changes the claim or the computation: a wrong scientific statement
outranks a gap in the argument, that a structural fault, and that a matter of style.

**Calibration**: an evidence-backed PASS is a successful audit result. A clean paragraph ends with `0 Blocking /
0 Major` plus the evidence lines. A missing citation for a background technique
is a finding only when the text claims novelty or priority (Check 8).

**Defaults by check.** The row of the check gives the default, and the severity test
decides. A case the table does not list, and a number-first opening the reader can
map to a claim, are rated by the test alone.

| Check | Blocking | Major | Minor |
|---|---|---|---|
| Section role | a ¶ that does another section's job; a `\paragraph{}` heading naming a job the body does not do | | |
| Section pass | | support other than the setup, or a part without a main claim, that stands before the parts carrying the paper's claims; support that outweighs them; a part that no claim uses; a central reason stated after the machinery it justifies, or nowhere; a point told three times; a display, theorem, or condition list the body never uses; a property claimed as the paper's own that another section attributes to prior work too | a point told twice |
| Paper pass | | a claim argued in full in two sections; a result that explains the main claim and that neither its heading nor the S1 of its ¶ names; a body order that differs from the abstract's; a part that answers two questions and whose heading names one | a line that repeats a claim in a place that does not need it; a part that answers two questions its heading names; such a result when its heading or S1 names it, and its place, the opening, or the conclusion falls short; a conclusion over the length in `references/section-rules.md` |
| 1 Sentence | | a misreading that changes the claim or the computation; a hidden premise the paper later contradicts or a later ¶ relies on | other reorder, load, wording, referent, and hidden-premise findings |
| 2 Transitions | | a connector masking a genuine gap; a baseline or metric that changes between result sentences without the text saying so | a slot of the comparison frame missing where the reader needs it, but easy to guess |
| 3a Structure | | the ¶'s point in a later sentence than S1; an overview ¶ that leaves out a part or takes the parts in another order; a sentence with no relation to S1; two messages in one ¶; an empty final sentence | an S1 that states the point but under-scopes a later step |
| 3b Density | | a sentence that is echo or filler | a filler phrase inside a sentence that earns its place |
| 4 ¶ bridge | | consecutive ¶s that read as a list; a gap or claim resting on a premise no earlier ¶ states | |
| 5a Consistency | | a word whose two senses change a number's object; a quantity that is not the one its definition counts | a word with two senses in the reader's view |
| 5b First use | | a term the reader cannot resolve anywhere in the paper; a lost citation for borrowed work | a term defined only after this ¶ uses it |
| 5c Placement | | an argument of several sentences that another section already states | a repeated sentence; 12 or more words in a row shared with the abstract |
| 6 De-AI | | hits that cluster in one sentence | isolated hits |
| 7 Section | an Experiments or Discussion ¶ that opens on numbers whose metric or claim the reader cannot tell | an Introduction gap ¶ that faults unnamed methods ("some … others") or carries the paper's own result numbers; an analysis ¶ that never says what its finding means for the paper's claim; a Limitations ¶ of setup facts that says nowhere what they limit | a Conclusion that closes on a weaker finding than one it could close on |
| 8 Claims | a strong claim the supplied text neither supports nor scopes ("outperforms all", "significantly", "the primary cause"), or one whose only evidence is an absent or pending cell | an evidence pointer to cells that are absent, pending, or show another quantity, when other evidence still carries the claim; a class that includes the paper's own method; a general claim whose cases all involve one method, setting, or pair that it does not name; a citation assigned to the wrong category; a standalone defensive boundary, or one that retreats from a supported claim | one citation list shared by several adjectives; a redundant qualifier inside a correct sentence |
| 9 Formulas | a symbol undefined at first use or carrying two meanings | an ambiguity that changes what is computed (a dimension that does not match its use, an unstated domain or constraint that alters the result); a mechanism claim that its formula or description does not bear out, or a contrast with an X that has the property too | a convention or wording the reader can resolve from context (factor orientation, sum vs. mean normalization); a definition stated twice; a symbol the paper does not need |

**Anchors**:
| Case | Severity |
|---|---|
| A dropped "not", a wrong dimension, a number attached to the wrong model, setting, or aggregation (a range across settings readable as a range across seeds) | Major or Blocking, though the fix is one word |
| "reducing the error from A to B" where A and B are different objectives | Major: it claims a drop that nobody measured (Check 9) |
| A claim unscoped in S1 that later sentences of the ¶ narrow | Minor |
| A detail the ¶ lacks that another part of the paper may give (seed, split, harness) | Needs verification (Edge Cases), not a finding |
| A clear, correct paragraph | 0 Blocking / 0 Major, with the evidence lines |

## Edge Cases

- **Unavailable evidence (uniform policy)**: when a claim references a table,
  figure, cited paper, or other-section content you cannot access, mark as
  "Needs verification — [source] not available" rather than flagging as
  unsupported. Reserve "unsupported" for claims the *supplied text* fails to
  back. The same holds for a detail the ¶ omits that a part of the paper you
  have not read may give, unless a check asks for it in the ¶ itself; once that part is read and lacks it, it is a finding.
- **Light review**: if the user asks for a quick look ("快速看一下", "top issues
  only"), run all checks but present only the top 3 highest-severity findings.
- **Long excerpts (>5 paragraphs)** whose ¶s are to be audited: audit every paragraph, then
  run Check 5 once over the whole excerpt. When output limits stop you, say exactly which
  paragraphs and checks remain unaudited.

## The Checks

### Section role (before Check 1)

A ¶ is judged by where it stands. Name the section type (infer it if unstated), the
section's structure, the ¶'s position in it, and the claim of the paper it serves; then
read what that position asks for in `references/section-rules.md`. The position selects
Check 7's rules and the exceptions in Check 3a. Flag a ¶ that does another position's job
(a Method mechanism inside Related Work, a result in the Introduction's opening), and a
`\paragraph{}` heading that names a job the body does not do.

### 1. Sentence

Within each sentence:
- **Subject–verb gap**: report the largest gap between a main subject's head
  noun and its verb. A gap is a finding when the reader has to go back for the
  subject, or takes a noun in the gap for it; test every gap over seven words. For a coordinated
  subject, count from the first conjunct's head noun; for a clause as subject
  ("What the cache saves is …"), from its first word.
- **Nesting**: a finding when an inserted layer makes the reader lose the noun whose verb is still
  to come ("…, charging pages by a packed index, which, unlike a linked one, lets …"). Move the
  layer to the end or cut it; layers that each close before the next one opens are fine.
- **Joined parts**: "X does A, and Y does B" lists two parts of a design. When the paper
  makes one use the other, that sentence or an earlier one of the ¶ says which uses which.
- **Inner cause**: for "so", "because", or "therefore" inside a sentence, take the reason away.
  When the consequence still stands, the link is wrong: "routes differ in length, so each bus
  needs a battery" (it needs one on equal routes too; its own battery size is what follows).
- **Load**: name the questions the sentence answers (does it win, by how much, where, at what
  cost). It is a finding when the question changes inside the sentence and the reader has to go
  back for the first answer: "it beats the timetable at all nine depots, by 2–9% in summer and
  8–15% in winter, with half the chargers". Split at the change. Two comparisons on different metrics
  split too, unless their contrast is the point ("fewer delays, but more battery wear"). Length
  alone, or a count of facts, is no finding.
- **Stress position**: the sentence end carries its new information. Flag an
  end that holds old information, a bare citation tail, or a modifier attached
  to the wrong noun.
- **"this"**: with a noun ("this bound") whenever it could point to more than one thing.
- **Wording**: the verb fits its object ("score weights *with* proxies" is a stretch; "rank
  by a proxy computed on weights" is not), and the subject is the thing that does it, with no
  qualifiers that cancel ("the timetable alone, with retrained drivers, cuts delays": the
  drivers running it cut them, and "alone" denies "with"); no content word appears twice in one sentence
  ("differentiable gates make the loss differentiable"), unless it is a term that a synonym
  would blur; a quantity named in prose carries the right unit ("rank shares that sum to the
  parameter budget" adds ranks to parameters — a wrong dimension, rated by the Anchors);
  every phrase parses one way on first read ("what training during warm-up gains" first
  reads as "warm-up gains").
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

Name the relation of every S(n)→S(n+1) pair; each unnamed pair is a skipped check.
Use only these nine labels, which Check 3a also uses: **Setup, Evidence, Mechanism,
Cause, Consequence, Refinement, Extension, Contrast, Limitation**.

**Topic position**: S(n+1) opens on information the reader already has,
usually what S(n) ended on. A cited work named as an instance of a category S1
introduced counts as known. When S(n+1) opens on new material and the link to
S(n) arrives later, flag it and move the linking phrase to the front.

**Comparison frame**: for each result sentence, findings about prior choices included, fill the
`compares` field: what is compared with what, on which metric and unit, in which settings. A slot
that applies and that neither the sentence nor an earlier one of the ¶ fills is a finding, also
when the reader can guess it ("leads all methods on SQuAD" names no metric); an absolute result
needs no baseline, and a ratio no unit; a cost (memory, time, energy) needs the reference that shows its
size, when the paper has one. A sentence that changes one of these
names the new one before its verb, and one that changes two names both there: "On
German error, it is better than no augmentation" announces the metric and slips
the new baseline in after the verb.
The control behind the paper's main comparison gets its own sentence
before its first number; in an abstract, its first mention may be a phrase of that sentence:
before the verb when it replaces an earlier baseline, else on either side of the number.

**Gap-masking connectors**: Furthermore, Additionally, Moreover, In addition
assert a relation without naming it. Remove the connector and read the pair:
if the relation is real, replace the connector with it; if not, the sentences
need restructuring.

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
  S1 is the one claim of the whole section. After it come the parts in their order,
  each with what it does for the claim, normally one sentence per part. Two parts may
  share a sentence when it says what each does and how one feeds the other ("a map
  turns logits into ranks (§2.2), and gates at these ranks carry the gradient (§2.3)").
  Write the map (§2.1 → S2, §2.2 → S3, …). A part whose job the reader cannot find, a
  different order, or a sentence without a part is a finding; the Method's opening also
  gives the input and output.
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

Three positions have another shape (`references/section-rules.md`). In an abstract, an Introduction
challenge ¶, and a Related Work ¶, S1 names the problem or the dimension, and the ¶ ends on the
result, the gap, or the positioning. Dataset/Setup and Limitations paragraphs may enumerate: S1 need not state a claim, and
Step D is relaxed. A contribution list is audited
item by item: the bold title is that item's S1, Step C applies to the
item, and the title covers every sentence under it.

**3b Density.** Tag every sentence `+new` (adds information), `=echo`
(restates an earlier sentence), or `~filler` (adds nothing). A sentence earns
its place by advancing the argument, introducing evidence, or specifying a
mechanism; one that does none is deletable. Red flags:
- Boilerplate formalisms (move to the appendix)
- **Mechanical signposts**: "In what follows…", "Having established X, we now
  turn to Y", "This section discusses…", "This raises the question of…" —
  they narrate the paper's structure instead of advancing the argument
- **Throat-clearing**: "It is important to note that…"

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
sections use, and report each mismatch. Do the same for every quantity it says is met, held,
or saved (budget, cost, size, steps): open its definition and compare what that counts, and in
which unit, with what the sentence says (a "memory limit" that the method counts in pages and
only the export in bytes). When the paper counts it both ways, open both and name the one for
which the sentence is true.

**5b First use** (runs when other sections are supplied, or when the paragraph
came from a file, in which case grep the source): for each acronym, say where
the paper first spells it out, for each coined name, where the paper first
defines it, and for each symbol or clipped term in a non-technical section ("ρ"
or "pre-clip" in an Introduction), where it is defined. A sentence that uses the acronym without its expansion does not
spell it out. Flag a term never spelled out or defined, or one defined only
after this paragraph uses it.

**5c Placement.** Each sentence has one right place in the paper. Flag a
sentence that belongs at another position (`references/section-rules.md`).
When other sections are supplied or the paragraph came from a file, also flag
a sentence or argument that another section already states: name both
locations and keep the copy where the claim does its work. An Introduction
preview, a contribution or findings list, a Limitations item that says what follows from the fact, a Conclusion that restates
the argument in a sentence, the credit beside a shared property, and a line the
argument breaks without are not repeats (`references/paper-pass.md`, question 1), as long as the wording is new. For the
Introduction and the Conclusion, run `python3 <this skill's directory>/scripts/round_check.py MAIN.tex "SECTION"` and give the
longest run of words shared with the abstract: 12 or more are a finding.

### 6. De-AI Pass (delegated)

`/deai-latex` owns the pattern catalogue and the list of what is not a tell. Load it in embedded mode before the first ¶
of a conversation, and again when its catalogue is no longer in this window. Its
script only counts marks and compares wording; the audit is your own three readings
of the ¶ (words, sentences, whole ¶), on the original and again on the revised ¶.

Record each finding with its family and triggering phrase, and each dismissed
candidate with its reason: those phrases are the evidence, not a tally or a clean
script report. Done when: the 6. line names the baseline (or "none") and gives, for
each of the three readings, its findings and dismissed candidates or the words "no
candidate".

**Guardrail.** `/deai-latex`'s adjudication step decides which candidates are
findings. Its limits on merging and reordering sentences bind de-AI fixes only; a
Check 3a fix may do both.

### 7. Section-Specific Rules

Apply the rules of the ¶'s position from `references/section-rules.md`, plus the two
*(all sections)* subsections at its end.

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
and find the cells that carry the claim. Recount every "N of M"
from those cells by the criterion the sentence states.

**What else the table shows**: with it open, read the same comparison across every metric,
setting, and seed. A win beyond what the text says goes under `Decisions for the author:`, with the
settings where it fails. Where the gain disappears or reverses, sort the case. It breaks a claim of the
text: a finding. It holds across seeds or settings and changes how a user would read the result: one
line under `Decisions for the author:`, as a candidate for the Limitations, and into a Revised text only
when the author agrees. A scattered loss outside the claim's scope: leave it.

**Boundaries**: a claim is as wide as its evidence. Its boundary is the scope
words that make the sentence true ("optimal for this surrogate", "on WT2 in
every seed"), stated once, inside the claim. A sentence the evidence supports
for one model, setting, or metric but states generally is unscoped: add the
scope words. So is a general claim whose cases all involve one method, setting, or pair:
leave that one out, and if no case remains, the claim names it ("quantization breaks long
prompts" becomes "2-bit quantization …" when only the 2-bit models fail). A number whose model, setting, metric, or aggregation the reader
cannot tell from its sentence and ¶ is a finding; when it is attached to the
wrong one, the Anchors rate it.

Everything beyond that writes for an anticipated reviewer instead of the
reader: a sentence on what the result does not show ("does not establish", "we
do not claim"), a doubt the evidence does not raise, a generic scope ("in the
evaluated settings"), "should be read as X rather than Y", a qualifier that
repeats a scope the ¶ already states, an isolated unfavourable cell the claim's scope already excludes,
or an untested explanation attached to one. Test each boundary by deleting it. If the claim it qualifies stays
true on the paper's evidence, the boundary is defensive: delete it. If that
claim becomes false, the boundary is part of the claim: fold it into the
claim's scope words, once in the reader's view. A reported result that is worse in every setting stays, and
dropping or moving any reported result is the author's call: the F-line names it. A Limitations ¶ states grounded limits
and is exempt.

**Refutable claims**: a claim must be specific enough that a reader can tell whether it is true. A sentence on
what something fails to show says what it does show: "the pilot survey does not reveal the
shift" becomes "the pilot survey ranks the routes as the full one does, and both miss the shift".

**Narrative arc**: if S1 frames a question, the paragraph must answer it by
the final sentence. A question posed for later (an Introduction's research
questions) instead names, or is answered by, the contribution item or section
that answers it.

**Baseline accuracy**: verify descriptions of other methods against the cited
paper when it is available (else Edge Cases, Unavailable evidence). Each citation sits on the category
or adjective it supports: one citation list shared by several adjectives leaves
the reader unable to map them; once split, each assignment must match the
paper's own description of that work.

### 9. Formula Rigor

**Symbols (delegated).** `/notation-audit` owns the symbol rules: defined
before use, defined once, one meaning, none the paper does not need. Load it in
embedded mode once per conversation and apply it to every symbol the ¶ uses, at
every line of the paper that uses it. A definition repeated two subsections
later, or a symbol no later line needs, is invisible from inside the ¶.

**Formulas.** Dimensional consistency (units named in prose are Check 1's
Wording) and completeness (explicit min/sum/domain). A sentence that reads a formula
claims only what the formula fixes: the sign of a gradient is not the direction of
the optimizer's step, and an upper bound is not a value.

**Mechanism claims.** A sentence that says in words what the method, its training, or its output does
(stores, computes, updates, removes, returns) is held to the formula, definition, or description it
summarizes, in every section; open that line and compare who acts, the operation, what it acts on, and the stage.
"The archive keeps only the index" is false when the search keeps the index and the archive the pages. "Unlike X, it does A"
claims two things, that the method does A and that X does not: open the definition of each.

Outside Method and Appendix, check the mechanism claims and skip the rest.

## Output Format

Every audit gets one format, with three exceptions: a quick look the user asks for (Edge
Cases, Light review), a request about the body as a whole, and the report on applying
approved edits (Procedure step 5). Read `references/audit-format.md` and emit its
template, every labelled line included. Write the content in the user's language and keep the
labels as they are. The request's wording changes only the order: when the user
asks to change the text (改, 帮我改, 改一下, rewrite, fix, polish), the revised ¶
comes right after the decisions, and its re-audit ledger stays after the check lines.

The output opens with `Decisions for the author:`, a numbered list of what only
the author can settle or supply, each with your recommendation, or `none`. A
result added or dropped, a claim widened or narrowed, a missing fact, a defect you
found and would leave in the text (with the reason), a wording chosen to save a line, and anything still open from
earlier turns on this text go here, the most
consequential first; other wording fixes stay in the F-lines, and a Needs-verification
item stays in its check line unless a Revised text or the ¶'s main claim depends on it.

## After the Audit: Handoff

- **De-AI escalation**: if the tells cluster across 2+ paragraphs, recommend a
  full-section `/deai-latex` pass.
- **Your own sentences**: you read a sentence you wrote for what you meant. Before new
  sentences go into the file, one subagent audits them (`references/section-pass.md`, last
  part). In a report without it, say that only their writer has checked them.
- **Fresh reader**: offer the author one independent reader (`references/section-pass.md`, last
  part) for an abstract at its first audit, and for a section once every ¶ of it has been
  revised in this conversation.
- **Reflow**: if a rewrite changed length in a page-capped or near-final paper,
  build a temporary copy with the Revised text and report where the body ends,
  or recommend a rebuild when you cannot. A length change reflows every later page.
- **Full-paper sweep**: if multiple paragraphs have Blocking issues, suggest
  `/paper-presubmit-audit` for a holistic pass.

Beyond the two skills that Checks 6 and 9 load, do not auto-invoke others.

## Further Reference

- `references/writing-philosophy.md` — the eleven principles behind the checks, with academic sources
- `references/examples.md` — good vs bad audit examples with severity labels
