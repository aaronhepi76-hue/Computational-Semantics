#!/usr/bin/env python3
"""Mechanical check of quotations in reports.

Usage:
    python3 scripts/check_quotations.py --baseline PATH --later PATH
        [--draft PATH] [--book PATH] FILE ...

A quotation line has one of the forms
    Baseline line N: "words"          (also "lines N to M" or "line N-M")
    Later text line N: "words"
    Draft line N: "words"              (checked against --draft)
    Deutsch p. N: "words"              (also "pp. N to M" or "p. N-M")
A quotation passes when its letters and digits, in order, occur at the stated line
or page, one line or page either side allowed. An ellipsis splits a quotation into
pieces that must each occur. A quotation of more than thirty words fails. A book
quotation with no --book is counted as not checked. The book file marks pages with
[[page N]]. Exit 1 if any quotation failed, else 0. Files are read as data only.
Standard library only.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

MAX_WORDS = 30
QUOTE = r"[\"“](.+?)[\"”]\s*(?:$|[|.;,)])"
RANGE = r"(\d+)(?:\s*(?:to|-|–|—|and)\s*(\d+))?"
LINE_FORMS = {
    "baseline": re.compile(r"Baseline lines? " + RANGE + r":\s*" + QUOTE),
    "later": re.compile(r"Later text lines? " + RANGE + r":\s*" + QUOTE),
    "draft": re.compile(r"Draft lines? " + RANGE + r":\s*" + QUOTE),
}
BOOK_FORM = re.compile(r"Deutsch pp?\.\s*" + RANGE + r":\s*" + QUOTE)
LABELS = {"baseline": "baseline", "later": "later-text", "draft": "draft"}


def skel(text: str) -> str:
    """Letters and digits only, lower case."""
    return re.sub(r"[\W_]+", "", text.lower())


def pieces(quote: str) -> list[str]:
    return [p for p in re.split(r"\.\.\.|…|\[…\]|\[\.\.\.\]", quote) if skel(p)]


def read_lines(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").split("\n")


def read_pages(path: Path) -> dict[int, str]:
    parts = re.split(r"\[\[page (\d+)\]\]", path.read_text(encoding="utf-8"))
    return {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}


def check_lines(name: str, lines: list[str], a: int, b: int, quote: str) -> str | None:
    """Return a failure reason or None. One line either side of a..b is allowed."""
    parts = pieces(quote)
    if not parts:
        return "empty quotation"
    haystack = skel("\n".join(lines[max(0, a - 2) : b + 1]))
    if all(skel(p) in haystack for p in parts):
        return None
    where = [i + 1 for i, l in enumerate(lines) if all(skel(p) in skel(l) for p in parts)]
    return f"not at {name} line {a} (found at: {where[:4] or 'nowhere'})"


def check_pages(pages: dict[int, str], a: int, b: int, quote: str) -> str | None:
    parts = pieces(quote)
    if not parts:
        return "empty quotation"
    haystack = skel("".join(pages.get(p, "") for p in range(a - 1, b + 2)))
    if all(skel(p) in haystack for p in parts):
        return None
    where = [p for p in sorted(pages) if all(skel(x) in skel(pages[p]) for x in parts)]
    return f"not at book page {a} (found at: {where[:4] or 'nowhere'})"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--baseline", required=True, type=Path)
    parser.add_argument("--later", required=True, type=Path)
    parser.add_argument("--draft", type=Path)
    parser.add_argument("--book", type=Path)
    parser.add_argument("files", nargs="+", type=Path, metavar="FILE")
    args = parser.parse_args(argv)

    sources: dict[str, list[str] | None] = {
        "baseline": read_lines(args.baseline),
        "later": read_lines(args.later),
        "draft": read_lines(args.draft) if args.draft else None,
    }
    pages = read_pages(args.book) if args.book else None

    total_failures = 0
    for path in args.files:
        counts = {"baseline": 0, "later": 0, "draft": 0, "book": 0}
        not_checked = 0
        failures: list[tuple[int, str, str]] = []
        for number, line in enumerate(read_lines(path), 1):
            for form, regex in LINE_FORMS.items():
                for m in regex.finditer(line):
                    counts[form] += 1
                    a = int(m.group(1))
                    b = int(m.group(2) or a)
                    quote = m.group(3)
                    if len(quote.split()) > MAX_WORDS:
                        failures.append((number, f"{LABELS[form]} quotation longer than {MAX_WORDS} words", quote[:70]))
                    lines = sources[form]
                    if lines is None:
                        failures.append((number, f"no --{form} file given to check against", quote[:70]))
                        continue
                    reason = check_lines(LABELS[form], lines, a, b, quote)
                    if reason:
                        failures.append((number, reason, quote[:70]))
            for m in BOOK_FORM.finditer(line):
                counts["book"] += 1
                a = int(m.group(1))
                b = int(m.group(2) or a)
                quote = m.group(3)
                if len(quote.split()) > MAX_WORDS:
                    failures.append((number, f"book quotation longer than {MAX_WORDS} words", quote[:70]))
                if pages is None:
                    not_checked += 1
                    continue
                reason = check_pages(pages, a, b, quote)
                if reason:
                    failures.append((number, reason, quote[:70]))
        print(
            f"{path.name}: baseline quotes {counts['baseline']}  later-text quotes {counts['later']}  "
            f"draft quotes {counts['draft']}  book quotes {counts['book']}  not checked {not_checked}  "
            f"failures {len(failures)}"
        )
        for number, why, quote in failures:
            print(f'    {path}:{number}: {why}: "{quote}"')
        total_failures += len(failures)
    print(f"TOTAL FAILURES {total_failures}")
    return 1 if total_failures else 0


if __name__ == "__main__":
    sys.exit(main())
