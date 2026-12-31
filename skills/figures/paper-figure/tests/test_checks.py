"""Local regression checks. Reader stubs never contact a service."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import fitz
from PIL import Image

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


class Checks(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def run_script(self, name, *args, env=None, code=0):
        proc = subprocess.run(
            [
                "bash" if str(name).endswith(".sh") else sys.executable,
                str(SCRIPTS / name),
                *args,
            ],
            cwd=self.root,
            env={**os.environ, **(env or {})},
            capture_output=True,
            text=True,
            timeout=45,
        )
        self.assertEqual(proc.returncode, code, proc.stdout + proc.stderr)
        return proc.stdout + proc.stderr

    def test_failed_reader_is_incomplete(self):
        Image.new("RGB", (40, 20)).save(self.root / "input.png")
        (self.root / "items").write_text("One\n\nTwo\n")
        out = self.run_script(
            "blind.sh",
            "keep",
            "out",
            "items",
            "input.png",
            env={"READER": "agy", "AGY": "/bin/false"},
            code=2,
        )
        self.assertIn("0/0 INCOMPLETE", out)
        self.assertNotIn("Traceback", out)

    def test_reader_success_and_blank_lines(self):
        Image.new("RGB", (40, 20)).save(self.root / "input.png")
        (self.root / "items").write_text("One\n  \nTwo\n")
        stub = self.root / "stub"
        reply = json.dumps({"response": "1 | YES | first\n2 | YES | second"})
        stub.write_text("#!/bin/sh\nprintf %s '" + reply + "'\n")
        stub.chmod(0o700)
        out = self.run_script(
            "blind.sh",
            "keep",
            "out",
            "items",
            "input.png",
            env={"READER": "agy", "AGY": str(stub)},
        )
        self.assertEqual(out.count("3/3"), 2)
        self.assertIn("2. Two", next(self.root.glob("out/*/1/ask.txt")).read_text())

    def test_nonzero_reader_cannot_leave_a_passing_reply(self):
        Image.new("RGB", (40, 20)).save(self.root / "input.png")
        stub = self.root / "codex"
        stub.write_text(
            '#!/bin/sh\nwhile [ "$#" -gt 1 ]; do\n'
            '  if [ "$1" = -o ]; then echo partial > "$2"; exit 1; fi\n'
            "  shift\ndone\nexit 2\n"
        )
        stub.chmod(0o700)
        out = self.run_script(
            "blind.sh",
            "read",
            "out",
            "input.png",
            env={"READER": "codex", "PATH": f"{self.root}:{os.environ['PATH']}"},
            code=2,
        )
        self.assertIn("INCOMPLETE", out)
        self.assertFalse(list(self.root.glob("out/*/1/reply.md")))
        self.assertEqual(
            next(self.root.glob("out/*/1/partial.md")).read_text(), "partial\n"
        )

    def test_votes(self):
        (self.root / "items").write_text("one\ntwo\n")
        yes = "1 | YES | shown\n2 | YES | present"
        no = "1 | NO | absent\n2 | YES | shown"
        for i in range(1, 7):
            d = self.root / str(i)
            d.mkdir()
            (d / "reply.md").write_text(yes if i < 4 else no)

        def tally(code):
            return self.run_script(
                "keep_tally.py", ".", "items", "new", "old", code=code
            )

        self.assertIn("LOST", tally(0))  # old losses do not veto a repair
        for i in (1, 2):
            (self.root / str(i) / "reply.md").write_text(no)
        self.assertIn("LOST", tally(1))
        for bad in (
            "",
            "1 | YES | only",
            "1 | YES or NO | ?\n2 | YES | ok",
            yes + "\n2 | NO | conflict",
        ):
            (self.root / "3/reply.md").write_text(bad)
            self.assertIn("INCOMPLETE", tally(2))

    def test_minimum_includes_single_subscript(self):
        with fitz.open() as doc:
            page = doc.new_page(width=100, height=40)
            page.insert_text((10, 20), "Rank", fontsize=8)
            page.insert_text((29, 22), "j", fontsize=5)
            doc.save(self.root / "sizes.pdf")
        out = self.run_script("dissect.py", "out", "sizes.pdf")
        self.assertRegex(out, r"smallest text\s+5\.0 pt")

    def test_gallery_fallback_and_override(self):
        script = self.root / "install/skills/paper-figure/scripts/exemplars.py"
        script.parent.mkdir(parents=True)
        shutil.copyfile(SCRIPTS / "exemplars.py", script)
        gallery = self.root / "install/reference/figure-exemplars/gallery"
        env = {"HOME": str(self.root / "home"), "FIGURE_GALLERY": ""}
        for path, width in [(gallery, 4), (self.root / "override", 3)]:
            path.mkdir(parents=True)
            if path != gallery:
                env["FIGURE_GALLERY"] = str(path)
            (path / "index.tsv").write_text(
                "kind\tfile\tinches\tsource\nplot\tref.png\t%d\ttest\n" % width
            )
            Image.new("RGB", (100, 15)).save(path / "ref.png")
            self.run_script(script, "beside", "sheet.png", path / "ref.png", env=env)
            with Image.open(self.root / "sheet.png") as image:
                self.assertEqual(image.width, 120 + 300 * width)

    def test_comparison_identifies_same_named_versions(self):
        for name in ("candidate", "old"):
            (self.root / name).mkdir()
            Image.new("RGB", (80, 40), "white").save(self.root / name / "fig.png")
        out = self.run_script("exemplars.py", "beside", "both.png",
                              "candidate/fig.png@1", "old/fig.png@1")
        self.assertIn("1 = candidate/fig.png", out)
        self.assertIn("2 = old/fig.png", out)
        with Image.open(self.root / "both.png") as sheet:
            self.assertLess(sheet.crop((0, 0, 60, 200)).convert("L").getextrema()[0], 255)
            self.assertLess(sheet.crop((0, 200, 60, 400)).convert("L").getextrema()[0], 255)

    def test_study_by_task_and_evidence(self):
        (self.root / "plot").mkdir()
        env = {"FIGURE_GALLERY": str(self.root)}
        (self.root / "index.tsv").write_text(
            "kind\tfile\tpaper\tlink\tsource\tborrow\tinches\tground\n"
            "plot\ta.png\tAlpha\ta\tpaper; approved by the user, 2026-01-01\tlimit\t6\twhite\n"
            "plot\tb.png\tBeta\tb\tnot approved by the user\tfloor\t3.3\twhite\n"
            "plot\tc.png\tOther\tc\tpaper\tcolumns\t\twhite\n"
        )
        for name in "abc":
            Image.new("RGB", (30, 20), "red").save(self.root / f"plot/{name}.png")
        result = self.run_script("study.py", "--query", "columns", "--json", env=env)
        self.assertIsNone(json.loads(result)[0]["width"])
        self.assertIn("No task tags", self.run_script("study.py", "--task", "threshold", env=env, code=2))
        (self.root / "reading.tsv").write_text(
            "image\ttasks\tread\ttransfer\tlimit\n"
            "plot/a.png\tthreshold compare\tread\tone baseline\tcaution\n"
            "plot/b.png\tthreshold\t\t\t\n"
            "plot/c.png\tlookup\t\t\t\n"
        )
        args = ("--task", "threshold", "--width", "3.25", "--json")
        data = json.loads(self.run_script("study.py", *args, "--board", "sheet.png", env=env))
        self.assertEqual([r["paper"] for r in data], ["Beta", "Alpha"])
        with Image.open(self.root / "sheet.png") as image:
            image.verify()
        for option in [("--approved",), ("--task", "compare"), ("--query", "baseline")]:
            data = json.loads(self.run_script("study.py", *args, *option, env=env))
            self.assertEqual([r["paper"] for r in data], ["Alpha"])
        self.assertIn("No matching", self.run_script("study.py", *args, "--task", "lookup", env=env, code=2))
        with (self.root / "reading.tsv").open("a") as f:
            f.write("plot/old.png\tgap\t\t\t\n")
        self.assertIn("Orphaned", self.run_script("study.py", "--stats", env=env, code=1))

    def test_pair_preserves_width_and_hides_names(self):
        env = {"FIGURE_GALLERY": str(self.root / "private")}
        for name, colour in (("a", "red"), ("b", "blue")):
            Image.new("RGB", (80, 40), colour).save(self.root / f"{name}.png")
        out = self.run_script("exemplars.py", "pair", "wrong", "a.png", "b.png@1", env=env, code=1)
        self.assertIn("unknown printed width", out)
        self.run_script("dissect.py", "proof", "a.png")
        self.assertFalse(list(self.root.glob("proof/*_print.png")))
        keys = self.run_script("exemplars.py", "pair", "proofs", "a.png@1", "b.png@2", env=env).splitlines()
        self.assertEqual(keys[0].split(), keys[1].split()[::-1])
        for i, key in enumerate(keys, 1):
            folder = self.root / "proofs" / str(i)
            self.assertEqual(sorted(p.name for p in folder.iterdir()), ["1.png", "2.png"])
            for j, source in enumerate(key.split(), 1):
                with Image.open(folder / f"{j}.png") as im:
                    self.assertEqual(im.size, (600, 300))
                    self.assertEqual(im.getpixel((0, 0)), (255, 255, 255) if source == "1" else (0, 0, 255))
                    self.assertEqual(im.getpixel((300, 150)), (255, 0, 0) if source == "1" else (0, 0, 255))

    def test_pair_reader_order_and_incomplete(self):
        Image.new("RGB", (40, 20)).save(self.root / "input.png")
        (self.root / "question").write_text("Where is the change?")
        stub = self.root / "stub"
        reply = json.dumps({"response": "The first image is clearer.\nPICK 1"})
        stub.write_text("#!/bin/sh\nprintf %s '" + reply + "'\n")
        stub.chmod(0o700)
        out = self.run_script("blind.sh", "pair", "out", "question", "input.png@1", "input.png@1",
                              env={"READER": "agy", "AGY": str(stub)})
        self.assertIn("DISAGREE", out)
        run = next((self.root / "out").iterdir())
        for choice, expected in [("TIE", "TIE"), ("UNCLEAR", "UNCLEAR"), ("2", "both prefer input 2")]:
            for n in ("1", "2"):
                order = (run / n / "key.txt").read_text().split()
                vote = str(order.index(choice) + 1) if choice.isdigit() else choice
                (run / n / "reply.md").write_text("Reasons given.\nPICK " + vote)
            self.assertIn(expected, self.run_script("pair_tally.py", run))
        (run / "1/reply.md").write_text("PICK 1\nPICK 2")
        self.assertIn("INCOMPLETE", self.run_script("pair_tally.py", run, code=2))

    def test_fallback_font_is_flagged(self):
        sys.path.insert(0, str(SCRIPTS / "plots"))
        self.addCleanup(sys.path.remove, str(SCRIPTS / "plots"))
        import figkit

        for name, font in (("default", None), ("styled", "Times New Roman")):
            with figkit.mpl.rc_context():
                figkit.mpl.rcdefaults()
                if font:
                    figkit.style(font)
                figkit.mpl.rcParams["pdf.fonttype"] = 42
                fig, ax = figkit.plt.subplots(figsize=(3, 2))
                ax.plot([0, 1], [0, 1])
                fig.savefig(self.root / f"{name}.pdf")
                figkit.plt.close(fig)
        self.assertIn("fallback font DejaVuSans", self.run_script("check_plot.py", "out", "default.pdf"))
        self.assertNotIn("fallback font", self.run_script("check_plot.py", "out", "styled.pdf"))

    def test_axis_clips_rectangles(self):
        with fitz.open() as doc:
            page = doc.new_page(width=240, height=96)
            page.draw_rect((30, 20, 190, 35), fill=(1, 0, 0), color=None)
            stream = page.get_contents()[0]
            data = doc.xref_stream(stream)
            doc.update_stream(stream, b"q 20 10 140 70 re W n " + data + b" Q")
            doc.save(self.root / "clip.pdf")
        self.assertIn("clipped rectangle", self.run_script("check_plot.py", "out", "clip.pdf"))

    def test_translucent_colours(self):
        for a, b, near in [(.75, .75, True), (.95, .4, False)]:
            with fitz.open() as doc:
                page = doc.new_page(width=240, height=96)
                page.draw_rect((5, 15, 105, 80), fill=(160/255, 180/255, 218/255),
                               color=None, fill_opacity=a)
                page.draw_rect((130, 15, 230, 80), fill=(221/255, 179/255, 175/255),
                               color=None, fill_opacity=b)
                doc.save(self.root / "fills.pdf")
            self.assertEqual("same grey" in self.run_script("check_plot.py", "out", "fills.pdf"), near)

    def test_stacked_and_negative_bars(self):
        sys.path.insert(0, str(SCRIPTS / "plots"))
        try:
            from figkit import plt, save
        finally:
            sys.path.pop(0)
        fig, ax = plt.subplots()
        self.addCleanup(plt.close, fig)
        ax.barh([0], [76])
        ax.barh([0], [106], left=76)
        ax.set_xlim(0, 168)
        with self.assertRaisesRegex(ValueError, "bar"):
            save(fig, self.root / "overflow.pdf")
        ax.set_xlim(200, 0)
        save(fig, self.root / "ok.pdf")
        ax.clear()
        ax.bar([0], [-2])
        ax.set_ylim(-1, 1)
        with self.assertRaisesRegex(ValueError, "bar"):
            save(fig, self.root / "negative.pdf")

    def test_gap_outside_font_overlap(self):
        import numpy as np
        sys.path.insert(0, str(SCRIPTS))
        try:
            from check_plot import separate_rows
        finally:
            sys.path.pop(0)
        boxes = ((0, 0, 8, 24), (0, 22, 8, 46))
        ink = np.zeros((47, 8), dtype=bool)
        ink[2:18, 3] = ink[21:39, 3] = True
        self.assertTrue(separate_rows(ink, *boxes, dpi=72))
        ink[18:21, 3] = True
        self.assertFalse(separate_rows(ink, *boxes, dpi=72))

    def test_shared_text_run_and_real_overlaps(self):
        with fitz.open() as doc:
            page = doc.new_page(width=240, height=96)
            page.insert_text((10, 20), "Q", fontsize=10)
            # One text run visits three separate labels, spanning whitespace.
            doc.update_stream(
                page.get_contents()[0],
                b"BT /helv 10 Tf 10 76 Td (Q) Tj 0 -20 Td (Next) Tj 140 20 Td (K) Tj ET",
            )
            page.insert_text((60, 20), "V", fontsize=10)
            page.draw_line((49, 8), (49, 35))
            # Row numbers have overlapping font boxes but a visible gap.
            page.insert_text((185, 20), "7", fontsize=10)
            page.insert_text((185, 29), "1", fontsize=10)
            doc.save(self.root / "clean.pdf")
            page.insert_text((10, 70), "Alpha", fontsize=12)
            page.insert_text((18, 75), "Beta", fontsize=12)
            page.insert_text((80, 74), "Hidden", fontsize=14)
            page.draw_line((81, 69), (120, 69))
            doc.save(self.root / "bad.pdf")
        self.assertIn(
            "collisions: 0 fail, 0 warn",
            self.run_script("check_plot.py", "out", "clean.pdf"),
        )
        out = self.run_script("check_plot.py", "out", "bad.pdf")
        self.assertIn("[FAIL] text-stroke", out)
        self.assertIn("[FAIL] text-text", out)

    def test_context_keeps_citations_in_other_captions(self):
        (self.root / "main.tex").write_text(r"""
\begin{table}\caption{Own claim.}\label{tab:main}\end{table}
\begin{figure}\caption[Short]{These ranks give the \textbf{control} in Table~\ref{tab:main}.}\label{fig:a}\end{figure}
\begin{figure}\caption{Unrelated drawing.}\label{fig:b}\end{figure}

The gain holds (Table~\ref{tab:main}).

Nothing cited here.
""")
        out = self.run_script("context.py", "main.tex", "tab:main")
        self.assertIn("These ranks give", out)
        self.assertIn("The gain holds", out)
        self.assertNotIn("Unrelated drawing", out)
        self.assertNotIn("Nothing cited", out)

    def test_context_label_and_caption_boundaries(self):
        (self.root / "main.tex").write_text(r"""
\begin{table}\caption{Own claim.}\label{tab:main}\end{table}
\begin{table}\caption
{Split caption cites Table~\ref{tab:main}.}\label{tab:main-extra}\end{table}

Only the longer label (Table~\ref{tab:main-extra}).

A list of both \cref{fig:a, tab:main}.
""")
        out = self.run_script("context.py", "main.tex", "tab:main")
        self.assertIn("Split caption", out)
        self.assertIn("A list of both", out)
        self.assertNotIn("Only the longer label", out)


if __name__ == "__main__":
    unittest.main()
