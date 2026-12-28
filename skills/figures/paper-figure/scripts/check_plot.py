"""Check exported figure PDFs before anyone reviews them: what the eye meets first, collisions, smallest text, objects cut by the page
edge or too thin to see, and colours that merge in grayscale.
usage: python3 check_plot.py OUT_DIR fig.pdf [fig2.pdf ...]
Prints candidates and writes a grayscale and a blurred glance PNG per figure to OUT_DIR. The collision geometry comes from nature-figure's
audit_figure_collisions.py; a crossing it reports counts only when the page without its words shows an edge right behind the letters, so a
line that ends under a disc, a cell or a label's mask is left out.
The 10 L* threshold follows bigohofone/paper-figure-skill (MIT)."""
import colorsys, itertools, json, subprocess, sys
from pathlib import Path
import fitz
import numpy as np
from PIL import Image, ImageFilter

COLLIDE = Path(__file__).resolve().parents[2] / "nature-figure/scripts/audit_figure_collisions.py"
if not COLLIDE.exists(): COLLIDE = Path("~/.claude/skills/nature-figure/scripts/audit_figure_collisions.py").expanduser()


def lab_l(c):
    c = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in c]
    y = .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
    return 116 * y ** (1 / 3) - 16 if y > .008856 else 903.3 * y


def past(r, P, by=0, down=0):
    """Does r leave the page P by more than `by` points? `down`: room under the baseline that a text box reserves without ink."""
    return r.x0 < P.x0 - by or r.x1 > P.x1 + by or r.y0 < P.y0 - by - down or r.y1 > P.y1 + by + down


def filled_rect(d):
    return d["type"] in ("f", "fs") and len(d["items"]) == 1 and d["items"][0][0] == "re"


def plot_colours(drawings):
    """Estimate RGB on the last covering rectangular background, defaulting to white."""
    backgrounds = []
    for d in drawings:
        for key, opacity in (("fill", "fill_opacity"), ("color", "stroke_opacity")):
            c = d.get(key)
            if not c or len(c) != 3:
                continue
            alpha = d.get(opacity, 1)
            if alpha < 1:
                bg = next((rgb for rect, rgb in reversed(backgrounds) if rect.contains(d["rect"])), (1, 1, 1))
                c = tuple(alpha * a + (1 - alpha) * b for a, b in zip(c, bg))
            if key == "fill" and filled_rect(d):
                backgrounds.append((d["rect"], c))
            if max(c) - min(c) >= .05:
                yield tuple(round(v, 4) for v in c)


def visible(page, clipped):
    """The drawings, each with the part of its rectangle that its clip paths leave (hatching and curves run on under a clip)."""
    clip = {}
    for d in page.get_drawings(extended=True):
        clip = {k: v for k, v in clip.items() if k < d["level"]}
        if d["type"] == "clip": clip[d["level"]] = d["scissor"]
        elif d["type"] != "group":
            r = d["rect"]
            for c in clip.values():
                if c.contains(page.rect + (1, 1, -1, -1)): continue  # the page itself: what it cuts is what we look for
                r = fitz.Rect(max(r.x0, c.x0), max(r.y0, c.y0), min(r.x1, c.x1), min(r.y1, c.y1))
            if filled_rect(d) and max(d["rect"].width - r.width, d["rect"].height - r.height) > .5:
                clipped.append(d["rect"])
            if r.x1 >= r.x0 and r.y1 >= r.y0: yield {**d, "rect": r}


def renders(pdf, dpi=300):
    """The page as arrays, with its words and without them."""
    doc = fitz.open(pdf); page = doc[0]; out = []
    for bare in (False, True):
        if bare:
            for w in page.get_text("words"): page.add_redact_annot(fitz.Rect(w[:4]), fill=False)
            page.apply_redactions(images=0, graphics=0)
        q = page.get_pixmap(dpi=dpi); out.append(np.frombuffer(q.samples, "uint8").reshape(q.h, q.w, q.n)[..., :3].astype(int))
    return out


def behind(full, bare, box, dpi=300, jump=25):
    """Is there an edge behind the letters in `box` (points)?"""
    x0, y0, x1, y1 = (int(v * dpi / 72) for v in box); s = np.s_[max(y0, 0):y1 + 1, max(x0, 0):x1 + 1]; ink = np.abs(full[s] - bare[s]).max(2) > 40
    if not ink.any(): return True
    fill = lambda m: np.maximum.accumulate(m, 1) & np.maximum.accumulate(m[:, ::-1], 1)[:, ::-1]  # from the first to the last inked pixel of each row
    span = fill(ink) | fill(ink.T).T; b = bare[s]
    return any(((np.abs(q[3:] - q[:-3]).max(2) > jump) & m[3:] & m[:-3]).any() for q, m in ((b, span), (b.transpose(1, 0, 2), span.T)))


def separate_rows(ink, first, second, dpi=300):
    """Overlapping font boxes can still have a clear gap between printed rows."""
    upper, lower = sorted((first, second), key=lambda box: box[1])
    if not upper[1] < lower[1] < upper[3] < lower[3]:
        return False
    scale = dpi / 72
    left = max(0, int(min(upper[0], lower[0]) * scale))
    right = int(max(upper[2], lower[2]) * scale) + 1
    top, start, end, bottom = (max(0, int(y * scale)) for y in
                                (upper[1], lower[1], upper[3], lower[3]))
    rows = ink[:, left:right].any(axis=1)
    if not rows[top:start].any() or not rows[end+1:bottom+1].any():
        return False
    if not rows[start:end+1].all():
        return True
    # A font's reported bounds can be vertically offset from the glyphs.
    # For a shallow intersection accept a nearby gap of two full scanlines.
    height = min(end - top, bottom - start)
    if end - start > height / 4:
        return False
    pad = height // 6
    gap = ~rows[start-pad:end+1+pad]
    return (rows[top:start-pad].any() and rows[end+1+pad:bottom+1].any()
            and (gap[:-1] & gap[1:]).any())


def glance(page, png):
    """Blur the figure to what one look keeps, and name the words beside its three heaviest masses (dark or saturated ink)."""
    q = page.get_pixmap(dpi=100); im = Image.frombytes("RGB", (q.width, q.height), q.samples); a = np.asarray(im, float) / 255
    ink = (1 - a @ [.299, .587, .114]) * .7 + (a.max(2) - a.min(2)) * .3; r = int(im.width * .11); W, H = page.rect.width, page.rect.height
    m = np.asarray(Image.fromarray((ink * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(im.width * .03)), float).copy()
    words = page.get_text("words"); im.filter(ImageFilter.GaussianBlur(im.width * .012)).save(png); found = []
    for _ in range(3):
        y, x = np.unravel_index(m.argmax(), m.shape); X, Y = x / im.width * W, y / im.height * H
        near = sorted(words, key=lambda w: ((w[0] + w[2]) / 2 - X) ** 2 + ((w[1] + w[3]) / 2 - Y) ** 2)[:3]
        found.append(f"{m[y, x]:.0f} at ({x / im.width:.2f}, {y / im.height:.2f}) near {' '.join(w[4] for w in near)!r}"); m[max(0, y - r):y + r, max(0, x - r):x + r] = 0
    print(f"   glance: heaviest masses: " + "; ".join(found))


def main(out, pdfs):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    for pdf in map(Path, pdfs):
        page = fitz.open(pdf)[0]; print(f"== {pdf.name}  {page.rect.width / 72:.2f} x {page.rect.height / 72:.2f} in")
        spans = [s for b in page.get_text("dict")["blocks"] for l in b.get("lines", []) for s in l["spans"] if s["text"].strip()]
        if spans:
            s = min(spans, key=lambda s: s["size"]); print(f"   smallest text {s['size']:.1f} pt: {s['text'].strip()[:30]!r}; fonts: {', '.join(sorted({s['font'].split('+')[-1] for s in spans}))}")
            fallback = sorted({f for s in spans if (f := s["font"].split("+")[-1]).startswith(("DejaVu", "Liberation"))})
            if fallback: print(f"   fallback font {', '.join(fallback)}: nobody chose it. Use the project's font, or figkit's style() for a plot")
        else: print("   no live text: outlined or raster, measure by eye")
        clipped = []
        P = page.rect; D = list(visible(page, clipped))
        if clipped:
            print(f"   clipped rectangle inside plot, {len(clipped)} (check bar ends and axis limits): "
                  + "; ".join(f"({r.x0:.1f}, {r.y0:.1f}) to ({r.x1:.1f}, {r.y1:.1f}) pt" for r in clipped[:6]))
        cut = [f"text {s['text'].strip()[:20]!r}" for s in spans if past(fitz.Rect(s["bbox"]), P, .3, s["size"] * .25)]
        cut += [f"{d['type']} at ({(d['rect'].x0 + d['rect'].x1) / 2:.0f}, {(d['rect'].y0 + d['rect'].y1) / 2:.0f}) pt" for d in D if past(d["rect"], P, (d.get("width") or 0) / -2 + .3) and not (d["rect"].width > .98 * P.width and d["rect"].height > .98 * P.height)]
        if cut: print(f"   cut by the page edge, {len(cut)}: " + "; ".join(cut[:6]))
        thin = [d["rect"] for d in D if d["type"] == "f" and len(d["items"]) < 6 and min(d["rect"].width, d["rect"].height) < .1 and max(d["rect"].width, d["rect"].height) > 2]
        if thin: print(f"   filled but too thin to see, {len(thin)}, such as a bar of a zero: " + "; ".join(f"({r.x0:.0f}, {r.y0:.0f}) pt" for r in thin[:6]))
        cols = set(plot_colours(D))
        near = {}  # one line per pair of hues: the two shades closest in lightness
        for a, b in itertools.combinations(sorted(cols), 2):
            (ha, *_), (hb, *_) = colorsys.rgb_to_hsv(*a), colorsys.rgb_to_hsv(*b); h = abs(ha - hb); d = abs(lab_l(a) - lab_l(b))
            if min(h, 1 - h) > .07 and d < 10:
                k = tuple(sorted((round(ha * 6) % 6, round(hb * 6) % 6))); near[k] = min(near.get(k, (99,)), (d, a, b))
        for d, a, b in near.values():
            print("   same grey: " + " / ".join("#%02X%02X%02X" % tuple(round(255 * v) for v in c) for c in (a, b)) + f" (dL* {d:.1f}): each also needs a marker, dash, position or label")
        glance(page, out / f"{pdf.stem}_glance.png")
        page.get_pixmap(dpi=200, colorspace=fitz.csGRAY).save(out / f"{pdf.stem}_grey.png")
        full, bare = renders(pdf)
        ink = np.abs(full - bare).max(2) > 40
        lost = [w[4] for w in page.get_text("words") if not ink[max(0, int(w[1] * 300 / 72)):int(w[3] * 300 / 72) + 1, max(0, int(w[0] * 300 / 72)):int(w[2] * 300 / 72) + 1].any()]
        if lost: print(f"   words that cannot be seen, covered or in the colour of their ground, {len(lost)}: " + ", ".join(map(repr, lost[:6])))
        if COLLIDE.exists():
            r = subprocess.run([sys.executable, str(COLLIDE), str(pdf), "--json"], capture_output=True, text=True, timeout=60)
            if not r.stdout.startswith("{"):
                raise SystemExit(f"collision audit failed for {pdf} (exit {r.returncode}): {r.stderr.strip()[-200:]}")
            F = json.loads(r.stdout)["findings"]
            keep = []
            for f in F:
                if f["page"] == 1:
                    if f["kind"] == "text-text" and separate_rows(ink, f["text_bbox"], f["other_bbox"]):
                        continue
                    if f["kind"] in ("text-stroke", "text-fill-edge") and not behind(full, bare, f["text_bbox"]):
                        continue
                keep.append(f)
            for f in keep: print(f"   [{f['severity']}] {f['kind']}: {f['message']}: {f['text'].strip()[:40]!r}" + (f" and {f['other_text'].strip()[:40]!r}" if f["other_text"] else ""))
            n = [sum(f["severity"] == v for f in keep) for v in ("FAIL", "WARN")]; print(f"   collisions: {n[0]} fail, {n[1]} warn" + (f"; {len(F) - len(keep)} ruled out at 300 dpi" if len(F) > len(keep) else ""))
        else: print("   collisions not checked: nature-figure is not installed")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
