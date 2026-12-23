# Source Corpus Evidence, Observations, and Adaptations

Provenance record for `https://bio.mingxuz.com` (Mingxu Zhang, HKUST-GZ). When present locally, the git-ignored reference archive lives relative to the repository root at `artifacts/references/bio_mingxuz/`.

## 1. Measured Facts

Audited across the homepage listing (`18` papers total), `12` distinct papers with downloaded visual assets (`8` full PDFs, `7` arXiv TeX source bundles, `12` homepage thumbnails), and `137` PDF figure assets inside the `7` TeX bundles:

1. **Template column widths checked in corpus `.sty` files**: `17_adrc/neurips_2025.sty:79` sets a `5.50 in` single-column text block.
2. **Measured vector colors from representative plots**: `08_phf/figures/fig_eval_dynamics_3scale.pdf` uses `#1D4E89` (Ours) vs. `#7A7A7A` (baseline); `06_emrb/figures/Fig1_Benchmark_Overview_v13_NativePowerPoint.pdf` uses `#0072B2` and `#009E73` accents.
3. **Observed main-body figure counts & placements**:
   - `11_sae_fd` and `13_irds` place `1` figure in the main body before their appendices; `08_phf` places `2`; `06_emrb` places `4` numbered figures in the main body (Figures 1–4 before `\appendix`) and `6` in the appendices (10 total).
   - Hero overview placement varies by template/narrative: page 3 in `06_emrb` and `12_slim`, page 4 in `11_sae_fd`, single-column `figure` (`\linewidth`) in `15_atomdisc` (journal template). Caption openings use both bold lead-ins (`08_phf`, `13_irds`, `15_atomdisc`) and regular lead-ins (`06_emrb`, `11_sae_fd`).

## 2. Observed Visual Patterns

| Named Exemplars | Observed Visual Characteristics |
|---|---|
| **Mature Editorial** (`05_ridgesteer`, `03_scbt`, `06_emrb` Fig. 1 / ReconPilot / main results, `08_phf` dynamics, `15_atomdisc` Fig. 2) | Predominantly light scaffolding (diagnostic share of RGB pixels with `min(R,G,B) >= 235` on 150-DPI rendered PNGs and homepage thumbnails: ~76–92% on diagrams and line plots; ~58% on dense heatmaps), thin tinted borders, top colored accent bars (`03_scbt`, `ReconPilot`), mathematical visual metaphors (contour basins in *RidgeSteer*, covariance grids in *IRDS*, transition chains in *PHF*), equation-to-diagram color binding (*RidgeSteer*), gray-vs-blue small-multiples with direct endpoint deltas (*PHF*), and grouped monochromatic heatmaps with summary means (*EMRB*) |

| **Hand-drawn overviews** ([SAE-FD Fig. 1](https://arxiv.org/pdf/2605.25525#page=4), [SLIM Fig. 1](https://arxiv.org/pdf/2605.10831#page=3), [EMRB Figs. 1–2](https://arxiv.org/pdf/2608.24086#page=3); vector content measured 2026-12-23) | `ComicSansMS`, none of it bold; straight lines; panel outlines `0.36–0.64 pt`, `0.07–0.14x` the median text size; titles `2.0x` (*SAE-FD*) and `1.5x` (*EMRB*) the median text; numbered round badges; serif math italics |
| **SM-OPD** (on the homepage since December 2026; only a 360 x 220 thumbnail, read by eye) | Two full-width rows, each header stating how often the row runs ("Once before training", "Every training step"); one worked example with real tokens carried through the row; small icons per step |

**Our own floors where the look alone does not decide**: printed text at `7 pt` or larger, native vector shapes instead of one bitmap, one typeface per drawing. *RidgeSteer* and *SCBT* are also known only from thumbnails, so numbers attributed to them are by eye.

**Data plots**: the corpus sets no common plot style, so the plot rules come from the survey in `result-plots.md` §2. *PHF* Fig. 2 (one question, two series, one panel per model) is the layout to follow.

## 3. Rationale for Editorial Adaptations

Four deliberate adaptations bridge the raw corpus to formal ML venues and headless Linux workflows (authoritative specifications live in [`SKILL.md`](../SKILL.md), [`method-diagrams.md`](method-diagrams.md), and [`result-plots.md`](result-plots.md)):

1. **Measured palette** (2026-12-22): black words in plots, neutral greys, and one saturated hue for ours replace the darkened blue/teal/coral/slate set, which an author read as generated; hand-drawn overviews write in their panels' ink.
2. **Vector & font integrity**: Requires embedded TrueType (Type 42) text and vector-only figure PDFs, with no raster-wrapped diagrams.
3. **Linux-native typography & icons**: Uses `fc-match`-verified fonts and vector primitives, so figures build headless on Linux without platform-specific fonts, macOS Quartz or emoji/Unicode arrow glyphs.
4. **Width & data reconciliation**: Prevents margin-protruding inclusions (`>1.0\textwidth`) and plot-vs-table numeric drift.
