"""M8 quoting script (semantics/spec/06_constructor_bridge/12_m8_parser_sheet_specification.md, section 3).

Lists the units (the sheet's sentences) no statement line of a reply quotes, under the two readings of ruling 7:
`any_place` (a quotation found at several places quotes the units of every place) and `single_place` (only a
quotation found at exactly one place quotes). The rule is a function of any texts, any units and any reply
(`quote_listing`), so that another milestone can call it on other words; `main` runs it on the sheet of M8.

Fixture code. Writer: the M8 build agent (LLM-assisted). It reads the language's comment and block rules (M2 spec
2.1) and, for which blocks are refused, lang_m4's parse followed by resolve; it reads nothing else.

Run: PYTHONPATH=src .venv/bin/python tests/fable_constructor/fixtures/m8/quotes_m8.py <reply>
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from typing import Callable

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.dirname(HERE)
for p in (os.path.join(FIX, "m4"), os.path.join(FIX, "m2")):
    if p not in sys.path:
        sys.path.insert(0, p)

import lang_m4 as L3  # noqa: E402

L2 = L3.L2
UNITS_FILE = os.path.join(HERE, "units.json")
SHEET_FILE = os.path.join(HERE, "sheet.txt")
READINGS = ("any_place", "single_place")

# Decision 9: quotation marks, straight or curly, pair in order (first with second, third with fourth, ...)
MARKS = '"\u201c\u201d'
ELLIPSIS = re.compile(r"\.\.\.|\u2026")
STRIP = " .,;:!?"
WORD = re.compile(r"[a-z0-9']")     # an apostrophe is part of a word ("peacock's" is one word)


# ------------------------------------------------------------------------------------------------ the reply

def statements_text(reply: str) -> tuple[str, list[int], dict]:
    """Decision 7. Returns the statements text, the reply line (1-based) of each of its lines, and what lies
    outside the fences (the number of non-empty lines and whether fences were found)."""
    lines = reply.split("\n")
    fences = [i for i, l in enumerate(lines) if l.strip().startswith("```")]
    if not fences:
        return reply, list(range(1, len(lines) + 1)), {"fenced": False, "outside_lines": 0}
    out, where, inside = [], [], set()
    for k in range(0, len(fences), 2):
        a = fences[k]
        b = fences[k + 1] if k + 1 < len(fences) else len(lines)
        for i in range(a + 1, b):
            out.append(lines[i])
            where.append(i + 1)
            inside.add(i)
        inside.update({a, b})
    outside = sum(1 for i, l in enumerate(lines) if i not in inside and l.strip())
    return "\n".join(out), where, {"fenced": True, "outside_lines": outside}


def norm(s: str) -> str:
    s = s.lower().replace("\u2018", "'").replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", s)


def quotations_of(comment: str) -> tuple[list[str], bool]:
    """Decision 9: the stretches between paired marks, split at an ellipsis, each normalised and stripped. Returns
    the quotations and whether a last mark was left unpaired (its text is not read)."""
    pos = [i for i, ch in enumerate(comment) if ch in MARKS]
    out = []
    for k in range(0, len(pos) - 1, 2):
        q = comment[pos[k] + 1:pos[k + 1]]
        for piece in ELLIPSIS.split(q):
            p = norm(piece).strip(STRIP).strip()
            if p:
                out.append(p)
    return out, len(pos) % 2 == 1


def default_blocks(text: str) -> dict[int, dict]:
    """Ruling 7: the blocks as lang_m4 parses and resolves them alone; by header line, id and whether refused."""
    bs = L3.parse(text)
    L3.resolve([("reply", bs)])
    return {b.header_line: {"id": b.id, "refused": bool(b.refusals)} for b in bs if b.kind != "?"}


def statement_lines(text: str) -> tuple[list[dict], list[dict]]:
    """Decision 9: statement lines (inside a block by the parser's rule, not empty once the comment is removed, not
    `end`; a header is one), each with the header line of its block; and the lines outside any block."""
    stmts, outside = [], []
    cur = None
    for n, raw in enumerate(text.splitlines(), 1):
        s = raw.split("#", 1)[0].strip()
        if not s:
            continue
        if L2._is_header(s):
            cur = n
        elif cur is None:
            outside.append({"line": n, "text": raw})
            continue
        if s == "end":
            cur = None
            continue
        comment = raw.split("#", 1)[1] if "#" in raw else ""
        stmts.append({"line": n, "header": cur, "statement": s, "comment": comment})
    return stmts, outside


# ------------------------------------------------------------------------------------------------ matching

def find(q: str, s: str) -> list[tuple[int, int]]:
    """Every place q occurs in s, starting and ending at a word boundary."""
    out, st = [], 0
    while True:
        i = s.find(q, st)
        if i < 0:
            return out
        j = i + len(q)
        if (i == 0 or not WORD.match(s[i - 1])) and (j == len(s) or not WORD.match(s[j])):
            out.append((i, j))
        st = i + 1


def quote_listing(texts: dict[str, list[str]], units: list[dict], reply: str, sheet: str | None = None,
                  blocks_of: Callable[[str], dict[int, dict]] = default_blocks) -> dict:
    """The quoting rule (decisions 7 to 10a, ruling 7). `texts` maps a text id to its handed lines; `units` is a list
    of {id, text, words}, each found once in its text; `sheet` is the whole of what the reader was handed, against
    which a quotation found in no text is looked for (listed apart from one found nowhere)."""
    joined = {str(t): norm(" ".join(ls)) for t, ls in texts.items()}
    spans = {}
    for u in units:
        s = joined[str(u["text"])]
        places = find(norm(u["words"]).strip(), s)
        if len(places) != 1:
            raise ValueError(f"unit {u['id']} is found {len(places)} times in its text")
        spans[u["id"]] = (str(u["text"]), *places[0])
    sheet_n = norm(sheet) if sheet is not None else None
    text, where, fences = statements_text(reply)
    blocks = blocks_of(text)
    stmts, outside = statement_lines(text)
    quoted: dict[str, dict[str, list]] = {r: {u["id"]: [] for u in units} for r in READINGS}
    without, not_found, elsewhere, more, unpaired = [], [], [], [], []
    for st in stmts:
        blk = blocks.get(st["header"], {"id": None, "refused": True})
        at = {"block": blk["id"], "line": st["line"], "reply_line": where[st["line"] - 1]}
        qs, odd = quotations_of(st["comment"])
        if odd:
            unpaired.append({**at, "comment": st["comment"].strip()})
        found_any = False
        for q in qs:
            places = [(t, i, j) for t, s in joined.items() for i, j in find(q, s)]
            if not places:
                if sheet_n is not None and find(q, sheet_n):
                    elsewhere.append({**at, "quotation": q})
                else:
                    not_found.append({**at, "quotation": q})
                continue
            found_any = True
            hit = sorted({uid for t, i, j in places for uid, (ut, a, b) in spans.items() if ut == t and i < b and a < j},
                         key=[u["id"] for u in units].index)
            if len(places) > 1:
                more.append({**at, "quotation": q, "places": len(places), "units": hit})
            row = {**at, "quotation": q, "places": len(places), "refused_block": blk["refused"]}
            for uid in hit:
                quoted["any_place"][uid].append(row)
                if len(places) == 1:
                    quoted["single_place"][uid].append(row)
        if not found_any:
            without.append({**at, "statement": st["statement"]})
    order = [u["id"] for u in units]
    return {
        "unquoted_units": {r: [u for u in order if not quoted[r][u]] for r in READINGS},
        "only_refused": {r: [u for u in order if quoted[r][u] and all(x["refused_block"] for x in quoted[r][u])]
                         for r in READINGS},
        "units": [{"id": u["id"], "words": u["words"], "quoted_by": quoted["any_place"][u["id"]]} for u in units],
        "lines_without_quotation": without,
        "quotations_not_found": not_found,
        "quotations_found_elsewhere_on_sheet": elsewhere,
        "quotations_found_more_than_once": more,
        "unpaired_marks": unpaired,
        "outside_blocks": {"lines": [{"line": o["line"], "reply_line": where[o["line"] - 1], "text": o["text"]}
                                     for o in outside], "fenced": fences["fenced"],
                           "lines_outside_fences": fences["outside_lines"]},
        "statement_lines": len(stmts),
    }


def sheet_texts() -> tuple[dict[str, list[str]], list[dict], str]:
    """M8's texts, units and sheet, from units.json and sheet.txt."""
    u = json.load(open(UNITS_FILE, encoding="utf-8"))
    texts = {str(t["text"]): [ln["words"] for ln in t["lines"]] for t in u["texts"]}
    return texts, [{"id": x["id"], "text": x["text"], "words": x["words"]} for x in u["units"]], \
        open(SHEET_FILE, encoding="utf-8").read()


def read_from() -> dict:
    """Fix round 1, ruling 6: the files M8's listing is made from, by path and sha256, as the record's `quotes_m8` ref
    names them on each reply's source event."""
    def one(p: str) -> dict:
        return {"file": os.path.relpath(p, os.path.abspath(os.path.join(FIX, "..", "..", ".."))),
                "sha256": hashlib.sha256(open(p, "rb").read()).hexdigest()}
    return {"script": one(os.path.abspath(__file__)), "units": one(UNITS_FILE), "sheet": one(SHEET_FILE)}


def listing(reply: str) -> dict:
    texts, units, sheet = sheet_texts()
    return {**quote_listing(texts, units, reply, sheet), "read_from": read_from()}


def main(argv: list[str]) -> int:
    print(json.dumps(listing(open(argv[1], encoding="utf-8").read()), indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
