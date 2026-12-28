"""Decode two readings in reversed orders. Agreement is diagnostic, never an acceptance decision."""
from pathlib import Path
import re
import sys


def decode(root):
    picks = []
    previous = None
    for n in ("1", "2"):
        folder = root / n
        order = (folder / "key.txt").read_text().split()
        reply = (folder / "reply.md").read_text().strip().splitlines()
        if sorted(order) != ["1", "2"] or (previous and order != previous[::-1]):
            raise ValueError("missing reversed order")
        previous = order
        if len(reply) < 2 or any(line.strip().startswith("PICK ") for line in reply[:-1]):
            raise ValueError(f"missing reasons or conflicting picks for reader {n}")
        match = re.fullmatch(r"PICK (1|2|TIE|UNCLEAR)", reply[-1].strip())
        if not match:
            raise ValueError(f"invalid final line for reader {n}")
        value = match[1]
        picks.append(order[int(value) - 1] if value.isdigit() else value)
    if "UNCLEAR" in picks:
        return "UNCLEAR"
    if picks[0] != picks[1]:
        return "DISAGREE (check order effects and each reader's evidence)"
    return "TIE" if picks[0] == "TIE" else f"both prefer input {picks[0]} (verify answers first)"


if __name__ == "__main__":
    try:
        print(decode(Path(sys.argv[1])))
    except (OSError, ValueError) as exc:
        print(f"INCOMPLETE: {exc}", file=sys.stderr)
        sys.exit(2)
