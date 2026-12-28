"""Print style and helpers for paper plots. Copy it beside the figure scripts; every size is a printed point."""
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import colors as mc, pyplot as plt
from matplotlib.collections import PathCollection
from matplotlib.container import BarContainer
from matplotlib.transforms import Bbox
import numpy as np

ACCENT, STRESS = "#5D74A2", "#8E2D30"          # ours; the one thing a figure stresses. Marks only: words are INK
BLUES = ("#A0B4DA", ACCENT, "#33395B")         # ours for an ordered variable, light to dark; #C4D8F2 for fills only
INK, GRID = "#000000", "#D9D9D9"
GREYS = ("#595959", "#8C8C8C", "#BFBFBF")      # context, dark to light
WIDTH = {"icml": (3.25, 6.75), "neurips": (5.5, 5.5), "iclr": (5.5, 5.5), "acl": (3.03, 6.3), "cvpr": (3.25, 6.875)}


def style(font="Times New Roman"):
    mpl.rcParams.update({
        "font.family": font, "mathtext.fontset": "stix", "font.size": 8, "axes.labelsize": 8.5, "axes.titlesize": 8.5,
        "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "legend.fontsize": 7.5, "text.color": INK, "axes.labelcolor": INK,
        "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": INK, "axes.linewidth": .6,
        "xtick.major.width": .6, "ytick.major.width": .6, "xtick.major.size": 2.5, "ytick.major.size": 2.5,
        "legend.fancybox": False, "legend.edgecolor": "#BFBFBF", "legend.framealpha": 1, "legend.borderpad": .3,
        "grid.color": GRID, "grid.linewidth": .4, "patch.linewidth": .5, "axes.axisbelow": True, "lines.linewidth": 1.3, "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.bbox": None})


def figure(venue="icml", height=1.8, full=False, **grid):
    """Axes at the exact column (or text) width; `grid` goes to plt.subplots (ncols, width_ratios, sharey)."""
    return plt.subplots(figsize=(WIDTH[venue][full], height), layout="constrained", **grid)


def subcaptions(fig, axes, texts, room=13):
    """Panel names on one line below the panels, as LaTeX subfigures print them. Call last, before savefig."""
    r = room / 72 / fig.get_figheight(); fig.canvas.draw()
    fig.get_layout_engine().set(rect=(0, r, 1, 1 - r)); fig.canvas.draw(); fig.set_layout_engine("none")
    for ax, text in zip(axes, texts):
        b = ax.get_position(); fig.text((b.x0 + b.x1) / 2, r * .38, text, ha="center", va="center", fontsize=8.5)


def ramp(n, colors=BLUES):
    """n shades through `colors`, light to dark, for an ordered variable."""
    c = np.array([mc.to_rgb(x) for x in colors])
    return [mc.to_hex([np.interp(t, range(len(c)), k) for k in c.T]) for t in np.linspace(0, len(c) - 1, n)]


def spread(y, gap):
    """Move label positions apart to at least `gap`, keeping their order and their mean."""
    y = np.asarray(y, float); order = np.argsort(y); out = y[order].copy()
    for _ in range(200):
        d = np.diff(out); k = np.where(d < gap - 1e-9)[0]
        if not len(k): break
        for i in k:
            m = (gap - (out[i + 1] - out[i])) / 2
            if m > 0: out[i] -= m; out[i + 1] += m
    res = np.empty_like(out); res[order] = out
    return res


def end_labels(ax, x, ys, texts, size=8, dx=4):
    """Name each line at its end; labels that would touch are spread. Call after the axis limits are final."""
    ax.figure.canvas.draw()
    px = ax.transData.transform([(x, y) for y in ys]); scale = ax.figure.dpi / 72
    for (a, b), t, new in zip(px, texts, spread(px[:, 1], size * 1.15 * scale)):
        ax.annotate(t, ax.transData.inverted().transform((a, b)), xytext=(dx, (new - b) / scale),
                    textcoords="offset points", va="center", ha="left", fontsize=size, annotation_clip=False)


def delta(ax, x, y0, y1, text, color=INK, side=1):
    """An arrow from the reference value to the compared one, with the difference beside it."""
    ax.annotate("", (x, y1), (x, y0), arrowprops=dict(arrowstyle="-|>", color=color, lw=1, shrinkA=2, shrinkB=2, mutation_scale=8))
    ax.annotate(text, (x, (y0 + y1) / 2), xytext=(4 * side, 0), textcoords="offset points", va="center",
                ha="left" if side > 0 else "right", fontsize=8, bbox=dict(fc="white", ec="none", pad=.6))


def covered(ax, renderer):
    """Names of the data artists that the legend of `ax` lies on; reference lines and bands across the axes do not count."""
    if ax.get_legend() is None: return []
    box, out = ax.get_legend().get_frame().get_window_extent(renderer), []
    for a in [*ax.lines, *ax.patches, *ax.collections]:
        t = a.get_transform()
        if isinstance(a, PathCollection):  # scatter
            hit = any(box.contains(*q) for q in a.get_offset_transform().transform(a.get_offsets()))
        elif not all(t.contains_branch_seperately(ax.transData)): continue
        elif a in ax.lines and a.get_linestyle() == "None": hit = any(box.contains(*q) for q in t.transform(a.get_xydata()))
        else:
            paths = a.get_paths() if a in ax.collections else [a.get_path()]
            hit = any(q.transformed(t).intersects_bbox(box, filled=a not in ax.lines) for q in paths)
        if hit: out.append(str(a.get_label()))
    return out


def clipped_bars(ax):
    """Yield value endpoints outside the axis, including offsets of stacked segments."""
    for bars in ax.containers:
        if not isinstance(bars, BarContainer):
            continue
        horizontal = bars.orientation == "horizontal"
        lo, hi = sorted(ax.get_xlim() if horizontal else ax.get_ylim())
        tol = 1e-9 * (hi - lo)
        for bar in bars.patches:
            if not bar.get_visible() or not bar.get_clip_on():
                continue
            end = bar.get_x() + bar.get_width() if horizontal else bar.get_y() + bar.get_height()
            if np.isfinite(end) and not lo - tol <= end <= hi + tol:
                yield end


def save(fig, path):
    """Stop before export if a legend covers data, the axis cuts a bar or content leaves the page."""
    fig.canvas.draw(); r = fig.canvas.get_renderer(); w, h = fig.get_size_inches()
    labels = [t.get_window_extent(r).transformed(fig.dpi_scale_trans.inverted())  # the tight box ignores a label longer than its axis
              for ax in fig.axes for t in (ax.xaxis.label, ax.yaxis.label) if t.get_text()]
    b = Bbox.union([fig.get_tightbbox(r), *labels])
    bad = [f"the legend of panel {k + 1} covers data ({', '.join(c)})" for k, ax in enumerate(fig.axes) if (c := covered(ax, r))]
    for k, ax in enumerate(fig.axes, 1):
        end = next(clipped_bars(ax), None)
        if end is not None:
            bad.append(f"panel {k} clips a bar ending at {end:g}")
    off = [s for s, d in (("left", -b.x0), ("bottom", -b.y0), ("right", b.x1 - w), ("top", b.y1 - h)) if d > .01]
    if off: bad.append("content runs off the page: " + ", ".join(off))
    if bad: raise ValueError(f"{path}: " + "; ".join(bad))
    fig.savefig(path)
