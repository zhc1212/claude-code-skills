# Supplemental Experiment Controls

## Question Contract

Write one sentence before launching:

```text
This experiment answers reviewer concern <ID> by comparing <treatment> with
<control> while holding <fields> fixed; it cannot answer <boundary>.
```

If this sentence is not precise, do not launch.

## Freeze Before Execution

Record:

- code revision and command;
- model/checkpoint identity and checksum where practical;
- data source, subset construction, sample count, and sequence length;
- every seed and what it controls;
- parameter/rank/compression contract;
- optimizer, learning rate, steps, batch/accumulation, dtype, and stopping rule;
- checkpoint selection metric;
- evaluation code/version and metric definition;
- hardware and timer scope when making compute claims;
- expected output paths and completion criteria.

Do not edit live protocol constants after execution begins. Treat a necessary
compatibility fix as code/protocol drift and review whether runs remain
comparable.

## Common Confounds

### More data

Increasing a pool may also change whitening factors, sample diversity, repeated
exposure, training steps, and compute. Report each separately. A cross-budget
alternative is not a matched-data or matched-compute ablation.

### Multiple seeds

Split seed roles when possible:

- calibration subset/window seed;
- method/probe seed;
- training data-order seed;
- optimizer/framework RNG;
- evaluation seed.

If one seed changes several roles, call the result a joint or pipeline-seed
check, not isolated calibration sensitivity.

### Checkpoint selection

State the selection metric. Never select on an OOD or held-out benchmark and
then report it as untouched generalization evidence. A diagnostic trajectory may
explain selection mismatch but cannot silently change the official protocol.

### Runtime

Distinguish configured maximum steps, executed steps, selected best step,
processed tokens, scoped operation timers, full wall-clock time, and GPU-hours.
Do not infer one from another.

### Mechanism

Correlation, spectra, activation norms, and gradient trajectories are
observational. Causal claims require a targeted intervention or control that
changes the proposed mechanism while preserving the rest of the contract.

## Promotion Levels

- **Raw**: process completed; no claim permission.
- **Diagnostic**: useful for understanding but not a headline result.
- **Response evidence**: directly answers a reviewer concern under reviewed
  provenance and protocol.
- **Revision-only**: scientifically useful but too broad or replacement-like for
  the current response rules.

Always preserve mixed and negative outcomes. Decide wording after evidence, not
before execution.
