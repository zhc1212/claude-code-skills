# Choosing a reader check

Use these commands from the installed skill directory with absolute input and output paths. A new reader sees only the picture and the relevant prompt. Use fresh isolated readers if the CLI is unavailable. Separate the first look, the careful read, and the contextual review. An author who knows the intended answer cannot supply an independent reading. Record which version, mode and reader were used. Without a reader, report the gap and complete the available manual checks.

| Question | Command | Evidence to inspect |
| --- | --- | --- |
| Does it say what the paper claims? | `scripts/blind.sh read OUT FIG.pdf` | First sentence, both halves of the claim, updates, repetition, and guesses. For a plot compare with the first sentence of its caption. |
| Does attention go to the right place? | `scripts/blind.sh glance OUT NEW.pdf OLD.pdf` | Three small-image readings per version. Compare the gist and where each reader stops. A repeated disadvantage against an approved version calls for a revision. |
| Which version solves the same task at print size? | `bash scripts/blind.sh pair OUT QUESTION.txt A.pdf B.pdf` | Two readers see both versions in opposite orders on equal canvases. Check answers and evidence before preferences. |
| How do compositions compare at equal image width? | `scripts/blind.sh rank OUT NEW.pdf OLD.pdf REF.png` | Three shuffled comparisons. Read the reasons and use the per-reader keys to recover identities. |
| Is a mechanism actually visible? | `scripts/blind.sh mute OUT FIG.pdf FIG.pdf` | Two readings with live text removed. Compare the shapes seen with the essential steps. Inspect the image for leftover outlined or raster letters and missing mathematical operators before interpreting a failure. |
| Can the reader see the direction of change? | `scripts/blind.sh change OUT NEW.pdf@0,0,0.8,0.45 OLD.pdf@0,0,0.8,0.45` | Three readings per crop without words. Ask what moves, from where to where. Normalized bounds are left, top, right, bottom. Choose the actual bounds in each version. |
| What is ambiguous in one panel? | `scripts/blind.sh part OUT FIG.pdf@0.8,0,1,1` | Three readings of a crop with words. Check the old panel too when a repair seems to uncover a new problem. |
| Did the repair drop something? | `scripts/blind.sh keep OUT fig.keep NEW.pdf OLD.pdf` | Each statement is checked separately. A majority of NO marks a loss. Review the cited evidence. A loss in the old version alone can be the very defect the repair fixed. |
| Does the caption agree? | `scripts/blind.sh review OUT MAIN.tex fig:label=FIG.pdf` | Compare the caption and citing paragraphs with the drawing. Check the extracted context. Resolve findings using the original source, data and [reviewer questions](reviewer.md). |

## Compare two designs

Write one neutral task in QUESTION.txt, e.g. “Where does the second pass send its update, and what stays fixed?” For ambiguous trade-offs, ask separately about each plausible reference point. Preserve the initial answers. A new question after seeing results is a follow-up. Keep answers, version names and preferences out of the question. Use the PDFs at placed size, or specify `FILE@INCHES`. Check that the art itself does not leak version names. Only the two images and prompt go to each reader. Use a separate single-image read for unprompted comprehension.

For local readers, `python3 scripts/exemplars.py pair IMAGES A.pdf B.pdf > orders.txt` supplies two numbered directories. Give each fresh reader the pictures in its directory in numeric order, `scripts/blind_pair.txt` and the question. Save the corresponding line of orders.txt privately in `RUN/1/key.txt` and `RUN/2/key.txt`, and each answer in its own `reply.md`. Decode with `python3 scripts/pair_tally.py RUN`.

Verify the actual answers first. If a preferred version causes a factual error, correct it or keep the sound one. DISAGREE can signal an order effect. UNCLEAR means insufficient evidence. A tie gives no reason to displace an accepted version. Compare the detours and concrete marks, then isolate a disputed panel if needed. Normalized rank images support only a composition comparison.

## Interpret the result

- **Count the readers who state the claim.** Sort each GIST of a glance into the claim ("doing both together saves time"), only the topic ("four methods are compared") or wrong. When most name only the topic, the figure is not ready, even with clean checks. EASE does not show this: in one cost figure (2026-12-28) all 63 readings over the drafts gave 4 or 5, also where nobody stated the claim.
- **Answer every repeated stumble before install.** A LOST line shared by half the readers or more, and every LOST of a keep list, is repaired when it is layout or encoding. When it is a term the paper defines, or the repair costs more than it gives, tell the user which one stays and why.
- **For a comparison of measured values, ask the question itself.** The GIST count did not separate the drafts of one before/after plot (2026-12-28): 1 of 6 for the version the user turned down, 0 of 6 for the bars the user chose, since readers name the topic. With "which is better before, which after?" in `pair`, both readers preferred the bars. A compact table beat the bars on the same question, so `pair` does not replace the user's choice.
- **Give a rate only from six readers or more, all batches added up.** One unchanged figure there got 1 of 3, then 3 of 3 twice. For six readings of one figure pass the file twice to `glance`.
- Use a cold read and a contextual review for the final figure. Add glance for salience or layout, mute for a visual mechanism, change for movement, part for ambiguous panels and keep for revisions. For unrelated plots one common style and reference can serve the paper. Use a reader for each distinct claim.
- A correct retelling can come entirely from the labels. If a reader can repeat the words but cannot identify the two states, trace the same object across both. If the reader can identify the change but cannot explain it, clarify the condition or cause. If the cause is obvious only with the caption, decide whether it belongs in the figure.
- Inspect the reason for each NO. If unchanged artwork receives contradictory votes, isolate the panel and verify it manually before editing. Record the stopping condition before another repair. Preserve the stronger version and stop if an iteration adds clutter without correcting a specific misreading. Show at most two finished alternatives.
- Check changes against the final export. Treat a pure line-weight or shade change as a reason to recheck print visibility. Repeat semantic checks for new words or shapes, especially if a directional cue or intermediate state changed.
- Reader scores and rankings are diagnostic. Multiple runs of a single model are correlated. A checklist written after a failure can demonstrate detection, but says little about whether the original process would have prevented it. To evaluate generalization, set expectations on unrelated unseen examples before inspecting the output.

## Execution

`blind.sh` uses Codex by default. Set `READER=agy` for the configured Antigravity reader. Only use a service authorized for the material. Avoid sharing unpublished inputs outside the permitted environment. The output directory contains private logs, prompts, replies and the image key.

A missing or failed reader yields **INCOMPLETE** with exit 2. For `keep` each nonempty line needs three valid votes per image. Duplicate, missing or out-of-range answers invalidate the affected tally. On a complete tally exit 1 signals a loss on the **first** image. Put the candidate first. Check diagnostics for command errors before interpreting a nonzero status. An exit of 0 says only that the checks ran and no candidate majority loss was recorded. Treat command errors, unavailable readers and partial replies as missing evidence. Never turn an unanswered check into a pass.

Local checks run with `python3 -m unittest discover -s tests -v`. The reader stubs exercise success and failure without contacting any service. Geometry tests require the sibling nature-figure collision script.
