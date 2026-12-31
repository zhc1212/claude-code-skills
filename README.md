# zhc-skills

Dr.Z's user-level Claude Code configuration and research workflow skills. This repository snapshots the active user-level skills, grouped by scenario, including third-party copies and their supporting resources. See the [snapshot notes](workspace/USER_LEVEL_SYNC.md), [source inventory](workspace/USER_SKILLS_MANIFEST.json), and [third-party licenses](workspace/third-party-licenses/).

## Skills by scenario

133 skills in 14 scenario folders, `skills/<scenario>/<skill>/`, plus 5 [project-scoped skills](#project-scoped-skills) in `project-skills/<project>/`. *User-invoked* skills run only as `/name`; the rest also load when a task matches.

[Ideas and literature](#ideas-and-literature) · [Experiments](#experiments) · [Drafting a paper](#drafting-a-paper) · [Figures and tables](#figures-and-tables) · [Revising a draft](#revising-a-draft) · [Review before submission](#review-before-submission) · [Second model as adversary](#second-model-as-adversary) · [Nature-family journals](#nature-family-journals) · [Software-engineering venues](#software-engineering-venues) · [Slides and reports](#slides-and-reports) · [General writing](#general-writing) · [Software engineering](#software-engineering) · [Planning and decisions](#planning-and-decisions) · [Agent setup, memory and knowledge](#agent-setup-memory-and-knowledge) · [Project-scoped skills](#project-scoped-skills)

### Ideas and literature

选题与文献. Find and test research ideas, read the literature, run the end-to-end research pipeline. `skills/ideas-literature/`

| Skill | Use it for |
|---|---|
| `idea-creator` | Generate and rank research ideas for a direction |
| `idea-discovery` | From a broad direction to validated, pilot-tested ideas |
| `idea-evaluator` | Score an idea on five dimensions and fit to the student |
| `novelty-check` | Check an idea against recent literature |
| `research-lit` | Quick related work: find, read and summarise papers |
| `research` | Answer a question from primary sources into a Markdown note |
| `deep-research` | Survey-grade investigation with verified citations |
| `survey` | Survey a topic into a knowledge base |
| `how-to-build-kb` | Picked papers → verified knowledge-base entries |
| `brainstorm-ideas` | Socratic idea brainstorm that learns your background *(run when named)* |
| `how-to-write-ideas-report` | Proposal-style ideas report after a brainstorm |
| `how-to-download-ref` | Add arXiv IDs or DOIs to a knowledge base (metadata, PDFs, BibTeX) |
| `research-pipeline` | End to end: idea discovery → experiments → auto review → paper |
| `auto-review-loop` | Multi-round external review of a project, fixing until it passes |

### Experiments

实验. Run, monitor and analyse GPU experiments; publish models. `skills/experiments/`

| Skill | Use it for |
|---|---|
| `run-experiment` | Deploy experiments to local, remote, Vast.ai or Modal GPUs |
| `autoresearch` | Validator-scored autoresearch campaign *(run when named)* |
| `monitor-experiment` | Check progress and output of running experiments |
| `collect-results` | Aggregate results into comparison tables |
| `analyze-results` | Statistics, comparisons and insights from results |
| `experiment-bridge` | Implement an experiment plan, deploy it, collect first results |
| `system-profile` | Profile a script, process, GPU, memory or interconnect for bottlenecks |
| `dse-loop` | Design-space exploration loop for architecture and EDA (gem5, Yosys) |
| `upload-hf` | Upload and verify model artifacts on the Hugging Face Hub |
| `evaluating-llms-harness` | Run lm-evaluation-harness benchmarks (MMLU, GSM8K, HumanEval and others) |

### Drafting a paper

写论文. Outline and draft a paper, translate a Chinese draft, compile LaTeX. `skills/drafting/`

| Skill | Use it for |
|---|---|
| `paper-plan` | Outline from review conclusions and results |
| `paper-write` | Draft LaTeX section by section from an outline |
| `paper-writing` | Pipeline: outline → figures → sections → compile |
| `paper-writer` | Draft prose from the author's own materials, any field |
| `write-paper` | sci-brain manuscript drafting with real results *(run when named)* |
| `intro-drafter` | Introduction along a six-paragraph flow |
| `bestpaper-writing` | ML/CV title, abstract, introduction, method, experiments and figure plan in award-paper style |
| `tech-paper-template` | Logical skeleton of a technical paper |
| `benchmark-paper-template` | Structure of a benchmark or evaluation paper |
| `writing-systems-papers` | Paragraph blueprint for OSDI/SOSP/ASPLOS/NSDI/EuroSys papers |
| `translate-zh-en` | Chinese draft → publication-quality English LaTeX |
| `paper-compile` | Compile LaTeX, fix errors, verify the PDF |

### Figures and tables

图表. Make plots and diagrams, then audit and fix them against venue rules and the top-venue bar. `skills/figures/`

| Skill | Use it for |
|---|---|
| `figure-audit` | Audit a compiled paper's figures: readability, venue rules, top-venue bar |
| `figure-pipeline` | Fix audited figures in a staged copy, prove the data unchanged, recheck |
| `figure-designer` | Design the core figures: motivating example, overview, results |
| `paper-figure` | Main drawing skill: method figures, result plots and tables, from published examples to a reviewer's check |
| `figure-spec` | Deterministic SVG diagrams from FigureSpec JSON |
| `mingxu-figure-style` | Mingxu Zhang-style editorial method diagrams and plots |
| `paperbanana` | Method diagrams from methodology text (PaperBanana multi-agent pipeline, raster output) |
| `gen-figure-caption` | English figure captions from Chinese descriptions |
| `gen-table-caption` | English table captions from Chinese descriptions |
| `scientific-visualization` | Truthful, accessible data figures; palette and export checks |
| `drawio-skill` | Editable draw.io diagrams with native export *(user-invoked)* |
| `drawio-reconstruction` | Rebuild a reference image as an editable draw.io file |
| `archify` | Architecture and flow diagrams as interactive HTML/SVG |
| `typst-drawing` | Typst + CeTZ figures, diagrams and plots |
| `how-to-review-figure` | Judge a figure's design against a rubric |

### Revising a draft

修改与润色. Paragraph- and paper-level revision: prose bar, defensive writing, notation, de-AI, polish. `skills/revision/`

| Skill | Use it for |
|---|---|
| `oral-paragraph-audit` | Audit or rewrite paragraphs against the top-venue prose bar; check a whole paper for repeats, order, and buried results |
| `defensive-writing-sweep` | List defensive (boundary) writing across a draft |
| `notation-audit` | Symbols, acronyms and equation numbers across a paper |
| `abstract-intro-audit` | Abstract and introduction structure against CVPR Highlight papers |
| `deai-latex` | Remove AI writing style from paper prose |
| `paper-polish` | Grammar, flow and tone, meaning preserved |
| `how-to-technical-writing` | Sentence- and paragraph-level scientific prose (sci-brain stage) |
| `academic-humanizer` | Clarity and voice for papers and grant proposals |
| `shorten-latex` | Trim a paragraph to fit the page limit |
| `research-paper-writing` | Structure, flow and reviewer-facing presentation |
| `academic-rebuttal` | Evidence-bound author responses: concern matrix, claim ledger, validator |

### Review before submission

投稿前审查. Whole-paper review, simulated reviewers, citation checks. `skills/review/`

| Skill | Use it for |
|---|---|
| `paper-presubmit-audit` | Submission gate and reviewer lens for ML/NLP papers |
| `pre-submission-reviewer` | Five-dimension pre-submission review, any field |
| `reviewer-view-paper` | One harsh top-venue reviewer |
| `review-paper` | sci-brain review and fact-check of a manuscript *(run when named)* |
| `auto-paper-improvement-loop` | Two rounds of external review, fixes and recompile |

### Second model as adversary

跨模型对抗. Claude and Codex (GPT) debate, critique and review independently. `skills/cross-model/`

| Skill | Use it for |
|---|---|
| `agy-debate` | The same debate with Gemini 4 Carbon through the Antigravity CLI (`agy`) |
| `codex-debate` | Structured Claude–Codex debate on a decision |
| `codex-debug-pair` | Independent bug hypotheses from both models |
| `codex-experiment-critic` | Codex critiques an experiment plan before GPU hours |
| `codex-paper-adversary` | Codex reviews to reject, venue-calibrated |
| `codex-review` | Cross-model code review; Codex reads the repo |
| `codex-skill-optimizer` | Cross-model audit and improvement of a skill |
| `research-review` | Deep critical review of research by Codex |
| `tri-debate` | Three-way debate: Claude, Codex and Gemini 4 Carbon |

### Nature-family journals

Nature 系列. Figures for Nature-family submissions. `skills/nature/`

| Skill | Use it for |
|---|---|
| `nature-figure` | Figures in Python or R, and vector schematics |
| `nature-shared` | Shared references read by `nature-figure` |

### Software-engineering venues

软件工程会议. ICSE/FSE/ASE papers; the FSE submission cycle end to end. `skills/se-venues/`

| Skill | Use it for |
|---|---|
| `fse-artifact-evaluation` | ACM artifact badges |
| `fse-author-response` | Rebuttals and Major Revision letters |
| `fse-camera-ready` | PACMSE camera-ready |
| `fse-experiments` | Subjects, baselines, statistics and effect sizes |
| `fse-related-work` | Position against the SE literature |
| `fse-reproducibility` | Data availability and runnable anonymised artifacts |
| `fse-review-process` | How FSE reviews work |
| `fse-submission` | HotCRP readiness, page budget, anonymity |
| `fse-supplementary` | Paper body versus artifact and appendix |
| `fse-topic-selection` | FSE or another SE venue? |
| `fse-workflow` | Timeline from venue fit to camera-ready |
| `fse-writing-style` | First-page contribution, RQ contracts, threats to validity |
| `se-research-paper-writing` | Papers for ICSE, FSE, ASE, ISSTA, TSE, TOSEM |

### Slides and reports

幻灯片与报告. Talk decks, deck audits, weekly reports. `skills/slides/`

| Skill | Use it for |
|---|---|
| `slide-maker` | Presentation-grade .pptx decks |
| `ppt-master` | Editable PPTX with brand, style and layout workspaces |
| `write-slides` | Typst + Touying decks for talks |
| `visual-audit-slides` | Layout audit of Quarto or Beamer decks |
| `weekly-report` | Weekly progress report in the QuAIR LaTeX template |

### General writing

通用写作. Articles and non-paper prose. `skills/writing/`

| Skill | Use it for |
|---|---|
| `humanizer` | Remove AI tells from non-paper prose |
| `writing-beats` | Assemble material into beats *(user-invoked)* |
| `writing-fragments` | Mine raw fragments *(user-invoked)* |
| `writing-shape` | Shape material into an article *(user-invoked)* |

### Software engineering

工程开发. TDD, code review, design, refactoring, repository setup. `skills/engineering/`

| Skill | Use it for |
|---|---|
| `code-review` | Review a diff against repo standards and the spec |
| `codebase-design` | Vocabulary for deep modules and seams |
| `domain-modeling` | Glossary and ADRs for the domain |
| `tdd` | Test-first features and fixes |
| `diagnosing-bugs` | Diagnosis loop for hard bugs and performance regressions |
| `implement` | Build from a spec or tickets *(user-invoked)* |
| `implement-spec` | Implement the result of `/to-spec` and `/to-tickets` *(user-invoked)* |
| `pr` | Write a PR body |
| `retro` | Retrospective on a coding session *(user-invoked)* |
| `triage` | Move issues and PRs through triage *(user-invoked)* |
| `improve-codebase-architecture` | Find deepening opportunities *(user-invoked)* |
| `setup-matt-pocock-skills` | Configure a repo for these engineering skills *(user-invoked)* |
| `setup-ts-deep-modules` | dependency-cruiser for deep TypeScript modules *(user-invoked)* |
| `wizard` | Bash wizard for steps only a human can do |
| `ask-matt` | Which engineering skill fits? *(user-invoked)* |

### Planning and decisions

规划与决策. Interrogate a plan, turn it into specs and tickets. `skills/planning/`

| Skill | Use it for |
|---|---|
| `grill-me` | Relentless interview to sharpen a plan *(user-invoked)* |
| `grill-with-docs` | The same interview, writing ADRs and a glossary *(user-invoked)* |
| `grilling` | Stress-test a plan or idea |
| `loop-me` | Interview for workflow specs *(user-invoked)* |
| `wayfinder` | Work bigger than one session, as decision tickets *(user-invoked)* |
| `to-spec` | Conversation → spec on the issue tracker *(user-invoked)* |
| `to-tickets` | Plan → tracer-bullet tickets with dependencies *(user-invoked)* |
| `to-questionnaire` | An open decision → a questionnaire for someone else *(user-invoked)* |
| `how-to-flow` | Autonomous search toward one hard, testable goal |
| `teach` | Learn a new skill or concept *(user-invoked)* |

### Agent setup, memory and knowledge

智能体与知识管理. Write agent docs, hand off sessions, build research profiles and notes. `skills/agent-tools/`

| Skill | Use it for |
|---|---|
| `writing-for-agents` | Write skills, CLAUDE.md and AGENTS.md |
| `handoff` | Handoff document for another agent *(user-invoked)* |
| `claude-handoff` | Hand the conversation to a background agent *(user-invoked)* |
| `wait-what` | Re-pitch a message that did not land *(user-invoked)* |
| `create-advisor` | Advisor profile from conversation history |
| `dump-chat-history` | Export conversations as transcripts or Typst/PDF field notes *(run when named)* |
| `how-to-analyze-dialog` | Classify research conversations and their prompting patterns |
| `know-me-better` | Learn your research style from your papers |

### Project-scoped skills

These serve one project, so they install into that project's `.claude/skills/`, not `~/.claude/skills/`, and stay out of `plugin.json`. `project-skills/<project>/`

| Skill | Project | Use it for |
|---|---|---|
| `propose` | SVD_LLM | Brainstorm a compression method or direction and file it as a GitHub issue |
| `run-gpu-experiment` | SVD_LLM | Launch a compress → finetune → eval run |
| `tutorial` | SVD_LLM | Walkthrough of SVD_LLM compression, evaluation and fine-tuning |
| `write-paper-section` | SVD_LLM | Write or improve one section of the SVD_LLM paper |
| `run-pipeline` | Lean-QIT-Agent | Lean theorem-proving pipeline (Putnam, IMO, QIT); the project tracks a newer copy, which takes precedence |

## Provenance and licenses

Provenance: 3 adapted hybrids (paper-write, paper-plan, paper-figure) carry PROVENANCE headers naming their upstream sources. 20 third-party imports were removed 2026-07-19.

The snapshot also includes the installed engineering, Nature, FSE, slide, and writing suites. Third-party files retain their own licenses, including MIT, Apache-2.0, and CC BY-NC-SA-4.0; the bundle is not uniformly MIT licensed. Historical updates below describe earlier releases.

## Workspace Configuration

This repository tracks both the user-level snapshot and the earlier portable workspace example:

- [`workspace/USER_CLAUDE.md`](workspace/USER_CLAUDE.md) — the exact active `~/.claude/CLAUDE.md` snapshot, including user-specific routing and paths.
- [`workspace/CLAUDE.md`](workspace/CLAUDE.md) — project-level operating rules, with machine- and user-specific values replaced by placeholders.
- [`workspace/statusline/`](workspace/statusline/) — the active status line (ccstatusline config, wrapper and width-fitting scripts, `settings.json` entry).
- [`workspace/SKILL_SOURCES.md`](workspace/SKILL_SOURCES.md) — current source policy and the historical third-party workspace inventory.

Use `USER_CLAUDE.md` for a user-level restore and adapt `workspace/CLAUDE.md` for a project-level setup; see the [snapshot notes](workspace/USER_LEVEL_SYNC.md).

## Figure checks read captions and labels exactly — v1.0.71

Two scripts misread some papers, and two rules of `figure-audit` were too strict. Each script fix has a regression test
that fails on the old code.

- `paper-figure/scripts/context.py` finds a `\caption` whose brace is on the next line, and a search for `tab:main` no
  longer returns the text that cites `tab:main-extra`.
- `figure-audit/scripts/figure_text_audit.py` no longer counts a wrapped caption line that starts with "Table 1." as a
  new caption.
- `figure-audit` accepts one font family per figure type when the author chose the split, and asks for a shared axis range
  only in panels whose values are compared with each other.

## paper-figure carries its own collision check — v1.0.70

`check_plot.py` called a script of `nature-figure`, an upstream skill, and relied on a fix that had never been committed
here, so one test failed in a fresh clone since v1.0.61. The script with the fix is now
`paper-figure/scripts/audit_figure_collisions.py` (from nature-skills, Apache-2.0, license beside it), and `nature-figure`
matches its upstream again. The output on five print-size figures is unchanged.

## Figure skills act on what readers stumble on — v1.0.69

A review of one paper's figures asked why earlier checks had passed them. The readers' remarks had been recorded, but no
rule made anyone act on them, and the figures had been checked one at a time.

- `paper-figure`: a point where half the readers or more stumble, or a lost line of a keep list, is repaired when it is
  layout or encoding. Otherwise the user hears which one stays and why (`references/reader-checks.md`).
- `paper-figure` runs Check 16 of `figure-audit` on all figures of the paper after a change. The first sentence of a
  caption follows from the axis, the equation or a visible comparison, and names the same quantity.
- `scripts/context.py` also prints the captions of other figures and tables that cite the figure. It used to drop them:
  for one table it returned 13 of 20 references, and now returns all 20. A new test covers this.
- `figure-audit`: Design mode adds Check 7 (captions), Check 8 for tables, and Check 16 on the whole set. Check 16 also
  follows roles such as trained and frozen, and accepts one font per figure type when the author chose it.

The first rules were replayed on earlier versions of the same paper's figures: they flag the faulty ones and leave an
approved one alone. The later rule changes have not been tried on another paper.

## defensive-writing-sweep starts from the evidence — v1.0.68

A paper is still a launch, and every candidate now starts from the cell or proof behind the claim it touches.

- **Level**: a table gives the wording that each kind of evidence carries, so a claim below its evidence is a candidate like a
  defensive one. An idea is asserted as the authors' position; a statement about the world that nobody measured is not.
- **Losses**: where the method does not win on its main metric against its own control, the strongest baseline, or the closest
  method, the results say so once. A loss in every setting on another metric gets a sentence, and the price of the headline win
  stays beside it. Scattered losses need only the scope of the claim. The output lists each loss that a change takes out of the
  prose, with the place that still shows it, and each sentence that the results owe.
- **Kept on purpose**: comparisons that found no difference, and analyses marked as planned or as done afterwards. A real limit
  that stands outside Limitations moves there.
- **Check first** holds each claim that is wider than its evidence. The **joint check** reads the paper with all changes
  applied, and again with the changes that the author picked. Earlier decisions of the author stand.
- A strength is missing only when no sentence of the paper states it; the abstract and the conclusion choose what to carry.
- `Verdicts` prints only the tables, figures, and appendix sections with a problem.
- New cases 04 and 05. The judge of `run_tests.sh` no longer counts "FAIL: … passes …" as a pass or cuts long replies.

Tested with Claude subagents that did not see the expected answers, one run each: cases 03 to 05 on the final text; 01, 02, and
a full paper on earlier drafts. A fresh reader wrote an output that hid a main loss and still passed the markers of case 04;
these markers are stricter now.

## oral-paragraph-audit reads a whole body, and its tests read by section — v1.0.67

A third outside review and a second fresh reader looked at v1.0.66. The core writing rules stay as they were. The tests,
the whole-body request, and three small rules changed (Claims and Wording below).

- **Whole body**: a request about the body as a whole now holds the high-impact passages to their sources, one line each:
  the abstract, the conclusion, the introduction's gap, idea, and results, the first sentence of each section and results
  paragraph, the caption titles, and the limits (`references/paper-pass.md`). Until now such a request compared sections with
  each other and never opened a table.
- **Applying edits**: the subagent that audits new sentences is part of the step that writes them into the file. An edited
  version that the author returns gets the same recheck, and a wording finding that the author declined stays closed.
- **Claims**: a margin smaller than the spread across seeds carries "outperforms" only when it holds in every seed. A fact on
  how a number was obtained is no defensive boundary.
- **Wording**: a content word may appear twice in a sentence; a tautology is still a finding.
- **Section pass**: a paragraph that was added, moved, or deleted since the last pass calls for a new one.
- **Tests**: the marker gate reads the revised paragraph and the decisions as sections, so an original quoted later in the
  audit no longer hides a dropped result or fails a good revision, and a loss reported in the wrong direction fails.
  `evals/test_gate.py` runs without the cases that are not in this repository; in v1.0.66 it stopped there.
- **Held-out cases** 31 to 34: a paper in several files whose key evidence stands in an appendix table that no sentence cites,
  a claim given to the wrong stage, a clean trade-off, and a whole-body request. No rule or example may be written from them.
  Case 35 covers a gain inside the seed spread.

Tested offline (107 and 15 checks, 99 and 15 in this repository; all four faults that the review built were reproduced on v1.0.66 first) and with Claude
subagents that did not see the expected answers, one run each. Cases 31, 32, and 34 ran on the version before the fresh
reader's fixes and passed. Case 33 first got a Major that was right, since its text gave a wrong denominator; with the text
corrected it passed on the final rules, as did 21 and 35. `run_tests.sh` itself was run only with a stub in place of the model.

## oral-paragraph-audit leaves good text alone — v1.0.66

Two outside readings of v1.0.65, one with and one without knowledge of the other, found rules too rigid for good prose,
and test markers that passed bad audits or failed good ones.

- **Editorial judgment**: the rules on organization and wording are strong defaults. A departure is flagged when the audit
  can name what the reader would misunderstand, have to recover, or miss. Truth, the bounds of the evidence, the point in the
  first sentence, and the author's requests stay binding.
- Abstracts, the challenge paragraphs of an introduction, and Related Work paragraphs open on the problem or the dimension
  and end on the result, the gap, or the positioning. The Method's opening may state input and output.
- Limitations: no fixed number of limits. A limit stays when it changes how a reader uses the method or reads its results.
- A result that is worse in every setting stays in the text. Only an isolated cell outside the claim's scope counts as a
  defensive addition, and dropping or moving either is the author's decision.
- `round_check.py` and `section_table.py` share one loader (`scripts/tex.py`): nested `\input`, short titles, the abstract,
  a percentage in pasted text, and, in `round_check.py`, captions and repeats hidden by punctuation or `\emph`.
- `run_tests.sh --strict-judge` lets the judge decide the exit code. A verdict "FAIL: the audit passes over …" no longer
  counts as a pass, and a summary line that does not parse fails. New: cases 28 to 30 and `evals/test_gate.py`.

Tested offline (74 and 15 checks; 18 of them failed before the last round of fixes) and with Claude subagents that did not
see the expected answers: 14 of the 29 cases (two are not in this repository) plus paragraphs of a real paper, usually one run each, nine of these runs before
the last wording fixes. Case 29 passed on its third run and case 21 on its second; both texts had faults of their own, which
the audits had found. `run_tests.sh` itself was run only with a stub in place of the model.

## oral-paragraph-audit asks what a true sentence leaves out — v1.0.65

An outside review of a conclusion and a Limitations paragraph found faults that no rule asked about: a conclusion that is
true and only repeats the abstract, a Limitations paragraph of setup facts, a sentence with too many comparisons in it, and
a loss in the paper's own tables that the text never mentions.

- Each sentence is first checked for truth against an opened source (new `True` line), then for whether it earns its place,
  then for how it reads. A sentence that another reader calls false stays an open finding until the source settles it.
- Check 9 compares who acts, the operation, its object, and the stage. A phrase moved to another subject is a new claim,
  although no word is new and the `compare` script reports nothing.
- Check 1 splits a sentence where the question it answers changes. Length alone is no finding.
- Check 2: a cost needs the reference that shows its size, when the paper has one.
- Check 8 reads a comparison across every metric, setting, and seed. A loss that holds across them goes to the author as a
  decision, and into the text only when the author agrees.
- Conclusion: what is left once the abstract is taken away, and which finding closes it. Limitations: the one or two limits
  a reader would act on, each with its consequence; the others go to the author.
- `scripts/round_check.py MAIN.tex "Section title"` now also works on one file.

Tested with Claude subagents that did not know the expected answers, one run per text, no Codex run. On the two paragraphs
as they stood before the review, v1.0.64 already found the false sentence, the repetition of the abstract, the weak ending,
the cost without its reference, and the setup facts: the faults had stayed because the paragraphs were not audited again
after their last edits. This version also found the overloaded sentence and the unmentioned loss, and its revised
conclusion kept its length (145 words, against 171 from v1.0.64).

Six cases were added (22–27, two of them mostly sound paragraphs). In the first run the revised Limitations of case 24 grew
from 41 to 100 words; the rule was tightened, and the second run gave 53. Cases 23, 26, and 27 had faults of their own that
the runs found; their texts were repaired and run again. Case 26 then drew one Major that its criteria did not allow; the
finding was right, so the criteria changed. Cases 22 and 25 were not run again after the rule was tightened.
`evals/run_tests.sh` was not run.

## oral-paragraph-audit has new sentences read by someone else — v1.0.64

On 2026-12-30 an outside reader found seven faults in an introduction that had just passed this audit. All seven came with
the ten sentences written in that round; the eighteen older sentences had none. The writer had audited its own text.

- New sentences are audited by one subagent before they go into the file. It gets a copy of the paper, the list of new
  sentences, and the skill, opens every definition and table they rest on, and re-checks the ones changed afterwards.
- `scripts/round_check.py BEFORE.tex AFTER.tex "Section title"` lists the sentences written in a round, the length of each
  paragraph before and after it, and the longest run of words the section shares with the abstract (12 or more is a finding).
- Check 1 tests the cause inside a sentence: take the reason after "so" or "because" away, and if the consequence still
  stands, the link is wrong. The subject of a sentence is the thing that does it, with no qualifiers that cancel.
- Check 5a: when a paper counts a quantity in two ways, name the one for which the sentence is true.
- Check 8: a sentence on what something fails to show says what it does show.

Tested with one Claude subagent run per text and no Codex run. On the introduction as it stood before the outside review,
the subagent found four of the seven faults and the script flags two, one of them the same: five together. Of the other
two, one is a word used twice in a sentence, which Check 1 already covers; the subagent faulted that sentence for other
reasons. The Check 8 rule was written for the last one and has not been run on it. On the corrected introduction the
subagent found one Major and eight Minor faults besides a known empty cell; seven were real and fixed, among them a
comparison without its baseline that the outside reader had passed too. The re-check of the changed sentences found two
Minor faults, one of them brought in by the edit and fixed.
`evals/run_tests.sh` was not run.

## oral-paragraph-audit reads what an abstract leaves unsaid — v1.0.63

On 2026-12-30 an outside reader found four faults in an abstract that this audit had passed: a result that names no
metric, a budget named in one unit and counted in another, two parts of a design joined by "and" although one uses the
other, and an "unlike X" contrast that leaves out what X does.

- Check 2 fills a `compares` field for every result sentence: what against what, metric and unit, settings. A slot that
  applies and stays empty is a finding, also when the reader can guess it.
- Check 5a treats a quantity (budget, cost, size, steps) like a name: open its definition and compare what it counts.
- Check 1 has two new bullets. "X does A, and Y does B" must say which uses which, and an inserted layer must not make
  the reader lose the noun whose verb is still to come.
- Check 9 now holds mechanism claims to their formula in every section, the abstract included. "Unlike X, it does A"
  makes two claims, and the auditor opens the definition behind each.
- An abstract keeps its length: a revision has no more sentences and no more words than its original. Seeds,
  aggregation, and counts of settings stay in the body, and their absence is a finding only when the sentence reads
  false without them.
- A candidate the auditor lets pass is listed with its reason. An edit made for a reviewer or a page limit gets the same
  re-audit as any other. A fresh reader is offered at an abstract's first audit and reads the abstract alone first.

Tested on one real abstract before and after its review and on a sound control, one run per version and model, so the
counts show direction and not rates. On the abstract before review the old text led Claude to one of the four faults and
the new text to all four. Codex (GPT-6.3 Astra) went from the budget alone to the budget, the metric, and the joined
parts; it reworded the contrast without reporting it as a fault. Revisions no longer grow: the last round gave
179 to 179 words with Claude and 177 to 175, 184 to 184, and 107 to 107 with Codex, where the old text had let one
abstract grow from 182 to 227. Codex remains the harsher auditor. On the sound control its Major findings fell from three
to one, not to zero, and on the reviewed abstract it still reports four, two of which we would not act on. Codex
reviewed the rules twice; its last review asked for one more fix and a few alignments, which are in, and it has not seen
the text since. Cases 20 and 21 are new; both versions find most of what case 20 plants, so it guards against regressions
and does not show the gain. They were run by hand and not through `run_tests.sh`.

## oral-paragraph-audit reads the whole paper — v1.0.62

On 2026-12-29 an outside review found faults in a paper whose sections had each passed: one argument made in full in
two sections, a body in another order than its abstract, and the result that explains the main claim at the end of a
paragraph on something else. No single section shows any of these.

- `references/paper-pass.md` is new. It builds a table of the paper's claims and the places that state them, then asks
  five questions: one home per claim, order, buried results, one question per part, and the conclusion against the
  abstract. A request about the body as a whole gets this pass and the Section passes; paragraph audits follow for the
  paragraphs the author picks.
- The same file places a new result before anyone writes the sentence: against the claims it touches, by its role
  (supports, explains, adds a claim), by its rank, and by what it replaces.
- Procedure step 4 compares metric, baseline, denominator, scope, and aggregation for every result a rewrite states.
  "80% of the loss gain" is not "80% of the drop in perplexity", although the digits agree.
- The severity test now decides over the default table: a finding that cannot name what the reader would misread or
  fail to find is Minor. "Reducing the error from A to B" with two different objectives is Major. Rules on the
  subject–verb gap, "this", repeated terms, and overview sentences give way when the text reads well.
- A defect that the auditor would leave alone goes into the decisions for the author, with the reason.
- `scripts/section_table.py` resolves exact labels and titles, reports an ambiguous one, and no longer breaks a
  paragraph at a display, a float, or a comment. `evals/test_section_table.py` holds 15 checks; the old script failed 7
  of the first 10.
- Tests, one run each. On a paper with four known faults, two Sonnet readers with an early draft and one Codex reader
  with the final text found all four. On the revised paper the final text gave no wrong Major on repeats, order, place,
  or conclusion; an earlier draft gave two, and the severity of questions 3 and 4 was rewritten for that. A blind run
  placed three new results as intended after one failed attempt.
- Evals 02 and 19 pass with the new version and fail with v1.0.60. Eval 18 passes with both, so it shows no gain.
- Not tested: eval 17 as written, other papers than this one, and the final text with a Claude reader.

## paper-figure becomes the main drawing skill — v1.0.61

`paper-figure` now covers method figures, result plots and tables. It starts from published figures and from what
reviewers write, and it checks a draft with readers who have not seen it before.

- `SKILL.md` has four parts: what the reader should learn, relevant published figures, the source to produce, and the
  checks. A local repair and a review take a shorter path than a new figure.
- `references/exemplars.md` lists 248 published figures by kind, with links and what to borrow from each. The images stay
  in a private folder; `scripts/exemplars.py` builds contact sheets from a folder of your own, and `scripts/study.py`
  searches them by what a reader must do.
- `scripts/blind.sh` starts fresh readers on Codex or Antigravity: `read`, `glance`, `pair`, `rank`, `mute`, `change`,
  `part`, `keep` and `review`. `references/reader-checks.md` says which one answers which question.
- `references/reviewer.md` holds six questions with their shares in 1,500 coded sentences from ICLR reviews. In a test
  with eight planted faults the reviewer named seven in both of two runs.
- `scripts/pptkit.py` draws method figures as native PowerPoint shapes, `scripts/drawkit.py` draws them as vector PDF,
  and `references/tables.md` covers tables.
- Two lessons of 2026-12-28. A plot shows a value that the text reports, not a quantity the reader must first decode
  (`references/plots.md`). A label that the caption repeats and the drawing already shows is deleted
  (`references/composition.md`, Label pass).
- `figure-audit` gains a Design mode for a few figures, reads appendix numbers such as A1, joins stacked panels, and sets
  the label floor for ML venues at 6 pt. Style alone is at most a Minor finding. `figure-pipeline` sends the redraw of a
  method diagram to `paper-figure`.
- Limits: the reader checks rest on few figures and one or two models. They find misreadings; they do not tell which
  version the user will prefer.

## oral-paragraph-audit judges a paragraph by its position — v1.0.60

On 2026-12-24 an experiments section passed paragraph by paragraph while its setup and its comparison with other methods
took more room than the paper's own findings and stood before them.

- The Section pass now runs on the whole section before the first paragraph audit, also when the request names one
  paragraph. `scripts/section_table.py` prints the words and share of each part, and the auditor adds the claim each part
  serves. Two questions are new: need, and space and order.
- `references/section-rules.md` says what each position asks of a paragraph: abstract, introduction, related work, the
  parts of a method and of an experiments section, dataset, limitations, discussion, conclusion, appendix, captions.
- Check 8: a general claim whose cases all involve one method, setting, or pair names it.
- A revised paragraph longer than its original names the missing fact that the extra words carry.
- The Section pass weighs the words of the parts that carry a claim against those of the setup and the parts that carry
  none, and reads every analysis part for what its finding means.
- Eval 16 plants five defects in an invented paper. Two Sonnet runs each found all five; the previous version found none
  in one run. A first wording of the Section pass found four and three and was revised once.
- A clean twin of that paper got one finding that was too strict: it asked which claim the overhead part serves. One real
  method section, read with the first wording, gave no wrong finding on space, order, need, width, or meaning.
- Not tested: the rules for the abstract, related work, method, cost, limitations, conclusion, appendix, and captions.

## oral-paragraph-audit looks across paragraphs — v1.0.59

On 2026-12-24 a method section passed paragraph by paragraph, and an independent reader then found that its central
reason came last and that one theorem was told three times.

- New Section pass (`references/section-pass.md`), run before the paragraph audits when a whole subsection is audited: a
  skeleton table, then four questions on the argument, repeats, blocks a reviewer would skip, and shared properties
  presented without credit. It ends with a brief for one fresh reader, started only when the author agrees.
- Check 9: a sentence that reads a formula claims only what the formula fixes. The sign of a gradient is not the
  direction of the optimizer's step.
- The check loads `notation-audit` for the symbols of a method paragraph, and `notation-audit` now lists a factor that a
  later step cancels as a candidate.
- Eval 15 covers the Section pass. Sonnet subagents found all six planted defects with the released version; the
  previous version found five of six there and none of three on a real section, where the Section pass found two in both runs.
- Not solved: a rewrite of Check 4, meant to catch paragraphs joined only by a shared symbol, caught the test case in
  one of two final runs and was withdrawn. Check 4 is unchanged.

## deai-latex reads contrasts by what they do — v1.0.58

On 2026-12-24 the skill took in measurements published since September, listed with their limits in
`references/vocabulary.md`.

- "X rather than Y", "X, not Y" and "not X but Y" are counted and read one by one. A contrast stays when its rejected
  side is a real option, and loses that side when it only declines a claim nobody made. There is no rate limit.
- A third list item goes only when it repeats or generalizes the other two.
- Sentence length is left alone unless the author's earlier version shows merged sentences.
- The step-6 check also looks for a synonym where the passage repeated its word, and for sentences split without a finding.
- The log opens with what the author has to decide.
- `audit_style.py` prints a `contrast (read each)` row in `count` and `compare`; both commands are called as before.

## oral-paragraph-audit: one standard check, structure first — v1.0.57

On 2026-12-24 the skill passed a section opening that listed steps before its claim, and it showed a rewrite that had
not been through the full check. Both misses led to the changes below.

- Every audit now has one format: decisions, structure, one block per sentence, nine check lines, the revised paragraph
  and a second audit of it. The separate Audit, Rewrite and Walkthrough shapes are gone.
- Structure is settled before the sentences: the first sentence states the point, and a paragraph that opens a section
  gives one claim and then one sentence per part, in order.
- The de-AI check loads `deai-latex` and reads for words, sentences and paragraphs; a script report alone is not a pass.
- A result sentence that changes the metric or the baseline names the new one before its verb.
- Applying approved edits gives a short report that ends with a `Recheck:` line.
- Eval 14 covers overview paragraphs and points that come last. All 13 cases, six of them private, met their expected behaviour with Sonnet
  subagents; seven small wording fixes came after that run and were not retested.

## Register the remaining installed skills — v1.0.56

On 2026-12-24 the nine installed skills that the manifest did not list were traced to their sources.

- Added: `academic-rebuttal` (own) and `evaluating-llms-harness` (Orchestra-Research/AI-Research-SKILLs `0a9ded4`, MIT,
  unmodified).
- Listed under `local_only_skills` and not copied here: `rebuttal-response` and `review-revision`
  (M1n-n9/paper-lifecycle `da8a231`, no license), and `agent-reach` (locally edited, removed from this repository on
  2026-07-19).
- Retired from `~/.claude/skills/`: `review`, `to-issues`, `to-prd` and `writing-great-skills`. Upstream replaced them
  with `code-review`, `to-tickets`, `to-spec` and `writing-for-agents`.
- `reviewer-view-paper` sends code reviews to `code-review` only.

## Prompt audit fixes for Opus 5.6 — v1.0.55

On 2026-12-23 the user-level configuration was audited for instructions that are out of date or contradict each other.

- `paper-writing`: the submission gate called a removed verifier script. Phase 6 now reads the three audit artifacts
  itself; a missing audit is NOT RUN and the report says `Submission-ready: no`. Round 2 reviews use a fresh thread.
- `upload-hf`: every proxy instruction follows the Step 3 probe instead of always stripping the proxy.
- `figure-pipeline`: FigureSpec JSON is edited and re-rendered with `figure-spec`.
- Twelve skills drop pointers to shared files that are not installed and keep the rule in place, and ten drop calls to
  skills that are not installed. The `oracle-pro` reviewer override and the silent write-retry rule are gone.
- Emphasis in capitals is restated plainly in six skills; every constraint stays.
- `USER_CLAUDE.md`: the ADHD reply style is scoped to replies to Dr.Z.
- `auto-review-loop` starts every review round in a fresh Codex thread and no longer tells the reviewer what changed
  since the last round. Only the rebuttal ruling within a round resumes a thread.
- `~/.claude/skills/` loses 94 folders, none of them in this repository's current user-level set: 69 `gsd-*` skills and
  `academic-research-suite` (Codex builds), `run-pipeline` and `run-gpu-experiment` (project-scoped), seven
  integrity-audit skills that need a Codex MCP tool this machine no longer has, and 15 skills retired in v1.0.27,
  v1.0.29 and v1.0.30 that had reappeared.

## Figure skills: straight lines and one question per panel — v1.0.54

- `mingxu-figure-style`: the hand-drawn look now comes from the lettering and the colour. Lines are straight and outlines thin
  (about 0.10-0.12x the body text size), after measuring the vector content of three published overviews.
- `mingxu-figure-style/scripts/pen_strokes.py`, added in an earlier release, is removed because uneven lines did not match those figures.
- Result plots start from three decisions: one question per panel, a scale that shows the claim, and one meaning per colour
  in the whole paper.
- `paper-figure/references/composition.md` describes the same look and no longer points to the removed script.

## oral-paragraph-audit learns from its own misses — v1.0.53

On 2026-12-23 the skill was revised from defects that its own audits and rewrites had let through in one paper's
abstract and introduction. Codex then ran the old and the new version blind on invented paragraphs.

- A Revised text is audited as if another author had written it before it is shown.
- New checks: the antecedent of every "both", "them" and "too"; a baseline or metric that changes between result
  sentences; evidence pointers to empty or pending table cells; a stronger result that the table supports.
- An Introduction gap paragraph names the methods it faults and leaves the paper's own numbers to the results.
- The recheck after an edit looks for lost acronym expansions and citations, and for the same defect elsewhere.
- Audits open with `Decisions for the author:`, and a request to go sentence by sentence gets a walkthrough.

## Pen strokes for PowerPoint figures and a save check for plots — v1.0.52

On 2026-12-22 the drawing skills were tried on a method slide and two plots they had not been tuned on.

- New `mingxu-figure-style/scripts/pen_strokes.py` redraws the lines of any PowerPoint slide as hand-drawn strokes that
  stay editable; text, colours, line widths and arrowheads do not change. Presets it does not know are listed and left alone.
- `paper-figure`'s `figkit.save` stops when a legend covers data or something runs off the page, the two errors the
  trial plots showed.

## Framed axes for plots, panel ink for hand-drawn overviews — v1.0.51

On 2026-12-22 two recolours of the same figures still read as generated; two outside reviews named the drawing style,
and at least 28 of 42 award and efficiency papers with data plots draw four-sided axes.

- `paper-figure` (`figkit.py`, `gallery.py`, `plots.md`) and `mingxu-figure-style` now draw plots in ordinary framed
  axes with ticks, a light grid and regular weight; panel names go below, claims go in the caption. Ours is blue, the
  compared methods are black and greys, vermilion stresses one thing per figure. This replaces the v1.0.50 palette.
- `mingxu-figure-style` writes hand-drawn overviews in the ink of each panel and describes pen-stroke lines.
- `figure-audit` gains the signal G10 (infographic drawing without axes), and `figure-pipeline` its repair.

## Black text and a measured palette for the drawing skills — v1.0.50

On 2026-12-22 the navy/terracotta/teal palette with slate text was replaced in the own drawing skills, after an author
read it as generated and 286 vector figures from 49 award and LLM-efficiency papers were measured: a median 98% of
their figure text is black, their greys are neutral, and a figure uses about two hues.

- `mingxu-figure-style` and `paper-figure` print every word in black, keep greys neutral, give the compared methods a
  blue family and ours orange, and list two measured alternatives (greys with one crimson, Okabe-Ito).
- `figure-audit` gains the generated-look signal G9 for the old palette, and `figure-pipeline` its repair.

## Hand-drawn method figures restored — v1.0.49

On 2026-12-22 the hand-drawn look came back as a named option: v1.0.48 had dropped it from `paper-figure`.

- `mingxu-figure-style` now describes the hand-drawn variant for method overviews (handwritten labels, serif math,
  numbered badges, one accent per stage), from SAE-FD Fig. 1 and SLIM Fig. 1.
- `paper-figure/references/composition.md` offers two looks, plain and hand-drawn, and a revised figure keeps its own.

## Plot templates and automatic figure checks — v1.0.48

On 2026-12-22 the own drawing skills gained a data-plot side, after a survey of public figure skills and 2026
award papers. No upstream skill changed.

- `paper-figure` renders two candidates that encode the claim differently, at final width, before one is chosen, and
  shows old and new when a figure replaces one already in the paper.
- New `references/plots.md` maps eight kinds of claim to a composition, with runnable templates in `scripts/plots/`
  (`python3 gallery.py OUT_DIR`, synthetic data).
- New `scripts/check_plot.py` reports text collisions (through `nature-figure`'s collision audit), the smallest text,
  the fonts and colours that merge in grayscale. `figure-audit` and `figure-pipeline` call it too.
- `references/composition.md` drops the colour-per-stage frames and the handwritten-font advice (restored in
  v1.0.49); figures start unframed, with the main object largest.
- `mingxu-figure-style` gives the accent colour to the subject of the claim, which is not always the method.

## Upstream refresh — v1.0.47

On 2026-12-16 every upstream skill that had fallen behind was re-copied from its upstream head;
`sync_user_level.py --verify` now reports all of them current.

- 51 skills follow their upstream: 18 mattpocock (`ask-matt`, `code-review`, `codebase-design`, `domain-modeling`,
  `grilling`, `handoff`, `implement`, `implement-spec`, `improve-codebase-architecture`, `research`, `retro`,
  `setup-matt-pocock-skills`, `setup-ts-deep-modules`, `tdd`, `teach`, `to-tickets`, `wayfinder`, `wizard`),
  15 sci-brain (`autoresearch`, `brainstorm-ideas`, `create-advisor`, `dump-chat-history`, `how-to-analyze-dialog`,
  `how-to-build-kb`, `how-to-download-ref`, `how-to-flow`, `how-to-review-figure`, `how-to-write-ideas-report`,
  `know-me-better`, `review-paper`, `survey`, `write-paper`, `write-slides`), 6 Supervisor-Skills
  (`benchmark-paper-template`, `drawio-reconstruction`, `figure-designer`, `idea-evaluator`,
  `pre-submission-reviewer`, `tech-paper-template`), 4 FSE (`fse-camera-ready`, `fse-review-process`,
  `fse-submission`, `fse-workflow`), 2 ARIS (`analyze-results`, `run-experiment`, plus
  `shared-references/compute-env-contract.md`), and `archify`, `drawio-skill`, `humanizer`, `nature-figure`,
  `ppt-master` and `slide-maker`.
- Files the upstream deleted are deleted. Local-only files (`PROVENANCE*`, `INSTALL_NOTE.txt`) stay, and
  `ppt-master` still leaves out `scripts/gemini_watermark_remover.py`; no other script under `scripts/` removes
  watermarks (its image backends only pass `watermark: false` to generation APIs).
- `archify` moves to 3.3.5 and relicenses from MIT to Apache-2.0; code from before the switch keeps MIT
  (`LICENSE-MIT`, `NOTICE`). `third-party-licenses/archify-src/` holds all three files. Its description now also
  offers one-page Explainers and Code Analysis.
- `chief-of-staff` is retired: upstream renamed it `ea` (mattpocock `4cf254e`), which is not installed.
- `drawio-reconstruction` moved upstream to `others/drawio-reconstruction`; the manifest follows.
- `sync_user_level.py --verify` reported files an upstream added after the pinned commit as local deletions
  (`MODIFIED locally`); it now reports them as `behind upstream` and keeps `MODIFIED` for files that existed at the pin.
- The four version fields, left at 1.0.45 by v1.0.46, move to 1.0.47.

## Port the Codex drawing-skill revision — v1.0.46

On 2026-12-16 the Codex copies of the drawing skills were revised; at Dr.Z's request the Claude side follows.

- `paper-figure` is rewritten around the reader's task: state what each figure must convey, compose from real
  published figures (`references/composition.md`), deliver native editable PowerPoint/Figma drawings
  (`references/editable.md`; `scripts/check_pptx.py` is a structural preflight) or reproducible plots, then verify
  arrows, data and print size in that order. It keeps the `/paper-writing` contract: it reads the Figure Plan of
  `PAPER_PLAN.md` and writes `figures/latex_includes.tex`.
- `figure-audit` gains the ICML 2027 figure rules, checked against the live template and author instructions on
  2026-12-16, and a procedure-figure check in Phase 2.
- `paper-writing` Phase 2b defaults to `editable` (`/paper-figure`); `figurespec`, `mermaid`, `image`
  (`/paperbanana`, a raster layout draft to redraw as vector) and `false` remain.
- `figure-spec` returns. v1.0.30 retired it because `figure_renderer.py` was missing; it now ships the ARIS renderer
  (git blob `11e22656`, MIT) and covers FigureSpec JSON only.
- New `mingxu-figure-style`: Mingxu Zhang-inspired editorial styling for method diagrams and Matplotlib plots, with
  WCAG-checked palettes and print gates. Its corpus notes keep style observations only.
- `paper-illustration` is retired, as on the Codex side; `figure-pipeline`, `auto-review-loop` and
  `mingxu-figure-style` redirect their pointers, and AI raster drafts go to `paperbanana`.

## Codex calls move to gpt-6.3-astra — v1.0.45

Changed on 2026-12-12 after GPT-6.3 Astra launched in Codex (2026-12-11) with three times the GPT-6.2 Astra usage.
Dr.Z chose Astra for all Codex work, replacing the 2026-11-28 split that sent ordinary work to sol.

- `shared-references/codex-cli.md`: ordinary work runs on `gpt-6.3-astra` at high, brainstorms and debates on
  `gpt-6.3-astra` at xhigh, and input that will not fit Astra's 272K context on `gpt-6.2-sol` at high (Sol has 500K).
  Every skill that named `gpt-6.2-sol` or `gpt-6.2-astra` now names `gpt-6.3-astra` at its row's effort; the example
  model lists keep `gpt-6.2-sol` as the alternative.
- `gpt-6.3-astra` needs Codex CLI 0.177.3; 0.171.0 rejects it with "not supported when using Codex with a ChatGPT
  account". The local `codex` wrapper now runs 0.177.3, and `codex-cli.md` records the requirement.
- On CLI 0.177.3, `--disable multi_agent` no longer removes the v2 sub-agent tools (`spawn_agent`, `wait_agent`).
  The `codex-cli.md` templates and `codex-review`'s call shape add `-c agents.enabled=false`, which does (first
  request 16.1K → 12.8K input tokens; a resume keeps it off).
- The config default in `$CODEX_HOME/config.toml` stays `gpt-6.2-sol` at medium: it is Dr.Z's everyday Codex config,
  which skills leave alone and override per call. `codex-cli.md` and `USER_CLAUDE.md` had said high; both now give
  the real value.
- Verified on CLI 0.177.3 through the `codex-cli.md` templates: `gpt-6.3-astra` at xhigh answered in 11 s, its
  `exec resume` at high in 12 s, `gpt-6.3-astra` at high with `-i` a PNG in 13 s, and `gpt-6.2-sol` at high with `-i`
  in 10 s; the session logs record those models and efforts.

## Add colab (local only)

Installed on 2026-12-04 at Dr.Z's request.

- `colab` is the skill of Dr.Z's Colab kit (`colab-kit-20261204`), which runs detached GPU/TPU jobs on Google Colab
  and mirrors their results to Google Drive. `~/.claude/skills/colab` is a symlink into the kit at
  `~/huicheng/colab/skill`, so the skill is not copied here; the manifest lists it under `local_only_skills`.
- On this machine `colab-job run` starts each run's watchdog as a `sandbox-job`, so it outlives the Claude session.
  `USER_CLAUDE.md` gains a usage note with the restart command.

## Codex model and effort by scenario — v1.0.44

Fixed on 2026-12-01 after Dr.Z asked which model and effort Codex calls use. Dr.Z's rule of 2026-11-28 is
`gpt-6.2-sol` at `high` for ordinary Codex work and `gpt-6.2-astra` at `xhigh` only for deep brainstorming and
multi-round discussion; the skills still pinned astra at xhigh on every call.

- `shared-references/codex-cli.md` opens with a scenario table: review, verification, correctness checks, debugging
  and extraction run on sol at high; the debates, idea generation and `codex-skill-optimizer`'s blind review and
  debate run on astra at xhigh; sol at high when unsure. Its command templates take `<model>` and `<effort>`, and
  every call, resume included, passes both.
- Moved to sol at high: `codex-review`, `codex-paper-adversary`, `codex-experiment-critic`, `codex-debug-pair`,
  `research-review`, `auto-review-loop`, `auto-paper-improvement-loop`, `experiment-bridge`, `novelty-check`,
  `figure-audit`, `paper-plan`, `paper-write`, `paper-figure`, and the reviewer text in `paper-writing`,
  `research-pipeline` and `research-lit`.
- Kept on astra at xhigh: the debates in `debate-protocol.md` (`codex-debate`, `tri-debate`), `idea-creator`'s
  Phase 2 idea generation (now pinned there, so the sol `REVIEWER_MODEL` that `idea-discovery` passes down does not
  reach it), and `codex-skill-optimizer`'s own calls. That skill's craftsmanship standard for other skills now asks
  for the table's row instead of `xhigh`.
- `codex-review` and `auto-review-loop` said a missing effort falls back to `low`; the config default was `medium`.
  Later on 2026-12-01 Dr.Z raised it to `high` in `$CODEX_HOME/config.toml` (a bare call then ran on
  `gpt-6.2-sol` / `high`), and the skills now point at `codex-cli.md` for the default instead of naming it.
- Verified: a live call through the new template with `-m gpt-6.2-sol`, `high` and `-i` a PNG answered in 11 s, and
  the Codex session log recorded `gpt-6.2-sol` / `high` (CLI 0.171.0, 2026-12-01).

## Add paperbanana — v1.0.43

Installed on 2026-11-25 at Dr.Z's request.

- `paperbanana` (upstream, `skills/figures/`) is the `skill/` folder of
  [dwzhu-pku/PaperBanana](https://github.com/dwzhu-pku/PaperBanana) at `9ceea03`, copied verbatim. It turns a method
  text and a caption into an academic diagram through Retriever, Planner, Stylist, Visualizer and Critic agents
  (arXiv 2601.23265, ICML 2026 Spotlight), with PaperBananaBench as retrieval references.
- The skill calls the full repository: it is cloned at `~/huicheng/PaperBanana` with a Python 3.12 `.venv` and the
  `diagram` split of PaperBananaBench. `USER_CLAUDE.md` names that root, since the skill's `run.py` resolves the
  repository from its own location.
- License: the repository is Apache-2.0 (copied to `workspace/third-party-licenses/paperbanana/`); the SKILL.md
  front matter says MIT-0.

## Add bestpaper-writing — v1.0.42

Installed on 2026-11-25 at Dr.Z's request.

- `bestpaper-writing` (upstream, `skills/drafting/`) is copied verbatim from
  [gulucaptain/Best-Paper-Writing-Skill](https://github.com/gulucaptain/Best-Paper-Writing-Skill) at `b9eff99`. It
  drafts or strengthens an ML/CV paper's title, abstract and introduction (also method, experiments and a figure
  plan) from a project description, its intake form or a pasted abstract, using a corpus of 60 CVPR/ICCV/NeurIPS
  award papers and its own checkers (`check_draft.py`, `check_figures.py`).
- Licenses: the skill's original content is CC BY 4.0 (copied to `workspace/third-party-licenses/best-paper-writing-skill/`);
  parts are adapted from Master-cai/Research-Paper-Writing-Skills (MIT, `LICENSE-base-skill`, also the base of
  `research-paper-writing`). Exemplar sentences quoted from published papers are not CC BY: their authors keep the
  copyright (`NOTICE.md`).
- Installed for Claude only. The upstream `install.sh` also writes `~/.agents/skills/` for Codex; it was not run.
- `workspace/USER_CLAUDE.md`: the "Abstract and introduction" routing row sends ML/CV abstract and introduction
  drafting to `bestpaper-writing` and keeps `intro-drafter` for other technical papers.
- The README skill count read 127 while 129 skill folders existed; it now reads 130.

## Verify and widen with every debate opponent — v1.0.41

Agreed by all three models in the 2026-11-22 tri-debate pilot. Kept as a separate commit because it changes
`codex-debate`'s behaviour.

- The two rules that were Carbon-only now apply to every opponent, so `codex-debate` gains them. They sit under
  "Opponent rules" in `shared-references/debate-protocol.md`.
  - Claude opens each checkable claim when it arrives and marks a disproved one `[refuted: <source fact>]`.
  - Every blind opening asks for "Alternatives Outside the Framing". When an existing implementation is relevant,
    the section also asks which design would win if it could be replaced at no cost.
- `tri-debate` drops its own copy of these rules.

## Share one debate protocol; add tri-debate — v1.0.40

Added on 2026-11-22 at Dr.Z's request, after a hand-run three-way pilot debate on this very design.

- `shared-references/debate-protocol.md` now holds the debate protocol that was `codex-debate`'s body. It names each
  model "the opponent" and has a Participants table: Codex and Carbon calls, read-only lines, exchange files and
  ledger labels. Carbon's two rules moved there too. The two-party round templates sit in one "Two-Party Round
  Messages" section. The text is otherwise unchanged (checked line by line). The record template moved to
  `shared-references/debate-record-template.md` and is participant-generic. The agy call form moved to
  `shared-references/agy-cli.md`. `codex-debate` and `agy-debate` are now short entry points, so `agy-debate`'s
  substitution table and `codex-debate`'s dependency note are gone.
- `tri-debate` (own, `skills/cross-model/`) runs the same protocol with Codex and Carbon together and replaces only
  the two-party round messages:
  - Blind openings run in parallel.
  - Every claim is verified before anyone sees another position.
  - Arguments are relayed verbatim, grouped by claim, warrant and caveat, without authors, counts or confidence.
  - One focused round (break → repair or concede → update when requirements are testable).
  - A final round where each model endorses each merged item or names the smallest change it needs.
  - A 2–1 split is never reported as consensus.
- Most rules came from the pilot (exchange kept outside the repository). Two were added afterwards and were not
  debated: the red-team request rides in the final round, and an adopted change counts as endorsed only by the
  model that proposed it. Claude, Codex (`gpt-6.2-astra` xhigh) and
  Carbon each wrote a blind opening, then argued one focused round and one endorsement round, taking ~18 minutes of
  model time in total.
  - All three openings chose the shared protocol.
  - Carbon found that `codex-debate`'s rounds embed Claude's reply in the next prompt, so three parties need their
    own lockstep flow.
  - In the endorsement round, Codex quoted three caveats of its own that Claude's merge had dropped. That is why the
    final round asks each model to quote misrepresented words.
  - The design leans on Shu 2026 (arXiv 2609.26145): one debate round erased most of the disagreement that
    verification needed, and showing peers' verdicts alone reproduced 91.5% of that collapse (figures from the abstract). It also leans on He et
    al. 2026 (arXiv 2606.29270): in three-model splits the minority was right in about a quarter of cases.
- `shared-references/codex-cli.md`: pass `-o` through `realpath -m`. Inside the sandbox `~` is a symlinked home, and
  Codex rejects a path through it with "Not a directory" (reproduced with CLI 0.167.0).

## Pin the model on Codex follow-up calls — v1.0.39

Fixed on 2026-11-22 after Dr.Z asked whether Codex calls default to `gpt-6.2-astra` at `xhigh`.

- `shared-references/codex-cli.md` documented `codex exec resume` without `-m` or the effort, so every follow-up
  round ran on the config default. A test thread with CLI 0.167.0 showed turn 1 (new thread) on
  `gpt-6.2-astra xhigh`, turn 2 (the documented resume) on `gpt-6.2-sol medium`, and turn 3 (resume with
  `-m gpt-6.2-astra -c model_reasoning_effort=xhigh`) back on astra xhigh. Session logs show real skill runs on
  2026-11-20, 11-21 and 11-22 whose later rounds ran on `gpt-6.2-sol`; some callers passed the effort but not the
  model. The resume form now repeats the first call's model and effort. All 20 skills that use `codex exec resume`
  point to this file.
- `workspace/USER_CLAUDE.md`: the Codex line now says to pin the model and effort on `exec resume` too.

## Add agy-debate — v1.0.38

Added on 2026-11-22 at Dr.Z's request.

- `agy-debate` (own, `skills/cross-model/`) runs `codex-debate`'s protocol with Gemini 4 Carbon (High) as the
  opponent, called through the Antigravity CLI `agy`. It reads `../codex-debate/SKILL.md` and swaps every Codex call
  for one agy call form, so the protocol keeps a single source. Two rules are added for Carbon: Claude opens each of
  Carbon's checkable claims when it arrives, and an unopened claim leaves every crux status unchanged; the blind
  opening also asks for at least one option outside the question's framing.
- Every agy call is read-only through deny rules:
  `--settings '{"permissions":{"deny":["write_file(*)","command(*)","mcp(*)"]}}'`. Tested on 2026-11-22 with agy
  1.5.14 in this repository: writes and shell commands come back to Carbon as tool errors and the turn continues;
  reads by exact path, inside or outside the repository, and web search work, but fetching a page needs the denied
  shell, and a blind opening took 553 s. `--mode plan` did not stop a write,
  and `permissions.allow` entries passed through `--settings` had no effect. With the shell denied Carbon has no
  listing or search tool, so the evidence packet gives absolute paths.
- `codex-debate` gains a note naming `agy-debate` as a dependent, so renaming its sections or template lines also
  updates the substitution table.
- `workspace/USER_CLAUDE.md` gains the agy call form and the Codex-versus-Carbon usage line.
- v1.0.37 left the four manifest version fields at 1.0.36; this release sets all four to 1.0.38.

## Add AI-infra and architecture-venue skills — v1.0.37

Installed on 2026-11-13 at Dr.Z's request, for AI-infra research aimed at architecture venues.

- Three ARIS skills, copied verbatim at `8f49392` into `skills/experiments/` (`system-profile`, `dse-loop`) and
  `skills/drafting/` (`writing-systems-papers`), plus the ARIS `shared-references/external-cadence.md` that
  `dse-loop` reads.
- Plugins (user scope), so each keeps its repository layout: `isca-skills`, `micro-skills`, `hpca-skills` and
  `asplos-skills` 1.1.0 from the `awesome-journal-skills` marketplace (brycewang-stanford/Awesome-Journal-Skills, MIT;
  their skills read `../../resources/`, which a flat copy would break), and `ai-infra-auto-driven-skills` 0.10.0 from
  BBuf/AI-Infra-Auto-Driven-SKILLS (no license; serving benchmarks, profiler analysis, capacity planning). Plugin
  files are not snapshotted here.
- Fourteen eunomia-bpf/research-skills skills (`bc0de66`) are installed in `~/.claude/skills/` only. That repository
  has no license, so they are not copied into this public repository; the manifest lists them under
  `local_only_skills`, and `sync_user_level.py` now skips those names instead of reporting them as missing folders.

`workspace/USER_CLAUDE.md` gains a routing row for systems and architecture venues and two usage notes on these
installs. The snapshot also picks up three lines already live in `~/.claude/CLAUDE.md`: fewer tool calls and
staying in the current session, the separate bulk link for large downloads, and the paper-retrieval reference.

## Record project-scoped superpowers and skill-creator; sync the subagent cap — v1.0.36

`superpowers` (6.4.1) and `skill-creator` were installed on 2026-11-02 at project scope for agentic-infra only (its
`.claude/settings.json`; agentic-infra PR #77), not user-wide. `workspace/USER_CLAUDE.md` therefore drops
`superpowers` from the "Not installed" list and names both as project-scoped; the v1.0.17 note on the user-wide
uninstall still holds. The snapshot also picks up a line already live in `~/.claude/CLAUDE.md` since 2026-11-02: at most
5 subagents at a time, including those a skill dispatches. No skill changed.

## Fit the cross-model skills to their real use — v1.0.35

Changes from the real runs of five own skills in the 30 retained days of transcripts (`codex-review` 24 invocations,
`codex-debate` 20, `codex-skill-optimizer` 1, `codex-debug-pair` and `codex-paper-adversary` none). `codex-review`'s
round-1 prompt gains a dimension set for text (docs, plans, issue bodies, research notes, paper sources, agent
instructions): 10 of its 24 runs reviewed no code, and Claude either rewrote the dimensions ad hoc or applied the code
set to a docs-only PR. `codex-debate` keeps the exchange in a persistent scratch directory outside the repository and
copies the saved record to `docs/debates/` only when the project keeps records there and nothing in it is unpublished
(three of five recorded runs had already moved it out); it gives Codex the repository as `cwd`, and its description no
longer points at a nonexistent `/codex consult`. `codex-skill-optimizer` adds a real-use step with
`scripts/skill_runs.py`, which summarizes a skill's past invocations (Skill tool calls and slash commands) from
`~/.claude/projects/*/*.jsonl`; its craftsmanship standard asks for `codex exec resume` and `xhigh` instead of a "reply
endpoint" and max reasoning, and its research agent runs only where subagents are allowed. `codex-paper-adversary`
attaches review-critical figures with `codex exec -i` (tested live with gpt-6-astra on 2026-11-02) instead of
describing them, and `codex-debug-pair` lets Claude run GPU checks where it has the hardware. No MCP-era "reply
endpoint" or `codex-reply` wording is left in the family. `workspace/USER_CLAUDE.md` adds one line: when the user asks
for the advisor and Codex together, the advisor is consulted before Codex's reply is read. A two-round Codex review of
this release hardened `skill_runs.py` against damaged lines, malformed fields and harness messages taken for user input;
the fixes after round 2 were tested against Codex's probes but not reviewed again.

## Cap codex-experiment-critic rounds and persist its artifacts — v1.0.34

Fixes from the skill's eight real invocations in six sessions (2026-10-01 to 10-23). A new Round Budget section allows
one Codex round by default and a second, delta round only after a revision; a third needs the user to ask for it, and
minor findings are recorded rather than fixed. One earlier run resumed four times on the same plan, and in another,
round 2 still returned REVISE with three new findings. Claude's pre-assessment, and the advisor's if consulted before
Codex replies, is now written to a file before Codex is called, so the Phase 5 cross-check can be audited after
compaction. The packet, replies and `threadId` go to a persistent directory outside the repository instead of `/tmp`.
Codex now gets the repository as `cwd` and is asked to read the implementing code paths rather than function names
alone, replacing the outdated "Codex can't run it" line. The reviewer persona takes the plan's field, and the category
examples are marked as LLM-compression illustrations.

## Install the hallmark plugin; decline impeccable — v1.0.33

`hallmark` (Nutlope/hallmark 2.0.0, MIT, commit `4f6a46c`) is installed as a user-scope plugin from its own
marketplace and is invoked as `/hallmark:hallmark`; like the other plugins it stays outside this repository. Its browser
checks (`sloplint --render`, screenshots) need `puppeteer-core` and Chrome, neither installed here; the static checks run
without them. `impeccable` (pbakaus/impeccable 4.8.0) is declined at the user's request (2026-11-01): its plugin registers
SessionStart, PostToolUse (`Edit|Write`) and Stop hooks that run a downloaded engine binary in every project and
session. `workspace/USER_CLAUDE.md` lists it under "Not installed". No routing row is added: hallmark's description
limits it to new websites and pages, which no installed skill covers; no routing probe was run.

## Settle routing overlaps in own-skill descriptions; add deai-latex evals — v1.0.32

Four own skills now carry the triggers that routing rows used to supply: `figure-audit` drops "图好不好看" (one
standalone figure's look), `paper-plan` triggers only on outlines and sends a technical paper's logic skeleton to
`tech-paper-template`, `research-lit` adds "看看这篇论文" and "读一下这篇论文", and `paper-presubmit-audit` adds "review
my paper". The routing table in `workspace/USER_CLAUDE.md` keeps four rows, each for an overlap among upstream or plugin
skills that flipped in routing probes without its row. Semantic Scholar, DBLP and OpenAlex mechanics move to
`~/.claude/reference/literature-apis.md` (not in this repository); the snapshot keeps the key location and the
never-print rule, and picks up the Triton/cuda-compat line from another session.

`deai-latex` gets evals in the repository's format: four synthetic cases (seeded intro, clean control, the author's
earlier draft as baseline, a meaning trap), five trigger prompts and the runner with its pytest. One Sonnet run, re-graded
on its cached outputs after Part 1 markers were scoped to the rewritten text, passes 62/62; Opus and trigger runs were
not made. Case 03 makes the skill save a synthetic baseline in `~/.claude/deai-baselines/` that later cases see (04
skipped it as a different section); the runner header says to delete it after a run.

## Retire the Nature suite except nature-figure — v1.0.31

Seventeen `nature-*` skills are retired from `~/.claude/skills/` and this repository at the user's request; only
`nature-figure` stays, with `nature-shared`, whose files it reads. Their READMEs and `nature-shared` still name the
retired skills; as upstream copies they stay unedited.

## Retire ten unused skills and three plugins — v1.0.30

Ten skills with no call on this machine since 2026-10-01, each overlapped by a skill in use or outside research
work, are retired from `~/.claude/skills/` and this repository: own `figure-spec` (its `figure_renderer.py` was
missing; architecture figures go to figgenie), `polish-english-paper` (covered by `paper-polish`,
`oral-paragraph-audit` and `deai-latex`), `paper-arch-diagram`, `experiment-plot-advisor` and `meta-optimize`, and
upstream `citation-verification`, `vibe-research-workflow`, `aihot`, `hv-analysis` and `khazix-writer`, with the
now-unused claude-scholar and khazix-skills licenses. The `plugin-dev`, `claude-scientific-writer` and
`planning-with-files` plugins are uninstalled. `deai-latex`, `shorten-latex`, `figure-pipeline` and
`paper-writing` drop or redirect their pointers; `nature-academic-search` still names `citation-verification`, as an
upstream copy it stays unedited. The `skills/utilities/` folder is gone with `aihot`.

## Retire eight unused skills — v1.0.29

Eight upstream skills unused on this machine since 2026-10-01 are retired from `~/.claude/skills/` and this
repository: `storage-analyzer` (macOS and Windows only), `feishu-notify` (no `~/.claude/feishu.json`; the ARIS
skills read that file themselves), and the TypeScript/JavaScript tools `migrate-to-shoehorn`, `prototype`,
`scaffold-exercises` and `setup-pre-commit`, plus `git-guardrails-claude-code`, which installs a command-blocking
hook like the `guard-destructive.py` hook the user unregistered on 2026-10-15, and `neat-freak`. `ask-matt` still suggests `/prototype`; it is an upstream copy and
stays unedited. `workspace/USER_CLAUDE.md` also picks up the user-level sandbox `/tmp` rule.

## Upstream refresh and sci-brain dependencies — v1.0.28

Thirteen upstream skills are re-copied from their upstream heads: `analyze-results`, `feishu-notify`, `paper-compile`
and `run-experiment` (ARIS, plus the ARIS `shared-references/compute-env-contract.md` that `run-experiment` reads), `archify`, `ppt-master`, `slide-maker`, and six `nature-*` skills. `ppt-master` still
leaves out `scripts/gemini_watermark_remover.py`, which strips the Gemini provenance watermark.
`scientific-visualization` is restored verbatim; the user-level `CLAUDE.md` tells Claude to skip its citation
section. The installed sci-brain skills call nine sci-brain skills that were missing, now installed:
`brainstorm-ideas`, `how-to-write-ideas-report`, `how-to-build-kb`, `how-to-technical-writing`,
`how-to-analyze-dialog`, `dump-chat-history`, `write-paper`, `review-paper` and `autoresearch`.

## Skill origins and upstream sync — v1.0.27

Each manifest entry now records `origin`: `own` skills may be edited here; `upstream` skills stay identical to
their upstream (`source`, `upstream_path`, `upstream_commit`). Seventeen skills listed as originals derive from
ARIS and are marked `derived_from`; four ARIS skills and `decision-mapping` turned out to be verbatim upstream
copies. Fourteen skills whose upstream removed them are retired: `batch-grill-me`, `decision-mapping`,
`design-an-interface`, `edit-article`, `obsidian-vault`, `qa`, `request-refactor-plan`, `resolving-merge-conflicts`,
`ubiquitous-language`, `how-to-dump-dialog`, `idea-writer`, `import-dialog`, `soul-extraction`, `survey-writer`.
The mattpocock skills follow upstream `49dd158`, adding `diagnosing-bugs`, `implement-spec`, `pr`, `retro`,
`chief-of-staff` and `wait-what`. `workspace/sync_user_level.py` performs the sync and the upstream check.

## Launch-style paper sweep — v1.0.26

defensive-writing-sweep adds a Launch rule beside Boundaries: a paper is a launch, not a work report. New candidate
kinds are self-weakening words, staged losses (including figure annotations on comparisons the paper's own test does
not win), under-claims (stronger numeric results the paper already reports elsewhere), process narration, me-too
likenesses, invited comparisons, one-sided caveats and closing doubts. A Keep-on-purpose class list marks where
reframing stops: scope words, grounded limitations, prespecified analyses including unfavourable sensitivity checks,
evaluation-set reuse and audit coverage, and run provenance. The report groups candidates into Delete, Rewrite, Add
strength and Keep on purpose. The manifest hash is updated.

## Agent-scale review and monitoring — v1.0.25

Lessons from Anthropic's "Redesigning source control" post. codex-review's environment envelope gains a trust-boundary
axis: naming a caller, internal service or input file as trusted makes findings that only re-validate it immaterial.
monitor-experiment reads local `sandbox-job` jobs (`status`, `logs`, and the per-run training log found through the
job's `request.json`) and adds a Watch mode that runs under `/loop`, reports only per-tick changes, and ends the loop
once the job has a final result. `USER_CLAUDE.md` adds two rules: a project-specific correction becomes a "use X for Y"
rule in that project's agent doc, and changes to results-bearing code name the 1–3 lines to read. The manifest hashes
for both skills are updated.

## figure-audit exemplar cards — v1.0.24

figure-audit's exemplar comparison (`references/top-venue.md`) now picks its two or three bar exemplars from the
task-type index of a local exemplar-card file when one is present (each card gives the exemplar's figure contract, its
devices by B/G row and what not to copy), and diagram exemplars from the cards' diagram tier; without the file it falls
back to the B table's plots and FigGenie as before. RL-Reasoning joins the bar tier it was already cited from. The
manifest's `notation-audit` SKILL.md hash is corrected.

## Skill routing by scenario and project-scoped skills — v1.0.23

`workspace/USER_CLAUDE.md` rewrites the skill-routing tables: one row per scenario names a default skill and the
condition for each alternative, figures get their own table by figure type, and ARS (`academic-paper`,
`deep-research`, `sr-screener`, `academic-paper-reviewer`) has rows for planning, abstracts, citation checks, review
responses, format conversion and disclosure. The table was cross-checked against every installed skill and reviewed by
Codex. `propose`, `run-gpu-experiment`, `tutorial` and `write-paper-section` (SVD_LLM) and `run-pipeline`
(Lean-QIT-Agent) move to `project-skills/<project>/` and leave the user-level installation; `polish-english-paper`
drops its pointer to `write-paper-section`.

## figure-audit, figure-pipeline and new figure skills — v1.0.22

`figure-audit` now judges figures against the top-venue bar as well as the floor. Each figure gets a contract
(claim, task type, panel roles); `references/top-venue.md` holds bar conventions B1–B8 and generated-look signals
G1–G8 measured on the body figures of 16 award papers (NeurIPS 2025, ICLR 2026, ICML 2025–2026, ACL 2025–2026),
each citing the figures that show it, an exemplar-comparison step, and diagram readings of A1–A7. Venue rules add
ICML's alternative text and PDF tags and NeurIPS and ACL font embedding; Check 13 asks for the sampling unit,
pairing, estimator and interval method; Check 14 checks what a diagram claims. Exemplar crops are other authors'
figures and stay out of the repository.

`figure-pipeline` adds representation changes: a plot redesign names its invariant before the edit, and
`figure_guard.py points` checks it per series colour (`--rows` also per category row); a diagram redraw goes
through FigGenie, `nature-figure`'s vector route or `drawio-skill` against a content inventory. Each finding is
routed by source at intake, R generators go through the source-diff check, and the promote block exits nonzero
on a moved text, a concurrent change, an existing path or a failed copy. Four Codex review rounds; both
regression suites pass.

`nature-figure` follows upstream `e605b35` (vector-schematic workflow and SVG audit). New third-party skills:
`drawio-skill` (Agents365-ai, MIT, user-invoked) and `scientific-visualization` (K-Dense, MIT; its closing
citation section is removed, see `PROVENANCE.md`); licenses are in `workspace/third-party-licenses/`.
`abstract-intro-audit` adds check 9, contribution order and coverage. `workspace/USER_CLAUDE.md` routes figures
across these skills.

Skills now sit in 15 scenario folders (`skills/<scenario>/<skill>/`), listed in Skills by scenario and in
`plugin.json`; a clean plugin install loads all 163. Restore a skill by copying its folder flat into
`~/.claude/skills/`.

## notation-audit, defensive-writing-sweep, oral-paragraph-audit, paper-presubmit-audit — v1.0.21

Two new candidate-list skills from revising a paper; both edit nothing until the author picks candidates.
`notation-audit` checks a whole LaTeX paper's symbols, acronyms, coined names and equation numbers against four rules
(defined before use, defined once, one meaning per symbol, none the paper does not need) plus variants, typography,
figures, displays and prose. `scripts/symbol_inventory.py` follows `\input`, expands simple macros and lists every
symbol, acronym, coined name and numbered display; `evals/test_inventory.py` holds eleven deterministic regressions.
`defensive-writing-sweep` lists defensive (boundary) writing across a paper, section or appendix.

`oral-paragraph-audit` step 5, the recheck after revisions are applied, now runs whenever they are applied, including
after the author approves them in a later turn, covers text moved into another paragraph, and ends the report with a
`Recheck:` line that names each changed sentence, so a skipped recheck shows. On one paper it found 8 regressions in
211 applied hunks, each of which had passed its own edit check. `notation-audit` and `defensive-writing-sweep` apply
picked candidates through that step. `paper-presubmit-audit` Check 5 runs `notation-audit`; Checks 19–20 adapt
`pre-submission-reviewer`'s review dimensions (see its `PROVENANCE.md`), and it adds an anonymity sweep for
supplementary packages and a hidden-text scan script. `workspace/USER_CLAUDE.md` adds the routing rows.
Evaluation fixtures that quote a paper under review are excluded, as are generated results.

## figure-pipeline — v1.0.20

From further acceptance runs on a paper whose authors were editing the same figure sources concurrently:
`scripts/figure_guard.py` now records marker edge colour, box border colour and width, and annotation arrow style,
which it previously missed (each such change read as UNEXPLAINED; the regression test covers all three), and a line
drawn over points its colour already draws counts as a STYLE overplot, removed as well as added. The promote step
also hashes the TeX the Recheck reads and, when a concurrent edit blocks it, re-stages on the new commit and
re-applies the repair from a script. New recipes: white marker edges sized to keep the coloured area, no entity in a
neutral grey, and a colour-vision simulation before adopting a new entity colour.

## figure-audit and figure-pipeline — v1.0.19

`figure-audit` adds an aesthetics layer (`references/aesthetics.md`: principles A1–A7 with evidence tags and
severity caps), a figure-set coherence check (Check 16), a script that measures rendered text size, scale and fonts
from the compiled PDF (`scripts/figure_text_audit.py`, with a regression test), and a Recheck mode that verifies a
repair. Reports now record the PDF's SHA-256, a rubric hash and permanent finding IDs. `fixes-and-antipatterns.md`
becomes `pitfalls.md`; the fix recipes move to figure-pipeline.

`figure-pipeline` is rewritten around that report: it repairs a staged copy of the paper, regenerates under
`scripts/figure_guard.py`, which sorts every change into DATA, NUMERIC, TEXT, AXES or STYLE and fails on changed plotted
values, verifies each fix with a figure-audit Recheck in at most two rounds, and checks the repository hashes before
writing back. Both skills were tested on fixtures and accepted on a real paper with a Codex cross-review.
`workspace/USER_CLAUDE.md` adds the note that Codex loads its own skill copies.

## writing-for-agents — v1.0.18

`writing-great-skills` is replaced by its upstream successor `writing-for-agents` (mattpocock/skills renamed
and restructured it), which the updated `ask-matt` refers to. `codex-skill-optimizer` and
`workspace/USER_CLAUDE.md` point to the new name.

## Upstream Skill Updates — v1.0.17

Synchronized from the user level on 2026-10-08:
- 23 third-party skills updated to their current upstream: `ppt-master` 6.7.0 (the local removal of
  `scripts/gemini_watermark_remover.py` is kept, see its `INSTALL_NOTE.txt`), `archify` 3.0, `slide-maker` 5.7.0,
  `aihot`, `nature-figure`, `nature-reviewer`, `nature-academic-search`, and 16 mattpocock skills (`ask-matt`,
  `claude-handoff`, `code-review`, `codebase-design`, `domain-modeling`, `grilling`, `handoff`, `implement`,
  `improve-codebase-architecture`, `setup-matt-pocock-skills`, `tdd`, `teach`, `to-tickets`, `triage`, `wayfinder`,
  `wizard`). Upstream heads are recorded in `workspace/USER_SKILLS_MANIFEST.json`.
- 21 skills that call Codex move from the Codex MCP tools to `codex exec` / `codex exec resume`, following
  `shared-references/codex-cli.md`.
- The superpowers plugin was uninstalled: `workspace/USER_CLAUDE.md` drops its routing rows, and
  `codex-debug-pair` and `codex-skill-optimizer` no longer point to `superpowers:*` skills.

## Skill Evaluation Fixes — v1.0.16

Synchronized `codex-debate`, `oral-paragraph-audit`, `deai-latex` and the new `shared-references/codex-cli.md`
from the user level on 2026-10-02, after a Claude–Codex evaluation of the three skills:
- `deai-latex`: `audit_style.py compare` now reports changed command names and flags removed negations and
  numbers or citation keys in a new order. Eight new tests cover these, plus `[fill: …]` placeholders and
  saved-baseline header lines. Step 1 names three reference types, the third being a co-written style
  reference the user picks, and reuses saved baselines from `~/.claude/deai-baselines/`. A PASS states what
  the passage was checked against.
- `oral-paragraph-audit`: severity follows the consequence for the reader, with anchors. Revised text is
  checked against the original before output, and `[fill]` stands only for missing facts. A detail another
  section may give is Needs verification. The eval oracle is corrected, the cache keys on the references,
  `deai-latex` and the model, and the advisory judge sees the task.
- `codex-debate`: every Codex prompt is read-only. The exchange is saved to disk, and decision-bearing
  citations are verified before synthesis. Round 3 or later needs a stated purpose. Codex calls go through
  the CLI (`shared-references/codex-cli.md`).

This is a partial sync. The CLI migration of the other Codex-calling skills is installed at the user level
but not included here.

## User-Level Snapshot — v1.0.15

Synchronized all 158 readable user-level skills and `~/.claude/CLAUDE.md` on 2026-10-01. The snapshot includes third-party skills, templates, scripts, and licenses; `slide-maker` is materialized from its symlink. The broken `run-baseline` symlink, nested Git metadata, caches, generated evaluation results, and unpublished `oral-paragraph-audit` fixtures 08–13 are excluded. Existing `run-pipeline` and project-level workspace configuration are retained. See [snapshot notes](workspace/USER_LEVEL_SYNC.md) for restore instructions and limitations.

## deai-latex Review Fixes — v1.0.14

Fixed two contradictions in `deai-latex` found in review:
- The step-5 word trace no longer reverts the plain word that replaces a flagged one, as long as it adds no new entity, property, relation, quantity, or hedge.
- Two worked examples invented technical detail; they now follow the preservation rules.

Baselines now record their provenance (named by the user, or tied to the author by history) and their scope (same section type first). The deai-mark evidence carries a not-peer-reviewed label. A stdlib `scripts/audit_style.py` computes the step-1 counts and allowances, printing each match in context. It also checks math, citation keys, references, and numbers across a rewrite, and flags new content words.

## User-Level Sync — v1.0.13

Synchronized `deai-latex` and `oral-paragraph-audit` from the active user-level
installation on 2026-09-29. `deai-latex` now audits paper prose against the
author's own writing (audit, adjudicate, minimal edit, verify meaning and style),
groups its catalogue by what the model is doing, and keeps its worked examples in
`references/examples.md`. `oral-paragraph-audit` carries the user-level revision
of its checks and references. Six new evaluation fixtures contain unpublished text
and stay local; generated evaluation outputs are excluded as before. Third-party
updates made the same day are recorded in
[`workspace/SKILL_SOURCES.md`](workspace/SKILL_SOURCES.md).

## Citation Verification Sync — v1.0.12

Replaced the older adapted `citation-verification` with the active user-level
version: `SKILL.md`, four reference documents, and the scripts README plus three
Python reference implementations. All nine source files match the pinned upstream
commit; packaging only removes extra EOF blank lines from three reference documents.
The accompanying MIT license, attribution, and hashes are in
[`skills/review/citation-verification/PROVENANCE.md`](skills/review/citation-verification/PROVENANCE.md).

## User-Level Sync — v1.0.11

Synchronized 30 existing skills and supporting references/evaluation fixtures
from the active user-level installation on 2026-09-10, including Codex model
configuration and writing/review guidance. Generated evaluation outputs are not
included. The active third-party `citation-verification` override and the
retained, locally absent `run-pipeline` are documented in
[`workspace/SKILL_SOURCES.md`](workspace/SKILL_SOURCES.md).

## Installation

Install from this repository as a Claude Code marketplace/plugin. The user-level skill copies are now included; independently installed plugins and parked skills are outside this snapshot. Avoid enabling duplicate copies of the same skills. For restoring the user-level configuration and skills directly, see [snapshot notes](workspace/USER_LEVEL_SYNC.md).

## Ecosystem (complements, does not duplicate)

The following describes the historical workspace ecosystem; plugin settings are not included in the snapshot.

Active plugins: ecc (engineering; blocker hooks disabled via ECC_DISABLED_HOOKS), claude-scientific-writer, academic-research-skills, ai-research-skills ×3, superpowers, planning-with-files, codex.
Skill-sources clones: mattpocock-skills, nature-skills, sci-brain-repo, khazix-skills.

## Update Ritual

Any content change here → bump `version` in BOTH `plugin.json` and `marketplace.json` (and their `.claude-plugin/` copies), commit, push — else the installed plugin cache silently stays stale. Cache rebuilds on next Claude Code session.

A synced skill goes back to its own folder, `skills/*/<skill>/`. A new skill gets one scenario folder and a row in Skills by scenario; a new scenario folder also goes into `plugin.json`'s `skills` list (both copies). `shared-references/` is copied into every scenario folder whose skills read `../shared-references/`; change all copies together. Skills that read each other by relative path stay in one folder: the `nature-*` skills with `nature-shared` and `oral-paragraph-audit` with `deai-latex` and `defensive-writing-sweep`.

`python3 workspace/sync_user_level.py` copies the installed `~/.claude` files into the repository and refreshes the manifest; `--verify` also compares each upstream skill with its upstream and exits non-zero for local edits or removed skills.
