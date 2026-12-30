# Paper Pass

It covers the whole body and finds what no single section shows: a point argued in full in
two sections, a main result that stands where its claim does not, an order that differs from
the abstract's. A ¶ and a section can each pass while the paper tells the reader the same
thing for the third time.

## Claim table

Read the abstract, the body, and the captions once, straight through. Then print one row per
claim of the paper: each claim of the abstract (a **main claim**), and each result or design
property of the body that explains or extends one of them. The columns are the places a reader
meets it: abstract, introduction, section openings, body ¶s, related work, captions,
conclusion. Each cell holds the location, a few of the words, and one mark:

- **full**: the reader is taken through the reasoning: why it holds, how it works, or what the
  evidence shows step by step
- **line**: the point is stated, also with its headline number, its scope, or a citation
- **–**: absent

Done when every sentence of the abstract and the conclusion belongs to a row, and every heading
of the body belongs to a row or is marked as support (setup, limitations, required statements).

## Five questions

Answer each from the table and quote the cells the answer rests on. "None" is a valid answer.

1. **One home.** Which claim is full in two places? Its home is the ¶ that carries its evidence
   or its mechanism; for the gap that motivates the work, the introduction. Everywhere else a
   line is enough: the opening of the Method takes up the gap in a clause, and the ¶ after a
   formula goes on with the derivation. Keep the home, and name the lines of the other telling
   that go. Then count the lines. Beside its home, a main claim may have one in the abstract, the
   introduction, its section's opening, and the conclusion; a result that only explains or
   extends it may have them. A line in any further place stays when the argument there breaks
   without it, or when it credits prior work: Related Work says what a cited method does, and the
   Method credits it beside the shared property and gives the difference.
2. **Order.** Write the results the abstract states in their order, and next to each the
   subsection that is its home. The two orders agree. Setup comes before them, and the finding
   that motivates the method may open the experiments. A comparison with other methods that the
   abstract states is a result like the others. When the body's order serves the reader better,
   the abstract follows it: a decision for the author.
3. **Buried result.** Take the principal result that says why the method works or where its gain
   comes from. It is the point of a ¶ (its S1), under a heading that covers it, right after the
   result it explains, and the section's opening and the conclusion state it. Any departure is a
   finding. It is Major when neither the heading above the result nor the S1 of its ¶ names it,
   since a reader who skims never meets it. When one of them does, it is Minor.
4. **One question per part.** Which subsection answers two questions of the reader ("does it beat
   the others?" and "which piece matters?")? Move each answer to the part that asks its
   question. It is Major when the heading leaves one of the answers out, and Minor when it names
   both. Several opponents, storage formats, or metrics under one question are one part.
5. **Conclusion.** Set it beside the abstract, sentence by sentence. It keeps to the length in
   `section-rules.md`, Conclusion, and passes the two tests there: what only the body gives, and
   the closing sentence.

Findings get F-numbers with `Paper pass` as their check, and go under `Decisions for the
author:` by what they cost the reader.

## High-impact passages

A reader who skims meets only these, so a wrong word here costs the most. When the request covers
the body as a whole, hold them to their sources after the five questions:

- every sentence of the abstract and the conclusion
- the introduction's sentences that state the gap, the idea, or a result
- S1 of each section and of each results ¶
- the title of each caption
- each limit

For every claim in them, open the table, formula, or definition that gives it, the appendix
included, and apply Checks 5a (quantities), 8, and 9 (mechanism claims). The conclusion and the
Limitations also get their rules in `section-rules.md`, since no Section pass covers a section
without parts. Print one line per passage: `<location> "<the claim's words>" → <source opened>:
<what it says>; OK / F_`. A finding carries the revised sentence. Done when each passage has its line.

## A new result enters

Settle the place before writing the sentence, also when another skill writes the text:

1. **Against the claims.** Set the result beside every row of the claim table. When it
   contradicts a claim or shows it to fail in a setting the claim covers, that claim changes
   first, in every place of its row, and the change is a decision for the author. A result that
   covers fewer settings than the claim and agrees with it changes nothing there.
2. **Role.** It *supports* a claim: a clause or one sentence beside that claim's evidence, with
   its secondary metrics in the appendix. It *explains* one: its own ¶, right after the result
   it explains. Or it makes a *new claim*: a new row, its own ¶ and heading, and a decision for
   the author on whether the abstract and introduction name it. A result that does none of these
   goes to the appendix.
3. **Rank.** Compare it with what already stands in that part: the finding that explains more
   comes first. Check that the heading, the section's opening, and the conclusion cover it now.
4. **Room.** Name the sentence it makes weaker or redundant, which goes. Without one, say by how
   many words the part grows.
5. Then run the Section pass on each section it entered.

Report it in one line: `New result: <result> <contradicts / supports / explains / adds> <claim>;
stands <where>; heading, opening, conclusion <changed / cover it>; replaces <sentence / nothing,
+N words>`. Several results that enter together are ranked together, before the first one is
written.
