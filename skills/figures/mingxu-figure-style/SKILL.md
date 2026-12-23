---
name: mingxu-figure-style
description: >-
  Applies Mingxu Zhang-inspired editorial styling (white-dominant scaffolding,
  hand-drawn method overviews, visual metaphors, color-bound equations,
  direct-labeled Matplotlib plots) to vector method diagrams and research
  plots. Use for explicit Mingxu-style requests ('mingxu风格', '张铭徐风格', '手绘风格',
  'RidgeSteer-style', 'SCBT-style', 'PHF-style plot') or when another figure
  workflow asks to apply this visual style. Generic figure creation stays with
  paper-figure or paper-figures, compiled-paper figure repairs with
  figure-pipeline, pre-submission PDF audits with figure-audit, chart-type
  advice with figure-designer, and AI raster layout drafts with paperbanana.
---

# Mingxu Editorial Figure Style

## Core Style Pillars

1. **Restrained light scaffolding**: Keep diagram containers and plot backdrops on white (`#FFFFFF`) or whisper-light tints, reserving saturated accents for primary signals, key data series, and active equation terms. Quantitative encodings that fill area by design—heatmaps, shaded distributions, and dense scientific images—remain exempt.
2. **Visual metaphor over text boxes**: Encode mathematical and system mechanisms as domain primitives (schematic contours, matrix factorizations, heatmaps, transition chains, distribution plots) so structure reads before prose.
3. **Color-bound formula mapping**: Bind equation terms to their matching diagram elements using identical verified high-contrast hues, paired with shape, linestyle, or position so color is never the sole distinction.
4. **Figure-ground separation**: In plots, print words in black inside ordinary framed axes, draw the compared methods in black and greys and ours in one hue, and let the caption carry the claim. In hand-drawn method overviews, write titles and object names in the ink of their panel.
5. **Exact print-scale vector craft**: Size the canvas to the target insertion width so printed text satisfies
   $$f_{\text{printed}} = f_{\text{source}} \cdot \frac{W_{\text{included}}}{W_{\text{exported}}}$$
   (using consistent units: PDF/Matplotlib use `72 pt/in`; TeX uses `72.27 pt/in`).

## Workflow

Execute Steps 1–4 in order. Record each step's artifact before advancing.

### Step 1: Lock Scope, Data Integrity, and Print Geometry

1. **Select completion mode**:
   - **Standalone Figure Mode**: Deliverable is editable source + vector PDF for a declared target inclusion width.
   - **Integrated Manuscript Mode**: Deliverable is placed in LaTeX, compiled, and verified inside the rendered paper page.
2. **Route branch references** (load both when a composite figure mixes method diagrams and result plots):
   - Method / architecture / mechanism diagram → read [`references/method-diagrams.md`](references/method-diagrams.md)
   - Experimental result plot → read [`references/result-plots.md`](references/result-plots.md)
   - Empirical measurements, observed visual patterns, and corpus provenance → read [`references/corpus-evidence.md`](references/corpus-evidence.md)
3. **Lock scientific inputs**:
   - State the one-sentence claim the figure supports.
   - For result plots, record the exact source data file/table, metric optimization direction (higher- or lower-is-better), aggregation axis, uncertainty estimator (SD/SE/CI and sample size `n`), and missing-value rule. In restyling tasks, preserve every underlying numerical observation and flag any discrepancy between source table and prior plot rather than guessing.
   - When real experimental data do not exist yet, stop and flag the missing data for result plots; proceed with exact mathematical notation for method diagrams.
4. **Measure target inclusion width**:
   - In Integrated Manuscript Mode, read the exact available width at the insertion site via `\typeout{FIGURE-LINEWIDTH=\the\linewidth}` inside the actual enclosing float (`figure`, `figure*`, `subfigure`, `minipage`), and set `\includegraphics[width=<f>\linewidth]` with `f <= 1.0`.
   - In Standalone Figure Mode, record the target venue width as a versioned example (e.g., ICML two-column: `6.75 in` full / `3.25 in` col; ACL/EMNLP two-column: `6.30 in` full / `3.03 in` col; NeurIPS single-column: `5.50 in`), intended inclusion fraction `f`, target height, and aspect ratio.
5. **Probe local toolchain and fonts** before drafting: run `command -v pdflatex python3 pdfinfo pdffonts pdfimages pdftoppm fc-match typst rsvg-convert inkscape` and verify resolved fonts via `fc-match "<font>"`.

**Completion criterion**: Mode, loaded branch reference(s), one-sentence claim, verified data/notation source (with direction and aggregation rules for plots), exact target width/height/aspect ratio, and available local tools/fonts are explicitly recorded.

### Step 2: Specify the Visual Blueprint

Record a concise blueprint before writing plotting or diagram code:
- **Question per panel**: one sentence each; merge or drop panels that answer the same one.
- **Reading flow & panel layout**: Left-to-right stage order (`01 → 02 → 03` or `(a) → (b)`) with physical gutters subtracted before distributing remaining column widths.
- **Primitive / encoding map**: Every mechanism mapped to a visual primitive (diagram) or every variable mapped to axes, marks, line styles, and direct annotations (plot).
- **Accessible semantic palette**: Assign neutral scaffolding and at most 3 semantic accents (4 only when a 4-way taxonomy requires it) from the loaded branch reference, pairing every color role with a redundant cue (marker shape, line style, hatch, or label).
- **Label budget**: Confirm short titles, exact equation/value annotations, and reserved whitespace inside the fixed canvas so annotations stay inside bounds without cropping.

**Completion criterion**: Every panel has a defined reading order, visual primitive or data encoding, verified semantic palette with redundant non-color cues, and explicit label placement within the fixed canvas.

### Step 3: Build Editable Vector Source and PDF

Follow the loaded branch reference to generate both editable source and vector PDF:
- Apply the branch reference's typography, stroke hierarchy, contrast-verified palette, and executable headless Linux build path (Python/Matplotlib `Agg` backend for plots; standalone TikZ/`pdflatex` or Matplotlib vector canvas for diagrams unless an installed SVG/Typst converter is verified working in Step 1).
- Reconcile every printed number, delta, mean, or frontier point programmatically from the verified input source; treat any font substitution or missing-glyph warning as a build failure and draw small semantic icons as vector primitives instead of emoji or unsupported Unicode symbols.
- Export fixed-size plots with `savefig.bbox=None` and `layout="constrained"` so `W_exported` matches `W_included` within `±2%`. When a standalone diagram uses natural or cropped bounds, record the resulting PDF page box width (`W_exported`) and compute `f_printed` before accepting.

**Completion criterion**: Editable source compiles cleanly with zero errors and zero missing-glyph warnings, exported PDF geometry satisfies either the fixed-size `±2%` bound or the recorded `W_exported → f_printed` calculation, and every displayed number reconciles with the source data.

### Step 4: Verify Print Readiness, Vector Integrity, and Accessibility

Run the automated checks and inspect rendered images before delivering:

1. **Geometry & page count**: Run `pdfinfo -box <fig.pdf>` and confirm `Pages: 1`. For fixed-size plots, confirm the selected page box (`CropBox` if present, else `MediaBox`) matches the Step 1 target width within `±2%`. For naturally bounded or cropped diagrams, confirm the page box aspect ratio and recompute `W_included / W_exported` for Step 4.4.
2. **Font embedding & Type 3 check**: Run `pdffonts <fig.pdf>` and **parse every row of its output table** (exit code stays `0` even with invalid fonts). Require `emb=yes` on every font row returned by `pdffonts`; reject any `emb=no` row and any `Type 3` row. When `pdffonts` returns an empty font table, verify outlined vector paths via PDF stream inspection and Step 4.3 rather than assuming compliance.
3. **Raster-wrap check**: Run `pdfimages -list <fig.pdf>`. Confirm zero full-page raster images for vector diagrams and standard plots; if an intentional raster layer is used (e.g., dense scientific image or huge scatter cloud), document its reason and verify `>= 300 PPI` at print scale.
4. **Effective printed text size**: Compute `f_printed` from Step 4.1's page box width and verify `f_printed >= 6.5 pt` for primary body labels, node text, and axis ticks (mathematical sub/superscripts follow standard ~70% scaling and are verified visually).
5. **Rendered visual & accessibility inspection**: Render `pdftoppm -png -r 200 -singlefile <fig.pdf> <preview>` and inspect both the 200-DPI color PNG and a grayscale copy:
   - Text padding respects the branch minimum with zero label collisions, border touches, or clipped elements.
   - Primary vs. baseline hierarchy and all categorical distinctions remain legible in grayscale.
   - Panel outlines are unbroken, no connector runs through a label, and every legend entry appears in the drawing.
   - Numeric annotations and legends match the Step 1 source data and units.
6. **Integrated Manuscript Mode check** (required only in Integrated mode): Recompile the paper, confirm zero `Overfull \hbox` warnings on the figure float, render the compiled PDF page at 200 DPI, and confirm the placed figure matches caption labels `(a)/(b)` or `Stage 1/2/3` without repeating the caption as an internal `suptitle`.

**Completion outcomes**:
- **`VERIFIED`**: Every applicable check in Steps 4.1–4.6 ran and passed with recorded evidence.
- **`UNVERIFIED`**: At least one required check could not run in the current environment; deliver available artifacts with every unverified check explicitly listed.

Fix and re-run Step 4 for any failed check before handoff.

## Exceptional Cases

| Situation | Action |
|---|---|
| High-density ablation (>5 series in one axes) | Split into shared-axis small multiples (`1×3` or `2×2`) or a grouped heatmap with a documented summary row. |
| Composite method + result figure | Share one accent palette across diagram and plot subpanels so matching concepts keep identical hues. |
| Existing compiled paper needs full cross-figure review | After placing the figure and verifying Step 4, hand off to `figure-audit` for paper-wide font/scale/consistency auditing. |
| Optional local reference archive absent | Rely on the self-contained specifications in `references/`; discover any local `artifacts/references/bio_mingxuz/` archive relative to the project root only if present. |
