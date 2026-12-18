"""M2 parse script: the constructor's statement language (L2) as specified in
semantics/spec/06_constructor_bridge/05_m2_language_and_record_specification.md, section 2.

Fixture code for a test, not production code. It shows that the language can be parsed: it reads problem,
world and account blocks, refuses what the specification refuses (each refusal with a code of section 2.7),
resolves references between blocks (section 2.8) and fills nothing. It does not import X008's parser; the world
lines are L1's, re-read here by the rules of section 2.3.

Refusal reasons say what was not read and why; they do not list the language's forms (decision 8).
"""
from __future__ import annotations

import ast
import hashlib
import io
import json
import re
import tokenize
from dataclasses import dataclass, field
from fractions import Fraction
from itertools import combinations_with_replacement
from typing import Any

PARSER_VERSION = "lang_m2 3"          # recorded on every statement event (section 3.2); 3: M8 ruling 4 (resolve)
BLOCK_KINDS = ("world", "account", "problem")
# L1's quantity menu, which L2 removes (decision 3): named so that a refusal can say a line is a menu form.
MENU_QUANTITIES = {"change", "copies", "carriers"}
PRIMS_G = {"freq", "survive", "share", "count"}
PRIMS = PRIMS_G | {"p", "sum"}
ARGS = {"freq": ["g"], "survive": ["g"], "share": ["g", "R"], "count": ["g", "R"], "p": ["R"]}
TERM = re.compile(r"^(update|start\((\w+)\)|survive\((\w+)\)|pass\((\w+),(\w+)\))$")
EXACT = re.compile(r"^-?\d+(/\d+)?$")
INTEGER = re.compile(r"^\d+$")


@dataclass
class Refusal:
    block: str
    line_no: int | None
    line: str | None
    code: str
    reason: str

    def as_dict(self) -> dict:
        return dict(self.__dict__)


@dataclass
class Block:
    kind: str
    id: str
    name: str
    lines: list[tuple[int, str]]
    text: str = ""
    header_line: int | None = None
    parsed: dict = field(default_factory=dict)
    refusals: list[Refusal] = field(default_factory=list)

    def refuse(self, n: int | None, s: str | None, code: str, reason: str) -> None:
        self.refusals.append(Refusal(self.id, n, s, code, reason))


# ------------------------------------------------------------------------------------------------- blocks

def _is_header(s: str) -> bool:
    head = s.split()
    return head[0] in BLOCK_KINDS and len(head) >= 2


def split_blocks(src: str) -> list[Block]:
    """A header line inside an open block closes that block as refused (`no_end`) and opens the next, so a missing
    `end` loses no block."""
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


# ------------------------------------------------------------------------------------------------- worlds

def _num(x: str) -> Fraction:
    if not EXACT.match(x):
        raise ValueError(f"`{x}` is not read as an exact number")
    return Fraction(x)


def parse_world(b: Block) -> None:
    p: dict[str, Any] = {"survive": {}, "pass": {}, "start": {}}
    seen: set = set()

    def once(n: int, s: str, key: Any) -> bool:
        if key in seen:
            b.refuse(n, s, "second_line", "this line restates one already read in the block")
            return False
        seen.add(key)
        return True

    def in_range(n: int, s: str, v: Fraction, lo: Fraction | None, hi: Fraction | None, what: str) -> bool:
        if (lo is not None and v < lo) or (hi is not None and v > hi):
            b.refuse(n, s, "value_out_of_range", f"{what} {v} is outside its range")
            return False
        return True

    for n, s in b.lines:
        w = s.split()
        k = w[0]
        try:
            if k == "heredity" and len(w) == 2 and w[1] in ("copying", "blending"):
                if once(n, s, "heredity"):
                    p["heredity"] = w[1]
            elif k == "locus" and len(w) >= 3 and w[1].endswith(":"):
                if once(n, s, "locus"):
                    p["locus"], p["alleles"] = w[1][:-1], w[2:]
            elif k == "per-organism" and len(w) == 2:
                v = int(_num(w[1]))
                if once(n, s, "per_organism"):
                    p["per_organism"] = v
            elif k == "trait" and len(w) == 2:
                if once(n, s, "trait"):
                    p["trait"] = w[1]
            elif k == "survive" and len(w) == 3:
                v = _num(w[2])
                # a survival is a weight: not negative; W6 on file has 11/10 and 6/5, so no upper bound
                if once(n, s, ("survive", w[1])) and in_range(n, s, v, Fraction(0), None, "a survival"):
                    p["survive"][w[1]] = v
            elif k == "survive" and len(w) == 4:
                a, c = _num(w[2]), _num(w[3])
                if once(n, s, "survive_trait"):
                    p["survive_trait"] = (w[1], a, c)
            elif k == "pass" and len(w) == 4:
                v = _num(w[3])
                if once(n, s, ("pass", w[1])) and in_range(n, s, v, Fraction(0), Fraction(1), "a passing share"):
                    p["pass"][w[1]] = (w[2], v)
            elif k == "start" and len(w) == 3 and ":" not in w[1]:
                v = _num(w[2])
                if once(n, s, ("start", w[1])) and in_range(n, s, v, Fraction(0), Fraction(1), "a start share"):
                    p["start"][w[1]] = v
            elif k == "start" and len(w) >= 2 and all(":" in x for x in w[1:]):
                dist = {_num(a): _num(c) for a, c in (x.split(":", 1) for x in w[1:])}
                if once(n, s, "start_dist") and all(in_range(n, s, c, Fraction(0), Fraction(1), "a start share")
                                                    for c in dist.values()):
                    p["start_dist"] = dist
            elif k == "run" and len(w) == 2:
                v = _num(w[1])
                if once(n, s, "run") and in_range(n, s, v, Fraction(1), None, "a run length"):
                    p["run"] = int(v)
            else:
                b.refuse(n, s, "unknown_line", f"`{k}` with {len(w) - 1} word(s) after it is not read as a world line")
        except (ValueError, ZeroDivisionError) as e:
            b.refuse(n, s, "number_not_read", f"a number could not be read ({e})")
    need = ["heredity", "run"]
    if p.get("heredity") == "copying":
        need += ["locus", "per_organism"]
    if p.get("heredity") == "blending":
        need += ["trait", "survive_trait", "start_dist"]
    for k in need:
        if k not in p:
            b.refuse(None, None, "missing_line", f"missing: a `{k.replace('_', ' ')}` line")
    if "start_dist" in p and sum(p["start_dist"].values()) != 1:
        b.refuse(None, None, "value_out_of_range", "the start shares do not sum to 1")
    if p.get("heredity") == "copying" and "alleles" in p:
        al = p["alleles"]
        if p.get("per_organism") not in (None, 2):
            b.refuse(None, None, "per_organism", f"per-organism {p['per_organism']}: only two copies per organism are run")
        gts = ["".join(sorted(g, key=al.index)) for g in combinations_with_replacement(al, 2)]
        p["genotypes"] = gts
        for g in gts:
            if g not in p["survive"] and ("survive", g) not in seen:
                b.refuse(None, None, "missing_line", f"missing: survive {g} (every genotype's survival is stated)")
            elif g not in p["survive"]:
                b.refuse(None, None, "missing_line", f"missing: a survival of {g} that could be read")
        for g in p["survive"]:
            if g not in gts:
                b.refuse(None, None, "not_a_genotype", f"survive {g}: not a genotype of locus {p['locus']}")
        for g, (a, _sh) in p["pass"].items():
            if g not in gts or g[0] == g[1] or a not in g:
                b.refuse(None, None, "not_a_heterozygote", f"pass {g} {a}: not a heterozygote carrying {a}")
        stated = set(p["start"])
        if stated | {al[-1]} != set(al) and stated != set(al):
            b.refuse(None, None, "missing_line", f"missing: start shares for {sorted(set(al) - stated - {al[-1]})}")
        total = sum(p["start"].values(), Fraction(0))
        if (stated == set(al) and total != 1) or total > 1:
            b.refuse(None, None, "value_out_of_range", f"the start shares sum to {total}")
    b.parsed = p


# ------------------------------------------------------------------------------------------- expressions

class ExprError(Exception):
    def __init__(self, reason: str, code: str | None = None):
        super().__init__(reason)
        self.code = code


def check_expr(node: ast.AST, inside_sum: bool = False, reads: set | None = None) -> None:
    """The expression grammar of section 2.4. `reads` collects the primitives read."""
    reads = reads if reads is not None else set()
    if isinstance(node, ast.Expression):
        return check_expr(node.body, inside_sum, reads)
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
        if isinstance(node.op, ast.Div) and isinstance(node.right, ast.Constant) and node.right.value == 0:
            raise ExprError(f"`{ast.unparse(node)}` divides by zero", "division_by_zero")
        check_expr(node.left, inside_sum, reads)
        check_expr(node.right, inside_sum, reads)
        return
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return check_expr(node.operand, inside_sum, reads)
    if isinstance(node, ast.Constant) and isinstance(node.value, int) and not isinstance(node.value, bool):
        return
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and not node.keywords:
        f = node.func.id
        if f not in PRIMS:
            raise ExprError(f"`{f}` is not a name the language defines")
        if f == "sum":
            if inside_sum or len(node.args) != 1:
                raise ExprError(f"`{ast.unparse(node)}` is not read: a sum is nested or has more than one part")
            return check_expr(node.args[0], True, reads)
        if f in PRIMS_G and not inside_sum:
            raise ExprError(f"`{ast.unparse(node)}` reads a genotype outside any sum")
        got = [a.id if isinstance(a, ast.Name) else None for a in node.args]
        if got != ARGS[f]:
            raise ExprError(f"`{ast.unparse(node)}` is not read: its arguments are not those `{f}` is defined over")
        reads.add(f)
        return
    raise ExprError(f"`{ast.unparse(node)}` is not read as part of an expression")


def read_expr(text: str) -> tuple[ast.Expression, set]:
    """Read an expression; every number in it is written as plain decimal digits (no decimal point, exponent,
    base prefix or underscore)."""
    try:
        for tok in tokenize.generate_tokens(io.StringIO(text.strip()).readline):
            if tok.type == tokenize.NUMBER and not INTEGER.match(tok.string):
                raise ExprError(f"`{tok.string}` is not read as an integer", "number_not_read")
        tree = ast.parse(text.strip(), mode="eval")
    except (SyntaxError, tokenize.TokenError) as e:
        raise ExprError(f"not read as an expression ({getattr(e, 'msg', e)})") from None
    reads: set = set()
    check_expr(tree, False, reads)
    return tree, reads


def read_update(line: str) -> tuple[str, set]:
    """`next(R) = <expression>`, with or without the `update:` word: the expression, normalized, and what it reads."""
    body = line.strip()
    if body.startswith("update:"):
        body = body[len("update:"):]
    if "=" not in body:
        raise ExprError("the line has no `=`")
    lhs, rhs = body.split("=", 1)
    if lhs.strip() != "next(R)":
        raise ExprError(f"the left side `{lhs.strip()}` is not read")
    tree, reads = read_expr(rhs)
    return ast.unparse(tree), reads


# ------------------------------------------------------------------------------------------------ accounts

def parameter_kinds(reads: set) -> set:
    """The kinds of world parameter an update reads: freq and p read the start share, survive the survivals,
    share the heterozygote's passing share (section 2.6)."""
    kinds = set()
    if reads & {"freq", "p"}:
        kinds.add("start")
    if "survive" in reads:
        kinds.add("survive")
    if "share" in reads:
        kinds.add("pass")
    return kinds


def term_kind(t: str) -> str | None:
    return t.split("(", 1)[0] if TERM.match(t) else None


class TransportError(ExprError):
    pass


def parse_transport(rest: str) -> dict:
    """`glossary` or `anchors <entry>; <entry>; ...` (section 2.6)."""
    rest = rest.strip()
    if rest == "glossary":
        return {"kind": "glossary"}
    if not rest.startswith("anchors "):
        raise TransportError(f"`{rest}` is not read as a transport", "transport_not_read")
    entries, same, bad, seen = [], False, [], set()
    for part in rest[len("anchors "):].split(";"):
        part = part.strip()
        if not part:
            continue
        if "->" not in part:
            raise TransportError(f"`{part}` is not read as an anchor entry", "transport_not_read")
        src, dst = (x.strip() for x in part.split("->", 1))
        if src == "parameters":
            if dst != "same" or same:
                raise TransportError(f"`{part}` is not read", "transport_not_read")
            same = True
            continue
        targets = dst.split()
        bad += [t for t in [src] + targets if term_kind(t) is None]
        if not targets:
            raise TransportError(f"`{part}` anchors {src} to nothing", "transport_not_read")
        if src in seen:
            raise TransportError(f"`{src}` is anchored in two entries", "transport_not_read")
        seen.add(src)
        entries.append({"from": src, "to": targets})
    if bad:
        raise TransportError(f"{', '.join('`' + t + '`' for t in bad)} not read as terms that name a world's parts",
                             "anchor_term")
    return {"kind": "anchors", "entries": entries, "parameters_same": same}


def parse_account(b: Block) -> None:
    p: dict[str, Any] = {"kinds": {}, "quantities": {}, "claims": [], "update": None, "transport": None,
                         "unchecked": [], "words": []}
    claim_lines, update_line, transport_line = [], None, None
    update_reads: set = set()
    quantity_names: set = set()     # every name a quantity line states
    read_names: set = set()         # names with a definition that was read (a claim over one is not undefined)
    for n, s in b.lines:
        w = s.split()
        if w[0] == "kind" and len(w) >= 3 and w[1].endswith(":"):
            p["kinds"][w[1][:-1]] = " ".join(w[2:])
        elif w[0] == "quantity":
            body = s[len("quantity "):]
            if "=" not in body:
                b.refuse(n, s, "quantity_not_read", "quantity not read: the line has no `=`")
                continue
            lhs, rhs = body.split("=", 1)
            name = lhs.strip()
            if not re.fullmatch(r"\w+\(R\)", name):
                b.refuse(n, s, "quantity_not_read", f"quantity not read: the left side `{name}` is not read")
                continue
            if name[:-3] in quantity_names:
                b.refuse(n, s, "second_line", f"quantity `{name[:-3]}` is defined again; neither definition is chosen")
                p["quantities"].pop(name[:-3], None)
                continue
            quantity_names.add(name[:-3])
            try:
                tree, _ = read_expr(rhs)
                p["quantities"][name[:-3]] = ast.unparse(tree)
                read_names.add(name[:-3])
            except ExprError as e:
                b.refuse(n, s, e.code or "quantity_not_read", f"quantity not read: {e}")
        elif w[0] in ("claim", "knowledge-of"):
            claim_lines.append((n, s, w))
        elif s.startswith("update:"):
            if update_line is not None:
                b.refuse(n, s, "second_line", "a second update line; neither is chosen")
                p["update"] = None
                continue
            update_line = (n, s)
            try:
                p["update"], update_reads = read_update(s)
            except ExprError as e:
                b.refuse(n, s, e.code or "update_not_read", f"update not read: {e}")
        elif s.startswith("transport:"):
            if transport_line is not None:
                b.refuse(n, s, "second_line", "a second transport line; neither is chosen")
                p["transport"] = None
                continue
            transport_line = (n, s)
            try:
                p["transport"] = parse_transport(s[len("transport:"):])
            except TransportError as e:
                b.refuse(n, s, e.code, f"transport not read: {e}")
        elif s.startswith("unchecked:"):
            p["unchecked"].append(s[len("unchecked:"):].strip())
        elif s.startswith("words:"):
            p["words"].append(s[len("words:"):].strip())
        else:
            b.refuse(n, s, "unknown_line", f"`{w[0]}` is not read as the start of an account line")
    # claims, read after every quantity line so that order does not matter
    for n, s, w in claim_lines:
        if w[0] == "claim" and len(w) == 6 and w[1:3] == ["follows", "change"] and w[4] == "over":
            q = w[3]
            if q in p["quantities"] or q in read_names:
                p["claims"].append({"kind": "follows", "q": q, "family": w[5], "line": n})
            elif q in MENU_QUANTITIES and q not in quantity_names:
                b.refuse(n, s, "menu_form", f"`{q}` is a quantity of L1's menu, which L2 removes; this account does not define it")
            else:
                b.refuse(n, s, "undefined_quantity", f"quantity `{q}` is not defined in this account")
        elif (w[0] == "claim" and len(w) == 6 and w[1] == "follows" and w[4] == "over"
              and {w[2], w[3]} <= MENU_QUANTITIES):
            b.refuse(n, s, "menu_form", "a claim between two quantities, a form of L1's menu that L2 removes")
        elif (w[0] == "claim" and len(w) == 4 and w[1] == "fades-without-copying") or w[0] == "knowledge-of":
            b.refuse(n, s, "menu_form", f"`{w[1] if w[0] == 'claim' else w[0]}` is a claim of L1's menu, which L2 removes")
        else:
            b.refuse(n, s, "unknown_line", "the claim line is not read")
    if not claim_lines:
        b.refuse(None, None, "missing_claim", "the account states no claim; its words are kept")
    # the update and the transport are one route to the checker: neither is filled from the other, and a refused
    # line leaves its slot empty
    if update_line is not None and transport_line is None:
        b.refuse(update_line[0], update_line[1], "update_without_transport",
                 "an update line with no transport line; no transport is supplied")
        p["update"] = None
    if transport_line is not None and update_line is None:
        b.refuse(transport_line[0], transport_line[1], "transport_without_update",
                 "a transport line with no update line; there is nothing for it to carry")
        p["transport"] = None
    tr = p["transport"]
    if tr and tr["kind"] == "anchors" and p["update"] is not None:
        have = {term_kind(e["from"]) for e in tr["entries"]}
        missing = [] if "update" in have else ["update"]
        if not tr["parameters_same"]:
            missing += sorted(parameter_kinds(update_reads) - have)
        if missing:
            b.refuse(transport_line[0], transport_line[1], "anchors_incomplete",
                     f"the anchors state nothing for {', '.join(missing)}, which the update reads; "
                     "nothing is anchored by default")
            p["transport"] = None
    p["update_reads"] = sorted(update_reads) if p["update"] is not None else []
    b.parsed = p


# ------------------------------------------------------------------------------------------------ problems

def parse_problem(b: Block) -> None:
    p: dict[str, Any] = {"text": [], "families": {}, "rivals": []}
    seen_family = False
    family_lines: dict[str, int] = {}
    for n, s in b.lines:
        if s.startswith("text:"):
            p["text"].append(s[5:].strip())
        elif s.startswith("family ") and ":" in s:
            seen_family = True
            fid, ws = s[len("family "):].split(":", 1)
            fid = fid.strip()
            if not ws.split():
                b.refuse(n, s, "empty_family", f"family {fid} names no world")
            elif fid in p["families"] or fid in family_lines:
                b.refuse(n, s, "second_line", f"family {fid} is stated again in this block; neither is chosen")
                p["families"].pop(fid, None)
            else:
                p["families"][fid] = ws.split()
                family_lines[fid] = n
        elif s.startswith("rivals:"):
            p["rivals"] += s[len("rivals:"):].split()
        else:
            b.refuse(n, s, "unknown_line", f"`{s.split()[0]}` is not read as the start of a problem line")
    for k, seen in (("text", bool(p["text"])), ("family", seen_family), ("rivals", bool(p["rivals"]))):
        if not seen:
            b.refuse(None, None, "missing_line", f"missing: a `{k}` line")
    p["_family_lines"] = family_lines
    b.parsed = p


def parse(src: str) -> list[Block]:
    """Parse one source. References between blocks are not resolved here; see resolve."""
    blocks = split_blocks(src)
    for b in blocks:
        {"world": parse_world, "account": parse_account, "problem": parse_problem}.get(b.kind, lambda _b: None)(b)
    return blocks


# ------------------------------------------------------------------------------------------------ references

def resolve(sources: list[tuple[str, list[Block]]]) -> None:
    """Section 2.8. Sources are filed in order; a block's references resolve against the parsed blocks of its own
    source and of earlier sources. A family's worlds and a claim's family must resolve, or the line is refused
    (`unresolved_reference`); a rival need not (the list is open). A block id, or a family id, already filed with
    other content is refused (`duplicate_id`); filed again with the same content it is a duplicate filing."""
    filed: dict[str, Block] = {}            # block id -> the first block filed under it
    families: dict[str, list[str]] = {}     # family id -> worlds, from parsed problems
    for _name, blocks in sources:
        # ids first, in order
        for b in blocks:
            if b.kind == "?":
                continue
            prior = filed.get(b.id)
            if prior is None:
                filed[b.id] = b
            elif content_of(prior) != content_of(b):
                b.refuse(b.header_line, None, "duplicate_id", f"`{b.id}` is already filed with other content")
        mine_ok = {b.id: b for b in blocks if not b.refusals}
        known = {k: v for k, v in filed.items() if not v.refusals and v is filed.get(k)}
        known.update(mine_ok)
        # families of this source's parsed problems, checked against earlier families and, in block order, against
        # those of this source's earlier parsed problems (M8 ruling 4: within one source the second statement of a
        # family id with other worlds is refused, as decision 9 says)
        local: dict[str, list[str]] = {}
        for b in blocks:
            if b.kind != "problem" or b.refusals:
                continue
            for fid, ws in list(b.parsed["families"].items()):
                n = b.parsed["_family_lines"][fid]
                prior = families.get(fid, local.get(fid))
                if prior is not None and prior != ws:
                    b.refuse(n, None, "duplicate_id", f"family {fid} is already filed with other worlds")
                    continue
                missing = [w for w in ws if not (w in known and known[w].kind == "world")]
                if missing:
                    b.refuse(n, None, "unresolved_reference", f"family {fid} names {', '.join(missing)}, filed as no world")
            if not b.refusals:
                for fid, ws in b.parsed["families"].items():
                    local.setdefault(fid, ws)
        for b in blocks:
            if b.kind == "problem" and not b.refusals:
                for fid, ws in b.parsed["families"].items():
                    families.setdefault(fid, ws)
        for b in blocks:
            if b.kind != "account" or b.refusals:
                continue
            for c in b.parsed["claims"]:
                if c["family"] not in families:
                    b.refuse(c["line"], None, "unresolved_reference", f"family {c['family']} is filed in no problem")


def content_of(b: Block) -> bytes:
    return canonical({"kind": b.kind, "content": _content(b)})


# ------------------------------------------------------------------------------------------------ identity

def _plain(x: Any) -> Any:
    if isinstance(x, Fraction):
        return str(x)
    if isinstance(x, dict):
        return {str(k): _plain(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_plain(v) for v in x]
    return x


def _content(b: Block) -> Any:
    """The parsed content without line numbers (claims carry theirs for refusals; families theirs for resolve)."""
    p = {k: v for k, v in b.parsed.items() if not k.startswith("_")}
    if "claims" in p:
        p["claims"] = [{k: v for k, v in c.items() if k != "line"} for c in p["claims"]]
    return p


def canonical(obj: Any) -> bytes:
    """Section 3.6: canonical JSON, sorted keys, no spaces, ASCII (the serialization of compute_ir_handle)."""
    return json.dumps(_plain(obj), sort_keys=True, separators=(",", ":"), ensure_ascii=True,
                      allow_nan=False).encode("utf-8")


def identity(b: Block) -> str | None:
    """A parsed statement's content digest: its kind and parsed content, without its own id, its name, its comments
    and its line numbers. Ids it refers to (a claim's family, a family's worlds, rivals) are part of it. A refused
    block has none."""
    if b.refusals:
        return None
    return "stmt_sha256:" + hashlib.sha256(content_of(b)).hexdigest()
