"""A reply's units by rule, M10's markdown layer, and quotations matched by M8's rule (14 specification, section 6.3).

The markdown layer is M10's own, over M8's rule: in both the reply and a quotation, `**`, `__` and backticks are
removed; a single `*` or `_` is removed where a letter or digit is on one side of it and not on the other; `#` signs
and the following space at the start of a line are removed.

Units: the reply is cut into lines; a line inside a fence, a line of a table (beginning with `|`), a heading (a line
that began with `#`) and a list item (a line beginning, after spaces, with `-`, `*` or `+` and a space, or with digits
and `.` or `)` and a space) are each one unit; other lines are cut, after the markdown layer, after `.`, `?` or `!`
followed by a space and an upper-case letter, and at `; `; empty units are dropped.

Matching uses M8's own functions (quotes_m8: statements_text, statement_lines, quotations_of, norm, find), imported
read-only; what differs from M8's `quote_listing` is only that the units are cut here, so that a unit's place in the
text is known by construction (M8's function asks each unit's words to occur once, which a reply need not meet).
"Found" has M8 ruling 7's two readings: `any` (at one place or more) and `single` (at exactly one place).

Fixture code. Writer: the M10 build agent (LLM-assisted), 2026-12-18.
"""
from __future__ import annotations

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (HERE, os.path.join(HERE, "..", "m8"), os.path.join(HERE, "..", "m9")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import quotes_m8 as Q  # noqa: E402

UNITS_VERSION = "units_m10 1"
READINGS = ("any", "single")
LIST_ITEM = re.compile(r"^\s*([-*+]|\d+[.)])\s")
CUT = re.compile(r"(?<=[.?!])\s+(?=[A-Z])|;\s")
NUMBERISH = re.compile(r"\d|%|\b(one|two|three|four|five|six|seven|eight|nine|ten|half|halves|third|thirds|quarter|"
                       r"quarters|fifth|fifths|tenth|tenths|twice|double|none|all|every|no)\b", re.I)


def strip_md(s: str) -> str:
    """The markdown layer on one line."""
    s = re.sub(r"^\s*#+\s", "", s)
    s = s.replace("**", "").replace("__", "").replace("`", "")
    out = []
    for i, ch in enumerate(s):
        if ch in "*_":
            left = s[i - 1] if i > 0 else " "
            right = s[i + 1] if i + 1 < len(s) else " "
            if left.isalnum() != right.isalnum():
                continue
        out.append(ch)
    return "".join(out)


def units(reply: str, prefix: str = "U") -> list[dict]:
    """[{id, text, kind}] in order; text after the markdown layer."""
    out = []
    in_fence = False
    for raw in reply.split("\n"):
        st = raw.strip()
        if st.startswith("```"):
            in_fence = not in_fence
            continue
        if not st:
            continue
        if in_fence:
            pieces, kind = [raw], "fenced"
        elif st.startswith("|"):
            pieces, kind = [raw], "table"
        elif st.startswith("#"):
            pieces, kind = [raw], "heading"
        elif LIST_ITEM.match(raw):
            pieces, kind = [LIST_ITEM.sub("", raw, count=1)], "list item"
        else:
            pieces, kind = CUT.split(strip_md(raw)), "sentence"
        for p in pieces:
            t = " ".join(strip_md(p).split()) if kind != "sentence" else " ".join(p.split())
            if t:
                out.append({"id": f"{prefix}{len(out) + 1}", "text": t, "kind": kind})
    return out


class Text:
    """One message's units joined by single spaces, normalised as M8 normalises, with each unit's span."""

    def __init__(self, us: list[dict]):
        self.units = us
        joined, spans, at = [], [], 0
        for u in us:
            t = Q.norm(u["text"])
            spans.append((u["id"], at, at + len(t)))
            joined.append(t)
            at += len(t) + 1
        self.s = " ".join(joined)
        self.spans = spans

    def places(self, q: str) -> list[tuple[int, int]]:
        return Q.find(q, self.s)

    def hit(self, i: int, j: int) -> list[str]:
        return [uid for uid, a, b in self.spans if i < b and a < j]


def quotations(comment: str) -> tuple[list[str], bool]:
    """M8's quotations of a comment, each through the markdown layer and normalised again."""
    qs, odd = Q.quotations_of(comment)
    out = []
    for q in qs:
        q2 = Q.norm(strip_md(q)).strip(Q.STRIP).strip()
        if q2:
            out.append(q2)
    return out, odd


def match_reply(statements: str, texts: dict[str, Text]) -> list[dict]:
    """For every statement line of a reader's statements text: its block's header line, its line number, its
    quotations, and for each the places in each message and the units hit; and whether it comes from words under each
    reading. Messages are matched apart (a quotation counts its places over all of them)."""
    stmts, _outside = Q.statement_lines(statements)
    rows = []
    for st in stmts:
        qs, odd = quotations(st["comment"])
        found = []
        for q in qs:
            pl = [(name, i, j) for name, t in texts.items() for i, j in t.places(q)]
            found.append({"quotation": q, "places": len(pl),
                          "units": sorted({u for name, i, j in pl for u in texts[name].hit(i, j)}),
                          "messages": sorted({name for name, _i, _j in pl})})
        rows.append({"line": st["line"], "header": st["header"], "statement": st["statement"], "quotations": found,
                     "unpaired": odd,
                     "from_words": {"any": any(f["places"] >= 1 for f in found),
                                    "single": any(f["places"] == 1 for f in found)},
                     "number_not_in_words": bool(re.search(r"\d", st["statement"].split(None, 1)[-1]))
                     and bool(found) and not any(NUMBERISH.search(f["quotation"]) for f in found)})
    return rows


def lines_from_words(rows: list[dict], header: int, reading: str) -> set[int]:
    """The block-relative line numbers (1 = the header) of one block's lines that come from words."""
    return {r["line"] - header + 1 for r in rows if r["header"] == header and r["from_words"][reading]}


def reply_texts(reply: str, earlier: str | None = None) -> dict[str, Text]:
    out = {}
    if earlier is not None:
        out["earlier"] = Text(units(earlier, "E"))
    out["reply"] = Text(units(reply, "U"))
    return out
