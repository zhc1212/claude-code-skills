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

| **Hand-drawn overviews** ([SAE-FD Fig. 1](https://arxiv.org/pdf/2605.25525#page=4), [SLIM Fig. 1](https://arxiv.org/pdf/2605.10831#page=3); checked 2026-12-22 with `pdffonts` and by eye) | `ComicSansMS` labels and stage titles, serif math italics, numbered round badges, rounded coloured outlines (*SAE-FD*) or tinted stage columns (*SLIM*) |

## 3. Rationale for Editorial Adaptations

Four deliberate adaptations bridge the raw corpus to formal ML venues and headless Linux workflows (authoritative specifications live in [`SKILL.md`](../SKILL.md), [`method-diagrams.md`](method-diagrams.md), and [`result-plots.md`](result-plots.md)):

1. **Measured palette** (2026-12-22): black words in plots, neutral greys, and one saturated hue for ours replace the darkened blue/teal/coral/slate set, which an author read as generated; hand-drawn overviews write in their panels' ink.
2. **Vector & font integrity**: Requires embedded TrueType (Type 42) text and vector-only figure PDFs, with no raster-wrapped diagrams.
3. **Linux-native typography & icons**: Uses `fc-match`-verified fonts and vector primitives, so figures build headless on Linux without platform-specific fonts, macOS Quartz or emoji/Unicode arrow glyphs.
4. **Width & data reconciliation**: Prevents margin-protruding inclusions (`>1.0\textwidth`) and plot-vs-table numeric drift.
