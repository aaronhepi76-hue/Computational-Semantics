"""M8 runner of L2's `claim follows change` on statements, and of L3's `predicts next` through M4's runner (12_m8 specification, decision 16, ruling 5).

The claim is given to X008's part B check (`lang1b.check_follows_defined`: fractions, `limit_denominator` each
generation), the world read from the world statement's text by M1's copy of X008's library (`lang1_m1.parse`, as
M6b's `l1_world` does), the account built from the statement's parsed quantities by `ast.parse`, which is what
lang1b's own reader does with a quantity's text. A two-locus world is not read by that library: `not applicable`.
A world whose mean survival is 0 at some generation: `unevaluable`, with the generation (as M4's runner does).
Where the verdict is `not applicable`, the runner part records the step as not run.

Fixture code. Writer: the M8 build agent (LLM-assisted). Imports X008's files and M1's copy read-only.
"""
from __future__ import annotations

import ast
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.dirname(HERE)
for p in (os.path.join(FIX, "m1"), os.path.join(FIX, "brought_in", "x008"), os.path.join(FIX, "m4")):
    if p not in sys.path:
        sys.path.insert(0, p)

import lang1_m1 as L  # noqa: E402
import lang1b as LB  # noqa: E402
import runner_m4 as RM  # noqa: E402

# X008's ratio (statements_b.l1, Gb's `copies`): the copying step written as a ratio (X008 result 2), compared after
# ast.unparse with the quantity as the parser normalised it (ruling 10, C4)
RATIO = ast.unparse(ast.parse("sum(freq(g)*survive(g)*share(g,R)) / (p(R) * sum(freq(g)*survive(g)))", mode="eval"))
STEP = "step_copying"
NOT_RUN = "not run"


def l1_world(world_text: str) -> dict:
    bs = [b for b in L.parse(world_text) if b.kind == "world"]
    if len(bs) != 1 or bs[0].refusals:
        raise ValueError(f"not one well-formed L1 world: {[r for b in bs for r in b.refusals]}")
    return bs[0].parsed


def runner_part(q_text: str, applies: bool) -> dict:
    qn = ast.unparse(ast.parse(q_text, mode="eval"))
    if not applies:
        return {"text": "not run", "quantity_from": f"quantity {qn}", "runner_step": NOT_RUN}
    return {"text": "lang1b's check on step_copying's state; the claim's quantity as written",
            "quantity_from": STEP if qn == RATIO else f"quantity {qn}", "runner_step": STEP}


def _dead_at(world: dict) -> int | None:
    """The first generation at which the mean survival is 0, stepping as lang1b's check steps."""
    p = L.start_shares(world)
    for t in range(world["run"]):
        try:
            st = L.step_copying(world, p)
        except ZeroDivisionError:
            return t
        p = {a: v.limit_denominator(L.LIM) for a, v in st["next"].items()}
    return None


def run_cell(world_text: str, world_content: dict, account_content: dict, claim_index: int, tol: str) -> dict:
    """One pool cell. A `predicts next` claim goes to M4's runner (decision 16) with the tolerance; where it returns
    `not applicable`, the step is recorded as not run (ruling 5). A `follows change` claim goes to lang1b."""
    claim = account_content["claims"][claim_index]
    if claim["kind"] == "predicts":
        out = RM.run_cell(world_content, account_content, claim_index, tol)
        if out["result"]["verdict"] == "not applicable":
            q = account_content["quantities"][claim["q"]]
            out["runner_part"] = {"text": "not run", "quantity_from": f"quantity {q}", "runner_step": NOT_RUN}
        return out
    if claim["kind"] != "follows":
        raise ValueError(f"runner_m8 runs `follows change` and `predicts next` claims, not {claim['kind']!r}")
    q_text = account_content["quantities"][claim["q"]]
    out = {"verdict": None, "not_applicable_reason": None, "counts": None, "failures": None, "first_failures": None,
           "unevaluable_at": None}
    if "loci" in world_content:
        out.update(verdict="not applicable",
                   not_applicable_reason="a two-locus world: this claim's runner takes one-locus worlds")
        return {"result": out, "runner_part": runner_part(q_text, False)}
    try:
        world = l1_world(world_text)
    except ValueError as e:      # a world L2 reads and X008's library does not: the step is not run
        out.update(verdict="not applicable", not_applicable_reason=f"X008's library does not read this world: {e}")
        return {"result": out, "runner_part": runner_part(q_text, False)}
    acc = {"_trees": {claim["q"]: ast.parse(q_text, mode="eval")}}
    try:
        r = LB.check_follows_defined({"q": claim["q"]}, acc, world)
    except ZeroDivisionError:
        t = _dead_at(world)
        if t is None:
            raise
        out.update(verdict="unevaluable", unevaluable_at={"t": t, "unit": None, "reason": "the mean survival is 0"})
        return {"result": out, "runner_part": runner_part(q_text, True)}
    if r["verdict"] == "not applicable":
        out.update(verdict="not applicable", not_applicable_reason=r.get("why"))
        return {"result": out, "runner_part": runner_part(q_text, False)}
    out.update(verdict=r["verdict"], counts={"checks": r["checks"]}, failures=r["failures"],
               first_failures=_plain(r["first_failures"]))
    return {"result": out, "runner_part": runner_part(q_text, True)}


def _plain(x):
    if isinstance(x, Fraction):
        return str(x)
    if isinstance(x, dict):
        return {str(k): _plain(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_plain(v) for v in x]
    return x
