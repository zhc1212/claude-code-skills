# Rebuttal Workspace Contract

Use this structure when the project does not already have an equivalent system:

```text
rebuttal/
  response_config.json
  reviews/OFFICIAL_REVIEWS.md
  current/CONCERN_MATRIX.md
  current/CLAIMS.md
  current/COMMITMENTS.md
  current/STATUS.md
  evidence/
  protocols/VENUE.md
  protocols/EXPERIMENTS.md
  draft/REBUTTAL_POSTING.txt
  responses/
```

## Ownership

- `OFFICIAL_REVIEWS.md`: verbatim reviewer text; never paraphrase away a concern.
- `CONCERN_MATRIX.md`: one row per atomic concern and its decision impact.
- `CLAIMS.md`: only facts and interpretations allowed in reviewer-facing prose.
- `COMMITMENTS.md`: approved manuscript actions; not an experiment wish list.
- `STATUS.md`: execution state only; completion does not grant citation rights.
- `evidence/`: provenance, metrics, source audits, and review reports.
- `VENUE.md`: current official interface and response rules with retrieval date.
- `EXPERIMENTS.md`: frozen supplemental experiment contracts.
- `REBUTTAL_POSTING.txt`: sole consolidated prose source.
- `responses/`: mechanically generated posting views, never independent drafts.

## Concern Matrix Schema

| ID | Reviewer | Verbatim concern | Type | Decision impact | Route | Evidence needed | Status | Allowed conclusion | Forbidden overclaim | Response owner | Commitment |
|---|---|---|---|---|---|---|---|---|---|---|---|

Use stable IDs such as `R1-W1`, `R2-Q2`, and `R3-S1`.

## Claim Ledger Schema

| Claim ID | Reviewer-facing statement | Evidence source | Protocol identity | Provenance | Scope | Status |
|---|---|---|---|---|---|---|

Recommended statuses:

- `candidate`: plausible but not reviewed;
- `allowed`: reviewed and usable within the recorded scope;
- `diagnostic-only`: informative but not a result claim;
- `held`: conflict or missing provenance;
- `withdrawn`: known unsupported or incorrect.

## Commitment Schema

| ID | Concern | Exact revision | Manuscript location | Evidence basis | Status |
|---|---|---|---|---|---|

Use `approved` only after authors accept the action. Distinguish manuscript
revision from future work.

## Consolidated Posting Format

For `hybrid` mode, the bundled validator recognizes:

```text
<submission title>

GENERAL RESPONSE

<general text>

REVIEWER R1

<R1 text>

REVIEWER R2

<R2 text>
```

For `single` mode, use only the general section and set an empty reviewer list.
For `threaded` mode, omit `GENERAL RESPONSE` and include only reviewer markers.

## Configuration

`response_config.json` controls mechanical validation:

```json
{
  "title": "Paper Author Response",
  "mode": "hybrid",
  "reviewers": ["R1", "R2"],
  "max_words": {"GENERAL": 500, "R1": 600, "R2": 600},
  "required_headings": {"R1": ["Novelty."], "R2": ["Experiments."]},
  "promise_fragments": {"add the comparison table": "RC-01"},
  "forbidden_patterns": [],
  "ascii_only": true,
  "allow_urls": false
}
```

Set the final two fields from current official venue rules rather than assuming
that all response interfaces share ARR's restrictions.

Keep semantic evidence review outside this config. Passing the validator does
not make a claim scientifically valid.
