"""M6 runner: M4's runner (runner_m4) extended at one point, the two-locus step with drive at the first locus, as
specified in semantics/spec/06_constructor_bridge/09_m6_operators_specification.md, section 3.

In a world without a two-locus `pass` line, run_cell returns runner_m4.run_cell(...) unchanged. In a world with one,
the step gives the drive weights s'(1-r), (1-s')(1-r), s'r, (1-s')r (X003's meiosis); every primitive keeps M4's
meaning (ruling 1): `share` at a locus grain reads the world's pass line where it has one, else copies over two; at
a stretch grain, copies of the haplotype over two. `share_reading="drive"` reads `share` at a stretch grain under the
drive and recombination weights instead; it is used only for a reported figure (section 13.2).

Fixture code. Imports runner_m4 read-only. Writer: the M6 build agent (LLM-assisted), 2026-12-17.
"""
from __future__ import annotations

import ast
import os
import sys
from typing import Any

HERE = os.path.dirname(os.path.abspath(__file__))
_M4 = os.path.join(HERE, "..", "m4")
if _M4 not in sys.path:
    sys.path.insert(0, _M4)
import runner_m4 as RM  # noqa: E402

RUNNER_NAME = "runner_m6"
F = RM.F
gt = RM.gt
Unevaluable = RM.Unevaluable


def has_drive(world_content: dict) -> bool:
    return "loci" in world_content and bool(world_content.get("pass"))


class World6(RM.World):
    def __init__(self, c: dict):
        super().__init__(c)
        self.pass2: dict[str, tuple[str, float]] = {}
        if self.kind == "two" and c.get("pass"):
            self.pass2 = {g: (a, float(F(s))) for g, (a, s) in c["pass"].items()}

    def s_prime(self, hi: tuple, hj: tuple) -> float | None:
        """The share passed by haplotype hi's first-locus allele from the pair (hi, hj), or None (no drive)."""
        (_l1, a1), _ = self.loci
        if hi[0] == hj[0]:
            return None
        g = gt(a1, hi[0], hj[0])
        if g not in self.pass2:
            return None
        a, s = self.pass2[g]
        return s if hi[0] == a else 1 - s

    def weights(self, i: int, j: int) -> list[tuple[int, float]]:
        hi, hj = self.haps[i], self.haps[j]
        r = self.r
        ks = (i, j, self.haps.index((hi[0], hj[1])), self.haps.index((hj[0], hi[1])))
        sp = self.s_prime(hi, hj)
        if sp is None:
            ws = ((1 - r) / 2, (1 - r) / 2, r / 2, r / 2)
        else:
            ws = (sp * (1 - r), (1 - sp) * (1 - r), sp * r, (1 - sp) * r)
        return list(zip(ks, ws))

    def step(self, x: list[float]) -> list[float]:
        if self.kind != "two" or not self.pass2:
            return super().step(x)
        n = len(self.units)
        nxt = [0.0] * n
        wbar = 0.0
        for i in range(n):
            for j in range(n):
                f = x[i] * x[j]
                w = self.organism_survival(i, j)
                wbar += f * w
                g = f * w
                for k, p in self.weights(i, j):
                    nxt[k] += g * p
        if wbar == 0:
            raise Unevaluable("the run's mean survival is 0")
        return [v / wbar for v in nxt]


class Grain6(RM.Grain):
    def __init__(self, world: World6, rep: dict, share_reading: str = "m4"):
        super().__init__(world, rep)
        self.share_reading = share_reading

    def share(self, u: str, v: str, R: str) -> float:
        W = self.world
        if self.rep["form"] == "locus" and W.kind == "two" and W.pass2 and self.index == 0 and u != v:
            g = gt(self.al, u, v)
            if g in W.pass2:
                a, s = W.pass2[g]
                if R == a:
                    return s
                if R in (u, v):
                    return 1 - s
                return 0.0
        if self.rep["form"] == "stretch" and self.share_reading == "drive" and W.pass2:
            iu, iv = W.units.index(u), W.units.index(v)
            tot = 0.0
            for a, b in ((iu, iv), (iv, iu)):
                for k, p in W.weights(a, b):
                    if W.units[k] == R:
                        tot += p
            return tot / 2
        return super().share(u, v, R)

    def run_share(self, iu: int, iv: int, R: str) -> float:
        W = self.world
        if W.kind == "two" and W.pass2:
            out = 0.0
            for k, p in W.weights(iu, iv):
                h = W.haps[k]
                unit = h[self.index] if self.rep["form"] == "locus" else f"{h[0]}-{h[1]}"
                if unit == R:
                    out += p
            return out
        return super().run_share(iu, iv, R)


def run_cell(world_content: dict, account_content: dict, claim_index: int, tol, share_reading: str = "m4") -> dict:
    """runner_m4.run_cell, with the step and grain above in a world with a two-locus `pass` line."""
    if not has_drive(world_content):
        return RM.run_cell(world_content, account_content, claim_index, tol)
    world = World6(world_content)
    acc = account_content
    claim = acc["claims"][claim_index]
    n = int(acc["span"])
    tolf = float(F(tol))
    out: dict[str, Any] = {"verdict": None, "not_applicable_reason": None, "span": n, "counts": None,
                           "failures": None, "first_failures": None, "max_error": None, "unevaluable_at": None,
                           "origin_basis": RM.origin_basis(world, acc, claim)}
    part = RM.runner_part(world, acc, claim)
    why = RM.applies(world, acc)
    if why is not None:
        out.update(verdict="not applicable", not_applicable_reason=why)
        return {"result": out, "runner_part": part}
    grain = Grain6(world, acc["replicator"], share_reading)
    tree = ast.parse(acc["quantities"][claim["q"]], mode="eval")
    xs, stop = world.trajectory()
    checks = failures = 0
    first = None
    maxe = None
    unev = None
    for t in range(world.run - n + 1):
        if t + n >= len(xs):
            unev = dict(stop, t=t)
            break
        try:
            y = RM.predict(grain, tree, xs[t], n)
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


def trajectory(world_content: dict) -> list[list[float]]:
    xs, _ = World6(world_content).trajectory()
    return xs
