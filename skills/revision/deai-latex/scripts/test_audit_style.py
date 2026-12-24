"""Checks for audit_style.py. Run: python3 scripts/test_audit_style.py (stdlib only)."""
import contextlib, io, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_style import allowance, features, main, negations, new_words, order_changed, protected, protected_diff

def counts(text):
    return features(text)["counts"]

class Masking(unittest.TestCase):
    def test_comments_math_and_keys_are_not_prose(self):
        f = features("We fit the model~\\cite{smith24} on $x---y$ data. % a note---here\n"
                     "\\begin{equation} a: b; c \\end{equation}\nThe loss is small.")
        self.assertEqual(f["counts"]["em dash"], 0)
        self.assertEqual(f["counts"]["elab colon"], 0)
        self.assertEqual(f["counts"]["semicolon (clause)"], 0)
        self.assertEqual(f["words"], 11)  # We fit the model on SYM data The loss is small

    def test_em_dash_in_prose_counts(self):
        self.assertEqual(counts("The cache---rebuilt nightly---is small. It is — as expected — fast.")["em dash"], 4)

    def test_plain_text_percent_is_not_a_comment(self):
        f = features("The method improves speed by 7.7% over the baseline on every run. However, it uses more memory.")
        self.assertEqual((f["sentences"], f["counts"]["conn initial"]), (2, 1))
        self.assertEqual(protected("It gains 7.7% over the baseline.")[("number", "7.7")], 1)

    def test_header_line_of_saved_baseline_is_not_prose(self):
        f = features("% type: unassisted; provenance: user, thesis 2021; section: method\nThe loss is small and stable.")
        self.assertEqual((f["words"], f["counts"]["semicolon (clause)"]), (6, 0))

    def test_fill_placeholder_colon_is_not_prose(self):
        f = features("Each level lowers [fill: metric] from 42.1 to 19.1 after block optimization.")
        self.assertEqual((f["counts"]["elab colon"], f["words"]), (0, 9))  # the placeholder is one word

    def test_run_in_heading_is_not_a_sentence(self):
        f = features("\\textbf{Hardware-aware optimization surface.} A full unitary has many entries for each qubit.")
        self.assertEqual(f["sentences"], 1)

class Colons(unittest.TestCase):
    def test_elaborating_colon(self):
        self.assertEqual(counts("The two losses are coupled: lowering one raises the other.")["elab colon"], 1)

    def test_label_list_and_display_colons(self):
        text = ("Stage 1: we train the model once. Our contributions are as follows: \\begin{itemize} "
                "\\item A new loss. \\end{itemize} The checker requires the following:\n"
                "\\begin{equation} U = V \\end{equation}")
        self.assertEqual(counts(text)["elab colon"], 0)

class Semicolons(unittest.TestCase):
    def test_clause_semicolon_counts_and_list_semicolon_does_not(self):
        self.assertEqual(counts("The cache is rebuilt after each change; stale entries are never served.")["semicolon (clause)"], 1)
        self.assertEqual(counts("We test three settings: small, fast; large, slow; and mixed, medium.")["semicolon (clause)"], 0)
        self.assertEqual(counts("We test three settings: small, fast; large, slow; and mixed, medium.")["elab colon"], 0)

    def test_colon_then_clause_semicolon_is_not_a_list(self):
        c = counts("The two losses are coupled: lowering one raises the other; the gap stays.")
        self.assertEqual((c["elab colon"], c["semicolon (clause)"]), (1, 1))

class TailsAndConnectives(unittest.TestCase):
    def test_tails(self):
        c = counts("The profiler runs once per build, so its cost is shared. We keep the loss, which is stable, "
                   "rather than the old one. We prune layers, rather than heads.")
        self.assertEqual(c["tail"], 4)

    def test_initial_and_mid_connectives(self):
        c = counts("However, the loss rises. Instead of pruning, we merge heads. Together with the cache, it is fast. "
                   "Additionally, we test it. The loss thus falls quickly.")
        self.assertEqual(c["conn initial"], 2)
        self.assertEqual(c["conn mid (step 6)"], 1)

class Contrasts(unittest.TestCase):
    KEY = "contrast (read each)"

    def test_each_form_counts_once(self):
        for s in ("We report a hypothesis rather than a tested mechanism.", "Rather than retrain, we merge the heads.",
                  "The gap comes from the data, not the optimizer.", "The gain is not in accuracy but in speed.",
                  "It not only saves memory but also runs faster.", "The gap is in speed, not in memory but in time."):
            self.assertEqual(counts(s)[self.KEY], 1, s)

    def test_plain_negation_is_not_a_contrast(self):
        for s in ("The method does not recover this loss at high sparsity.", "It fails here, not only on long inputs.",
                  "We did not tune the order. But the loss is small.", "We use 8 bits instead of 16 in every layer."):
            self.assertEqual(counts(s)[self.KEY], 0, s)

    def test_rather_than_tail_keeps_its_own_count(self):
        c = counts("We prune whole layers, rather than single heads.")
        self.assertEqual((c["tail"], c[self.KEY]), (1, 1))

    def test_contrast_has_no_allowance_and_is_never_flagged_by_rate(self):
        with tempfile.TemporaryDirectory() as d:
            passage, base = os.path.join(d, "p.tex"), os.path.join(d, "b.tex")
            open(passage, "w").write("We merge heads rather than layers. We keep the loss rather than the penalty.")
            open(base, "w").write("We merge the heads and keep the loss.")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                main(["count", passage, "--baseline", base])
                main(["compare", passage, passage, "--baseline", base])
        rows = [l for l in out.getvalue().splitlines() if l.startswith(self.KEY)]
        self.assertEqual([r.split()[-1] for r in rows], ["-", "-"])  # the allowance column, and no flag after it

class Sentences(unittest.TestCase):
    def test_fragments_and_abbreviations(self):
        f = features("\\textbf{Setup.} We follow prior work, e.g. the ASVD setup, for all runs. "
                     "Results are in Fig. 2 and match the earlier report closely.")
        self.assertEqual(f["sentences"], 2)
        self.assertEqual(f["short"], 2)

class Allowance(unittest.TestCase):
    def test_skill_example(self):
        # 2.0 colons per 1,000 words allow one colon in a 355-word passage.
        self.assertEqual(allowance(2, 1000, 355), 1)
        self.assertEqual(allowance(0, 1000, 355), 0)
        self.assertEqual(allowance(3, 1000, 1000), 3)

class Compare(unittest.TestCase):
    SRC = "We leverage the tuning of $\\alpha$ from 42.1 to 19.3~\\cite{a,b} (see Table~\\ref{t})."

    def test_protected_spans_equal_when_only_words_change(self):
        rw = "We use the tuning of $\\alpha$ from 42.1 to 19.3~\\cite{a,b} (see Table~\\ref{t})."
        self.assertEqual(protected_diff(protected(self.SRC), protected(rw)), [])

    def test_lost_number_citation_and_math_are_reported(self):
        rw = "We use the tuning of $\\beta$ from 42 to 19.3~\\cite{a} (see Table~\\ref{t})."
        diff = {(kind, value) for kind, value, _, _ in protected_diff(protected(self.SRC), protected(rw))}
        self.assertEqual(diff, {("number", "42.1"), ("number", "42"), ("cite", "b"),
                                ("math", "\\alpha"), ("math", "\\beta")})

    def test_new_words_ignore_form_changes(self):
        rw = "We use the tuned $\\alpha$ from 42.1 to 19.3 for long inputs~\\cite{a,b}."
        flagged = {w for w, _ in new_words(self.SRC, rw)}
        self.assertEqual(flagged, {"use", "long", "inputs"})

    def test_past_tense_is_a_form_change(self):
        self.assertEqual(new_words("We use the cache.", "We used the cache."), [])

    def test_earlier_version_counts_as_source(self):
        rw = "We use the tuned $\\alpha$ from 42.1 to 19.3."
        self.assertEqual({w for w, _ in new_words(self.SRC, rw, earlier="We use it.")}, set())

class MeaningSignals(unittest.TestCase):
    # Rewrites that keep every protected span and add no content word, yet change the claim.
    def test_removed_negation_is_reported(self):
        self.assertEqual((negations("The pruned model is not within a point."), negations("The pruned model is within a point.")), (1, 0))

    def test_number_abbreviation_is_not_a_negation(self):
        self.assertEqual((negations("See No. 3 and no. 4 in Table 2."), negations("It needs no separate pass.")), (0, 1))

    def test_swapped_numbers_are_reported(self):
        self.assertIsNotNone(order_changed("It solves 52 problems against 47 for the baseline.",
                                           "It solves 47 problems against 52 for the baseline."))

    def test_swapped_citations_are_reported(self):
        self.assertIsNotNone(order_changed("A~\\cite{a} is fast and B~\\cite{b} is small.",
                                           "A~\\cite{b} is fast and B~\\cite{a} is small."))

    def test_swapped_macro_is_reported(self):
        diff = {(kind, value) for kind, value, _, _ in protected_diff(protected("\\ours{} solves 52 problems."),
                                                                     protected("\\baseline{} solves 52 problems."))}
        self.assertEqual(diff, {("command", "ours"), ("command", "baseline")})

    def test_split_sentence_raises_no_signal(self):
        src = "The profiler runs once per build~\\cite{a}, so its cost of 42 ms is not repeated."
        rw = "The profiler runs once per build~\\cite{a}. Its cost of 42 ms is not repeated."
        self.assertEqual((order_changed(src, rw), negations(src) - negations(rw),
                          protected_diff(protected(src), protected(rw))), (None, 0, []))

if __name__ == "__main__":
    unittest.main()
