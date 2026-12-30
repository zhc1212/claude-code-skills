"""What a round of edits did to one section: words per paragraph, the longest run of words shared with the abstract, and the sentences the old version lacks, captions included.
usage: python3 round_check.py BEFORE.tex AFTER.tex "Section title"   (BEFORE is a copy from before the first edit of the round, its \\input files beside it)
       python3 round_check.py MAIN.tex "Section title"               (one file: words per paragraph and the shared run)"""
import difflib, re, sys
from tex import abstract, load, section

FLOAT = re.compile(r"\n?[ \t]*\\begin\{((?:table|figure|algorithm)\*?)\}.*?\\end\{\1\}", re.S)
CAPTION = re.compile(r"\\caption(?:\[[^\]]*\])?\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}")


def read(path, title):
    """Paragraphs and captions of the section, and the words of the abstract (none for the abstract itself)."""
    text = load(path)
    name, body = section(text, title)
    body = re.sub(r"[~ ]*\\(?:cite\w*|label)\*?(?:\[[^\]]*\])*\{[^}]*\}", "", body)
    tidy = lambda ps: [re.sub(r"\s+", " ", p).strip() for p in ps if re.search(r"\w", p)]
    return tidy(re.split(r"\n\s*\n", FLOAT.sub("", body))), tidy(CAPTION.findall(body)), [] if name == "Abstract" else words(abstract(text))


def words(text):
    """Words without formatting commands and outer punctuation, so that neither hides a repeat."""
    return [w for w in (t.strip(".,;:!?()\"'`{}") for t in re.sub(r"\\(?:emph|text\w\w)\{", " ", text).split()) if w]


def shared(paragraphs, a):
    b = words(" ".join(paragraphs))
    m = difflib.SequenceMatcher(None, a, b, autojunk=False).find_longest_match(0, len(a), 0, len(b))
    return m.size, " ".join(b[m.b:m.b + m.size])


sentences = lambda ps: [s for p in ps for s in re.split(r"(?<=[.?!])\s+(?=[A-Z\\$])", p)]
if len(sys.argv) not in (3, 4):
    sys.exit(__doc__)
if len(sys.argv) == 3:
    ps, _, known = read(*sys.argv[1:])
    print("words per paragraph:", [len(p.split()) for p in ps])
    print("longest run shared with the abstract: %d: %s" % shared(ps, known) if known else "no abstract to compare with")
    sys.exit()
(old, old_caps, old_abs), (new, new_caps, new_abs) = (read(p, sys.argv[3]) for p in sys.argv[1:3])
count = lambda ps: [len(p.split()) for p in ps]
print("words per paragraph:", count(old), "->", count(new))
print("longest run shared with the abstract:", shared(old, old_abs)[0], "-> %d: %s" % shared(new, new_abs))
known, now = sentences(old + old_caps), sentences(new + new_caps)
fresh = [s for s in now if s not in known]
print(f"sentences written in this round: {len(fresh)} of {len(now)}")
print("\n".join("- " + s for s in fresh))
