# How good figures are drawn

Read this at step 2 of the skill, with [relevant examples](study.md) open at full size. For a plot use the questions and the section Plots. [Composition](composition.md) says what to put
where; this page says how each thing is made. `python3 scripts/drawkit.py kit.pdf` renders every part named below in
`code`. Numbers are printed points, the middle half of 49 method figures and 16 plots of the gallery, measured with
`scripts/dissect.py` (2026-12-25). They say what is common, not what is good: 7 of the 49 are approved ones.

## Read the style, not the picture

Style is what stays when the layout changes. Open several figures by the same authors large, not the contact sheet, and run
`dissect.py` on their PDFs when there are any. Answer eight questions in the conversation, one line each, and keep an answer only
when it holds in more than one of them. These answers are the style card.

1. **Material.** What does each object show besides its name: cells with values, a photo, a curve, a sentence, numbers?
2. **Depth.** How do repetition and part-of-whole appear: a stack, a solid, a zoom, a faded twin?
3. **Line.** Weights, colours and heads; which line means what; how lines turn, merge and split; the gap before a box.
4. **Ground.** The colour of the page; which groups stand on a tint, and what that tint tells the reader; what separates groups on bare white.
5. **Colour.** The outlines, and which object has the strongest colour.
6. **Type.** Sizes, faces, and what is set in each.
7. **Air.** What separates the groups when there is no frame; how near a label sits to its object.
8. **The touch.** What makes these figures look made by one person.

The objects of our figure come from its content list. The table below holds ways to build common ones; choose by what the object has
to show, and change the construction to fit. A box that only holds a name is for a module the reader already knows.

## Objects

| Object | How it is made | Seen in |
| --- | --- | --- |
| A matrix | Cells of 3 to 6 pt, 6 to 16 a side, in four or five shades; neighbouring hues (sky, teal, periwinkle) look richer than one hue at several strengths. Real entries when they exist. As texture, cells touch without lines inside one thin dark frame; where the reader counts or follows single cells, a thin line separates them ([XAttention, Fig. 1](https://arxiv.org/abs/2503.16428)). The symbol above or below. `matrix`, `ramp` | [Hyena, Fig. 1](https://arxiv.org/abs/2302.10866), [MoDeGPT, Fig. 2](https://arxiv.org/abs/2408.09632) |
| Rows that are picked, moved or counted | Each row a bar of raised cells with dark cell lines, mostly white with a few dark ones; a picked row slides out of the stack, and a found group stands on a pale ground of its hue. `blocks` | [AlphaTensor-Quantum, Fig. 1](https://www.nature.com/articles/s42256-025-01001-1) |
| A structured matrix | Its structure is the picture: a triangle fading from the diagonal, a staircase on a palest tint, a block pattern outlined on a cream grid with light grey lines | Hyena, [LongLoRA, Fig. 2](https://arxiv.org/abs/2309.12307) |
| What a matrix is made of | A row of stems or a small curve under it, exactly as wide. `stems` | Hyena |
| Kept and removed | The removed part keeps its place and size: thin diagonal lines or bold black bars, flush, without an outline of their own; a part that is only turned down is the same cells at a fifth of the strength. `stripes`, `matrix(keep=)` | [SliceGPT, Fig. 1](https://arxiv.org/abs/2401.15024), MoDeGPT |
| A rule on small numbers | A 3 x 4 grid of one-digit integers, two pale fills for the two fates, a dashed grey frame around what is compared, the formula above, the name below, a smaller italic line for the condition. `numbers` | [Wanda, Fig. 1](https://arxiv.org/abs/2306.11695) |
| A decision map | One cell per decision over the real axes (layer by position), two colours, only the left and bottom axis; the simpler methods as smaller maps beside it | [Mixture-of-Depths, Fig. 1](https://arxiv.org/abs/2404.02258) |
| A score, router or prediction | A histogram of four or five bars without an axis, the chosen bar dark, its value beside the line it drives (`p = 0.65`); one probability against a threshold as a filled track with a tick. `bars`, `gauge` | [Switch, Fig. 2](https://arxiv.org/abs/2101.03961) |
| Many of the same | Two or three copies behind the front one, shifted by 3 to 6 pt and paler each time, numbered 1, 2, N in the fading colour; or overlapping real fields. `cards` | [Brain decoding, Fig. 1](https://www.nature.com/articles/s42256-023-00714-5), [NeuralGCM, Fig. 1](https://www.nature.com/articles/s41586-024-07744-y) |
| A tensor or a factor with depth | Three faces of one hue, light top, full front, dark side; dashed cuts mark the rank. A cube that carries a state gets paler as the state is used up; inactive entries are glass at a fifth of the strength. `slab`, `cube`, `sheet` | [AlphaTensor, Fig. 1 and 2](https://www.nature.com/articles/s41586-022-05172-4), [LMF, Fig. 3](https://arxiv.org/abs/1806.00064) |
| A part opened | Small and in place at the left, two dashed leaders to its corners, the inside on a palest grey ground; type outside is one step larger than inside. `zoom` | [DiT, Fig. 3](https://arxiv.org/abs/2212.09748), Switch, [CRATE, Fig. 1](https://arxiv.org/abs/2306.01129) |
| The designs not chosen | Drawn in full with the same parts, then faded to about 45%. `fade` | DiT |
| An encoder | A trapezoid, pale fill with an outline of the same hue. `trapezoid` | [CLIP, Fig. 1](https://arxiv.org/abs/2103.00020) |
| Data that changes stage by stage | The same picture redrawn after every step (noise to field, tokens merging), modules between them small and pale | [GenCast, Fig. 1](https://www.nature.com/articles/s41586-024-08252-9), [GROVER, Fig. 1](https://www.nature.com/articles/s42256-024-00872-0) |
| A sentence as input | The real tokens, one cell each, the changed token in colour, dropped tokens as dashed grey cells, the number that belongs to a word small beside it. `tokens` | CLIP, [StreamingLLM, Fig. 1](https://arxiv.org/abs/2309.17453) |
| A network, a store, a lookup, a round | The network as its stack of thin layers at full size, one block for one shared network, the slow model wide and the fast one narrow; what one call reads on a white strip on its front; a memory as a cylinder with a layer for each kind or entry; a magnifier on a white disc where something is looked up; rounds over a time axis. `layers`, `store`, `lens`, `disc`, `timeline` | Our own two test figures that the user accepted, 2026-12-25 |
| A size against a limit | The limit as a dashed frame of true area, the stored parts as filled blocks of true area inside it, the same frame again for each setting; an extra cost lies in the free corner, fills it, then sticks out. In PowerPoint `rect`; nine hurried readers of nine gave such a figure 4 or 5, and most paused at the row with the extra block | A small figure of a storage format that the user accepted, 2026-12-25 |
| A quantity set by a level, with a cap | Tanks with walls and a water surface on one level line, solid when dashes mean gradients elsewhere in the figure; a fall is a short arrow in each tank from the old level to the new; the capped one ends at its lid just under the level, never an open tank with air above the lid (read as half empty). `tank` in pptkit | Our own overview that the user accepted, 2026-12-25 |
| An allocation or a budget | All units under one shared level or total, a dotted line for the start; schematic in a method figure, the measured allocation in a result figure | [AdaLoRA, Fig. 3](https://arxiv.org/abs/2303.10512) for the map |

## Lines

- The main line is 0.4 to 0.8 pt, a container 0.8 to 1.2, a cell line 0.35 to 0.5. ICML asks for at least 0.5
  pt, which is the default of the parts. Black, or a grey between `#4D4D4D` and `#999999`.
- Heads are 3 to 6 pt long, four to seven times the line; slender ones with a notched back look finer than triangles.
- **Two kinds of flow, two colours, run side by side.** Thin black for the operation, one bright hue for the gradient, a
  few points apart or bowed in opposite directions ([3D Gaussian Splatting, Fig. 2](https://arxiv.org/abs/2308.04079)).
  With two receivers the gradient takes the colour of what it updates.
- Lines turn with a small round corner. Several lines to one target run as one and split just before it; one source for
  many cells is a rail with a short drop at each. A line ends 2 to 4 pt before the object.
- The words of a relation sit on its line, in its colour.

## Ground

Of the 23 approved overviews (`method/joint`, `loop`, `pipeline`), 15 put every object on the white page and 8 set groups on a tint (counted
by eye on 2026-12-25). Both work; what they have in common is a page that is white or nearly so and a tint that says something.

| Ground | What it tells the reader | Seen in |
| --- | --- | --- |
| Bare white | Nothing, so the objects have to be large and strong; alignment, a hairline or a dashed grey frame without a fill separates the groups | [NeRF, Fig. 2](https://arxiv.org/abs/2003.08934), [Merge, Then Compress, Fig. 2](https://arxiv.org/abs/2310.01334), [HippoRAG, Fig. 1](https://arxiv.org/abs/2405.14831), [Aligner, Fig. 7](https://arxiv.org/abs/2402.02416) |
| One band or card per party | Which objects belong to whom: `#EAEAFF` and `#FFEAEA` for two networks, `#FBE5D6` for the space of answers and `#DDEAF7` for the modules | [BYOL, Fig. 2](https://arxiv.org/abs/2006.07733), [Aligner, Fig. 1](https://arxiv.org/abs/2402.02416), [SWE-agent, Fig. 1](https://arxiv.org/abs/2405.15793) |
| Two zones, dashed outline in the hue | Two worlds, such as a space `#FDF8F4` and the data `#F6FAFD` | [SAE-V, Fig. 1](https://arxiv.org/abs/2502.17514) |
| Grey for the known, a hue for ours | Which part is new: `#F6F6F6` against `#E9F1F9` | [Generative RLHF-V, Fig. 2](https://arxiv.org/abs/2505.18531) |
| Backing behind words only | A name, set off from the drawing: `#E6E6E6` | Merge, Then Compress |
| The whole figure on one faint tint | It is one plate, and white cells stand out on it: `#F7F7F7`, `#F8F8F8` | [Sparse VideoGen2, Fig. 5](https://arxiv.org/abs/2505.18875), [Resist Alignment, Fig. 1](https://arxiv.org/abs/2406.06144) |

A tint that tells nothing is taken away, and a figure that looks empty is not cured by one: it lacks content or its objects are too small.

## Colour

- **Outlines: one way for the whole figure.** Among 48 approved method figures (counted by eye, 2026-12-25) three ways are about equally common: near-black
  (Merge, Then Compress; BLT), the object's own hue (Rho-1; SWE-agent), and none (MoCo; PiSSA). When many pale objects on pale grounds look washed out,
  try near-black at about 0.8 pt as the only change: in the one direct comparison so far the user took it over thin lines in the hue. Layers a few points
  apart keep thinner lines, or they turn into stripes.
- In its own hue, the outline is two or three steps darker: `#DAE8FC` in `#6C8EBF`, `#D5E8D4` in `#82B366`, `#F8CECC` in `#B85450`,
  `#E1D5E7` in `#9673A6`, `#FFE6CC` in `#D79B00`. The paper's own palette goes first; these show the distance.
- The strongest colour goes to what the figure is about: the matrix, the state, the chosen path or the new module.
- Without a palette from the paper: white and charcoal for what is given, one hue for what the method finds or learns, and
  a second hue only for a second role. The same colour returns wherever that thing appears again.
- One hue per role across the figure, its shades for amounts: the label, the line and the cells of that role share it.
- A second branch gets its own hue through and through: card, modules, arrow and symbol.

## Type

- Labels 6 to 9 pt, about 7 in the median; 9 also works with many words ([BLT, Fig. 2](https://arxiv.org/abs/2412.09871),
  [Rho-1, Fig. 2](https://arxiv.org/abs/2404.07965), [SmoothQuant, Fig. 2](https://arxiv.org/abs/2211.10438)); conditions
  and tick labels 6; sub- and superscripts from 4.5 up.
- Three levels are enough. Symbols are serif italic, everything else is in the face of the paper's plots; code and raw
  data may be monospace where the lead does it.
- A label sits 2 to 5 pt from its object, in its colour, and is a noun: "pivot rows", not "we store the pivot rows".
  Beside the labels, each panel may carry one short sentence that says what to see
  ([StreamingLLM, Fig. 1](https://arxiv.org/abs/2309.17453)).
- Print the sizes that explain the mechanism: `32 x 32 x 4`, `d x r`. Learned and measured values stay in result figures.

## Plots

A default plot shows a summary and nothing else. A good one also shows what the summary is made of, or what it means, in
the room the curve leaves free. Choose one of these when it answers the same question as the panel; two in one panel is
already full. Axes, frame, colours of the methods and labels follow [plots by claim](plots.md) and the project's own
rules, which win over anything seen in a reference.

| Beside the summary | How it is made | Seen in |
| --- | --- | --- |
| The thing that was measured | Real outputs at three points of the curve, stacked in its empty corner in thin black frames, each with its setting and score, the true one last; or small pictures on the curve at the step where the event happens | [Sensor reconstruction, Fig. 4](https://www.nature.com/articles/s42256-023-00746-x), [DreamerV3, Fig. 5](https://www.nature.com/articles/s41586-025-08744-2) |
| The task, over each panel | A small drawing of the condition above its bars; three fills, dark, middle and pale; a dashed reference with its name on it | [Centaur, Fig. 3](https://www.nature.com/articles/s41586-025-09215-4) |
| Every member behind the summary | All values as points or hairlines at about a tenth of the strength, the envelope or median as one dark line | [Full-matrix regularization, Fig. 5](https://arxiv.org/abs/1806.02958) |
| The single runs | Three points a little apart on the row of their variant, each with its whisker, sorted by effect, one grey line at the baseline | [AlphaFold, Fig. 4a](https://www.nature.com/articles/s41586-021-03819-2) |
| How many cases stand behind a point | Pale grey bars without an axis at the foot of the panel, the summary number in the corner | [Explanation calibration, Fig. 3](https://www.nature.com/articles/s42256-024-00976-7) |
| The law | Pale points, a dashed black fit, a small right triangle on it with the slope; the rejected exponent the same way in grey | [Superposition scaling, Fig. 6](https://arxiv.org/abs/2505.10465) |
| The quantity as an area | Rectangles under the curve in its hue at a fifth, a dot at each corner, the ticks named by the symbols of the text | [Conformal prediction, Fig. 2](https://arxiv.org/abs/2502.13228) |
| The limit that decides | One dashed line in a warm colour across all bars, named in that colour: the memory of one card | [GaLore, Fig. 1](https://arxiv.org/abs/2403.03507) |
| Which way is good | A short grey arrow with two or three words under the axis, "more imbalance", or an arrow in the axis label | [Change is hard, Fig. 2](https://arxiv.org/abs/2302.12254) |

- **Weights**, measured: data lines 0.8 to 1.5 pt, the stroke used most (axis, grid or data) 0.3 to 0.6, frames and references up to 0.9, grid 0.3 to 0.6 in `#CCCCCC`,
  markers 3 to 4 pt, labels 5.5 to 8.8 pt. A band is the line's colour at a fifth
  ([Loss of plasticity, Fig. 1](https://www.nature.com/articles/s41586-024-07711-7)).
- **Few ticks, round numbers.** Three to five on an axis (1, 5, 10; 50, 2,500, 5,000), and thousands with a comma.
- **An ordered variable is one hue from pale to dark**, its reference grey
  ([Precision scaling, Fig. 2](https://arxiv.org/abs/2411.04330)).
- **Many rows are dots on thin grey rails** in place of bars, names at the left, one panel per quantity (Change is hard).
- **Two levels of panel names**: the shared one over a thin line that spans its panels, the own one below it, and the
  name of a row turned at the right edge (Explanation calibration).
- **A heat map** keeps white gaps of about 1 pt between its cells, prints each value, white on dark, in one hue (AdaLoRA).
- **A second axis is only the same quantity in another unit**, such as sensors below and coverage above.


## A coarse draft, and what cures it

| It looks like this | Because | Cure |
| --- | --- | --- |
| A slide | Labels of 10 pt and more, lines of 1.5 to 2 pt, few large blocks | Labels to 7 or 8, lines to 0.7, and the freed area to content |
| A template | Boxes with names; the drawing would fit any paper | Draw this method's own objects, order and exceptions from the content list |
| Flat | One solid fill per object | Cells, shades, a stack, a solid, a faded twin |
| A form to fill in | Every object is the same white frame with a dark outline, whatever it stands for | Each kind of thing gets its own body: filled cards, a network as a block, a store with coloured layers, a missed item as an empty dashed cell in its place. In one figure this change, with the arrangement kept, took the user from "the finish has to get better" to "not bad" |
| Heavy in the wrong place | The darkest mass is a label box, a frame or an arrow | Pale ground there; the strongest colour on the matrix or state |
| A default plot | Curves and a legend, nothing of what was measured | One row of the plot table: the runs, the outputs, the limit |
| Empty | Parts were deleted until nothing was left to look at | The step or object that is missing from the content list, or a small worked example |
| A barcode | Neighbouring thin strips each in their own strength | Colour by position or level, so that areas form |
| Restless | Frames inside frames, a hue per box | Group by air, or by a ground that tells something; a hue only for a role |

The measured line palettes and the list of parts were checked against
[CVPR-Figure](https://github.com/ChizkiyahuOhayon/CVPR-Figure),
[schematic-figure](https://github.com/lgwrightlab/schematic-figure) and FigGenie (all MIT), whose own measurements agree:
FigGenie finds a median connector of 0.72 pt and container titles of 7.3 pt in systems papers.
