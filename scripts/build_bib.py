#!/usr/bin/env python3
# ---
# file: scripts/build_bib.py
# title: Build bibliography/references.bib from the citation-verification records
# project: Symbolic cognition across minds and machines
# layer: 2 (bibliography)
# created: 2026-12-05
# method: LLM-assisted; written and run by the bibliography step of workflows/bibliography.js
# inputs: bibliography/verification/*.json
# outputs: bibliography/references.bib
# ---
"""Merge the per-citation verification records into one BibTeX bibliography.

Input
  Every ``bibliography/verification/NN_slug_pK.json`` file: a JSON array of records
  with the fields key, entry_type, authors, year, title, venue, volume, issue, pages,
  publisher, doi, url, peer_reviewed, status, claim_fidelity, evidence_url, note
  (protocol section 4). ``NN_slug`` names the notes file the records came from.

Merge rules
  * Records with ``status = not_found`` are excluded.
  * Records that share a key are grouped into works. Two records describe the SAME
    work if their DOIs are equal, or their normalised titles are equal, or one
    normalised title is the other plus a subtitle and the years differ by at most one.
  * Same key, same work: one entry. The base record is the first that has status
    verified or corrected, then a DOI, then the most filled-in fields (ties: the record
    from the lowest-numbered notes file). ``verification`` is the base record's status;
    ``fidelity`` is the most conservative claim fidelity over all the records
    (misrepresented > partially > supported > not_checked).
  * Same key, DIFFERENT works: a key collision. It is reported and the build stops.
    ``--fix-collisions`` resolves it: the work first cited in the lowest-numbered notes
    file keeps the key; each later work gets the first free suffixed key (key + a, b,
    ...), which is written into the verification JSON and into the notes file that cites
    it for that work (whole-word replacement of the key in that notes file only).
  * Different keys, same work (aliases): every key keeps its own entry, because notes
    and chapters may cite either; ``--report`` lists the groups.

Output format (scripts/validate_repo.py reads one ``field = {value}`` per line)
  * Entry types: article (journal), inproceedings (booktitle), incollection
    (booktitle, editor parsed from the venue when given, publisher), book (publisher,
    series), phdthesis (school), misc (preprints, reports, op-eds, blogs, reference
    works; outlet or archive in howpublished). Records whose venue is a preprint server
    become misc.
  * author/editor as "Family, Given and Family, Given"; corporate authors braced.
  * Titles: acronyms and mixed-case words are braced; in sentence-case titles every
    capitalised word after the first (including the first word after a colon or
    question mark, so that its capital survives) is braced as a proper noun.
  * Page ranges use "--", including Cell Press ranges with an e-suffix (2627--2639.e4);
    article numbers such as ENEURO.0038-18.2018 are left as they are.
  * &, %, #, _ and $ are escaped in every bibliographic field except url and doi. The
    custom fields verification and fidelity are machine-readable tokens written
    verbatim (not_checked keeps its underscore; styles never print these fields).
  * Custom fields: verification = {verified|corrected|unverifiable},
    fidelity = {supported|partially|misrepresented|not_checked}, and
    note = {preprint} (preprint not peer reviewed) or {non-peer-reviewed}
    (article, proceedings paper or misc item the verifier marked as not peer reviewed;
    not used for books, chapters and theses).
  * Retractions: a record may carry an optional "retraction" string (the retraction
    notice). It is appended to note ("; "-separated after any preprint or
    non-peer-reviewed token), so that styles that print note show it.
  * Entries sorted by key. No timestamp, so identical input gives identical output.

Usage
  python3 scripts/build_bib.py                    build; stop with exit 1 on key collisions
  python3 scripts/build_bib.py --fix-collisions   rename later works, then build
  python3 scripts/build_bib.py --report           also print a Markdown summary
                                                  (counts, exclusions, unverifiable
                                                  entries, aliases) for the README
  python3 scripts/build_bib.py --check            build in memory only; write nothing

Standard library only.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TITLE = "Symbolic cognition across minds and machines"
VERIF_DIR = ROOT / "bibliography" / "verification"
NOTES_DIR = ROOT / "research_notes" / TITLE
BIB = ROOT / "bibliography" / "references.bib"

OK_STATUSES = ("verified", "corrected")
STATUS_RANK = {"verified": 0, "corrected": 0, "unverifiable": 1, "not_found": 2}
FIDELITY_RANK = {"misrepresented": 3, "partially": 2, "supported": 1, "not_checked": 0}
PREPRINT_RE = re.compile(
    r"\b(arxiv|biorxiv|medrxiv|psyarxiv|ecoevorxiv|socarxiv|edarxiv|ssrn|lingbuzz|"
    r"research square|preprints\.org|osf preprints|preprint)\b", re.I)
PREPRINT_DOI_PREFIXES = ("10.48550/", "10.1101/", "10.31234/", "10.31219/", "10.32942/",
                         "10.21203/", "10.2139/ssrn")
THESIS_RE = re.compile(r"\b(doctoral dissertation|ph\.?\s?d\.? (thesis|dissertation)|doctoral thesis)\b", re.I)
SMALL_WORDS = set("""a an the and or but nor for of on in to at by with from as into via vs
versus is are be do does not its it their his her what when why how who whom which that
than this these those up out over under about without within between among after before
through can cannot""".split())
EDGE_PUNCT = "\"'“”‘’«»()[]{},.;:?!*"
PARTICLES = {"de", "De", "van", "Van", "von", "Von", "der", "Der", "den", "ten", "Ten",
             "la", "La", "le", "Le", "du", "Du", "di", "Di", "da", "Da", "del", "Del", "dos"}
CORPORATE_RE = re.compile(r"\b(Group|Consortium|consortium|Committee|Collaboration|Project|Team)\b")


# ---------------------------------------------------------------------------- input

def load_records() -> list[dict]:
    """All verification records, in notes-file order, each tagged with its source."""
    recs: list[dict] = []
    for order, path in enumerate(sorted(VERIF_DIR.glob("*.json"))):
        data = json.loads(path.read_text(encoding="utf-8"))
        for i, rec in enumerate(data):
            rec = dict(rec)
            rec["_file"] = path.name
            rec["_note"] = re.sub(r"_p\d+\.json$", "", path.name)
            rec["_order"] = (order, i)
            recs.append(rec)
    return recs


def norm_title(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return " ".join(re.sub(r"[^a-z0-9 ]+", " ", s).split())


def norm_doi(s: str) -> str:
    s = (s or "").strip()
    s = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:\s*)", "", s, flags=re.I)
    return s.lower()


def family(author: str) -> str:
    return norm_title(author.split(",")[0])


def same_work(a: dict, b: dict) -> bool:
    da, db = norm_doi(a.get("doi")), norm_doi(b.get("doi"))
    if da and da == db:
        return True
    ta, tb = norm_title(a.get("title")), norm_title(b.get("title"))
    if not ta or not tb:
        return False
    if ta == tb:
        return True
    short, long_ = sorted((ta, tb), key=len)
    if len(short.split()) >= 3 and long_.startswith(short + " "):
        return abs(int(a.get("year") or 0) - int(b.get("year") or 0)) <= 1
    return False


def cluster(recs: list[dict]) -> list[list[dict]]:
    """Group records of one key into works, ordered by first appearance."""
    groups: list[list[dict]] = []
    for r in sorted(recs, key=lambda r: r["_order"]):
        for g in groups:
            if any(same_work(r, m) for m in g):
                g.append(r)
                break
        else:
            groups.append([r])
    return groups


def completeness(r: dict) -> int:
    fields = ("authors", "year", "title", "venue", "volume", "issue", "pages", "publisher", "doi", "url")
    return sum(1 for f in fields if r.get(f))


def pick_base(group: list[dict]) -> dict:
    return sorted(group, key=lambda r: (STATUS_RANK.get(r["status"], 9),
                                        0 if norm_doi(r.get("doi")) else 1,
                                        -completeness(r), r["_order"]))[0]


# ----------------------------------------------------------------------- collisions

def find_collisions(by_key: dict[str, list[dict]]) -> dict[str, list[list[dict]]]:
    return {k: g for k, recs in sorted(by_key.items()) if len(g := cluster(recs)) > 1}


def describe(r: dict) -> str:
    names = [a.split(",")[0] for a in r.get("authors") or []] or ["?"]
    who = names[0] + (" et al." if len(names) > 2 else f" & {names[1]}" if len(names) == 2 else "")
    return f'{who} {r["year"]}, "{r["title"]}", {r["venue"] or r["publisher"]}'


def fix_collisions(collisions: dict[str, list[list[dict]]], all_keys: set[str]) -> list[str]:
    """Give each later work a suffixed key in its verification JSON and notes file."""
    log: list[str] = []
    for key, groups in collisions.items():
        for g in groups[1:]:
            new = next(key + s for s in "abcdefghijklmnopqrstuvwxyz" if key + s not in all_keys)
            all_keys.add(new)
            for r in g:
                jpath = VERIF_DIR / r["_file"]
                text = jpath.read_text(encoding="utf-8")
                pat = re.compile(r'("key"\s*:\s*")' + re.escape(key) + '"')
                text, n = pat.subn(r"\g<1>" + new + '"', text)
                jpath.write_text(text, encoding="utf-8")
                npath = NOTES_DIR / f'{r["_note"]}.md'
                ntext = npath.read_text(encoding="utf-8")
                wpat = re.compile(r"(?<![A-Za-z0-9_])" + re.escape(key) + r"(?![A-Za-z0-9_])")
                ntext, m = wpat.subn(new, ntext)
                npath.write_text(ntext, encoding="utf-8")
                log.append(f"{key} -> {new}: {describe(r)} "
                           f"({n} record in {r['_file']}; {m} occurrences in {npath.name})")
    return log


# ------------------------------------------------------------------------ formatting

def escape(s: str) -> str:
    s = " ".join(str(s).split())
    s = s.replace("{", "").replace("}", "") if s.count("{") != s.count("}") else s
    return re.sub(r"(?<!\\)([&%#_$])", r"\\\1", s)


def is_acronymish(core: str) -> bool:
    """True if any hyphen/slash part looks like an acronym or mixed-case name (DNA, fMRI, GPT-4)."""
    for part in re.split(r"[-/–]", core):
        letters = [c for c in part if c.isalpha()]
        if not letters:
            continue
        upper = sum(1 for c in letters if c.isupper())
        if upper >= 2 or any(c.isupper() for c in part[1:]) or (part[0].isdigit() and upper >= 1):
            return True
    return False


def has_capital_part(core: str) -> bool:
    return any(p[:1].isupper() for p in re.split(r"[-/–]", core))


def protect_title(title: str) -> str:
    """Brace acronyms and proper nouns so BibTeX styles keep their case."""
    tokens = title.split()
    after_colon = [False] * len(tokens)     # sentence starts: skipped when voting on case style
    for i in range(1, len(tokens)):
        prev = tokens[i - 1].rstrip("\"'”’)")
        after_colon[i] = prev.endswith((":", "?", "!", "—")) or (
            prev.endswith(".") and not re.fullmatch(r"[A-Z]\.|[A-Z]\.[A-Z]\.|e\.g\.|i\.e\.|vs\.|et al\.", prev.lstrip("\"'“‘(")))
    votes = []
    for i, tok in enumerate(tokens):
        core = tok.strip(EDGE_PUNCT)
        if i == 0 or after_colon[i] or not core or not core[0].isalpha():
            continue
        if core.lower() in SMALL_WORDS or len(core) < 4 or is_acronymish(core):
            continue
        votes.append(core[0].isupper())
    title_case = bool(votes) and sum(votes) / len(votes) >= 0.6
    out = []
    for i, tok in enumerate(tokens):
        core = tok.strip(EDGE_PUNCT)
        if not core or not any(c.isalpha() for c in core):
            out.append(tok)
            continue
        lead = len(tok) - len(tok.lstrip(EDGE_PUNCT))
        pre, post = tok[:lead], tok[lead + len(core):]
        protect = is_acronymish(core) or (not title_case and i > 0 and has_capital_part(core))
        out.append(pre + ("{" + core + "}" if protect else core) + post)
    return " ".join(out)


def bib_name(name: str) -> str:
    name = " ".join(name.split())
    parts = [p.strip() for p in name.split(",")]
    if len(parts) == 1:
        return "{" + name + "}"
    if len(parts) == 3:                       # "Family, Given, Jr." -> "Family, Jr., Given"
        return f"{parts[0]}, {parts[2]}, {parts[1]}"
    return name


def given_family(name: str) -> str:
    """'R. K. Larson' -> 'Larson, R. K.'; single tokens and corporate names kept."""
    name = " ".join(name.split()).strip(" ,;")
    name = re.sub(r"^the\s+", "", name, flags=re.I)
    if CORPORATE_RE.search(name):
        return "{" + name + "}"
    toks = name.split()
    if len(toks) == 1:
        return name
    i = len(toks) - 1
    while i > 1 and toks[i - 1] in PARTICLES:
        i -= 1
    return " ".join(toks[i:]) + ", " + " ".join(toks[:i])


ED_MARK = re.compile(r"\b(?:Vol\.\s*Ed|series\s+Ed|Ed\.-in-Chief|[Ee]ds?|[Ee]ditors?)\b\.?")


def parse_collection_venue(venue: str) -> dict[str, str]:
    """Split an incollection venue into booktitle, editor, series, chapter, edition."""
    out: dict[str, str] = {}
    m = None
    for m_ in re.finditer(r"\(([^()]*)\)", venue):
        if ED_MARK.search(m_.group(1)) and not re.fullmatch(r"\s*\d+(st|nd|rd|th)\s+ed\.?\s*", m_.group(1)):
            m = m_
    if not m:
        out["booktitle"] = venue.strip()
        return out
    inner, rest = m.group(1), venue[m.end():].strip(" ,")
    book = venue[:m.start()].strip(" ,")
    editors: list[str] = []
    series: list[str] = []
    for seg in [s.strip() for s in inner.split(";") if s.strip()]:
        if re.search(r"series\s+Ed|Ed\.-in-Chief", seg):
            continue
        if ED_MARK.search(seg):
            names = ED_MARK.sub("", seg).strip(" ,.")
            for n in re.split(r"\s*,\s*&\s*|\s*&\s*|\s*,\s*and\s+|\s+and\s+|\s*,\s*", names):
                if n.strip(" ."):
                    editors.append(given_family(n))
        else:
            series.append(re.sub(r",?\s*Vol\.\s*\d+\s*$", "", seg))
    if rest:
        if mm := re.fullmatch(r"chapter\s+(\w+)", rest, re.I):
            out["chapter"] = mm.group(1)
        elif mm := re.fullmatch(r"(\d+(?:st|nd|rd|th))\s+ed\.?", rest, re.I):
            out["edition"] = mm.group(1)
        else:
            series.append(rest)
    out["booktitle"] = book
    if editors:
        out["editor"] = " and ".join(editors)
    if series:
        out["series"] = "; ".join(series)
    return out


def pages_field(p: str) -> str:
    p = " ".join((p or "").split())
    # "2627-2639.e4" (Cell Press e-suffix) counts as a range; "ENEURO.0038-18.2018" does not
    return re.sub(r"^(\w+)\s*[-–—]+\s*(\w+(?:\.e\d+)?)$", r"\1--\2", p)


def is_preprint(r: dict) -> bool:
    if r.get("peer_reviewed"):
        return False
    doi = norm_doi(r.get("doi"))
    return bool(PREPRINT_RE.search(r.get("venue") or "")) or doi.startswith(PREPRINT_DOI_PREFIXES)


def entry_fields(r: dict) -> tuple[str, list[tuple[str, str]]]:
    """BibTeX entry type and ordered (field, value) pairs for a base record."""
    etype = (r.get("entry_type") or "misc").lower()
    venue = (r.get("venue") or "").strip()
    publisher = (r.get("publisher") or "").strip()
    preprint = is_preprint(r)
    if THESIS_RE.search(venue):
        etype = "phdthesis"
    elif preprint and etype in ("article", "misc"):
        etype = "misc"
    elif etype not in ("article", "inproceedings", "incollection", "book", "misc"):
        etype = "misc"
    f: list[tuple[str, str]] = []
    f.append(("author", " and ".join(escape(bib_name(a)) for a in r.get("authors") or [])))
    coll: dict[str, str] = {}
    if etype == "incollection":
        coll = parse_collection_venue(venue)
        if coll.get("editor"):
            f.append(("editor", escape(coll["editor"])))
    f.append(("title", escape(protect_title(r.get("title") or ""))))
    if etype == "article":
        f.append(("journal", escape(venue)))
    elif etype == "inproceedings":
        f.append(("booktitle", escape(venue)))
    elif etype == "incollection":
        f.append(("booktitle", escape(coll.get("booktitle", venue))))
        for k in ("series", "chapter", "edition"):
            if coll.get(k):
                f.append((k, escape(coll[k])))
    elif etype == "book":
        series = re.sub(r"\s*\((series|Bradford Books)\)\s*$", "", venue)
        if series and norm_title(series) != norm_title(publisher):
            f.append(("series", escape(series)))
    elif etype == "misc":
        f.append(("howpublished", escape(venue or publisher)))
    f.append(("year", str(r.get("year") or "")))
    if etype != "phdthesis":
        f.append(("volume", escape(r.get("volume") or "")))
    if etype in ("article", "inproceedings", "misc"):
        f.append(("number", escape(r.get("issue") or "")))
    if etype == "book":
        f.append(("pagetotal", escape(r.get("pages") or "")))
    elif etype != "phdthesis":
        f.append(("pages", escape(pages_field(r.get("pages") or ""))))
    if etype == "phdthesis":
        school = publisher or re.sub(r".*,\s*", "", venue)
        f.append(("school", escape(school)))
        f.append(("type", "PhD thesis"))
    elif etype in ("book", "incollection", "inproceedings") or (etype == "misc" and publisher
                                                                and norm_title(publisher) not in norm_title(venue)):
        f.append(("publisher", escape(publisher)))
    doi = norm_doi(r.get("doi"))
    if doi:
        f.append(("doi", re.sub(r"^(https?://(dx\.)?doi\.org/|doi:\s*)", "", r["doi"].strip(), flags=re.I)))
    if r.get("url"):
        f.append(("url", r["url"].strip()))
    return etype, [(k, v) for k, v in f if v]


def render(key: str, etype: str, fields: list[tuple[str, str]]) -> str:
    width = max(len(k) for k, _ in fields)
    lines = [f"@{etype}{{{key},"]
    lines += [f"  {k.ljust(width)} = {{{v}}}," for k, v in fields]
    lines[-1] = lines[-1].rstrip(",")
    return "\n".join(lines) + "\n}\n"


# ---------------------------------------------------------------------------- build

def build(recs: list[dict]) -> tuple[dict[str, dict], list[str]]:
    """Merged entries by key, plus warnings about field disagreements."""
    by_key: dict[str, list[dict]] = defaultdict(list)
    for r in recs:
        if r["status"] != "not_found":
            by_key[r["key"]].append(r)
    entries: dict[str, dict] = {}
    warns: list[str] = []
    for key, group in sorted(by_key.items()):
        base = pick_base(group)
        fid = max((r.get("claim_fidelity") or "not_checked" for r in group), key=lambda x: FIDELITY_RANK.get(x, 0))
        etype, fields = entry_fields(base)
        if base["status"] in OK_STATUSES or base["status"] == "unverifiable":
            fields.append(("verification", base["status"]))
        fields.append(("fidelity", fid))
        notes = []
        if is_preprint(base):
            notes.append("preprint")
        elif not base.get("peer_reviewed") and etype in ("article", "inproceedings", "misc"):
            notes.append("non-peer-reviewed")
        retraction = next((r["retraction"].strip() for r in [base] + group
                           if str(r.get("retraction") or "").strip()), "")
        if retraction:
            notes.append(escape(retraction))
        if notes:
            fields.append(("note", "; ".join(notes)))
        entries[key] = {"etype": etype, "fields": fields, "base": base, "records": group, "fidelity": fid}
        for fld in ("year", "doi", "volume", "pages"):
            vals = {pages_field(str(r.get(fld) or "")).lower() for r in group if str(r.get(fld) or "").strip()}
            if len(vals) > 1:
                warns.append(f"{key}: records disagree on {fld}: {sorted(vals)} (used {base.get(fld)!r} from {base['_file']})")
    return entries, warns


def alias_groups(entries: dict[str, dict]) -> list[list[str]]:
    """Keys whose entries describe the same work (same DOI, or same title+first author+year)."""
    parent = {k: k for k in entries}

    def find(k: str) -> str:
        while parent[k] != k:
            k = parent[k]
        return k
    index: dict[tuple, str] = {}
    for k, e in sorted(entries.items()):
        b = e["base"]
        sigs = []
        if norm_doi(b.get("doi")):
            sigs.append(("doi", norm_doi(b["doi"])))
        if b.get("authors"):
            sigs.append(("t", norm_title(b["title"]), family(b["authors"][0]), b.get("year")))
        for s in sigs:
            if s in index:
                parent[find(k)] = find(index[s])
            else:
                index[s] = k
    groups: dict[str, list[str]] = defaultdict(list)
    for k in entries:
        groups[find(k)].append(k)
    return sorted(sorted(g) for g in groups.values() if len(g) > 1)


def short_ref(r: dict) -> str:
    names = [a.split(",")[0] for a in r.get("authors") or []]
    who = names[0] + (" et al." if len(names) > 2 else f" & {names[1]}" if len(names) == 2 else "") if names else "(no authors)"
    venue = r.get("venue") or r.get("publisher") or ""
    title = r.get("title") or "(no title)"
    title += "" if title.endswith((".", "?", "!")) else "."
    return f'{who} ({r.get("year") or "n.d."}). {title}' + (f" {venue}." if venue else "")


def report(recs: list[dict], entries: dict[str, dict]) -> str:
    out = []
    st = Counter(e["base"]["status"] for e in entries.values())
    fid = Counter(e["fidelity"] for e in entries.values())
    et = Counter(e["etype"] for e in entries.values())
    notes = Counter(tok for e in entries.values() for tok in dict(e["fields"]).get("note", "").split("; "))
    out.append(f"Records read: {len(recs)} from {len({r['_file'] for r in recs})} files "
               f"({len({r['_note'] for r in recs})} notes files); distinct keys: {len({r['key'] for r in recs})}; "
               f"entries written: {len(entries)}.\n")
    out.append("| Verification | Entries |\n|---|---|")
    out += [f"| {k} | {st.get(k, 0)} |" for k in ("verified", "corrected", "unverifiable")]
    out.append(f"| not_found (excluded) | {len({r['key'] for r in recs if r['status'] == 'not_found'} - set(entries))} |\n")
    out.append("| Claim fidelity (most conservative over records) | Entries |\n|---|---|")
    out += [f"| {k} | {fid.get(k, 0)} |" for k in ("supported", "partially", "misrepresented", "not_checked")]
    out.append("")
    out.append("| Entry type | Entries |\n|---|---|")
    out += [f"| {k} | {v} |" for k, v in sorted(et.items())]
    out.append("")
    out.append(f"note = preprint: {notes.get('preprint', 0)}; note = non-peer-reviewed: {notes.get('non-peer-reviewed', 0)}\n")
    out.append("### Excluded (not_found)\n")
    for r in recs:
        if r["status"] == "not_found" and r["key"] not in entries:
            out.append(f"- `{r['key']}` ({r['_note']}, {r['_file']}): claimed {short_ref(r)} Verifier: {r.get('note', '')}")
    out.append("\n### Unverifiable entries\n")
    for k, e in sorted(entries.items()):
        if e["base"]["status"] == "unverifiable":
            notes_ = sorted({r["_note"] for r in e["records"]})
            out.append(f"- `{k}`: {short_ref(e['base'])} (notes: {', '.join(notes_)})")
    out.append("\n### Retracted works\n")
    for k, e in sorted(entries.items()):
        if any(str(r.get("retraction") or "").strip() for r in e["records"]):
            notes_ = sorted({r["_note"] for r in e["records"]})
            out.append(f"- `{k}`: {short_ref(e['base'])} {dict(e['fields'])['note']} (notes: {', '.join(notes_)})")
    out.append("\n### Keys whose verifiers disagreed on status\n")
    for k, e in sorted(entries.items()):
        sts = sorted({r["status"] for r in e["records"]})
        if len(set(sts) - {"verified", "corrected"}) and len(sts) > 1:
            per = "; ".join(f"{r['_note'][:2]}: {r['status']}" for r in sorted(e["records"], key=lambda r: r["_order"]))
            out.append(f"- `{k}` ({per}); entry uses {e['base']['status']} (from {e['base']['_file']})")
    out.append("\n### Works under more than one key\n")
    for g in alias_groups(entries):
        b = entries[g[0]]["base"]
        cite = "; ".join(f"`{k}` ({', '.join(sorted({r['_note'][:2] for r in entries[k]['records']}))})" for k in g)
        out.append(f"- {cite}: {short_ref(b)}" + (f" doi:{b['doi']}" if b.get("doi") else ""))
    return "\n".join(out)


def self_check(text: str, entries: dict[str, dict]) -> list[str]:
    """Re-parse the output the way scripts/validate_repo.py does."""
    problems = []
    keys = re.findall(r"^@\w+\{([^,\s]+),$", text, re.M)
    if len(keys) != len(set(keys)):
        problems.append("duplicate keys in output")
    if set(keys) != set(entries):
        problems.append("output keys differ from merged entries")
    for block in text.split("\n@")[1:] if text.startswith("%") else text.split("\n@"):
        body = block[block.find("\n") + 1:]
        if body.count("{") != body.count("}") - 1:
            problems.append("unbalanced braces in: " + block.splitlines()[0][:60])
    for line in text.splitlines():
        if line.startswith("  ") and not re.match(r"^\s+\w+\s*=\s*\{.*\},?$", line):
            problems.append("unparseable line: " + line[:80])
    return problems


def main() -> int:
    args = set(sys.argv[1:])
    recs = load_records()
    bad_status = [r for r in recs if r.get("status") not in STATUS_RANK]
    if bad_status:
        for r in bad_status:
            print(f"ERROR    {r['_file']}: key {r.get('key')!r} has status {r.get('status')!r}; "
                  f"expected one of {sorted(STATUS_RANK)}")
        print("Not written: fix the status of every record above in its verification JSON.")
        return 1
    by_key: dict[str, list[dict]] = defaultdict(list)
    for r in recs:
        if r["status"] != "not_found":
            by_key[r["key"]].append(r)
    collisions = find_collisions(by_key)
    if collisions:
        print(f"KEY COLLISIONS: {len(collisions)} key(s) name different works")
        for key, groups in collisions.items():
            for i, g in enumerate(groups):
                where = ", ".join(sorted({r["_file"] for r in g}))
                print(f"  {key} [{'keeps key' if i == 0 else 'later work'}] {describe(g[0])} <- {where}")
        if "--fix-collisions" not in args:
            print("Not written. Re-run with --fix-collisions to give each later work a suffixed key "
                  "(verification JSON and its notes file are updated).")
            return 1
        for line in fix_collisions(collisions, {r["key"] for r in recs}):
            print("  fixed: " + line)
        recs = load_records()
    entries, warns = build(recs)
    header = ("% references.bib: merged, verified bibliography for 'Symbolic cognition across minds and machines'.\n"
              "% Generated by scripts/build_bib.py (LLM-assisted) from bibliography/verification/*.json.\n"
              "% Do not edit by hand: correct the verification record and rebuild. See bibliography/README.md.\n"
              "% Custom fields: verification (verified|corrected|unverifiable), fidelity (claim fidelity), note.\n\n")
    text = header + "\n".join(render(k, e["etype"], e["fields"]) for k, e in sorted(entries.items()))
    problems = self_check(text, entries)
    for w in warns:
        print("WARNING  " + w)
    for p in problems:
        print("ERROR    " + p)
    if "--check" not in args and not problems:
        BIB.write_text(text, encoding="utf-8")
    st = Counter(e["base"]["status"] for e in entries.values())
    excluded = sorted({r["key"] for r in recs if r["status"] == "not_found"} - set(entries))
    print(f"{len(recs)} records, {len({r['key'] for r in recs})} keys -> {len(entries)} entries "
          f"({dict(sorted(st.items()))}); excluded not_found: {excluded}; "
          f"{len(warns)} field disagreements; {len(problems)} format problems"
          + ("" if "--check" in args or problems else f"; wrote {BIB.relative_to(ROOT)}"))
    if "--report" in args:
        print("\n" + report(recs, entries))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
