# Editable sources and print export

## PowerPoint

1. Take the target width from the paper. `scripts/pptkit.py` takes sizes in printed points and draws on a canvas 2.4 times as large (9 pt in print is
   21.6 pt in PowerPoint); `Slide(w, h, deck=, slide=)` redraws one slide of an existing deck and leaves the others as they are. By hand, scale text,
   line widths, spacing and arrowheads by the same factor.
   When figures of different heights share one canvas, crop only the top and bottom margins and keep every
   slide's horizontal scale.
2. Use native text, rectangles, polylines, paths, matrix cells and groups. Name the movable objects, for example
   "frozen factors", "shared scale", "weight export". Group each annotation with its matrix and keep cross-group
   return paths separate. Keep text editable; never lay transparent text over a picture.
3. In pptkit, `s.g("Tank Q")` before the shapes and `s.g()` after them make a group; grouping changes no pixel, so do it before the hand-over. In plain
   python-pptx, `add_group_shape` groups objects already drawn. Mixing groups with `turbo_add_enabled` can
   produce duplicate `p:cNvPr` ids, so leave that option off. For a newly built native deck run
   `python3 scripts/check_pptx.py figures.pptx` (from this skill's directory, or with the script's absolute path).
   It reports text, shapes, pictures, duplicate ids and groups per slide; it is a structural check only.
4. Export the PDF with PowerPoint or a local LibreOffice Impress; pptkit's `render` does the latter in about three seconds, at the exact page size and with
   its own user profile, so a running Office instance is not disturbed. Record the renderer, and check font substitution, borders,
   sub- and superscripts, connector ends and arrowheads. Never describe another renderer's output as verified in
   the PowerPoint client.
5. A vector crop can place the page content on an exact target PDF page. Use the true outer bounds and leave room
   for strokes and arrow tips. Do not edit the PDF version number by hand. Check legibility with `pdffonts`,
   `pdfimages -list` and a PDF render. For an anonymous submission, check author properties, the title kept from an older file, external links and
   embedded paths. Place the final figure in the manuscript and check its printed font sizes and line widths.

## Figma

When the editor is available, keep native layers, groups and text. When delivering SVG, keep groups and text
elements, say which paths are editable, and check whether text was converted to outlines on import. If no Figma
document was actually created, call the deliverable an importable SVG.
