"""The *same relation* mark (theory 4.6), as this trial reads it, and the world-state test for witnesses.

same_relation(target_rels, cand_rel, anchored, port_map, pair_edit):
  target side = conjunction of the relations of the target components the candidate's update is anchored to,
  each taken at the pair's edit (a component the edit replaces contributes its `comp@edit` relation), with
  every target port outside the image of the port map existentially projected out; candidate side = the
  candidate's update relation with its ports renamed by the port map. Same relation iff the two are
  equivalent (z3 proves it). 'unknown' if z3 cannot decide.

Relation strings are the compact format's: Python-like arithmetic, comparisons and `and`.
"""
from __future__ import annotations

import ast
from fractions import Fraction

import z3


def to_z3(text: str, env: dict[str, z3.ArithRef]):
    def go(n):
        if isinstance(n, ast.Expression):
            return go(n.body)
        if isinstance(n, ast.BoolOp):
            parts = [go(v) for v in n.values]
            return z3.And(*parts) if isinstance(n.op, ast.And) else z3.Or(*parts)
        if isinstance(n, ast.UnaryOp):
            if isinstance(n.op, ast.USub):
                return -go(n.operand)
            if isinstance(n.op, ast.Not):
                return z3.Not(go(n.operand))
        if isinstance(n, ast.BinOp):
            a, b = go(n.left), go(n.right)
            return {ast.Add: lambda: a + b, ast.Sub: lambda: a - b, ast.Mult: lambda: a * b,
                    ast.Div: lambda: a / b}[type(n.op)]()
        if isinstance(n, ast.Compare):
            out, left = [], go(n.left)
            for op, rc in zip(n.ops, n.comparators):
                right = go(rc)
                out.append({ast.Eq: lambda: left == right, ast.NotEq: lambda: left != right,
                            ast.Lt: lambda: left < right, ast.LtE: lambda: left <= right,
                            ast.Gt: lambda: left > right, ast.GtE: lambda: left >= right}[type(op)]())
                left = right
            return z3.And(*out) if len(out) > 1 else out[0]
        if isinstance(n, ast.Constant):
            return z3.RealVal(Fraction(n.value))
        if isinstance(n, ast.Name):
            if n.id not in env:
                env[n.id] = z3.Real(n.id)
            return env[n.id]
        raise ValueError(f"cannot read {ast.dump(n)}")
    return go(ast.parse(text, mode="eval"))


def equivalent(a, b, timeout_ms=20000) -> str:
    s = z3.Solver()
    s.set("timeout", timeout_ms)
    s.add(a != b)
    r = s.check()
    return "same" if r == z3.unsat else ("different" if r == z3.sat else "unknown")


def same_relation(target_rels: dict[str, str], cand_rel: str, anchored: list[str],
                  port_map: dict[str, str], pair_edit: str, edits: list) -> str:
    """port_map: candidate port -> target port."""
    replaced = set()
    for e in edits:
        if isinstance(e, dict) and e.get("edit_id") == pair_edit and e.get("kind") == "rel_replace":
            replaced = set(e["repl"])
    env: dict[str, z3.ArithRef] = {}
    parts = []
    for c in anchored:
        txt = target_rels.get(f"{c}@{pair_edit}") if c in replaced else target_rels[c]
        if txt is None:
            txt = target_rels[c]
        parts.append(to_z3(txt, env))
    tside = z3.And(*parts) if parts else z3.BoolVal(True)
    keep = set(port_map.values())
    extra = [v for k, v in env.items() if k not in keep]
    if extra:
        tside = z3.Exists(extra, tside)
    cenv = {cp: (env[tp] if tp in env else z3.Real(tp)) for cp, tp in port_map.items()}
    for cp, tp in port_map.items():
        env.setdefault(tp, cenv[cp])
    cside = to_z3(cand_rel, cenv)
    unmapped = [k for k in cenv if k not in port_map]
    if unmapped:
        return f"different (candidate ports with no counterpart: {unmapped})"
    return equivalent(tside, cside)


def is_world_state(witness: dict[str, str], world: dict[str, str], port_map: dict[str, str]) -> dict:
    """A witness is a world's own state when its parameter values are the world's, its frequency p0 is
    strictly between 0 and 1, and the population survives (mean survival > 0). witness: candidate port ->
    value; world: target parameter -> value; port_map: candidate port -> target port."""
    if not witness:
        return {"world_state": None, "why_not": ["no state witness (the refutation carries no port values)"]}
    w = {port_map.get(k, k): Fraction(v) for k, v in witness.items()}
    reasons = []
    if "t" not in w and all(k in w for k in ("p0", "p1", "sAA", "sAa", "saa")):
        # the candidate has no passing-share port: read the share the target's update needs for this witness
        p = w["p0"]
        den = 2 * p * (1 - p) * w["sAa"]
        m = p * p * w["sAA"] + 2 * p * (1 - p) * w["sAa"] + (1 - p) * (1 - p) * w["saa"]
        if den != 0:
            w["t"] = (w["p1"] * m - p * p * w["sAA"]) / den
            reasons_t = "implied"
        else:
            reasons.append("passing share not determined by the witness (no t port, heterozygote term zero)")
    for k in ("sAA", "sAa", "saa", "t"):
        if k in w and w[k] != Fraction(world[k]):
            reasons.append(f"{k} = {w[k]} (world: {world[k]})")
    p = w.get("p0")
    if p is not None and not (0 < p < 1):
        reasons.append(f"p0 = {p} not in (0, 1)")
    if p is not None and all(k in w for k in ("sAA", "sAa", "saa")):
        m = p * p * w["sAA"] + 2 * p * (1 - p) * w["sAa"] + (1 - p) * (1 - p) * w["saa"]
        if not m > 0:
            reasons.append(f"mean survival {m} not > 0")
    return {"world_state": not reasons, "why_not": reasons}
