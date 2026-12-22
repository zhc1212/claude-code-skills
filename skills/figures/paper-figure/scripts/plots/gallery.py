"""Eight compositions, one per kind of claim, on synthetic data. Copy the function that fits, feed it the real source.
usage: python3 gallery.py OUT_DIR [name ...]   (all data here is synthetic; never reuse a number)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from figkit import *

R = np.random.default_rng(0)


def crossing():
    """The sign of a comparison flips. Named regions carry the reading; pairs that do not flip stay grey."""
    names = ["Model A", "Model B", "Model C", "Model D", "Model E"]
    a, b, tie = np.array([-.30, -.42, -.18, -.50, -.25]), np.array([.12, .17, .09, -.14, .01]), .03
    fig, ax = figure(height=1.7)
    ax.axvspan(-tie, tie, color=GRID, lw=0)
    for i, (p, q) in enumerate(zip(a, b)):
        c = ACCENT if q > tie else GREYS[1]
        ax.annotate("", (q, i), (p, i), arrowprops=dict(arrowstyle="-|>", color=c, lw=1.4, shrinkA=3, shrinkB=0, mutation_scale=8))
        ax.plot(p, i, "o", mfc="white", mec=c, ms=4.6)
    ax.set(yticks=range(5), yticklabels=names, ylim=(4.6, -.6), xlim=(-.56, .26), xlabel="Loss difference, X − Y")
    for x, s, h in ((-.3, "X better", "center"), (0, "tie", "center"), (.145, "Y better", "center")):
        ax.text(x, 1.02, s, transform=ax.get_xaxis_transform(), ha=h, va="bottom", color=MUTED)
    ax.spines["left"].set_visible(False)
    return fig


def gap_curve():
    """An advantage grows along a variable: both curves, and the gap drawn where it is read."""
    x = np.array([40, 50, 60, 70, 80]); base, ours = np.array([10.2, 11.1, 12.9, 16.2, 23]), np.array([10, 10.6, 11.8, 13.9, 17.4])
    fig, ax = figure(height=1.8)
    ax.fill_between(x, ours, base, color=ACCENT, alpha=.10, lw=0)
    ax.plot(x, base, color=GREYS[1]); ax.plot(x, ours, color=ACCENT, lw=1.9)
    ax.set(xticks=x, xticklabels=[f"{v}%" for v in x], xlim=(39, 90), ylim=(8, 24.5), xlabel="Compression", ylabel="Perplexity")
    delta(ax, 80, base[-1], ours[-1], "−24%", ACCENT)
    end_labels(ax, 80, [base[-1], ours[-1]], ["Baseline", "Ours"], [MUTED, ACCENT])
    return fig


def paired_diff():
    """Ours wins in most settings: one signed difference per setting, sorted, with the count stated."""
    d = np.sort(np.r_[-R.gamma(3, .9, 15), .5, .9, 1.4])
    fig, ax = figure(height=1.5)
    c = [ACCENT if v < 0 else GREYS[1] for v in d]
    ax.vlines(range(len(d)), 0, d, color=c, lw=1.6); ax.scatter(range(len(d)), d, c=c, s=16, zorder=3, lw=0)
    ax.axhline(0, color=RULE, lw=.8); ax.set(xticks=[], ylabel="Ours − baseline (%)", xlabel="18 settings, sorted")
    ax.spines["bottom"].set_visible(False)
    ax.text(.98, .1, f"lower in {sum(d < 0)} of {len(d)}", transform=ax.transAxes, ha="right", color=ACCENT, fontweight="bold")
    return fig


def index_shift():
    """Where along an index a quantity moves: a signed strip per setting, and its summary on the same rows."""
    L, rows = 32, ["40%", "60%", "80%"]
    z = np.array([k * np.linspace(-1, 1, L) + R.normal(0, .35, L) for k in (.6, 1.1, 1.6)]); z -= z.mean(1, keepdims=True)
    before = np.array([34, 33, 32]); after = before + z[:, 2 * L // 3:].sum(1) / 2
    fig, (a, b) = figure(height=1.35, full=True, ncols=2, width_ratios=(2.2, 1), sharey=True)
    cmap = mc.LinearSegmentedColormap.from_list("d", [SECOND, "white", ACCENT]); m = np.abs(z).max()
    im = a.pcolormesh(np.arange(L + 1), np.arange(4) - .5, z, cmap=cmap, vmin=-m, vmax=m, edgecolor="white", lw=.6)
    a.set(yticks=range(3), yticklabels=rows, ylim=(2.6, -.6), xticks=[.5, L - .5], xticklabels=["1", str(L)], xlabel="Layer")
    title(a, "(a) Change in share by layer"); title(b, "(b) Share of the last third (%)")
    for s in ("left", "bottom"): a.spines[s].set_visible(False)
    fig.colorbar(im, ax=a, ticks=[-m, 0, m], format=lambda v, _: f"{v:+.1f}" if v else "0", aspect=12, pad=.01).outline.set_visible(False)
    for i, (p, q) in enumerate(zip(before, after)):
        b.plot([p, q], [i, i], color=ACCENT, lw=1.4); b.plot(p, i, "o", mfc="white", mec=GREYS[0], ms=4.6); b.plot(q, i, "o", color=ACCENT, ms=4.8)
        b.annotate(f"+{q - p:.1f}", (q, i), xytext=(6, 0), textcoords="offset points", va="center", color=ACCENT)
    b.set_xlim(30, after.max() + 3); b.spines["left"].set_visible(False)
    return fig


def stacked_focus():
    """A total falls because one part vanishes: that part sits on the baseline in the accent, the rest is grey."""
    names, wait, rest = ["Dense", "Ours 60%", "Ours 80%"], np.array([.95, .40, .08]), np.array([[1.3, 1.6, 1.7], [.5, .6, .6]])
    fig, ax = figure(height=1.9)
    ax.bar(names, wait, .56, color=ACCENT); y = wait.copy()
    for part, c in zip(rest, GREYS[1:]): ax.bar(names, part, .56, bottom=y, color=c); y += part
    for i, (w, t) in enumerate(zip(wait, y)):
        ax.text(i, t + .06, f"{t:.1f} s", ha="center", va="bottom", color=INK)
        ax.text(i, w / 2, f"{w:.2f}", ha="center", va="center", color="white", fontweight="bold") if w > .3 else \
            ax.annotate(f"{w:.2f}", (i + .28, w / 2), xytext=(3, 5), textcoords="offset points", va="center", color=ACCENT, fontweight="bold")
    mid = [wait[0] / 2, wait[0] + rest[0, 0] / 2, wait[0] + rest[0, 0] + rest[1, 0] / 2]
    ax.set(yticks=mid, yticklabels=["Waiting", "Backward", "Forward"], ylim=(0, 3.15)); ax.spines["left"].set_visible(False)
    ax.get_yticklabels()[0].set(color=ACCENT, fontweight="bold")
    return fig


def fit_slope():
    """A law holds: markers for data, a dark dashed fit, and the exponent on the plot."""
    x = np.logspace(1, 4, 14); y = 40 * x ** -.5 * np.exp(R.normal(0, .12, 14)); k, c = np.polyfit(np.log(x), np.log(y), 1)
    fig, ax = figure(height=1.8)
    ax.loglog(x, y, "o", color=ACCENT, ms=4.6, mec="white", mew=.5); ax.loglog(x, np.exp(c) * x ** k, "--", color=INK, lw=1.1)
    ax.text(x[8], np.exp(c) * x[8] ** k * 1.7, f"slope {k:.2f}".replace("-", "−"), color=INK)
    ax.minorticks_off(); ax.set(xlabel="Model dimension", ylabel="Loss")
    return fig


def tradeoff():
    """Best on two metrics at once: names beside the points, one coloured mark, the good corner marked."""
    pts = dict(MethodA=(1.2, .81), MethodB=(2.4, .86), MethodC=(14, .89), MethodD=(24, .84)); ours = (150, .905)
    fig, ax = figure(height=1.8)
    for n, (x, y) in pts.items():
        ax.plot(x, y, "o", color=GREYS[0], ms=4.6); ax.annotate(n, (x, y), xytext=(5, 0), textcoords="offset points", va="center", color=MUTED)
    ax.plot(*ours, "*", color=SECOND, ms=11, mew=0); ax.annotate("Ours", ours, xytext=(-7, 0), textcoords="offset points", va="center", ha="right", color=SECOND, fontweight="bold")
    ax.set(xscale="log", xlim=(.8, 300), ylim=(.78, .93), xlabel="Speed (frames/s)", ylabel="Accuracy"); ax.minorticks_off()
    ax.text(.985, .03, "better: up and right", transform=ax.transAxes, ha="right", color=MUTED)
    return fig


def ordered_sweep():
    """More of one variable helps: one hue from light to dark, values named at the line ends."""
    depth, t = [4, 8, 16, 32, 64], np.linspace(0, 100, 60)
    fig, ax = figure(height=1.9); C = ramp(5); end = []
    for d, c in zip(depth, C):
        y = 100 * (np.log2(d) / 6.4) * (1 - np.exp(-t / 22)); ax.plot(t, y, color=c, lw=1.6); end.append(y[-1])
    ax.set(xlim=(0, 122), ylim=(0, 100), xticks=[0, 50, 100], xlabel="Training step (thousands)", ylabel="Success (%)"); ax.hlines(range(20, 101, 20), 0, 100, color=GRID, lw=.6, zorder=0)
    end_labels(ax, 100, end, ["Depth 4"] + [str(d) for d in depth[1:]], [INK] * 5)
    return fig


ALL = [crossing, gap_curve, paired_diff, index_shift, stacked_focus, fit_slope, tradeoff, ordered_sweep]
if __name__ == "__main__":
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); style()
    for f in ALL:
        if len(sys.argv) == 2 or f.__name__ in sys.argv[2:]:
            fig = f(); fig.savefig(out / f"{f.__name__}.pdf"); fig.savefig(out / f"{f.__name__}.png", dpi=220); plt.close(fig); print(f.__name__)
