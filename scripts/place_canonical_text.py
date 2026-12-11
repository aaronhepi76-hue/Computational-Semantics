#!/usr/bin/env python3
"""Write the canonical text of the semantics from the generated revision draft.

The canonical file is the body of the draft, byte for byte, under a plain header.
The header has as many lines as the header of the draft, so line N of the draft is
line N of the canonical file, and a citation of a draft line by number can be read
against the canonical file.

Usage:
  python3 scripts/place_canonical_text.py --draft DRAFT --out OUT --date YYYY-MM-DD
  python3 scripts/place_canonical_text.py --draft DRAFT --out OUT --date YYYY-MM-DD --check

With --check nothing is written: the exit status is 0 if OUT already holds exactly
what would be written, and 1 if it does not.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

HEADER_LINES = [
    "---",
    "title: Claude Fable Semantics",
    "subtitle: A structural class of explanatory creativity, with selected and constructed correspondence",
    "created: {date}",
    "status: canonical text",
    "provenance: >-",
    "  The author's text, repaired with LLM assistance under the author's direction.",
    "layer: semantics (outside the literature-review layers; see semantics/README.md)",
    "---",
]


def split_front_matter(text: str) -> tuple[list[str], str]:
    """Return the header lines of the draft and everything after them (from the blank line on)."""
    lines = text.split("\n")
    if not lines or lines[0] != "---":
        raise SystemExit("error: the draft does not begin with front matter")
    try:
        end = lines.index("---", 1)
    except ValueError:
        raise SystemExit("error: the draft's front matter is not closed")
    if end + 1 >= len(lines) or lines[end + 1] != "":
        raise SystemExit("error: no blank line after the draft's front matter")
    return lines[: end + 1], "\n".join(lines[end + 1 :])


def canonical_text(draft_text: str, date: str) -> tuple[str, str]:
    """Return the canonical text and the body (the text after the blank line under the header)."""
    header, rest = split_front_matter(draft_text)
    if len(header) != len(HEADER_LINES):
        raise SystemExit(
            f"error: the draft's header has {len(header)} lines and the plain header has "
            f"{len(HEADER_LINES)}; line numbers would not agree"
        )
    plain = "\n".join(line.format(date=date) if "{date}" in line else line for line in HEADER_LINES)
    return plain + "\n" + rest, rest[1:]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--draft", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--date", required=True)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.date):
        raise SystemExit("error: --date must be YYYY-MM-DD")

    draft_text = args.draft.read_text(encoding="utf-8")
    text, body = canonical_text(draft_text, args.date)

    draft_lines = draft_text.split("\n")
    out_lines = text.split("\n")
    if len(draft_lines) != len(out_lines):
        raise SystemExit("error: the canonical text and the draft differ in their number of lines")
    blank_line = len(HEADER_LINES) + 1
    for i in range(blank_line - 1, len(draft_lines)):
        if draft_lines[i] != out_lines[i]:
            raise SystemExit(f"error: line {i + 1} differs from the draft")

    digest = hashlib.sha256(body.encode("utf-8")).hexdigest()
    n_lines = len(out_lines) - (1 if out_lines[-1] == "" else 0)

    if args.check:
        same = args.out.is_file() and args.out.read_text(encoding="utf-8") == text
        print(f"{'same' if same else 'DIFFERENT'}: {args.out} against the draft {args.draft}")
        print(f"body SHA-256 {digest}; {n_lines} lines")
        return 0 if same else 1

    args.out.write_text(text, encoding="utf-8")
    print(
        f"wrote {args.out}: {n_lines} lines; the header is lines 1 to {len(HEADER_LINES)}, "
        f"line {blank_line} is blank and the text begins at line {blank_line + 1}"
    )
    print(f"body SHA-256 {digest}")
    print(f"every line from line {blank_line} on is the same line of the draft")
    return 0


if __name__ == "__main__":
    sys.exit(main())
