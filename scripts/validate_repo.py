#!/usr/bin/env python3
"""Offline consistency checks for the research repository.

Checks
  1. Front matter: every notes file, chapter and report starts with YAML front matter
     containing the fields the protocol requires.
  2. Citation keys: every [@key] in review/, reports/, agenda/, the evidence matrix and
     the glossary exists in bibliography/references.bib and has verification = verified
     or corrected.
  3. Marr tags: every chapter uses at least one [Marr:C|A|I] tag.
  4. Framing report (warnings only): occurrences of excluded framing terms in
     review/ and reports/, so a human can confirm each is a refutation context.
  5. Verification records: every JSON file in bibliography/verification/ parses as a
     JSON array of dicts and each record has the protocol's required fields.
  6. Semantics area (ADR-0004 / ADR-0005): every Markdown file in semantics/ except
     README.md has front matter with title and imported or created; every JSON file in
     semantics/research/verification/ (if present) parses as a JSON array of dicts with
     the required verification fields.

Exit status is 1 if any error-level check fails, 0 otherwise. Warnings never fail.
Usage: python3 scripts/validate_repo.py [--strict-notes]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TITLE = "Symbolic cognition across minds and machines"
NOTES_DIR = ROOT / "research_notes" / TITLE
REVIEW_DIR = ROOT / "review"
REPORTS_DIR = ROOT / "reports"
AGENDA_DIR = ROOT / "agenda"
SEMANTICS_DIR = ROOT / "semantics"
SEMANTICS_VERIF_DIR = SEMANTICS_DIR / "research" / "verification"


def EVIDENCE_FILES() -> list[Path]:
    """The assembled evidence matrix and its domain sections, if present."""
    out = [p for p in [ROOT / "bibliography" / "evidence_matrix.md"] if p.exists()]
    sect = ROOT / "bibliography" / "evidence_matrix"
    return out + (sorted(sect.glob("*.md")) if sect.is_dir() else [])
BIB = ROOT / "bibliography" / "references.bib"
VERIF_DIR = ROOT / "bibliography" / "verification"

NOTE_FIELDS = {"id", "slug", "title", "status", "created"}
CHAPTER_FIELDS = {"title", "status", "sources"}
VERIF_FIELDS = {"key", "authors", "year", "title", "status"}
OK_STATUSES = {"verified", "corrected"}

CITE_RE = re.compile(r"(?<![\w.])@([A-Za-z][\w:-]*[A-Za-z0-9])")
BRACKET_RE = re.compile(r"\[[^\]]*@[^\]]*\]")
MARR_RE = re.compile(r"\[Marr:(?:C|A|I)(?:/(?:C|A|I))*\]")
FRAMING_TERMS = [
    "bayesian", "predictive processing", "predictive coding", "free energy",
    "free-energy", "next-token", "next token", "autocomplete",
]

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


def parse_bib(path: Path) -> dict[str, dict[str, str]]:
    entries: dict[str, dict[str, str]] = {}
    if not path.exists():
        return entries
    text = path.read_text(encoding="utf-8")
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", text):
        key = m.group(2)
        start = m.end()
        depth, i = 1, start
        while i < len(text) and depth:
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
            i += 1
        body = text[start:i - 1]
        fields = {
            f.group(1).lower(): f.group(2)
            for f in re.finditer(r"(\w+)\s*=\s*[{\"](.*?)[}\"]\s*,?\s*$", body, re.M)
        }
        fields["_type"] = m.group(1).lower()
        if key in entries:
            errors.append(f"bib: duplicate key {key}")
        entries[key] = fields
    return entries


def cited_keys(text: str) -> set[str]:
    keys: set[str] = set()
    for block in BRACKET_RE.findall(text):
        keys.update(CITE_RE.findall(block))
    return keys


def check_notes(strict: bool) -> None:
    if not NOTES_DIR.exists():
        warnings.append("notes: directory missing")
        return
    for p in sorted(NOTES_DIR.glob("*.md")):
        fm = front_matter(p)
        rel = p.relative_to(ROOT)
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


def check_synthesis(bib: dict[str, dict[str, str]]) -> None:
    files = (sorted(REVIEW_DIR.glob("*.md")) + sorted(REPORTS_DIR.glob("*.md")) + sorted(AGENDA_DIR.glob("*.md"))
             + sorted(EVIDENCE_FILES()) + sorted(p for p in [ROOT / "docs" / "02_glossary.md"] if p.exists()))
    for p in files:
        rel = p.relative_to(ROOT)
        if p.name.lower() == "readme.md":
            continue
        fm = front_matter(p)
        if fm is None:
            errors.append(f"{rel}: no front matter")
        else:
            missing = CHAPTER_FIELDS - fm.keys()
            if missing:
                errors.append(f"{rel}: front matter missing {sorted(missing)}")
        text = p.read_text(encoding="utf-8")
        for key in sorted(cited_keys(text)):
            if key not in bib:
                errors.append(f"{rel}: cites @{key}, not in references.bib")
            else:
                status = bib[key].get("verification", "").strip().lower()
                if status not in OK_STATUSES:
                    errors.append(f"{rel}: cites @{key} with verification={status or 'missing'}")
        if p.parent == REVIEW_DIR and not MARR_RE.search(text):
            errors.append(f"{rel}: no [Marr:...] tags")
        lower = text.lower()
        for term in FRAMING_TERMS:
            n = lower.count(term)
            if n:
                warnings.append(f"{rel}: framing term '{term}' x{n} (confirm refutation/exclusion context)")


def check_verification_dir(verif_dir: Path) -> None:
    if not verif_dir.exists():
        return
    for p in sorted(verif_dir.glob("*.json")):
        rel = p.relative_to(ROOT)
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


def check_verification() -> None:
    check_verification_dir(VERIF_DIR)


def check_semantics() -> None:
    """ADR-0004 / ADR-0005: front matter in semantics/ and verification JSON in semantics/research/verification/."""
    if SEMANTICS_DIR.exists():
        for p in sorted(SEMANTICS_DIR.rglob("*.md")):
            rel = p.relative_to(ROOT)
            if p.name.lower() == "readme.md":
                continue
            fm = front_matter(p)
            if fm is None:
                errors.append(f"{rel}: no front matter")
                continue
            if "title" not in fm:
                errors.append(f"{rel}: front matter missing ['title']")
            if not ({"imported", "created"} & fm.keys()):
                errors.append(f"{rel}: front matter needs 'imported' or 'created'")
    check_verification_dir(SEMANTICS_VERIF_DIR)


def main() -> int:
    strict = "--strict-notes" in sys.argv
    bib = parse_bib(BIB)
    if not BIB.exists():
        warnings.append("bibliography/references.bib not found; citation checks skipped")
    check_notes(strict)
    check_verification()
    check_synthesis(bib)
    check_semantics()
    for w in warnings:
        print(f"WARNING  {w}")
    for e in errors:
        print(f"ERROR    {e}")
    n_ok = sum(1 for v in bib.values() if v.get("verification", "").lower() in OK_STATUSES)
    print(f"\n{len(bib)} bib entries ({n_ok} verified/corrected); {len(errors)} errors; {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
