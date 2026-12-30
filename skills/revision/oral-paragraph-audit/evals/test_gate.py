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
for text, ok in (("one\ntwo: this does not establish a cause", False), ("The cache saves 12% of the reads.", True)):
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
