from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from init_rebuttal_workspace import initialize
from validate_rebuttal import expected_files, validate


class RebuttalToolsTest(unittest.TestCase):
    def test_initialize_does_not_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "rebuttal"
            first = initialize(root, ["R1", "R2"], "hybrid", "Test Response")
            second = initialize(root, ["R1", "R2"], "hybrid", "Test Response")
            self.assertTrue(first)
            self.assertEqual(second, [])

    def test_split_and_validate_complete_workspace(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "rebuttal"
            initialize(root, ["R1"], "hybrid", "Test Response")
            config_path = root / "response_config.json"
            config = json.loads(config_path.read_text())
            config["required_headings"] = {"R1": ["Novelty."]}
            config["promise_fragments"] = {"add a comparison table": "RC-01"}
            config_path.write_text(json.dumps(config, indent=2) + "\n")
            (root / "reviews" / "OFFICIAL_REVIEWS.md").write_text("# R1\n\nNovelty concern.\n")
            (root / "current" / "CONCERN_MATRIX.md").write_text("# Matrix\n\nR1-W1 novelty\n")
            (root / "current" / "COMMITMENTS.md").write_text(
                "# Commitments\n\nRC-01 | add comparison | approved\n"
            )
            posting = """Test Response

GENERAL RESPONSE

We address the shared concern.

REVIEWER R1

Novelty. The distinction is scope. We will add a comparison table.
"""
            (root / "draft" / "REBUTTAL_POSTING.txt").write_text(posting)
            self.assertEqual(validate(root, sync=True), [])
            outputs = expected_files(posting, config)
            self.assertEqual((root / "responses" / "R1.txt").read_text(), outputs["R1.txt"])

    def test_single_mode_has_only_general_response(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "rebuttal"
            initialize(root, [], "single", "Single Response")
            posting = (root / "draft" / "REBUTTAL_POSTING.txt").read_text()
            config = json.loads((root / "response_config.json").read_text())
            outputs = expected_files(posting.replace("[TODO: AC-facing common concerns]", "Complete."), config)
            self.assertEqual(set(outputs), {"GENERAL.txt"})

    def test_threaded_mode_has_no_general_response(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "rebuttal"
            initialize(root, ["R1", "R2"], "threaded", "Threaded Response")
            posting = (root / "draft" / "REBUTTAL_POSTING.txt").read_text()
            posting = posting.replace("[TODO: self-contained response]", "Complete.")
            config = json.loads((root / "response_config.json").read_text())
            outputs = expected_files(posting, config)
            self.assertEqual(set(outputs), {"R1.txt", "R2.txt"})


if __name__ == "__main__":
    unittest.main()
