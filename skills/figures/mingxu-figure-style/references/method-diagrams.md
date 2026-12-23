# Method & Architecture Diagram Reference

Load this file for `Hero Method Overview`, `Mechanism Sub-diagram`, or the diagram panels of a composite figure.

## 1. Layout Archetypes (Physical Gutters First)

Compute physical inter-column gutters first so the `>= 8 pt` gutter floor holds across every target column width (`3.03 in` through `6.75 in`), then distribute the remaining net width (`net_pt = width_pt - (n_cols - 1) * gutter_pt`) by normalized weights:

```python
width_pt = width_in * 72.0
gutter_pt = max(8.0, 0.02 * width_pt)   # 0.03 * width_pt for compact single-column strips
net_pt = width_pt - (n_cols - 1) * gutter_pt
col_widths_pt = [w * net_pt for w in weights]  # sum(weights) == 1.0
```

### A. Three-Column Pipeline (`01 → 02 → 03` or `A → B → C`)
Suited to multi-stage frameworks (*EMRB*, *SCBT*, *SLIM*, *IRDS*).
- **Column weights**: `weights = (0.28, 0.42, 0.30)` (widest column for the core mechanism) or equal `(1/3, 1/3, 1/3)` over `net_pt`.
- **Stage headers**: Place a `2.2 pt` solid colored top accent bar flush across each column top, paired with a compact step badge (`01` / `A`) and bold title.
- **Stage connectors**: Separate columns with a `0.65 pt` vertical dashed hairline (`#BFBFBF`) or a single `1.1 pt` arrow carrying the handoff tensor/symbol.

### B. Left Inputs → Center Visual Metaphor → Right Derivation / Deployment
Suited to optimization, representation geometry, and theoretical methods (*RidgeSteer*).
- **Column weights**: `weights = (0.27, 0.46, 0.27)` over `net_pt`.
- **Center stage**: Keep open white space for the core geometric illustration, placing one color-bound objective equation directly above it.
- **Right stack**: Present the closed-form or update rule, a whisper-tinted property callout (e.g., convexity or rank guarantee), and a compact inference flow.

### C. Compact Single-Column Three-Stage Strip
Suited to secondary system diagrams (`width=\linewidth` in a single column, aspect ratio ~`2.3:1`, *ReconPilot* style).
- Set `gutter_pt = max(8.0, 0.03 * width_pt)` and `weights = (1/3, 1/3, 1/3)` over `net_pt` (e.g., at `3.25 in` = `234 pt`, `gutter_pt = 8.0 pt`, each card = `72.67 pt`). Place three white cards side-by-side: `2.2 pt` colored top bar, crisp vector icon, 2-word title, one-line arrow pipeline (`A → B → C`), and a compact rectangular whisper-tinted footer strip (`4 pt` corner radius).

## 2. Visual Primitive Vocabulary

Select a concrete visual primitive for each mechanism before drafting any text container:

| Mechanism / Mathematical Object | Editorial Visual Primitive |
|---|---|
| Multi-term objective trade-off | Overlapping soft schematic contour basins on a tilted 2D plane illustrating the joint objective optimum (label clearly as schematic rather than literal intersection of individual optima), color-bound to the equation terms above |
| Low-rank / SVD factorization | Proportional matrix blocks showing tall-thin `U`, gated singular strip `Σ`, and wide-thin `V^T`, visually differentiating active (saturated) vs. pruned (muted) ranks |
| Soft gating / sparse pruning | Mini horizontal bar gauge or fading cell strip showing retained vs. attenuated entries with numeric gate ticks |
| Sequential token states across layers | Horizontal node chain `h_{l,t} → h_{l,t+1}` encoding within-layer token transitions `Δh`, stacked vertically by layer `l` with vertical connectors for cross-layer alignment |
| Covariance / attention / similarity matrix | Compact `6×6` or `8×8` monochromatic heatmap grid (one hue per matrix role) |
| Greedy / top-k subset selection | Candidate point cloud → descending marginal-gain bar strip → compact selected subset cards |
| Trainable vs. frozen modules | Vector geometric badge (e.g., solid accent border + small vector flame path vs. dashed grey border + vector crystal/lock path) paired with a 2-item inline legend |
| Verification / branching loop | Compact diamond decision node splitting into two light-tinted rectangular outcome cards (`Stable / Keep` in green tint vs. `Flip / Discard` in orange tint) |

## 3. Diagram Palette

In the hand-drawn variant (§4) stage titles and object names take the ink of their panel, as in SAE-FD Fig. 1, and only connecting notes stay black; black words there turn the drawing into a slide. In every other diagram all words are black and the accent stays in the badge, outline, header strip and shapes. A symbol may carry the accent of the object it names. Greys are neutral. Use **at most 3 accents** per diagram (4 only when a 4-way taxonomy requires it):

| Role | Mark / Symbol Hex | Contrast on white | Whisper Tint Fill | Light Border |
|---|---|---|---|---|
| Words, main arrows | `#000000` | 21:1 | — | — |
| Secondary lines | `#404040` | 10.4:1 | `#F3F3F3` | `#BFBFBF` |
| Accent 1 — Blue | `#0B62B0` | 6.2:1 | `#E7EFF7` | `#85B0D7` |
| Accent 2 — Orange | `#D55E00` | 3.9:1 (bold words from `7.5 pt`) | `#FBEFE5` | `#EAAE80` |
| Accent 3 — Green | `#2B8248` | 4.8:1 | `#E9F2EC` | `#95C0A3` |
| Accent 4 — Violet | `#6E36C9` | 6.9:1 | `#F1EBFA` | `#B79BE4` |

Blue and orange sit beside the plots' `#0072B2` and `#D55E00` (`result-plots.md` §2); violet is the hue of SAE-FD Fig. 1. An object keeps its colour from the diagram to the plots.

### Color-Bound Equation Syntax by Engine
- **LaTeX / TikZ** (requires `\usepackage{amsmath,xcolor}`):
  ```latex
  \mathcal{L} =
  \textcolor[HTML]{D55E00}{\mathcal{L}_{\text{fit}}}
  + \lambda_1 \textcolor[HTML]{0B62B0}{\mathcal{L}_{\text{pres}}}
  + \lambda_2 \textcolor[HTML]{6E36C9}{\mathcal{L}_{\text{reg}}}
  ```
- **Typst**: `#text(fill: rgb("#D55E00"))[$cal(L)_"fit"$]`
- **SVG**: `<tspan fill="#D55E00">L</tspan>`
- **Matplotlib canvas**: Compose adjacent colored segments with `matplotlib.offsetbox.HPacker` + `TextArea(..., textprops={"color": "#D55E00"})`, because Matplotlib's default `mathtext` does not parse `\textcolor`.

## 4. Authoritative Typography, Strokes, and Spacing

- **Hand-drawn variant** (method overviews; offer it first when the user asks for the Mingxu look). The hand-drawn feel comes from the lettering and the colour, never from uneven lines. Measured values: [`corpus-evidence.md`](corpus-evidence.md) §2.
  - **Lettering**: `Comic Sans MS`, bold only in panel titles and badges, regular everywhere else; quantities in serif math italic. Panel titles at least `1.3x` the body labels (e.g. `11.5 pt` over `8.75 pt`). Comic Sans has no arrow glyph: set `→` in Times New Roman.
  - **Lines**: straight. One solid outline per panel in the panel's ink, `0.10-0.12x` the body text size (about `1 pt`), drawn above the pale header strip and never cut where a connector crosses it.
  - **Colour**: per panel one accent for title, object names, badge and outline; connecting notes black.
  - **Content**: state how often each panel runs ("every update", "once, at the best checkpoint"), show one measured example with real numbers, and draw every stored or returned part beside its object. A legend entry without a counterpart in the drawing is an error.
  - **Editing**: change native shapes in PowerPoint or Figma, keep connectors as connectors, and export the PDF from that file.
- **Font selection** (all other diagrams): Probe installed fonts with `fc-match` first. On Linux headless environments, use `Liberation Sans` or `DejaVu Sans` (use `Helvetica Neue`, `Avenir Next`, or `Inter` only when `fc-match` confirms native resolution without fallback). Pair with LaTeX Computer Modern or `STIXGeneral` math italics.
- **Printed size targets** (evaluated at `f_printed` after paper scaling):
  - Stage headers: `9.5–12.0 pt` Bold (black; the stage's ink in the hand-drawn variant)
  - Block titles / focal equations: `8.5–9.5 pt` Bold/Medium
  - Node labels / primary annotations: `7.5–8.5 pt` Regular
  - Secondary notes: `7.0–7.5 pt` Regular (black)
  - Floor: `>= 6.5 pt` for primary text labels (math sub/superscripts scale proportionally and are verified visually).
- **Authoritative stroke & spacing specs**:
  - Stage top accent bar: `2.2 pt` solid
  - Primary data/signal arrow: `1.1 pt`, clean triangular head (`5 pt`)
  - Card border: `0.7 pt` light border, `4 pt` corner radius
  - Structural divider / feedback arrow: `0.65 pt` dashed (`3pt, 2.5pt`)
  - Minimum text-to-border padding: `5 pt`; minimum inter-column gutter: `8 pt`

## 5. Executable Toolchain Selection (Linux-First)

Choose the first path confirmed runnable in Step 1:

1. **Standalone TikZ (`pdflatex` + `tikz` + `xcolor`) — default Linux path**: Zero desktop dependencies, exact LaTeX math and `\textcolor[HTML]{...}`, native vector PDF with embedded fonts. Keep styling strictly to §§3–4 (flat whisper tints, `0.7 pt` borders, `4 pt` corners, vector geometric badges drawn as TikZ paths).
2. **Python / Matplotlib vector canvas (`Agg` → PDF with `pdf.fonttype=42`)**: Ideal when the diagram embeds quantitative sub-elements (actual heatmaps, bar strips, contour plots, or matrix grids) alongside clean `FancyBboxPatch` / `FancyArrowPatch` layout.
3. **Typst + CeTZ** or **SVG → PDF (`rsvg-convert` / `inkscape`)**: Use only after confirming in Step 1 that the binary runs inside the current environment/sandbox and produces embedded fonts passing Step 4.
4. **Desktop vector tools (PowerPoint / Keynote / Figma / Draw.io)**: When the author edits manually on macOS/desktop, deliver the exact §§1–4 blueprint and verify the exported vector PDF through Step 4.
