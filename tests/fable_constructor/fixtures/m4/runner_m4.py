"""M4 runner: one- and two-locus copying worlds, and the check of a `predicts next` claim, as specified in
semantics/spec/06_constructor_bridge/07_m4_grain_span_and_origin_specification.md, sections 2.4, 2.6, 3 and 4.

Fixture code. It reads a world and an account as their statements' parsed content (as the record files it: numbers
written as fractions in strings) and computes in binary64, each world value converted once from its exact value.
The two-locus step follows X009's `step` (run.py) operation for operation.
"""
from __future__ import annotations

import ast
import math
from fractions import Fraction
from itertools import combinations_with_replacement as cwr
from typing import Any

RUNNER_NAME = "runner_m4"
GRAIN_STEP = ast.unparse(ast.parse("sum(freq(g)*survive(g)*share(g,R)) / sum(freq(g)*survive(g))", mode="eval"))
RUN_STEP = ast.unparse(ast.parse(
    "run_sum(run_freq(g)*run_survive(g)*run_share(g,R)) / run_sum(run_freq(g)*run_survive(g))", mode="eval"))


def F(x) -> Fraction:
    return x if isinstance(x, Fraction) else Fraction(str(x))


def gt(al: list[str], a: str, b: str) -> str:
    """A locus genotype written as L2 writes it: the two alleles in the locus line's order."""
    return "".join(sorted((a, b), key=al.index))


class Unevaluable(Exception):
    """A value that cannot be computed. `unit` is the grain's unit whose value it is, or None for the run's own
    step (section 2.6)."""

    def __init__(self, reason: str, unit: str | None = None):
        super().__init__(reason)
        self.unit = unit


# ------------------------------------------------------------------------------------------------ worlds

class World:
    """A world from its statement's content. kind: `two` (two loci), `one` (one-locus copying), `blending`."""

    def __init__(self, c: dict):
        self.c = c
        if c.get("heredity") == "blending":
            self.kind, self.loci, self.units = "blending", [], []
            self.run = int(c["run"])
            return
        if "loci" in c:
            self.kind = "two"
            self.loci = [(l, list(al)) for l, al in c["loci"]]
            (l1, a1), (l2, a2) = self.loci
            self.haps = [(x, y) for x in a1 for y in a2]
            self.units = [f"{x}-{y}" for x, y in self.haps]
            self.w = {l: {g: float(F(v)) for g, v in c["survive"][l].items()} for l, _ in self.loci}
            self.r_exact = F(c["recombine"]["r"])
            self.r = float(self.r_exact)
            st = {h: F(v) for h, v in c["start"].items()}
            if len(st) == len(self.units) - 1:
                st[self.units[-1]] = 1 - sum(st.values(), Fraction(0))
            self.x0 = [float(st[u]) for u in self.units]
        else:
            self.kind = "one"
            al = list(c["alleles"])
            self.loci = [(c["locus"], al)]
            self.units = al
            self.w = {c["locus"]: {g: float(F(v)) for g, v in c["survive"].items()}}
            self.passes = {g: (a, float(F(s))) for g, (a, s) in c["pass"].items()}
            st = {a: F(v) for a, v in c["start"].items()}
            if len(st) == len(al) - 1:
                st[al[-1]] = 1 - sum(st.values(), Fraction(0))
            self.x0 = [float(st[a]) for a in al]
            self.r_exact = Fraction(0)
        self.run = int(c["run"])

    @property
    def locus_names(self) -> list[str]:
        return [l for l, _ in self.loci]

    def r_zero(self) -> bool:
        return self.kind == "one" or (self.kind == "two" and self.r_exact == 0)

    # ---- the run's genotypes (pairs of units), survival and transmission

    def organism_survival(self, u: int, v: int) -> float:
        if self.kind == "two":
            (l1, a1), (l2, a2) = self.loci
            hu, hv = self.haps[u], self.haps[v]
            return self.w[l1][gt(a1, hu[0], hv[0])] * self.w[l2][gt(a2, hu[1], hv[1])]
        (l, al), = self.loci
        return self.w[l][gt(al, self.units[u], self.units[v])]

    def one_locus_share(self, a: str, b: str, R: str) -> float:
        """R's share among the gametes of genotype ab at the one locus: the world's pass line, else copies over 2."""
        (l, al), = self.loci
        g = gt(al, a, b)
        if a != b and g in self.passes:
            pa, s = self.passes[g]
            if R == pa:
                return s
            if R in (a, b):
                return 1 - s
            return 0.0
        return ((a == R) + (b == R)) / 2

    def step(self, x: list[float]) -> list[float]:
        """Section 3.2. Two loci: X009's `step`, operation for operation. One locus: the M2 update in binary64."""
        if self.kind == "two":
            n = len(self.units)
            nxt = [0.0] * n
            wbar = 0.0
            r = self.r
            (l1, a1), (l2, a2) = self.loci
            for i in range(n):
                for j in range(n):
                    f = x[i] * x[j]
                    w = self.organism_survival(i, j)
                    wbar += f * w
                    g = f * w
                    hi, hj = self.haps[i], self.haps[j]
                    for k, p in ((i, (1 - r) / 2), (j, (1 - r) / 2),
                                 (self.haps.index((hi[0], hj[1])), r / 2), (self.haps.index((hj[0], hi[1])), r / 2)):
                        nxt[k] += g * p
            if wbar == 0:
                raise Unevaluable("the run's mean survival is 0")
            return [v / wbar for v in nxt]
        al = self.units
        pairs = list(cwr(range(len(al)), 2))
        den = 0.0
        for u, v in pairs:
            den += (x[u] * x[u] if u == v else 2 * x[u] * x[v]) * self.organism_survival(u, v)
        if den == 0:
            raise Unevaluable("the run's mean survival is 0")
        out = []
        for R in al:
            num = 0.0
            for u, v in pairs:
                num += (x[u] * x[u] if u == v else 2 * x[u] * x[v]) * self.organism_survival(u, v) * \
                    self.one_locus_share(al[u], al[v], R)
            out.append(num / den)
        return out

    def trajectory(self) -> tuple[list[list[float]], dict | None]:
        """x_0 .. x_run, or as far as the run can be computed, with the reason it stopped."""
        xs = [list(self.x0)]
        for t in range(self.run):
            try:
                xs.append(self.step(xs[-1]))
            except Unevaluable as e:
                return xs, {"t": t, "unit": None, "reason": str(e)}
        return xs, None


# ------------------------------------------------------------------------------------------------ grains

class Grain:
    """An account's grain in a world (section 2.4): its units, its genotypes, its own survival and transmission."""

    def __init__(self, world: World, rep: dict):
        self.world, self.rep = world, rep
        self.loci = list(rep["loci"])
        W = world
        if rep["form"] == "locus":
            (L,) = self.loci
            self.index = W.locus_names.index(L)
            self.al = dict(W.loci)[L]
            self.units = list(self.al)
        else:
            self.units = list(W.units)          # the stretch covers both of the world's loci (checked by applies)

    def shares(self, x: list[float]) -> list[float]:
        """The grain's shares of its units from the run's state (locus grain: marginals, in haplotype order)."""
        W = self.world
        if self.rep["form"] == "stretch" or W.kind == "one":
            return list(x)
        out = []
        for a in self.al:
            s = 0.0
            first = True
            for h, xh in zip(W.haps, x):
                if h[self.index] == a:
                    s = xh if first else s + xh
                    first = False
            out.append(s)
        return out

    def survive(self, u: str, v: str) -> float:
        W = self.world
        if self.rep["form"] == "locus":
            (L,) = self.loci
            return W.w[L][gt(self.al, u, v)]
        iu, iv = W.units.index(u), W.units.index(v)
        return W.organism_survival(iu, iv)

    def share(self, u: str, v: str, R: str) -> float:
        if self.rep["form"] == "locus" and self.world.kind == "one":
            return self.world.one_locus_share(u, v, R)
        return ((u == R) + (v == R)) / 2

    def run_count(self, iu: int, iv: int, R: str) -> int:
        """Copies of grain unit R in the run's genotype (iu, iv)."""
        W = self.world
        if self.rep["form"] == "stretch" or W.kind == "one":
            return (W.units[iu] == R) + (W.units[iv] == R)
        return (W.haps[iu][self.index] == R) + (W.haps[iv][self.index] == R)

    def run_share(self, iu: int, iv: int, R: str) -> float:
        """R's share among the gametes the runner makes from (iu, iv), recombination included."""
        W = self.world
        if W.kind == "one":
            return W.one_locus_share(W.units[iu], W.units[iv], R)
        if self.rep["form"] == "locus":
            return self.run_count(iu, iv, R) / 2
        r = W.r
        hu, hv = W.haps[iu], W.haps[iv]
        out = 0.0
        for h, p in ((hu, (1 - r) / 2), (hv, (1 - r) / 2), ((hu[0], hv[1]), r / 2), ((hv[0], hu[1]), r / 2)):
            if f"{h[0]}-{h[1]}" == R:
                out += p
        return out


def evaluate(tree: ast.AST, R: str, grain: Grain, y: dict[str, float], x: list[float]) -> float:
    """A quantity's value for unit R: grain primitives read y (the grain's shares), run primitives read x."""
    W = grain.world

    def ev(node, g=None, kind=None):
        if isinstance(node, ast.Expression):
            return ev(node.body, g, kind)
        if isinstance(node, ast.BinOp):
            a, b = ev(node.left, g, kind), ev(node.right, g, kind)
            if isinstance(node.op, ast.Add):
                return a + b
            if isinstance(node.op, ast.Sub):
                return a - b
            if isinstance(node.op, ast.Mult):
                return a * b
            if b == 0:
                raise Unevaluable("a division by zero")
            return a / b
        if isinstance(node, ast.UnaryOp):
            return -ev(node.operand, g, kind)
        if isinstance(node, ast.Constant):
            return node.value
        f = node.func.id
        if f == "p":
            return y[R]
        if f == "sum":
            tot = 0.0
            for u, v in cwr(grain.units, 2):
                tot += ev(node.args[0], (u, v), "grain")
            return tot
        if f == "run_sum":
            tot = 0.0
            for iu, iv in cwr(range(len(W.units)), 2):
                tot += ev(node.args[0], (iu, iv), "run")
            return tot
        u, v = g
        if f == "freq":
            return y[u] * y[u] if u == v else 2 * y[u] * y[v]
        if f == "survive":
            return grain.survive(u, v)
        if f == "share":
            return grain.share(u, v, R)
        if f == "run_freq":
            return x[u] * x[u] if u == v else 2 * x[u] * x[v]
        if f == "run_survive":
            return W.organism_survival(u, v)
        if f == "run_share":
            return grain.run_share(u, v, R)
        if f == "count":
            return ((u == R) + (v == R)) if kind == "grain" else grain.run_count(u, v, R)
        raise Unevaluable(f"`{f}` is not evaluated")

    val = ev(tree)
    if not math.isfinite(val):
        raise Unevaluable("a value that is not finite")
    return float(val)


# ------------------------------------------------------------------------------------------------ cells

def reads_run(q: str) -> bool:
    """Sections 2.4 and 4.2: the quantity reads the run when its parsed expression contains a call of run_sum."""
    return any(isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "run_sum"
               for n in ast.walk(ast.parse(q, mode="eval")))


def origin_basis(world: World, account: dict, claim: dict) -> dict:
    """Section 4.2."""
    q = account["quantities"][claim["q"]]
    rep = account.get("replicator")
    return {"reads_run": reads_run(q),
            "grain": sorted(rep["loci"]) if rep else None,
            "world_loci": sorted(world.locus_names) if world.kind != "blending" else [],
            "r_zero": world.kind in ("one", "two") and world.r_zero()}


def runner_part(world: World, account: dict, claim: dict) -> dict:
    """Section 4.3: quantity_from equals runner_step when the quantity's text is the runner's step written in L3."""
    q = account["quantities"][claim["q"]]
    if world.kind == "blending":
        return {"text": "not run (blending)", "quantity_from": f"quantity {q}", "runner_step": "not run"}
    step = "step_two_locus" if world.kind == "two" else "step_copying"
    rep = account["replicator"]
    state_unit = sorted(rep["loci"]) == sorted(world.locus_names) and world.r_zero()
    is_step = q == RUN_STEP or (q == GRAIN_STEP and state_unit)
    return {"text": f"the runner's {step}; the claim's quantity as written",
            "quantity_from": step if is_step else f"quantity {q}", "runner_step": step}


def applies(world: World, account: dict) -> str | None:
    rep = account["replicator"]
    if world.kind == "blending":
        return "blending: the runner does not run this world"
    missing = [l for l in rep["loci"] if l not in world.locus_names]
    if missing:
        return f"the world has no locus {', '.join(missing)}"
    if rep["form"] == "stretch" and sorted(rep["loci"]) != sorted(world.locus_names):
        return "the stretch is not the world's loci"
    if world.run < account["span"]:
        return "the span leaves no check in this world"
    return None


def predict(grain: Grain, tree: ast.AST, x: list[float], n: int) -> dict[str, float]:
    """The predicted shares of the grain's units n generations on from the run's state x: the quantity applied n
    times at the grain (section 2.6). The one iteration both the cells and the comparison with X009's part B use.
    Raises Unevaluable naming the unit whose value could not be computed."""
    y = dict(zip(grain.units, grain.shares(x)))
    for _ in range(n):
        nxt = {}
        for R in grain.units:
            try:
                nxt[R] = evaluate(tree, R, grain, y, x)
            except Unevaluable as e:
                raise Unevaluable(str(e), R) from None
        y = nxt
    return y


def run_cell(world_content: dict, account_content: dict, claim_index: int, tol: Fraction | str) -> dict:
    """One runner cell of a `predicts next` claim (section 2.6), with its runner part (section 4.3)."""
    world = World(world_content)
    acc = account_content
    claim = acc["claims"][claim_index]
    n = int(acc["span"])
    tolf = float(F(tol))
    out: dict[str, Any] = {"verdict": None, "not_applicable_reason": None, "span": n, "counts": None,
                           "failures": None, "first_failures": None, "max_error": None, "unevaluable_at": None,
                           "origin_basis": origin_basis(world, acc, claim)}
    part = runner_part(world, acc, claim)
    why = applies(world, acc)
    if why is not None:
        out.update(verdict="not applicable", not_applicable_reason=why)
        return {"result": out, "runner_part": part}
    grain = Grain(world, acc["replicator"])
    tree = ast.parse(acc["quantities"][claim["q"]], mode="eval")
    xs, stop = world.trajectory()
    checks = failures = 0
    first = None
    maxe = None
    unev = None
    for t in range(world.run - n + 1):
        if t + n >= len(xs):
            unev = dict(stop, t=t)      # t names the check that cannot be made; the unit is None (the run stopped)
            break
        try:
            y = predict(grain, tree, xs[t], n)
        except Unevaluable as e:
            unev = {"t": t, "unit": e.unit, "reason": str(e)}
            break
        truth = dict(zip(grain.units, grain.shares(xs[t + n])))
        err = max(abs(y[R] - truth[R]) for R in grain.units)
        checks += 1
        maxe = err if maxe is None else max(maxe, err)
        if err > tolf:
            failures += 1
            if first is None:
                first = t
    out.update(counts={"checks": checks}, failures=failures, first_failures=first, max_error=maxe,
               unevaluable_at=unev)
    out["verdict"] = "unevaluable" if unev else ("fails" if failures else "holds")
    return {"result": out, "runner_part": part}


def predicted_at(world_content: dict, account_content: dict, t: int = 0) -> dict[str, float]:
    """The predicted shares of the grain's units at t + span from the run's state at t (section 6.3)."""
    world = World(world_content)
    acc = account_content
    grain = Grain(world, acc["replicator"])
    tree = ast.parse(acc["quantities"][acc["claims"][0]["q"]], mode="eval")
    xs, _ = world.trajectory()
    return predict(grain, tree, xs[t], int(acc["span"]))
