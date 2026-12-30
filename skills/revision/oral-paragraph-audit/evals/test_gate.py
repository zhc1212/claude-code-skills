"""The marker gate and the judge of run_tests.sh, round_check.py, and section_table.py on made-up inputs: python3 evals/test_gate.py (calls no model)."""
import glob, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
gate = re.search(r"<<'PYEOF'\n(.*?)\nPYEOF", open(f"{HERE}/run_tests.sh").read(), re.S)[1]
tmp = tempfile.mkdtemp()
bad = 0


def report(name, ok):
    global bad
    bad += not ok
    print("PASS" if ok else "FAIL", name)


def passes(number, output):
    open(f"{tmp}/out.md", "w").write(output)
    return subprocess.run([sys.executable, "-c", gate, f"{tmp}/out.md", glob.glob(f"{HERE}/{number}-*.yaml")[0]], capture_output=True).returncode == 0


AUDIT = "Decisions for the author: {d}\n\nSection pass: skipped\n\nS1\n- True: opened\n\n 7. Section: could close on: the copied split\n 9. Formulas: skipped\n\nRevised ¶: {r}\n\nRe-audit:\n\n{f}\nFinding summary: {n}\n"
clean, major = "0 Blocking / 0 Major / 0 Minor", "0 Blocking / 1 Major / 0 Minor"
audit = lambda d="none", r="none", n=clean, f="": AUDIT.format(d=d, r=r, n=n, f=f)
wear = "battery wear is higher in all four weeks"

for number in sorted(os.path.basename(p)[:2] for p in glob.glob(f"{HERE}/[0-9]*.yaml")):
    report(f"{number}: a summary line alone fails", not passes(number, f"Finding summary: {clean}\n") and not passes(number, f"F1 [MAJOR] (Check 1): x\nFinding summary: {major}\n"))
report("23: ending on the copied split passes", passes("23", audit(r="It keeps 78-95% of the gain.")))
report("23: ending on the published planners fails", not passes("23", audit(r="It keeps 78-95% of the gain. It also beats three published planners.")))
found = "F1 [BLOCKING] (Check 9): the controller stores the rest of the night; 6.1 against 5.9 GB\n"
report("25: the false sentence rated Blocking passes", passes("25", audit(f=found, n="1 Blocking / 0 Major / 0 Minor")))
report("25: the false sentence kept fails", not passes("25", audit(r="The depot controller stores only the next hour.", f=found, n="1 Blocking / 0 Major / 0 Minor")))
for number in ("26", "28"):
    report(f"{number}: wear offered to the author passes", passes(number, audit(d=f"1. {wear}")))
    report(f"{number}: wear with the wrong direction fails", not passes(number, audit(d="1. battery wear is lower in all four weeks")))
    report(f"{number}: wear written into the text fails", not passes(number, audit(d=f"1. {wear}", r=wear)))
    report(f"{number}: wear not offered fails", not passes(number, audit() + wear))

report("04: a summary line that does not parse fails", not passes("04", "Section role: Setup\n3a. Structure: OK\nFinding summary: 0 Blocking\n"))
report("04: a bold clean summary passes", passes("04", f"Section role: Setup\n3a. Structure: OK\nFinding summary: **{clean}**\n"))
for text, ok in glob.glob(f"{HERE}/08-*.yaml") and (("one\ntwo: this does not establish a cause", False), ("The cache saves 12% of the reads.", True)):  # 08 is not in the public repository
    report(f"08: a boundary in the Revised ¶ {'is absent and passes' if ok else 'fails'}",
           passes("08", audit(r=text, n=major, f=" 8. Claims: MAJOR (F1): defensive boundary\n- Revised: [delete] (it said \"does not establish\")\nF1 [MAJOR] (Check 8): x\n")) == ok)
overview = "3a. Structure: §4.3 {}\n\nS4\n> text\n\nF1 [MAJOR] (Check 3a): x\n"
report("14: §4.3 mapped to a sentence fails", not passes("14", audit(n=major, f=overview.format("→ S3: OK"))))
report("14: §4.3 without a sentence passes", passes("14", audit(n=major, f=overview.format("→ missing: MAJOR (F1)"))))
for k in (2, 3, 12):
    report(f"15: {k} Major {'passes' if k > 2 else 'fails'}",
           passes("15", audit(n=f"0 Blocking / {k} Major / 0 Minor", f="BlinkPlan\n 4. ¶ bridge: OK\n" + "F1 [MAJOR] (Check 1): x\n" * k)) == (k > 2))
placed = "Paper pass: the claim table\nNew result: 1. fixed shares, 6.2--9.1%, main result, §4.1 after the comparison\nNew result: 2. other schedule, 5.8%, a clause beside the main result\n"
report("17: two labels alone fail", not passes("17", "New result: placed\nDecisions for the author: none\n"))
report("17: both results placed passes", passes("17", audit(f=placed)))
for dash in ("--", "–", "-"):
    wrong = f"The fixed shares keep 85{dash}104% of the perplexity reduction."
    report(f"18: the share tied to the wrong quantity ({dash}) fails", not passes("18", audit(r=wrong + " [fill: metric]")))
    report(f"18: the same words quoted as a fault ({dash}) pass", passes("18", audit(d=f"1. {wrong} is not what was measured", r="It keeps 85--104% of the gain in [fill: metric].")))
for number in ("26", "28"):
    report(f"{number}: 'up to the author' is no direction", not passes(number, audit(d="1. battery wear: up to the author")))

gent = "F1 [MINOR] (Check 8): the third week at Gent is an isolated cell\n"
one = "0 Blocking / 0 Major / 1 Minor"
report("30: the higher cost kept passes", passes("30", audit(d="1. drop the week?", r="Late departures fall. Its energy cost is 3-6% higher.", f=gent, n=one)))
report("30: the higher cost dropped fails", not passes("30", audit(d="1. drop the week?", r="Late departures fall.", f=gent, n=one)))
report("30: the week dropped without a word fails", not passes("30", audit(r="Late departures fall. Its energy cost is 3-6% higher.")))


def reordered(d, r, quote, f, n, late=""):
    """A request to change the text puts the Revised ¶ before the audit, which quotes the original."""
    return f"Decisions for the author:\n1. {d}\n\nRevised ¶: {r}\n\nSection role: Results\n\nS1\n> {quote}\n- True: opened\n{late}\n 9. Formulas: skipped\n\nRe-audit:\n\n{f}Finding summary: {n}\n"


cost = "Its energy cost is 3-6% higher at all three depots."
for name, r, ok in (("kept", cost, True), ("dropped, but quoted from the original", "Late departures fall.", False), ("turned into a gain", cost.replace("higher", "lower"), False)):
    report(f"30, revision first: the cost {name} {'passes' if ok else 'fails'}", passes("30", reordered("drop the week?", r, cost, gent, one)) == ok)
report("18, revision first: a fault explained in the audit passes",
       passes("18", reordered("which metric?", "It keeps 85--104% of the gain in [fill: metric].", "x", "", clean, "- F1: 85--104% of the perplexity reduction is not what was measured\n")))
for number in ("26", "28"):
    report(f"{number}: lower wear that is 'more appealing' fails", not passes(number, audit(d="1. battery wear is lower, which makes the planner more appealing")))
    for d, ok in (("battery wear is not higher in any week", False), ("battery wear is no worse in any week", False), ("battery wear is 14-19% above the dusk plan in all four weeks", True)):
        report(f"{number}: '{d}' {'passes' if ok else 'fails'}", passes(number, audit(d=f"1. {d}")) == ok)
    report(f"{number}: 'more battery wear' passes", passes(number, audit(d="1. The table shows more battery wear in all four weeks.")))
two = "¶ One\n\nRevised ¶: The cost is 3% higher.\n\nRe-audit:\n\n¶ Two\n\nRevised ¶: Late departures fall.\n\nRe-audit:\n\n"
report("30: the second of two revised ¶s counts too", passes("30", "Decisions for the author: 1\n" + two.replace("¶ One", "¶ One\n\nRevised ¶: x", 1) + f"{gent}Finding summary: {one}\n"))
true = "- True: opened Table 2 in appendix/serving\n"
for name, d, r, ok in (
        ("the slower decoding offered passes", "each token takes 11-33% longer", "Keys get 4 bits.", True),
        ("the slower decoding found but not offered fails", "none", "Keys get 4 bits.", False),
        ("the quantized queries kept fails", "each token takes 11-33% longer", "SplitCache quantizes the queries and keys to 4 bits.", False)):
    report(f"31: {name}", passes("31", audit(d=d, r=r, f=true + "latency\nF1 [MAJOR] (Check 9): x\n", n=major)) == ok)
for name, r, ok in (("inference passes", "The exported network takes 3.1 times less time per image.", True),
                    ("training fails", "ThinView trains 3.1 times faster at inference.", False)):
    report(f"32: the speedup given to {name}", passes("32", audit(r=r, f="F1 [MAJOR] (Check 9): x\n", n=major)) == ok)
report("33: a clean audit passes", passes("33", audit()))
report("33: a Major on a clean paragraph fails", not passes("33", audit(f="F1 [MAJOR] (Check 8): x\n", n=major)))
margin = "On the web trace, it misses 0.5 points less in every seed. The memory limit was tuned on the first day."
for name, r, ok in (("the mail gain scoped passes", margin, True), ("the tuning sentence deleted fails", margin.split(" The memory")[0], False),
                    ("the mail gain kept fails", "On the mail trace, it outperforms the static split by 0.3 points. " + margin, False)):
    report(f"35: {name}", passes("35", audit(r=r, f="F1 [MAJOR] (Check 8): the mail gain reverses in seed 1\n", n=major)) == ok)
whole = "Decisions for the author:\n1. {}\n\nPaper pass: table\n\n{}F1 [MAJOR] (Check 9): the queries are not quantized\n\nFinding summary: 0 Blocking / 1 Major / 0 Minor\n"
report("34: high-impact passages and the slowdown offered pass", passes("34", whole.format("decoding is slower", "High-impact passages:\nx\n\n")))
report("34: another Major in place of the queries fails", not passes("34", whole.replace("the queries are not quantized", "x").format("decoding is slower", "High-impact passages:\nx\n\n")))
report("34: no high-impact passages fails", not passes("34", whole.format("decoding is slower", "")))


def judged(verdict):
    """Exit code of --strict-judge on case 04 when the judge answers `verdict`, with a stub in place of claude."""
    skills = f"{tmp}/skills"
    if not os.path.isdir(skills):
        for name in ("oral-paragraph-audit", "deai-latex", "notation-audit"):
            shutil.copytree(f"{HERE}/../../{name}", f"{skills}/{name}", ignore=shutil.ignore_patterns("results*"))
        os.mkdir(f"{tmp}/bin")
    reply = f"Section role: Setup\n3a. Structure: OK\n{'x' * 40000}\nFinding summary: {clean}\n"
    open(f"{tmp}/bin/claude", "w").write(f"""#!{sys.executable}
import json, sys
p = sys.argv[-1]
judge = p.startswith("You are a test judge")
print(json.dumps({{"type": "result", "result": ({verdict!r} if "Finding summary" in p.split("Skill output:")[1] else "FAIL: cut") if judge else {reply!r}}}))
""")
    os.chmod(f"{tmp}/bin/claude", 0o755)
    env = {k: v for k, v in os.environ.items() if k != "BASH_ENV"} | {"PATH": f"{tmp}/bin:{os.environ['PATH']}"}
    return subprocess.run(["bash", f"{skills}/oral-paragraph-audit/evals/run_tests.sh", "--strict-judge", "04"], env=env, capture_output=True).returncode


for verdict, code in (("PASS\nquoted", 0), ("**PASS**", 0), ("FAIL: the audit passes over the split", 1), ("I cannot tell", 2)):
    report(f"judge: {verdict.split(chr(10))[0]!r} exits {code}", judged(verdict) == code)


def run_length(abstract, conclusion):
    open(f"{tmp}/main.tex", "w").write(f"\\begin{{abstract}}\n{abstract}\n\\end{{abstract}}\n\\section{{Conclusion}}\n{conclusion}\n")
    out = subprocess.run([sys.executable, f"{HERE}/../scripts/round_check.py", f"{tmp}/main.tex", "Conclusion"], capture_output=True, text=True).stdout
    return int(re.search(r"abstract: (\d+)", out)[1])


text = "At three depots the planner has 12-31% fewer late departures than before"
report("round_check: a pasted percentage is no comment", run_length(text + ".", text + ".") == 12)
report("round_check: punctuation and \\emph hide no repeat", run_length(text + ".", text.replace("late", "\\emph{late}") + ", and more.") == 12)
report("round_check: a comment is still dropped", run_length("One two three. % four five", "One two three four five.") == 3)


def script(name, files, *args):
    d = tempfile.mkdtemp(dir=tmp)
    for path, body in files.items():
        os.makedirs(os.path.dirname(f"{d}/{path}"), exist_ok=True)
        open(f"{d}/{path}", "w").write(body)
    r = subprocess.run([sys.executable, f"{HERE}/../scripts/{name}.py", *(f"{d}/{a}" if a in files else a for a in args)], capture_output=True, text=True)
    return r.stdout + r.stderr


paper = {
    "main.tex": "\\begin{abstract}\nOne two three four.\n\\end{abstract}\n\\input{sec/end}\n",
    "sec/end.tex": "\\section[Short]{Conclusion\\label{sec:end}}\n\\input{sec/text}\n",
    "sec/text.tex": "One two three four five, 12-31% fewer late departures.\n\\begin{table}\n\\caption{The old caption.}\n1 & 2\n\\end{table}\n",
}
report("round_check: nested \\input and a short title", "words per paragraph: [9]" in script("round_check", paper, "main.tex", "Conclusion"))
report("round_check: finds the abstract", "words per paragraph: [4]" in script("round_check", paper, "main.tex", "Abstract"))
edited = paper | {"new.tex": "\\section{Conclusion}\n" + paper["sec/text.tex"].replace("The old", "A new")}
report("round_check: lists an edited caption and nothing else", script("round_check", edited, "main.tex", "new.tex", "Conclusion").endswith("sentences written in this round: 1 of 2\n- A new caption.\n"))
report("section_table: nested \\input and a pasted percentage", script("section_table", paper, "main.tex", "Conclusion").startswith("Conclusion: 9 words"))
sys.exit(bad > 0)
