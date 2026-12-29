"""Offline checks of scripts/section_table.py: python3 evals/test_section_table.py [path to section_table.py]"""
import os, subprocess, sys, tempfile

SCRIPT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "../scripts/section_table.py")
TEX = r"""
\section{Introduction}
\label{sec:intro}
The gain is large (\S\ref{sec:gain}), and the setup is in \S\ref{sec:exp}.

\section{Experiments}
\label{sec:exp}
Our experiments support the claim.

\subsection{Main Gain}
\label{sec:gain}
The loss is
\begin{equation}
    L = a + b, \label{eq:loss}
\end{equation}
where $a$ is the first term of the sum.
% a note between two lines
The second line continues the paragraph. It holds.

\begin{equation}
    M = c
\end{equation}

A new paragraph starts after the blank line.
\begin{table}[t]
A cell.
\end{table}
This line continues it after the float.
\paragraph{First.} One run.
\paragraph{Second.} Another run.

\section{Discussion\label{sec:disc}}
\label{Main Gain Two}
We discuss it.

\section{Gain Over Time}
It grows.

\section{Gain Over Seeds}
It holds.
"""


def run(*query):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "main.tex")
        open(p, "w").write(TEX)
        r = subprocess.run([sys.executable, SCRIPT, p, *query], capture_output=True, text=True)
        return r.stdout + r.stderr + f"exit {r.returncode}"


gain, para = run("sec:gain"), run("Experiments").split("[Main Gain]")[-1]
checks = {
    "label of a subsection cited earlier": gain.startswith("Experiments:"),
    "label of a section cited earlier": run("sec:exp").startswith("Experiments:"),
    "label written with its command": run(r"\label{sec:gain}").startswith("Experiments:"),
    "title": run("introduction").startswith("Introduction:"),
    "unknown label": "no such section" in run("sec:nowhere"),
    "missing label is not taken for a title": "no such section" in run(r"\label{Discussion}"),
    "label inside the heading": run("sec:disc").startswith("Discussion:"),
    "a title that fits two sections": "Gain Over Time" in run("Gain Over") and "exit 1" in run("Gain Over"),
    "without a query it lists the sections": "Gain Over Seeds" in run() and "exit 0" in run(),
    "paragraph headings start a paragraph": r") \paragraph{Second.} Another run." in para,
    "'where' after a display stays in its paragraph": ") where" not in para,
    "a comment line does not break a paragraph": ") The second line" not in para,
    "a float does not break a paragraph": ") This line" not in para,
    "a blank line after a display does": ") A new paragraph starts" in para,
    "a two-word sentence is a sentence": "… It holds." in para,
}
for name, ok in checks.items():
    print("PASS" if ok else "FAIL", name)
sys.exit(not all(checks.values()))
