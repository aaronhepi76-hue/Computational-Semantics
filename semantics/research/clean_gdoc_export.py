#!/usr/bin/env python3
"""Mechanical cleanup of a Google Docs Markdown export, without changing content.

Used to import "Symbolic Languages for Fable Harness" into
semantics/research/symbolic_languages_for_fable_harness.md. Three transforms only:

  1. Headings: strip the bold markers Google wraps around heading text
     (`## **Title**` -> `## Title`).
  2. Works cited: the export runs all entries together on one line
     (`1\\. Title, url 2\\. Title, url ...`); split them into one Markdown list item
     per entry, keeping the original numbering and order.
  3. URLs in Works cited: remove Markdown backslash escapes inside URLs
     (`https\\://www\\.x.org/\\~a/b\\_c` -> `https://www.x.org/~a/b_c`) so they work
     as links. Entry titles keep their escapes (they render identically).

Everything else, including the escaped LaTeX in the body, is copied unchanged.

Usage: python3 clean_gdoc_export.py EXPORT.md > body.md
Re-export: gdrive readonly export 1jP7d7n9f3r33lufkXTYuchChX1rXrqt8UCGQaDlKu9g EXPORT.md --format md
"""
from __future__ import annotations

import re
import sys

HEADING_RE = re.compile(r"^(#{1,6}) \*\*(.*)\*\*\s*$")
ENTRY_SPLIT_RE = re.compile(r" (?=\d+\\\. )")
ENTRY_RE = re.compile(r"^(\d+)\\\. (.*)$")
URL_RE = re.compile(r"https?\\?:[^\s]+")


def unescape_url(m: re.Match[str]) -> str:
    return re.sub(r"\\(.)", r"\1", m.group(0))


def clean(text: str) -> str:
    out: list[str] = []
    in_works_cited = False
    for line in text.split("\n"):
        h = HEADING_RE.match(line)
        if h:
            out.append(f"{h.group(1)} {h.group(2)}")
            in_works_cited = h.group(2).strip().lower() == "works cited"
            continue
        if in_works_cited and ENTRY_RE.match(line):
            for entry in ENTRY_SPLIT_RE.split(line.rstrip()):
                m = ENTRY_RE.match(entry)
                if not m:
                    raise SystemExit(f"unexpected Works cited fragment: {entry[:80]!r}")
                out.append(f"{m.group(1)}. {URL_RE.sub(unescape_url, m.group(2))}")
            continue
        out.append(line)
    result = "\n".join(out)
    return result if result.endswith("\n") else result + "\n"


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    with open(sys.argv[1], encoding="utf-8") as fh:
        sys.stdout.write(clean(fh.read()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
