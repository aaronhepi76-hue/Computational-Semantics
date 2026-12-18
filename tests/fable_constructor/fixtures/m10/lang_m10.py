"""M10 parser: L6, L5 with one account form (14 specification, section 6.4, decision 14).

    account <id> <name words>
      claim drawn from <world id>
      words: <words>            (optional, kept verbatim)
    end

A whole source is read by lang_m9.parse; then each `account` block with a line whose first three words are
`claim drawn from` is read again here, in its place, with reader label `L6`: exactly one claim line (`second_line`
otherwise), an optional `words:` line, and no other line (`unknown_line`). Parsed content: {claims: [{kind: "drawn",
world: <id>}], words}. References: L2's resolve runs over every source with these accounts held apart from its
account step; then each claim's world must resolve, over its own source and earlier sources in filing order, to a
parsed world (`unresolved_reference` otherwise) that is a sexed world (`not_a_sexed_world` otherwise).

Fixture code. Writer: the M10 build agent (LLM-assisted), 2026-12-18. It imports lang_m9 read-only.
"""
from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (HERE, os.path.join(HERE, "..", "m9")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import lang_m9 as L5  # noqa: E402

PARSER_VERSION = "lang_m10 1"
READER = "L6"
L2 = L5.L2
Block = L5.Block
identity = L5.identity
content_of = L5.content_of
is_sexed = L5.is_sexed


def is_l6_account(b: Block) -> bool:
    return b.kind == "account" and any(s.split()[:3] == ["claim", "drawn", "from"] for _n, s in b.lines)


def parse(src: str) -> list[Block]:
    blocks = L5.parse(src)
    for b in blocks:
        if is_l6_account(b):
            kept = [r for r in b.refusals if r.code == "no_end"]
            b.refusals = list(kept)
            b.parsed = {}
            b.reader = READER
            _parse_account(b)
    return blocks


def _parse_account(b: Block) -> None:
    claims, words = [], None
    for n, s in b.lines:
        w = s.split()
        if w[:3] == ["claim", "drawn", "from"]:
            if len(w) != 4:
                b.refuse(n, s, "unknown_line", "a `claim drawn from` line names one world")
            elif claims:
                b.refuse(n, s, "second_line", "an account of M10 has one claim line")
            else:
                claims.append({"kind": "drawn", "world": w[3], "line": n})
        elif w[0] == "words:":
            if words is not None:
                b.refuse(n, s, "second_line", "this line restates one already read in the block")
            else:
                words = s[len("words:"):].strip()
        else:
            b.refuse(n, s, "unknown_line", f"`{w[0]}` is not read as a line of an account of records")
    b.parsed = {"claims": claims, "words": words}


def resolve(sources: list[tuple[str, list[Block]]]) -> None:
    held = [b for _n, bs in sources for b in bs if getattr(b, "reader", None) == READER and b.kind == "account"]
    for b in held:
        b.kind = "l6_account"
    try:
        L5.resolve(sources)
    finally:
        for b in held:
            b.kind = "account"
    known: dict[str, Block] = {}
    for _name, blocks in sources:
        for b in blocks:
            if b.kind == "world" and not b.refusals and b.id not in known:
                known[b.id] = b
        for b in blocks:
            if getattr(b, "reader", None) != READER or b.refusals:
                continue
            for c in b.parsed["claims"]:
                w = known.get(c["world"])
                if w is None:
                    b.refuse(c["line"], None, "unresolved_reference", f"world {c['world']} is filed as no parsed world")
                elif not is_sexed(w):
                    b.refuse(c["line"], None, "not_a_sexed_world", f"world {c['world']} is not a sexed world")


def parse_identity(text: str) -> str:
    bs = parse(text)
    return identity(bs[0]) if len(bs) == 1 else "not one block"


def account_text(world_id: str) -> str:
    """Decision 15: the account by rule for one world."""
    return f"account A.{world_id} drawn from {world_id}\n  claim drawn from {world_id}\nend\n"
