# Matplotlib Experimental Result Plot Reference

Load this file for experimental curves, ranked bars, distributions, trade-off scatters, heatmaps, or the plot panels of a composite figure. See [`corpus-evidence.md`](corpus-evidence.md) for the empirical measurements behind these defaults.

## 1. Headless Matplotlib Baseline

This baseline embeds TrueType fonts (`pdf.fonttype=42`), replaces Matplotlib's default color cycle with the accessible palette, and preserves exact physical dimensions via `savefig.bbox=None` + `layout="constrained"`.

```python
import matplotlib
matplotlib.use("Agg")
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from cycler import cycler


def apply_mingxu_style(serif: bool = True, base_pt: float = 8.5) -> None:
    """Editorial top-venue Matplotlib baseline with exact print scaling."""
    mpl.rcParams.update({
        # TrueType embedding (zero Type 3 fonts). svg.fonttype="none" keeps
        # SVG text editable but relies on compatible fonts on the viewer.
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "svg.fonttype": "none",

        # Typography resolved cleanly on Linux (check with fc-match)
        "font.family": "serif" if serif else "sans-serif",
        "font.serif": ["STIXGeneral", "DejaVu Serif", "Liberation Serif"],
        "font.sans-serif": ["Liberation Sans", "DejaVu Sans", "Arial"],
        "mathtext.fontset": "stix" if serif else "dejavusans",
        "font.size": base_pt,
        "axes.titlesize": base_pt + 1.0,
        "axes.titleweight": "bold",
        "axes.labelsize": base_pt,
        "axes.labelweight": "normal",
        "xtick.labelsize": base_pt - 0.5,
        "ytick.labelsize": base_pt - 0.5,
        "legend.fontsize": base_pt - 0.5,

        # Restrained backdrop & accessible property cycle
        "figure.facecolor": "#FFFFFF",
        "axes.facecolor": "#FFFFFF",
        "axes.edgecolor": "#000000",
        "axes.linewidth": 0.75,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.axisbelow": True,
        "axes.prop_cycle": cycler(color=[
            "#EB7811", "#2172C2", "#172C51", "#8DB8E2", "#8C8C8C"
        ]),
        "grid.color": "#E0E0E0",
        "grid.linewidth": 0.6,
        "grid.alpha": 0.9,

        # Crisp ticks, lines, and frameless legends
        "xtick.direction": "out",
        "ytick.direction": "out",
        "xtick.major.width": 0.75,
        "ytick.major.width": 0.75,
        "xtick.major.size": 3.2,
        "ytick.major.size": 3.2,
        "lines.linewidth": 1.8,
        "lines.markersize": 5.0,
        "legend.frameon": False,

        # Preserve exact figsize -> 1:1 print font scale
        "savefig.bbox": None,
    })


# Minimal executable usage:
apply_mingxu_style(serif=True, base_pt=8.5)
fig, ax = plt.subplots(figsize=(3.25, 2.20), layout="constrained")
# ... plot data using semantic roles below ...
fig.savefig("out.pdf", format="pdf")
plt.close(fig)
```

### Print-Scale Sizing & Grid Overrides
- Size `figsize=(width_in, height_in)` directly to the target LaTeX inclusion width `W_included` so `W_exported == W_included` and `f_printed == f_source`.
- Reserve explicit axis headroom (`ax.margins(x=0.06, y=0.12)` or `set_ylim`) so direct annotations fit inside the fixed canvas without clipping.
- Because the baseline enables both grids (`axes.grid=True`), reset explicitly before enabling a single axis (omitting the boolean in `ax.grid(axis=...)` toggles the axis off):
  - Vertical bars / boxplots: `ax.grid(False); ax.grid(True, axis="y")`
  - Horizontal bars: `ax.grid(False); ax.grid(True, axis="x")`
  - Heatmaps: `ax.grid(False)`

## 2. Plot Palette

**Words are black, greys are neutral, colour belongs to the marks.** In 286 vector figures from 49 award and LLM-efficiency papers (2023–2026, measured 2026-12-22) a median 98% of the figure text is black, at least nine papers in ten have no slate or navy text, and a figure uses about two hues. Navy, terracotta and teal on slate-blue neutrals, the earlier palette here, read as generated.

The compared methods share one hue family and ours takes the contrasting hue, as in [JustGRPO Fig. 1](https://arxiv.org/abs/2601.15165):

| Data Role | Line / Mark Hex | Redundant Encoding |
|---|---|---|
| **Ours (focal method)** | `#EB7811` | Solid `2.0 pt`, square `'s'`, white marker edge |
| **Primary baseline** | `#2172C2` | Solid or dashed `1.6 pt`, circle `'o'`, white marker edge |
| **Second baseline** | `#172C51` | Triangle `'^'` |
| **Further baselines** | `#8DB8E2`, then `#8C8C8C` | Diamond `'D'`, inverted triangle `'v'`, or their own linestyle |
| **Reference threshold / guide, axes** | `#404040` / `#000000` | Dashed `1.0 pt` (`'--'`) with a black inline label |
| **Context, bands, grid** | `#A6A6A6`, `#EFEFEF`, `#E0E0E0` | — |
| **Ordered shades of ours** | `#F9D5B5 → #F3AA6B → #EB7811` | Value printed at the mark |
| **Sequential heatmap ramp** | `#E9F1F9 → #8DB8E2 → #2172C2 → #172C51` | Cell text from `annotation_color(bg)` in Recipe D (`≥ 4.5:1`) |
| **Diverging map** | `#2172C2 → #FFFFFF → #EB7811` | Labelled end points |

Under simulated colour-vision deficiency the closest two of the five method colours stay 22.8 apart (CAM02-UCS), and ours, first and second baseline differ by at least 19 in lightness, so they survive a grayscale print. `#EB7811` has 2.9:1 contrast on white: use it for filled marks and lines of at least `1.2 pt`, never for words. Measured alternatives: greys with one crimson (`#535453`, `#B8B8B8`, `#A31F34`; [AWQ](https://arxiv.org/abs/2306.00978)), or Okabe-Ito when five or more methods need separate hues.

## 3. Four High-Signal Plot Recipes

### Recipe A: Small-Multiples Scaling Dynamics (`PHF`-inspired)
Suited to comparing Ours against 1–2 baselines across model scales or compression budgets (`1×3` panels, e.g., `figsize=(6.75, 2.05)`):
- Place one subplot per scale with centered panel title and y-axis label on the leftmost panel only.
- Draw baseline in `#2172C2` (`'o'`) and Ours in `#EB7811` (`'s'`, white marker edge). Place one frameless legend in the panel with open space.
- **Computed endpoint delta**: Compute each final delta programmatically from the verified source array according to metric direction (e.g., `delta = ours[-1] - base[-1]` with explicit sign and unit, noting whether higher or lower is better; in *PHF*, the exemplar panels annotate `+3.9`, `+2.2`, `+1.1`). Annotate in bold black with a short leader line (`arrowprops={"arrowstyle": "-", "color": "#404040", "lw": 0.8}`).

### Recipe B: Horizontal Ranked Bar + Cost–Quality Trade-off (`EMRB`-inspired)
Suited to benchmark leaderboards paired with efficiency trade-offs (`1×2` panels, e.g., `figsize=(6.75, 3.10)`):
- **Panel (a)**: Horizontal bars sorted by metric (`ax.grid(False); ax.grid(True, axis="x")`), exact source value printed right of each bar in black at uniform decimal precision, optional dashed threshold line with explicit meaning.
- **Panel (b)**: Cost/Params/Calls (x) vs. Quality (y). Label each point directly beside its marker in black.
- **Frontier & direction discipline**: Draw a Pareto frontier polyline **only** from computed nondominated observations for the stated optimization directions. For a conceptual direction cue, draw a geometric vector arrow rather than a Unicode arrow glyph (avoids sans-serif missing-glyph fallbacks):
  ```python
  ax.annotate(
      "Higher score, fewer calls",
      xy=(0.05, 0.95),
      xytext=(0.26, 0.72),
      xycoords="axes fraction",
      color="#000000",
      arrowprops={"arrowstyle": "->", "color": "#404040", "lw": 0.9},
  )
  ```

### Recipe C: Distribution Boxplot + Jittered Observations + Mean Diamond (`EMRB`-inspired)
Suited to per-layer, per-difficulty, or multi-seed distributions (`figsize=(3.25, 2.20)`). Normalize list or array inputs first, validate finiteness under the declared missing-value policy, and disable boxplot fliers so jittered points appear once:

```python
norm_groups = [np.ma.asarray(v, dtype=float).filled(np.nan) for v in groups]
if not norm_groups:
    raise ValueError("Provide at least one group.")
for vals in norm_groups:
    if vals.ndim != 1 or vals.size == 0:
        raise ValueError("Each group requires a nonempty 1D sample.")
    if not np.isfinite(vals).all():
        raise ValueError("Apply the declared missing-value policy first.")

ax.grid(False)
ax.grid(True, axis="y")
rng = np.random.default_rng(42)
ax.boxplot(
    norm_groups, patch_artist=True, showfliers=False, widths=0.48,
    boxprops={"facecolor": "#E9F1F9", "edgecolor": "#2172C2", "linewidth": 0.9},
    medianprops={"color": "#000000", "linewidth": 1.3},
    whiskerprops={"color": "#404040", "linewidth": 0.8},
    capprops={"color": "#404040", "linewidth": 0.8},
)
for i, vals in enumerate(norm_groups, 1):
    ax.scatter(i + rng.uniform(-0.12, 0.12, vals.size), vals,
               color="#8C8C8C", s=14, alpha=0.85, edgecolors="#FFFFFF", linewidths=0.5, zorder=3)
    ax.scatter(i, np.mean(vals), color="#EB7811", marker="D", s=45,
               edgecolors="#FFFFFF", linewidths=0.8, zorder=4)
```

### Recipe D: Grouped Monochromatic Heatmap + Summary Row (`EMRB`-inspired)
Suited to model × task/layer breakdowns (`figsize=(6.75, 3.50)`, `ax.grid(False)`):
- Separate logical column groups with clean white vertical gaps (`gridspec` width ratios), centered group headers, and a thin underline per group. Keep `1.2 pt` white cell borders.
- Attach a detached bold **`Mean`** summary row at the bottom. Explicitly document in the caption the aggregation axis (e.g., unweighted mean across evaluated models per column), missing-value handling, and uniform decimal precision.
- Select each cell's annotation color dynamically from the composited sRGB cell color (black or white; one of the two always reaches `4.5:1`):
  ```python
  def _rel_lum(rgb):
      lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
      return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]

  def contrast_ratio(rgb1, rgb2):
      l1, l2 = _rel_lum(rgb1), _rel_lum(rgb2)
      return (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)

  def annotation_color(bg_rgba):
      bg = bg_rgba[:3]
      for hx in ("#000000", "#FFFFFF"):
          if contrast_ratio(mpl.colors.to_rgb(hx), bg) >= 4.5:
              return hx
      raise ValueError("No accessible annotation color found.")
  ```

## 4. Statistical & Data-Integrity Safeguards

- **Uncertainty bands**: Before plotting `fill_between(..., alpha=0.15)`, declare the estimator (`mean ± SD`, `mean ± SE`, or `95% CI`), exact sample count `n` (e.g., seeds), and missing-point policy in both code comments and caption.
- **Honest axis bounds**: Use clean tick intervals and leave ~10% vertical headroom so markers and uncertainty bands fit cleanly inside the axes boundary. When a y-axis does not start at zero, keep the range transparent in tick labels and caption.
- **Single figure title**: Put the figure-level title in the LaTeX `\caption`; keep internal titles at the subpanel level (`(a)`, `(b)`, or model scale name).
- **Reconciliation check**: Assert in the plotting script that plotted headline values and direct annotations equal the loaded source data within display rounding tolerance before saving the PDF.
