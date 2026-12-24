"""Words and share of each part of one LaTeX section, then the first and last sentence of each paragraph.
usage: python3 section_table.py MAIN.tex "Section title or \\label"   (without a title: lists the sections)
Floats, comments, displays, citations and references are left out of the counts; \\input files are followed."""
import os, re, sys


def load(path):
    text = re.sub(r"(?<!\\)%.*", "", open(path, encoding="utf-8", errors="replace").read())
    def sub(m):
        for p in (m[1], m[1] + ".tex"):
            p = os.path.join(os.path.dirname(path) or ".", p)
            if os.path.isfile(p):
                return load(p)
        print(f"not found: {m[0]}", file=sys.stderr)
        return ""
    return re.sub(r"\\(?:input|include)\{([^}]*)\}", sub, text)


def plain(t):
    t = re.sub(r"\\(?:cite\w*|ref|eqref|label|autoref|cref)\*?(?:\[[^\]]*\])*\{[^}]*\}", "", t)
    t = re.sub(r"\$[^$]*\$", " X ", t).replace("~", " ")
    t = re.sub(r"\\(?:begin|end)\{[^}]*\}", " ", t)
    t = re.sub(r"\\[a-zA-Z]+\*?", " ", t)
    return re.sub(r"\s+", " ", re.sub(r"[{}\\]", "", t)).strip()


words = lambda t: len([w for w in plain(t).split() if re.search(r"\w", w)])
FLOAT = re.compile(r"\\begin\{((?:table|figure|algorithm|wrap\w+)\*?)\}.*?\\end\{\1\}", re.S)
SHOW = re.compile(r"\\begin\{((?:equation|align|gather|multline)\*?)\}.*?\\end\{\1\}|\\\[.*?\\\]", re.S)
TITLE = r"\*?(?:\[[^\]]*\])?\{((?:[^{}]|\{[^{}]*\})*)\}"

text = load(sys.argv[1])
heads = list(re.finditer(r"\\section" + TITLE, text))
if len(sys.argv) < 3:
    sys.exit("\n".join(plain(h[1]) for h in heads))
ends = [h.start() for h in heads[1:]] + [len(text)]
bodies = [(h[1], text[h.end():e]) for h, e in zip(heads, ends)]
pick = [b for b in bodies if sys.argv[2].lower() in (plain(b[0]) + b[1].split(r"\subsection")[0]).lower()]
exact = [b for b in pick if plain(b[0]).lower() == sys.argv[2].lower()]
if not pick:
    sys.exit("no such section; found: " + "; ".join(plain(b[0]) for b in bodies))
title, body = (exact or pick)[0]
body = re.split(r"\\(?:appendix|bibliography|end\{document\})", body)[0]
cut = re.split(r"\\subsection" + TITLE, SHOW.sub(" ", FLOAT.sub("\n", body)))
parts = [("(opening)", cut[0])] + list(zip(cut[1::2], cut[2::2]))
total = sum(words(t) for _, t in parts) or 1
print(f"{plain(title)}: {total} words\nwords  share  part")
for name, t in parts:
    print(f"{words(t):5}  {100 * words(t) / total:4.0f}%  {plain(name)}")
    for run, u in zip(*[iter(re.split(r"\\paragraph" + TITLE, t)[1:])] * 2):
        print(f"{'':12}  - {plain(run)} {words(u)}")
print("\nfirst and last sentence of each paragraph")
for name, t in parts:
    print(f"[{plain(name)}]")
    for p in re.split(r"\n\s*\n", t):
        s = [x for x in re.split(r"(?<=[.?!])\s+(?=[A-Z\\$])", re.sub(r"\s+", " ", re.sub(r"\\label\{[^}]*\}", "", p)).strip()) if words(x) > 2]
        if s:
            print(f"  ({words(p)}) {s[0]}" + (f"\n      … {s[-1]}" if len(s) > 1 else ""))
