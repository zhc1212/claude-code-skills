---
name: paper-figure
description: "Design, draw and revise publication figures and comparison tables from a manuscript, method, data or visual reference: method and pipeline diagrams, motivation figures, result plots and tables, delivered as native editable drawings (PowerPoint/Figma) or reproducible plots with vector PDF exports. Use when the user says \"画图\", \"作图\", \"论文绘图\", \"方法图\", \"流程图\", \"动机图\", \"实验图\", \"可编辑的 PPT 图\", \"generate figures\", \"paper figures\", or needs a paper's figures planned and produced. Review only goes to figure-audit; fixing a compiled paper against audit findings to figure-pipeline; systems-paper architecture SVGs to figgenie; FigureSpec JSON to figure-spec."
argument-hint: [figure-plan-or-data-path]
allowed-tools: Bash(*), Read, Write, Edit, Grep, Glob, Agent
---

<!-- PROVENANCE (2026-12-16): own rewrite. Data checks from ARIS paper-figure; editable method figures, the
composition guide and the PPT preflight ported from the Codex drawing-skill revision of 2026-12-16. -->

# Paper Figure

Figures to make: **$ARGUMENTS**

## Pipeline contract

When called with a figure plan (`PAPER_PLAN.md` from `/paper-plan`, as `/paper-writing` does), read its Figure
Plan table (`| ID | Type | Description | Data Source | Priority |`) and produce every figure and table it lists,
keeping the plan's IDs. Data figures go to `figures/` with one script per figure; tables go to standalone
`TABLE_*.tex` files; manual figures already in `figures/` are preserved. Write `figures/latex_includes.tex` with
one `figure` or `table` environment per item, since `/paper-write` reads it. Without a plan, scan for data files
and ask which figures to make. In an existing paper, use the project's figure directory and build entry point.

## Pin down the reading task

Read the method, the algorithm, the caption and the paragraph that first cites the figure. Open the compiled page
and confirm the available column width, the space in the body and the notation. The number and composition of
the old figures may change. For each figure, first answer in one sentence what the reader can say after reading
it. When the reader needs the procedure, keep the necessary symbols and leave out performance numbers, invented
examples, progress bars and experimental curves. Do not add data to fill space.

- **Method contrast.** Hold the input, object and direction fixed so that the only difference sits in the same
  visual position. For example, frozen and trainable parts can be shown by hatching versus an update arrow that
  returns to the parameters.
- **Algorithm flow.** List the intermediate objects and the verbs that transform them. Tie the global process to
  one local instance. Separate execution order, feedback loops and operations that run only after training. Each
  branch ends at the object it actually updates or passes on.
- **Experiments.** Fix the comparison's denominator, units, measurement conditions and uncertainty first. Choose
  the one question the figure answers. A reading task can be a table; a difference task can use same-scale small
  multiples or paired points. Label values only when the values themselves are the reading target.

## Compose from real papers

When the user names a reference, look at the original figure first. For a homepage thumbnail, follow the paper
link to the PDF page or a clear original. For a style redraw, a top-venue comparison or an explicit request, pick
comparable figures from published papers of the same kind, actually view them, and say which visual devices you
borrow. An abstract and an author name are not enough to judge a design. Offline, use the originals at hand and
state the scope.

Then open the reference for the kind of figure: [composition examples](references/composition.md) for method and
motivation figures, [plots by claim](references/plots.md) for data, with eight runnable templates. For the Mingxu
Zhang editorial look, apply `mingxu-figure-style`.

## Render two rivals

Build two candidates that encode the claim differently, both at final width: for data, on the real source (say
paired differences against absolute curves); for a method figure, as grey shapes with real labels (say repeated
structures side by side against one branching main line). Two colourings of one layout count as one candidate.

Cover the captions and read each: keep the one whose claim arrives first, with the fewest jumps between regions.
Done when both renders exist and one sentence says why the winner won. Show the user both. When the figure
replaces one already in the paper, show old and new and wait for the choice.

## Deliver

- **Editable drawings.** When the user asks for PowerPoint or Figma, deliver editable objects directly. Prefer
  native PowerPoint text, shapes and semantically named groups, and follow [editable delivery](references/editable.md).
  Complex matrices, gates, sampling and attention relations need dedicated drawing. Ordinary topology or an
  existing FigureSpec JSON can go to `figure-spec`.
- **Data plots.** Keep the generating script and the real source. Read data at full precision and round only for
  display. Size at the final column width with embeddable fonts; in matplotlib set `pdf.fonttype` and
  `ps.fonttype` to 42. Use raster only for naturally raster content. Tables can be native LaTeX.
- **Captions and placement.** The caption states the comparison conditions, any special encoding and the reading
  conclusion. Symbols, method names and labels match the body text. Keep the editable source, export a vector
  PDF and place it at its real size. Give the user a preview they can open directly.

## Verify, in this order

0. Run `python3 scripts/check_plot.py OUT_DIR fig.pdf ...` (path relative to this skill) on every exported PDF. It
   lists text collisions, the smallest text, the fonts, and colours that merge in grayscale. Each line is a
   candidate: zoom in, then fix it or say why it stands. A label with a masking background is reported even though
   it reads cleanly. Done when every line has one of the two.
1. Walk the arrows from input to output against the text, then trace the updates backwards. Check the order,
   dimensions, frozen state, and hardening and export timing of repeated objects. Schematic cells must not imply
   measured values the paper does not report.
2. Check plotted data row by row against the source. Excluded samples stay out of aggregates. Mark unequal
   conditions, sample sizes and the unit of replication. If a counterexample exists, change the caption or the
   conclusion and keep the counterexample. Distinguish missing, zero, not measured and not comparable.
3. View the whole page at manuscript size and in grayscale, then zoom in on borders, arrows, sub- and superscripts
   and caption spacing. Build with the project's own command, run `figure-audit` to measure, and re-render the
   affected pages after each fix. Keep venue rules, tool findings and aesthetic judgments apart.

Data checks follow [ARIS paper-figure](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/tree/cc50a8d9471dc39dbda1c6487ffcb65deeda3e96/skills/paper-figure);
editable method figures and the case comparisons are local additions.
