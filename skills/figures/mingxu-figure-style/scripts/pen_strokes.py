"""Redraw the lines of one PowerPoint slide as hand-drawn pen strokes. Every shape stays an editable freeform; text,
colours, line widths and layout do not change. Connectors become freeforms, so they no longer follow the shapes they join.
usage: python3 pen_strokes.py in.pptx out.pptx [--slide 1] [--width 6.75] [--amp 1] [--seed 7]
  --width  printed width of the slide in inches: keeps the wobble the same on paper for any canvas size
  --amp    strength of the wobble (0.5 calm, 1 default, 1.5 rough)
Presets other than lines, elbow connectors, rectangles, rounded rectangles, ellipses and freeforms are listed and left alone."""
import argparse, math, random
from collections import Counter
from lxml import etree
from pptx import Presentation

A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
PT = 12700
FILLS = [A + t for t in ("noFill", "solidFill", "gradFill", "blipFill", "pattFill", "grpFill")]
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("src"); ap.add_argument("dst")
for name, kind, default in (("--slide", int, 1), ("--width", float, None), ("--amp", float, 1.0), ("--seed", int, 7)):
    ap.add_argument(name, type=kind, default=default)
args = ap.parse_args()
rnd = random.Random(args.seed)


def drift(p, q, u, amp):
    """Points of a hand-drawn segment p-q with exact ends. u is slide points per printed point, amp is in printed points."""
    length = math.dist(p, q)
    if length < 1e-6:
        return [p, q]
    n, ux, uy = max(3, round(length / u / 11)), (q[0]-p[0])/length, (q[1]-p[1])/length
    a = u * args.amp * min(amp, .1 + .02*length/u)
    bow, sway, phase, out = rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(0, 2*math.pi), []
    for k in range(n + 1):
        t = k/n
        d = a*(.55*bow*math.sin(math.pi*t) + .35*sway*math.sin(2*math.pi*t) + (.28*math.sin(phase + 2.6*k) if 0 < k < n else 0))
        out.append((p[0] + ux*t*length - uy*d, p[1] + uy*t*length + ux*d))
    return out


def overshoot(pts, u, ends):
    """The same stroke with its two ends drawn a little past, or beside, the corners."""
    def beyond(end, inner):
        length = math.dist(end, inner) or 1
        ux, uy, a, d = (end[0]-inner[0])/length, (end[1]-inner[1])/length, u*args.amp*rnd.uniform(0, 1.6*ends), u*args.amp*rnd.uniform(-ends, ends)
        return end[0] + ux*a - uy*d, end[1] + uy*a + ux*d
    return [beyond(pts[0], pts[1])] + pts[1:-1] + [beyond(pts[-1], pts[-2])]


def chain(points, u, amp):
    out = [points[0]]
    for p, q in zip(points, points[1:]):
        out += drift(p, q, u, amp)[1:]
    return out


def arc(cx, cy, rx, ry, start, stop, n):
    return [(cx + rx*math.cos(math.radians(start + (stop-start)*k/n)), cy + ry*math.sin(math.radians(start + (stop-start)*k/n))) for k in range(n + 1)]


def adjust(prst, default):
    gd = prst.find(f"{A}avLst/{A}gd")
    return (int(gd.get("fmla").split()[1]) if gd is not None else default) / 1e5


def geometry(pr, w, h, u):
    """(strokes, sides of the fill) in points from the shape's corner, or None for a geometry this script does not know."""
    prst, cust = pr.find(A + "prstGeom"), pr.find(A + "custGeom")
    kind = prst.get("prst") if prst is not None else "freeform"
    if kind in ("line", "straightConnector1"):
        return [drift((0, 0), (w, h), u, .75)], None
    if kind in ("bentConnector2", "bentConnector3"):
        x = w if kind == "bentConnector2" else w*adjust(prst, 50000)
        return [chain([(0, 0), (x, 0), (x, h), (w, h)][:3 if kind == "bentConnector2" else 4], u, .75)], None
    if kind == "rect":
        c, k = [(0, 0), (w, 0), (w, h), (0, h)], min(1, min(w, h)/u/25)  # small cells stay calm
        sides = [drift(c[i], c[(i+1) % 4], u, .67*k) for i in range(4)]
        return [overshoot(s, u, .29*k) for s in sides], sides
    if kind == "roundRect":
        r = min(w, h)*min(.5, adjust(prst, 16667))
        arcs = [arc(cx, cy, r, r, a, a + 90, 4) for cx, cy, a in ((r, r, 180), (w-r, r, 270), (w-r, h-r, 0), (r, h-r, 90))]
        ring = sum((arcs[i][:-1] + drift(arcs[i][-1], arcs[(i+1) % 4][0], u, .6)[:-1] for i in range(4)), [])
        return [ring + ring[:1]], [ring + ring[:1]]
    if kind == "ellipse":
        turn, s = rnd.uniform(200, 250), 1 + u*args.amp*rnd.uniform(-.3, .3)/max(w, h, 1)
        ring = arc(w/2, h/2, w/2, h/2, turn, turn + 360, 16)
        return [ring[:-1] + [(w/2 + (ring[-1][0]-w/2)*s, h/2 + (ring[-1][1]-h/2)*s)]], [ring]
    if cust is None or cust.find(f".//{A}arcTo") is not None or cust.find(f".//{A}quadBezTo") is not None:
        return None
    strokes, fill = [], None
    for path in cust.iter(A + "path"):
        sx, sy = (size/float(path.get(k)) if float(path.get(k) or 0) else 1/PT for size, k in ((w, "w"), (h, "h")))
        at = lambda e: [(float(p.get("x"))*sx, float(p.get("y"))*sy) for p in e.iter(A + "pt")]
        line = []
        for step in path:
            tag, pts = step.tag[len(A):], at(step)
            if tag == "moveTo":
                if len(line) > 1: strokes.append(line)
                line = pts
            elif tag == "lnTo":
                line = line + drift(line[-1], pts[0], u, .75)[1:]
            elif tag == "cubicBezTo":
                a, (b, c, d) = line[-1], pts
                n = max(4, round(math.dist(a, d)/u/11))
                line = line + [tuple((1-t)**3*a[i] + 3*(1-t)**2*t*b[i] + 3*(1-t)*t*t*c[i] + t**3*d[i] for i in (0, 1)) for t in (k/n for k in range(1, n + 1))]
            elif tag == "close" and math.dist(line[0], line[-1]) > 1e-6:
                line = line + drift(line[-1], line[0], u, .75)[1:]
        if len(line) > 1: strokes.append(line)
        if path.find(A + "close") is not None: fill = [strokes[-1]]
    return strokes, fill


def smooth(path, pts, x0, y0):  # Catmull-Rom through the points, written as cubic Beziers
    put = lambda parent, x, y: etree.SubElement(parent, A + "pt", x=str(round((x-x0)*PT)), y=str(round((y-y0)*PT)))
    if not len(path): put(etree.SubElement(path, A + "moveTo"), *pts[0])
    for k in range(len(pts) - 1):
        a, b, c, d = pts[max(k-1, 0)], pts[k], pts[k+1], pts[min(k+2, len(pts)-1)]
        e = etree.SubElement(path, A + "cubicBezTo")
        put(e, b[0]+(c[0]-a[0])/6, b[1]+(c[1]-a[1])/6); put(e, c[0]-(d[0]-b[0])/6, c[1]-(d[1]-b[1])/6); put(e, *c)


def painted(sp, holder, ref):
    """Whether an explicit fill or the shape's theme style paints this line or body."""
    own = next((e for e in holder if e.tag in FILLS), None) if holder is not None else None
    if own is not None:
        return own.tag != A + "noFill"
    style = sp.find(f"{P}style/{A}{ref}")
    return style is not None and style.get("idx") != "0"


def redraw(sp, unit):
    pr = sp.find(P + "spPr"); xf = pr.find(A + "xfrm") if pr is not None else None
    if xf is None:
        return "placeholder"
    prst, ln = pr.find(A + "prstGeom"), pr.find(A + "ln")
    kind = prst.get("prst") if prst is not None else "freeform"
    lined, filled = painted(sp, ln, "lnRef"), painted(sp, pr, "fillRef")
    head = kind == "freeform" and filled and len(list(pr.iter(A + "lnTo"))) in (2, 3) and pr.find(f".//{A}cubicBezTo") is None
    if not lined and not head:
        return None  # a pure fill or a text box
    off, ext = xf.find(A + "off"), xf.find(A + "ext")
    x, y, w, h = (int(e.get(k))/PT for e, k in ((off, "x"), (off, "y"), (ext, "cx"), (ext, "cy")))
    found = geometry(pr, w, h, unit)
    if found is None:
        return kind + " (left alone)"
    strokes, fill = found
    fill = fill if filled else None
    fx, fy = (xf.get(k) in ("1", "true") for k in ("flipH", "flipV"))
    flip = lambda pts: [(w-a if fx else a, h-b if fy else b) for a, b in pts]
    strokes, fill = [flip(s) for s in strokes] if lined else [], [flip(s) for s in fill or []]
    pts = [p for s in strokes + fill for p in s]
    x0, y0 = min(p[0] for p in pts), min(p[1] for p in pts)
    bw, bh = max(p[0] for p in pts) - x0, max(p[1] for p in pts) - y0
    rot = math.radians(int(xf.get("rot") or 0)/60000)  # the box grows a little, so its rotated centre has to move with it
    dx, dy = x0 + bw/2 - w/2, y0 + bh/2 - h/2
    cx, cy = x + w/2 + dx*math.cos(rot) - dy*math.sin(rot), y + h/2 + dx*math.sin(rot) + dy*math.cos(rot)
    for k in ("flipH", "flipV"): xf.attrib.pop(k, None)
    size = [str(max(1, round(v*PT))) for v in (bw, bh)]
    off.set("x", str(round((cx-bw/2)*PT))); off.set("y", str(round((cy-bh/2)*PT))); ext.set("cx", size[0]); ext.set("cy", size[1])
    geom = etree.Element(A + "custGeom")
    for t in ("avLst", "gdLst", "ahLst", "cxnLst"): etree.SubElement(geom, A + t)
    # Text keeps the inner box of the preset, so its line breaks do not move.
    inset = {"rect": 0, "ellipse": None, "roundRect": .29289*min(w, h)*min(.5, adjust(prst, 16667)) if prst is not None else 0}.get(kind, 0)
    ix, iy = (.14645*w, .14645*h) if inset is None else (inset, inset)
    if kind in ("rect", "ellipse", "roundRect"):
        for name, side, v, full in (("il", "w", ix-x0, bw), ("it", "h", iy-y0, bh), ("ir", "w", w-ix-x0, bw), ("ib", "h", h-iy-y0, bh)):
            etree.SubElement(geom.find(A + "gdLst"), A + "gd", name=name, fmla=f"*/ {side} {round(1e5*v/full)} 100000")
        etree.SubElement(geom, A + "rect", l="il", t="it", r="ir", b="ib")
    else:
        etree.SubElement(geom, A + "rect", l="l", t="t", r="r", b="b")
    paths = etree.SubElement(geom, A + "pathLst")
    if fill:
        path = etree.SubElement(paths, A + "path", w=size[0], h=size[1], stroke="0")
        for s in fill: smooth(path, s, x0, y0)
        etree.SubElement(path, A + "close")
    for s in strokes: smooth(etree.SubElement(paths, A + "path", w=size[0], h=size[1], fill="none"), s, x0, y0)
    pr.replace(prst if prst is not None else pr.find(A + "custGeom"), geom)
    if lined and ln is not None:
        ln.set("cap", "rnd")
        for t in ("round", "bevel", "miter"):
            for e in ln.findall(A + t): ln.remove(e)
        ln.insert(sum(e.tag in FILLS + [A + "prstDash", A + "custDash"] for e in ln), etree.Element(A + "round"))
    if sp.tag == P + "cxnSp":  # a connector may only hold a preset, so it becomes a plain shape
        sp.tag = P + "sp"; nv = sp.find(P + "nvCxnSpPr"); nv.tag = P + "nvSpPr"; c = nv.find(P + "cNvCxnSpPr")
        nv.replace(c, etree.Element(P + "cNvSpPr"))
    return kind


def walk(tree, unit, seen):
    for e in list(tree):
        if e.tag == P + "grpSp":
            xf = e.find(f"{P}grpSpPr/{A}xfrm"); scale = 1
            if xf is not None and int(xf.find(A + "chExt").get("cx")): scale = int(xf.find(A + "ext").get("cx"))/int(xf.find(A + "chExt").get("cx"))
            walk(e, unit/(scale or 1), seen)
        elif e.tag in (P + "sp", P + "cxnSp"):
            done = redraw(e, unit)
            if done: seen[done] += 1


deck = Presentation(args.src); seen = Counter()
walk(deck.slides[args.slide - 1].shapes._spTree, deck.slide_width/PT/(72*args.width) if args.width else 1, seen)
deck.save(args.dst)
print(f"slide {args.slide}: " + ", ".join(f"{n} {k}" for k, n in seen.most_common()))
