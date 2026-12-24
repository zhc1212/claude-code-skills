#!/usr/bin/env python3
"""Create a minimal evidence-bound rebuttal workspace without overwriting files."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


REVIEWER_RE = re.compile(r"^[A-Za-z0-9_-]+$")


def write_new(path: Path, content: str) -> bool:
    if path.exists():
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return True


def build_posting(title: str, reviewers: list[str], mode: str) -> str:
    sections = [title]
    if mode != "threaded":
        sections.extend(["", "GENERAL RESPONSE", "", "[TODO: AC-facing common concerns]"])
    if mode != "single":
        for reviewer in reviewers:
            sections.extend(
                ["", f"REVIEWER {reviewer}", "", "[TODO: self-contained response]"]
            )
    return "\n".join(sections) + "\n"


def initialize(root: Path, reviewers: list[str], mode: str, title: str) -> list[Path]:
    for reviewer in reviewers:
        if not REVIEWER_RE.fullmatch(reviewer):
            raise ValueError(f"invalid reviewer identifier: {reviewer}")
    if mode == "single" and reviewers:
        raise ValueError("single mode requires no reviewer identifiers")
    if mode != "single" and not reviewers:
        raise ValueError(f"{mode} mode requires at least one reviewer")

    config = {
        "title": title,
        "mode": mode,
        "reviewers": reviewers,
        "max_words": {
            **({"GENERAL": 500} if mode != "threaded" else {}),
            **{reviewer: 600 for reviewer in reviewers},
        },
        "required_headings": {reviewer: [] for reviewer in reviewers},
        "promise_fragments": {},
        "forbidden_patterns": [],
        "ascii_only": True,
        "allow_urls": False,
    }
    files = {
        root / "response_config.json": json.dumps(config, indent=2) + "\n",
        root / "reviews" / "OFFICIAL_REVIEWS.md": "# Official Reviews\n\n[TODO: paste verbatim reviews]\n",
        root / "current" / "CONCERN_MATRIX.md": (
            "# Concern Matrix\n\n"
            "| ID | Reviewer | Verbatim concern | Type | Decision impact | Route | "
            "Evidence needed | Status | Allowed conclusion | Forbidden overclaim | "
            "Response owner | Commitment |\n"
            "|---|---|---|---|---|---|---|---|---|---|---|---|\n"
        ),
        root / "current" / "CLAIMS.md": (
            "# Claim Ledger\n\n"
            "| Claim ID | Reviewer-facing statement | Evidence source | Protocol "
            "identity | Provenance | Scope | Status |\n"
            "|---|---|---|---|---|---|---|\n"
        ),
        root / "current" / "COMMITMENTS.md": (
            "# Revision Commitments\n\n"
            "| ID | Concern | Exact revision | Manuscript location | Evidence basis | Status |\n"
            "|---|---|---|---|---|---|\n"
        ),
        root / "current" / "STATUS.md": "# Rebuttal Status\n\nNo evidence has been promoted.\n",
        root / "protocols" / "VENUE.md": (
            "# Venue Response Rules\n\n"
            "[TODO: record official rules, source, and retrieval date]\n"
        ),
        root / "protocols" / "EXPERIMENTS.md": "# Supplemental Experiment Contracts\n",
        root / "draft" / "REBUTTAL_POSTING.txt": build_posting(title, reviewers, mode),
        root / "evidence" / ".gitkeep": "",
        root / "responses" / ".gitkeep": "",
    }
    created = []
    for path, content in files.items():
        if write_new(path, content):
            created.append(path)
    return created


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--reviewers", nargs="*", default=[])
    parser.add_argument("--mode", choices=("single", "threaded", "hybrid"), default="hybrid")
    parser.add_argument("--title", default="Paper Author Response")
    args = parser.parse_args()

    try:
        created = initialize(args.root.resolve(), args.reviewers, args.mode, args.title)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Created {len(created)} files under {args.root.resolve()}")
    for path in created:
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
