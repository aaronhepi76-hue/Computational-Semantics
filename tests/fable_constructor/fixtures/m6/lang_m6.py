"""M6 parser: L4, as specified in semantics/spec/06_constructor_bridge/09_m6_operators_specification.md, section 2.

L4 is L3 (lang_m4) with three changes: an `options` block, `pass` lines at the first locus of a two-locus world, and a
stretch's loci in one order. It has its own block splitter (L2's, with `options` among the headers) and parses a
whole source, block by block; every block that is not an options block and not a two-locus world with a `pass` line
is parsed by lang_m4's per-block functions unchanged, exactly as lang_m4.parse would parse it. References resolve as
L2 resolves them, over every source parsed, in filing order.

Fixture code. It imports lang_m4 and lang_m2 read-only. Writer: the M6 build agent (LLM-assisted), 2026-12-17.
"""
from __future__ import annotations

import os
import re
import sys
from itertools import combinations_with_replacement
from typing import Any

HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(HERE, "..", "m4"), os.path.join(HERE, "..", "m2")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import lang_m2 as L2  # noqa: E402
import lang_m4 as L3  # noqa: E402

PARSER_VERSION = "lang_m6 1"
HEADERS = ("world", "account", "problem", "options")
Block = L2.Block
OPTION = re.compile(r"^option (\w+) (\w+): (.+)$")

identity = L2.identity
content_of = L2.content_of
_content = L2._content
_plain = L2._plain


# ------------------------------------------------------------------------------------------------ blocks

def _is_header(s: str) -> bool:
    head = s.split()
    return head[0] in HEADERS and len(head) >= 2


def split_blocks(src: str) -> list[Block]:
    """L2's splitter (lang_m2.split_blocks) with `options` among the headers; otherwise the same."""
    blocks: list[Block] = []
    cur: Block | None = None
    buf: list[str] = []

    def close_unended(b: Block) -> None:
        b.text = "\n".join(buf)
        b.refuse(None, None, "no_end", "the block has no `end` line")
        blocks.append(b)

    for n, raw in enumerate(src.splitlines(), 1):
        s = raw.split("#", 1)[0].strip()
        if not s:
            if cur is not None:
                buf.append(raw)
            continue
        if cur is not None and _is_header(s):
            close_unended(cur)
            cur = None
        if cur is None:
            if _is_header(s):
                head = s.split()
                cur = Block(head[0], head[1], " ".join(head[2:]), [], header_line=n)
                buf = [raw]
            else:
                b = Block("?", f"line{n}", "", [(n, s)], raw, header_line=n)
                b.refuse(n, s, "outside_block", "this line is outside any block")
                blocks.append(b)
            continue
        buf.append(raw)
        if s == "end":
            cur.text = "\n".join(buf)
            blocks.append(cur)
            cur = None
        else:
            cur.lines.append((n, s))
    if cur is not None:
        close_unended(cur)
    return blocks


def _two_locus_with_pass(b: Block) -> bool:
    loci = [s for _n, s in b.lines if s.split()[0] == "locus" and len(s.split()) >= 3 and s.split()[1].endswith(":")]
    return len(loci) >= 2 and any(s.split()[0] == "pass" for _n, s in b.lines)


def parse(src: str) -> list[Block]:
    """Parse one source (section 2.1). Each block carries `reader` (L2, L3 or L4)."""
    blocks = split_blocks(src)
    for b in blocks:
        if b.kind == "options":
            b.reader = "L4"
            parse_options(b)
        elif b.kind == "world" and _two_locus_with_pass(b):
            b.reader = "L4"
            parse_world4(b)
        elif b.kind in ("world", "account", "problem"):
            r = L3.reader_of(b)
            b.reader = r
            if r == "L3":
                {"world": L3.parse_world3, "account": L3.parse_account3}[b.kind](b)
            else:
                {"world": L2.parse_world, "account": L2.parse_account, "problem": L2.parse_problem}[b.kind](b)
        else:
            b.reader = "L2"
        if b.kind == "account":
            one_order(b)
    return blocks


def one_order(b: Block) -> None:
    """Section 2.1, item 3: a stretch's loci in sorted order, so `stretch B-A` and `stretch A-B` are one content."""
    rep = b.parsed.get("replicator") if isinstance(b.parsed, dict) else None
    if rep and rep.get("form") == "stretch":
        rep["loci"] = sorted(rep["loci"])


def resolve(sources: list[tuple[str, list[Block]]]) -> None:
    """References as L2 resolves them: against the parsed blocks of the same and earlier sources."""
    L2.resolve(sources)


# ------------------------------------------------------------------------------------------------ worlds

def parse_world4(b: Block) -> None:
    """Section 2.2: a two-locus world with `pass` lines. The world without its `pass` lines is read by lang_m4's
    parse_world3; the `pass` lines are then read at the first locus only."""
    passes = [(n, s) for n, s in b.lines if s.split()[0] == "pass"]
    keep = [(n, s) for n, s in b.lines if s.split()[0] != "pass"]
    lines = b.lines
    b.lines = keep
    try:
        L3.parse_world3(b)
    finally:
        b.lines = lines
    p = b.parsed
    loci = p.get("loci") or []
    if len(loci) != 2:
        for n, s in passes:
            b.refuse(n, s, "two_locus_not_run", "a passing share is read only in a world of two loci")
        return
    (l1, a1), (l2, a2) = loci
    gts1 = {"".join(g): g for g in combinations_with_replacement(a1, 2)}
    gts2 = {"".join(g): g for g in combinations_with_replacement(a2, 2)}
    out: dict[str, list] = {}
    stated: set = set()
    for n, s in passes:
        w = s.split()
        if len(w) != 4:
            b.refuse(n, s, "unknown_line", f"`pass` with {len(w) - 1} word(s) after it is not read as a world line")
            continue
        g, a, sh = w[1], w[2], w[3]
        if g in gts2 and g not in gts1:
            b.refuse(n, s, "two_locus_not_run", "a passing share at the second locus is not run")
            continue
        if g not in gts1:
            b.refuse(n, s, "not_a_genotype", f"pass {g}: not a genotype of one of the world's loci")
            continue
        x, y = gts1[g]
        if x == y:
            b.refuse(n, s, "not_a_heterozygote", f"pass {g}: a homozygote passes one allele only")
            continue
        if g in stated:
            b.refuse(n, s, "second_line", "this line restates one already read in the block; neither is chosen")
            out.pop(g, None)
            continue
        stated.add(g)
        if a not in (x, y):
            b.refuse(n, s, "not_an_allele", f"pass {g} {a}: {a} is not an allele of {g}")
            continue
        try:
            v = L2._num(sh)
        except (ValueError, ZeroDivisionError) as e:
            b.refuse(n, s, "number_not_read", f"a number could not be read ({e})")
            continue
        if v < 0 or v > 1:
            b.refuse(n, s, "not_a_share", f"a passing share {v} is outside [0, 1]")
            continue
        out[g] = [a, v]
    p["pass"] = out
    b.parsed = p


# ------------------------------------------------------------------------------------------------ options

def parse_options(b: Block) -> None:
    """Section 2.3."""
    slots: dict[str, list] = {}
    fixed: list[str] = []
    seen: set = set()
    twice: set = set()
    any_option = False
    for n, s in b.lines:
        if s.startswith("option ") or s == "option":
            any_option = True
            m = OPTION.match(s)
            if not m:
                b.refuse(n, s, "option_not_read", "the line is not read as `option <slot> <name>: <line>`")
                continue
            slot, name, line = m.group(1), m.group(2), m.group(3).strip()
            if (slot, name) in seen:
                b.refuse(n, s, "second_line", f"option {slot} {name} is stated again; neither is chosen")
                twice.add((slot, name))
                continue
            seen.add((slot, name))
            slots.setdefault(slot, []).append([name, line])
        elif s.startswith("fixed:"):
            fixed.append(s[len("fixed:"):].strip())
        else:
            b.refuse(n, s, "unknown_line", f"`{s.split()[0]}` is not read as the start of an options line")
    for slot in list(slots):
        slots[slot] = [o for o in slots[slot] if (slot, o[0]) not in twice]
    if not any_option:
        b.refuse(None, None, "missing_line", "missing: an `option` line")
    for slot, opts in slots.items():
        if len(opts) == 1:
            b.refuse(None, None, "single_option", f"slot {slot} has one option, so it names no choice")
    b.parsed = {"slots": [[k, v] for k, v in slots.items()], "fixed": fixed}


# ------------------------------------------------------------------------------------------------ helpers

def parse_identity(text: str) -> str:
    """What replay is handed: the content digest of a statement's text, parsed alone."""
    bs = parse(text)
    return identity(bs[0]) if len(bs) == 1 else "not one block"


__all__ = ["PARSER_VERSION", "parse", "resolve", "identity", "parse_identity", "split_blocks", "_content", "_plain", "Any"]
