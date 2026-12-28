"""Method figures as native PowerPoint shapes, written in printed points: a text of 8 prints at 8 pt. `python3 pptkit.py OUT_DIR` draws every part.
Copy it beside the figure script.
    s = Slide(486, 244)                                 # new deck; Slide(486, 244, deck="figures.pptx", slide=2) redraws one slide, the others stay
    s.g("Gate"); s.cells(20, 20, 8, 10, [...]); s.g()   # shapes drawn under one name become one movable group
    s.text(60, 25, ["Soft gate ", M("g"), S("j")], 8)
    s.save("fig.pptx"); render("fig.pptx", "fig", 486, 244)         # fig.pdf and fig.png, LibreOffice (set SOFFICE when it is not on the path) and Ghostscript
"""
import functools, itertools, math, os, pathlib, shutil, subprocess, sys, tempfile
from lxml import etree
from PIL import ImageFont
from pptx import Presentation

EMU = 12700
NS = 'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
INK, GREY, WHITE = "1F2937", "6B7280", "FFFFFF"
MATH = "Times New Roman"
# runs of a line: words stay plain strings
def M(t, **k): return t, dict(font=MATH, i=1, **k)            # maths italic
def R(t, **k): return t, dict(font=MATH, **k)                 # maths upright: log, (, =
def S(t, **k): return t, dict(font=MATH, i=1, sub=1, **k)     # subscript
def U(t, **k): return t, dict(font=MATH, sup=1, **k)          # superscript


@functools.lru_cache(None)
def face(name, i, b):
    f = subprocess.run(["fc-match", "-f", "%{file}", f"{name}:{'italic' if i else 'roman'}:{'bold' if b else 'regular'}"], capture_output=True, text=True).stdout
    return ImageFont.truetype(f, 200)


def mix(a, b, u):
    """Colour between a (u = 0) and b (u = 1); mix("FFFFFF", c, .2) is a tint."""
    return "".join(f"{round(int(a[k:k+2], 16) * (1 - u) + int(b[k:k+2], 16) * u):02X}" for k in (0, 2, 4))


def fill(c, alpha=None):
    if not c: return "<a:noFill/>"
    return f'<a:solidFill><a:srgbClr val="{c}">' + (f'<a:alpha val="{int(alpha * 1000)}"/>' if alpha else "") + "</a:srgbClr></a:solidFill>"


class Slide:
    def __init__(s, w, h, deck=None, slide=1, scale=2.4, font="Arial"):
        s.pr = Presentation(deck) if deck else Presentation(); s.k = scale; s.font = font; s.mark = None; s.made = []; s.n = 10
        if deck: s.sl = s.pr.slides[slide - 1]; s.k = s.pr.slide_width / EMU / w
        else: s.pr.slide_width, s.pr.slide_height = round(w * scale * EMU), round(h * scale * EMU); s.sl = s.pr.slides.add_slide(s.pr.slide_layouts[6])
        s.t = s.sl.shapes._spTree
        for x in list(s.sl.shapes): x._element.getparent().remove(x._element)

    def e(s, v): return str(int(round(v * s.k * EMU)))
    def g(s, name=None): s.mark = name

    def save(s, out, title=""):
        """Neighbouring shapes of one name become a group; the drawing order stays."""
        for name, run in itertools.groupby(s.made, key=lambda q: q[0]):
            els = [q[1] for q in run]
            if not name or len(els) < 2: continue
            b = [[int(q.find(".//{*}off").get(k)) for k in "xy"] + [int(q.find(".//{*}ext").get(k)) for k in ("cx", "cy")] for q in els]
            x, y = min(q[0] for q in b), min(q[1] for q in b); cx, cy = max(q[0] + q[2] for q in b) - x, max(q[1] + q[3] for q in b) - y; s.n += 1
            grp = etree.fromstring(f'<p:grpSp {NS}><p:nvGrpSpPr><p:cNvPr id="{s.n}" name="{name}"/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/><a:chOff x="{x}" y="{y}"/><a:chExt cx="{cx}" cy="{cy}"/></a:xfrm></p:grpSpPr></p:grpSp>')
            els[0].addprevious(grp)
            for q in els: grp.append(q)
        s.made = []; c = s.pr.core_properties; c.author = c.last_modified_by = ""; c.title = title or c.title
        s.pr.save(out)

    def _line(s, c, w, dash):
        return f'<a:ln w="{s.e(w)}" cap="rnd">{fill(c)}' + (f'<a:prstDash val="{dash}"/>' if dash else "") + "<a:round/></a:ln>" if c else '<a:ln w="0"><a:noFill/></a:ln>'

    def _shape(s, name, x, y, w, h, geom, f, line, body="<a:bodyPr/><a:lstStyle/><a:p/>", box=False, alpha=None):
        s.n += 1; e = s.e
        s.t.append(etree.fromstring(f'<p:sp {NS}><p:nvSpPr><p:cNvPr id="{s.n}" name="{name}"/><p:cNvSpPr{" txBox=%s1%s" % (chr(34), chr(34)) if box else ""}/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="{e(x)}" y="{e(y)}"/><a:ext cx="{e(w)}" cy="{e(h)}"/></a:xfrm>{geom}{fill(f, alpha)}{line}</p:spPr><p:txBody>{body}</p:txBody></p:sp>'))
        s.made.append((s.mark, s.t[-1]))

    # ---- lines and shapes; f = fill, c = outline, w or lw = line width
    def path(s, name, segs, f=None, c=None, w=.7, dash=None, alpha=None):
        """segs: ("M", x, y) ("L", x, y) ("Q", x1, y1, x, y) ("Z",)"""
        xs = [v for q in segs for v in q[1::2]]; ys = [v for q in segs for v in q[2::2]]; e = s.e
        x0, y0, w0, h0 = min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys); o = ""
        for q in segs:
            pt = "".join(f'<a:pt x="{e(a - x0)}" y="{e(b - y0)}"/>' for a, b in zip(q[1::2], q[2::2]))
            o += {"M": f"<a:moveTo>{pt}</a:moveTo>", "L": f"<a:lnTo>{pt}</a:lnTo>", "Q": f"<a:quadBezTo>{pt}</a:quadBezTo>", "Z": "<a:close/>"}[q[0]]
        s._shape(name, x0, y0, w0, h0, f'<a:custGeom><a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="l" t="t" r="r" b="b"/><a:pathLst><a:path w="{e(w0)}" h="{e(h0)}">{o}</a:path></a:pathLst></a:custGeom>', f, s._line(c, w, dash), alpha=alpha)

    def poly(s, name, pts, f=None, c=None, w=.7, dash=None, close=True, alpha=None):
        s.path(name, [("M", *pts[0])] + [("L", *p) for p in pts[1:]] + ([("Z",)] if close else []), f, c, w, dash, alpha)

    def rect(s, name, x, y, w, h, f=None, c=None, lw=.7, r=0, dash=None, alpha=None):
        g = f'<a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val {int(r / min(w, h) * 100000)}"/></a:avLst></a:prstGeom>' if r else '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
        s._shape(name, x, y, w, h, g, f, s._line(c, lw, dash), alpha=alpha)

    def ell(s, name, x, y, w, h, f=None, c=None, lw=.7): s._shape(name, x, y, w, h, '<a:prstGeom prst="ellipse"><a:avLst/></a:prstGeom>', f, s._line(c, lw, None))

    def wire(s, name, pts, c=INK, w=1, dash=None, r=4, head=3.5):
        """Line with round corners and a head at its last point (head=0: none)."""
        pts = [tuple(map(float, p)) for p in pts]; (xa, ya), (xb, yb) = pts[-2:]; L = math.hypot(xb - xa, yb - ya); ux, uy = (xb - xa) / L, (yb - ya) / L
        if head: pts[-1] = (xb - ux * head * .8, yb - uy * head * .8)
        g = [("M", *pts[0])]
        for (x0, y0), (x1, y1), (x2, y2) in zip(pts, pts[1:], pts[2:]):
            a, b = math.hypot(x1 - x0, y1 - y0), math.hypot(x2 - x1, y2 - y1); q = min(r, a / 2, b / 2)
            g += [("L", x1 - (x1 - x0) / a * q, y1 - (y1 - y0) / a * q), ("Q", x1, y1, x1 + (x2 - x1) / b * q, y1 + (y2 - y1) / b * q)]
        s.path(name, g + [("L", *pts[-1])], None, c, w, dash)
        if head: H = head * .52; s.poly("Arrowhead", [(xb, yb), (xb - ux * head - uy * H, yb - uy * head + ux * H), (xb - ux * head + uy * H, yb - uy * head - ux * H)], f=c)

    def text(s, x, y, t, size=8, c=INK, a="c", b=0, font=None, lh=1.0):
        """Label with its middle line at y; a = l, c or r. t is a string (\\n breaks it) or a list of strings and runs M, R, S, U. Returns the width."""
        lines = [[(q, {})] for q in t.split("\n")] if isinstance(t, str) else [[(q, {}) if isinstance(q, str) else q for q in t]]; W = 0; ps = ""
        for line in lines:
            wd = 0; rs = ""
            for q, o in line:
                low = o.get("sub") or o.get("sup"); fo, i, bo, z = o.get("font", font or s.font), o.get("i", 0), o.get("b", b), o.get("size", size) * (1.18 if low else 1)
                wd += face(fo, i, bo).getlength(q) / 200 * z * (.66 if low else 1); q = q.replace("&", "&amp;").replace("<", "&lt;")
                rs += f'<a:r><a:rPr lang="en-US" sz="{int(z * s.k * 100)}" b="{int(bo)}" i="{int(i)}"' + (f' baseline="{-25000 if o.get("sub") else 30000}"' if low else "") + f'>{fill(o.get("c", c))}<a:latin typeface="{fo}"/><a:ea typeface="{fo}"/><a:cs typeface="{fo}"/></a:rPr><a:t xml:space="preserve">{q}</a:t></a:r>'
            W = max(W, wd); ps += f'<a:p><a:pPr algn="{dict(l="l", c="ctr", r="r")[a]}"><a:lnSpc><a:spcPct val="{int(lh * 100000)}"/></a:lnSpc></a:pPr>{rs}</a:p>'
        w, h = W * 1.04 + 4 / s.k, size * 1.32 * len(lines) * lh
        s._shape("Label", x - w / 2 if a == "c" else x if a == "l" else x - w, y - h / 2, w, h, '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>', None, "<a:ln><a:noFill/></a:ln>",
                 f'<a:bodyPr wrap="none" anchor="ctr" lIns="0" rIns="0" tIns="0" bIns="0"/><a:lstStyle/>{ps}', box=True)
        return W

    # ---- parts
    def panel(s, x, y, w, h, ground, dark, letter, title, size=10.4):
        """Tinted ground without a frame, a round badge and a title."""
        s.rect("Panel", x, y, w, h, f=ground, r=5.8); s.ell("Badge", x + 5, y + 4.2, 12, 12, f=dark)
        s.text(x + 11, y + 10.2, letter, size * .8, WHITE, b=1); s.text(x + 21, y + 10.2, title, size, dark, "l", b=1)

    def cells(s, x, y, cw, ch, cols, name="Cells"):
        """A row of cells: a gate, a mask, the kept components of a rank."""
        for i, c in enumerate(cols): s.rect(name, x + i * cw, y, cw, ch, f=c, c=INK, lw=.5)
        s.rect(name, x, y, cw * len(cols), ch, c=INK, lw=.8)

    def slab(s, x, y, w, h, n, cols, upright=True, side=None, depth=(3.8, -2.9), name="Matrix"):
        """A matrix as a thick plate of n columns (upright) or rows, in alternating colours."""
        dx, dy = depth
        s.poly(name, [(x, y), (x + dx, y + dy), (x + w + dx, y + dy), (x + w + dx, y + h + dy), (x + w, y + h), (x + w, y)], f=side or mix(cols[0], "000000", .12), c=INK, w=.55)
        for i in range(n): s.rect("Component", *((x + i * w / n, y, w / n, h) if upright else (x, y + i * h / n, w, h / n)), f=cols[i % len(cols)], c=INK, lw=.38)
        s.rect(name, x, y, w, h, c=INK, lw=.8)

    def diagonal(s, x, y, size, cols):
        """A diagonal matrix in brackets, one shade per entry."""
        q = size / len(cols)
        for i, c in enumerate(cols): s.rect("Diagonal entry", x + i * q, y + i * q, q, q, f=c, c=INK, lw=.5)
        for sg, xb in ((1, x - 4.6), (-1, x + size + 4.6)): s.poly("Bracket", [(xb + sg * 3.4, y - 2), (xb, y - 2), (xb, y + size + 2), (xb + sg * 3.4, y + size + 2)], c=INK, w=.8, close=False)

    def tank(s, x, floor, level, w=25, rim=0, water="B9D1F0", side="93B4DF", top="DCE8F8", depth=(4.2, -2.9), lid=False):
        """An open tank filled from its floor to the level; lid=True is a tank that ends at its level, a quantity at its cap."""
        dx, dy = depth; up = level if lid else rim
        if not lid: s.poly("Glass", [(x, rim), (x + dx, rim + dy), (x + w + dx, rim + dy), (x + w + dx, floor + dy), (x + w, floor), (x, floor)], f="F7FAFE")
        s.poly("Water side", [(x + w, level), (x + w + dx, level + dy), (x + w + dx, floor + dy), (x + w, floor)], f=side)
        s.poly("Water surface", [(x, level), (x + dx, level + dy), (x + w + dx, level + dy), (x + w, level)], f=top); s.rect("Water", x, level, w, floor - level, f=water)
        if not lid: s.poly("Rim", [(x, rim), (x + dx, rim + dy), (x + w + dx, rim + dy), (x + w, rim)], c=INK, w=.55)
        s.poly("Side edge", [(x + w, floor), (x + w + dx, floor + dy), (x + w + dx, up + dy)], c=INK, w=.55, close=False)
        s.poly("Tank", [(x, up), (x, floor), (x + w, floor), (x + w, up)], c=INK, w=.8, close=False)
        if lid: s.poly("Lid", [(x - 1.2, level - 2.9), (x + dx - 1.2, level - 2.9 + dy), (x + w + dx + 1.2, level - 2.9 + dy), (x + w + dx + 1.2, level + dy), (x + w + 1.2, level)], f="DDE1E8", c=INK, w=.55); s.rect("Lid front", x - 1.2, level - 2.9, w + 2.4, 2.9, f="9AA4B5", c=INK, lw=.55)

    def store(s, x, y, w, h, f="A9CDB7", top="DCEBE1", r=4.6):
        """A cylinder: what is kept on disk or in memory."""
        m = x + w / 2; s.path("Store", [("M", x, y), ("L", x, y + h), ("Q", x, y + h + r, m, y + h + r), ("Q", x + w, y + h + r, x + w, y + h), ("L", x + w, y), ("Z",)], f=f, c=INK, w=.8)
        s.ell("Store top", x, y - r, w, 2 * r, f=top, c=INK, lw=.8)

    def zoom(s, x0, x1, y, X0, X1, Y, f="C9DAF3"):
        """A pale cone from the lower edge of a small object to the upper edge of its opened view."""
        s.poly("Zoom", [(x0, y), (x1, y), (X1, Y), (X0, Y)], f=f, alpha=70)


def render(deck, stem, w, h, page=1, dpi=300):
    """One slide as a PDF of exactly w x h points and a PNG; returns the PDF's path."""
    office = os.environ.get("SOFFICE") or shutil.which("soffice") or shutil.which("libreoffice")
    if not office: raise SystemExit("LibreOffice not found: set SOFFICE to its soffice program")
    with tempfile.TemporaryDirectory() as t:
        subprocess.run([office, f"-env:UserInstallation=file://{t}/profile", "--headless", "--convert-to", "pdf", "--outdir", t, str(deck)], check=True, capture_output=True, timeout=120)
        subprocess.run(["gs", "-q", "-dNOPAUSE", "-dBATCH", "-sDEVICE=pdfwrite", "-dCompatibilityLevel=1.5", "-dEmbedAllFonts=true", f"-dFirstPage={page}", f"-dLastPage={page}", "-dFIXEDMEDIA", "-dPDFFitPage",
                        f"-dDEVICEWIDTHPOINTS={w}", f"-dDEVICEHEIGHTPOINTS={h}", f"-sOutputFile={stem}.pdf", f"{t}/{pathlib.Path(deck).stem}.pdf"], check=True, capture_output=True)
    subprocess.run(["pdftoppm", "-r", str(dpi), "-singlefile", "-png", f"{stem}.pdf", str(stem)], check=True)
    return f"{stem}.pdf"


def demo(out):
    blue = [mix(WHITE, "2F4A86", u) for u in (1, .95, .85, .6, .35, .15, 0)]; s = Slide(486, 140)
    s.g("Panel"); s.panel(1, 1, 484, 138, "F3F6FB", "2F4A86", "A", "Parts of pptkit"); s.g()
    for k, (fl, lid) in enumerate(((78, False), (70, True), (92, False))): s.g(f"Tank {k + 1}"); s.tank(14 + 34 * k, fl, 46 if lid else 42, rim=32, lid=lid)
    s.g(); s.poly("Level", [(8, 42), (118, 42)], c="2F4A86", w=.9, dash="dash", close=False); s.text(60, 106, "tank, lid=True", 7)
    s.g("Zoom"); s.zoom(82, 107, 94, 140, 210, 110); s.g("Cells"); s.cells(140, 110, 10, 11, blue); s.g(); s.text(175, 130, "zoom, cells", 7)
    s.g("V"); s.slab(140, 38, 44, 44, 7, ["E8B9B3", "F6E0DC"]); s.g("U"); s.slab(206, 38, 44, 44, 7, ["E8B9B3", "F6E0DC"], upright=False); s.g(); s.text(195, 92, "slab", 7)
    s.g("Diagonal"); s.diagonal(276, 36, 48, blue); s.g(); s.text(300, 98, "diagonal", 7)
    s.g("Store"); s.store(352, 40, 60, 36); s.g(); s.text(382, 60, "store", 8)
    s.wire("Turn", [(430, 40), (456, 40), (456, 84)], "8E2D30", 1); s.wire("Back", [(446, 84), (446, 56), (424, 56)], "5D7FBE", 1, dash="dash"); s.text(445, 96, "wire", 7)
    s.text(300, 122, ["Label ", M("g"), S("j"), R(" = σ("), M("r"), S("j"), R(")"), "  text with M, R, S, U"], 8)
    d = pathlib.Path(out); d.mkdir(parents=True, exist_ok=True); s.save(d / "pptkit.pptx", "Parts of pptkit"); print(render(d / "pptkit.pptx", d / "pptkit", 486, 140))


if __name__ == "__main__": demo(sys.argv[1] if len(sys.argv) > 1 else ".")
