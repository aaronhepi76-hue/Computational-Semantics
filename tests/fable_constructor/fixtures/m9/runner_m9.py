"""M9 runner: the exact law of a sexed world, its yearly series in binary64, and records drawn from it
(semantics/spec/06_constructor_bridge/13_m9_world_lines_specification.md, sections 2.4, 3.2 to 3.5).

Callable read-only functions (section 15 names them): `young_distribution(p, m, f)` the young's exact distribution
over states for a mother in state m and a father in state f; `series(p)` the binary64 yearly series; `draw(p,
design, seed)` one record (or a refusal); `render(record, kinds, creature)` the generator's text layout.
Everything takes the parsed content of a sexed world (lang_m9) and reads nothing else.

Fixture code. Writer: the M9 build agent (LLM-assisted), 2026-12-18.
"""
from __future__ import annotations

import os
import random
import sys
from bisect import bisect_right
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import lang_m9 as L5  # noqa: E402

RUNNER_VERSION = "runner_m9 1"


class NotRun(Exception):
    def __init__(self, code: str, reason: str):
        super().__init__(reason)
        self.code = code


# ------------------------------------------------------------------------------------------------ the law (2.4)

def _counts(genotype: str, units: list[str]) -> tuple[int, ...]:
    return tuple(genotype.count(u) for u in units)


def _draw_units(counts: tuple[int, ...], k: int, w: tuple[Fraction, ...]) -> dict[tuple[int, ...], Fraction]:
    """k units drawn one at a time without replacement from a parent holding `counts` of each unit kind; at each draw
    a kind u left c_u times is drawn with chance c_u*w_u / sum_v c_v*w_v (mech.py's draw_dist, generalised). Returns
    the distribution of the drawn counts, exactly."""
    out: dict[tuple[int, ...], Fraction] = {}

    def rec(left: list[int], drawn: list[int], todo: int, pr: Fraction) -> None:
        if todo == 0:
            t = tuple(drawn)
            out[t] = out.get(t, Fraction(0)) + pr
            return
        tot = sum((c * wu for c, wu in zip(left, w)), Fraction(0))
        for i, c in enumerate(left):
            if c:
                left[i] -= 1
                drawn[i] += 1
                rec(left, drawn, todo - 1, pr * c * w[i] / tot)
                left[i] += 1
                drawn[i] -= 1

    rec(list(counts), [0] * len(counts), k, Fraction(1))
    return out


class Law:
    """The exact law of one sexed world: states, kinds, survival, x_1, and Y(m, f) on demand."""

    def __init__(self, p: dict):
        if p.get("sexes") is None:
            raise NotRun("not_sexed", "the world is not a sexed world")
        self.p = p
        self.units = p["units"]
        self.n = p["per_organism"]
        self.a, self.b = p["transmit"]["mother"], p["transmit"]["father"]
        self.wm = tuple(p["weight"]["mother"].get(u, Fraction(1)) for u in self.units)
        self.wf = tuple(p["weight"]["father"].get(u, Fraction(1)) for u in self.units)
        self.states = list(p["states"])
        self.egg = p["egg"]
        self.kind_of = {s: kd for kd, sts in p["shows"] for s in sts}
        self.kinds = list(p["kinds"])
        self.surv = {s: Fraction(p["survive"][s]) for s in self.states}
        self.x1 = L5.start_shares(p)
        self.egg_form = None
        if p["egg_pass"]:
            k0 = next(iter(p["egg_pass"]))
            self.egg_form = "egg" if k0 in (self.egg or {}).get("states", []) else "whole"
        self._Y: dict[tuple[str, str], dict[str, Fraction]] = {}

    def genotype(self, s: str) -> str:
        return s.split("/")[0]

    def egg_state(self, s: str) -> str | None:
        return s.split("/")[1] if "/" in s else None

    def egg_shares(self, mother: str) -> dict[str, Fraction]:
        """Section 2.4, item 4: the egg-pass shares of the mother's key; a mother no key names passes her own state."""
        key = self.egg_state(mother) if self.egg_form == "egg" else mother
        if key in self.p["egg_pass"]:
            return {e: Fraction(self.p["egg_pass"][key].get(e, 0)) for e in self.egg["states"]}
        return {e: Fraction(1 if e == self.egg_state(mother) else 0) for e in self.egg["states"]}

    def Y(self, m: str, f: str) -> dict[str, Fraction]:
        if (m, f) in self._Y:
            return self._Y[(m, f)]
        dm = _draw_units(_counts(self.genotype(m), self.units), self.a, self.wm)
        df = _draw_units(_counts(self.genotype(f), self.units), self.b, self.wf)
        geno: dict[str, Fraction] = {}
        for cm, pm in dm.items():
            for cf, pf in df.items():
                g = "".join(u * (x + y) for u, x, y in zip(self.units, cm, cf))
                geno[g] = geno.get(g, Fraction(0)) + pm * pf
        out = {s: Fraction(0) for s in self.states}
        if self.egg:
            eg = self.egg_shares(m)
            for g, pg in geno.items():
                for e, pe in eg.items():
                    out[f"{g}/{e}"] += pg * pe
        else:
            for g, pg in geno.items():
                out[g] += pg
        self._Y[(m, f)] = out
        return out

    def adults(self, x: dict[str, Fraction]) -> dict[str, Fraction]:
        w = {s: x[s] * self.surv[s] for s in self.states}
        tot = sum(w.values(), Fraction(0))
        return {s: v / tot for s, v in w.items()}

    def step_exact(self, x: dict[str, Fraction]) -> dict[str, Fraction]:
        A = self.adults(x)
        out = {s: Fraction(0) for s in self.states}
        for m in self.states:
            if not A[m]:
                continue
            for f in self.states:
                if not A[f]:
                    continue
                y = self.Y(m, f)
                pr = A[m] * A[f]
                for s in self.states:
                    out[s] += pr * y[s]
        return out

    def kind_shares_exact(self, x: dict[str, Fraction]) -> dict[str, Fraction]:
        out = {k: Fraction(0) for k in self.kinds}
        for s in self.states:
            out[self.kind_of[s]] += x[s]
        return out


def law_of(p: dict) -> Law:
    return Law(p)


def young_distribution(p: dict, m: str, f: str) -> dict[str, Fraction]:
    """The young's exact distribution over states for a mother in state m and a father in state f."""
    return dict(Law(p).Y(m, f))


# ------------------------------------------------------------------------------------------------ the series in binary64

def series(p: dict, law: Law | None = None) -> dict:
    """Section 2.4, Arithmetic: x_1 to x_n in binary64, every world value and every entry of Y converted once by
    correct rounding, each year in the stated order, every sum an explicit loop from 0.0 (the builtin `sum` is used
    nowhere). Returns {states: [x_t as lists in state order], kinds: [{kind: share}], extinct_after}."""
    L = law or Law(p)
    S = L.states
    idx = range(len(S))
    surv = [float(L.surv[s]) for s in S]
    Yf = {}
    x = [float(L.x1[s]) for s in S]
    xs = [x]
    extinct_after = None
    for t in range(1, p["years"]):
        adult = [x[i] * surv[i] for i in idx]
        tot = 0.0
        for v in adult:
            tot = tot + v
        if tot == 0.0:
            extinct_after = t
            break
        adult = [v / tot for v in adult]
        out = [0.0] * len(S)
        for i in idx:
            if adult[i] == 0:
                continue
            for j in idx:
                if adult[j] == 0:
                    continue
                if (i, j) not in Yf:
                    y = L.Y(S[i], S[j])
                    Yf[(i, j)] = [float(y[s]) for s in S]
                yv = Yf[(i, j)]
                pr = adult[i] * adult[j]
                for k in idx:
                    out[k] += pr * yv[k]
        x = out
        xs.append(x)
    kinds = []
    for xt in xs:
        ks = {}
        for kd in L.kinds:
            acc = 0.0
            for i in idx:
                if L.kind_of[S[i]] == kd:
                    acc = acc + xt[i]
            ks[kd] = acc
        kinds.append(ks)
    return {"states": xs, "kinds": kinds, "extinct_after": extinct_after}


# ------------------------------------------------------------------------------------------------ draws (3.2)

class _Cat:
    """A categorical draw over items with exact weights: first i with U*W < w_1 + ... + w_i (exact)."""

    def __init__(self, items: list, weights: list[Fraction]):
        self.items = items
        cum, acc = [], Fraction(0)
        for w in weights:
            acc += w
            cum.append(acc)
        self.cum, self.W = cum, acc

    def pick(self, U: Fraction):
        return self.items[bisect_right(self.cum, U * self.W)]


def _year_weights(L: Law, ser: dict, t: int) -> dict[str, Fraction]:
    """x_t: exact for year 1; for a later year, the exact values of the binary64 shares."""
    if t == 1:
        return dict(L.x1)
    if t > len(ser["states"]):
        return {s: Fraction(0) for s in L.states}
    return {s: Fraction(v) for s, v in zip(L.states, ser["states"][t - 1])}


def draw(p: dict, design: dict, seed: int, law: Law | None = None, ser: dict | None = None) -> dict:
    """One record drawn from the world at an integer seed (3.2): {record: {...}} or {refused: code}."""
    L = law or Law(p)
    ser = ser or series(p, L)
    rng = random.Random(seed)

    def U() -> Fraction:
        return Fraction(rng.random())

    br, sv, yr = design["broods"], design["survival"], design["years"]
    kinds = L.kinds
    xp = _year_weights(L, ser, br["parents_year"])
    adult_cat = {}
    for kd in kinds:
        sts = [s for s in L.states if L.kind_of[s] == kd]
        ws = [xp[s] * L.surv[s] for s in sts]
        if sum(ws, Fraction(0)) == 0:
            return {"refused": "no_parent", "kind": kd}
        adult_cat[kd] = _Cat(sts, ws)
    young_cat: dict = {}
    broods = []
    for km in kinds:
        for kf in kinds:
            for _ in range(br["per_cross"]):
                m = adult_cat[km].pick(U())
                f = adult_cat[kf].pick(U())
                if (m, f) not in young_cat:
                    y = L.Y(m, f)
                    young_cat[(m, f)] = _Cat(L.states, [y[s] for s in L.states])
                c = young_cat[(m, f)]
                counts = {k: 0 for k in kinds}
                for _ in range(br["young"]):
                    counts[L.kind_of[c.pick(U())]] += 1
                broods.append([km, kf, counts])
    xh = _year_weights(L, ser, sv["year"])
    survival = {}
    for kd in kinds:
        sts = [s for s in L.states if L.kind_of[s] == kd]
        ws = [xh[s] for s in sts]
        if sum(ws, Fraction(0)) == 0:
            return {"refused": "no_hatchling", "kind": kd}
        cat = _Cat(sts, ws)
        alive = 0
        for _ in range(sv["marked"]):
            s = cat.pick(U())
            if U() < L.surv[s]:
                alive += 1
        survival[kd] = alive
    if yr["form"] == "expected":
        years = [dict(ks) for ks in ser["kinds"]]
    elif yr["form"] == "census":
        years = []
        for xt in ser["states"]:
            cat = _Cat(L.states, [Fraction(v) for v in xt])
            cnt = {k: 0 for k in kinds}
            for _ in range(yr["counted"]):
                cnt[L.kind_of[cat.pick(U())]] += 1
            years.append(cnt)
    else:
        raise NotRun("design_not_run", f"a years form `{yr['form']}` is not drawn")
    return {"record": {"broods": broods, "survival": survival, "years": years, "extinct_after": ser["extinct_after"]}}


# ------------------------------------------------------------------------------------------------ rendering (3.5)

def render(record: dict, kinds: list[str], creature: tuple[str, str], design: dict | None = None) -> str:
    """The generator's layout (gen.py write_records), whose words hold only for the filed design, three kinds and
    seventeen years; any other record is refused (`render_not_fit`)."""
    br = record["broods"]
    fit = (len(kinds) == 3 and len(record["years"]) == 17 and len(br) == 72
           and all(sum(c.values()) == 10 for _km, _kf, c in br)
           and (design is None or (design["broods"] == {"per_cross": 8, "young": 10, "parents_year": 1}
                                   and design["survival"] == {"marked": 1000, "year": 1}
                                   and design["years"].get("form") == "expected")))
    if not fit:
        raise NotRun("render_not_fit", "the generator's layout holds only for its own design, three kinds and 17 years")
    lines = []
    lines.append(f"RECORDS KEPT ON {creature[0].upper()}")
    lines.append("")
    lines.append(f"Every {creature[1]} is one of three kinds, told apart by eye: " + ", ".join(kinds) + ".")
    lines.append("Each young has one mother and one father. Young are counted at hatching.")
    lines.append("")
    lines.append("1. Broods. For each brood: the mother's kind, the father's kind, and how many of the ten")
    lines.append("   young in the brood were of each kind. Parents were taken from the wild population")
    lines.append("   in the first year of records.")
    lines.append("")
    lines.append("   mother   father   | " + "  ".join(f"{k:>7}" for k in kinds))
    for km, kf, counts in br:
        lines.append(f"   {km:<8} {kf:<8} | " + "  ".join(f"{counts[k]:>7}" for k in kinds))
    lines.append("")
    lines.append("2. Survival. In the first year, 1000 newly hatched young of each kind were marked and")
    lines.append("   followed; the number that lived to breed:")
    for k in kinds:
        lines.append(f"   {k:<8} {record['survival'][k]} of 1000")
    lines.append("")
    lines.append("3. The wild population, counted at hatching each year for 17 years (one generation a")
    lines.append("   year): the proportion of young of each kind.")
    lines.append("   year  | " + "  ".join(f"{k:>7}" for k in kinds))
    for y, v in enumerate(record["years"]):
        lines.append(f"   {y + 1:>4}  | " + "  ".join(f"{v.get(k, 0):>7.3f}" for k in kinds))
    return "\n".join(lines) + "\n"
