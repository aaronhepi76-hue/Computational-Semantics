"""M4 parser: L3, the constructor's language with grain and span lines, two-locus worlds and the `predicts next`
claim, as specified in semantics/spec/06_constructor_bridge/07_m4_grain_span_and_origin_specification.md, section 2.

Fixture code. It imports M2's parser (`lang_m2`) and changes nothing in it: a block that section 2's rule gives to
L2 is parsed by lang_m2 exactly; a block given to L3 is parsed here. Refusal reasons say what was not read and why;
they list no forms (M2 decision 8).
"""
from __future__ import annotations

import ast
import io
import os
import re
import sys
import tokenize
from fractions import Fraction
from itertools import combinations_with_replacement
from typing import Any

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "m2"))
import lang_m2 as L2  # noqa: E402

PARSER_VERSION = "lang_m4 2"     # 2: over lang_m2 3, whose resolve refuses more (M8 ruling 4; M8 fix round 1, ruling 9)
Block = L2.Block
ExprError = L2.ExprError

GRAIN_PRIMS = {"freq": ["g"], "survive": ["g"], "share": ["g", "R"]}
RUN_PRIMS = {"run_freq": ["g"], "run_survive": ["g"], "run_share": ["g", "R"]}
BOTH = {"count": ["g", "R"]}
ANY = {"p": ["R"]}
RUN_NAME = re.compile(r"\brun_\w+\s*\(")


# ------------------------------------------------------------------------------------------------ dispatch

def reader_of(b: Block) -> str:
    """Section 2: which reader a block goes to, by its lines (comments already removed by split_blocks)."""
    if b.kind == "world":
        loci = [s.split()[1][:-1] for _n, s in b.lines if s.split()[0] == "locus" and len(s.split()) >= 2
                and s.split()[1].endswith(":")]
        if any(l != loci[0] for l in loci[1:]):
            return "L3"
        if any(s.split()[0] in ("recombine", "survive-across-loci") for _n, s in b.lines):
            return "L3"
        return "L2"
    if b.kind == "account":
        for _n, s in b.lines:
            w = s.split()
            if w[0] in ("replicator:", "span:") or w[:2] == ["claim", "predicts"]:
                return "L3"
            if (w[0] == "quantity" or s.startswith("update:")) and RUN_NAME.search(s):
                return "L3"
        return "L2"
    return "L2"


def parse(src: str) -> list[Block]:
    """Parse one source; each block carries `reader` ("L2" or "L3"). References are resolved by resolve()."""
    blocks = L2.split_blocks(src)
    for b in blocks:
        r = reader_of(b) if b.kind in ("world", "account", "problem") else "L2"
        b.reader = r
        if r == "L3":
            {"world": parse_world3, "account": parse_account3}[b.kind](b)
        else:
            {"world": L2.parse_world, "account": L2.parse_account, "problem": L2.parse_problem}.get(
                b.kind, lambda _b: None)(b)
    return blocks


def resolve(sources: list[tuple[str, list[Block]]]) -> None:
    """References as L2 resolves them (section 2.8 of the M2 specification); L3's claims carry `family` too."""
    L2.resolve(sources)


identity = L2.identity
content_of = L2.content_of
_content = L2._content
_plain = L2._plain


# ------------------------------------------------------------------------------------------------ worlds

def _num(x: str) -> Fraction:
    return L2._num(x)


def _locus_lines(b: Block) -> list:
    return [(n, s) for n, s in b.lines if s.split()[0] == "locus" and len(s.split()) >= 3 and s.split()[1].endswith(":")]


def parse_one_locus3(b: Block) -> None:
    """Section 2.1: a world with one `locus` line is a one-locus world. Its `recombine` lines are refused
    (`not_a_locus`) and its `survive-across-loci` lines are not read; the rest is read by L2's world parser, as
    the same world without those lines would be."""
    keep = []
    for n, s in b.lines:
        w = s.split()
        if w[0] == "recombine":
            b.refuse(n, s, "not_a_locus", "recombination needs two loci, and this world has one")
        elif w[0] == "survive-across-loci":
            b.refuse(n, s, "unknown_line", "survival across loci in a world with one locus is not read")
        else:
            keep.append((n, s))
    lines = b.lines
    b.lines = keep
    try:
        L2.parse_world(b)
    finally:
        b.lines = lines


def parse_world3(b: Block) -> None:
    """Section 2.1: a two-locus world (a world with one `locus` line goes to parse_one_locus3)."""
    if len(_locus_lines(b)) == 1:
        return parse_one_locus3(b)
    p: dict[str, Any] = {"loci": [], "survive": {}, "start": {}}
    seen: set = set()
    survive_lines, start_lines, recombine_line, across_lines = [], [], None, []
    alleles_seen: dict[str, str] = {}

    def once(n, s, key) -> bool:
        if key in seen:
            b.refuse(n, s, "second_line", "this line restates one already read in the block")
            return False
        seen.add(key)
        return True

    for n, s in b.lines:
        w = s.split()
        k = w[0]
        try:
            if k == "heredity" and len(w) == 2 and w[1] in ("copying", "blending"):
                if w[1] == "blending":
                    b.refuse(n, s, "two_locus_not_run", "blending heredity is not run in a world with two loci")
                elif once(n, s, "heredity"):
                    p["heredity"] = w[1]
            elif k == "locus" and len(w) >= 3 and w[1].endswith(":"):
                name, al = w[1][:-1], w[2:]
                if name in [l for l, _ in p["loci"]] or ("locus", name) in seen:
                    b.refuse(n, s, "second_line", f"locus {name} is stated again")
                    continue
                if len(p["loci"]) >= 2:
                    b.refuse(n, s, "too_many_loci", "a third locus: worlds of more than two loci are not run")
                    continue
                seen.add(("locus", name))
                dup = [a for a in al if a in alleles_seen or al.count(a) > 1]
                if dup:
                    b.refuse(n, s, "second_line", f"allele {dup[0]} is named twice in the block")
                    continue
                for a in al:
                    alleles_seen[a] = name
                p["loci"].append((name, al))
            elif k == "per-organism" and len(w) == 2:
                v = int(_num(w[1]))
                if once(n, s, "per_organism"):
                    p["per_organism"] = v
            elif k == "survive" and len(w) == 3:
                survive_lines.append((n, s, w[1], _num(w[2])))
            elif k == "survive-across-loci" and len(w) == 2:
                if w[1] != "product":
                    b.refuse(n, s, "unknown_line", f"`{w[1]}` is not read as a way survivals combine across loci")
                elif once(n, s, "across"):
                    across_lines.append(n)
                    p["across"] = "product"
            elif k == "recombine" and len(w) == 4:
                r = _num(w[3])
                if once(n, s, "recombine"):
                    recombine_line = (n, s, w[1], w[2], r)
            elif k == "start" and len(w) == 3:
                start_lines.append((n, s, w[1], _num(w[2])))
            elif k == "pass":
                b.refuse(n, s, "two_locus_not_run", "a passing share is not run in a world with two loci")
            elif k == "run" and len(w) == 2:
                v = _num(w[1])
                if once(n, s, "run"):
                    if v < 1:
                        b.refuse(n, s, "value_out_of_range", f"a run length {v} is outside its range")
                    else:
                        p["run"] = int(v)
            else:
                b.refuse(n, s, "unknown_line", f"`{k}` with {len(w) - 1} word(s) after it is not read as a world line")
        except (ValueError, ZeroDivisionError) as e:
            b.refuse(n, s, "number_not_read", f"a number could not be read ({e})")

    loci = p["loci"]
    names = [l for l, _ in loci]
    two = len(loci) == 2
    # genotypes of each locus
    gts = {l: ["".join(g) for g in combinations_with_replacement(al, 2)] for l, al in loci}
    survive: dict[str, dict] = {l: {} for l in names}
    for n, s, g, v in survive_lines:
        where = [l for l in names if g in gts[l]]
        if not where:
            b.refuse(n, s, "not_a_genotype", f"survive {g}: not a genotype of one of the world's loci")
            continue
        l = where[0]
        if g in survive[l] or ("survive", g) in seen:
            b.refuse(n, s, "second_line", "this line restates one already read in the block")
            survive[l].pop(g, None)
            continue
        seen.add(("survive", g))
        if v < 0:
            b.refuse(n, s, "value_out_of_range", f"a survival {v} is outside its range")
            continue
        survive[l][g] = v
    p["survive"] = survive
    # recombination
    if recombine_line is not None:
        n, s, l1, l2, r = recombine_line
        if not two or {l1, l2} != set(names) or l1 == l2:
            b.refuse(n, s, "not_a_locus", f"recombine {l1} {l2}: not the world's two loci")
        elif r < 0 or r > Fraction(1, 2):
            b.refuse(n, s, "value_out_of_range", f"a recombination fraction {r} is outside its range")
        else:
            p["recombine"] = {"loci": [l1, l2], "r": r}
    if not two and p.get("across"):
        b.refuse(across_lines[0], None, "unknown_line", "survival across loci in a world with one locus is not read")
    # start shares over haplotypes
    haps = [f"{a}-{c}" for a in loci[0][1] for c in loci[1][1]] if two else []
    p["haplotypes"] = haps
    start: dict[str, Fraction] = {}
    for n, s, h, v in start_lines:
        if h not in haps:
            b.refuse(n, s, "not_a_haplotype", f"start {h}: not a haplotype of the world")
            continue
        if h in start:
            b.refuse(n, s, "second_line", "this line restates one already read in the block")
            continue
        if v < 0 or v > 1:
            b.refuse(n, s, "value_out_of_range", f"a start share {v} is outside its range")
            continue
        start[h] = v
    p["start"] = start
    # required lines
    need = {"heredity": "heredity", "per_organism": "per-organism", "run": "run", "across": "survive-across-loci",
            "recombine": "recombine"}
    for key, word in need.items():
        if key not in p:
            b.refuse(None, None, "missing_line", f"missing: a `{word}` line that could be read")
    if p.get("per_organism") not in (None, 2):
        b.refuse(None, None, "per_organism", f"per-organism {p['per_organism']}: only two copies per organism are run")
    for l in names:
        for g in gts[l]:
            if g not in survive[l]:
                b.refuse(None, None, "missing_line", f"missing: a survival of {g} that could be read")
    if two:
        stated = set(start)
        if not (stated == set(haps) or stated == set(haps[:-1])):
            b.refuse(None, None, "missing_line", "missing: a start share of a haplotype")
        total = sum(start.values(), Fraction(0))
        if (stated == set(haps) and total != 1) or total > 1:
            b.refuse(None, None, "value_out_of_range", f"the start shares sum to {total}")
    p["loci"] = [[l, list(al)] for l, al in loci]
    b.parsed = p


# ------------------------------------------------------------------------------------------- expressions

def check3(node: ast.AST, ctx: str, reads: set) -> None:
    """Section 2.4: L2's grammar with `run_sum` and its primitives. ctx is `top`, `sum` or `run_sum`."""
    if isinstance(node, ast.Expression):
        return check3(node.body, ctx, reads)
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
        if isinstance(node.op, ast.Div) and isinstance(node.right, ast.Constant) and node.right.value == 0:
            raise ExprError(f"`{ast.unparse(node)}` divides by zero", "division_by_zero")
        check3(node.left, ctx, reads)
        check3(node.right, ctx, reads)
        return
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return check3(node.operand, ctx, reads)
    if isinstance(node, ast.Constant) and isinstance(node.value, int) and not isinstance(node.value, bool):
        return
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and not node.keywords:
        f = node.func.id
        if f in ("sum", "run_sum"):
            if ctx != "top" or len(node.args) != 1:
                raise ExprError(f"`{ast.unparse(node)}` is not read: a sum is nested or has more than one part")
            reads.add(f)
            return check3(node.args[0], f, reads)
        want = {**GRAIN_PRIMS, **RUN_PRIMS, **BOTH, **ANY}.get(f)
        if want is None:
            raise ExprError(f"`{f}` is not a name the language defines")
        if f in GRAIN_PRIMS and ctx != "sum":
            raise ExprError(f"`{ast.unparse(node)}` is read only inside a sum over the grain's genotypes")
        if f in RUN_PRIMS and ctx != "run_sum":
            raise ExprError(f"`{ast.unparse(node)}` is read only inside a sum over the run's genotypes")
        if f in BOTH and ctx == "top":
            raise ExprError(f"`{ast.unparse(node)}` reads a genotype outside any sum")
        got = [a.id if isinstance(a, ast.Name) else None for a in node.args]
        if got != want:
            raise ExprError(f"`{ast.unparse(node)}` is not read: its arguments are not those `{f}` is defined over")
        reads.add(f)
        return
    raise ExprError(f"`{ast.unparse(node)}` is not read as part of an expression")


def read_expr3(text: str) -> tuple[str, set]:
    try:
        for tok in tokenize.generate_tokens(io.StringIO(text.strip()).readline):
            if tok.type == tokenize.NUMBER and not L2.INTEGER.match(tok.string):
                raise ExprError(f"`{tok.string}` is not read as an integer", "number_not_read")
        tree = ast.parse(text.strip(), mode="eval")
    except (SyntaxError, tokenize.TokenError) as e:
        raise ExprError(f"not read as an expression ({getattr(e, 'msg', e)})") from None
    reads: set = set()
    check3(tree, "top", reads)
    return ast.unparse(tree), reads


def reads_run(text: str) -> bool:
    """Section 2.4: a quantity reads the run when its expression contains run_sum (read from the parsed text)."""
    return "run_sum" in read_expr3(text)[1]


# ------------------------------------------------------------------------------------------------ accounts

def read_replicator(rest: str) -> dict:
    w = rest.split()
    if len(w) == 2 and w[0] == "locus" and re.fullmatch(r"\w+", w[1]):
        return {"form": "locus", "loci": [w[1]]}
    if len(w) == 2 and w[0] == "stretch":
        parts = w[1].split("-")
        if len(parts) == 2 and all(re.fullmatch(r"\w+", x) for x in parts) and parts[0] != parts[1]:
            return {"form": "stretch", "loci": parts}
    raise ExprError(f"`{rest.strip()}` is not read as a grain")


def parse_account3(b: Block) -> None:
    """Sections 2.2 to 2.7: an account with a grain, a span, `run_` primitives or a `predicts` claim."""
    p: dict[str, Any] = {"kinds": {}, "quantities": {}, "claims": [], "update": None, "transport": None,
                         "unchecked": [], "words": [], "replicator": None, "span": None}
    claim_lines, update_line, transport_line = [], None, None
    update_reads: set = set()
    quantity_names: set = set()
    read_names: set = set()
    run_quantities: set = set()
    rep_lines, span_lines = [], []
    for n, s in b.lines:
        w = s.split()
        if w[0] == "replicator:":
            rep_lines.append((n, s))
        elif w[0] == "span:":
            span_lines.append((n, s))
        elif w[0] == "kind" and len(w) >= 3 and w[1].endswith(":"):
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
                read_names.discard(name[:-3])
                continue
            quantity_names.add(name[:-3])
            try:
                text, reads = read_expr3(rhs)
                p["quantities"][name[:-3]] = text
                read_names.add(name[:-3])
                if "run_sum" in reads:
                    run_quantities.add(name[:-3])
                    run_quantities.add(("line", name[:-3], n, s))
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
                p["update"], update_reads = L2.read_update(s)
            except ExprError as e:
                b.refuse(n, s, e.code or "update_not_read", f"update not read: {e}")
        elif s.startswith("transport:"):
            if transport_line is not None:
                b.refuse(n, s, "second_line", "a second transport line; neither is chosen")
                p["transport"] = None
                continue
            transport_line = (n, s)
            try:
                p["transport"] = L2.parse_transport(s[len("transport:"):])
            except L2.TransportError as e:
                b.refuse(n, s, e.code, f"transport not read: {e}")
        elif s.startswith("unchecked:"):
            p["unchecked"].append(s[len("unchecked:"):].strip())
        elif s.startswith("words:"):
            p["words"].append(s[len("words:"):].strip())
        else:
            b.refuse(n, s, "unknown_line", f"`{w[0]}` is not read as the start of an account line")
    # the grain
    for i, (n, s) in enumerate(rep_lines):
        if i > 0:
            b.refuse(n, s, "second_line", "a second grain line; neither is chosen")
            p["replicator"] = None
            continue
        try:
            p["replicator"] = read_replicator(s[len("replicator:"):])
        except ExprError as e:
            b.refuse(n, s, "replicator_not_read", f"grain not read: {e}")
    has_grain = p["replicator"] is not None
    # a run-reading quantity needs a grain
    for item in [x for x in run_quantities if isinstance(x, tuple)]:
        _, qn, n, s = item
        if not has_grain:
            b.refuse(n, s, "grain_not_stated", f"quantity `{qn}` reads the run, and the account states no grain")
            p["quantities"].pop(qn, None)
            read_names.discard(qn)
    run_q = {x for x in run_quantities if isinstance(x, str)}
    # the span
    for i, (n, s) in enumerate(span_lines):
        if i > 0:
            b.refuse(n, s, "second_line", "a second span line; neither is chosen")
            p["span"] = None
            continue
        if not has_grain:
            b.refuse(n, s, "grain_not_stated", "a span with no grain stated")
            continue
        v = s[len("span:"):].strip()
        if not L2.INTEGER.match(v):
            b.refuse(n, s, "number_not_read", f"`{v}` is not read as a whole number of generations")
            continue
        if int(v) < 1:
            b.refuse(n, s, "value_out_of_range", f"a span of {v} is outside its range")
            continue
        p["span"] = int(v)
    # claims
    predicts = False
    for n, s, w in claim_lines:
        if w[0] == "claim" and len(w) == 6 and w[1:3] == ["predicts", "next"] and w[4] == "over":
            predicts = True
            q = w[3]
            if not has_grain:
                b.refuse(n, s, "grain_not_stated", "a predicted next share needs a grain, and the account states none")
            elif q not in read_names:
                b.refuse(n, s, "undefined_quantity", f"quantity `{q}` is not defined in this account")
            elif p["span"] is not None and p["span"] > 1 and q in run_q:
                b.refuse(n, s, "span_not_run", f"quantity `{q}` reads the run and cannot be applied {p['span']} times")
            else:
                p["claims"].append({"kind": "predicts", "q": q, "family": w[5], "line": n})
        elif w[0] == "claim" and len(w) == 6 and w[1:3] == ["follows", "change"] and w[4] == "over":
            q = w[3]
            if has_grain:
                b.refuse(n, s, "claim_not_run", "this claim reads no grain, and no runner runs it over one")
            elif q in read_names:
                p["claims"].append({"kind": "follows", "q": q, "family": w[5], "line": n})
            else:
                b.refuse(n, s, "undefined_quantity", f"quantity `{q}` is not defined in this account")
        else:
            b.refuse(n, s, "unknown_line", "the claim line is not read")
    if not claim_lines:
        b.refuse(None, None, "missing_claim", "the account states no claim; its words are kept")
    if predicts and p["span"] is None:
        b.refuse(None, None, "missing_line", "missing: a span that could be read, for the predicted next shares")
    if update_line is not None and transport_line is None:
        b.refuse(update_line[0], update_line[1], "update_without_transport",
                 "an update line with no transport line; no transport is supplied")
        p["update"] = None
    if transport_line is not None and update_line is None:
        b.refuse(transport_line[0], transport_line[1], "transport_without_update",
                 "a transport line with no update line; there is nothing for it to carry")
        p["transport"] = None
    p["update_reads"] = sorted(update_reads) if p["update"] is not None else []
    b.parsed = p
