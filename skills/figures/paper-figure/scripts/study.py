"""Find local exemplars by the reading task. See references/study.md.

The gallery and optional reading.tsv stay private. The task tags describe the
reader's job. A match is a starting point for inspection, never a quality score.
"""
import argparse
from collections import Counter
import csv
import json
import math
from pathlib import Path
import re
import sys

from PIL import Image, ImageDraw
from exemplars import ROOT, FONT, approved, fit, rows

TASKS = ("trace", "transform", "update", "repeat", "choose", "structure",
         "detail", "example", "compare", "trend", "gap", "threshold",
         "tradeoff", "share", "spread", "lookup")


def catalogue():
    index = ROOT / "index.tsv"
    if not index.exists():
        raise SystemExit(f"No private gallery at {index}. Use references/exemplars.md or set FIGURE_GALLERY.")
    cards = {}
    source = ROOT / "reading.tsv"
    if source.exists():
        with source.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter="\t")
            if reader.fieldnames != ["image", "tasks", "read", "transfer", "limit"]:
                raise SystemExit(f"Invalid reading.tsv header in {source}")
            for row in reader:
                key = row["image"]
                if not key or key in cards or None in row or None in row.values():
                    raise SystemExit(f"Duplicate or malformed reading at line {reader.line_num}: {key}")
                tasks = row["tasks"].split()
                if not tasks or len(set(tasks)) != len(tasks) or set(tasks) - set(TASKS):
                    raise SystemExit(f"Invalid tasks for {key}: {tasks}")
                fields = [row[k].strip() for k in ("read", "transfer", "limit")]
                if any(fields) and not all(fields):
                    raise SystemExit(f"Incomplete reading for {key}")
                cards[key] = row
    result = []
    seen = set()
    for row in rows():
        if not all(row.get(k) for k in ("kind", "file", "paper", "link")):
            raise SystemExit(f"Missing gallery identifiers in {index}: {row.get('file')}")
        rel = Path(row["kind"]) / row["file"]
        key = rel.as_posix()
        if rel.is_absolute() or ".." in rel.parts or key in seen:
            raise SystemExit(f"Invalid or duplicate gallery path: {key}")
        seen.add(key)
        note = cards.pop(key, {})
        try:
            width = float(row["inches"]) if row.get("inches") else None
            if width is not None and (width <= 0 or not math.isfinite(width)):
                raise ValueError
        except ValueError:
            raise SystemExit(f"Invalid printed width for {key}") from None
        result.append({**row, **note, "path": str(ROOT / rel), "image": key,
                       "approved": approved(row["source"]),
                       "tasks": note.get("tasks", "").split(), "width": width})
    if cards:
        raise SystemExit("Orphaned reading(s): " + ", ".join(sorted(cards)))
    return result


def select(records, args):
    terms = set(re.findall(r"[\w]+", args.query.casefold()))
    ranked = []
    for r in records:
        if args.kind and args.kind not in (r["kind"], r["kind"].split("/")[0]):
            continue
        if args.approved and not r["approved"]:
            continue
        if not set(args.task) <= set(r["tasks"]):
            continue
        words = " ".join(r.get(k, "") for k in ("paper", "borrow", "read", "transfer"))
        hits = terms.intersection(re.findall(r"[\w]+", words.casefold()))
        if terms and not hits:
            continue
        width = r["width"]
        distance = abs(width - args.width) if args.width and width else math.inf
        # Prefer the requested operation, then a comparable footprint and documented choices.
        primary = bool(args.task and r["tasks"][0] == args.task[0])
        score = (len(hits), primary, distance <= .5, bool(args.width and width),
                 r["approved"], bool(r.get("read")), -distance)
        ranked.append((score, r))
    result = []
    links = set()
    for _, r in sorted(ranked, key=lambda item: item[0], reverse=True):
        if r["link"] in links:
            continue
        if not Path(r["path"]).is_file():
            print(f"Missing image: {r['image']}", file=sys.stderr)
            continue
        links.add(r["link"])
        result.append(r)
        if len(result) == args.limit:
            break
    return result


def board(records, path):
    """Overview only. Keep it outside projects. Numbers refer to the text results."""
    cols = min(3, len(records))
    image = Image.new("RGB", (cols * 560, 390 * math.ceil(len(records) / cols)), "white")
    pen = ImageDraw.Draw(image)
    for i, r in enumerate(records):
        im = fit(r["path"], 530, 335)
        x, y = i % cols * 560, i // cols * 390
        pen.text((x + 12, y + 4), str(i + 1), font=FONT, fill="#344358")
        image.paste(im, (x + (560 - im.width)//2, y + 33 + (335 - im.height)//2))
    image.save(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", choices=TASKS, action="append", default=[], help="repeat to require both")
    parser.add_argument("--kind", help="exact gallery kind or family, e.g. method or plot/line")
    parser.add_argument("--query", default="", help="match at least one word in title or design notes")
    parser.add_argument("--approved", action="store_true", help="explicitly marked by the user")
    parser.add_argument("--width", type=float, help="prefer examples near this printed width in inches")
    parser.add_argument("--limit", type=int, default=4)
    parser.add_argument("--board", metavar="PRIVATE.png", help="numbered thumbnails, not print scale")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--stats", action="store_true", help="check the whole private index and its reading cards")
    args = parser.parse_args()
    if not 1 <= args.limit <= 24 or args.width is not None and not 0 < args.width < math.inf:
        parser.error("Supply a positive finite width and a limit between 1 and 24.")
    records = catalogue()
    if args.stats:
        missing = [r["image"] for r in records if not Path(r["path"]).is_file()]
        print(json.dumps(dict(images=len(records), approved=sum(r["approved"] for r in records),
                              reviewed=sum(bool(r.get("read")) for r in records),
                              tagged=sum(bool(r["tasks"]) for r in records),
                              widths=sum(bool(r["width"]) for r in records),
                              kinds=Counter(r["kind"] for r in records),
                              tasks=Counter(t for r in records for t in r["tasks"]), missing=missing), indent=2))
        return 1 if missing else 0
    if args.task and not any(r["tasks"] for r in records):
        parser.error("No task tags. Retry with --kind or --query alone and inspect the crops.")
    chosen = select(records, args)
    if not chosen:
        parser.error("No matching image. Drop a filter or use the linked examples. Do not infer a visual match.")
    if args.board:
        board(chosen, args.board)
    if args.json:
        print(json.dumps(chosen, ensure_ascii=False, indent=2))
        return 0
    for i, r in enumerate(chosen, 1):
        status = "user-approved" if r["approved"] else "reference"
        width = f"{r['width']:g} in" if r["width"] else "width unknown"
        print(f"{i}. {r['paper']} [{status}, {width}] {' '.join(r['tasks'])}\n   {r['path']}\n   {r['link']}")
        for k in ("borrow", "read", "transfer", "limit", "ground"):
            if r.get(k):
                print(f"   {k}: {r[k]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
