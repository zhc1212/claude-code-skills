---
name: academic-rebuttal
description: Build, audit, revise, or stress-test evidence-bound academic author responses and rebuttals for peer-reviewed papers. Use when handling reviewer comments, planning rebuttal experiments, writing an AC-facing summary, preparing per-reviewer replies, checking concern coverage, controlling claim scope, recording manuscript commitments, or validating a paste-ready response for ACL ARR, EMNLP, ACL, NeurIPS, ICML, ICLR, AAAI, or similar venues; also trigger for rebuttal, author response, reviewer response, 审稿意见, 回复审稿人, or rebuttal 实验规划 requests.
---

# Academic Rebuttal

Turn reviews, paper claims, and experiment artifacts into a response that can
change a decision without overstating the evidence.

## Start With the Decision Contract

Before drafting:

1. Verify the current venue rules from official sources: deadline, character or
   word limits, whether links/figures/tables are allowed, whether replies are
   threaded, and what new experiments are permitted.
2. Preserve the reviews verbatim. Never work only from a summary.
3. Identify the paper version, submission claims, tables, and available raw
   artifacts.
4. Choose the posting mode:
   - `single`: one consolidated response;
   - `threaded`: one self-contained response per reviewer;
   - `hybrid`: AC/general comment plus reviewer-specific replies.
5. Define success as a decision question, not “answer every sentence.”

When a reusable workspace is useful, run:

```bash
python "${CODEX_HOME:-$HOME/.codex}/skills/academic-rebuttal/scripts/init_rebuttal_workspace.py" \
  --root docs/rebuttal --reviewers R1 R2 R3 --mode hybrid
```

Read [workspace-contract.md](references/workspace-contract.md) before changing
the generated structure.

## Build the Evidence System

Create one atomic concern row for every weakness, question, and suggestion.
Classify each concern by both type and response route.

Concern types:

- **Decision blocker**: novelty, fairness, missing baseline, unsupported main
  claim, flawed evaluation, or material provenance problem.
- **Misunderstanding**: evidence exists but was missed or scope was read
  incorrectly.
- **Repairable presentation issue**: writing, notation, captions, organization,
  or related-work clarity.
- **Scope extension**: a useful request that tests a different question or
  operating regime.

Response routes:

- clarification;
- existing evidence;
- new bounded evidence;
- manuscript revision;
- claim narrowing or correction;
- explicit unresolved limitation.

For every row record: verbatim concern, decision impact, evidence needed,
evidence status, allowed conclusion, forbidden overclaim, response owner, and
approved revision commitment.

Maintain a claim ledger separate from run status. A completed run is not usable
evidence until its protocol, provenance, metric, and interpretation have been
reviewed.

## Prioritize by Reversal Value

Allocate response space in this order:

1. blockers shared by multiple reviewers or likely to determine the AC decision;
2. the lowest-score or pivotal reviewer’s blockers;
3. concerns needed to retain supportive reviewers;
4. minor suggestions and formatting.

Do not give every comment equal space. State explicitly which concerns are
resolved, weakened, narrowed, or still open.

## Design Supplemental Experiments

Run only experiments that answer a reviewer decision question. Freeze the
comparison contract before launch and record all factors that vary.

For each experiment specify:

- hypothesis and exact reviewer concern;
- treatment and matched controls;
- data, seeds, model/checkpoint, rank or parameter contract;
- optimizer, schedule, selection rule, and evaluation protocol;
- resource accounting and stopping rule;
- expected interpretations for positive, mixed, and negative outcomes;
- whether the result is diagnostic, rebuttal evidence, or revision-only.

Disentangle coupled randomness where causal language depends on it. Never call a
joint seed sweep a calibration-subset study if it also changes training order or
optimizer randomness.

Read [experiment-controls.md](references/experiment-controls.md) for experiment
and provenance gates.

## Write the Response

Use this reasoning chain for each substantive concern:

`Direct answer -> Evidence -> Concrete revision -> Decision impact -> Boundary`

Do not expose these labels mechanically unless the venue format benefits from
them.

### General or AC Comment

Use the general comment for shared decision questions. In one minute, the AC
should understand:

- what the reviewers jointly worried about;
- what new or existing evidence changes that concern;
- what claim remains supported; and
- what remains unresolved.

Handle factual corrections by scope:

- If an error changes the global evidentiary basis or multiple reviewer
  judgments, disclose it prominently.
- If it affects one table, attribution, or reviewer concern, correct it directly
  in that response.
- Never hide a material error behind favorable new experiments or dilute it into
  “clarification.”

### Reviewer Replies

Make each reply self-contained unless the interface guarantees the reviewer sees
the general comment. Repeat only the setup and numbers needed to evaluate that
reviewer’s concern.

For scope-extension requests, explain what different question the requested
experiment tests, then answer the underlying concern with the strongest
available evidence. Do not dismiss it with “beyond scope.”

Use calm author language: polite toward reviewers, firm about facts, and
specific about revisions. Avoid apology-led prose, repeated “we agree,” reviewer
score discussion, internal process narration, and promises to “improve” without
a location and action.

Use compact tables when a reviewer must compare at least three settings, seeds,
stages, or metrics. Prefer a table to slash-heavy numeric prose. Keep tables
narrow enough to scan in the review interface, introduce the comparison in one
sentence, and follow it with the interpretation and boundary. Use Markdown only
when the venue field enables it; otherwise use an aligned plain-text table.

Read [response-playbook.md](references/response-playbook.md) for templates,
examples, and failure modes.

## Gate Every Promise

Record every “we will” manuscript action in a commitment ledger with:

- concern ID;
- exact revision;
- manuscript location;
- evidence basis;
- owner/status.

Do not promise an experiment, system optimization, or manuscript claim that has
not been approved and scoped. Future work is not a rebuttal result.

## Validate and Red-Team

For a scaffolded workspace, synchronize and validate with:

```bash
python "${CODEX_HOME:-$HOME/.codex}/skills/academic-rebuttal/scripts/validate_rebuttal.py" \
  --root docs/rebuttal --sync
python "${CODEX_HOME:-$HOME/.codex}/skills/academic-rebuttal/scripts/validate_rebuttal.py" \
  --root docs/rebuttal
```

Then perform two semantic passes:

1. **Coverage pass**: compare every atomic matrix row with the verbatim review.
2. **Skeptical pass**: ask whether a reviewer could challenge protocol fairness,
   provenance, causal language, missing boundaries, or an untracked promise.

Freeze hashes or version identifiers for the exact posting files after review.
Any result or interpretation edit invalidates the prior review.

## Hard Gates

- Never invent reviewer wording, results, citations, manuscript locations, or
  completed revisions.
- Never use held, failed, cancelled, unavailable, or diagnostic-only work as a
  positive result.
- Never describe a replacement experiment as validating an unsupported
  submitted claim.
- Never claim robustness when only direction was repeated over a few settings.
- Never claim causality from correlation, trajectory shape, or an unlinked
  checkpoint diagnostic.
- Never claim matched data, compute, rank, or protocol unless every relevant
  contract field is actually matched.
- Never suppress mixed or negative evidence by silently changing the claim being
  answered.
- Never optimize rhetoric before resolving claim-evidence conflicts.

## Project Adapters

Keep venue- or submission-specific paths, model identities, evidence labels,
and validators in a thin project adapter skill. The adapter may strengthen these
gates but must not duplicate or weaken this workflow.
