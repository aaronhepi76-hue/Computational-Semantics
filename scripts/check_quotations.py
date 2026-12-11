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
A quotation passes when its comparison skeleton occurs at the stated line or page,
one line or page either side allowed ("lines N and M" means those two lines, each
with one either side, not the span; the whole quotation must lie inside one of the two
windows, never across them). The skeleton is the text after Unicode NFC
normalisation and lower-casing, reduced to letters, digits, the ASCII signs in
KEPT_ASCII_SIGNS and every non-ASCII character of Unicode category Sm.
What the check therefore does not see: quotation marks and apostrophes, hyphens and
dashes (an ASCII hyphen used as a minus sign is dropped; a real minus sign U+2212 is
category Sm and is compared), underscores (so a subscript marker as in x_1 vanishes),
asterisk and backtick emphasis, backslashes, brackets and parentheses, whitespace,
and a prime (U+2032 or an apostrophe after a letter). An ellipsis splits a quotation into
pieces that must each occur. A quotation of more than thirty words fails. A book
quotation with no --book is counted as not checked. The book file marks pages with
[[page N]]. Exit 1 if any quotation failed, exit 2 if an input file cannot be read, else 0. Files are read as data only.
Standard library only.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys
import unicodedata

MAX_WORDS = 30
QUOTE = r"[\"“](.+?)[\"”]\s*(?:$|[|.;,)])"
KEPT_ASCII_SIGNS = "=<>+^|"
RANGE = r"(\d+)(?:\s*(to|-|–|—|and)\s*(\d+))?"
LINE_FORMS = {
    "baseline": re.compile(r"Baseline lines? " + RANGE + r":\s*" + QUOTE),
    "later": re.compile(r"Later text lines? " + RANGE + r":\s*" + QUOTE),
    "draft": re.compile(r"Draft lines? " + RANGE + r":\s*" + QUOTE),
}
BOOK_FORM = re.compile(r"Deutsch pp?\.\s*" + RANGE + r":\s*" + QUOTE)
LABELS = {"baseline": "baseline", "later": "later-text", "draft": "draft"}


def skel(text: str) -> str:
    """Comparison skeleton; see the module docstring for what it keeps."""
    kept = []
    for ch in unicodedata.normalize("NFC", text).lower():
        if ch.isalnum() or ch in KEPT_ASCII_SIGNS or (ord(ch) > 127 and unicodedata.category(ch) == "Sm"):
            kept.append(ch)
    return "".join(kept)


def pieces(quote: str) -> list[str]:
    return [p for p in re.split(r"\.\.\.|…|\[…\]|\[\.\.\.\]", quote) if skel(p)]


class InputError(Exception):
    """An input file cannot be read; the message names the file."""


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        raise InputError(f"cannot read {path}: not valid UTF-8") from None
    except OSError as exc:
        raise InputError(f"cannot read {path}: {exc.strerror or exc}") from None


def read_lines(path: Path) -> list[str]:
    return read_text(path).split("\n")


def read_pages(path: Path) -> dict[int, str]:
    parts = re.split(r"\[\[page (\d+)\]\]", read_text(path))
    return {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}


def check_lines(name: str, lines: list[str], spans: list[tuple[int, int]], quote: str) -> str | None:
    """Return a failure reason or None. One line either side of each span is allowed."""
    parts = pieces(quote)
    if not parts:
        return "empty quotation"
    windows = [skel("\n".join(lines[max(0, a - 2) : b + 1])) for a, b in spans]
    if any(all(skel(p) in w for p in parts) for w in windows):
        return None
    where = [i + 1 for i, l in enumerate(lines) if all(skel(p) in skel(l) for p in parts)]
    return f"not at {name} line {spans[0][0]} (found at: {where[:4] or 'nowhere'})"


def check_pages(pages: dict[int, str], spans: list[tuple[int, int]], quote: str) -> str | None:
    parts = pieces(quote)
    if not parts:
        return "empty quotation"
    windows = [skel("".join(pages.get(q, "") for q in range(a - 1, b + 2))) for a, b in spans]
    if any(all(skel(p) in w for p in parts) for w in windows):
        return None
    where = [p for p in sorted(pages) if all(skel(x) in skel(pages[p]) for x in parts)]
    return f"not at book page {spans[0][0]} (found at: {where[:4] or 'nowhere'})"


def spans_of(m: re.Match) -> tuple[list[tuple[int, int]], str]:
    """The (first, last) spans named by a match, and the quotation. 'N and M' is two spans."""
    a = int(m.group(1))
    b = int(m.group(3) or a)
    if m.group(2) == "and":
        return [(a, a), (b, b)], m.group(4)
    return [(a, b)], m.group(4)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--baseline", required=True, type=Path)
    parser.add_argument("--later", required=True, type=Path)
    parser.add_argument("--draft", type=Path)
    parser.add_argument("--book", type=Path)
    parser.add_argument("files", nargs="+", type=Path, metavar="FILE")
    args = parser.parse_args(argv)

    try:
        sources: dict[str, list[str] | None] = {
            "baseline": read_lines(args.baseline),
            "later": read_lines(args.later),
            "draft": read_lines(args.draft) if args.draft else None,
        }
        pages = read_pages(args.book) if args.book else None
        reports = [(path, read_lines(path)) for path in args.files]
    except InputError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    total_failures = 0
    for path, report_lines in reports:
        counts = {"baseline": 0, "later": 0, "draft": 0, "book": 0}
        not_checked = 0
        failures: list[tuple[int, str, str]] = []
        for number, line in enumerate(report_lines, 1):
            for form, regex in LINE_FORMS.items():
                for m in regex.finditer(line):
                    counts[form] += 1
                    spans, quote = spans_of(m)
                    if len(quote.split()) > MAX_WORDS:
                        failures.append((number, f"{LABELS[form]} quotation longer than {MAX_WORDS} words", quote[:70]))
                        continue
                    lines = sources[form]
                    if lines is None:
                        failures.append((number, f"no --{form} file given to check against", quote[:70]))
                        continue
                    reason = check_lines(LABELS[form], lines, spans, quote)
                    if reason:
                        failures.append((number, reason, quote[:70]))
            for m in BOOK_FORM.finditer(line):
                counts["book"] += 1
                spans, quote = spans_of(m)
                if len(quote.split()) > MAX_WORDS:
                    failures.append((number, f"book quotation longer than {MAX_WORDS} words", quote[:70]))
                    continue
                if pages is None:
                    not_checked += 1
                    continue
                reason = check_pages(pages, spans, quote)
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
