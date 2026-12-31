---
name: paper-figure
description: "Design, draw, revise and check paper figures, including method diagrams, motivation figures, result plots and comparison tables. Use for 论文绘图、方法图、流程图、动机图、实验图、改图、图不好看、可编辑 PPT 图 or figure plans. Delivers native editable drawings or reproducible plots and vector PDFs. Route a compiled paper audit to figure-audit and repairs across a paper to figure-pipeline."
allowed-tools: Bash(*), Read, Write, Edit, Grep, Glob, Agent
---

# Paper Figure

Target figure, data source or plan: **$ARGUMENTS**

## Choose the scope

| Request | Start here | Finish when |
| --- | --- | --- |
| Review only | Identify the version actually placed in the paper. Freeze a copy. Use §1 and §4. For a compiled paper use `figure-audit` Design for aesthetics or Quick for measurements. | Report what you saw, what was measured and the smallest useful fixes. Leave the source alone. |
| Local repair | Open the approved image and its native source. Record what must survive (§1). Change the affected panel first. | Compare old and new at one print scale, check for losses and verify the compiled result (§4). |
| New figure or redesign, also from a sketch by a model or a colleague | Read the cited method, algorithm or data. Use §§1–3 to decide what to show and how. A sketch supplies the idea. Its labels, legend and emphasis are still open. | The visual claim survives a cold read and the source, caption and placement agree (§4). |
| Final delivery | Start from the exact export and compiled PDF. Check the editable source, data and placement. | Provide the verified assets and any remaining limitations (§4). |

Use the project's figure directory, notation, build entry point and venue template. Resolve missing targets from the current manuscript and user context before asking. For a plan, read the Figure Plan table in `PAPER_PLAN.md` and retain every ID. Keep manual figures, provide a script for each data figure under `figures/`, write standalone `TABLE_*.tex` files and put one float per item in `figures/latex_includes.tex` for `/paper-write`.

## 1. Decide what a reader should learn

Read the first citation and the surrounding page. For a new design write a short brief covering role, one-sentence claim, reader knowledge, need, protagonist, kind, scope and available width and height. For a repair restate the claim and the specific problem. A symbol the reader needs immediately gets a plain-language name. Define the rest in the caption.

| Role | Essential evidence |
| --- | --- |
| Method overview | Trace one input to an output. Show what changes together, which inputs stay fixed, feedback destinations, repetition and one-time decisions. Keep measured results in the experiments. |
| Inside one part | Locate it in the whole, then open the mechanism. |
| Method contrast | Hold the input, orientation and shared structure fixed. Put the difference in the same visual position. |
| Motivation | One observation that explains the need. Show its measurement if the observation is empirical. |
| Result | The comparison with its conditions, units and uncertainty. Use a table when exact lookup is the task. |

For a decision, identify both the constraint and the comparison the reader will make next. A baseline, a limit and a nearby alternative answer different questions. If the brief leaves the comparison open, keep plausible comparisons easy to scan. Reserve conspicuous differences for the named pair. Remove secondary callouts in a proof and check which reading gets easier.

For mechanisms list `step | object before and after | timing | visible mark`. Mark the steps that establish the claim. Draw those, the connections between them and the conditions that change the outcome. A step is essential if omitting it changes the reader's account of the method. Keep implementation details such as logging intervals in the algorithm unless they drive the claim. If several levels matter, use an aligned close-up or a separate figure beside its citation.

Before revising, save a `fig.keep` beside the script. Each non-empty line is one testable statement specifying what must be **drawn** or **named**. Include previously accepted requirements, the new request, arrow endpoints, identities, ordering and necessary intermediate states. Record what a removed label used to explain. Preserve the original for comparison. Check new misunderstandings separately from this list.

## 2. Learn from relevant figures

The paper's accepted figure leads on style. The private gallery is resolved from `FIGURE_GALLERY`, the home gallery, then the installed skill tree. Use [the indexed references](references/exemplars.md) when local images are missing. Gallery images stay private and outside repositories.

Preserve an accepted composition when polishing it. Compare a change in taste beside the original, varying one design choice at a time. Use `python3 scripts/exemplars.py ground fig.pdf REF.png` to compare the background and tints, then check what the colours group by eye. When asked to save a published reference, run `python3 scripts/exemplars.py add IMAGE KIND "PAPER" LINK "SOURCE" "BORROW" "GROUND" INCHES` and record why the design works.

For new diagrams **and plots**, use [the reading tasks and worked contrasts](references/study.md). Search by what the reader must do, e.g. `python3 scripts/study.py --task update --kind method --approved` or `python3 scripts/study.py --task tradeoff --kind plot --width 3.25`. Open contrasting crops. Identify the mark that lets the reader answer, what must align and one reason the device could fail here. Close the examples.

For a redesign or a new composition, compare two monochrome roughs with the same evidence at target aspect. Choose by the visible answer and the work needed to reach it. Then refine [composition](references/composition.md) and [craft](references/craft.md). A local edit can use the existing figure as its reference.

Draft distinct answers to what the reader watches happen. Try showing the mechanism, a before/after pair or one worked example. Draw the main object at final width first. If a metaphor helps, test the mapping against the equations. Identify what stays constant, what the geometry encodes, exceptions and what the analogy could imply incorrectly. Use the real object if the analogy misleads. Preserve the order and dimensions of corresponding components across panels.

## 3. Produce the right source

- **Diagrams.** Use [drawkit.py](scripts/drawkit.py) for scripted drawings or [pptkit.py](scripts/pptkit.py) for native PowerPoint. Keep the generator and required helpers with the project. For editable delivery follow [PowerPoint and Figma](references/editable.md). Check the actual slide and preserve other slides. Use `figure-spec` for an existing FigureSpec and `mingxu-figure-style` for a requested hand-drawn look.
- **Style.** Keep the accepted visual language. Without one, try plain and hand-drawn treatments of the protagonist when taste matters. Give each tint, line style and repeated object a consistent job. Use position, texture, shape or words to support colour. Start around 7–8 pt for labels and 0.5–0.8 pt for lines at print size. Check smaller scripts separately. Venue requirements take precedence over these starting points.
- **Plots and tables.** Use [plots](references/plots.md) or [tables](references/tables.md). Share a style across the paper. When neither the paper nor the user sets one, use the [default style](references/plots.md#default-style). Read full precision and compute every displayed difference, count, rank and best mark from source. Round only for display. Verify denominators, exclusions, sample sizes, uncertainty, the independent unit and unequal conditions. Preserve counterexamples. Distinguish missing, zero, unmeasured and incomparable values. Use native LaTeX tables and embeddable fonts for plots.
- **Captions.** Lead with the conclusion. Explain exceptional marks and comparison conditions. Mark illustrative values as examples. Check that a transformation names its actual operand. Show separate intermediate states when a single arrow could merge two operations with different effects.

## 4. Check and deliver

Commands below run from the installed skill directory. Use absolute paths for the project files and a separate output directory for each version. Report unavailable checks explicitly. A script completing successfully still requires reading its findings.

1. **Verify the science.** Trace forward from the input and backward from each update. Check order, dimensions, frozen objects, shared constraints, boundaries and export timing against the paper. For plots and tables verify values row by row. The caption's first sentence follows from the axis, the equation or a visible comparison, and names the same quantity (a parameter count is not storage in bytes). When a result changes, follow the [data refresh checks](references/plots.md#refreshing-results) through the script, caption, main text and appendix.
2. **Inspect the export.** Run `python3 scripts/check_plot.py OUT fig.pdf` for every exported figure. Inspect each flag at 300 dpi and resolve or explain it, including gray pairs. Check actual fonts, page edges, internal axis clips, arrow tips and alignment. Confirm light fills in the grayscale render. Compare every label with the caption ([label pass](references/composition.md#label-pass)). For editable PPT use `python3 scripts/check_pptx.py figures.pptx`. This checks structure only.
3. **Compare at print size.** Use `python3 scripts/exemplars.py beside OUT.png fig.pdf old.pdf REF.png@6.5`. Keep the printed input key with comparison sheets. Hold the draft against the [figures the user turned down](references/study.md#figures-the-user-turned-down). Supply real widths for unknown rasters. With `python3 scripts/dissect.py OUT fig.pdf` (add `kind=plot` for plots), separate the all-glyph minimum from the minimum used by three or more characters. Gallery ranges describe common practice. Judge finish from the render.
4. **Read independently.** Follow [reader checks](references/reader-checks.md) for the relevant modes. For contested alternatives use `bash scripts/blind.sh pair OUT QUESTION.txt A.pdf B.pdf` with the same task in reversed orders. For repairs compare the exact new export with the approved version. Check the claim without a caption, isolate disputed panels and run the keep list after changes. Missing evidence stays incomplete. Use [the reviewer questions and evidence](references/reviewer.md) to reconcile the picture, caption and citations. Report factual disagreements, unresolved weaknesses and any verdict that the figure adds no information.
5. **Check the page.** Build with the project's command. Inspect the page at manuscript size and in grayscale, compare page breaks and float placement with the baseline and use `figure-audit` Quick, then its Check 16 on all figures of the paper. Without a manuscript use the target template at final width. Recheck the exact files after fixes.
6. **Hand over.** First write three lines for yourself: the examples opened in §2, the remark from the turned-down figures that comes closest to this draft, and how many hurried readers [state the claim](references/reader-checks.md#interpret-the-result). A line you cannot fill in is a step that was skipped, so do it before the user sees the figure. If the turned-down remark also fits this draft, return to §2. Work on the weakest point next, and name it only when it cannot be removed, with the reason. Then state which version you recommend and why. Provide a direct preview, editable or reproducible source, vector PDF and a comparison for revisions. Separate measured findings, reader observations and taste. Stage alternatives until chosen unless the user has requested integration. Preserve preferences at the scope the user intended.

For data-check provenance see [ARIS paper-figure](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/tree/cc50a8d9471dc39dbda1c6487ffcb65deeda3e96/skills/paper-figure).
