# Learn a design decision from a figure

Run from the paper-figure directory. Start with one question the reader should answer without the caption. Record the intended answer privately. For an audit, first record what you see in the candidate **before** opening the answer, caption, designer notes or example cards. A reviewer who already knows the answer can still trace the marks but cannot supply a blind first impression.

## Find a useful contrast

```sh
python3 scripts/study.py --kind method --task update --approved
python3 scripts/study.py --task choose --kind method/matrix --query block
python3 scripts/study.py --kind plot --task gap --width 3.25 --board /tmp/private-study.png
```

Choose the closest operation. A chart family alone often matches the wrong reading.

| What a reader does | Task |
| --- | --- |
| Follow an object, see it change form, locate a return path, count iterations | `trace`, `transform`, `update`, `repeat` |
| Identify a selection, see a pattern, open one part, work through an instance | `choose`, `structure`, `detail`, `example` |
| Compare peers, follow a sweep, measure a difference, check a boundary | `compare`, `trend`, `gap`, `threshold` |
| Weigh competing objectives, see parts of a total, inspect variation, read exact values | `tradeoff`, `share`, `spread`, `lookup` |

Repeating `--task` requires all tags. For distinct design questions search separately. Use `--query` for English words in the title or notes. The search prefers more matching words, a primary task match, nearby widths (±0.5 in) and documented choices, with one result per link. Inspect the returned papers and panels. An approval applies to that example. Unmarked entries say nothing about rejection. Neither rank nor prevalence measures quality.

Use two informative approaches when available. The private [gallery notes](#private-study-material) include seven illustrated contrasts. Open the crops. Name the first mark, the next place the eye goes, what aligns, the comparison made easier and one condition that breaks the idea. Verify any note against the image. A board normalizes sizes for discovery. Use `scripts/exemplars.py beside` with measured widths for print judgements. A widthless crop supports a compositional observation only. If tags are absent try kind or query alone. With no accessible image, use the paper's accepted figure or [the links](exemplars.md) and state which comparisons were unavailable.

## Practise the distinction

| Reading problem | Two ways to solve it | What would make the choice wrong |
| --- | --- | --- |
| Where does the update land? | ProxylessNAS F2 repeats a drawing and moves the highlighted return. MoCo F2 fixes the query and loss while the source of keys changes. | Alternating steps can resemble different methods. Show timing if the same system does both. |
| Which entries survive? | XAttention F1 aligns coarse and fine coordinates. Wanda F1 holds a numeric example still and changes the comparison set. | A perfect grid hides a partial block. A schematic shade cannot establish a numerical choice. |
| Which reference matters? | AlphaGeometry F2 lets an ordered bar cross a benchmark. GaLore F1 aligns stacked totals against a memory ceiling. | The same rule can be a descriptive average or a hard constraint. Name it and keep the units visible. |
| What changes together? | KVzip F13 repeats aligned strips across tasks. Superposition F9b draws regions on a response surface. | A boundary claims extra information. Show how it was defined or keep the field continuous. |
| What explains the spread? | Artificial Hivemind F9 links bins to concrete responses. RL-Reasoning F6 compares distributions. | Selected cases cannot establish prevalence. Preserve denominators and report how cases were selected. |

## Turn the observation into a new figure

1. **Close the examples.** Name the relation that would still identify this result if every model name disappeared. Sketch the data or mechanism itself first. Put the decisive states on a common baseline, carry the same object across a change or expose a specific exception. Decide which links and distances have scientific meaning.
2. **Compare rough compositions.** For a redesign, render two small monochrome alternatives at the target aspect with the same evidence. Change the reading path, such as tracing one object versus comparing two states at once. Check which makes the answer visible with fewer legend trips, mental subtractions or ambiguous arrows. Reject any that hide a condition, imply interpolation or lose evidence. Keep both roughs private. A local repair needs only the accepted original and one controlled change.
   When the user calls a clear figure plain, look for another idea before another style. Give a separate model the data, the claim and what must not be claimed, but not your drafts, and ask for ten concepts outside the present chart family with the reason each is dropped. Bring its best idea to the same finish as yours before comparing them. In one case (2026-12-28) the accepted idea came this way, after restyled versions of the same chart had not been taken.
3. **Refine the winner.** Let the claim earn the strongest contrast. Temporarily mute titles, frames and emphasis in a proof. Can the geometry still carry its part of the answer? Restore necessary words. Align by visible edges, check the gaps inside and between groups, and inspect the densest tick, last arrowhead and faintest reference at placed size. Repeat in gray. A beautiful close-up can disappear on the page.
4. **Record the choice briefly.** “Keep ___ because the reader can ___. Change ___ where the reader has to ___. Check by asking ___.” Record the rejected option and its cost. For audit, describe the alternative without editing. If both read equally well, preserve the approved design. A memorable feature is a hypothesis unless a separate recall test supports it.

## Figures the user turned down

`turned_down/` beside the gallery directory, when present, holds figures the user rejected or found not good enough, with the
exact words and often a later version. After the first complete draft open `turned_down/sheets/` for its kind and ask of each
remark whether the user could say it of this draft. Fix what fits before showing the draft. The words are evidence of taste. They
give no cause, so do not write a rule from them. When the user turns a figure down, add it as the README there describes.

## Private study material

When available, open `studies/2026-12-26/atlas.pdf` beside the gallery directory for annotated pairs on updates, selection, thresholds, matched comparisons, heatmaps, distributions and tables. The companion `comparison.pdf` shows the cost of a distracting secondary statistic. Use the source crops for detailed inspection.

To extend the private collection, inspect the whole source page including labels, note the source, panel, width and limits, then use `exemplars.py add`. In an existing `reading.tsv` add one row keyed by `kind/file`, tasks in priority order separated by spaces, followed by all three notes (read, transfer, limit) or three empty cells. Run `python3 scripts/study.py --stats`, check coverage and open the new sheet. Record explicit approval only when given. Keep private examples, boards and reader logs out of repositories.
