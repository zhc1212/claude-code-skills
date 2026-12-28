# Read a figure as its reviewer

Conference guidelines give reviewers one mark for presentation and say almost nothing about figures, so the questions
below come from what reviewers write. 1,500 sentences that mention a figure, table, plot or caption were drawn at random
from the critical part of ICLR reviews and coded by two models (300 coded twice, kappa 0.89). The shares are for ICLR
2023, whose reviews predate ChatGPT: 322 sentences that criticise a figure (shares good to about 4 points) and 159 that
criticise a table (about 7).

## Six questions

| Question | Figures | Tables | How to test it | The usual fix |
| --- | --- | --- | --- | --- |
| **Can it be read at one look?** Confusing, crowded, too small | 22% | 7% | Cold read without caption; smallest text and collisions from `check_plot.py` | One comparison per panel, in a quantity the text reports; cut what is said twice, then enlarge |
| **Is everything in it defined?** Symbol, colour, line style, shading, axis, abbreviation | 16% | 17% | Name every mark aloud from the picture and caption alone | Label it where it stands; what cannot be labelled goes into the caption |
| **Is something missing that the reader needs?** For a paper, a figure that does not exist; for a table, a baseline, metric or setting | 22% | 40% | For each claim and each mechanism of the paper, name the display that shows it | A pipeline or worked example for the method; the missing row, or the sentence that says why it is absent |
| **Does it agree with the text?** Numbers, notation, names, counts, panel letters | 12% | 9% | Recompute every number in the caption and the citing paragraphs from the source | Correct the text; one name for one thing |
| **Is the point clear, and is it needed?** The reader cannot tell what to conclude, or the text never says | 12% | 6% | Say it in one sentence, then cover each panel in turn: does the claim get weaker? | Claim in the caption's first sentence, one paragraph in the text that reads the figure; cut the panel nobody misses, but no step of a method overview |
| **Does it prove the claim?** It shows something else, has no spread, or a scale or bold mark flatters | 9% | 19% | Ask what a sceptic would need; count models, settings and seeds against "all", "most" and "only" | Show the spread; axis from zero for bars; bold the best even when it is not ours; narrow the sentence |

The rest is placement, format and the wrong kind of display. In ICLR 2027 disagreement with the text is the first
complaint about tables (29% of 152).

What goes with it: in ICLR 2027, where presentation scores run from 1 to 3, a reviewer who calls a figure confusing gives
0.35 less than the other reviewers of the same paper (1,766 reviews); 0.43 less for something undefined, 0.24 for too
small, 0.07 for missing error bars. The complaints were found by keyword; of 30 matches read for each, about 23 were
right for too small, 25 for confusing and for undefined, 30 for error bars. This is an association: a reviewer who is
strict about figures may be strict about everything.

## What readers can and cannot do

- Averages, trends and outliers are seen at once, but comparisons are made one after another, two or three a second
  ([Franconeri et al. 2021](https://doi.org/10.1177/15291006211051956)). A figure that asks for six comparisons is read
  like a paragraph: choose the one that carries the claim, group what is compared, and draw the difference itself.
- Labels on the data are read faster and more accurately than a legend (same review, after Lohse 1993).
- Bars cut at the bottom mislead even readers who are warned about it (same review, and
  [Yang et al.](https://doi.org/10.31234/osf.io/7aq4h)).
- Many different samples give the same bar and error bar, so a small sample is shown as points
  ([Weissgerber et al. 2015](https://doi.org/10.1371/journal.pbio.1002128)).

## Running it

`scripts/blind.sh review OUT MAIN.tex fig:label=FIG.pdf ...` gives a fresh reviewer the picture, its caption and the
paragraphs that cite it, and asks for findings it would defend to the area chair. For a table pass a crop of the compiled
page. What two test runs showed:

- Of eight planted faults it named seven both times (once two of them in one finding) and missed the 3.5 pt tick labels,
  which `check_plot.py` reports. The clean twin drew one finding, a true one. It is strong on definitions, on agreement
  with the text and on proof.
- Two figures that should have been a sentence (three bars whose values the text gives, three boxes in a row) were called
  not needed both times. On figures of a real paper it nearly always says needed, so the Need line of the brief and the
  user decide there.
- It has read the caption and the labels, so its "clear at one look" and "informative" prove little: it gave both to a draft that the
  user found wordy and thin. Its CHECK list was right on the same draft: five things the caption promised and the drawing did not show. Take the first answer from `blind.sh read`, which shows
  the picture alone, for plots and tables too: it passes when the reader's first answer is the caption's first sentence.

`scripts/blind.sh glance` came after a draft that its cold readers had retold correctly and that the user still found harder to grasp than the
approved figure. It is plausible, not validated: it was built and tried on that one pair, with one model (agy at low effort) whose replies
within a run are nearly the same, so three readers count as little more than one.

- In three runs the readers of the draft were stuck at its central object, a tank whose floor moves, and those of the approved figure at a side
  step, the export format. The marks for ease said less: four 3s and five 4s against nine 4s.
- With the headings and names of the approved figure pasted onto the draft, one reader of three was still stuck at the tank: names repair part of
  such a figure.
- The next figure for the same paper had blocks standing in water on movable floors. Over six drafts all 18 readers gave the right gist and 17
  were stuck at the tank; of nine readers of the approved figure, whose tanks hold only water, none was. Two labels, the exchange drawn out, step
  numbers and an area that is really conserved changed what the cold reader could retell (one floor sinks, the level falls, the others lose), not where the
  hurried ones stopped. Two of them expected the blocks to push the level up; four of the first nine had asked how the total stays fixed, because a label
  had put the total on the level instead of the amount. Reading the questions showed both, counting the places did not (2026-12-25).
- The place is no verdict by itself. On four published overviews that the user had approved, all twelve readers got the gist and gave 3 to 5, and most
  readers of two of the four were stuck at the central mechanism.
- In an earlier wording two drafts that the user had called wordy or plain did as well as the approved figure.

`scripts/blind.sh mute` rests on as little: a draft that the cold reader and the reviewer had both called clear showed its three readers only that the
columns differ and that one square goes in and another comes out; the two readers of the approved figure saw a gate harden, strips drop out and rows move.
Your own look at the wordless figure has the same limits. Of seven published figures that the user approved, six clearly keep their idea without words (a ray, a flattened
peak, a path through a tree; judged by eye), and so do the two accepted test figures; two drafts that the user turned down or found lacking kept rows of bars or empty frames. But a third
draft kept its idea and was rejected all the same. The share of colour separates nothing: median 5% in those seven, 6% in the draft found lacking, 28% in the rejected one, 16% and 11%
in the two accepted ones (2026-12-25).

`scripts/blind.sh change` came from one panel of the approved figure for one paper, redrawn to show that one tank's floor sinks, the shared level falls and the other
tanks lose water (2026-12-25, agy at low effort; three readers each unless a number is given):

- Readers repeat what is printed. With "level falls" under the tanks they reported the level, with "others shrink" the others. The old drawing with only
  those two words added was retold as well as the new one (two replies). Two words may be all that a figure needs, so try that version too.
- Cut out and enlarged, without words, the new panel was read as a falling level by six of six (two runs), the old one by none of three ("cannot tell whether
  anything moves"). In the whole figure without words (`mute`) neither of two readers saw the fall. So the change is there on a closer look, not at first sight.
- In that panel the pale trace of the old level needed its arrows: without them none of three saw the fall, and two took the trace for a rise. This is no rule: in an earlier
  drawing a dashed old level over faded blocks was read rightly by three of three without an arrow.
- A repair of the finish can lose the change. The same panel without words, read as a falling level: with small arrows from the old level to the new three of three;
  after the repair, with small triangles in a thinner band, none of six; with the arrows back and the band 1.6 times as high six of six (same day, same reader model).
  The repair had been accepted by the user and by the checks that were run; this check had not been run on it.
- An object that moved and was measured at the same time, two arrows side by side, was the unclear place for all six readers of two versions. With the measure on
  another tank nobody asked about it again (one figure only).
- It says whether a change is drawn, not whether the figure is good: two figures that the user accepted passed, six of six, and so did two that the user had turned down.

`scripts/blind.sh part` asks three readers about one panel, words kept: what happens in it and which mark is least clear. It came from the overview that replaced
the approved one for the same paper (2026-12-25, agy at low effort):

- In the whole figure 18 of 18 hurried readers over six versions stopped at a tank with a lid, and none of six at that tank in the old figure, whose readers all
  stopped at its export panel. On the panel alone the lid was the least clear mark for 2 of 9 readers of the new figure and 2 of 6 of the old one, and all of them
  explained it rightly. The old figure had the same weak spot, hidden behind a worse one. Redrawing the lid between those versions had changed nothing.
- The marks for ease did not show a gain: 4, 4, 4 for the new figure and 4, 4, 4 for the old one. The user, who had asked for better quality, took the new figure at first showing. Report such numbers as
  equal and give the finish as your own view.
- What the reviewer check found in that figure and was right about: an arrow said "ranks" where the bar showed one sublayer, the caption used a symbol that the drawing did not
  have, a heading claimed "only".

`scripts/blind.sh keep` asks about a list of things that must stay true. The idea is from [PaperBanana-Interact](https://arxiv.org/abs/2608.30241): when a figure was
changed over five requests, other systems lost 14 to 23% of the requests they had already met; with one entry per earlier request in every
check it was 10 to 13% (generated images, a model as user and judge). We took the list, not the loop of ten rounds, which is tuned to a model's marks. Our own test, 2026-12-26: three
versions of one overview whose losses were known, ten lines, three readers each (agy at low effort).

- Two or more NO of three found the six main losses: in the first version the fall of the level, one line style with two meanings, an unnamed bar and a format without an arrow; in the
  second the unnamed bar and the format without an arrow, both of which had passed the checks of that day. The third version had no line with two NO.
- A second run gave the same verdict on nine of the ten lines. The tenth, whether two steps merged into one bar can be told apart, got 2/3 and 2/3 in the first run and 3/3 and 1/3 in the
  second for two versions that draw these bars alike, although every reader of that panel (`part`) stopped there. When a line is LOST and nothing it names was changed, ask `part` instead.
- The list was written after the losses were known, so the test shows that a listed loss is found, not that a list would have held it. The fall of the level still got one YES in the
  version where nobody had seen it without words: keep `change` for the claim.
- Nine readers at once at medium effort: seven gave no answer in time. The script asks six at a time at low effort.

Close each finding in one of three ways: fix the drawing, caption, text or data; answer it with the line of the paper
that already does; or tell the user why it stands. Recompute a disputed number from unrounded results before changing
it: a reviewer works from the printed digits, and a rounded table can turn a correct 0.7% into 0.6%; then the caption
says that differences use unrounded values. A fix that adds an element takes out something that is said twice, never a row of
the content list: answering reviewers is how figures get crowded.

A caption that takes back what the picture shows is a finding of its own: of the eleven approved figures whose captions a script could read, none does it
(59 others were not checked), and one of our drafts did.

When the judges disagree, each rules on what it can see: this reviewer on facts, definitions and proof; the cold
readers on words and on what is noticed first; the ranking on drawing; the user on everything else.
