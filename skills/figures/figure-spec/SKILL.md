---
name: figure-spec
description: "Render FigureSpec JSON into deterministic, editable SVG: structured topology, workflow and pipeline diagrams validated and rendered locally. Use for FigureSpec JSON, a deterministic editable SVG of a structured topology, or an explicit figure-spec request (also `illustration: figurespec` in paper-writing). Original method illustrations, PowerPoint/Figma drawings, visual-reference matching and data plots go to paper-figure; systems-paper architecture figures to figgenie."
license: MIT
argument-hint: [diagram-description-or-json-path]
allowed-tools: Bash(*), Read, Write, Edit
---

# FigureSpec: local JSON → SVG

Uses the [ARIS upstream renderer](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/cc50a8d9471dc39dbda1c6487ffcb65deeda3e96/skills/figure-spec/scripts/figure_renderer.py)
under the MIT licence in this directory (renderer git blob `11e226560961262587c76d6e1a8ce1d1ac48c754`). Its core
needs only the Python standard library.

For an existing JSON, first read its meaning and target size. For a new topology, first sketch the objects'
dependencies, branches and feedback, and place nodes by their real relations. When the figure must show column
selection inside a tensor, a sparsity pattern or a multi-step derivation, follow the composition guide of
`paper-figure`. When the user asks for an editable PowerPoint, build native objects there instead.

Run the commands from this skill's directory, or with the script's absolute path. Save the JSON, the SVG and any
PDF in the target project.

```bash
python3 scripts/figure_renderer.py schema
python3 scripts/figure_renderer.py validate diagram.json
python3 scripts/figure_renderer.py render diagram.json --output diagram.svg
```

Node coordinates are centres. Every node has a unique `id`, and each edge's `from` and `to` name existing nodes.
A minimal example, to be rearranged to the figure's meaning:

```json
{
  "canvas": {"width": 440, "height": 128},
  "nodes": [
    {"id": "states", "label": "States", "x": 85, "y": 64, "shape": "rect"},
    {"id": "tokens", "label": "Tokens", "x": 355, "y": 64, "shape": "rect"}
  ],
  "edges": [{"from": "states", "to": "tokens", "label": "decode"}]
}
```

Fix the input on any critical error, and check warnings by looking at the figure. `--preview` is optional and
needs `rsvg-convert` or CairoSVG. Check font substitution (CJK labels in particular), edges crossing text,
overlapping labels, arrow directions and group margins. Inspect the SVG first, then the PDF at the paper's real
column width. Keep the editable JSON; never deliver only a screenshot.
