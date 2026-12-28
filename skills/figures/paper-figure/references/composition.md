# How to organise a figure

## The questions behind a good arrangement

Ask them of the [closest contrasting examples](study.md), open at full size. Prefer approved figures that actually face the problem. Then
close them and answer the questions for our own content list. The last column says where to look; the answers are not written
here on purpose: when they were, one draft took its column of numbered sentences, its big middle between two small ends, its tanks
under one line, its gates aligned with the components and its two return paths straight from this page.

| Question | Why it matters | Look at |
| --- | --- | --- |
| What does each direction mean? | A reader who knows what left to right and top to bottom stand for needs fewer labels and arrows | [Learning to learn, Fig. 2](https://arxiv.org/abs/1606.04474), [MuZero, Fig. 1](https://arxiv.org/abs/1911.08265) |
| What stays the same object from start to end? | A change is seen only when the thing that changes is recognised again | [Deep Compression, Fig. 3](https://arxiv.org/abs/1510.00149), [InfLLM, Fig. 1](https://arxiv.org/abs/2402.04617) |
| What does the second copy show that the first did not? | Equal copies spend their area on one fact: "there are many" | [MoE guide, passes](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-mixture-of-experts), [DARTS, Fig. 1](https://arxiv.org/abs/1806.09055) |
| Which relation can alignment carry? | An index that lines up needs no arrow | [LLM in a flash, Fig. 5](https://arxiv.org/abs/2312.11514), [Decision Transformer, Fig. 1](https://arxiv.org/abs/2106.01345) |
| What does the reader already know? | Known parts stay closed, or in the form the reader knows (a product as a product); the new part has to be opened | [MoE guide, zoom](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-mixture-of-experts), [Circuit Tracing](https://transformer-circuits.pub/2025/attribution-graphs/methods.html) |
| Where do the parts meet? | The meeting point is usually the idea | [ProxylessNAS, Fig. 2](https://arxiv.org/abs/1812.00332), [BYOL, Fig. 2](https://arxiv.org/abs/2006.07733) |
| What single instance can be followed? | One case followed through teaches more than a general box | [Seq2Seq reward, Fig. 2](https://arxiv.org/abs/2409.00162), [Toolformer, Fig. 2](https://arxiv.org/abs/2302.04761) |
| What happens once, and what repeats? | The reader must not take a one-time step for part of the loop | [HARL, Fig. 2](https://arxiv.org/abs/2304.09870) |
| What do the words do? | A word that names an object or a state helps the drawing; a sentence that tells a step replaces it | [Deep Compression, Fig. 3](https://arxiv.org/abs/1510.00149), [Gradient Surgery, Fig. 2](https://arxiv.org/abs/2001.06782) |
| What is left out? | Every object that does not serve the sentence takes force from those that do | [Transformer Circuits](https://transformer-circuits.pub/2021/framework/index.html), [MuZero, Fig. 1](https://arxiv.org/abs/1911.08265) |

Of the 20 overview figures approved by 2026-12-24 (`method/joint`, `loop`, `pipeline`), 13 draw an object again after it has changed, 10 hold real
content (words, numbers, a photo, files), 16 do at least one of the two, and one tells its steps in a column of sentences (counted
by eye on 2026-12-25 by the model that wrote this page). The other four are bare diagrams of parts every reader knows. This describes
the approved figures and is no rule: rejected figures were not counted, and one of them did show a change over time.

## What the reader must be able to see

One row of the content list often is one of these claims. The right column is the test of a drawing, not a way to draw it.

| The claim says | Seen with the words covered |
| --- | --- |
| A and B are learned together from one objective | The same signal reaches both, and neither waits for the other |
| changing X changes Y | Which part of Y answers to which part of X |
| one expensive step does the work of many | The one beside the many, at one scale |
| a test decides what stays | The items before the decision, and where the rejected ones were |
| a step happens once | It stands outside what repeats; when it carries the claim, also what it does to its object |
| capacity moves under a fixed total | Who gains, who loses, and that the sum holds |
| ours is simpler | The difference in amount, at one scale |
| one part is frozen, another trained | Which parts are different after the update |
| something is removed | What is gone, at the scale of what stays |
| a new part sits inside a known model | The model is recognised at once, the new part found at once |
| a new signal steers an existing model | Where it enters, and what it changes there |
| several stages reuse one module | That it is the same module |

## Concrete choices

- **Win the glance on purpose.** The protagonist comes first through position, repetition, contrast or the empty space
  around it; size is only one of the ways. Saturated solid fills compete for the first look, so they belong to
  the protagonist, and supporting objects get pale fills or outlines.
- **Show the thing and name it.** Real words, a matrix with its structure, a small worked example say more than a box named after
  them, and a thing with only a symbol beside it says nothing to a reader who has not met the symbol. Of the 23 overviews approved by 2026-12-25, 20 name
  their main parts in plain words (counted by eye by the model that wrote this page). The other three draw what the reader knows by sight: a graph (DARTS),
  a game board and its tree (MuZero), two vectors (Gradient Surgery). In a method figure the sizes and numbers are schematic, and the caption says so; learned or measured values belong to
  a result figure. A shape drawn as a measurement in a result figure uses measured values.
- **Area follows the claim.** Space goes to what the sentence is about. In an overview a one-time step takes less room. When it
  carries the claim it still shows its object before and after, since an arrow to a symbol with its name beside it leaves it undrawn; when it does not, its name is enough.
- One visual variable encodes one relation: continuous shade for a soft gate, filled versus hollow for kept versus
  dropped, texture for frozen. Carry the same cell order into the next matrix so the reader can trace which component
  flows where. A simplified schematic still keeps dimension directions and transposes.
- Steps that need feedback sit close together. An opened part can stand directly under or beside its own object, so that what goes in and what
  comes back are two short arrows (one accepted overview, 2026-12-25, whose long wires along the margin it replaced); other feedback lines run along
  the outer edge. What two feedback lines enclose cannot be reached without crossing one of them: let one arrow leave the whole panel for the next step.
- Every output has a visible path to its next use, and an object that a later stage consumes keeps its colour there.
- A small schematic chart inside a method figure needs no ticks: name its axis in words and call it schematic in the
  caption.
- Quantities are set in serif math italic. The figure must read on a grayscale photocopy.
- The caption carries the title. When the figure is crowded, first do the [label pass](#label-pass), then merge shared
  expressions, and only then change the size. Leave the content in: a drawing emptied to look clean says nothing, and
  neither the number of words nor the share of white separates strong figures from weak ones.

The rows on known models, side signals and reused modules follow
[dong845/paper-figure](https://github.com/dong845/paper-figure), reworded; "this paper's instance, not the textbook one"
in the main steps follows [schematic-figure](https://github.com/lgwrightlab/schematic-figure).

## Label pass

Go through every label of the finished drawing and find the sentence of the caption that says the same.

- The caption says it and the drawing shows it: delete the label, then spread the neighbours over the freed space.
- The caption says it and the drawing alone does not show it: keep the label. Three readers with `blind.sh keep` settle which case it is.
- Only the label says it: keep it.

In one overview (2026-12-28) the user asked for one such note to go, and the pass found a second: when a step
happens and which option it picks, both in the caption. A note saying why a level falls stayed, since none of
three readers saw it fall in the drawing.
