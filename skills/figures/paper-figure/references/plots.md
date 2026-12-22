# Choosing and building a plot

Pick the composition by what the claim says, then copy its function from `scripts/plots/gallery.py` (with
`figkit.py` beside it) and feed it the real source. `python3 scripts/plots/gallery.py OUT_DIR` renders all eight;
their data is synthetic.

| The claim says | Function | What carries it |
| --- | --- | --- |
| the winner or the sign flips | `crossing` | open and filled markers, named regions either side of a tie band |
| an advantage grows along a variable | `gap_curve` | both curves, the gap shaded, one arrow with its size where it is read |
| ours wins in most settings | `paired_diff` | one signed difference per setting, sorted, the count on the plot |
| a quantity moves along an index (layer, step, position) | `index_shift` | the change summed from the start (sign readable in greyscale) and its summary |
| a total falls because one part shrinks | `stacked_focus` | the shrinking part on the baseline in the stress colour, the rest grey |
| a law or theory holds | `fit_slope` | markers for data, a dark dashed fit, the exponent on the plot |
| best on two metrics at once | `tradeoff` | names beside the points, one coloured mark, the good corner named |
| more of one variable helps | `ordered_sweep` | one hue from light to dark, values named at the line ends |

A claim outside the table: name the two things the reader compares and put them on one common scale, adjacent.
Several numbers with nothing to see between them are a table or a sentence.

Write every figure with `save(fig, path)`: it stops when a legend covers data or something runs off the page. Free the
room by raising the axis limit above the data; an opaque legend over a bar looks like a missing bar.

## Rules the templates follow

- **Ordinary axes.** Four spines, ticks, an axis label with its unit, a light grid along the value, a framed legend,
  regular weight. At least 28 of 42 award and efficiency papers with data plots frame them (2026-12-22). Bars or
  dumbbells floating without axes, slide titles and bold numbers read as an infographic, whatever the palette.
- **The claim opens the caption**, and panel names go below the panels (`subcaptions`). Print a number on a mark only
  when the text quotes it.
- **Ours is blue, from light to dark for an ordered variable; the compared methods are black and greys; vermilion
  stresses one thing per figure**, such as a cost that vanishes.
- **Words are black, greys are neutral; colour is for marks.** Slate or navy text and muted navy, terracotta and teal
  marks read as generated (measured against 49 award and LLM-efficiency papers, 2026-12-22).
- **One variable, one channel.** Method, setting, seed and time each get their own: hue, lightness, marker, dash,
  position or panel. Position is read most accurately, so the compared quantity gets it.
- **Label in place.** Names sit at line ends, beside points or on rows; `end_labels` spreads labels that would touch.
  A legend is for five or more series, or for one strip shared by many panels.
- **Zero stays visible** for bars and signed differences. To magnify a small difference, plot the difference.
- **Shared rows or axes across panels** when the panels describe the same settings; say on the plot when a panel
  covers only some of them.
- **Width from the venue** (`WIDTH` in `figkit.py`), included at `width=\linewidth` or `\textwidth` with no scaling.

Chart advice elsewhere (`figure-designer`'s chart table, `nature-figure`'s `design-theory.md` and `chart-types.md`)
is written for other canvases; take only what agrees with this page.
