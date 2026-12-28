"""Eight compositions, one per kind of claim, on synthetic data. Copy the function that fits, feed it the real source.
usage: python3 gallery.py OUT_DIR [name ...]   (all data here is synthetic; never reuse a number)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from figkit import *

R = np.random.default_rng(0)


def crossing():
    """The sign of a comparison flips. Open and filled markers either side of a tie band; the regions are named."""
    names = ["Model A", "Model B", "Model C", "Model D", "Model E"]
    a, b, tie = np.array([-.30, -.42, -.18, -.50, -.25]), np.array([.12, .17, .09, -.14, .01]), .03
    fig, ax = figure(height=1.7)
    ax.axvspan(-tie, tie, color=GRID, lw=0)
    for i, (p, q) in enumerate(zip(a, b)):
        ax.plot([p, q], [i, i], color=GREYS[1], lw=1, zorder=2)
        ax.plot(p, i, "o", mfc="white", mec=INK, mew=.8, ms=4, label=None if i else "Before"); ax.plot(q, i, "o", color=STRESS, mec=INK, mew=.5, ms=4, label=None if i else "After")
    ax.axvline(0, color=INK, lw=.7); ax.grid(axis="x")
    ax.set(yticks=range(5), yticklabels=names, ylim=(4.6, -2.6), xlim=(-.56, .32), xlabel="Loss difference, X − Y")
    ax.text(-.045, -1, "X better", ha="right", va="center"); ax.text(.045, -1, "Y better", va="center")
    ax.legend(loc="upper center", ncol=2, handlelength=.8, borderaxespad=.3)
    return fig


def gap_curve():
    """An advantage grows along a variable: both curves, and the gap drawn where it is read."""
    x = np.array([40, 50, 60, 70, 80]); base, ours = np.array([10.2, 11.1, 12.9, 16.2, 23]), np.array([10, 10.6, 11.8, 13.9, 17.4])
    fig, ax = figure(height=1.8)
    ax.fill_between(x, ours, base, color=ACCENT, alpha=.10, lw=0)
    ax.plot(x, base, color=GREYS[1]); ax.plot(x, ours, color=ACCENT, lw=1.9)
    ax.set(xticks=x, xticklabels=[f"{v}%" for v in x], xlim=(39, 90), ylim=(8, 24.5), xlabel="Compression", ylabel="Perplexity")
    delta(ax, 80, base[-1], ours[-1], f"{ours[-1] / base[-1] - 1:+.0%}".replace("-", "−")); ax.grid(axis="y")
    end_labels(ax, 80, [base[-1], ours[-1]], ["Baseline", "Ours"])
    return fig


def paired_diff():
    """Ours wins in most settings: one signed difference per setting, sorted, with the count stated."""
    d = np.sort(np.r_[-R.gamma(3, .9, 15), .5, .9, 1.4])
    fig, ax = figure(height=1.5)
    c = [ACCENT if v < 0 else GREYS[1] for v in d]
    ax.vlines(range(len(d)), 0, d, color=c, lw=1.6); ax.scatter(range(len(d)), d, c=c, s=16, zorder=3, lw=0)
    ax.axhline(0, color=INK, lw=.8); ax.set(xticks=[], ylabel="Ours − baseline (%)", xlabel=f"{len(d)} settings, sorted")
    ax.grid(axis="y"); ax.text(.97, .08, f"lower in {sum(d < 0)} of {len(d)}", transform=ax.transAxes, ha="right")
    return fig


def index_shift():
    """Where along an index a quantity moves: the change summed from the start, whose depth at a cut is the gain beyond it."""
    L, rows = 32, ["40%", "60%", "80%"]
    z = np.array([k * np.linspace(-1, 1, L) + R.normal(0, .35, L) for k in (.6, 1.1, 1.6)])
    z -= z.mean(1, keepdims=True)  # synthetic only: real shares are plotted as they are, and must pass the next line
    assert np.allclose(z.sum(1), 0, atol=1e-6), "a change in share under a fixed total sums to zero"
    before = np.array([34, 33, 32]); after = before + z[:, 2 * L // 3:].sum(1) / 2
    fig, (a, b) = figure(height=1.8, full=True, ncols=2, width_ratios=(1.5, 1))
    for v, c, ls, n in zip(z, ramp(3), (":", "--", "-"), rows): a.plot(range(L + 1), np.r_[0, np.cumsum(v)] / 2, ls, color=c, label=n)
    a.axhline(0, color=INK, lw=.6); a.axvline(2 * L // 3, color=GREYS[1], lw=.6, ls="--"); a.grid(axis="y")
    a.set(xlim=(0, L), xlabel="Layer", ylabel="Cumulative change (pp)"); a.legend(loc="lower left", borderaxespad=.3)
    for i, (p, q) in enumerate(zip(before, after)):
        b.plot([p, q], [i, i], color=GREYS[1], lw=1, zorder=2); b.plot(p, i, "o", mfc="white", mec=INK, mew=.8, ms=4, label=None if i else "Baseline"); b.plot(q, i, "s", color=ACCENT, mec=INK, mew=.5, ms=4, label=None if i else "Ours")
    b.set(yticks=range(3), yticklabels=rows, ylim=(2.5, -1.2), xlim=(30, after.max() + 3), xlabel="Share of the last third (%)"); b.grid(axis="x"); b.legend(loc="upper center", ncol=2, handlelength=.8, borderaxespad=.3)
    subcaptions(fig, (a, b), ["(a) Change in share, summed from the first layer", "(b) Share of the last third"])
    return fig


def stacked_focus():
    """A total falls because one part vanishes: that part sits on the baseline in the stress colour, the rest is grey."""
    names, wait, rest = ["Dense", "Ours 60%", "Ours 80%"], np.array([.95, .40, .08]), np.array([[1.3, 1.6, 1.7], [.5, .6, .6]])
    fig, ax = figure(height=1.9)
    ax.bar(names, wait, .56, color=STRESS, ec=INK, label="Waiting"); y = wait.copy()
    for part, c, n in zip(rest, ("#A6A6A6", "#E0E0E0"), ("Backward", "Forward")): ax.bar(names, part, .56, bottom=y, color=c, ec=INK, label=n); y += part
    for i, w in enumerate(wait): ax.text(i, w / 2 if w > .3 else w + .16, f"{w:.2f}", ha="center", va="center", color="white" if w > .3 else INK)
    ax.set(ylim=(0, 4.3), yticks=range(4), ylabel="Time per update (s)"); ax.grid(axis="y"); ax.tick_params(axis="x", length=0)
    ax.legend(reverse=True, loc="upper center", ncol=3, borderaxespad=.3, handlelength=1.4, columnspacing=1)
    return fig


def fit_slope():
    """A law holds: markers for data, a dark dashed fit, and the exponent on the plot."""
    x = np.logspace(1, 4, 14); y = 40 * x ** -.5 * np.exp(R.normal(0, .12, 14)); k, c = np.polyfit(np.log(x), np.log(y), 1)
    fig, ax = figure(height=1.8)
    ax.loglog(x, y, "o", color=ACCENT, ms=4.6, mec="white", mew=.5); ax.loglog(x, np.exp(c) * x ** k, "--", color=INK, lw=1.1)
    ax.text(x[8], np.exp(c) * x[8] ** k * 1.7, f"slope {k:.2f}".replace("-", "−"))
    ax.minorticks_off(); ax.set(xlabel="Model dimension", ylabel="Loss")
    return fig


def tradeoff():
    """Best on two metrics at once: names beside the points, one coloured mark, the good corner marked."""
    pts = dict(MethodA=(1.2, .81), MethodB=(2.4, .86), MethodC=(14, .89), MethodD=(24, .84)); ours = (150, .905)
    fig, ax = figure(height=1.8)
    for n, (x, y) in pts.items():
        ax.plot(x, y, "o", color=GREYS[0], ms=4.6); ax.annotate(n, (x, y), xytext=(5, 0), textcoords="offset points", va="center")
    ax.plot(*ours, "*", color=ACCENT, ms=11, mew=0); ax.annotate("Ours", ours, xytext=(-7, 0), textcoords="offset points", va="center", ha="right")
    ax.set(xscale="log", xlim=(.8, 300), ylim=(.78, .93), xlabel="Speed (frames/s)", ylabel="Accuracy"); ax.minorticks_off()
    ax.text(.985, .03, "better: up and right", transform=ax.transAxes, ha="right")
    return fig


def ordered_sweep():
    """More of one variable helps: one hue from light to dark, values named at the line ends."""
    depth, t = [4, 8, 16, 32, 64], np.linspace(0, 100, 60)
    fig, ax = figure(height=1.9); C = ramp(5); end = []
    for d, c in zip(depth, C):
        y = 100 * (np.log2(d) / 6.4) * (1 - np.exp(-t / 22)); ax.plot(t, y, color=c, lw=1.6); end.append(y[-1])
    ax.set(xlim=(0, 122), ylim=(0, 100), xticks=[0, 50, 100], xlabel="Training step (thousands)", ylabel="Success (%)"); ax.hlines(range(20, 101, 20), 0, 100, color=GRID, lw=.6, zorder=0)
    end_labels(ax, 100, end, ["Depth 4"] + [str(d) for d in depth[1:]])
    return fig


ALL = [crossing, gap_curve, paired_diff, index_shift, stacked_focus, fit_slope, tradeoff, ordered_sweep]
if __name__ == "__main__":
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); style()
    for f in ALL:
        if len(sys.argv) == 2 or f.__name__ in sys.argv[2:]:
            fig = f(); save(fig, out / f"{f.__name__}.pdf"); fig.savefig(out / f"{f.__name__}.png", dpi=220); plt.close(fig); print(f.__name__)
