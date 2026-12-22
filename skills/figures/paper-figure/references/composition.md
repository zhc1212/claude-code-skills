# Choosing a composition from published figures

Look at the page thumbnail first and find where the eye lands, then view the figure at full size and restate the
reading order. With the text stripped away, the figure should still tell the reader which objects are compared,
what is kept and what changes. Pick the device that fits the current task; do not copy one figure's decoration.

## Index of original figures

The observations below come from the original figures. The links are references only; the figures stay at their
source. An author homepage or a preprint does not by itself mean the paper was accepted at a venue.

| Relation to explain | Original figure | Transferable device |
| --- | --- | --- |
| Two information streams merge into one operation | [SAE-FD Fig. 1](https://arxiv.org/pdf/2605.25525#page=4) | Two stacked blocks on the left, the shared operation full-height on the right; leave clear channels where lines cross regions. |
| One object changes across stages | [SLIM Fig. 1](https://arxiv.org/pdf/2605.10831#page=3) | Align the structure at both ends, highlight the selected and edited layers in the same position, and give the more complex middle step more width. |
| Each stage has a different internal structure | [IRDS Fig. 1](https://arxiv.org/pdf/2605.28247#page=4) | Region colour handles navigation; matrices, geometry and selection each get a fitting local graphic instead of repeated text boxes. |
| Frozen versus learned | [PiSSA Fig. 1](https://arxiv.org/pdf/2404.02948#page=2) | Align inputs and outputs with the matrix shapes; add texture, arrows or direct labels to any state that colour alone carries. |
| How capacity is allocated across components | [AWQ Fig. 2](https://arxiv.org/pdf/2306.00978#page=3), [SliceGPT Fig. 1](https://proceedings.iclr.cc/paper_files/paper/2024/file/316648eb8b4ffb6010f531b07848c300-Paper-Conference.pdf#page=2) | Repeat one coordinate frame and highlight the rows, columns or channels that change, so both the removed and the kept parts can be located. |
| Storage layout or memory-access loop | [FlashAttention Fig. 1](https://arxiv.org/pdf/2205.14135#page=2), [PagedAttention Fig. 6](https://arxiv.org/pdf/2309.06180#page=6) | Connect the repeated operation directly to matrix blocks and real addresses, and carry one traceable component through the transformation. |

[Mingxu Zhang's paper page](https://bio.mingxuz.com/) is a good source of candidate method figures, and
`mingxu-figure-style` distils that look. By task, also see the private exemplar crops in
`~/.claude/reference/figure-exemplars/` when present, and `figure-audit/references/top-venue.md`. New references
from the user take priority.

## Concrete choices

- Let region size reflect reading load. Steps that need feedback sit close together, and feedback lines run along
  the outer edge. Post-processing branches off the training loop with a clear target, so it does not read as a
  per-step operation.
- One visual variable encodes one relation. For example, continuous shade for a soft gate, filled versus hollow
  for kept versus dropped, texture for frozen. Carry the same cell order into the next matrix so the reader can
  trace which component flows where. A simplified schematic still keeps dimension directions and transposes.
- Choose the look with the user, then hold it through the figure. *Plain*: objects on white, grouped by alignment
  and whitespace, "(a)" letters, the typeface of the paper's plots. *Hand-drawn* (Mingxu Zhang's method figures):
  numbered badges, one 1.5 pt coloured outline and pale header per stage, a rounded handwritten face in the stage's ink for labels;
  build it with `mingxu-figure-style`, whose `scripts/pen_strokes.py` turns a slide's lines into pen strokes. A figure that already has a look keeps it when revised.
- The main object is the largest thing on the canvas: the matrix, gate or loop the method changes, drawn once and
  reused. Supporting steps are smaller and lighter.
- Every output has a visible path to its next use. An object that a later stage consumes keeps its colour and size
  there and is connected to it.
- Quantities are set in serif math italic in either look. The figure must read on a grayscale photocopy.
- The caption carries the title. View the figure at the paper's real width: the key arrows and objects should
  stand out more than decorative borders. If it is crowded, first delete repeated explanations, then merge shared
  expressions, and only then change the size.
