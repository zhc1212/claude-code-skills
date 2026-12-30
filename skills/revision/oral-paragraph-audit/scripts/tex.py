"""Reading a LaTeX paper, shared by round_check.py and section_table.py."""
import os, re, sys

TITLE = r"\*?(?:\[[^\]]*\])?\{((?:[^{}]|\{[^{}]*\})*)\}"


def load(path, root=None):
    """The source without comments, \\input files included; LaTeX resolves these from the main file's directory."""
    root = root or os.path.dirname(path) or "."
    text = open(path, encoding="utf-8", errors="replace").read()
    text = re.sub(r"(?<![\\\d])%.*", "", re.sub(r"(?m)^[ \t]*%.*\n", "", text))  # "12-31%" in pasted text is a percentage
    def sub(m):
        for p in (m[1], m[1] + ".tex"):
            if os.path.isfile(os.path.join(root, p)):
                return load(os.path.join(root, p), root)
        print(f"not found: {m[0]}", file=sys.stderr)
        return ""
    return re.sub(r"\\(?:input|include)\{([^}]*)\}", sub, text)


def plain(t):
    t = re.sub(r"\\(?:cite\w*|ref|eqref|label|autoref|cref)\*?(?:\[[^\]]*\])*\{[^}]*\}", "", t)
    t = re.sub(r"\$[^$]*\$", " X ", t).replace("~", " ")
    t = re.sub(r"\\(?:begin|end)\{[^}]*\}", " ", t)
    t = re.sub(r"\\[a-zA-Z]+\*?", " ", t)
    return re.sub(r"\s+", " ", re.sub(r"[{}\\]", "", t)).strip()


def abstract(text):
    m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", text, re.S)
    return m[1] if m else ""


def sections(text):
    """(title, body) of the abstract and of every section."""
    heads = list(re.finditer(r"\\section" + TITLE, text))
    ends = [h.start() for h in heads[1:]] + [len(text)]
    found = [("Abstract", abstract(text))] if abstract(text) else []
    return found + [(h[1], text[h.end():e]) for h, e in zip(heads, ends)]


def section(text, query):
    """The section with this title, this \\label, or this label inside one of its subsections."""
    bodies = sections(text)
    label = re.fullmatch(r"\\label\{(.*)\}", query)
    query = label[1] if label else query
    exact = [b for b in bodies if not label and plain(b[0]).lower() == query.lower()]
    pick = exact or [b for b in bodies if r"\label{%s}" % query in b[0] + b[1]]
    if not pick and not label:
        pick = [b for b in bodies if query.lower() in plain(b[0]).lower()]
    if len(pick) != 1:
        sys.exit(("several sections fit: " if pick else "no such section; found: ") + "; ".join(plain(b[0]) for b in pick or bodies))
    return pick[0][0], re.split(r"\\(?:appendix|bibliography|end\{document\})", pick[0][1])[0]
