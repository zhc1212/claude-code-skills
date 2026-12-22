"""Print style and helpers for paper plots. Copy it beside the figure scripts; every size is a printed point."""
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import colors as mc, pyplot as plt
import numpy as np

ACCENT, SECOND = "#184E8A", "#C8662B"          # the claim's subject; its named counterpart
INK, MUTED, RULE, GRID = "#1F2D3D", "#5B6876", "#8793A0", "#E1E6EB"
GREYS = ("#5B6876", "#8E99A5", "#BCC4CC")      # context, dark to light
WIDTH = {"icml": (3.25, 6.75), "neurips": (5.5, 5.5), "iclr": (5.5, 5.5), "acl": (3.03, 6.3), "cvpr": (3.25, 6.875)}


def style(font="Times New Roman"):
    mpl.rcParams.update({
        "font.family": font, "mathtext.fontset": "stix", "font.size": 8, "axes.labelsize": 8, "axes.titlesize": 9,
        "xtick.labelsize": 7.4, "ytick.labelsize": 7.4, "text.color": INK, "axes.labelcolor": INK,
        "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": RULE, "axes.linewidth": .7,
        "axes.spines.top": False, "axes.spines.right": False, "xtick.major.size": 0, "ytick.major.size": 0,
        "axes.axisbelow": True, "lines.linewidth": 1.5, "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.bbox": None})


def figure(venue="icml", height=1.8, full=False, **grid):
    """Axes at the exact column (or text) width; `grid` goes to plt.subplots (ncols, width_ratios, sharey)."""
    return plt.subplots(figsize=(WIDTH[venue][full], height), layout="constrained", **grid)


def title(ax, text):
    ax.set_title(text, loc="left", fontweight="bold")


def ramp(n, color=ACCENT):
    """n shades of one hue, light to dark, for an ordered variable."""
    return [mc.to_hex(1 - (1 - np.array(mc.to_rgb(color))) * w) for w in np.linspace(.35, 1, n)]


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


def end_labels(ax, x, ys, texts, colors, size=8, dx=4):
    """Name each line at its end; labels that would touch are spread. Call after the axis limits are final."""
    ax.figure.canvas.draw()
    px = ax.transData.transform([(x, y) for y in ys]); scale = ax.figure.dpi / 72
    for (a, b), t, c, new in zip(px, texts, colors, spread(px[:, 1], size * 1.15 * scale)):
        ax.annotate(t, ax.transData.inverted().transform((a, b)), xytext=(dx, (new - b) / scale),
                    textcoords="offset points", va="center", ha="left", color=c, fontsize=size, annotation_clip=False)


def delta(ax, x, y0, y1, text, color=INK, side=1):
    """An arrow from the reference value to the compared one, with the difference beside it."""
    ax.annotate("", (x, y1), (x, y0), arrowprops=dict(arrowstyle="-|>", color=color, lw=1, shrinkA=2, shrinkB=2, mutation_scale=8))
    ax.annotate(text, (x, (y0 + y1) / 2), xytext=(4 * side, 0), textcoords="offset points", va="center",
                ha="left" if side > 0 else "right", color=color, fontweight="bold", fontsize=8)
