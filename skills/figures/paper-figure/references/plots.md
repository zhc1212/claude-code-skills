# Choosing and building a plot

Start with the [reader's comparison](study.md). If one of these compositions fits, adapt its function from `scripts/plots/gallery.py` (with
`figkit.py` beside it) and feed it the real source. `python3 scripts/plots/gallery.py OUT_DIR` renders all eight;
their data is synthetic.

| The claim says | Function | What carries it |
| --- | --- | --- |
| the winner or the sign flips | `crossing` | open and filled markers, named regions either side of a tie band |
| one method is better before a stage, another after it | plain bars, no function yet | the measured values, one panel per stage with its own axis, the same colours in both, the value on each bar |
| an advantage grows along a variable | `gap_curve` | both curves, the gap shaded, one arrow with its size where it is read |
| ours wins in most settings | `paired_diff` | one signed difference per setting, sorted, the count on the plot |
| a quantity moves along an index (layer, step, position) | `index_shift` | the change summed from the start (sign readable in greyscale) and its summary |
| a total falls because one part shrinks | `stacked_focus` | the shrinking part on the baseline in the stress colour, the rest grey |
| a law or theory holds | `fit_slope` | markers for data, a dark dashed fit, the exponent on the plot |
| best on two metrics at once | `tradeoff` | names beside the points, one coloured mark, the good corner named |
| more of one variable helps | `ordered_sweep` | one hue from light to dark, values named at the line ends |

The functions give the arrangement and the sizes. What makes the plot worth looking at is what stands beside the summary:
the single runs, the thing measured, the limit that decides ([the plot table](craft.md#plots)).

**Two things happen together instead of one after the other, and that saves time.** No function yet; one accepted figure (2026-12-28) carries it so: one time axis, for each method a lane per thing, a dot per fixed amount of work,
dots joined where one step does both, and a dashed line from the end of ours through the other rows. Its first versions had lane names repeated at the left, a legend and four equal rows, and 3 of 9 hurried readers
stated the claim. With the words on the lanes, ours larger on a pale band and the dashed line, 18 of 18 did. The changes came together, so none is proven alone.

A claim outside the table: name the two things the reader compares and put them on one common scale, adjacent.
Several numbers with nothing to see between them are a table or a sentence.

### Three questions before the drawing is finished

- **What must a reader learn before the first mark makes sense?** Write the list: each new quantity, sign rule and line meaning. Plot the value that the text reports, so that the list shrinks to "lower is better".
  One claim (2026-12-28) was that a method starts ahead and is overtaken. Drawn as a signed lead in percent, nine lines on one scale, it was turned down as something no reviewer would understand. The measured values as bars, before and after, were chosen.
- **Could it have come out against us?** Some geometry grants the result for any data. Stage times drawn as the sides of a triangle always make the direct method the shortest, so a reviewer can discount the picture. Use a common axis on which ours could have lost.
- **Was every stretch measured?** A stage without measurements stays an empty lane or a labelled box. A line at an assigned value reads as data, even when the caption explains it.

### Decisions under constraints

- First mark the feasible set. Keep the threshold and inequality together where possible. Distinguish a measured option, an acceptable region and a comparison with another option.
- Name each operand of a saving or loss. A margin to a limit, a change from a control and a step to the next option are different. If the text names one comparison, put its evidence next to the relevant marks. Give secondary arithmetic to the caption.
- For several plausible comparisons, make exact pairs easy to scan in a consistent order. Try short single-line labels or aligned rows at the actual width. Do not fill an empty quadrant just because a summary fits. Compare the proof with that annotation hidden. Check the nearest miss as well as the baseline. If neither is viable, say so.
- A joint feasible region makes simultaneous constraints visible at once. Aligned rows make repeated exact lookups easier but can make the reader combine opposite inequalities. Choose by the primary task. When limits face opposite ways, label each acceptable side and check that the closest failure is still obvious.
- If a repeated unit eats the space needed for alignment, move it to an unambiguous header or axis. Never trade a missing operand or an unreadable unit for tidiness.

Use `save(fig, path)` to catch legends covering data, bar endpoints beyond the axis and content leaving the page.
Check the exported PDF as well. A bar can stop at the spine while its printed total still fits on the page.

## Refreshing results

1. Identify the approved source, run selection rule, sample, units, denominator and exclusions. For a retest, keep
   the original result and changed conditions available for comparison. Flag unresolved choices before switching runs.
2. Recompute differences and totals from unrounded data when available. Check any independently rounded groups
   against the original total. Distinguish a layer's percentage retained from its share of a budget, and a theoretical
   cost from the stored value after a fallback.
3. Update the script, figure, caption, tables and citing text together. Name the split and scale. If results are
   sampled at intervals, identify the first observed lead and avoid inferring the exact crossing from a line.
4. Refit limits to stacked endpoints and leave room for labels. Check zeros, the longest bar, exceptions to the
   takeaway and paired panels at print size. Compare translucent fills in grayscale and keep a second visible cue.

## Default style

A paper's accepted plots or the user's wishes set the style. Without them every plot uses `style()` and `figure()` from
`scripts/plots/figkit.py` unchanged: Times New Roman, a frame on all four sides, a light grid along the value, blue for
ours (`ACCENT`, `ramp` for an ordered variable), black and greys for the rest, and dark red (`STRESS`) for the one thing
stressed. An example from the gallery lends its composition. Its font, frame and colours stay behind. Two versions of
one plot share the style, so that a reader compares the design.

## Starting points for the templates

- **Ordinary axes.** Ticks, an axis label with its unit, a light grid along the value, regular weight, and four spines with
  a framed legend (at least 28 of 42 award and efficiency papers, 2026-12-22). Only the left and bottom spines when the
  project draws them so, then in all its plots. Bars or
  dumbbells without axes, a slide title and bold numbers all together read as an infographic, whatever the palette.
- **The claim opens the caption**; it may also stand over the panel as its title when the project has no rule against it
  ([Scaling laws, Fig. 2](https://arxiv.org/abs/2001.08361)). Panel names go below the panels (`subcaptions`). Print a value where the reader needs exact lookup, where rounding hides a decision or when the text quotes it. Compute every label, including counts, from the data.
- **Without a palette from the paper, ours is blue, from light to dark for an ordered variable; the compared methods are black and greys; dark red
  stresses one thing per figure**, such as a cost that vanishes.
- **Words are black, greys are neutral; colour is for marks.**
- **One variable, one channel.** Method, setting, seed and time each get their own: hue, lightness, marker, dash,
  position or panel. Position is read most accurately, so the compared quantity gets it.
- **Label in place.** Names sit at line ends, beside points or on rows; `end_labels` spreads labels that would touch.
  Use a shared legend where repeated labels compete with the data. Test a crowded crossing and the most isolated point before deciding.
- **Zero stays visible** for bars and signed differences. To magnify a small difference, plot the difference if the text reports it in that unit, and otherwise give the close values their own panel.
- **One scale for one quantity.** Panels that a reader compares have the same limits; when one is magnified, a bracket
  or the words on the axis say by how much. Where every comparison stays inside its panel, each panel has its own limits and prints its values. Points stay 3 to 5% of the axis away from the spines.
- **A fixed total gets its reference.** Where a budget is only redistributed, draw the uniform or zero line and label
  every group, the one in the middle too: a reader checks that the changes cancel.
- **Outer labels only.** Small multiples carry tick labels on the left column and the bottom row, and one shared label
  per axis.
- **Shared rows or axes across panels** when the panels describe the same settings; say on the plot when a panel
  covers only some of them.
- **Width from the venue** (`WIDTH` in `figkit.py`), included at `width=\linewidth` or `\textwidth` with no scaling.

Chart advice elsewhere (`figure-designer`'s chart table, `nature-figure`'s `design-theory.md` and `chart-types.md`)
is written for other canvases; take only what agrees with this page.
