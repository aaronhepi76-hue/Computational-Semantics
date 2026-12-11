#!/usr/bin/env python3
"""Apply amendments to the body of the later text and write a generated draft.

Usage:
    python3 scripts/build_revision_draft.py --later PATH [--amendments FILE ...]
        --out DIR --date YYYY-MM-DD [--check] [--expect-sha256 HEX]

The body is the later text from its line 13 to the end, byte for byte. Its SHA-256
is compared with the recorded value before anything else happens. Amendments are
exact old and new whole-line blocks (see parse_amendments); each is applied to the
draft as it then stands, in the order given. Exit 0 on success, 2 on any failure.
Standard library only.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import difflib
import hashlib
import json
from pathlib import Path
import re
import sys

BODY_START_LINE = 13  # repository line of the later text where the body starts
RECORDED_BODY_SHA256 = "bfd540c9d9e85b4ab6cc09b86510adfecdff9599de1c2565bb72a71ed9679c24"

KINDS = ("replace", "insert_after", "delete")
BLOCKS_BY_KIND = {
    "replace": ("OLD", "NEW"),
    "insert_after": ("ANCHOR", "NEW"),
    "delete": ("OLD",),
}
REQUIRED_FIELDS = ("kind", "later lines", "findings", "decision", "reason")
OPTIONAL_FIELDS = ("derivations",)

HEADING_RE = re.compile(r"^### Amendment (\d+\.\d+[a-z]?)\s*$")
AMENDMENT_START_RE = re.compile(r"^### Amendment\b")
NEAR_HEADING_RE = re.compile(r"^#+\s*amendment\b", re.IGNORECASE)
OTHER_HEADING_RE = re.compile(r"^#{1,3}(?!#)\s")
FIELD_RE = re.compile(r"^- (kind|later lines|findings|decision|derivations|reason):[ \t]*(.*?)[ \t]*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class AmendmentError(Exception):
    """An amendment cannot be parsed or applied. Names the amendment and the reason."""

    def __init__(self, amendment_id: str, reason: str, detail: str = "") -> None:
        self.amendment_id = amendment_id
        self.reason = reason
        self.detail = detail
        message = f"amendment {amendment_id}: {reason}"
        super().__init__(f"{message} ({detail})" if detail else message)


@dataclass
class Amendment:
    id: str
    kind: str
    later_lines: str
    findings: str
    decision: str
    derivations: str | None = None
    reason: str = ""
    old: list[str] | None = None
    new: list[str] | None = None
    anchor: list[str] | None = None
    source: str = ""


# ---------------------------------------------------------------------------
# Parsing
# ---------------------------------------------------------------------------


def _read_block(lines: list[str], i: int, amendment_id: str, source: str) -> tuple[list[str], int]:
    """lines[i] is a block label. Return the block content and the index after the closing fence."""
    label = lines[i]
    j = i + 1
    while j < len(lines) and lines[j].strip() == "":
        j += 1
    if j >= len(lines) or lines[j] != "~~~text":
        raise AmendmentError(amendment_id, "malformed", f"{source}: {label} is not followed by a ~~~text fence")
    start = j + 1
    end = start
    while end < len(lines) and lines[end] != "~~~":
        end += 1
    if end >= len(lines):
        raise AmendmentError(amendment_id, "malformed", f"{source}: {label} block has no closing ~~~ fence")
    content = lines[start:end]
    if not content:
        raise AmendmentError(amendment_id, "malformed", f"{source}: {label} block is empty")
    if content[0].strip() == "" or content[-1].strip() == "":
        raise AmendmentError(amendment_id, "malformed", f"{source}: {label} block starts or ends with a blank line")
    return content, end + 1


def _build_amendment(amendment_id: str, fields: dict[str, str], blocks: dict[str, list[str]], source: str) -> Amendment:
    for name in REQUIRED_FIELDS:
        if not fields.get(name):
            raise AmendmentError(amendment_id, "malformed", f"{source}: missing field '{name}'")
    kind = fields["kind"]
    if kind not in KINDS:
        raise AmendmentError(amendment_id, "malformed", f"{source}: unknown kind '{kind}'")
    if tuple(sorted(blocks)) != tuple(sorted(BLOCKS_BY_KIND[kind])):
        raise AmendmentError(
            amendment_id,
            "malformed",
            f"{source}: kind '{kind}' needs blocks {', '.join(BLOCKS_BY_KIND[kind])}, found {', '.join(sorted(blocks)) or 'none'}",
        )
    return Amendment(
        id=amendment_id,
        kind=kind,
        later_lines=fields["later lines"],
        findings=fields["findings"],
        decision=fields["decision"],
        derivations=fields.get("derivations") or None,
        reason=fields["reason"],
        old=blocks.get("OLD"),
        new=blocks.get("NEW"),
        anchor=blocks.get("ANCHOR"),
        source=source,
    )


def parse_amendments(text: str, source: str) -> list[Amendment]:
    """Parse every amendment in a markdown file. Everything else is prose and is ignored."""
    lines = text.split("\n")
    amendments: list[Amendment] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if NEAR_HEADING_RE.match(line) and not HEADING_RE.match(line):
            raise AmendmentError("?", "malformed", f"{source} line {i + 1}: bad amendment heading {line!r}")
        if not AMENDMENT_START_RE.match(line):
            if line in ("OLD", "NEW", "ANCHOR") or line == "~~~text":
                raise AmendmentError("?", "malformed", f"{source} line {i + 1}: {line!r} outside an amendment")
            i += 1
            continue
        heading = HEADING_RE.match(line)
        if heading is None:
            raise AmendmentError("?", "malformed", f"{source} line {i + 1}: bad amendment heading {line!r}")
        amendment_id = heading.group(1)
        fields: dict[str, str] = {}
        blocks: dict[str, list[str]] = {}
        i += 1
        while i < len(lines):
            line = lines[i]
            if NEAR_HEADING_RE.match(line) and not HEADING_RE.match(line):
                raise AmendmentError("?", "malformed", f"{source} line {i + 1}: bad amendment heading {line!r}")
            if AMENDMENT_START_RE.match(line) or OTHER_HEADING_RE.match(line):
                break
            if line in ("OLD", "NEW", "ANCHOR"):
                if line in blocks:
                    raise AmendmentError(amendment_id, "malformed", f"{source}: block {line} given twice")
                blocks[line], i = _read_block(lines, i, amendment_id, source)
                continue
            if line == "~~~text":
                raise AmendmentError(amendment_id, "malformed", f"{source} line {i + 1}: fence without OLD, NEW or ANCHOR label")
            field = FIELD_RE.match(line)
            if field:
                if field.group(1) in fields:
                    raise AmendmentError(amendment_id, "malformed", f"{source}: field '{field.group(1)}' given twice")
                fields[field.group(1)] = field.group(2)
            i += 1
        amendments.append(_build_amendment(amendment_id, fields, blocks, source))
    return amendments


# ---------------------------------------------------------------------------
# Applying
# ---------------------------------------------------------------------------


def _find_runs(lines: list[str], block: list[str]) -> list[int]:
    k = len(block)
    return [s for s in range(len(lines) - k + 1) if lines[s : s + k] == block]


def _locate(lines: list[str], block: list[str], amendment_id: str) -> int:
    hits = _find_runs(lines, block)
    if not hits:
        raise AmendmentError(amendment_id, "not found")
    if len(hits) > 1:
        raise AmendmentError(amendment_id, f"found {len(hits)} times")
    return hits[0]


def _apply_all(
    body: list[str], amendments: list[Amendment], fate: dict[int, tuple[str, str]] | None = None
) -> tuple[list[str], list[str]]:
    """Apply in order. If `fate` is given it receives, for each later line that was
    replaced or deleted, ("replaced" | "deleted", amendment id)."""
    seen: set[str] = set()
    for am in amendments:
        if am.id in seen:
            raise AmendmentError(am.id, "malformed", "duplicate id")
        seen.add(am.id)

    lines = list(body)
    origins = [f"L{BODY_START_LINE + n}" for n in range(len(body))]

    def note(indexes: range | list[int], what: str, amendment_id: str) -> None:
        if fate is None:
            return
        for n in indexes:
            if origins[n].startswith("L"):
                fate[int(origins[n][1:])] = (what, amendment_id)

    for am in amendments:
        tag = f"A{am.id}"
        if am.kind == "replace":
            assert am.old is not None and am.new is not None
            s = _locate(lines, am.old, am.id)
            e = s + len(am.old)
            note(range(s, e), "replaced", am.id)
            lines[s:e] = am.new
            origins[s:e] = [tag] * len(am.new)
        elif am.kind == "insert_after":
            assert am.anchor is not None and am.new is not None
            s = _locate(lines, am.anchor, am.id)
            e = s + len(am.anchor)
            if e < len(lines) and lines[e] != "":
                raise AmendmentError(am.id, "malformed", "the line after the anchor is not blank")
            lines[e:e] = ["", *am.new]
            origins[e:e] = [tag] * (len(am.new) + 1)
        else:  # delete
            assert am.old is not None
            s = _locate(lines, am.old, am.id)
            e = s + len(am.old)
            if e < len(lines) and lines[e] == "":
                e += 1
            elif s > 0 and lines[s - 1] == "":
                s -= 1
            note(range(s, e), "deleted", am.id)
            del lines[s:e]
            del origins[s:e]
    return lines, origins


def apply_amendments(body: list[str], amendments: list[Amendment]) -> tuple[list[str], list[str]]:
    """Return the new lines and, for each, its origin: L<repository line> or A<amendment id>."""
    return _apply_all(body, amendments)


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

DRAFT_HEADER_LINES = 9  # fixed whatever the input; the draft body starts on line 11
METHOD_LINE = (
    "LLM-assisted amendments applied by script to the owner's later text; not edited by hand. "
    "Nothing in it is approved until the owner says so."
)


def _yaml(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def draft_header(date: str, later_name: str, body_sha: str, amendment_ids: list[str]) -> list[str]:
    header = [
        "---",
        f"title: {_yaml('Generated revision draft of the later text of the semantics')}",
        f"created: {date}",
        f"status: {_yaml('generated; not the baseline; not edited by hand; rebuilt by scripts/build_revision_draft.py')}",
        f"method: {_yaml(METHOD_LINE)}",
        f"source: {_yaml(f'{later_name}, lines 13 to the end (body SHA-256 {body_sha}), plus the amendments listed')}",
        f"amendments: {_yaml(', '.join(amendment_ids) if amendment_ids else 'none')}",
        'layer: "semantics (generated draft; see semantics/README.md)"',
        "---",
    ]
    assert len(header) == DRAFT_HEADER_LINES
    return header


def _fence(content: list[str]) -> tuple[str, str]:
    longest = max((len(m.group(1)) for l in content if (m := re.match(r"\s{0,3}(~+)", l))), default=0)
    bar = "~" * max(3, longest + 1)
    return f"{bar}text", bar


def _cell(value: str | None) -> str:
    return (value or "").replace("|", "\\|")


def choose_marks(old: list[str], new: list[str]) -> tuple[str, str, str, str]:
    """The four marks (removed open, removed close, added open, added close) for one
    amendment: [- -] {+ +}, each lengthened by one sign while either text contains any of them."""
    text = "\n".join(old) + "\n" + "\n".join(new)
    n = 1
    while True:
        marks = ("[" + "-" * n, "-" * n + "]", "{" + "+" * n, "+" * n + "}")
        if not any(m in text for m in marks):
            return marks
        n += 1


def _mark_words(old: str, new: str, marks: tuple[str, str, str, str]) -> str:
    ro, rc, ao, ac = marks
    a = re.findall(r"\S+|\s+", old)
    b = re.findall(r"\S+|\s+", new)
    out: list[str] = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            out.append("".join(a[i1:i2]))
            continue
        if i2 > i1:
            out.append(ro + "".join(a[i1:i2]) + rc)
        if j2 > j1:
            out.append(ao + "".join(b[j1:j2]) + ac)
    return "".join(out)


def word_diff(old: list[str], new: list[str], marks: tuple[str, str, str, str] | None = None) -> list[str]:
    """Word-level marks in the style of git diff --word-diff (see choose_marks for the marks).
    One marked line per paragraph pair when both blocks have as many lines, else one marked block."""
    marks = marks or choose_marks(old, new)
    if len(old) == len(new):
        return [_mark_words(o, n, marks) for o, n in zip(old, new)]
    return _mark_words("\n".join(old), "\n".join(new), marks).split("\n")


def build_difference(
    date: str,
    old_body: list[str],
    new_body: list[str],
    amendments: list[Amendment],
) -> str:
    out = [
        "---",
        f"title: {_yaml('Difference between the later text and the generated draft')}",
        f"created: {date}",
        'status: "generated; not edited by hand"',
        f"method: {_yaml(METHOD_LINE)}",
        'layer: "semantics (generated draft; see semantics/README.md)"',
        "---",
        "",
        "# Amendments",
        "",
    ]
    if amendments:
        out += [
            "| id | kind | later lines | findings | decision | derivations | reason | file |",
            "|---|---|---|---|---|---|---|---|",
        ]
        for am in amendments:
            cells = [am.id, am.kind, am.later_lines, am.findings, am.decision, am.derivations, am.reason, am.source]
            out.append("| " + " | ".join(_cell(c) for c in cells) + " |")
    else:
        out.append("No amendments were applied.")
    for am in amendments:
        out += ["", f"## Amendment {am.id}", ""]
        for label, block in (("Anchor", am.anchor), ("Old text", am.old), ("New text", am.new)):
            if block is None:
                continue
            opener, closer = _fence(block)
            out += [f"{label}:", "", opener, *block, closer, ""]
        if am.kind == "replace":
            assert am.old is not None and am.new is not None
            ro, rc, ao, ac = marks = choose_marks(am.old, am.new)
            marked = word_diff(am.old, am.new, marks)
            opener, closer = _fence(marked)
            out += [
                "Changed words:",
                "",
                f"Removed words are marked {ro}like this{rc} and added words {ao}like this{ac}.",
                "",
                opener,
                *marked,
                closer,
                "",
            ]
    out += ["", "# Unified difference of the two bodies", ""]
    diff = list(difflib.unified_diff(old_body, new_body, "later_text_body", "draft_body", lineterm="", n=3))
    opener, closer = _fence(diff)
    out += [opener, *diff, closer, ""]
    return "\n".join(out)


def build_line_map(
    old_body: list[str],
    new_origins: list[str],
    fate: dict[int, tuple[str, str]],
) -> str:
    base = DRAFT_HEADER_LINES + 1  # draft line of the body's first line is base + 1
    draft_line_of_origin: dict[str, int] = {}
    kept: dict[int, int] = {}
    for n, origin in enumerate(new_origins):
        if origin.startswith("L"):
            kept[int(origin[1:])] = base + n + 1
        else:
            draft_line_of_origin.setdefault(origin, base + n + 1)
    rows = ["later_line\tdraft_line\tstatus"]
    referenced: set[int] = set()
    for n in range(len(old_body)):
        later = BODY_START_LINE + n
        if later in kept:
            rows.append(f"{later}\t{kept[later]}\tsame")
        else:
            what, amendment_id = fate[later]
            if what == "replaced":
                line = draft_line_of_origin.get(f"A{amendment_id}")
                if line is not None:
                    referenced.add(line)
                rows.append(f"{later}\t{'' if line is None else line}\treplaced by {amendment_id}")
            else:
                rows.append(f"{later}\t\tdeleted by {amendment_id}")
    for n, origin in enumerate(new_origins):
        draft_line = base + n + 1
        if origin.startswith("A") and draft_line not in referenced:
            rows.append(f"\t{draft_line}\tinserted by {origin[1:]}")
    return "\n".join(rows) + "\n"


# ---------------------------------------------------------------------------
# Command line
# ---------------------------------------------------------------------------


def _fail(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 2


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--later", required=True, type=Path)
    parser.add_argument("--amendments", nargs="+", action="extend", default=[], type=Path)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--date")
    parser.add_argument("--check", action="store_true", help="validate only; write nothing")
    parser.add_argument("--expect-sha256", default=RECORDED_BODY_SHA256)
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:  # argparse exits with 2 on bad usage, which is our failure code
        return int(exc.code or 0)
    if not args.check and (args.out is None or args.date is None):
        return _fail("--out and --date are required unless --check is given")
    if args.date is not None and not DATE_RE.match(args.date):
        return _fail(f"--date must look like YYYY-MM-DD, got {args.date!r}")

    try:
        raw = args.later.read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return _fail(f"cannot read {args.later}: {exc}")
    all_lines = raw.split("\n")
    if len(all_lines) < BODY_START_LINE:
        return _fail(f"{args.later} has fewer than {BODY_START_LINE} lines")
    body_text = "\n".join(all_lines[BODY_START_LINE - 1 :])
    body_sha = hashlib.sha256(body_text.encode("utf-8")).hexdigest()
    if body_sha != args.expect_sha256.lower():
        return _fail(
            f"SHA-256 of the body of {args.later} (from line {BODY_START_LINE}) is {body_sha}, "
            f"expected {args.expect_sha256}; nothing was written"
        )
    ends_with_newline = body_text.endswith("\n")
    body = body_text.split("\n")
    if ends_with_newline:
        body.pop()

    amendments: list[Amendment] = []
    try:
        for path in args.amendments:
            try:
                text = path.read_bytes().decode("utf-8")
            except (OSError, UnicodeDecodeError) as exc:
                return _fail(f"cannot read {path}: {exc}")
            amendments += parse_amendments(text, str(path))
        fate: dict[int, tuple[str, str]] = {}
        new_body, origins = _apply_all(body, amendments, fate)
    except AmendmentError as exc:
        return _fail(str(exc))

    if args.check:
        print(f"check ok: {len(amendments)} amendment(s) apply; {len(body)} lines in, {len(new_body)} lines out; nothing written")
        return 0

    ids = [am.id for am in amendments]
    newline = "\n" if ends_with_newline else ""
    draft = (
        "\n".join([*draft_header(args.date, args.later.name, body_sha, ids), ""]) + "\n"
        + "\n".join(new_body) + newline
    )
    files = {
        "cfs_revision_draft.md": draft,
        "difference_from_later_text.md": build_difference(args.date, body, new_body, amendments),
        "line_map.tsv": build_line_map(body, origins, fate),
    }
    args.out.mkdir(parents=True, exist_ok=True)
    for name, content in files.items():
        with open(args.out / name, "w", encoding="utf-8", newline="") as handle:
            handle.write(content)
    print(
        f"wrote {', '.join(files)} to {args.out}: {len(amendments)} amendment(s), "
        f"{len(body)} lines in, {len(new_body)} lines out, body SHA-256 {body_sha}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
