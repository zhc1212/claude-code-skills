"""Parts for scripted method figures. Copy it beside the figure script. One canvas unit is one inch at print size and every
text size and line width is a printed point, so what is written here is what the page shows. `python3 drawkit.py OUT.pdf`
draws every part. How published figures use them: references/craft.md."""
import sys
import matplotlib as mpl
mpl.use("Agg")
import numpy as np
from matplotlib import colors as mc, pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, PathPatch, Polygon, Rectangle
from matplotlib.path import Path as Curve

INK, GREY = "#000000", "#6E6E6E"


def canvas(w, h, font="Times New Roman", math="stix"):
    """Figure and axes of exactly w x h inches. Use the typeface of the paper's plots. math="sans" sets symbols in `font` too (Arial)."""
    if math == "sans": mpl.rcParams.update({"mathtext.rm": font, "mathtext.it": font + ":italic", "mathtext.bf": font + ":bold"})
    mpl.rcParams.update({"font.family": font, "mathtext.fontset": "custom" if math == "sans" else math, "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.bbox": None})
    fig = plt.figure(figsize=(w, h)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, w); ax.set_ylim(0, h); ax.axis("off")
    return fig, ax


# ---- colour
def tint(color, t):
    """The colour mixed with white: t = 1 full, 0 white. Pale fills, faded copies."""
    return mc.to_hex([1 - (1 - v) * t for v in mc.to_rgb(color)])


def shade(color, t):
    """The colour mixed with black: t = 1 full, 0 black. Outlines (.75) and the dark side of a solid."""
    return mc.to_hex([v * t for v in mc.to_rgb(color)])


def ramp(*colors):
    """Colour map for the cells of a matrix. One colour gives pale -> full -> dark; several neighbouring hues, pale first, look richer."""
    c = colors if len(colors) > 1 else (tint(colors[0], .2), colors[0], shade(colors[0], .6))
    return mc.LinearSegmentedColormap.from_list("ramp", c)


# ---- text
def text(ax, x, y, s, size=7, color=INK, ha="center", va="center", **k):
    """Labels in one row need va="baseline": centring moves a label that has a sub- or superscript."""
    return ax.text(x, y, s, fontsize=size, color=color, ha=ha, va=va, **{"zorder": 9, **k})


def formula(ax, x, y, parts, size=8):
    """One centred line whose parts have their own colours: formula(ax, x, y, [("$g_j$", BLUE), (r" $\\odot$ ", INK)]). A blank at the
    start or end of a part is a word space; without one the parts almost touch."""
    r = ax.figure.canvas.get_renderer(); e = .25 * size / 72; t = [text(ax, 0, y, s.strip(), size, c, ha="left", va="baseline") for s, c in parts]
    w = [(e * s.startswith(" "), i.get_window_extent(r).width / ax.figure.dpi, e * s.endswith(" ") + .012) for i, (s, _) in zip(t, parts)]; x -= sum(map(sum, w)) / 2
    for i, d in zip(t, w): i.set_x(x + d[0]); x += sum(d)


# ---- flat shapes
def box(ax, x, y, w, h, fc="white", ec="none", lw=.6, ls="-", r=.04, z=2):
    """Rounded rectangle whose outer edge is exactly x, y, w, h."""
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw, ls=ls, zorder=z))


def pill(ax, x, y, s, size=6, fc="#E3E3E3", ec=INK, w=None, h=None, lw=.5, **k):
    """A name tag centred at x, y."""
    h = h or size * 1.5 / 72; w = w or len(s) * size * .5 / 72 + .08; box(ax, x - w / 2, y - h / 2, w, h, fc, ec, lw, r=min(.03, h / 2.2), z=4); text(ax, x, y - .003, s, size, **k)


def trapezoid(ax, x, y, w, h, taper=.3, fc="#DDDDDD", ec="none", lw=.6, to="right", z=3):
    """An encoder or decoder; `to` is the side it narrows to."""
    t = taper * (h if to in ("left", "right") else w) / 2
    q = {"right": [(x, y), (x, y + h), (x + w, y + h - t), (x + w, y + t)], "left": [(x, y + t), (x, y + h - t), (x + w, y + h), (x + w, y)],
         "up": [(x, y), (x + t, y + h), (x + w - t, y + h), (x + w, y)], "down": [(x + t, y), (x, y + h), (x + w, y + h), (x + w - t, y)]}[to]
    ax.add_patch(Polygon(q, fc=fc, ec=ec, lw=lw, zorder=z, joinstyle="round"))


def op(ax, x, y, s="+", d=.12, lw=.7, color=INK, z=7):
    """A circled operator, "+" or "x"."""
    ax.add_patch(Circle((x, y), d / 2, fc="white", ec=color, lw=lw, zorder=z)); a = d * (.3 if s == "+" else .24)
    for u, v in {"+": [(a, 0), (0, a)], "x": [(a, a), (a, -a)]}[s]: ax.plot([x - u, x + u], [y - v, y + v], color=color, lw=lw, zorder=z + 1, solid_capstyle="butt")


def mark(ax, x, y, ok=True, color=INK, s=.045, lw=1.2):
    """A drawn tick or cross (also the bare multiplication sign, s=.018, lw=.9), so that no symbol font is needed."""
    k = dict(color=color, lw=lw, zorder=8, solid_capstyle="round" if ok else "butt", solid_joinstyle="round")
    if ok: ax.plot([x - s, x - .25 * s, x + s], [y, y - .8 * s, y + .9 * s], **k)
    else: [ax.plot([x - s, x + s], [y - d * s, y + d * s], **k) for d in (1, -1)]


def disc(ax, x, y, s="", r=.06, fc="white", ec=INK, lw=.5, size=6, color=INK, z=8):
    """A round ground for a step number or a small icon, so that it reads on any object."""
    ax.add_patch(Circle((x, y), r, fc=fc, ec=ec, lw=lw, zorder=z))
    if s: text(ax, x, y - .34 * size / 72, s, size, color, va="baseline", zorder=z + 1)


def lens(ax, x, y, s=.034, color=INK, lw=1, z=9):
    """A magnifier: something is looked up. On a coloured object put a disc() under it."""
    ax.add_patch(Circle((x - .3 * s, y + .3 * s), s, fc="none", ec=color, lw=lw, zorder=z)); ax.plot([x + .42 * s, x + 1.35 * s], [y - .42 * s, y - 1.35 * s], color=color, lw=1.3 * lw, solid_capstyle="round", zorder=z)


def bracket(ax, a, b, at, label="", depth=.05, size=7, color=INK, side="top"):
    """A flat bracket from a to b with its label outside: side "top" or "bottom" (at is y), "left" or "right" (at is x)."""
    d = depth if side in ("top", "right") else -depth; m = (a + b) / 2; flat = side in ("top", "bottom")
    q = [(a, at), (a, at + d), (b, at + d), (b, at)]; ax.plot(*zip(*(q if flat else [(v, u) for u, v in q])), color=color, lw=.6, zorder=6, solid_joinstyle="miter")
    if flat: text(ax, m, at + 1.6 * d, label, size, color, va="bottom" if d > 0 else "top")
    else: text(ax, at + 1.6 * d, m, label, size, color, ha="left" if d > 0 else "right")


# ---- matrices and small data
def matrix(ax, x, y, w, h, V, cmap, blank="white", grid=None, lw=.5, frame=None, flw=.5, keep=None, axis="col", z=3):
    """A matrix whose cells carry values in 0..1, row 0 on top; nan is blank. cmap: a colour or a ramp(). grid: colour of the cell
    lines, frame: colour of the outline. keep: share of the columns (axis="col") or rows that count; the others fade."""
    V = np.asarray(V, float); n, m = V.shape; C = (ramp(cmap) if isinstance(cmap, str) else cmap)(np.clip(np.nan_to_num(V), 0, 1))[..., :3]; C[np.isnan(V)] = mc.to_rgb(blank)
    if keep is not None:
        off = (np.arange(m if axis == "col" else n) + .5) / (m if axis == "col" else n) >= keep; i = np.s_[:, off] if axis == "col" else np.s_[off]; C[i] = 1 - (1 - C[i]) * .22
    ax.pcolormesh(x + np.arange(m + 1) * w / m, y + h - np.arange(n + 1) * h / n, C, edgecolors=grid or "face", linewidth=lw if grid else .05, zorder=z)
    if frame: ax.add_patch(Rectangle((x, y), w, h, fc="none", ec=frame, lw=flw, zorder=z + 1))


def blocks(ax, x, y, c, v, cmap, depth=.022, ec="#3A3A3A", lw=.5, z=3):
    """One row of a matrix as a bar of raised cells of c inches, front face from x, y; v in 0..1. Stack rows with a small gap, slide one out
    to pick it, stand a ground of its hue behind a group. Mostly white cells with a few dark ones read best."""
    cm = ramp(cmap) if isinstance(cmap, str) else cmap; n = len(v); d = depth; b = .2 * c; X = x + n * c
    for i, a in enumerate(v):
        f = mc.to_hex(cm(float(a))); u = x + i * c
        for q, g in (([(u, y), (u + c, y), (u + c, y + c), (u, y + c)], shade(f, .92)), ([(u, y + b), (u + c - b, y + b), (u + c - b, y + c), (u, y + c)], f), ([(u, y + c), (u + c, y + c), (u + c + d, y + c + d), (u + d, y + c + d)], tint(f, .8))): ax.add_patch(Polygon(q, fc=g, ec="none", zorder=z))
        ax.plot([u, u, u + d], [y, y + c, y + c + d], color=ec, lw=lw, zorder=z + .1, solid_joinstyle="round")
    ax.add_patch(Polygon([(X, y), (X, y + c), (X + d, y + c + d), (X + d, y + d)], fc=shade(f, .8), ec=ec, lw=lw, zorder=z + .1, joinstyle="round"))
    ax.plot([x, X, X, x, x], [y, y, y + c, y + c, y], color=ec, lw=lw, zorder=z + .1); ax.plot([x + d, X + d], [y + c + d] * 2, color=ec, lw=lw, zorder=z + .1)


def numbers(ax, x, y, w, h, V, fc, size=7, ec=INK, lw=.5, z=3):
    """A worked example: a grid of small numbers. fc: one fill, or a grid of fills of the same shape."""
    n, m = len(V), len(V[0])
    for i in range(n):
        for j in range(m):
            X, Y = x + j * w / m, y + h - (i + 1) * h / n; ax.add_patch(Rectangle((X, Y), w / m, h / n, fc=fc if isinstance(fc, str) else fc[i][j], ec=ec, lw=lw, zorder=z)); text(ax, X + w / m / 2, Y + h / n / 2, str(V[i][j]), size)


def tokens(ax, x, y, w, h, words, fc="#EBECEE", ec="none", color=INK, notes=None, nc=GREY, size=7, gap=.02, lw=.5, r=0, ls="-", z=3, **k):
    """A sentence as a row of cells, each w wide with its left edge w + gap after the last. fc, ec, color, ls: one value, or a list with one
    per word (a dropped one: white, grey, dashed). notes: a number for each word, set smaller at the right end of its cell. All words share
    one baseline, so a symbol such as $x_7$ stays in line."""
    one = lambda v, i: v if isinstance(v, str) else v[i]
    for i, s in enumerate(words):
        u = x + i * (w + gap); box(ax, u, y, w, h, one(fc, i), one(ec, i), lw, ls if isinstance(ls, (str, tuple)) else ls[i], r, z); m = y + h / 2 - .34 * size / 72; b = {"va": "baseline", "zorder": z + 1, **k}
        if notes is None: text(ax, u + w / 2, m, s, size, one(color, i), **b)
        else: text(ax, u + .035, m, s, size, one(color, i), ha="left", **b); text(ax, u + w - .035, m, notes[i], size - 1, nc, ha="right", **b)


def gauge(ax, x, y, w, h, v, tick=None, fc="#BFC5CC", ec="#9E9E9E", lw=.5, z=4):
    """A probability as a filled track, v in 0..1; tick: a second value on the same scale, such as a threshold or a random draw."""
    ax.add_patch(Rectangle((x, y), w * v, h, fc=fc, ec="none", zorder=z)); ax.add_patch(Rectangle((x, y), w, h, fc="none", ec=ec, lw=lw, zorder=z))
    if tick is not None: ax.plot([x + w * tick] * 2, [y - .02, y + h + .02], color=INK, lw=1.1, zorder=z + 1, solid_capstyle="butt")


def stripes(ax, x, y, w, h, gap=2.4, lw=.5, color=GREY, fc="white", z=4):
    """A removed or forbidden part at the place it had: thin lines (.5 every 2.4 pt) or bold bars (1.3 every 2.6 pt, black)."""
    r = Rectangle((x, y), w, h, fc=fc, ec="none", zorder=z); ax.add_patch(r); g = gap * 2 ** .5 / 72
    for i in range(int(-h / g) - 1, int(w / g) + 2): ax.plot([x + i * g, x + i * g + h], [y, y + h], color=color, lw=lw, zorder=z, solid_capstyle="butt")[0].set_clip_path(r)


def stems(ax, x, y, w, h, v, color, off=None, lw=.8, dot=0, z=4):
    """Values 0..1 as stems on a base line as wide as the object they belong to. From the share `off` on they are faded."""
    v = np.asarray(v, float); n = len(v); X = x + (np.arange(n) + .5) * w / n; c = [tint(color, .28) if off is not None and (i + .5) / n >= off else color for i in range(n)]
    ax.vlines(X, y, y + h * v, color=c, lw=lw, zorder=z); ax.plot([x, x + w], [y, y], color=INK, lw=.5, zorder=z + 1, solid_capstyle="butt")
    if dot: ax.scatter(X, y + h * v, s=dot ** 2, c=c, lw=0, zorder=z)


def bars(ax, x, y, w, h, v, fc="#CFCFCF", hit=None, hc="#4A4A4A", z=4):
    """A small histogram without an axis, such as router or next-token probabilities; bar `hit` is the chosen one."""
    n = len(v)
    for i, a in enumerate(v): ax.add_patch(Rectangle((x + i * w / n, y), .8 * w / n, h * a, fc=hc if i == hit else fc, ec="none", zorder=z))
    ax.plot([x - .02, x + w], [y, y], color=INK, lw=.5, zorder=z + 1)


# ---- depth
def cards(ax, x, y, w, h, n=3, dx=.05, dy=.05, fc="#FFFFFF", ec=None, lw=.6, r=.02, fade=(.4, .2), z=2):
    """A stack: the front card at x, y, copies behind it shifted by dx, dy and paler step by step (fade=None keeps the colour)."""
    for i in range(n - 1, -1, -1):
        t = 1 if i == 0 or not fade else fade[min(i, len(fade)) - 1]; box(ax, x + i * dx, y + i * dy, w, h, tint(fc, t), tint(ec, max(t, .5)) if ec else "none", lw, r=r, z=z - .1 * i)


def slab(ax, x, y, w, h, d, color, ec=None, lw=.5, ang=45, front=None, cuts=(), z=3):
    """A block: front face w x h at x, y and depth d. The top is lightest, the right side darkest. cuts: dashed cuts at these shares of the depth."""
    u = np.array([np.cos(np.deg2rad(ang)), np.sin(np.deg2rad(ang))]) * d; p = lambda i, j, k=0: tuple(np.array([x + i * w, y + j * h]) + k * u); ec = ec or shade(color, .75)
    for q, f in (([p(0, 0), p(1, 0), p(1, 1), p(0, 1)], front or color), ([p(0, 1), p(1, 1), p(1, 1, 1), p(0, 1, 1)], tint(color, .62)), ([p(1, 0), p(1, 1), p(1, 1, 1), p(1, 0, 1)], shade(color, .85))):
        ax.add_patch(Polygon(q, fc=f, ec=ec, lw=lw, zorder=z, joinstyle="round"))
    for c in cuts: ax.plot(*zip(p(0, 1, c), p(1, 1, c), p(1, 0, c)), color=ec, lw=lw, ls=(0, (4, 2.5)), zorder=z + .1)


def layers(ax, x, y, w, n, color, ec=None, h=.042, gap=.018, d=.13, ang=32, lw=.5, z=3):
    """A network, or one pass of it, as its stack of n layers, front from x, y. Width can carry its cost: a slow model wide, a fast one narrow."""
    for i in range(n): slab(ax, x, y + i * (h + gap), w, h, d, color, ec, lw, ang, z=z + .05 * i)


def store(ax, x, top, w, colors, h=.148, depth=.07, ec="#2B2B2B", lw=.8, z=3):
    """A memory or an index as a cylinder of layers, colors from the top down: a layer is a kind of entry or one entry. Returns the middle of each front, for its text."""
    n = len(colors); f = np.linspace(np.pi, 2 * np.pi, 61); X, D = x + w / 2 + w / 2 * np.cos(f), depth / 2 * np.sin(f)
    for q in range(n - 1, -1, -1):
        y, k = top - q * h, z + .1 * (n - 1 - q)
        for a, b, c, d in zip(X, X[1:], D, D[1:]):
            m = ((a + b) / 2 - x) / w; b = min(b + .003, x + w); ax.add_patch(Polygon([(a, y + c * (q > 0)), (b, y + d * (q > 0)), (b, y - h + d), (a, y - h + c)], fc=tint(colors[q], 1 - .38 * np.exp(-((m - .34) / .24) ** 2)), ec="none", zorder=k))
        ax.plot(X, y - h + D, color=ec, lw=lw, zorder=k + .05, solid_capstyle="butt")
    ax.add_patch(Ellipse((x + w / 2, top), w, depth, fc=tint(colors[0], .5), ec=ec, lw=lw, zorder=z + .5))
    for v in (x, x + w): ax.plot([v, v], [top, top - n * h], color=ec, lw=lw, zorder=z + .5)
    return [top - (q + .5) * h - .465 * depth for q in range(n)]


def cube(ax, x, y, s, color, alpha=1, z=3):
    """An isometric cube centred at x, y with edge s: light top, dark left, middle right. alpha=.2 gives a glass cube for an inactive entry."""
    c, q = s * 3 ** .5 / 2, s / 2
    for p, f in (([(x, y), (x - c, y + q), (x, y + s), (x + c, y + q)], tint(color, .7)), ([(x, y), (x - c, y + q), (x - c, y - q), (x, y - s)], shade(color, .9)), ([(x, y), (x + c, y + q), (x + c, y - q), (x, y - s)], tint(color, .87))):
        ax.add_patch(Polygon(p, fc=f, ec="none", alpha=alpha, zorder=z))


def sheet(ax, x, y, w, h, rise, fc, ec=INK, lw=.5, z=3):
    """A thin sheet turned away from the reader: vertical sides, top and bottom rising by `rise`. Several, dark to pale, are a feature stack."""
    ax.add_patch(Polygon([(x, y), (x + w, y + rise), (x + w, y + rise + h), (x, y + h)], fc=fc, ec=ec, lw=lw, zorder=z, joinstyle="round"))


def fade(ax, x, y, w, h, t=.55, z=20):
    """Push a finished part back, such as the designs that were not chosen: draw it like the main one, then call this over it."""
    ax.add_patch(Rectangle((x, y), w, h, fc="white", ec="none", alpha=t, zorder=z))


def zoom(ax, small, big, color=GREY, lw=.6, wedge=0, z=1):
    """Open a part: dashed leaders from the right corners of `small` to the left corners of `big` (x, y, w, h); wedge=.1 tints between them."""
    (x, y, w, h), (X, Y, _, H) = small, big
    if wedge: ax.add_patch(Polygon([(x + w, y + h), (X, Y + H), (X, Y), (x + w, y)], fc=tint(color, wedge), ec="none", zorder=z))
    for a, b in ((y + h, Y + H), (y, Y)): ax.plot([x + w, X], [a, b], color=color, lw=lw, ls=(0, (4, 2.5)), zorder=z)


# ---- lines
def arrow(ax, points, color=INK, lw=.7, head=3.6, bend=0, ls="-", r=.06, style="barb", z=5):
    """A line through the points, corners rounded by r inches, one head at the end: "barb", "tri", "open" or None (a line that joins another).
    `bend` bows a two-point arrow; two arrows with opposite bends make a forward and a backward path."""
    P = [np.array(p, float) for p in points]; L = head / 72; v, c = [P[0]], [Curve.MOVETO]; bowed = bend and len(P) == 2
    if bowed: d = P[1] - P[0]; P.insert(1, (P[0] + P[1]) / 2 + bend * np.array([d[1], -d[0]]))
    u = P[-1] - P[-2]; u /= np.hypot(*u); n = np.array([-u[1], u[0]]); t = P[-1]; end = t - u * L * {"barb": .72, "tri": .95, "open": .12, None: 0}[style]
    if bowed: v += [P[1], end]; c += [Curve.CURVE3] * 2
    else:
        for a, q, b in zip(P, P[1:], P[2:]):
            la, lb = np.hypot(*(a - q)), np.hypot(*(b - q)); e = min(r, la / 2, lb / 2); v += [q + (a - q) * e / la, q, q + (b - q) * e / lb]; c += [Curve.LINETO, Curve.CURVE3, Curve.CURVE3]
        v.append(end); c.append(Curve.LINETO)
    ax.add_patch(PathPatch(Curve(v, c), fc="none", ec=color, lw=lw, ls=ls, zorder=z, capstyle="butt", joinstyle="round"))
    if style in ("barb", "tri"):
        k = L * (.42 if style == "barb" else .5); ax.add_patch(Polygon([t, t - u * L + n * k, t - u * L * (.72 if style == "barb" else 1), t - u * L - n * k], fc=color, ec="none", zorder=z + .1))
    elif style == "open": ax.plot(*zip(t - u * L * .8 + n * L * .55, t, t - u * L * .8 - n * L * .55), color=color, lw=lw, zorder=z, solid_joinstyle="miter", solid_capstyle="butt")


def timeline(ax, y, cuts, names, color=GREY, size=6.5, lw=.5, tick=.035, room=.1):
    """A time axis under the figure: a tick at every inner cut, the name of each round in the middle of its stretch, a head at the end."""
    for i, (a, b, s) in enumerate(zip(cuts, cuts[1:], names)):
        m = (a + b) / 2; text(ax, m, y - .34 * size / 72, s, size, va="baseline"); ax.plot([a, m - room], [y, y], color=color, lw=lw)
        if i < len(names) - 1: ax.plot([m + room, b], [y, y], color=color, lw=lw); ax.plot([b, b], [y - tick, y + tick], color=color, lw=lw)
        else: arrow(ax, [(m + room, y), (b, y)], color, lw)


if __name__ == "__main__":
    B, R, G = "#4F83C4", "#B84A45", "#5FA588"; g = np.random.default_rng(0); fig, ax = canvas(6.75, 2.6); reds = ramp("#FBEAE3", "#F0C3B3", "#DD8877", "#BC4F49", "#842A2A"); name = lambda x, y, s: text(ax, x, y, s, 6, GREY)
    matrix(ax, .15, 1.75, .6, .6, g.random((14, 14)) ** 1.4, reds, frame="#5E2422", keep=.6); name(.45, 1.65, "matrix, keep=.6"); matrix(ax, 1.0, 1.75, .6, .6, [[1 - (i - j) / 14 if i >= j else np.nan for j in range(14)] for i in range(14)], B, blank="#F1F6FC", frame=INK); name(1.3, 1.65, "matrix, nan blank")
    matrix(ax, 1.85, 1.75, .4, .6, g.random((6, 4)), ramp("#D6E9F8", "#8FD3DA", "#4FB7E8", "#2F7FC0")); stripes(ax, 2.25, 1.75, .2, .6, 2.6, 1.3, INK); name(2.15, 1.65, "stripes, bold"); matrix(ax, 2.7, 2.05, .9, .3, g.random((4, 14)), reds); matrix(ax, 2.7, 1.75, .2, .3, g.random((4, 3)), G); stripes(ax, 2.9, 1.75, .7, .3); ax.add_patch(Rectangle((2.7, 1.75), .9, .6, fc="none", ec=INK, lw=.5, zorder=6)); name(3.15, 1.65, "stored and saved")
    numbers(ax, 3.85, 1.75, .8, .6, [[4, 0, 1, -1], [3, -2, -1, -3], [-3, 1, 0, 2]], [["#FFF2CC", "#DEEBF7", "#FFF2CC", "#DEEBF7"]] * 3); name(4.25, 1.65, "numbers"); stems(ax, 4.9, 1.8, .75, .5, np.exp(-np.arange(24) / 9), R, off=.5); name(5.27, 1.65, "stems, off=.5"); bars(ax, 5.95, 1.8, .4, .45, [.25, .55, 1, .4, .2], hit=2); name(6.15, 1.65, "bars, hit=2")
    cards(ax, .15, .95, .5, .35, dx=.07, dy=.06, fc=G); name(.45, .82, "cards"); slab(ax, 1.05, .9, .12, .4, .25, "#A9CF8E", front="#FFA566", cuts=(.35, .65)); name(1.2, .82, "slab"); cube(ax, 1.75, 1.12, .14, "#D9365E"); cube(ax, 2.05, 1.12, .14, "#D9365E", .3); name(1.9, .82, "cube"); [sheet(ax, 2.4 + i * .09, .9 - i * .02, .2, .35, .09, tint(B, 1 - .25 * i), z=3 + i) for i in range(4)]; name(2.65, .77, "sheets")
    trapezoid(ax, 3.1, .92, .35, .45, fc=tint(B, .35), ec=B); name(3.27, .82, "trapezoid"); pill(ax, 3.85, 1.2, "Dense", fc=tint(B, .35)); op(ax, 3.75, .98); op(ax, 3.95, .98, "x"); name(3.85, .82, "pill, op"); box(ax, 4.3, 1.05, .2, .15, "#F3F3F6", INK, r=.02); box(ax, 4.75, .92, .5, .45, "#F3F3F6", INK); zoom(ax, (4.3, 1.05, .2, .15), (4.75, .92, .5, .45)); fade(ax, 5.0, .9, .27, .5); name(4.8, .82, "zoom, fade")
    arrow(ax, [(5.5, 1.25), (6.1, 1.25)], bend=-.2); arrow(ax, [(6.1, 1.12), (5.5, 1.12)], B, bend=-.2); arrow(ax, [(6.25, .95), (6.25, 1.3), (6.6, 1.3)], R); name(5.95, .82, "arrow, bend, corners"); bracket(ax, .3, 1.5, .45, "bracket"); [arrow(ax, [(2 + i * .7, .5), (2.5 + i * .7, .5)], style=s) for i, s in enumerate(("barb", "tri", "open"))]; name(2.95, .36, 'style="barb", "tri", "open"'); formula(ax, 4.8, .45, [("$V$ diag(", INK), ("$g$", B), (r" $\odot$ ", INK), ("$s$", R), (r") $U^\top$", INK)]); mark(ax, 5.8, .5); mark(ax, 6, .5, False, R)
    [blocks(ax, .15 + (.12 if i == 1 else 0), .02 + .1 * i, .075, g.random(9) ** 3, B if i == 1 else "#5A5F66") for i in range(3)]; name(1.2, .15, "blocks")
    tokens(ax, 2, .1, .52, .15, ["The", "train", "leaves"], ["#EBECEE", "#EBECEE", tint(B, .3)], notes=["0.61", "0.40", "0.87"]); name(2.8, .03, "tokens, notes"); gauge(ax, 4.3, .14, .6, .07, .65, .4); name(4.6, .03, "gauge, tick=.4")
    store(ax, 3.68, .28, .48, [tint(B, .5), "#8AD2C2"], h=.075, depth=.06); name(3.92, .03, "store")
    layers(ax, 5.15, .1, .3, 4, B); disc(ax, 5.36, .24); lens(ax, 5.36, .242, .027); name(5.35, .03, "layers, disc, lens"); disc(ax, 6.4, .5, "1"); timeline(ax, .2, (5.85, 6.25, 6.65), ("$T_1$", "$T_2$")); name(6.25, .03, "timeline")
    fig.savefig(sys.argv[1])
