"""Measure how a figure is drawn, at its printed size: a published one to learn from, or a draft to compare with it.
usage: python3 dissect.py OUT_DIR FILE.pdf                    a figure exported on its own
       python3 dissect.py OUT_DIR PAPER.pdf fig=2             Figure 2 of a paper
       python3 dissect.py OUT_DIR PAPER.pdf page=3 [rect=x0,y0,x1,y1]   any part of a page, in points
       ... kind=plot                                          compare with published plots instead of method figures
       python3 dissect.py OUT_DIR IMAGE.png width=6.8         a raster: printed width in inches, for viewing only
Prints lines, arrowheads, type, fill and outline pairs, corner radii and object sizes beside the middle half of published ones,
and writes NAME_print.png (300 dpi at printed size) and NAME_large.png (for looking at how each object is built)."""
import collections, math, sys
from pathlib import Path
import fitz

# quartiles over the vector figures of the gallery, measured with this script (49 method and concept figures, 7 of them approved by the user, and 16
# plots, 2026-12-25): what is common, not what is good. Too few plots have arrowheads, so theirs is the method value.
PUBLISHED = {"main line": (.4, .8), "arrowhead": (3, 5.9), "main text": (5.6, 8.8), "smallest text": (4.5, 6.6), "median object": (4, 19), "objects": (57, 158)}
PLOTS = {"main line": (.3, .6), "arrowhead": (3, 5.9), "main text": (5.5, 8.8), "smallest text": (4.7, 7.6), "median object": (2, 5.9), "objects": (41, 233)}


def find(pdf, no):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "figure-audit/scripts")); import figure_text_audit as fta
    figs = [f for f in fta.audit(str(pdf), 7.0)["figures"] if f["caption"]]
    for f in figs:
        if f["caption"].lower().startswith("fig") and f["caption"].split()[-1].strip(":.") == str(no) and f["panels"]:
            for note in f["notes"]:
                print(f"Review {f['caption']}: {note}", file=sys.stderr)
            rect = fitz.Rect()
            for panel in f["panels"]:
                rect |= fitz.Rect(panel["rect_pt"])
            return f["page"] - 1, rect
    sys.exit(f"Figure {no} not located; found {[(f['caption'], 'page %d' % f['page']) for f in figs][:9]}. Give page=N and rect=x0,y0,x1,y1.")


def hx(c): return "#%02X%02X%02X" % tuple(round(255 * v) for v in c[:3]) if c else None


def middle(v):
    v = sorted(v); return v[len(v) // 2] if v else None


def slanted(its):
    """A parallelogram, such as the top face of a solid: not an arrowhead."""
    p = [i[1] for i in its if i[0] == "l"]; return len(p) == 4 and abs(p[0] + p[2] - p[1] - p[3]) < .1


def measure(page, r):
    line, ink, area, pairs, text, font, radius = (collections.Counter() for _ in range(7)); heads, size = [], []; n = 0
    for d in page.get_drawings():
        b = d["rect"]
        if b.x0 > r.x1 or b.x1 < r.x0 or b.y0 > r.y1 or b.y1 < r.y0 or b.width > 1.02 * r.width and b.height > 1.02 * r.height: continue  # not r.intersects(): it is false for a level or upright line
        n += 1; its = d["items"]; curves = [i for i in its if i[0] == "c"]; L = sum(abs(i[1] - i[-1]) if i[0] in "lc" else 2 * (i[1].width + i[1].height) if i[0] == "re" else 0 for i in its)
        w, s, f = round(d.get("width") or 0, 2), hx(d.get("color")) if "s" in d["type"] else None, hx(d.get("fill")) if "f" in d["type"] else None
        if s and w: line[w] += L; ink[s] += L
        if f:
            area[f] += b.width * b.height; size.append(max(b.width, b.height))
            if s and w and s != f: pairs[f"{f} in {s}"] += b.width * b.height
            if not s and 1.5 < max(b.width, b.height) < 9 and 3 <= len(its) <= 5 and len(curves) <= 2 and min(b.width, b.height) < .95 * max(b.width, b.height) + .4 and not any(i[0] == "re" for i in its) and not slanted(its): heads.append(round(max(b.width, b.height), 1))
        if len(curves) == 4 and min(b.width, b.height) > 8: radius[round(min(abs(curves[0][1].x - curves[0][4].x), abs(curves[0][1].y - curves[0][4].y)), 1)] += 1
    for bl in page.get_text("dict", clip=r)["blocks"]:
        for l in bl.get("lines", []):
            for s in l["spans"]:
                k = len(s["text"].strip())
                if k: text[round(s["size"], 1)] += k; font[s["font"].split("+")[-1]] += k
    return dict(n=n, line=line, ink=ink, area=area, pairs=pairs, text=text, font=font, radius=radius, heads=heads, size=size)


def summary(m):
    common = [s for s, k in m["text"].items() if k >= 3]
    return {"main line": m["line"].most_common(1)[0][0] if m["line"] else None, "arrowhead": middle(m["heads"]) if len(m["heads"]) > 2 else None, "main text": m["text"].most_common(1)[0][0] if m["text"] else None,
            "smallest text": min(common) if common else None, "median object": round(middle(m["size"]), 1) if m["size"] else None, "objects": m["n"]}


def main(out, file, **k):
    out = Path(out); out.mkdir(parents=True, exist_ok=True); file = Path(file); stem = out / (file.stem + (f"_f{k['fig']}" if "fig" in k else f"_p{k['page']}" if "page" in k else ""))
    if file.suffix.lower() != ".pdf":
        from PIL import Image
        im = Image.open(file).convert("RGB")
        im.save(f"{stem}_large.png")
        if "width" not in k:
            return print(f"Raster width unknown. View {stem}_large.png for composition only. Supply width=INCHES for print.")
        try:
            w = float(k["width"])
        except ValueError:
            sys.exit("Supply a positive printed width in inches.")
        if not math.isfinite(w) or w < 1 / 300:
            sys.exit("Supply a positive printed width in inches.")
        im.resize((round(w * 300), max(1, round(im.height * w * 300 / im.width))), Image.LANCZOS).save(f"{stem}_print.png")
        return print(f"raster: nothing to measure. View {stem}_large.png")
    doc = fitz.open(file)
    if "fig" in k: p, r = find(file, k["fig"])
    else: p = int(k.get("page", 1)) - 1; r = fitz.Rect(*map(float, k["rect"].split(","))) if "rect" in k else doc[p].rect
    page = doc[p]; page.get_pixmap(clip=r, dpi=300).save(f"{stem}_print.png"); page.get_pixmap(clip=r, dpi=min(700, int(1900 * 72 / r.width))).save(f"{stem}_large.png")
    m = measure(page, r); print(f"== {stem.name}  page {p + 1}, {r.width / 72:.2f} x {r.height / 72:.2f} in")
    if m["text"]:
        print(f"   smallest text  {min(m['text']):.1f} pt (all glyphs, including scripts)")
        print("   The published minimum below counts sizes used by at least three characters.")
    if m["n"] < 8: return print(f"   almost no vector objects: a raster inside the PDF. View {stem}_large.png")
    for key, v in summary(m).items(): lo, hi = (PLOTS if k.get('kind') == 'plot' else PUBLISHED)[key]; label = "min (3+ chars)" if key == "smallest text" else key; print(f"   {label:14} {v if v is not None else 'none found'}{'' if key == 'objects' or v is None else ' pt'}   published {lo} to {hi}{'' if v is None or lo <= v <= hi else '   <- outside'}")
    T = sum(m["line"].values()) or 1; show = lambda c, n, f=lambda k, v: f"{k}": ", ".join(f(a, b) for a, b in c.most_common(n)) or "none"
    print("   lines:   " + show(m["line"], 5, lambda a, b: f"{a} pt {b / T:.0%}") + "; colours " + show(m["ink"], 5, lambda a, b: f"{a} {b / T:.0%}")); print("   fills:   " + show(m["area"], 9)); print("   outlined: " + show(m["pairs"], 6))
    print("   type:    " + show(m["text"], 5, lambda a, b: f"{a} pt x{b}") + "; " + show(m["font"], 3)); print("   corners: " + show(m["radius"], 3, lambda a, b: f"{a} pt x{b}")); print(f"   view {stem}_large.png for how each object is built")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], **dict(a.split("=", 1) for a in sys.argv[3:]))
