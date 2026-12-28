"""Private gallery of good published figures, one folder per kind: method/<relation>, concept, plot/<type>, table.
usage: python3 exemplars.py sheets                                      rebuild the contact sheets and references/exemplars.md
       python3 exemplars.py add IMAGE KIND "PAPER" LINK "SOURCE" "BORROW" "GROUND" [INCHES]    file one figure (source: venue, award or author;
                                                                        GROUND: page colour and what stands on a tint, by eye, with the hex
                                                                        values of `ground`; INCHES: its printed width, as dissect.py prints it)
       python3 exemplars.py ground FIG [...]                            share of white and the pale colours, ours or a reference; it cannot tell
                                                                        a ground from a pale object, so look at the figure as well
       python3 exemplars.py beside OUT.png FIG.pdf IMAGE [...]          all at one print scale. An indexed image with inches and a *_print.png of dissect.py
                                                                        know their printed width; for any other write IMAGE@3.5 (inches)
       python3 exemplars.py lineup OUT_DIR FIG IMAGE [IMAGE ...]        the same figures shuffled as 1.png, 2.png, ... for a blind ranking
       python3 exemplars.py pair OUT_DIR A.pdf B.pdf                 proof at common print scale, both orders, key on stdout
       python3 study.py --task trace --kind method                    search index.tsv and optional private reading.tsv
index.tsv is the one source: references/exemplars.md, the list of papers with links, is written from it.
Gallery: $FIGURE_GALLERY, else ~/.claude/reference/figure-exemplars/gallery, then the installed skills directory's sibling reference/ tree.
The images are other people's figures: they stay in the gallery and never enter a skill folder or a repository."""
import csv, math, os, random, re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def gallery_root():
    if os.environ.get("FIGURE_GALLERY"):
        return Path(os.environ["FIGURE_GALLERY"]).expanduser()
    # Claude, Codex and Gemini can share one skill tree with different HOME values.
    relative = Path("reference/figure-exemplars/gallery")
    home = Path.home() / ".claude" / relative
    installed = Path(__file__).resolve().parents[3] / relative
    if not (home / "index.tsv").is_file() and (installed / "index.tsv").is_file():
        return installed
    return home


ROOT = gallery_root()
LIST = Path(__file__).resolve().parent.parent / "references" / "exemplars.md"
COLS = ["kind", "file", "paper", "link", "source", "borrow", "inches", "ground"]
FONT = ImageFont.load_default(size=22)


def approved(source):
    return any(re.fullmatch(r"approved by the user(?:, \d{4}-\d\d-\d\d)?", part.strip(), re.I)
               for part in source.split(";"))


def rows():
    with open(ROOT / "index.tsv", newline="", encoding="utf-8") as f:
        records = list(csv.DictReader(f, delimiter="\t"))
    for i, row in enumerate(records, 2):
        if not row.get("kind") or not row.get("file") or "source" not in row or None in row or None in row.values():
            sys.exit(f"Invalid gallery index row {i} in {ROOT / 'index.tsv'}")
    kinds = list(dict.fromkeys(r["kind"] for r in records))
    return sorted(records, key=lambda r: (kinds.index(r["kind"]), not approved(r["source"])))


def fit(path, w, h):
    im = Image.open(path).convert("RGB"); s = min(w / im.width, h / im.height)
    return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)


def links():
    groups = {}
    for r in rows(): groups.setdefault(r["kind"], []).append(f"- [{r['paper']}]({r['link']}) ({r['source']}): {r['borrow']}" + (f". Ground: {r['ground']}" if r.get("ground") else ""))
    head = f"""# Published figures to learn from, by kind

Read only the section of the brief's kind. Each line names the figure, where it comes from (venue, award, or the
researcher whose paper it is) and what to borrow; open the paper at that figure when the private gallery is absent.
Written by `scripts/exemplars.py` from the gallery's `index.tsv`: change it there. {sum(map(len, groups.values()))} figures.
"""
    LIST.write_text(head + "".join(f"\n## {k}\n\n" + "\n".join(v) + "\n" for k, v in groups.items()))


def sheets(only=None):
    (ROOT / "sheets").mkdir(exist_ok=True); groups = {}
    for r in rows(): groups.setdefault(r["kind"], []).append(r["file"])
    for kind, files in groups.items():
        if only and kind != only: continue
        stem = kind.replace("/", "-")
        for old in (ROOT / "sheets").glob(f"{stem}_[0-9]*.png"): old.unlink()
        names = []
        for k in range(0, len(files), 12):
            part = files[k:k + 12]; s = Image.new("RGB", (3 * 640, -(-len(part) // 3) * 440), "white"); d = ImageDraw.Draw(s)
            for n, f in enumerate(part):
                x, y = n % 3 * 640, n // 3 * 440; s.paste(fit(ROOT / kind / f, 624, 400), (x + 8, y + 32)); d.text((x + 8, y + 4), Path(f).stem, fill="#B00000", font=FONT)
            names.append(f"{stem}_{k // 12 + 1}.png"); s.save(ROOT / "sheets" / names[-1])
        print(f"{kind}: {len(files)} figures, sheets/{', sheets/'.join(names)}")
    links()


def add(image, kind, paper, link, source, borrow, ground, inches=""):
    known = {r["kind"] for r in rows()} if (ROOT / "index.tsv").exists() else {kind}
    if kind not in known: sys.exit(f"unknown kind {kind!r}; use one of {sorted(known)}")
    (ROOT / kind).mkdir(parents=True, exist_ok=True); name = re.sub(r"[^A-Za-z0-9._-]+", "-", Path(image).stem) + ".png"
    if (ROOT / kind / name).exists(): sys.exit(f"{kind}/{name} is already in the gallery")
    im = Image.open(image).convert("RGB"); im.thumbnail((1800, 1800)); im.save(ROOT / kind / name)
    new = not (ROOT / "index.tsv").exists()
    with open(ROOT / "index.tsv", "a", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        if new: w.writerow(COLS)
        w.writerow([kind, name, paper, link, source, borrow, inches, ground])
    sheets(kind)


def load(path):
    if not str(path).endswith(".pdf"): return Image.open(path).convert("RGB")
    import fitz
    q = fitz.open(path)[0].get_pixmap(dpi=300); return Image.frombytes("RGB", (q.width, q.height), q.samples)


def equal(paths, w=1500):
    return [i.resize((w, int(i.height * w / i.width)), Image.LANCZOS) for i in map(load, paths)]


def printed(p):
    """Use only an actual gallery match, including the category. A filename alone is ambiguous."""
    path = Path(p).resolve()
    if (ROOT / "index.tsv").exists():
        for r in rows():
            if r.get("inches") and path in ((ROOT / r["kind"] / r["file"]).resolve(),
                                            (ROOT / r["file"]).resolve()):
                return float(r["inches"])
    if p.endswith("_print.png"):
        with Image.open(p) as im:
            return im.width / 300
    sys.exit(f"{path.name}: unknown printed width. Supply IMAGE@INCHES or use lineup for composition only.")


def at_print_size(spec):
    path, sep, inches = str(spec).rpartition("@")
    if not sep or Path(str(spec)).is_file():
        path, inches = str(spec), ""
    if not inches and path.endswith(".pdf"):
        return load(path)
    try:
        width = float(inches) if inches else printed(path)
    except ValueError:
        sys.exit(f"Invalid print width for {path}")
    if not math.isfinite(width) or width < 1 / 300:
        sys.exit(f"Invalid print width for {path}")
    im = load(path)
    return im.resize((round(width * 300), max(1, round(im.height * width * 300 / im.width))), Image.LANCZOS)


def pair(out, first, second):
    """Only the anonymous images go to readers. Equal canvases prevent per-image auto-fit."""
    out = Path(out)
    images = [at_print_size(first), at_print_size(second)]
    w, h = max(im.width for im in images), max(im.height for im in images)
    order = random.sample([1, 2], 2)
    for n in (1, 2):
        dest = out / str(n)
        dest.mkdir(parents=True, exist_ok=False)
        for pos, source in enumerate(order, 1):
            im = images[source - 1]
            canvas = Image.new("RGB", (w, h), "white")
            canvas.paste(im, ((w - im.width) // 2, (h - im.height) // 2))
            canvas.save(dest / f"{pos}.png")
        print(*order)
        order.reverse()


def beside(out, *paths):
    ims = [at_print_size(p) for p in paths]
    cols = [[], []]  # ours at the left, the references at the right when there are more than two pictures
    for k, i in enumerate(ims): cols[0 if len(ims) < 3 or k < sum(str(p).endswith(".pdf") for p in paths) else 1].append(i)
    cols = [c for c in cols if c]; W = [max(i.width for i in c) for c in cols]; s = Image.new("RGB", (sum(W) + 60 * (len(cols) + 1), max(sum(i.height + 50 for i in c) for c in cols)), "white")
    draw = ImageDraw.Draw(s)
    order = iter(enumerate(paths, 1))
    for n, c in enumerate(cols):
        x, y = 60 * (n + 1) + sum(W[:n]), 25
        for im in c:
            k, path = next(order)
            draw.text((x - 48, y), str(k), fill="#414D61", font=FONT)
            print(f"{k} = {path}")
            s.paste(im, (x, y))
            y += im.height + 50
    s.save(out); print(out)


def ground(*paths):
    import numpy as np
    for p in paths:
        im = load(p); im.thumbnail((900, 900), Image.NEAREST); a = np.asarray(im).astype(int).reshape(-1, 3); white = a.min(1) >= 252; pale = (a.min(1) >= 190) & ~white; found = []
        while pale.sum() > .02 * len(a) and len(found) < 6:
            q, n = np.unique(a[pale] // 4, axis=0, return_counts=True); m = pale & (abs(a - q[n.argmax()] * 4 - 2).max(1) <= 4)
            if m.sum() < .02 * len(a): break
            found.append("#%02X%02X%02X %d%%" % (*np.median(a[m], axis=0).astype(int), round(100 * m.mean()))); pale &= ~m
        print(f"{Path(p).name}: white {white.mean():.0%}; pale {', '.join(found) or 'none'}")


def lineup(out, *paths):
    out = Path(out); out.mkdir(parents=True, exist_ok=True); order = random.sample(range(len(paths)), len(paths)); ims = equal(paths)
    for n, k in enumerate(order, 1): ims[k].save(out / f"{n}.png")
    print("key, keep it from the judge: " + "; ".join(f"{n} = {paths[k]}" for n, k in enumerate(order, 1)))


if __name__ == "__main__":
    {"sheets": sheets, "add": add, "beside": beside, "pair": pair, "ground": ground, "lineup": lineup}[sys.argv[1]](*sys.argv[2:])
