#!/usr/bin/env python3
"""Synchronize and mechanically validate a scaffolded rebuttal workspace."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


BASE_FORBIDDEN = {
    "internal path": re.compile(r"(?:\.git/|\.claude/|docs/rebuttal|results/|evidence/)", re.I),
    "placeholder": re.compile(r"(?:\[TODO|AUTHOR TO FILL|\[\[.+?\]\])", re.I),
    "cross-thread dependency": re.compile(r"see (?:our )?response to (?:reviewer|R\d)", re.I),
    "reviewer score": re.compile(r"(?:overall (?:score|assessment)|reviewer score|rating of)\s*[:=]?\s*\d", re.I),
}


def section(text: str, start: str, end: str | None) -> str:
    marker = f"\n{start}\n"
    if marker not in text:
        raise ValueError(f"missing section marker: {start}")
    body = text.split(marker, 1)[1]
    if end is not None:
        end_marker = f"\n{end}\n"
        if end_marker not in body:
            raise ValueError(f"missing section marker: {end}")
        body = body.split(end_marker, 1)[0]
    return body.strip()


def expected_files(posting: str, config: dict) -> dict[str, str]:
    title = config["title"]
    mode = config["mode"]
    reviewers = config["reviewers"]
    if not posting.startswith(f"{title}\n"):
        raise ValueError("posting title does not match response_config.json")

    outputs = {}
    if mode != "threaded":
        first_reviewer = f"REVIEWER {reviewers[0]}" if reviewers else None
        general = section(posting, "GENERAL RESPONSE", first_reviewer)
        outputs["GENERAL.txt"] = f"{title}: General Response\n\n{general}\n"

    for index, reviewer in enumerate(reviewers):
        end = f"REVIEWER {reviewers[index + 1]}" if index + 1 < len(reviewers) else None
        body = section(posting, f"REVIEWER {reviewer}", end)
        outputs[f"{reviewer}.txt"] = f"{title}: Response to {reviewer}\n\n{body}\n"
    return outputs


def validate(root: Path, sync: bool = False) -> list[str]:
    errors: list[str] = []
    config_path = root / "response_config.json"
    if not config_path.is_file():
        return [f"missing configuration: {config_path}"]
    config = json.loads(config_path.read_text(encoding="utf-8"))
    reviewers = config.get("reviewers", [])

    required = (
        root / "reviews" / "OFFICIAL_REVIEWS.md",
        root / "current" / "CONCERN_MATRIX.md",
        root / "current" / "CLAIMS.md",
        root / "current" / "COMMITMENTS.md",
        root / "protocols" / "VENUE.md",
        root / "draft" / "REBUTTAL_POSTING.txt",
    )
    for path in required:
        if not path.is_file():
            errors.append(f"missing required file: {path}")
    if errors:
        return errors

    posting = (root / "draft" / "REBUTTAL_POSTING.txt").read_text(encoding="utf-8")
    try:
        outputs = expected_files(posting, config)
    except ValueError as exc:
        return [str(exc)]

    responses = root / "responses"
    ascii_only = bool(config.get("ascii_only", True))
    if sync:
        responses.mkdir(parents=True, exist_ok=True)
        for name, content in outputs.items():
            encoding = "ascii" if ascii_only else "utf-8"
            if ascii_only:
                try:
                    content.encode("ascii")
                except UnicodeEncodeError:
                    errors.append(f"response is not plain ASCII: {responses / name}")
                    continue
            (responses / name).write_text(content, encoding=encoding)

    custom_patterns = {
        f"custom pattern {index + 1}": re.compile(pattern, re.I)
        for index, pattern in enumerate(config.get("forbidden_patterns", []))
    }
    patterns = {**BASE_FORBIDDEN, **custom_patterns}
    if not config.get("allow_urls", False):
        patterns["URL"] = re.compile(r"https?://")
    max_words = config.get("max_words", {})
    required_headings = config.get("required_headings", {})

    for name, wanted in outputs.items():
        path = responses / name
        if not path.is_file():
            errors.append(f"missing response file: {path}")
            continue
        if ascii_only:
            try:
                actual = path.read_text(encoding="ascii")
            except UnicodeDecodeError:
                errors.append(f"response is not plain ASCII: {path}")
                continue
        else:
            actual = path.read_text(encoding="utf-8")
        if actual != wanted:
            errors.append(f"response drift from consolidated source: {path}")
        key = "GENERAL" if name == "GENERAL.txt" else path.stem
        limit = max_words.get(key)
        words = len(re.findall(r"\b[\w%.-]+\b", actual))
        if limit is not None and words > int(limit):
            errors.append(f"{path}: {words} words exceeds configured limit {limit}")
        for label, pattern in patterns.items():
            if pattern.search(actual):
                errors.append(f"{path}: contains forbidden {label}")
        for heading in required_headings.get(key, []):
            if heading not in actual:
                errors.append(f"{path}: missing required heading {heading!r}")

    reviews = (root / "reviews" / "OFFICIAL_REVIEWS.md").read_text(encoding="utf-8")
    matrix = (root / "current" / "CONCERN_MATRIX.md").read_text(encoding="utf-8")
    for reviewer in reviewers:
        if reviewer not in reviews:
            errors.append(f"official reviews do not identify {reviewer}")
        if reviewer not in matrix:
            errors.append(f"concern matrix has no row for {reviewer}")

    commitments = (root / "current" / "COMMITMENTS.md").read_text(encoding="utf-8")
    promise_fragments = config.get("promise_fragments", {})
    promise_paragraphs = [
        " ".join(paragraph.split())
        for paragraph in posting.split("\n\n")
        if re.search(r"\bwe will\b", paragraph, re.I)
    ]
    for paragraph in promise_paragraphs:
        matches = [
            (fragment, commitment)
            for fragment, commitment in promise_fragments.items()
            if fragment.lower() in paragraph.lower()
        ]
        if not matches:
            errors.append(f"untracked promise paragraph: {paragraph}")
        for _, commitment in matches:
            approved_line = re.search(
                rf"^.*{re.escape(commitment)}.*\bapproved\b.*$",
                commitments,
                re.I | re.M,
            )
            if approved_line is None:
                errors.append(f"promise references unapproved commitment {commitment}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--sync", action="store_true")
    args = parser.parse_args()
    errors = validate(args.root.resolve(), sync=args.sync)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("PASS: rebuttal workspace synchronized and mechanically validated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
