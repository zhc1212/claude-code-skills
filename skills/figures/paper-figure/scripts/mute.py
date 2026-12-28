"""Remove every word and symbol from a figure PDF and save the drawing as a PNG.   mute.py IN.pdf OUT.png [x0,y0,x1,y1 [words]]   (the box is a part of the page, 0 to 1 from the top left; "words" keeps the words and only cuts)"""
import sys, fitz
page = fitz.open(sys.argv[1])[0]
keep = len(sys.argv) > 4
if not keep:
    for w in page.get_text("words"): page.add_redact_annot(fitz.Rect(w[:4]), fill=False)
    page.apply_redactions(images=0, graphics=0)
if not keep and (left := page.get_text().split()): print("text left:", left[:8], file=sys.stderr)
r, b = page.rect, [float(v) for v in sys.argv[3].split(",")] if len(sys.argv) > 3 else [0, 0, 1, 1]
page.get_pixmap(dpi=300, clip=fitz.Rect(r.x0 + b[0] * r.width, r.y0 + b[1] * r.height, r.x0 + b[2] * r.width, r.y0 + b[3] * r.height)).save(sys.argv[2])
