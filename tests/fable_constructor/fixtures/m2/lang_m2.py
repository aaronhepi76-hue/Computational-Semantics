"""M2 parse script: the constructor's statement language (L2) as specified in
semantics/spec/06_constructor_bridge/05_m2_language_and_record_specification.md, section 2.

Fixture code for a test, not production code. It shows that the language can be parsed: it reads problem,
world and account blocks, refuses what the specification refuses (each refusal with a code of section 2.7) and
fills nothing. It does not import X008's parser; the world lines are L1's, re-read here by the same rules.
"""
from __future__ import annotations

import ast
import hashlib
import json
import re
from dataclasses import dataclass, field
from fractions import Fraction
from itertools import combinations_with_replacement
from typing import Any

BLOCK_KINDS = ("world", "account", "problem")
# L1's quantity menu and its menu claims, which L2 removes (section 2.4): named so that a refusal can say a line
# is a menu form, not so that anything is filled from them.
MENU_QUANTITIES = {"change", "copies", "carriers"}
PRIMS_G = {"freq", "survive", "share", "count"}
PRIMS = PRIMS_G | {"p", "sum"}
ARGS = {"freq": ["g"], "survive": ["g"], "share": ["g", "R"], "count": ["g", "R"], "p": ["R"]}
TERM = re.compile(r"^(update|start\((\w+)\)|survive\((\w+)\)|pass\((\w+),(\w+)\))$")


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
    parsed: dict = field(default_factory=dict)
    refusals: list[Refusal] = field(default_factory=list)

    def refuse(self, n: int | None, s: str | None, code: str, reason: str) -> None:
        self.refusals.append(Refusal(self.id, n, s, code, reason))


# ------------------------------------------------------------------------------------------------- blocks

def split_blocks(src: str) -> list[Block]:
    blocks: list[Block] = []
    cur: Block | None = None
    buf: list[str] = []
    for n, raw in enumerate(src.splitlines(), 1):
        s = raw.split("#", 1)[0].strip()
        if not s:
            if cur is not None:
                buf.append(raw)
            continue
        head = s.split()
        if cur is None:
            if head[0] in BLOCK_KINDS and len(head) >= 2:
                cur = Block(head[0], head[1], " ".join(head[2:]), [])
                buf = [raw]
            else:
                b = Block("?", f"line{n}", "", [(n, s)], raw)
                b.refuse(n, s, "outside_block", "this line is outside any block; a block starts with world, account or problem")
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
        cur.text = "\n".join(buf)
        cur.refuse(None, None, "no_end", "the block has no `end` line")
        blocks.append(cur)
    return blocks


# ------------------------------------------------------------------------------------------------- worlds

def parse_world(b: Block) -> None:
    p: dict[str, Any] = {"survive": {}, "pass": {}, "start": {}}
    for n, s in b.lines:
        w = s.split()
        k = w[0]
        try:
            if k == "heredity" and len(w) == 2 and w[1] in ("copying", "blending"):
                p["heredity"] = w[1]
            elif k == "locus" and len(w) >= 3 and w[1].endswith(":"):
                p["locus"], p["alleles"] = w[1][:-1], w[2:]
            elif k == "per-organism" and len(w) == 2:
                p["per_organism"] = int(w[1])
            elif k == "trait" and len(w) == 2:
                p["trait"] = w[1]
            elif k == "survive" and len(w) == 3:
                p["survive"][w[1]] = Fraction(w[2])
            elif k == "survive" and len(w) == 4:
                p["survive_trait"] = (w[1], Fraction(w[2]), Fraction(w[3]))
            elif k == "pass" and len(w) == 4:
                p["pass"][w[1]] = (w[2], Fraction(w[3]))
            elif k == "start" and len(w) == 3 and ":" not in w[1]:
                p["start"][w[1]] = Fraction(w[2])
            elif k == "start" and len(w) >= 2 and all(":" in x for x in w[1:]):
                p["start_dist"] = {Fraction(a): Fraction(c) for a, c in (x.split(":") for x in w[1:])}
            elif k == "run" and len(w) == 2:
                p["run"] = int(w[1])
            else:
                b.refuse(n, s, "unknown_line", f"`{k}` with {len(w) - 1} word(s) after it is not a world line of L2")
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
    if p.get("heredity") == "copying" and "alleles" in p:
        al = p["alleles"]
        if p.get("per_organism") not in (None, 2):
            b.refuse(None, None, "per_organism", f"per-organism {p['per_organism']}: only two copies per organism are run")
        gts = ["".join(sorted(g, key=al.index)) for g in combinations_with_replacement(al, 2)]
        p["genotypes"] = gts
        for g in gts:
            if g not in p["survive"]:
                b.refuse(None, None, "missing_line", f"missing: survive {g} (every genotype's survival is stated)")
        for g in p["survive"]:
            if g not in gts:
                b.refuse(None, None, "not_a_genotype", f"survive {g}: not a genotype of locus {p['locus']}")
        for g, (a, _sh) in p["pass"].items():
            if g not in gts or g[0] == g[1] or a not in g:
                b.refuse(None, None, "not_a_heterozygote", f"pass {g} {a}: not a heterozygote carrying {a}")
        if set(p["start"]) | {al[-1]} != set(al) and set(p["start"]) != set(al):
            b.refuse(None, None, "missing_line", f"missing: start shares for {sorted(set(al) - set(p['start']) - {al[-1]})}")
    b.parsed = p


# ------------------------------------------------------------------------------------------- expressions

class ExprError(Exception):
    pass


def check_expr(node: ast.AST, inside_sum: bool = False, reads: set | None = None) -> None:
    """The expression grammar of section 2.4. `reads` collects the primitives read."""
    reads = reads if reads is not None else set()
    if isinstance(node, ast.Expression):
        return check_expr(node.body, inside_sum, reads)
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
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
            raise ExprError(f"`{f}` is not a name of the language; expressions read {sorted(PRIMS)}")
        if f == "sum":
            if inside_sum or len(node.args) != 1:
                raise ExprError("sum takes one expression and is not nested")
            return check_expr(node.args[0], True, reads)
        if f in PRIMS_G and not inside_sum:
            raise ExprError(f"`{f}` names a genotype g and appears only inside sum(...)")
        got = [a.id if isinstance(a, ast.Name) else None for a in node.args]
        if got != ARGS[f]:
            raise ExprError(f"`{f}` takes ({', '.join(ARGS[f])}), got {ast.unparse(node)}")
        reads.add(f)
        return
    raise ExprError(f"not an expression of the language: {ast.unparse(node)}")


def read_expr(text: str) -> tuple[ast.Expression, set]:
    try:
        tree = ast.parse(text.strip(), mode="eval")
    except SyntaxError as e:
        raise ExprError(f"not read as an expression ({e.msg})") from None
    reads: set = set()
    check_expr(tree, False, reads)
    return tree, reads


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
    m = TERM.match(t)
    if not m:
        return None
    return t.split("(", 1)[0]


def parse_transport(rest: str) -> dict:
    """`glossary` or `anchors <entry>; <entry>; ...` (section 2.6). Raises ExprError with the reason."""
    rest = rest.strip()
    if rest == "glossary":
        return {"kind": "glossary"}
    if not rest.startswith("anchors "):
        raise ExprError("a transport is `glossary` or `anchors <entries>`")
    entries, same, bad, seen = [], False, [], set()
    for part in rest[len("anchors "):].split(";"):
        part = part.strip()
        if not part:
            continue
        if "->" not in part:
            raise ExprError(f"`{part}` is not an entry `<term> -> <term> ...`")
        src, dst = (x.strip() for x in part.split("->", 1))
        if src == "parameters":
            if dst != "same":
                raise ExprError("the parameters clause is `parameters -> same`")
            same = True
            continue
        targets = dst.split()
        for t in [src] + targets:
            if term_kind(t) is None:
                bad.append(t)
        if not targets:
            raise ExprError(f"entry `{part}` anchors {src} to nothing")
        if src in seen:
            raise ExprError(f"`{src}` is anchored twice")
        seen.add(src)
        entries.append({"from": src, "to": targets})
    if bad:
        raise ExprError(f"{', '.join('`' + t + '`' for t in bad)}: an anchor names `update`, start(<allele>), "
                        "survive(<genotype>) or pass(<genotype>,<allele>) of the world, not a part of a compiled spec")
    return {"kind": "anchors", "entries": entries, "parameters_same": same}


def read_update(line: str) -> tuple[str, set]:
    """`next(R) = <expression>`, with or without the `update:` word: the expression, normalized, and what it reads."""
    body = line.strip()
    if body.startswith("update:"):
        body = body[len("update:"):]
    if "=" not in body:
        raise ExprError("an update line is `update: next(R) = <expression>`")
    lhs, rhs = body.split("=", 1)
    if lhs.strip() != "next(R)":
        raise ExprError("the left side of an update is next(R)")
    tree, reads = read_expr(rhs)
    return ast.unparse(tree), reads


def parse_account(b: Block) -> None:
    p: dict[str, Any] = {"kinds": {}, "quantities": {}, "claims": [], "update": None, "transport": None,
                         "unchecked": [], "words": []}
    claim_lines, update_line, transport_line = [], None, None
    update_reads: set = set()
    for n, s in b.lines:
        w = s.split()
        if w[0] == "kind" and len(w) >= 3 and w[1].endswith(":"):
            p["kinds"][w[1][:-1]] = " ".join(w[2:])
        elif w[0] == "quantity":
            try:
                lhs, rhs = s[len("quantity "):].split("=", 1)
                name = lhs.strip()
                if not re.fullmatch(r"\w+\(R\)", name):
                    raise ExprError("the left side is <name>(R)")
                tree, _ = read_expr(rhs)
                if name[:-3] in p["quantities"]:
                    raise ExprError(f"`{name[:-3]}` is defined twice")
                p["quantities"][name[:-3]] = ast.unparse(tree)
            except ValueError:
                b.refuse(n, s, "quantity_not_read", "quantity not read: a quantity line is `quantity <name>(R) = <expression>`")
            except ExprError as e:
                b.refuse(n, s, "quantity_not_read", f"quantity not read: {e}")
        elif w[0] in ("claim", "knowledge-of"):
            claim_lines.append((n, s, w))
        elif s.startswith("update:"):
            if update_line is not None:
                b.refuse(n, s, "second_update", "an account has one update line")
                continue
            update_line = (n, s)
            try:
                p["update"], update_reads = read_update(s)
            except ExprError as e:
                b.refuse(n, s, "update_not_read", f"update not read: {e}")
        elif s.startswith("transport:"):
            if transport_line is not None:
                b.refuse(n, s, "second_transport", "an account has one transport line")
                continue
            transport_line = (n, s)
            try:
                p["transport"] = parse_transport(s[len("transport:"):])
            except ExprError as e:
                b.refuse(n, s, "anchor_term", f"transport not read: {e}")
        elif s.startswith("unchecked:"):
            p["unchecked"].append(s[len("unchecked:"):].strip())
        elif s.startswith("words:"):
            p["words"].append(s[len("words:"):].strip())
        else:
            b.refuse(n, s, "unknown_line", f"`{w[0]}` does not begin an account line of L2")
    # claims, read after every quantity line so that order does not matter
    for n, s, w in claim_lines:
        if w[0] == "claim" and len(w) == 6 and w[1:3] == ["follows", "change"] and w[4] == "over":
            q = w[3]
            if q in p["quantities"]:
                p["claims"].append({"kind": "follows", "q": q, "family": w[5]})
            elif q in MENU_QUANTITIES:
                b.refuse(n, s, "menu_form", f"`{q}` is a quantity of L1's menu, which L2 removes; this account does not define it")
            else:
                b.refuse(n, s, "undefined_quantity", f"quantity `{q}` is not defined in this account")
        elif (w[0] == "claim" and len(w) == 6 and w[1] == "follows" and w[4] == "over"
              and {w[2], w[3]} <= MENU_QUANTITIES):
            b.refuse(n, s, "menu_form", "a claim between two quantities of L1's menu, which L2 removes")
        elif (w[0] == "claim" and len(w) == 4 and w[1] == "fades-without-copying") or w[0] == "knowledge-of":
            b.refuse(n, s, "menu_form", f"`{w[1] if w[0] == 'claim' else w[0]}` is a claim of L1's menu, which L2 removes")
        else:
            b.refuse(n, s, "unknown_line", "not a claim line of L2 (`claim follows change <quantity> over <family>`)")
    if not claim_lines:
        b.refuse(None, None, "missing_claim", "an account states at least one claim; its words are kept")
    # the update and the transport are one route to the checker: neither is filled from the other
    if update_line is not None and transport_line is None:
        b.refuse(update_line[0], update_line[1], "update_without_transport",
                 "an update with no transport line; the transport is not supplied by a compile")
    if transport_line is not None and update_line is None:
        b.refuse(transport_line[0], transport_line[1], "transport_without_update",
                 "a transport with no update line; there is nothing for it to carry")
    tr = p["transport"]
    if tr and tr["kind"] == "anchors" and p["update"] is not None:
        have = {term_kind(e["from"]) for e in tr["entries"]}
        missing = []
        if "update" not in have:
            missing.append("update")
        if not tr["parameters_same"]:
            missing += sorted(parameter_kinds(update_reads) - have)
        if missing:
            b.refuse(transport_line[0], transport_line[1], "anchors_incomplete",
                     f"the anchors state nothing for {', '.join(missing)}, which the update reads; "
                     "nothing is anchored by default")
    p["update_reads"] = sorted(update_reads)
    b.parsed = p


# ------------------------------------------------------------------------------------------------ problems

def parse_problem(b: Block) -> None:
    p: dict[str, Any] = {"text": [], "families": {}, "rivals": []}
    seen_family = False
    for n, s in b.lines:
        if s.startswith("text:"):
            p["text"].append(s[5:].strip())
        elif s.startswith("family ") and ":" in s:
            seen_family = True
            fid, ws = s[len("family "):].split(":", 1)
            if not ws.split():
                b.refuse(n, s, "empty_family", f"family {fid.strip()} names no world")
            elif fid.strip() in p["families"]:
                b.refuse(n, s, "second_family", f"family {fid.strip()} is stated twice")
            else:
                p["families"][fid.strip()] = ws.split()
        elif s.startswith("rivals:"):
            p["rivals"] += s[len("rivals:"):].split()
        else:
            b.refuse(n, s, "unknown_line", f"`{s.split()[0]}` does not begin a problem line of L2")
    for k, seen in (("text", bool(p["text"])), ("family", seen_family), ("rivals", bool(p["rivals"]))):
        if not seen:
            b.refuse(None, None, "missing_line", f"missing: a `{k}` line")
    b.parsed = p


def parse(src: str) -> list[Block]:
    blocks = split_blocks(src)
    for b in blocks:
        {"world": parse_world, "account": parse_account, "problem": parse_problem}.get(b.kind, lambda _b: None)(b)
    return blocks


# ------------------------------------------------------------------------------------------------ identity

def _plain(x: Any) -> Any:
    if isinstance(x, Fraction):
        return str(x)
    if isinstance(x, dict):
        return {str(k): _plain(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_plain(v) for v in x]
    return x


def canonical(obj: Any) -> bytes:
    """Section 3.6: canonical JSON, sorted keys, no spaces, ASCII (the serialization of compute_ir_handle)."""
    return json.dumps(_plain(obj), sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")


def identity(b: Block) -> str | None:
    """A parsed statement's identity: the digest of its kind and parsed content, without its id, its name and its
    line numbers. A refused block has none."""
    if b.refusals:
        return None
    return "stmt_sha256:" + hashlib.sha256(canonical({"kind": b.kind, "content": b.parsed})).hexdigest()
