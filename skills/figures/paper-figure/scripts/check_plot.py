"""Check exported figure PDFs before anyone reviews them: collisions, smallest text, and colours that merge in grayscale.
usage: python3 check_plot.py OUT_DIR fig.pdf [fig2.pdf ...]
Prints candidates and writes a grayscale PNG per figure to OUT_DIR. The collision geometry comes from nature-figure's
audit_figure_collisions.py. A label with a masking background is still reported, so zoom in before changing anything.
The 10 L* threshold follows bigohofone/paper-figure-skill (MIT)."""
import colorsys, itertools, subprocess, sys
from pathlib import Path
import fitz

COLLIDE = Path(__file__).resolve().parents[2] / "nature-figure/scripts/audit_figure_collisions.py"


def lab_l(c):
    c = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in c]
    y = .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
    return 116 * y ** (1 / 3) - 16 if y > .008856 else 903.3 * y


def main(out, pdfs):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    for pdf in map(Path, pdfs):
        page = fitz.open(pdf)[0]; print(f"== {pdf.name}  {page.rect.width / 72:.2f} x {page.rect.height / 72:.2f} in")
        spans = [s for b in page.get_text("dict")["blocks"] for l in b.get("lines", []) for s in l["spans"] if s["text"].strip()]
        if spans:
            s = min(spans, key=lambda s: s["size"]); print(f"   smallest text {s['size']:.1f} pt: {s['text'].strip()[:30]!r}; fonts: {', '.join(sorted({s['font'].split('+')[-1] for s in spans}))}")
        else: print("   no live text: outlined or raster, measure by eye")
        cols = {tuple(round(v, 2) for v in c) for d in page.get_drawings() for c in (d.get("fill"), d.get("color")) if c and len(c) == 3}
        cols = [c for c in cols if max(c) - min(c) > .25]
        near = {}  # one line per pair of hues: the two shades closest in lightness
        for a, b in itertools.combinations(sorted(cols), 2):
            (ha, *_), (hb, *_) = colorsys.rgb_to_hsv(*a), colorsys.rgb_to_hsv(*b); h = abs(ha - hb); d = abs(lab_l(a) - lab_l(b))
            if min(h, 1 - h) > .07 and d < 10:
                k = tuple(sorted((round(ha * 6) % 6, round(hb * 6) % 6))); near[k] = min(near.get(k, (99,)), (d, a, b))
        for d, a, b in near.values():
            print("   same grey: " + " / ".join("#%02X%02X%02X" % tuple(round(255 * v) for v in c) for c in (a, b)) + f" (dL* {d:.1f}): each also needs a marker, dash, position or label")
        page.get_pixmap(dpi=200, colorspace=fitz.csGRAY).save(out / f"{pdf.stem}_grey.png")
        if COLLIDE.exists():
            r = subprocess.run([sys.executable, str(COLLIDE), str(pdf)], capture_output=True, text=True, timeout=60)
            print("\n".join("   " + l for l in r.stdout.splitlines() if l.startswith(("[FAIL]", "[WARN]", "  other", "summary"))) or "   " + r.stderr.strip()[-200:])
        else: print("   collisions not checked: nature-figure is not installed")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
