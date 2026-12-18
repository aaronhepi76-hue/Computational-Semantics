"""M10 step 12: a second computation of every cell and every kept list, from the filed statements.

Written from sections 4.2, 7, 8, 10, 22.2 and 22.7 of
semantics/spec/06_constructor_bridge/14_m10_measured_run_specification.md, by the second agent of the measured run.
It reads the phase-A record (statements, fill payloads' `from_words`, refit draws for comparison), the fixtures'
record sets (draws/*.json) and records/kinds.json. It calls `fable_constructor.retention.runner_relation`, M9's
parser (lang_m9) and M9's `runner_m9.Law` / `runner_m9.series` for a world's exact law and binary64 series, and
nothing else of the build: the claim (section 7), the fill and refill (section 8), the refit draws (4.2, 22.2),
the K3 law (10.2, 22.2, 22.7) and the tables (10.1) are this file's own.

Run from the repository root:  PYTHONPATH=src .venv/bin/python tests/fable_constructor/fixtures/m10/rerun/rerun_m10.py
Writes report.json beside this file; with `--diagnostics <path>`, also the fills, the refit comparison and each
cell's statistics outside, as JSON at <path>.

Fixture code. Writer: the M10 step-12 second agent (LLM-assisted), 2026-12-18.
"""
from __future__ import annotations

import json
import os
import random
import sys
from bisect import bisect_right
from decimal import Decimal, Context, ROUND_HALF_EVEN, localcontext
from fractions import Fraction
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
M10 = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(M10, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(M10, "..", "m9"))
sys.path.insert(0, os.path.join(ROOT, "src"))
import lang_m9 as L5  # noqa: E402
import runner_m9 as RM9  # noqa: E402
from fable_constructor.retention import runner_relation  # noqa: E402

LOG = os.path.join(M10, "record", "phase_a.log")
DRAWS = os.path.join(M10, "draws")
KINDS = json.load(open(os.path.join(M10, "records", "kinds.json")))["kinds"]

ALPHA = Fraction(1, 10000)
Z = 4
REFIT_SEEDS = list(range(500001, 500021))          # 22.2: M = 20
REFIT_DESIGN = {"survival": {"marked": 1000, "year": 1}, "years": {"counted": 1000, "form": "census", "which": [1]}}
SETS = ["R1", "R2_1.1", "R2_1.2", "R2_2.1", "R2_2.2", "R2_3.1", "R2_3.2", "R2_4.1", "R2_4.2", "T1", "T2", "T3"]
CTX = Context(prec=60, rounding=ROUND_HALF_EVEN)
A2 = Decimal(1) / Decimal(20000)                    # alpha / 2, exact in decimal


# ============================================================================================== reading the record

def load_record():
    events, stmts, accounts, refit_draws = {}, {}, [], {}
    for line in open(LOG):
        d = json.loads(line)
        events[d["digest"]] = d
        if d["kind"] == "statement":
            p = d["payload"]
            if p["block_kind"] == "account":
                accounts.append(p["id"])
            else:
                stmts[p["id"]] = d
        elif d["kind"] == "draw" and d["payload"].get("runner_part") == "refit":
            p = d["payload"]
            refit_draws.setdefault(p["args"]["source"], {})[p["seed"]] = p["record"]
    return events, stmts, accounts, refit_draws


def parse_world(text: str) -> dict:
    bs = L5.parse(text)
    assert len(bs) == 1, "a statement is one block"
    return bs[0].parsed


def line_keys(text: str) -> dict[int, tuple[str, str]]:
    """Line number (1 = the `world` line) -> (survive|start, state) for the world's survive and start lines."""
    out = {}
    for i, ln in enumerate(text.split("\n"), 1):
        w = ln.split("#")[0].split()
        if len(w) >= 2 and w[0] in ("survive", "start"):
            out[i] = (w[0], w[1])
    return out


def quoted_keys(text: str) -> set:
    out = set()
    for i, ln in enumerate(text.split("\n"), 1):
        w = ln.split("#")[0].split()
        if len(w) >= 2 and w[0] in ("survive", "start") and "#" in ln:
            out.add((w[0], w[1]))
    return out


# ============================================================================================== the fill (section 8)

def states_of_kind(p: dict) -> list[tuple[str, list[str]]]:
    return [(k, list(sts)) for k, sts in p["shows"]]


def fill(W: dict, from_words: set, R: dict, design: dict) -> tuple[dict, dict]:
    """Section 8. W: the reader world's parsed content; from_words: the set of (survive|start, state) whose lines come
    from words; R: a record with `survival` and `years`/`which`; design: its design (marked, counted).
    Returns (the filled world's parsed content, {filled, not_kept, not_met})."""
    p = {**W, "survive": dict(W["survive"]), "start": dict(W["start"])}
    x1W = L5.start_shares(W)
    info = {"filled": [], "not_kept": [], "not_met": []}
    marked = design["survival"]["marked"]
    counted = design["years"]["counted"]
    which = R.get("which") or list(range(1, len(R["years"]) + 1))
    y1 = R["years"][which.index(1)]

    # ---- survival
    for kind, sts in states_of_kind(W):
        O = [s for s in sts if ("survive", s) not in from_words]
        if not O:
            continue
        F = [s for s in sts if s not in O]
        q = Fraction(R["survival"][kind], marked)
        w = {s: x1W[s] for s in sts}
        if all(v == 0 for v in w.values()):
            w = {s: Fraction(1) for s in sts}
        totw = sum((w[s] for s in sts), Fraction(0))
        fsum = sum((w[s] * W["survive"][s] for s in F), Fraction(0))
        target = q * totw - fsum                        # what the others must give: sum_O w_s * s'_s
        ow = sum((w[s] for s in O), Fraction(0))
        base = sum((w[s] * W["survive"][s] for s in O), Fraction(0))
        new = {}
        if ow == 0:
            # the others carry no weight: they cannot move the kind's survival; they are given q (equal chances)
            new = {s: q for s in O}
            if fsum != q * totw:
                info["not_met"].append({"kind": kind, "line": "survive"})
        elif target < 0:
            new = {s: Fraction(0) for s in O}
            info["not_met"].append({"kind": kind, "line": "survive"})
        elif target > ow:
            new = {s: Fraction(1) for s in O}
            info["not_met"].append({"kind": kind, "line": "survive"})
        elif base == 0:
            new = {s: target / ow for s in O}           # W gives the others chance 0: equal chances meet q
        else:
            c = target / base
            new = {s: c * W["survive"][s] for s in O}
            if any(v > 1 for v in new.values()):
                new = {s: min(v, Fraction(1)) for s, v in new.items()}
                info["not_kept"].append(kind)
        for s in O:
            p["survive"][s] = new[s]
            info["filled"].append(f"survive {s} {new[s]}")

    # ---- start
    states = W["states"]
    Fst = [s for s in states if ("start", s) in from_words and s in W["start"]]
    new = {s: W["start"][s] for s in Fst}
    nonw: list[str] = []
    for kind, sts in states_of_kind(W):
        t = Fraction(y1[kind], counted)
        F = [s for s in sts if s in Fst]
        O = [s for s in sts if s not in Fst]
        fsh = sum((new[s] for s in F), Fraction(0))
        if fsh > t:
            info["not_met"].append({"kind": kind, "line": "start"})
        if O:
            amount = max(t - fsh, Fraction(0))
            base = sum((x1W[s] for s in O), Fraction(0))
            for s in O:
                new[s] = amount * x1W[s] / base if base > 0 else amount / len(O)
            nonw += O
    tot_nonw = sum((new[s] for s in nonw), Fraction(0))
    target = 1 - sum((new[s] for s in Fst), Fraction(0))
    if nonw:
        if tot_nonw > 0:
            f = target / tot_nonw
            for s in nonw:
                new[s] = new[s] * f
        else:
            info["unscalable_start"] = True              # no share to scale: left as computed (all 0)
    for s in states:
        p["start"][s] = new[s]
        if s in nonw:
            info["filled"].append(f"start {s} {new[s]}")
    return p, info


def with_transmission_of(op_world: dict, src_world: dict, target: dict) -> dict:
    """An operator output of a fill, applied to another fill of the same source: the operators M10 filed change only
    `transmit` and `weight` lines (checked here), so applying the operator to a refilled world is the refilled world
    with the operator output's transmit and weight."""
    for k in op_world:
        if k in ("transmit", "weight"):
            continue
        assert op_world[k] == src_world[k], f"operator changed {k}"
    return {**target, "transmit": dict(op_world["transmit"]),
            "weight": {s: dict(v) for s, v in op_world["weight"].items()}}


# ============================================================================================== draws (4.2, refit design)

class Cat:
    def __init__(self, items, weights):
        self.items, self.cum, acc = items, [], Fraction(0)
        for w in weights:
            acc += w
            self.cum.append(acc)
        self.W = acc

    def pick(self, u):
        return self.items[bisect_right(self.cum, u * self.W)]


def draw_refit(p: dict, seed: int) -> dict:
    """The refit design (survival in year 1, the year-1 census) drawn as M9's section 3.2 orders it: survival by kind
    in the world's kind order with exact year-1 shares, then the census of each listed year from the binary64
    series converted exactly."""
    law = RM9.Law(p)
    ser = RM9.series(p, law)
    rng = random.Random(seed)

    def U():
        return Fraction(rng.random())
    sv, yr = REFIT_DESIGN["survival"], REFIT_DESIGN["years"]
    x1 = dict(law.x1)
    survival = {}
    for kd in law.kinds:
        sts = [s for s in law.states if law.kind_of[s] == kd]
        ws = [x1[s] for s in sts]
        if sum(ws, Fraction(0)) == 0:
            return {"refused": "no_hatchling"}
        cat = Cat(sts, ws)
        alive = 0
        for _ in range(sv["marked"]):
            s = cat.pick(U())
            if U() < law.surv[s]:
                alive += 1
        survival[kd] = alive
    years = []
    for t in yr["which"]:
        if t > len(ser["states"]):
            return {"refused": "series_ended"}
        cat = Cat(law.states, [Fraction(v) for v in ser["states"][t - 1]])
        cnt = {k: 0 for k in law.kinds}
        for _ in range(yr["counted"]):
            cnt[law.kind_of[cat.pick(U())]] += 1
        years.append(cnt)
    return {"survival": survival, "which": list(yr["which"]), "years": years, "extinct_after": ser["extinct_after"]}


# ============================================================================================== the claim (section 7)

def D(x: Fraction) -> Decimal:
    with localcontext(CTX):
        return Decimal(x.numerator) / Decimal(x.denominator)


_BIN: dict = {}


def binom(n: int, p: Fraction) -> tuple[list[Decimal], list[bool]]:
    """Bin(n, p): pmf in decimal at 60 digits (by the ratio recurrence from the mode outwards) and exact support."""
    key = (n, p)
    if key in _BIN:
        return _BIN[key]
    if p == 0 or p == 1:
        j0 = 0 if p == 0 else n
        pmf = [Decimal(0)] * (n + 1)
        pmf[j0] = Decimal(1)
        sup = [j == j0 for j in range(n + 1)]
    else:
        with localcontext(CTX):
            P, Q = D(p), D(1 - p)
            mode = min(n, int((n + 1) * p))
            pmf = [Decimal(0)] * (n + 1)
            pmf[mode] = Decimal(comb(n, mode)) * P ** mode * Q ** (n - mode)
            r = P / Q
            for j in range(mode, n):
                pmf[j + 1] = pmf[j] * (n - j) / (j + 1) * r
            for j in range(mode, 0, -1):
                pmf[j - 1] = pmf[j] * j / (n - j + 1) / r
        sup = [True] * (n + 1)
    _BIN[key] = (pmf, sup)
    return pmf, sup


def convolve(a, sa, b, sb):
    with localcontext(CTX):
        out = [Decimal(0)] * (len(a) + len(b) - 1)
        so = [False] * len(out)
        for i, x in enumerate(a):
            if not sa[i]:
                continue
            for j, y in enumerate(b):
                if sb[j]:
                    out[i + j] += x * y
                    so[i + j] = True
    return out, so


def exact_outcome(pmf, sup, o: int) -> tuple[str, dict]:
    if o < 0 or o >= len(pmf) or not sup[o]:
        return "fails", {"decisive": True}
    with localcontext(CTX):
        lo = Decimal(0)
        for j in range(0, o + 1):
            lo += pmf[j]
        hi = Decimal(0)
        for j in range(len(pmf) - 1, o - 1, -1):
            hi += pmf[j]
    ok = lo > A2 and hi > A2
    return ("holds" if ok else "fails"), {"lower": f"{lo:.6e}", "upper": f"{hi:.6e}"}


def normal_outcome(mu: Fraction, v: Fraction, o: int) -> tuple[str, dict]:
    ok = (o - mu) ** 2 <= Z * Z * max(v, Fraction(1))
    return ("holds" if ok else "fails"), {"mu": float(mu), "v": float(v)}


class World:
    """A world's law for the claim: exact Y, binary64 series converted exactly (7.3)."""

    def __init__(self, p: dict):
        self.p = p
        self.law = RM9.Law(p)
        self.ser = RM9.series(p, self.law)
        self.kinds = self.law.kinds

    def x(self, t: int) -> dict[str, Fraction] | None:
        if t > len(self.ser["states"]):
            return None
        return {s: Fraction(v) for s, v in zip(self.law.states, self.ser["states"][t - 1])}

    def xf(self, t: int) -> list[float] | None:
        if t > len(self.ser["states"]):
            return None
        return self.ser["states"][t - 1]

    def sts(self, k):
        return [s for s in self.law.states if self.law.kind_of[s] == k]

    def adults_in(self, t: int, k: str) -> dict[str, Fraction] | None:
        x = self.x(t)
        if x is None:
            return None
        w = {s: x[s] * self.law.surv[s] for s in self.sts(k)}
        tot = sum(w.values(), Fraction(0))
        if tot == 0:
            return None
        return {s: v / tot for s, v in w.items()}

    def pk(self, m, f, k) -> Fraction:
        y = self.law.Y(m, f)
        return sum((y[s] for s in self.sts(k)), Fraction(0))


def statistics(design: dict, record: dict) -> list[tuple]:
    """7.2: the statistics a record set gives, as (family, key, observed, info). Kinds in the record's kind order."""
    out = []
    if "broods" in record:
        crosses: dict = {}
        for km, kf, counts in record["broods"]:
            c = crosses.setdefault((km, kf), {"n": 0, "obs": {k: 0 for k in KINDS}})
            c["n"] += 1
            for k in KINDS:
                c["obs"][k] += counts.get(k, 0)
        for (km, kf), c in crosses.items():
            for k in KINDS:
                out.append(("B", (km, kf, k), c["obs"][k], {"n": c["n"], "young": design["broods"]["young"],
                                                            "year": design["broods"]["parents_year"]}))
    if "survival" in record:
        for k in KINDS:
            out.append(("S", (k,), record["survival"][k], {"marked": design["survival"]["marked"],
                                                          "year": design["survival"]["year"]}))
    if "years" in record:
        which = record.get("which") or design["years"].get("which") or list(range(1, len(record["years"]) + 1))
        for t, cnt in zip(which, record["years"]):
            for k in KINDS:
                out.append(("Y", (t, k), cnt[k], {"counted": design["years"]["counted"]}))
    return out


def needed_years(design: dict, record: dict) -> int:
    t = 1
    if "broods" in design:
        t = max(t, design["broods"]["parents_year"])
    if "survival" in design:
        t = max(t, design["survival"]["year"])
    if "years" in record:
        which = record.get("which") or design["years"].get("which") or list(range(1, len(record["years"]) + 1))
        t = max(t, max(which))
    return t


def not_applicable(p: dict, design: dict, record: dict) -> str | None:
    if p.get("sexes") is None:
        return "not_sexed"
    if set(p.get("kinds") or []) != set(KINDS):
        return "kinds_differ"
    if p.get("years", 0) < needed_years(design, record):
        return "years_short"
    return None


def cannot_give(W: World, design: dict, record: dict) -> str | None:
    """7.4: the record cannot come from W at all."""
    if "broods" in record:
        t = design["broods"]["parents_year"]
        for km, kf, _ in record["broods"]:
            if W.adults_in(t, km) is None or W.adults_in(t, kf) is None:
                return f"no adult of a parent's kind in year {t} ({km} x {kf})"
    if "survival" in record:
        t = design["survival"]["year"]
        x = W.x(t)
        for k in KINDS:
            if design["survival"]["marked"] > 0 and (x is None or sum((x[s] for s in W.sts(k)), Fraction(0)) == 0):
                return f"marked young of {k}, which W does not hatch in year {t}"
    if "years" in record:
        which = record.get("which") or design["years"].get("which") or list(range(1, len(record["years"]) + 1))
        if max(which) > len(W.ser["states"]):
            return "a counted year after W's series ends"
    return None


def exact_law(W: World, fam, key, info):
    if fam == "B":
        km, kf, k = key
        Am, Af = W.adults_in(info["year"], km), W.adults_in(info["year"], kf)
        young = info["young"]
        with localcontext(CTX):
            brood = [Decimal(0)] * (young + 1)
            bsup = [False] * (young + 1)
            for m, am in Am.items():
                if am == 0:
                    continue
                for f, af in Af.items():
                    if af == 0:
                        continue
                    pmf, sup = binom(young, W.pk(m, f, k))
                    w = D(am * af)
                    for j in range(young + 1):
                        if sup[j]:
                            brood[j] += w * pmf[j]
                            bsup[j] = True
        pmf, sup = [Decimal(1)], [True]
        for _ in range(info["n"]):
            pmf, sup = convolve(pmf, sup, brood, bsup)
        return pmf, sup
    if fam == "S":
        (k,) = key
        x = W.x(info["year"])
        num = sum((x[s] * W.law.surv[s] for s in W.sts(k)), Fraction(0))
        den = sum((x[s] for s in W.sts(k)), Fraction(0))
        return binom(info["marked"], num / den)
    if fam == "Y":
        t, k = key
        x = W.x(t)
        X = sum(x.values(), Fraction(0))
        return binom(info["counted"], sum((x[s] for s in W.sts(k)), Fraction(0)) / X)
    raise ValueError(fam)


def moments_b64(W: World, fam, key, info):
    """A statistic's mean and variance under W, computed in binary64 (22.2), or None where W does not give it."""
    if fam == "B":
        km, kf, k = key
        xt = W.xf(info["year"])
        if xt is None:
            return None
        S = W.law.states
        surv = {s: float(W.law.surv[s]) for s in S}

        def adults(kk):
            w = {s: xt[i] * surv[s] for i, s in enumerate(S) if W.law.kind_of[s] == kk}
            tot = 0.0
            for v in w.values():
                tot = tot + v
            if tot == 0.0:
                return None
            return {s: v / tot for s, v in w.items()}
        Am, Af = adults(km), adults(kf)
        if Am is None or Af is None:
            return None
        n, y = info["n"], info["young"]
        m1 = m2 = 0.0
        for m, am in Am.items():
            for f, af in Af.items():
                pk = float(W.pk(m, f, k))
                w = am * af
                m1 += w * y * pk
                m2 += w * (y * pk * (1 - pk) + y * y * pk * pk)
        return n * m1, n * (m2 - m1 * m1)
    if fam == "S":
        (k,) = key
        xt = W.xf(info["year"])
        if xt is None:
            return None
        num = den = 0.0
        for i, s in enumerate(W.law.states):
            if W.law.kind_of[s] == k:
                num += xt[i] * float(W.law.surv[s])
                den += xt[i]
        if den == 0.0:
            return None
        sb = num / den
        return info["marked"] * sb, info["marked"] * sb * (1 - sb)
    if fam == "Y":
        t, k = key
        xt = W.xf(t)
        if xt is None:
            return None
        X = yk = 0.0
        for i, s in enumerate(W.law.states):
            X += xt[i]
            if W.law.kind_of[s] == k:
                yk += xt[i]
        y = yk / X
        return info["counted"] * y, info["counted"] * y * (1 - y)
    raise ValueError(fam)


FAMILIES = {"K1": ("B", "S", "Y"), "K2": ("B", "S"), "K3": ("B", "S", "Y")}


def run_cell(p: dict, design: dict, record: dict, criterion: str, refilled: list[dict] | None = None) -> dict:
    na = not_applicable(p, design, record)
    if na:
        return {"verdict": "not applicable", "reason": na}
    W = World(p)
    bad = cannot_give(W, design, record)
    if bad:
        return {"verdict": "fails", "reason": "decisive: " + bad}
    stats = [s for s in statistics(design, record) if s[0] in FAMILIES[criterion]]
    outs = []
    if criterion == "K3":
        RW = [World(q) for q in refilled]
    for fam, key, o, info in stats:
        if criterion in ("K1", "K2"):
            pmf, sup = exact_law(W, fam, key, info)
            v, det = exact_outcome(pmf, sup, o)
        else:
            mr = [moments_b64(w, fam, key, info) for w in RW]
            if any(m is None for m in mr):
                own = moments_b64(W, fam, key, info)
                mu, var = Fraction(own[0]), Fraction(own[1])
                det_fb = True
            else:
                mus = [Fraction(m[0]) for m in mr]
                vs = [Fraction(m[1]) for m in mr]
                M = len(mr)
                mu = sum(mus, Fraction(0)) / M
                var = sum(vs, Fraction(0)) / M + sum(((m - mu) ** 2 for m in mus), Fraction(0)) / M
                det_fb = False
            v, det = normal_outcome(mu, var, o)
            det["fallback"] = det_fb
        outs.append({"family": fam, "key": list(key), "observed": o, "outcome": v, **det})
    verdict = "holds" if all(x["outcome"] == "holds" for x in outs) else "fails"
    failed = [x for x in outs if x["outcome"] != "holds"]
    return {"verdict": verdict, "n_stats": len(outs), "failed": failed}


# ============================================================================================== the run

def main():
    events, stmts, accounts, refit_filed = load_record()
    sets = {}
    for s in SETS:
        d = json.load(open(os.path.join(DRAWS, f"{s}.json")))
        assert d["set"] == s
        sets[s] = (d["design"], d["record"])
    R1d, R1r = sets["R1"]
    diag = {"fills": {}, "refits": {}, "cells": {}, "nofill_check": {}, "operator_check": {}}

    def writer(wid):
        return stmts[wid]["writer"]["name"], stmts[wid]["writer"]["as"]

    def is_reader(wid):
        return writer(wid)[0] == "m10_driver"

    def is_fill(wid):
        return writer(wid)[0] == "fill_m10"

    def op_source(wid):
        d = stmts[wid]
        if d["writer"]["as"] != "operator":
            return None
        return events[d["payload"]["operator"]["sources"][0]]["payload"]["id"]

    # --- my own fills, compared with the filed ones
    my_fill: dict[str, dict] = {}
    for wid, d in stmts.items():
        if not is_fill(wid):
            continue
        pl = d["payload"]
        src = pl["fills"]
        stext = stmts[src]["payload"]["text"]
        W = parse_world(stext)
        lk = line_keys(stext)
        fw = {lk[n] for n in pl["from_words"] if n in lk}
        mine, info = fill(W, fw, R1r, R1d)
        my_fill[wid] = mine
        filed = parse_world(pl["text"])
        same = (all(mine["survive"][s] == filed["survive"][s] for s in W["states"])
                and L5.start_shares(mine) == L5.start_shares(filed))
        diag["fills"][wid] = {"same_numbers_as_filed": same, "mine": info,
                              "filed": {"not_kept": pl["not_kept"], "not_met": pl["not_met"], "filled": pl["filled"]},
                              "my_survive": {s: str(v) for s, v in mine["survive"].items()},
                              "my_start": {s: str(v) for s, v in mine["start"].items()}}
    # reader worlds with no fill: every survive and start line (the last state's included) quoted?
    for wid in stmts:
        if is_reader(wid) and f"{wid}.fill.any" not in stmts:
            W = parse_world(stmts[wid]["payload"]["text"])
            q = quoted_keys(stmts[wid]["payload"]["text"])
            allq = all(("survive", s) in q for s in W["states"]) and all(("start", s) in q for s in W["states"])
            diag["nofill_check"][wid] = allq

    # --- the account worlds
    def world_of(wid) -> dict:
        if is_fill(wid):
            return my_fill[wid]
        src = op_source(wid)
        if src is not None and is_fill(src):
            opw = parse_world(stmts[wid]["payload"]["text"])
            srcw = parse_world(stmts[src]["payload"]["text"])
            diag["operator_check"][wid] = "transmit/weight only"
            return with_transmission_of(opw, srcw, my_fill[src])
        return parse_world(stmts[wid]["payload"]["text"])

    # --- refits (drawn by this file from its own fill; compared with the filed refit draws)
    refits: dict[str, list[dict]] = {}
    for wid in my_fill:
        src_ev = None
        for dg, e in events.items():
            if e["kind"] == "statement" and e["payload"].get("id") == wid:
                src_ev = dg
        recs = [draw_refit(my_fill[wid], s) for s in REFIT_SEEDS]
        filed = refit_filed.get(src_ev, {})
        same = all(filed.get(s) == {k: r[k] for k in ("extinct_after", "survival", "which", "years")}
                   for s, r in zip(REFIT_SEEDS, recs))
        diag["refits"][wid] = {"same_as_filed": same, "n_filed": len(filed)}
        refits[wid] = recs

    def refilled_worlds(wid) -> list[dict]:
        fid = wid if is_fill(wid) else op_source(wid)
        pl = stmts[fid]["payload"]
        stext = stmts[pl["fills"]]["payload"]["text"]
        W = parse_world(stext)
        lk = line_keys(stext)
        fw = {lk[n] for n in pl["from_words"] if n in lk}
        out = []
        for rec in refits[fid]:
            q, _ = fill(W, fw, rec, REFIT_DESIGN)
            if wid != fid:
                q = with_transmission_of(parse_world(stmts[wid]["payload"]["text"]),
                                         parse_world(stmts[fid]["payload"]["text"]), q)
            out.append(q)
        return out

    # --- the tables (10.1, 10.2): accounts in filing order
    acc_worlds = [a[2:] for a in accounts]
    tables = {}
    for wid in acc_worlds:
        src = op_source(wid)
        base = src if src is not None else wid
        if is_reader(base):
            tables.setdefault(("K1", "any"), []).append(wid)
        elif is_fill(base):
            rd = stmts[base]["payload"]["reading"]
            tables.setdefault(("K2", rd), []).append(wid)
            tables.setdefault(("K3", rd), []).append(wid)
        else:
            raise SystemExit(f"account {wid} of no table")

    cells, kept = {}, {}
    subsets_main = None
    for e in events.values():
        if e["kind"] == "input" and e["payload"]["role"] == "subsets" and "sets" in e["payload"]["value"]:
            subsets_main = e["payload"]["value"]["subsets"]["main"]
    for (crit, rd), worlds in tables.items():
        rcells = []
        for wid in worlds:
            p = world_of(wid)
            refl = refilled_worlds(wid) if crit == "K3" else None
            for s in SETS:
                design, record = sets[s]
                c = run_cell(p, design, record, crit, refl)
                key = f"main|{crit}|{rd}|{wid}|{s}"
                cells[key] = c["verdict"]
                diag["cells"][key] = c
                rcells.append({"account": f"A.{wid}", "world": s, "claim": f"drawn from {wid}",
                               "verdict": c["verdict"], "marks": None, "event": None})
            print(f"{crit} {rd} {wid}: " + " ".join(cells[f'main|{crit}|{rd}|{wid}|{s}'][0] for s in SETS), flush=True)
        rel = runner_relation(rcells, [f"A.{w}" for w in worlds], SETS, subsets_main)
        lists = set()
        for reading in ("i", "ii"):
            for order, o in rel["readings"][reading]["orders"].items():
                row = next(r for r in o["rows"] if r["S"] == ["T1", "T2", "T3"])
                lists.add(tuple(row["kept"]))
        assert len(lists) == 1, f"readings or orders differ for {crit} {rd}: {lists}"
        kept[f"main|{crit}|{rd}"] = [a[2:] for a in lists.pop()]

    with open(os.path.join(HERE, "report.json"), "w") as f:
        json.dump({"cells": cells, "kept": kept}, f, indent=1, sort_keys=False)
        f.write("\n")
    if "--diagnostics" in sys.argv:            # the fills, refit comparison and per-cell reasons, for the notes
        with open(sys.argv[sys.argv.index("--diagnostics") + 1], "w") as f:
            json.dump(diag, f, indent=1, default=str)
            f.write("\n")
    print(json.dumps({"cells": len(cells), "kept": {k: len(v) for k, v in kept.items()},
                      "fills_same": sum(v["same_numbers_as_filed"] for v in diag["fills"].values()),
                      "fills": len(diag["fills"]),
                      "refits_same": sum(v["same_as_filed"] for v in diag["refits"].values()),
                      "nofill_all_quoted": diag["nofill_check"]}, indent=1))


if __name__ == "__main__":
    main()
