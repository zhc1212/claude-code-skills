# Section Pass

It covers one whole section and finds what no single ¶ shows. Run it before the
first ¶ audit in that section, even when the request names one ¶, and again when
the section's last ¶ is revised. Within a conversation the later ¶s cite its open
F-numbers instead of running it again. With pasted text, write the text to a temp
file first, each heading as `\section{…}` or `\subsection{…}` and the abstract in its environment.

## Table

Run `python3 <this skill's directory>/scripts/section_table.py MAIN.tex "SECTION"`.
It prints the words and share of each part, then the first and last sentence of each
¶ (the skeleton). Print the table with one more column, **claim**: the claim of the
abstract, introduction, or conclusion that the part serves, in a few of its own words;
"support" for a part that lets the reader follow the others (opening, setup); "none"
when no claim uses it. When the request covers a subsection or section, print the
skeleton too, displays and theorems included, with the job of each row. The author
reads both; they carry no verdict.

## Six questions

Answer each from the table, the skeleton, and the text, and quote the lines the answer
rests on. "None" is a valid answer when the lines show it.

1. **Need.** Which part, or ¶, has "none" in the claim column? It moves to the appendix
   section that a body sentence cites, or goes.
2. **Space and order.** Do the shares and the order follow the main claims? The parts
   that carry the paper's own claims come first, in the order in which the abstract makes
   them. It is a finding when a part without a main claim, other than the setup or the finding that motivates the method, stands before them. Then write two sums:
   the words of the parts that carry a claim, and the words of the setup plus the parts with "none".
   It is a finding of its own when the second is larger. Take the lengths as they stand:
   a cut proposed for another reason does not settle it. Name what is shortened and what moves
   where. A comparison with other methods that the abstract states carries a claim and keeps
   its place in the abstract's order.
3. **Argument.** Which sentence gives the section's central reason, the one that
   makes the work worth doing this way? It stands before the machinery it justifies,
   with its evidence or a pointer to it. A reason that arrives in the last ¶, or one
   asserted without evidence that another section has, is a finding. Then read every analysis part (what the
   method changes, or why it works), named in the request or not: it says what its finding means
   for the paper's claim, and one that stops at a detail is a finding. A main result may end on
   its margin or its reach.
4. **Repeats.** Which point does the reader meet more than once? A ¶ that announces a
   theorem, the theorem, and a ¶ that says what each part is for are three tellings
   of one content. Keep one. Then search the other sections for this section's central reason and
   its main claims: an argument that another section makes in full is a finding here too, and
   `paper-pass.md`, question 1, says which copy is the home.
5. **Load.** Which block would a busy reviewer skip? A display, theorem, or list of
   conditions stays in the body when a later body line uses it. When the body needs
   only its consequence, state the consequence in a sentence and move the block, with
   the symbols it alone needs, to the appendix.
6. **Credit.** Take each property the section presents as an advantage. Which works do
   Related Work, the introduction, or a comparison table say share it? The section
   cites them and names the difference in the same place.

A finding here gets an F-number like any other, with `Section pass` as its check. Of
two findings with the same cost it comes first under `Decisions for the author:`, since it
moves or deletes the sentences the ¶ audits would polish; the audits of the ¶s the request names still follow in full.

## Fresh reader

The handoff in `SKILL.md` says when to offer this; start it only when the author agrees. One
subagent, not a fork, or another model, with file paths and no word of your opinion, the edit
history, or project notes. For an abstract, it first gets the abstract alone and writes, sentence
by sentence, what it had to guess: which metric, which unit, compared with what, how two parts
work together. Its brief: read the abstract (unless just read), the introduction, and the section
once, straight through, in the PDF; before looking anything up, write the method in its own
words, every place where it reread or guessed, and every place it wanted to skip; then
check the formulas, the claims, and the agreement with the other sections; then rank at
most eight problems by what they would cost in review, each with its location, the
smallest fix, and whether it was verified. Check each point against the source yourself
before you report it.

**For sentences you wrote** the subagent starts without a separate request, since this skill
prescribes it. Put them into a copy of the paper, list them with `scripts/round_check.py`, and
give the subagent the copy, the list, and the path of this skill. Its brief: audit each listed
sentence, with the sentence on each side, as another author's text (Checks 1, 2, 5, 8, and 9);
open every definition, table, and section the sentence rests on; report each defect with the
line that shows it and the smallest fix, and for a sentence without one, what was checked.
Check each report against the paper before you act on it, then send the sentences you changed
back to the same subagent once.
