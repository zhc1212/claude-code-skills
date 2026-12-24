# Response Playbook

## Concern-to-Response Patterns

### Decision blocker

Lead with the answer and strongest comparable evidence.

```text
Concern: the baseline comparison is unfair.
Response: We reran A and B with the same data, rank, selection rule, and compute
budget. A obtains X and B obtains Y. We will replace Table 3 with this matched
comparison. This resolves the protocol mismatch; performance outside this budget
remains untested.
```

If no fair control exists, say so and narrow the claim. Do not substitute an
adjacent experiment.

### Misunderstanding

Point to the exact evidence, then explain why it answers the concern.

```text
Table 4 already reports this ablation under the same seed and data contract; the
relevant rows are A and B. We will move this comparison into the main text and
state the contract explicitly.
```

Do not imply reviewer negligence.

### Repairable presentation issue

State the exact change and location.

```text
We will define rho before Eq. 2 and use that symbol consistently in Secs. 3-5.
```

Avoid “we will improve clarity.”

### Scope extension

Separate the requested question from the paper’s question while addressing the
underlying risk.

```text
Instruction tuning tests post-compression task adaptation, whereas our current
claim concerns task-agnostic compression fidelity. Our held-out diagnostic shows
X, but instruction following remains unvalidated and will be stated as a
limitation.
```

## AC-Facing Summary

Use four moves:

1. identify the two or three shared blockers;
2. give the decisive evidence with matched-contract details;
3. state the surviving central claim;
4. state the most important unresolved boundary.

Do not open with praise alone, a list of reviewer IDs, or a long apology.

## Tables and Numbers

Use a compact table when prose would require readers to remember multiple
settings or metric triples. Good candidates include matched baselines,
multi-seed controls, data-budget sweeps, level-wise results, and per-architecture
runtime.

Rules:

- put the reviewer-relevant comparison first;
- use the same metric order and precision across rows;
- state what is held fixed immediately before or after the table;
- keep a table to the minimum rows and columns needed for the decision;
- never place protocol-incomparable rows in one apparently matched table;
- explain the result after the table; numbers do not replace interpretation;
- check the rendered Preview, mobile-width readability, and comment character
  limit before posting.

If Markdown is unavailable, use a plain-text table with short columns. A
text-only rule does not itself prohibit textual tables, but venue-specific rules
control the final format.

## Novelty Response

Do not claim novelty by listing components. Explain:

1. what prior work optimizes or assumes;
2. what scope, constraint, or failure mode differs;
3. why that difference changes the scientific question;
4. which controlled evidence supports the distinction; and
5. where the manuscript comparison will be added.

When evidence breadth has narrowed, narrow novelty breadth too.

## Negative and Mixed Results

Report what the result rules out. Examples:

- “This does not support reasoning preservation at this compression level.”
- “The direction repeats, but the effect size varies substantially.”
- “The diagnostic is consistent with the mechanism but does not establish
  causality.”

Do not hide negative evidence, but do not promote a confounded pilot into a
formal result merely to appear complete.

## Material Corrections

Choose prominence by impact, not embarrassment:

- Global claim or multiple reviewer judgments affected: disclose in the general
  comment before relying on replacement evidence.
- One table annotation or local attribution affected: correct it in the
  corresponding reviewer response and record the manuscript action.
- Uncertain provenance: stop using the number until resolved; do not phrase the
  uncertainty as a confirmed error or confirmed result.

## Tone

Preferred:

- “The matched control shows...”
- “We clarify that...”
- “This resolves X but leaves Y open.”
- “We will replace Table 2 with...”

Avoid:

- repeated “We agree” or “We apologize”;
- “the reviewer misunderstood”;
- “obviously,” “clearly,” or score-oriented language;
- internal labels such as canonical, promoted, hash-bound, failed closed, or
  citation-allowed unless technically necessary for the reviewer;
- defensive phrases such as “this refines rather than changes our claim.”

## Final Skeptical Questions

- Is every comparison actually matched on the fields named in prose?
- Does “seed sensitivity” isolate the stated seed source?
- Was the checkpoint selected without held-out test data?
- Does a geometry diagnostic link to the exact training trajectory?
- Are PPL gains being extrapolated to downstream ability?
- Is a hardware/runtime claim measured on identified hardware and full scope?
- Does a new experiment answer the reviewer’s question or a nearby easier one?
- Is every “we will” action approved, concrete, and locatable?
