"""Print what a reviewer reads beside a figure: its caption and every paragraph or other caption that cites it.
context.py MAIN.tex LABEL        (\\input files are followed)"""
import re, sys
from pathlib import Path

def load(p):
    t = re.sub(r"(?<!\\)%.*", "", p.read_text(errors="ignore"))
    def sub(m):
        q = next((q for q in (p.parent / m[1], p.parent / (m[1] + ".tex")) if q.is_file()), None)
        return load(q) if q else ""
    return re.sub(r"\\(?:input|include)\{([^}]*)\}", sub, t)

def braces(t, i):
    d = 0
    for j in range(i, len(t)):
        d += (t[j] == "{" and t[j - 1] != "\\") - (t[j] == "}" and t[j - 1] != "\\")
        if d == 0: return t[i + 1:j]

text, label = load(Path(sys.argv[1])), sys.argv[2]
floats = list(re.finditer(r"\\begin\{(figure|table)(\*?)\}.*?\\end\{\1\2\}", text, re.S))
own = next((m[0] for m in floats if "\\label{%s}" % label in m[0]), None) or sys.exit(f"no figure or table labelled {label}")
print("CAPTION\n" + " ".join(braces(own, own.index("{", own.index("\\caption"))).split()))
captions = [braces(m[0], c.end() - 1) for m in floats if m[0] != own for c in re.finditer(r"\\caption\*?\s*(?:\[[^\]]*\])?\s*\{", m[0])]
for m in reversed(floats): text = text[:m.start()] + text[m.end():]
for title, parts in (("PARAGRAPHS", re.split(r"\n\s*\n", text)), ("OTHER CAPTIONS", captions)):
    cite = [" ".join(p.split()) for p in parts if re.search(r"ref\*?\{(?:[^}]*,)?\s*%s\s*[,}]" % re.escape(label), p)]
    print(f"\n{title} THAT CITE IT\n" + "\n\n".join(cite or ["(none)"]))
