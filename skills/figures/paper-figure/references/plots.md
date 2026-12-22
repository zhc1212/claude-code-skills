# Choosing and building a plot

Pick the composition by what the claim says, then copy its function from `scripts/plots/gallery.py` (with
`figkit.py` beside it) and feed it the real source. `python3 scripts/plots/gallery.py OUT_DIR` renders all eight;
their data is synthetic.

| The claim says | Function | What carries it |
| --- | --- | --- |
| the winner or the sign flips | `crossing` | named regions either side of a tie band; pairs that do not flip in grey |
| an advantage grows along a variable | `gap_curve` | both curves, the gap shaded, one arrow with its size where it is read |
| ours wins in most settings | `paired_diff` | one signed difference per setting, sorted, the count on the plot |
| a quantity moves along an index (layer, step, position) | `index_shift` | a signed strip per setting and its summary on the same rows |
| a total falls because one part shrinks | `stacked_focus` | the shrinking part on the baseline in the accent, the rest grey |
| a law or theory holds | `fit_slope` | markers for data, a dark dashed fit, the exponent on the plot |
| best on two metrics at once | `tradeoff` | names beside the points, one coloured mark, the good corner named |
| more of one variable helps | `ordered_sweep` | one hue from light to dark, values named at the line ends |

A claim outside the table: name the two things the reader compares and put them on one common scale, adjacent.
Several numbers with nothing to see between them are a table or a sentence.

## Rules the templates follow

- **The accent goes to the subject of the claim.** Often that is our method; when the claim is about a cost that
  vanishes, it is that cost. Everything else is grey, or one other hue family when the reader compares named methods.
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
