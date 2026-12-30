"""What a round of edits did to one section: words per paragraph, the longest run of words shared with the abstract, and the sentences the old version lacks.
usage: python3 round_check.py BEFORE.tex AFTER.tex "Section title"   (BEFORE is the file as it stood before the first edit of the round)
       python3 round_check.py MAIN.tex "Section title"               (one file: words per paragraph and the shared run)"""
import difflib, re, sys


def read(path, title):
    text = re.sub(r"(?<!\\)%.*", "", re.sub(r"(?m)^[ \t]*%.*\n", "", open(path, encoding="utf-8", errors="replace").read()))
    m = re.search(r"\\section\*?\{" + re.escape(title) + r"\}(.*?)(?=\\section\b|\\appendix\b|\\bibliography\b|\\end\{document\}|\Z)", text, re.S)
    if not m:
        sys.exit(f"no section titled {title!r} in {path}")
    body = re.sub(r"\n?[ \t]*\\begin\{((?:table|figure|algorithm)\*?)\}.*?\\end\{\1\}", "", m[1], flags=re.S)
    body = re.sub(r"[~ ]*\\(?:cite\w*|label)\*?(?:\[[^\]]*\])*\{[^}]*\}", "", body)
    paragraphs = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", body) if re.search(r"\w", p)]
    a = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", text, re.S)
    return paragraphs, a[1].split() if a else []


def shared(paragraphs, abstract):
    b = " ".join(paragraphs).split()
    m = difflib.SequenceMatcher(None, abstract, b, autojunk=False).find_longest_match(0, len(abstract), 0, len(b))
    return m.size, " ".join(b[m.b:m.b + m.size])


sentences = lambda ps: [s for p in ps for s in re.split(r"(?<=[.?!])\s+(?=[A-Z\\$])", p)]
if len(sys.argv) not in (3, 4):
    sys.exit(__doc__)
if len(sys.argv) == 3:
    ps, abstract = read(*sys.argv[1:])
    print("words per paragraph:", [len(p.split()) for p in ps])
    print("longest run shared with the abstract: %d: %s" % shared(ps, abstract) if abstract else "no abstract in this file")
    sys.exit()
(old, old_abs), (new, new_abs) = (read(p, sys.argv[3]) for p in sys.argv[1:3])
count = lambda ps: [len(p.split()) for p in ps]
print("words per paragraph:", count(old), "->", count(new))
print("longest run shared with the abstract:", shared(old, old_abs)[0], "-> %d: %s" % shared(new, new_abs))
known = set(sentences(old))
fresh = [s for s in sentences(new) if s not in known]
print(f"sentences written in this round: {len(fresh)} of {len(sentences(new))}")
print("\n".join("- " + s for s in fresh))
