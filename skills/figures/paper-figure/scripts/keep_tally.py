"""Tally three readers per figure. Exit 2 if incomplete, 1 for a loss on the first figure."""

import re
import sys
from pathlib import Path

run, checklist, *figures = sys.argv[1:]
items = [line for line in Path(checklist).read_text().splitlines() if line.strip()]
if not items or not figures:
    print("INCOMPLETE: need a nonempty checklist and at least one figure", file=sys.stderr)
    sys.exit(2)


def votes(n):
    path = Path(run) / str(n) / "reply.md"
    try:
        text = path.read_text()
    except FileNotFoundError:
        return {}
    rows = re.findall(
        r"^[^\w\n]*(\d+)[^\w\n]*\|[^\w\n]*(YES|NO)\b[ \t*]*(?:\||$)", text, re.M
    )
    result = {int(i): answer for i, answer in rows}
    if len(result) != len(rows) or any(i < 1 or i > len(items) for i in result):
        print(f"INCOMPLETE: duplicate or unknown item in reader {n}", file=sys.stderr)
        return {}
    return result


groups = [[votes(3 * i + k) for k in (1, 2, 3)] for i in range(len(figures))]
print("YES of the answers given:", *figures)
status = 0
for i, item in enumerate(items, 1):
    cells = []
    for j, group in enumerate(groups):
        answers = [reader[i] for reader in group if i in reader]
        label = ""
        if len(answers) != 3:
            label = "INCOMPLETE"
            status = 2
        elif answers.count("NO") >= 2:
            label = "LOST"
            if j == 0:
                status = max(status, 1)
        cells.append(f"{answers.count('YES')}/{len(answers)} {label:<10}")
    print(f"{i:2}", *cells, item[:110])
sys.exit(status)
