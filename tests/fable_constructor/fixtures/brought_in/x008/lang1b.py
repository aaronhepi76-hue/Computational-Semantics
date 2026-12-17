"""L1b (X008 part B, S06): L1 with the quantity menu removed. An account defines each quantity it names:

  quantity <name>(R) = <expression>

Expressions use + - * / and numbers, p(R), and sum(...) over genotypes g of freq(g), survive(g),
share(g,R) (share of R among g's gametes), count(g,R) (copies of R in g). A claim
`claim follows change <name> over <family>` holds at a world when, every generation and every allele R,
the sign of R's change equals the sign of (quantity - 1). Worlds, problems and the other claims are L1's.
"""
from __future__ import annotations

import ast
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lang1 as L  # noqa: E402

PRIMS_G = {"freq", "survive", "share", "count"}
PRIMS = PRIMS_G | {"p", "sum"}


class ExprError(Exception):
    pass


def check_expr(node, inside_sum=False):
    if isinstance(node, ast.Expression):
        return check_expr(node.body, inside_sum)
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
        check_expr(node.left, inside_sum); check_expr(node.right, inside_sum); return
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        check_expr(node.operand, inside_sum); return
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        f = node.func.id
        if f not in PRIMS:
            raise ExprError(f"unknown name `{f}`; expressions may use {sorted(PRIMS)}")
        if f == "sum":
            if inside_sum or len(node.args) != 1:
                raise ExprError("sum takes one expression and cannot be nested")
            check_expr(node.args[0], True); return
        if f in PRIMS_G and not inside_sum:
            raise ExprError(f"`{f}` names a genotype g and may appear only inside sum(...)")
        want = {"freq": ["g"], "survive": ["g"], "share": ["g", "R"], "count": ["g", "R"], "p": ["R"]}[f]
        got = [a.id if isinstance(a, ast.Name) else None for a in node.args]
        if got != want:
            raise ExprError(f"`{f}` takes ({', '.join(want)}), got {ast.unparse(node)}")
        return
    raise ExprError(f"not allowed in an expression: {ast.unparse(node)}")


def evaluate(node, world, p, R, g=None):
    if isinstance(node, ast.Expression):
        return evaluate(node.body, world, p, R, g)
    if isinstance(node, ast.BinOp):
        a, b = evaluate(node.left, world, p, R, g), evaluate(node.right, world, p, R, g)
        return {ast.Add: a + b, ast.Sub: a - b, ast.Mult: a * b}.get(type(node.op)) if not isinstance(node.op, ast.Div) else a / b
    if isinstance(node, ast.UnaryOp):
        return -evaluate(node.operand, world, p, R, g)
    if isinstance(node, ast.Constant):
        return F(node.value)
    f = node.func.id
    if f == "sum":
        return sum((evaluate(node.args[0], world, p, R, gg) for gg in world["genotypes"]), F(0))
    if f == "p":
        return p[R]
    if f == "freq":
        return p[g[0]] * p[g[1]] * (1 if g[0] == g[1] else 2)
    if f == "survive":
        return world["survive"][g]
    if f == "share":
        return L.gamete_share(world, g, R)
    if f == "count":
        return F(g.count(R))
    raise ExprError(f)


def parse_account_b(b: L.Block) -> None:
    rest, quantities = [], {}
    for n, s in b.lines:
        if s.startswith("quantity "):
            try:
                lhs, rhs = s[len("quantity "):].split("=", 1)
                name = lhs.strip()
                if not name.endswith("(R)"):
                    raise ExprError("the left side must be <name>(R)")
                tree = ast.parse(rhs.strip(), mode="eval")
                check_expr(tree)
                quantities[name[:-3]] = {"tree": tree, "text": rhs.strip()}
            except (ExprError, SyntaxError) as e:
                b.refusals.append(L.Refusal(b.id, n, s, f"quantity not read: {e}"))
        else:
            rest.append((n, s))
    claims_b, rest2 = [], []
    for n, s in rest:
        w = s.split()
        if len(w) == 6 and w[:3] == ["claim", "follows", "change"] and w[4] == "over":
            if w[3] not in quantities:
                b.refusals.append(L.Refusal(b.id, n, s, f"quantity `{w[3]}` is not defined in this account; "
                                            "define it with `quantity <name>(R) = <expression>`"))
            claims_b.append({"kind": "follows-defined", "q": w[3], "family": w[5], "line": s})
        else:
            rest2.append((n, s))
    b.lines = rest2
    L.parse_account(b)
    # parse_account refuses an account without a claim; drop that refusal if a defined claim exists
    if claims_b:
        b.refusals = [r for r in b.refusals if not r.reason.startswith("missing: at least one `claim`")]
    b.parsed["claims"] = claims_b + b.parsed["claims"]
    b.parsed["quantities"] = {k: v["text"] for k, v in quantities.items()}
    b.parsed["_trees"] = {k: v["tree"] for k, v in quantities.items()}


def parse(src: str):
    blocks = L.split_blocks(src)
    for b in blocks:
        if b.kind == "world":
            L.parse_world(b)
        elif b.kind == "problem":
            L.parse_problem(b)
        elif b.kind == "account":
            parse_account_b(b)
    return blocks


def check_follows_defined(claim, acc, world):
    if world["heredity"] != "copying":
        return {"verdict": "not applicable", "why": "the primitives are defined for copying worlds only"}
    tree = acc["_trees"][claim["q"]]
    p = L.start_shares(world)
    fails, n = [], 0
    for t in range(world["run"]):
        st = L.step_copying(world, p)
        for R in world["alleles"]:
            if p[R] == 0:  # an absent variant is not checked (part A's copies sign gave 0 here)
                continue
            ch = L.sign(st["next"][R] - p[R])
            try:
                q = evaluate(tree, world, p, R)
                qs = L.sign(q - 1)
            except ZeroDivisionError:
                qs = "undefined (division by zero)"
            n += 1
            if ch != qs:
                fails.append({"t": t, "variant": R, "change": ch, claim["q"]: qs})
        p = {a: v.limit_denominator(L.LIM) for a, v in st["next"].items()}
    return {"verdict": "holds" if not fails else "fails", "checks": n, "failures": len(fails), "first_failures": fails[:3]}
