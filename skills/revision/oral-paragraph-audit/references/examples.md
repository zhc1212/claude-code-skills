# Audit Examples

## Contents
- Good Audit: Experiments paragraph (full template)
- Good Audit: overview paragraph (structure first)
- Good Audit: Method paragraph with a formula (check lines)
- Bad Audit

## Good Audit: Experiments paragraph (full template)

Input:
> "42.1 drops to 19.1 after block optimization and 11.4 after full-model optimization.
> The gains are robust across five architectures. This demonstrates the effectiveness
> of our approach."

```
Decisions for the author:
1. Supply the metric and the table behind 42.1 → 19.1 → 11.4: F1 and F3 need both.

Section pass: skipped: only the ¶ was supplied

Paper pass: skipped: the request covers one section, and no new result enters
New result: none

¶ Experiments / Overall Performance

Section role: Experiments, claim→evidence — this ¶ serves as the opening claim. OK
Strengths: concrete numbers, clear progression across levels

3a. Structure:  point: "42.1 drops to 19.1 … and 11.4" at S1; S1: BLOCKING (F1): raw data, no claim;
                organization of S2 onward: claim→support; overview ¶: no; last sentence: MAJOR (F2): empty

S1
> 42.1 drops to 19.1 after block optimization and 11.4 after full-model optimization.
- Job: reports the result chain, but names no metric or claim; +new
- True: 42.1, 19.1, 11.4 → no table or metric supplied; Needs verification
- Checked: gap 0 words, "42.1" … "drops"; ends on "full-model optimization"; referents none; premise: what 42.1 measures; wording OK; compares three stages, metric and unit missing (F1); load: one question; symbols none; let pass none
- → S2: Extension; opens on "The gains", known from S1
- F1: the reader cannot tell what the numbers measure or show
- Revised: Each optimization level lowers [fill: metric]: from 42.1 to 19.1 after block optimization and to 11.4 after full-model optimization ([fill: table ref]).

S2
> The gains are robust across five architectures.
- Job: Extension, widens the scope to five architectures; +new
- True: "across five architectures" → no table supplied; missing evidence
- Checked: gap 0 words, "gains" … "are"; ends on "five architectures"; referents "The gains" → S1; premise none; wording "robust" has no measure; compares the same stages, on five architectures; load: one question; symbols none; let pass none
- → S3: Consequence, vacuous; opens on "This", no noun
- F3: "robust" is unsupported and unscoped
- Revised: The gains hold across five architectures ([fill: table ref]).

S3
> This demonstrates the effectiveness of our approach.
- Job: none, restates S1–S2 as praise; ~filler
- True: nothing to check: "effectiveness" is not refutable
- Checked: gap 0 words, "This" … "demonstrates"; ends on old information; referents "This" as a pronoun; premise none; wording vague; compares none; load: one question; symbols none; let pass none
- → next ¶: none
- F2: the sentence adds nothing a reader could check
- Revised: [delete]

 1. Sentence level: largest subject→verb gap 0 words (S1–S3); MAJOR (F2) at S3
 2. Transitions: 2 pairs named; MAJOR (F2) at S2→S3
3b. Density:    MAJOR (F2): S3 filler
 4. ¶ bridge:   skipped (no adjacent ¶)
5a. Consistency: within view: OK, "gains" keeps one sense; cross-section: skipped (single ¶, no other section)
5b. First use:  skipped (no other part of the paper)
5c. Placement:  S1–S2 OK; S3 belongs nowhere, MAJOR (F2); longest run shared with the abstract: not the Introduction or the Conclusion
 6. De-AI:      MAJOR (F2); baseline: none; words: dismissed "robust" (Tier 2, no other hit in S2); sentences: "demonstrates the effectiveness" (vague achievement, S3); ¶: no candidate
 7. Section:    BLOCKING (F1): an Experiments ¶ opens with a claim, not data
 8. Claims:     MAJOR (F3): "robust" has no table ref; MAJOR (F2): "effectiveness" is not refutable
 9. Formulas:   skipped (no formula)

Revised ¶: Each optimization level lowers [fill: metric]: from 42.1 to 19.1 after block optimization and to 11.4 after full-model optimization ([fill: table ref]). The gains hold across five architectures ([fill: table ref]).

Re-audit:
| S | Job (relation to S1) | Info | → next: relation; linking words | True (source opened); Checked (gap; end; referents; compares; load; symbols; let pass) |
|---|---|---|---|---|
| S1 | states that every level helps, with its numbers | +new | Extension; "The gains" | table [fill]; 1 word, "level" … "lowers"; ends on the last level; none; three stages on [fill]; one question; none; none |
| S2 | Extension: scope of the claim | +new | — | table [fill]; 0 words; ends on the scope; "The gains" → S1; the same stages, five architectures; one question; none; none |
Length: 26 → 23 words outside the [fill]s, from 26 before this conversation's first edit
3a: point at S1: "Each optimization level lowers …"; overview map: not an overview ¶. Checks 1–9 on the revised ¶: 1, 2, 3b, 5c, 6, 7 now OK, 8 waits for the two table refs; new findings: none

F1 BLOCKING (Checks 1, 3a, 7): S1 opens on data, not a claim.
   Why: the reader cannot tell what the numbers measure or what they show.
F2 MAJOR (Checks 1, 2, 3a, 3b, 5c, 6, 8): S3 restates S1–S2 and adds nothing.
   Why: the ¶ ends on a sentence that carries no checkable claim.
F3 MAJOR (Check 8): "robust" is unsupported and unscoped.
   Why: "hold" states what was measured, and the table ref supports it.

Finding summary: 1 Blocking / 2 Major / 0 Minor

Added facts: none
```

## Good Audit: overview paragraph (structure first)

The ¶ opens a section with four subsections: §3.1 Capacity, §3.2 Auction, §3.3
Training, §3.4 Rounding. Each sentence passes Checks 1 and 2, and the ¶ still fails.

Input:
> "Given a set of jobs and a reserve policy, TideSched assigns machines to every job in
> one pass. At each step, an auction (§3.2) turns learned bids into machine counts that
> meet the capacity C, the machines left after the reserve (§3.1). One latency loss trains
> the bids (§3.3). After training, we round the counts to integers (§3.4)."

Structure part:
```
3a. Structure:  point: "TideSched assigns machines to every job in one pass" at S1, behind two conditions;
                S1: MAJOR (F1): opens on conditions, and S2–S4 follow the clock instead of serving a claim;
                organization of S2 onward: progressive (steps of a procedure);
                overview ¶: §3.1 → the tail of S2, which does not say what it does; §3.2 → S2; §3.3 → S3;
                §3.4 → S4; MAJOR (F2): the job of §3.1 is missing, and it is cited after §3.2;
                last sentence: advances
```

Revised ¶, one claim and then the subsections in order:
> "TideSched assigns machines to every job of a set in one pass. A reserve policy leaves them
> a capacity C (§3.1). At each step, an auction turns learned bids into machine counts that
> meet this capacity (§3.2). One latency loss trains the bids (§3.3). After training, we
> round the counts to integers (§3.4)."

## Good Audit: Method paragraph with a formula (check lines)

Input:
> "The low-rank factors {A_j, B_j} are warm-started from L2 and updated end-to-end,
> while all other parameters remain frozen. The objective is min -∑ log p(x|...) where
> p is the compressed model's next-token probability computed with all weights W_j
> replaced by A_j B_j as the trainable variables."

Its two sentence blocks come before these lines:
```
 1. Sentence level: largest subject→verb gap S1 ("factors" … "are", 1 word); MINOR (F2) at S2
 2. Transitions: 1 pair named, Refinement via "The objective"; OK
3b. Density:    MINOR (F2): S2 tail "as the trainable variables" repeats S1
 4. ¶ bridge:   skipped (no adjacent ¶)
5a. Consistency: within view: OK, "factors" keeps one sense; cross-section: skipped (single ¶, no other section)
5b. First use:  skipped (no other part of the paper)
5c. Placement:  S1 "warm-started from L2" belongs in Experiments Setup, MAJOR (F1); S2 OK
 6. De-AI:      PASS; baseline: none; words: no candidate; sentences: no candidate; ¶: no candidate
 7. Section:    definition → equation → interpretation; OK
 8. Claims:     no empirical claim; assessed S1–S2; OK
 9. Formulas:   symbols: A_j, B_j → defined at S1; W_j, p → defined at S2; formulas: MINOR (F3): sum or mean over tokens is not stated; mechanism claims: S1 "updated end-to-end" → the objective's trainable variables, OK
```

## Bad Audit

```
¶ Experiments
Structure is fine.
S1 stays. S2 stays. S3: change "robust" to "hold".
 6. De-AI: PASS
```

The structure verdict quotes no point, "stays" carries no `True` or `Checked` line, the de-AI
line names no reading, and the revised ¶ was never audited. Name the exact sentence,
the exact words assessed, the exact problem, and the exact replacement.
