#!/usr/bin/env python3
"""Offline consistency checks for the research repository.

Checks
  1. Required Layer 1 (research_notes/), Layer 2a (bibliography/verification/), and
     semantics/ baseline + verification artifacts exist and are non-empty.
  2. Front matter: every notes file, synthesis file, and non-README semantics Markdown
     file starts with YAML front matter containing the fields the protocol requires.
  3. Citation keys: every citation that pandoc renders in review/, reports/, agenda/,
     the evidence matrix and the glossary ([@key], [-@key], bare @key, @{key}, and keys in
     YAML metadata such as nocite) exists in bibliography/references.bib and has
     verification = verified or corrected; nocite @* and empty keys are refused. With
     pandoc on PATH the keys come from pandoc's own parse (pandoc -t json), the reader
     `make pdf` uses; without it an approximate scanner is used and a warning is printed
     (--require-pandoc makes that an error). Synthesis files cannot exist without
     bibliography/references.bib.
  4. Marr tags: every notes file (warning) and every review chapter under review/
     (error) uses at least one [Marr:C|A|I] tag.
  5. Framing report (warnings only): occurrences of excluded framing terms in
     synthesis layers, so a human can confirm each is a refutation context.
  6. Verification records: every JSON file in bibliography/verification/ and
     semantics/research/verification/ parses as a JSON array of dicts and each record
     has the protocol's required fields.
  7. Semantics containment (ADR-0006): in review/, reports/ and agenda/, references to
     the Claude Fable Semantics and the harness (CFS, Claude Fable, fable_harness, the
     harness mode names, paths into semantics/) appear only inside the one section
     headed "## Relation to the semantics and harness (non-evidential)" or in
     "## Review log", and only the Review log, the report's "Method and review note" or
     a references heading may follow that section. Sections are pandoc's level-1 and
     level-2 headings; footnotes and reference links count where they are used; text
     is NFKC-normalised. The evidence matrix, chapter digests (review/digests/) and the
     glossary are blind: no such references and no such section.

Exit status is 1 if any error-level check fails, 0 otherwise. Warnings never fail.
Usage: python3 scripts/validate_repo.py [--strict-notes] [--require-bib] [--require-synthesis] [--require-pandoc]
"""
from __future__ import annotations

import argparse
from collections.abc import Sequence
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from typing import NamedTuple
import unicodedata

ROOT = Path(__file__).resolve().parent.parent
TITLE = "Symbolic cognition across minds and machines"
NOTES_DIR = ROOT / "research_notes" / TITLE
REVIEW_DIR = ROOT / "review"
REPORTS_DIR = ROOT / "reports"
AGENDA_DIR = ROOT / "agenda"
SEMANTICS_DIR = ROOT / "semantics"
SEMANTICS_VERIF_DIR = SEMANTICS_DIR / "research" / "verification"
BIB = ROOT / "bibliography" / "references.bib"
VERIF_DIR = ROOT / "bibliography" / "verification"

_DEFAULT_ROOT = ROOT
_DEFAULT_NOTES_DIR = NOTES_DIR
_DEFAULT_REVIEW_DIR = REVIEW_DIR
_DEFAULT_REPORTS_DIR = REPORTS_DIR
_DEFAULT_AGENDA_DIR = AGENDA_DIR
_DEFAULT_SEMANTICS_DIR = SEMANTICS_DIR
_DEFAULT_SEMANTICS_VERIF_DIR = SEMANTICS_VERIF_DIR
_DEFAULT_BIB = BIB
_DEFAULT_VERIF_DIR = VERIF_DIR


class _RepoPaths(NamedTuple):
    root: Path
    notes_dir: Path
    review_dir: Path
    reports_dir: Path
    agenda_dir: Path
    semantics_dir: Path
    semantics_verif_dir: Path
    bib: Path
    verif_dir: Path
    glossary: Path
    evidence_md: Path
    evidence_dir: Path


def _resolve_paths(root: Path | None = None) -> _RepoPaths:
    if root is not None:
        sem_dir = root / "semantics"
        return _RepoPaths(
            root=root,
            notes_dir=root / "research_notes" / TITLE,
            review_dir=root / "review",
            reports_dir=root / "reports",
            agenda_dir=root / "agenda",
            semantics_dir=sem_dir,
            semantics_verif_dir=sem_dir / "research" / "verification",
            bib=root / "bibliography" / "references.bib",
            verif_dir=root / "bibliography" / "verification",
            glossary=root / "docs" / "02_glossary.md",
            evidence_md=root / "bibliography" / "evidence_matrix.md",
            evidence_dir=root / "bibliography" / "evidence_matrix",
        )

    base = ROOT
    root_overridden = ROOT != _DEFAULT_ROOT
    sem_dir = (
        SEMANTICS_DIR
        if (SEMANTICS_DIR != _DEFAULT_SEMANTICS_DIR or not root_overridden)
        else base / "semantics"
    )
    return _RepoPaths(
        root=base,
        notes_dir=(
            NOTES_DIR
            if (NOTES_DIR != _DEFAULT_NOTES_DIR or not root_overridden)
            else base / "research_notes" / TITLE
        ),
        review_dir=(
            REVIEW_DIR
            if (REVIEW_DIR != _DEFAULT_REVIEW_DIR or not root_overridden)
            else base / "review"
        ),
        reports_dir=(
            REPORTS_DIR
            if (REPORTS_DIR != _DEFAULT_REPORTS_DIR or not root_overridden)
            else base / "reports"
        ),
        agenda_dir=(
            AGENDA_DIR
            if (AGENDA_DIR != _DEFAULT_AGENDA_DIR or not root_overridden)
            else base / "agenda"
        ),
        semantics_dir=sem_dir,
        semantics_verif_dir=(
            SEMANTICS_VERIF_DIR
            if (SEMANTICS_VERIF_DIR != _DEFAULT_SEMANTICS_VERIF_DIR or not root_overridden)
            else sem_dir / "research" / "verification"
        ),
        bib=BIB if (BIB != _DEFAULT_BIB or not root_overridden) else base / "bibliography" / "references.bib",
        verif_dir=(
            VERIF_DIR
            if (VERIF_DIR != _DEFAULT_VERIF_DIR or not root_overridden)
            else base / "bibliography" / "verification"
        ),
        glossary=base / "docs" / "02_glossary.md",
        evidence_md=base / "bibliography" / "evidence_matrix.md",
        evidence_dir=base / "bibliography" / "evidence_matrix",
    )


def _rel(path: Path, base_root: Path) -> Path:
    try:
        return path.relative_to(base_root)
    except ValueError:
        return path


def EVIDENCE_FILES(root: Path | None = None) -> list[Path]:
    """The assembled evidence matrix and its domain sections, if present."""
    base = ROOT if root is None else root
    out = [p for p in [base / "bibliography" / "evidence_matrix.md"] if p.exists()]
    sect = base / "bibliography" / "evidence_matrix"
    return out + (sorted(sect.rglob("*.md")) if sect.is_dir() else [])


NOTE_FIELDS = {"id", "slug", "title", "status", "created"}
CHAPTER_FIELDS = {"title", "status", "sources"}
VERIF_FIELDS = {"key", "authors", "year", "title", "status"}
OK_STATUSES = {"verified", "corrected"}

# Pandoc citation syntax: a key starts with a letter, digit or underscore and may contain
# internal punctuation from :.#$%&-+?<>~/ (trailing punctuation is not part of the key);
# @{...} allows any characters but braces. @ preceded by a word character (an e-mail
# address), a backslash (an escaped @) or another @ is not a citation.
_PANDOC_KEY = r"\w(?:\w|[:.#$%&\-+?<>~/](?=\w))*"
CITE_RE = re.compile(r"(?<![\w\\@])@(?:\{([^{}]*)\}|(" + _PANDOC_KEY + r"))")
NOCITE_ALL_RE = re.compile(r"(?<![\w\\@])@\*")
_FENCE_RE = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})")
_MASK_RES = [
    re.compile(r"<!--.*?-->", re.DOTALL),          # HTML comments
    re.compile(r"(`+)(?!`).*?(?<!`)\1(?!`)"),       # inline code spans
    re.compile(r"<[A-Za-z][A-Za-z0-9+.-]*:[^>\s]*>"),  # autolinks
    re.compile(r"<[^>\s@]+@[^>\s]+>"),              # e-mail autolinks
    re.compile(r"\]\([^)\s]*(?:\s+\"[^\"]*\")?\)"),    # link and image targets
]
MARR_RE = re.compile(r"\[Marr:(?:C|A|I)(?:/(?:C|A|I))*\]")
FRAMING_TERMS = [
    "bayesian", "predictive processing", "predictive coding", "free energy",
    "free-energy", "next-token", "next token", "autocomplete",
]

# ADR-0006: material about the Claude Fable Semantics and the harness is confined to one
# marked, non-evidential section in review/, reports/ and agenda/.
RELATION_TITLE = "Relation to the semantics and harness (non-evidential)"
RELATION_HEADING = f"## {RELATION_TITLE}"
REVIEW_LOG_TITLE = "Review log"
# Level-1/2 headings that may follow the relation section.
AFTER_RELATION_TITLES = {"review log", "method and review note", "references", "bibliography"}
RELATION_HEADING_RE = re.compile(
    r"^##[ \t]+Relation to the semantics and harness \(non-evidential\)[ \t]*#*[ \t]*(?:\{[^{}]*\})?[ \t]*$",
    re.IGNORECASE,
)
REVIEW_LOG_HEADING_RE = re.compile(r"^##[ \t]+Review log[ \t]*#*[ \t]*(?:\{[^{}]*\})?[ \t]*$", re.IGNORECASE)
SECTION_BREAK_RE = re.compile(r"^#{1,2}[ \t]+\S")
SEMANTICS_TOKEN_RE = re.compile(
    r"(?<![A-Za-z0-9])CFS(?![A-Za-z])"
    r"|(?i:\bclaude[\s_-]+fable\b)"
    r"|(?i:\bfable[\s_-]+harness\b)"
    r"|(?i:\bstrengthened[_-]v1\b)|(?i:\bstrict[_-]baseline\b)"
    r"|(?<![\w./:-])(?:\.{1,2}/)*semantics/"
    r"(?:claude_fable|research\b|audit\b|spec\b|(?i:readme)\b|[\w*.-]*(?:/|\.(?:md|json|py|txt)\b)|(?=[\s`)\]'\",;]|$))"
    r"|(?i:computational-semantics/(?:blob|tree|raw)/[^/\s]+/semantics/)"
)

# pandoc is used when present; tests may set PANDOC to None to force the fallback.
PANDOC: str | None = shutil.which("pandoc")
_BLOCK_TYPES = {
    "Para", "Plain", "Header", "BlockQuote", "OrderedList", "BulletList", "DefinitionList",
    "HorizontalRule", "Table", "Div", "LineBlock", "Figure",
}

errors: list[str] = []
warnings: list[str] = []


def front_matter(path: Path) -> dict[str, str] | None:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    fields: dict[str, str] = {}
    for line in text[3:end].splitlines():
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            fields[m.group(1)] = m.group(2).strip()
    return fields


def _parse_bib_fields(fields_text: str, key: str, err_list: list[str]) -> dict[str, str]:
    fields: dict[str, str] = {}
    j = 0
    m_len = len(fields_text)
    field_name_re = re.compile(r"([A-Za-z_][\w-]*)\s*=\s*")

    while j < m_len:
        while j < m_len:
            if fields_text[j].isspace() or fields_text[j] == ",":
                j += 1
            elif fields_text[j] == "%":
                nl = fields_text.find("\n", j)
                j = m_len if nl == -1 else nl + 1
            else:
                break
        if j >= m_len:
            break

        fm_name = field_name_re.match(fields_text, j)
        if not fm_name:
            err_list.append(f"bib: malformed field in {key} near {fields_text[j:j + 24]!r}")
            break
        fname = fm_name.group(1).lower()
        j = fm_name.end()

        parts: list[str] = []
        while True:
            while j < m_len and fields_text[j].isspace():
                j += 1
            if j >= m_len:
                break
            ch = fields_text[j]
            if ch == "{":
                j += 1
                v_start = j
                depth = 1
                escaped = False
                while j < m_len and depth > 0:
                    c = fields_text[j]
                    if escaped:
                        escaped = False
                    elif c == "\\":
                        escaped = True
                    elif c == "{":
                        depth += 1
                    elif c == "}":
                        depth -= 1
                    j += 1
                if depth != 0:
                    err_list.append(f"bib: unterminated field '{fname}' in {key}")
                    parts.append(fields_text[v_start:j])
                    break
                parts.append(fields_text[v_start : j - 1])
            elif ch == '"':
                j += 1
                v_start = j
                depth = 0
                escaped = False
                closed = False
                while j < m_len:
                    c = fields_text[j]
                    if escaped:
                        escaped = False
                    elif c == "\\":
                        escaped = True
                    elif c == "{":
                        depth += 1
                    elif c == "}" and depth > 0:
                        depth -= 1
                    elif c == '"' and depth == 0:
                        closed = True
                        j += 1
                        break
                    j += 1
                if not closed:
                    err_list.append(f"bib: unterminated field '{fname}' in {key}")
                    parts.append(fields_text[v_start:j])
                    break
                parts.append(fields_text[v_start : j - 1])
            else:
                v_start = j
                while j < m_len and fields_text[j] not in ",#\n\r%":
                    j += 1
                parts.append(fields_text[v_start:j].strip())

            while j < m_len and fields_text[j].isspace():
                j += 1
            if j < m_len and fields_text[j] == "#":
                j += 1
                continue
            break

        raw_val = "".join(parts)
        fields[fname] = " ".join(raw_val.split())

    return fields


def parse_bib(path: Path, errors_out: list[str] | None = None) -> dict[str, dict[str, str]]:
    err_list = errors if errors_out is None else errors_out
    entries: dict[str, dict[str, str]] = {}
    if not path.exists():
        return entries

    text = path.read_text(encoding="utf-8")
    n = len(text)
    pos = 0
    entry_head_re = re.compile(r"@([A-Za-z_][\w-]*)\s*([{(])")
    key_split_re = re.compile(r"^\s*([^,\s{}()]+)\s*(?:,(.*))?$", re.S)

    while pos < n:
        while pos < n and text[pos].isspace():
            pos += 1
        if pos >= n:
            break
        if text[pos] == "%":
            nl = text.find("\n", pos)
            pos = n if nl == -1 else nl + 1
            continue
        if text[pos] != "@":
            pos += 1
            continue

        m = entry_head_re.match(text, pos)
        if not m:
            pos += 1
            continue

        entry_type = m.group(1).lower()
        open_delim = m.group(2)
        body_start = m.end()
        i = body_start

        if open_delim == "{":
            brace_depth = 1
            entry_brace_base = 1
            in_quote = False
            escaped = False
            while i < n and brace_depth > 0:
                ch = text[i]
                if escaped:
                    escaped = False
                elif ch == "\\":
                    escaped = True
                elif ch == '"' and brace_depth == entry_brace_base:
                    in_quote = not in_quote
                elif ch == "{":
                    brace_depth += 1
                elif ch == "}":
                    brace_depth -= 1
                i += 1
            terminated = brace_depth == 0
        else:
            paren_depth = 1
            brace_depth = 0
            in_quote = False
            escaped = False
            while i < n and paren_depth > 0:
                ch = text[i]
                if escaped:
                    escaped = False
                elif ch == "\\":
                    escaped = True
                elif ch == '"' and brace_depth == 0:
                    in_quote = not in_quote
                elif ch == "{":
                    brace_depth += 1
                elif ch == "}" and brace_depth > 0:
                    brace_depth -= 1
                elif ch == "(" and brace_depth == 0 and not in_quote:
                    paren_depth += 1
                elif ch == ")" and brace_depth == 0 and not in_quote:
                    paren_depth -= 1
                i += 1
            terminated = paren_depth == 0

        if not terminated:
            err_list.append(f"bib: unterminated @{entry_type} entry")
            break

        body = text[body_start : i - 1]
        pos = i

        if entry_type in {"comment", "preamble", "string"}:
            continue

        km = key_split_re.match(body)
        if not km:
            err_list.append(f"bib: missing key in @{entry_type} entry")
            continue

        key = km.group(1)
        fields_text = km.group(2) or ""
        fields = _parse_bib_fields(fields_text, key, err_list)
        fields["_type"] = entry_type
        if key in entries:
            err_list.append(f"bib: duplicate key {key}")
        entries[key] = fields

    return entries


def _mask_non_citation_text(text: str) -> str:
    """Blank out text in which pandoc does not parse citations."""
    out: list[str] = []
    fence: str | None = None
    for line in text.split("\n"):
        m = _FENCE_RE.match(line)
        if fence is None and m:
            fence = m.group(1)[0] * len(m.group(1))
            out.append("")
            continue
        if fence is not None:
            if m and m.group(1).startswith(fence):
                fence = None
            out.append("")
            continue
        out.append(line)
    masked = "\n".join(out)
    for rx in _MASK_RES:
        masked = rx.sub(lambda mm: re.sub(r"[^\n]", " ", mm.group(0)), masked)
    return masked


def cited_keys(text: str) -> set[str]:
    """Citation keys pandoc would render, including bare @key, @{key} and YAML nocite.

    Returns "*" as a key when the text contains nocite-style @* (all entries).
    """
    masked = _mask_non_citation_text(text)
    keys: set[str] = set()
    for braced, plain in CITE_RE.findall(masked):
        key = (braced if braced else plain).strip()
        if key:
            keys.add(key)
    if NOCITE_ALL_RE.search(masked):
        keys.add("*")
    return keys


def _normalize(text: str) -> str:
    """NFKC-normalise and drop format characters (soft hyphen, zero-width joiners...)."""
    text = unicodedata.normalize("NFKC", text)
    return "".join(ch for ch in text if unicodedata.category(ch) != "Cf")


def _token_problems(where: str, text: str) -> list[str]:
    out: list[str] = []
    for m in SEMANTICS_TOKEN_RE.finditer(text):
        ctx = " ".join(text[max(0, m.start() - 40): m.end() + 40].split())
        out.append(f"{where}: {m.group(0)!r} (\u2026{ctx}\u2026)")
    return out


def semantics_references(text: str, *, allow_relation_section: bool) -> tuple[list[str], int]:
    """Approximate, line-based containment scan used only when pandoc is unavailable.

    Returns (problems, n_relation_sections). Paragraphs are joined before matching so that
    multi-word tokens split by a line break are found; problems name the line where the
    paragraph starts. Front matter counts as outside every section.
    """
    import html as _html

    lines = text.split("\n")
    start = 0
    if lines and lines[0].strip() == "---":
        for j in range(1, len(lines)):
            if lines[j].strip() in ("---", "..."):
                start = j + 1
                break
    problems: list[str] = []
    n_relation = 0
    region = "body"
    fence: str | None = None
    para: list[str] = []
    para_start = 0
    para_region = "body"

    def flush() -> None:
        if not para:
            return
        permitted = para_region == "log" or (para_region == "relation" and allow_relation_section)
        if not permitted:
            joined = _normalize(_html.unescape(" ".join(para)))
            problems.extend(_token_problems(f"line {para_start + 1}", joined))
        para.clear()

    for i, line in enumerate(lines):
        if i >= start:
            m = _FENCE_RE.match(line)
            if fence is None and m:
                fence = m.group(1)[0] * len(m.group(1))
            elif fence is not None and m and m.group(1).startswith(fence):
                fence = None
            elif fence is None and SECTION_BREAK_RE.match(line):
                flush()
                if RELATION_HEADING_RE.match(line):
                    region = "relation"
                    n_relation += 1
                elif REVIEW_LOG_HEADING_RE.match(line):
                    region = "log"
                else:
                    region = "body"
        if not line.strip() or i == start:
            flush()
        if not para:
            para_start, para_region = i, region
        para.append(line)
    flush()
    return problems, n_relation


class PandocError(RuntimeError):
    pass


def _ast_text(node: object, out: list[str]) -> None:
    """Visible and hidden text of a pandoc JSON node: strings, code, math, raw HTML/TeX,
    link and image targets; footnotes and reference links appear where they are used."""
    if isinstance(node, list):
        for x in node:
            _ast_text(x, out)
        return
    if not isinstance(node, dict):
        return
    t = node.get("t")
    if t is None:  # a metadata map
        for v in node.values():
            _ast_text(v, out)
            out.append("\n")
        return
    c = node.get("c")
    if t in ("Str", "MetaString"):
        out.append(c)
    elif t in ("MetaInlines", "MetaBlocks", "MetaList", "MetaMap"):
        _ast_text(c, out)
        out.append("\n")
    elif t in ("Space", "SoftBreak", "LineBreak"):
        out.append(" ")
    elif t in ("Code", "CodeBlock", "Math", "RawInline", "RawBlock"):
        out.append(f" {c[1]} \n" if t in ("CodeBlock", "RawBlock") else f" {c[1]} ")
    elif t in ("Link", "Image"):
        _ast_text(c[1], out)
        out.append(f" {c[2][0]} {c[2][1]} ")
    elif t == "Cite":
        _ast_text(c[1], out)
    elif c is not None:
        _ast_text(c, out)
        if t in _BLOCK_TYPES:
            out.append("\n")


def _ast_cites(node: object, keys: set[str]) -> None:
    if isinstance(node, list):
        for x in node:
            _ast_cites(x, keys)
    elif isinstance(node, dict):
        if node.get("t") == "Cite":
            for cit in node["c"][0]:
                keys.add(cit.get("citationId", ""))
        for v in node.values():
            if isinstance(v, (list, dict)):
                _ast_cites(v, keys)


def pandoc_parse(path: Path) -> dict:
    """pandoc's JSON parse of a Markdown file, with the reader `make pdf` uses."""
    assert PANDOC is not None
    try:
        proc = subprocess.run(
            [PANDOC, "-f", "markdown", "-t", "json", str(path)],
            capture_output=True, text=True, timeout=300, check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise PandocError(str(exc)) from exc
    if proc.returncode != 0:
        msg = " ".join(proc.stderr.split())[:400] or f"exit status {proc.returncode}"
        raise PandocError(msg)
    return json.loads(proc.stdout)


def ast_cited_keys(doc: dict) -> set[str]:
    """Every citation id in a pandoc document, metadata included ("*" for nocite @*)."""
    keys: set[str] = set()
    _ast_cites(doc.get("meta", {}), keys)
    _ast_cites(doc.get("blocks", []), keys)
    return keys


def ast_semantics_references(doc: dict, *, allow_relation_section: bool) -> tuple[list[str], int, list[str]]:
    """ADR-0006 containment on pandoc's parse.

    Returns (problems, n_relation_sections, order_problems). Sections are top-level
    level-1 and level-2 headings (ATX or setext); a heading inside a comment, code, a
    div or a quote is not a section break. Metadata counts as outside every section.
    """
    problems: list[str] = []
    order: list[str] = []
    meta_out: list[str] = []
    _ast_text(doc.get("meta", {}), meta_out)
    problems.extend(_token_problems("front matter", _normalize("".join(meta_out))))
    region, title, n_relation, seen_relation = "body", "(before the first heading)", 0, False
    for block in doc.get("blocks", []):
        if block.get("t") == "Header" and block["c"][0] <= 2:
            h: list[str] = []
            _ast_text(block["c"][2], h)
            title = " ".join(_normalize("".join(h)).split())
            folded = title.casefold()
            is_relation = folded == RELATION_TITLE.casefold()
            if seen_relation and not is_relation and folded not in AFTER_RELATION_TITLES:
                order.append(
                    f"section {title!r} follows the '{RELATION_HEADING}' section; only "
                    "'Review log', 'Method and review note' or a references heading may follow it"
                )
            if is_relation:
                region, seen_relation = "relation", True
                n_relation += 1
            elif folded == REVIEW_LOG_TITLE.casefold():
                region = "log"
            else:
                region = "body"
        permitted = region == "log" or (region == "relation" and allow_relation_section)
        if not permitted:
            out: list[str] = []
            _ast_text(block, out)
            problems.extend(_token_problems(f"section {title!r}", _normalize("".join(out))))
    return problems, n_relation, order


def check_notes(
    strict: bool,
    *,
    root: Path | None = None,
    notes_dir: Path | None = None,
) -> None:
    paths = _resolve_paths(root)
    nd = paths.notes_dir if notes_dir is None else notes_dir
    if not nd.is_dir():
        errors.append(f"notes: required directory {_rel(nd, paths.root)} missing")
        return

    note_files = [p for p in sorted(nd.rglob("*.md")) if p.name.lower() != "readme.md"]
    if not note_files:
        errors.append(f"notes: required directory {_rel(nd, paths.root)} contains no markdown files")
        return

    for p in note_files:
        fm = front_matter(p)
        rel = _rel(p, paths.root)
        if fm is None:
            errors.append(f"{rel}: no front matter")
            continue
        missing = NOTE_FIELDS - fm.keys()
        if missing:
            errors.append(f"{rel}: front matter missing {sorted(missing)}")
        if fm.get("status", "").strip("\"'") != "verified":
            (errors if strict else warnings).append(f"{rel}: status is {fm.get('status')!r}, not verified")
        text = p.read_text(encoding="utf-8")
        if not MARR_RE.search(text):
            warnings.append(f"{rel}: no [Marr:...] tags")


def check_synthesis(
    bib: dict[str, dict[str, str]],
    *,
    root: Path | None = None,
    require_bib: bool = False,
    require_synthesis: bool = False,
    paths: _RepoPaths | None = None,
) -> None:
    p_info = _resolve_paths(root) if paths is None else paths
    require_bib = require_bib or require_synthesis

    synth_dirs = [
        ("review/", p_info.review_dir),
        ("reports/", p_info.reports_dir),
        ("agenda/", p_info.agenda_dir),
        ("bibliography/evidence_matrix/", p_info.evidence_dir),
    ]
    for label, d in synth_dirs:
        if d.exists():
            non_readme = (
                [f for f in sorted(d.rglob("*.md")) if f.name.lower() != "readme.md"]
                if d.is_dir()
                else []
            )
            if not d.is_dir() or not non_readme:
                errors.append(f"synthesis: {label} exists but contains no non-README markdown files")

    review_files = (
        [f for f in sorted(p_info.review_dir.rglob("*.md")) if f.name.lower() != "readme.md"]
        if p_info.review_dir.is_dir()
        else []
    )
    report_files = (
        [f for f in sorted(p_info.reports_dir.rglob("*.md")) if f.name.lower() != "readme.md"]
        if p_info.reports_dir.is_dir()
        else []
    )
    agenda_files = (
        [f for f in sorted(p_info.agenda_dir.rglob("*.md")) if f.name.lower() != "readme.md"]
        if p_info.agenda_dir.is_dir()
        else []
    )
    evidence_files = [
        f for f in EVIDENCE_FILES(root=p_info.root) if f.name.lower() != "readme.md"
    ]
    glossary_files = [p_info.glossary] if p_info.glossary.is_file() else []

    synth_files = review_files + report_files + agenda_files + evidence_files + glossary_files

    if synth_files and not p_info.bib.exists():
        errors.append("synthesis: synthesis files exist but bibliography/references.bib is missing")

    if require_bib:
        if not p_info.bib.exists():
            errors.append("bib: bibliography/references.bib is required but missing")
        elif len(bib) == 0:
            errors.append("bib: bibliography/references.bib is required but contains 0 entries")

    if require_synthesis:
        if not review_files:
            errors.append("synthesis: review/ is required but has no markdown chapters")
        if not report_files:
            errors.append("synthesis: reports/ is required but has no markdown reports")
        if not agenda_files:
            errors.append("synthesis: agenda/ is required but has no markdown agenda files")
        if not evidence_files:
            errors.append("synthesis: bibliography/evidence_matrix is required but missing/empty")
        if not glossary_files:
            errors.append("synthesis: docs/02_glossary.md is required but missing")

    if not synth_files and not p_info.bib.exists() and not require_bib:
        warnings.append(
            "optional Layers 2b-4 synthesis artifacts and bibliography/references.bib not yet present; "
            "citation checks skipped"
        )
    elif p_info.bib.exists() and len(bib) == 0 and not require_bib:
        warnings.append("bibliography/references.bib exists but contains 0 entries")

    for p in synth_files:
        rel = _rel(p, p_info.root)
        fm = front_matter(p)
        if fm is None:
            errors.append(f"{rel}: no front matter")
        else:
            missing = CHAPTER_FIELDS - fm.keys()
            if missing:
                errors.append(f"{rel}: front matter missing {sorted(missing)}")
        text = p.read_text(encoding="utf-8")
        blind = p in evidence_files or p in glossary_files or p.is_relative_to(p_info.review_dir / "digests")
        doc = None
        if PANDOC is not None:
            try:
                doc = pandoc_parse(p)
            except PandocError as exc:
                errors.append(f"{rel}: pandoc could not parse the file ({exc}); `make pdf` would fail too")
        if doc is not None:
            keys = ast_cited_keys(doc)
            problems, n_relation, order = ast_semantics_references(doc, allow_relation_section=not blind)
        else:
            keys = cited_keys(text)
            problems, n_relation = semantics_references(text, allow_relation_section=not blind)
            order = []
        if "*" in keys:
            errors.append(f"{rel}: nocite @* would cite every bibliography entry, including unverified ones")
            keys.discard("*")
        if "" in keys:
            errors.append(f"{rel}: has an empty citation key (@{{}})")
            keys.discard("")
        for key in sorted(keys):
            if key not in bib:
                errors.append(f"{rel}: cites @{key}, not in references.bib")
            else:
                status = bib[key].get("verification", "").strip().lower()
                if status not in OK_STATUSES:
                    errors.append(f"{rel}: cites @{key} with verification={status or 'missing'}")
        if p.is_relative_to(p_info.review_dir) and not MARR_RE.search(text):
            errors.append(f"{rel}: no [Marr:...] tags")
        if blind and n_relation:
            errors.append(
                f"{rel}: has a '{RELATION_HEADING}' section, but the evidence matrix, digests and "
                "glossary must not refer to the semantics or the harness (ADR-0006)"
            )
        elif n_relation > 1:
            errors.append(f"{rel}: {n_relation} '{RELATION_HEADING}' sections; at most one is allowed (ADR-0006)")
        if not blind:
            for o in order:
                errors.append(f"{rel}: {o} (ADR-0006)")
        for prob in problems:
            where = "in a layer that must not refer to the semantics or the harness" if blind else (
                f"outside the '{RELATION_HEADING}' section"
            )
            errors.append(f"{rel}: {prob} refers to the semantics or the harness {where} (ADR-0006)")
        lower = text.lower()
        for term in FRAMING_TERMS:
            n = lower.count(term)
            if n:
                warnings.append(f"{rel}: framing term '{term}' x{n} (confirm refutation/exclusion context)")


def check_verification_dir(
    verif_dir: Path,
    *,
    root: Path | None = None,
    required: bool = False,
    label: str = "verification",
) -> None:
    paths = _resolve_paths(root)
    rel_dir = _rel(verif_dir, paths.root)
    if not verif_dir.is_dir():
        if required:
            errors.append(f"{label}: required directory {rel_dir} missing")
        return

    json_files = sorted(verif_dir.rglob("*.json"))
    if required and not json_files:
        errors.append(f"{label}: required directory {rel_dir} contains no JSON files")
        return

    for p in json_files:
        rel = _rel(p, paths.root)
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{rel}: invalid JSON ({exc})")
            continue
        if not isinstance(data, list):
            errors.append(f"{rel}: top level is not a JSON array")
            continue
        for i, rec in enumerate(data):
            if not isinstance(rec, dict):
                errors.append(f"{rel}[{i}]: record is not a JSON object")
                continue
            missing = VERIF_FIELDS - set(rec)
            if missing:
                errors.append(f"{rel}[{i}]: missing {sorted(missing)}")


def check_verification(
    *,
    root: Path | None = None,
    verif_dir: Path | None = None,
) -> None:
    paths = _resolve_paths(root)
    vd = paths.verif_dir if verif_dir is None else verif_dir
    check_verification_dir(vd, root=paths.root, required=True, label="verification")


def check_semantics(
    *,
    root: Path | None = None,
    semantics_dir: Path | None = None,
    semantics_verif_dir: Path | None = None,
) -> None:
    """ADR-0004 / ADR-0005: baseline + front matter in semantics/ and verification JSON in semantics/research/verification/."""
    paths = _resolve_paths(root)
    sd = paths.semantics_dir if semantics_dir is None else semantics_dir
    svd = paths.semantics_verif_dir if semantics_verif_dir is None else semantics_verif_dir

    if not sd.is_dir():
        errors.append(f"semantics: required directory {_rel(sd, paths.root)} missing")
    else:
        baseline = sd / "claude_fable_semantics.md"
        if not baseline.is_file():
            errors.append(f"semantics: required baseline {_rel(baseline, paths.root)} missing")

        content_md = [
            p for p in sorted(sd.rglob("*.md")) if p.name.lower() != "readme.md"
        ]
        if not content_md:
            errors.append(
                f"semantics: required directory {_rel(sd, paths.root)} contains no non-README markdown files"
            )
        for p in content_md:
            rel = _rel(p, paths.root)
            fm = front_matter(p)
            if fm is None:
                errors.append(f"{rel}: no front matter")
                continue
            title_val = fm.get("title", "").strip().strip("\"'")
            if "title" not in fm or not title_val:
                errors.append(f"{rel}: front matter missing or empty 'title'")
            has_prov_date = any(
                fm.get(k, "").strip().strip("\"'") for k in ("imported", "created") if k in fm
            )
            if not has_prov_date:
                errors.append(f"{rel}: front matter needs non-empty 'imported' or 'created'")

    check_verification_dir(
        svd, root=paths.root, required=True, label="semantics-verification"
    )


def _build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Offline consistency checks for the research repository."
    )
    parser.add_argument(
        "--strict-notes",
        action="store_true",
        help="Treat unverified notes files (status != 'verified') as errors.",
    )
    parser.add_argument(
        "--require-bib",
        action="store_true",
        help="Fail if bibliography/references.bib is missing or contains 0 entries.",
    )
    parser.add_argument(
        "--require-pandoc",
        action="store_true",
        help="Fail if pandoc is not on PATH (without it, citation and ADR-0006 checks are approximate).",
    )
    parser.add_argument(
        "--require-synthesis",
        action="store_true",
        help="Fail unless bibliography/references.bib and all synthesis layers exist and are non-empty.",
    )
    return parser


def main(argv: Sequence[str] | None = None, root: Path | None = None) -> int:
    errors.clear()
    warnings.clear()

    args = _build_arg_parser().parse_args(list(argv) if argv is not None else None)
    strict = bool(args.strict_notes)
    require_synthesis = bool(args.require_synthesis)
    require_bib = bool(args.require_bib or require_synthesis)

    paths = _resolve_paths(root)
    bib = parse_bib(paths.bib)
    if PANDOC is None:
        msg = (
            "pandoc not found on PATH: citation and ADR-0006 containment checks use an "
            "approximate scanner; install pandoc for exact checks"
        )
        (errors if args.require_pandoc else warnings).append(msg)

    check_notes(strict, root=paths.root, notes_dir=paths.notes_dir)
    check_verification(root=paths.root, verif_dir=paths.verif_dir)
    check_synthesis(
        bib,
        root=paths.root,
        require_bib=require_bib,
        require_synthesis=require_synthesis,
        paths=paths,
    )
    check_semantics(
        root=paths.root,
        semantics_dir=paths.semantics_dir,
        semantics_verif_dir=paths.semantics_verif_dir,
    )

    for w in warnings:
        print(f"WARNING  {w}")
    for e in errors:
        print(f"ERROR    {e}")
    n_ok = sum(1 for v in bib.values() if v.get("verification", "").lower() in OK_STATUSES)
    print(f"\n{len(bib)} bib entries ({n_ok} verified/corrected); {len(errors)} errors; {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
