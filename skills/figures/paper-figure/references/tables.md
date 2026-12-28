# Building a comparison table

A table answers "how much, for whom, under what condition". When the reader should see a shape (a crossing, a growing
gap), draw a [plot](plots.md); when only two or three numbers matter, write a sentence.

## Layout

- **Group by the experimental unit**: the model or dataset is the group heading, its metrics sit under it, and the
  methods are the rows. The numbers to be compared then stand directly above each other.
- **One idea per column.** Every property that sets the method apart gets its own column, so that a check mark or a
  missing one can be read alone; two properties behind one mark cannot be verified.
- **Align on the decimal point**, with the same number of decimals in a column. The unit and the better direction (↑, ↓)
  are in the heading, never in the cells.
- **Two marks, two meanings.** A pale band marks the row of our method; bold marks the best value and underline the
  second best, whoever holds them. The uncompressed or upper-bound row is grey and takes part in neither.
- **Rules**: three horizontal ones (`booktabs`) and a thin one under each group heading; whitespace separates the
  groups. Space the groups with `@{\hspace{1em}}` or `\addlinespace`, not with vertical lines.
- **Definitions go below the table** as short notes; the caption opens with the finding in a full sentence and then
  says the conditions that hold for every row.

What published tables add, one of them per table:

| Addition | How it is made | Seen in |
| --- | --- | --- |
| The spread | `±0.08` one size smaller and grey, straight after the value, so that the values still line up | [OGB, Table 4](https://arxiv.org/abs/2005.00687) |
| A picture of the condition | A small plot of it (a distribution, a mask) in the first column, as high as its block of rows | [Rank-N-Contrast, Table 5](https://arxiv.org/abs/2210.01189) |
| The gain | A last line or a small second line in one colour with its sign, computed by the script | [BoDA, Table 9](https://arxiv.org/abs/2203.09513) |
| The column that carries the claim | A palest grey ground through header and body | Rank-N-Contrast |
| Two families of methods | Their names turned at the left edge, a thin rule between them | [DiffPool, Table 1](https://arxiv.org/abs/1806.08804) |
| Winners that move from row to row | The best cell of each row on a palest tint of the accent, bold | [MAUVE, Table 3](https://arxiv.org/abs/2102.01454) |

```latex
% preamble: \usepackage{siunitx} \sisetup{detect-all, mode=text}
\begin{tabular}{l S[table-format=2.2] S[table-format=2.2] @{\hspace{1em}} S[table-format=2.2] S[table-format=2.2]}
\toprule
 & \multicolumn{2}{c}{Model A} & \multicolumn{2}{c}{Model B} \\
\cmidrule(lr){2-3}\cmidrule(lr){4-5}
Method & {PPL $\downarrow$} & {Acc $\uparrow$} & {PPL $\downarrow$} & {Acc $\uparrow$} \\
\midrule
\color{gray} Dense & \color{gray} 5.10 & \color{gray} 70.20 & \color{gray} 6.10 & \color{gray} 68.90 \\
Baseline & 9.80 & 61.40 & 11.20 & 58.00 \\
\rowcolor{blue!7} Ours & \bfseries 8.10 & \bfseries 64.70 & \bfseries 9.30 & \bfseries 61.50 \\
\bottomrule
\end{tabular}
```

Compiled under ICML 2027 with siunitx 3.0 (2026-12-25): the `\sisetup` line sets the digits in the typeface of the text and keeps `\bfseries`;
without it the bold was lost. No `@{}` at the two ends, or the band sticks out past the rules.

## Check before handing over

1. Generate the body with a script from the results file, best and second-best marks included. Then recompute every
   winner, count, average and difference that the caption or the text quotes from the same file.
2. Compare like with like: the same budget, data, seed policy and evaluation code in a block. A row that differs says so
   in a note.
3. Mark missing, not applicable and failed runs differently, and never as zero.
4. Render the page at its real size: text at 7 pt or more, no scaling with `\resizebox`, and no column that runs into
   the margin. Read it once in grayscale: the band must not hide the bold digits.
