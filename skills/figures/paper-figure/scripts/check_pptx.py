"""Structural preflight of a locally generated, editable PowerPoint figure deck."""
import argparse
from collections import Counter
from pathlib import Path
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile

NS = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "a": "http://schemas.openxmlformats.org/drawingml/2006/main"}


def inspect_deck(path):
    errors = []
    with ZipFile(path) as deck:
        slides = [name for name in deck.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", name)]
        if not slides:
            errors.append("No slide files")
        for name in sorted(slides):
            xml = ET.fromstring(deck.read(name))
            counts = Counter(el.get("id") for el in xml.findall(".//p:cNvPr", NS))
            duplicates = [key for key, n in counts.items() if n > 1]
            if duplicates or None in counts:
                errors.append(f"{name} has missing or duplicated shape IDs {duplicates}")
            types = ("p:sp", "p:grpSp", "p:cxnSp", "p:graphicFrame", "p:pic", "a:t")
            shapes, groups, lines, charts, pictures, runs = (
                len(xml.findall(".//" + tag, NS)) for tag in types
            )
            print(f"{name}  shapes={shapes}  groups={groups}  connectors={lines}  "
                  f"frames={charts}  pictures={pictures}  text_runs={runs}")
            if not shapes + lines + charts:
                errors.append(f"{name} has no native drawing objects")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("deck", type=Path)
    errors = inspect_deck(parser.parse_args().deck)
    if errors:
        raise SystemExit("\n".join(errors))

