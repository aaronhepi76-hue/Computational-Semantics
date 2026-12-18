"""The runner of M10's claim `drawn from W` (14 specification, section 7): each statistic's exact law under the account
world W for a record set's design, and the cell.

The laws depend on W and the design only, so `laws(p, design)` is computed once and `cell(laws, record)` reads a
record against it. B (broods, per cross and kind: the count of that kind over the cross's broods; the law the
convolution of the broods' mixture laws), S (survival, per kind: binomial), Y (census, per counted year and kind:
binomial with chance the kind's binary64 share divided by the year's binary64 total). The year weights are runner_m9's
(`_year_weights`: exact in year 1, the binary64 shares converted exactly after), so the laws are those of the draws.
V (brood spread) is reported, not tested.

Fixture code. Writer: the M10 build agent (LLM-assisted), 2026-12-18. It imports runner_m9 and fable_constructor.fit.
"""
from __future__ import annotations

import os
import statistics
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (HERE, os.path.join(HERE, "..", "m9")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import runner_m9 as R  # noqa: E402

from fable_constructor import fit  # noqa: E402

CLAIM_VERSION = "claim_m10 1"
ALPHA = Fraction(1, 10 ** 4)
Z, FLOOR = 4, Fraction(1)


class Laws:
    """The laws of every statistic a design gives, under one world, with the facts that make a cell not applicable
    or decisively failed whatever the record."""

    def __init__(self, p: dict, design: dict, exact: bool = True):
        self.p, self.design = p, design
        self.na = None
        if p.get("sexes") is None:
            self.na = "not_sexed"
            return
        L = R.Law(p)
        ser = R.series(p, L)
        self.L, self.ser = L, ser
        self.kinds = list(L.kinds)
        self.n_years = len(ser["states"])
        need = []
        if "broods" in design:
            need.append(design["broods"]["parents_year"])
        if "survival" in design:
            need.append(design["survival"]["year"])
        if "years" in design:
            need += list(design["years"].get("which") or [p["years"]])
        self.years_needed = max(need) if need else 0
        if p["years"] < self.years_needed:
            self.na = "years_short"
            return
        self.B: dict[tuple[str, str, str], fit.Tails | None] = {}   # None: the cross cannot be parented
        self.Bmoments: dict[tuple[str, str, str], tuple[Fraction, Fraction]] = {}
        self.S: dict[str, fit.Tails | None] = {}
        self.Smoments: dict[str, tuple[Fraction, Fraction]] = {}
        self.Y: dict[tuple[int, str], fit.Tails | None] = {}
        self.Ymoments: dict[tuple[int, str], tuple[Fraction, Fraction]] = {}
        self._exact = exact
        br = design.get("broods")
        if br is not None:
            self.brood_law = self._broods(L, ser, br)
        sv = design.get("survival")
        if sv is not None:
            self._survival(L, ser, sv)
        yr = design.get("years")
        if yr is not None:
            self._years(L, ser, yr)

    # -------------------------------------------------------------- B
    def _broods(self, L: R.Law, ser: dict, br: dict) -> None:
        t = br["parents_year"]
        xp = R._year_weights(L, ser, t) if t <= self.n_years else {s: Fraction(0) for s in L.states}
        adults = {}
        for kd in L.kinds:
            sts = [s for s in L.states if L.kind_of[s] == kd]
            ws = {s: xp[s] * L.surv[s] for s in sts}
            tot = sum(ws.values(), Fraction(0))
            adults[kd] = {s: w / tot for s, w in ws.items() if w} if tot else None
        crosses = br.get("crosses") or [[km, kf, br["per_cross"]] for km in L.kinds for kf in L.kinds]
        young = br["young"]
        for km, kf, nb in crosses:
            am, af = adults.get(km), adults.get(kf)
            for k in L.kinds:
                if am is None or af is None:
                    self.B[(km, kf, k)] = None
                    continue
                parts, mean, ex2 = [], Fraction(0), Fraction(0)
                for m, wm in am.items():
                    for f, wf in af.items():
                        y = L.Y(m, f)
                        pk = sum((y[s] for s in L.states if L.kind_of[s] == k), Fraction(0))
                        w = wm * wf
                        parts.append((w, pk))
                        mean += w * young * pk
                        ex2 += w * (young * pk * (1 - pk) + (young * pk) ** 2)
                var1 = ex2 - mean ** 2
                self.Bmoments[(km, kf, k)] = (nb * mean, nb * var1)
                if self._exact:
                    one = fit.mixture([(fit.dec(w), fit.binomial(young, pk)) for w, pk in parts])
                    self.B[(km, kf, k)] = fit.Tails(fit.power(one, nb))
                else:
                    self.B[(km, kf, k)] = "moments"

    # -------------------------------------------------------------- S
    def _survival(self, L: R.Law, ser: dict, sv: dict) -> None:
        t = sv["year"]
        xh = R._year_weights(L, ser, t) if t <= self.n_years else {s: Fraction(0) for s in L.states}
        for kd in L.kinds:
            sts = [s for s in L.states if L.kind_of[s] == kd]
            tot = sum((xh[s] for s in sts), Fraction(0))
            if not tot:
                self.S[kd] = None
                continue
            sbar = sum((xh[s] * L.surv[s] for s in sts), Fraction(0)) / tot
            n = sv["marked"]
            self.Smoments[kd] = (n * sbar, n * sbar * (1 - sbar))
            self.S[kd] = fit.Tails(fit.binomial(n, sbar)) if self._exact else "moments"

    # -------------------------------------------------------------- Y
    def _years(self, L: R.Law, ser: dict, yr: dict) -> None:
        which = yr.get("which") or list(range(1, self.p["years"] + 1))
        n = yr["counted"]
        for t in which:
            if t > self.n_years:
                for k in L.kinds:
                    self.Y[(t, k)] = None
                continue
            xt = [Fraction(v) for v in ser["states"][t - 1]]
            X = sum(xt, Fraction(0))
            for k in L.kinds:
                yk = sum((v for s, v in zip(L.states, xt) if L.kind_of[s] == k), Fraction(0)) / X
                self.Ymoments[(t, k)] = (n * yk, n * yk * (1 - yk))
                self.Y[(t, k)] = fit.Tails(fit.binomial(n, yk)) if self._exact else "moments"

    # -------------------------------------------------------------- the statistics of a record
    def statistics(self, rec: dict) -> list[dict]:
        """Every statistic of the record: family, key, observed value (V reported apart)."""
        out = []
        if "broods" in rec and "broods" in self.design:
            tot: dict = {}
            for km, kf, c in rec["broods"]:
                for k, v in c.items():
                    tot[(km, kf, k)] = tot.get((km, kf, k), 0) + v
            for key, o in tot.items():
                out.append({"family": "B", "key": list(key), "o": o})
        if "survival" in rec and "survival" in self.design:
            for k, o in rec["survival"].items():
                out.append({"family": "S", "key": [k], "o": o})
        if "years" in rec and "years" in self.design:
            which = rec.get("which") or list(range(1, len(rec["years"]) + 1))
            for t, y in zip(which, rec["years"]):
                for k, o in y.items():
                    out.append({"family": "Y", "key": [t, k], "o": o})
        return out


def record_kinds(rec: dict) -> set:
    ks = set()
    for _km, _kf, c in rec.get("broods", []):
        ks |= set(c)
    ks |= set(rec.get("survival", {}))
    for y in rec.get("years", []):
        ks |= set(y)
    return ks


def spread(rec: dict) -> dict:
    """V: per cross and kind, the sample variance of the per-brood counts (reported, not tested)."""
    by: dict = {}
    for km, kf, c in rec.get("broods", []):
        for k, v in c.items():
            by.setdefault(f"{km}|{kf}|{k}", []).append(v)
    return {key: str(Fraction(statistics.variance(v)).limit_denominator(10 ** 6)) if len(v) > 1 else None
            for key, v in sorted(by.items())}


def cell(laws: Laws, rec: dict, families: tuple = ("B", "S", "Y"), normal: dict | None = None,
         alpha: Fraction = ALPHA) -> dict:
    """Decisions 16 to 18: holds, fails or not applicable, with the statistics and their outcomes. `families` are the
    families the criterion tests; `normal` maps a statistic's key (family, *key) to (mu, v), for criterion K3, whose
    statistics are then held to the normal rule with its floor."""
    if laws.na:
        return {"verdict": "not applicable", "reason": laws.na, "statistics": []}
    if record_kinds(rec) != set(laws.kinds):
        return {"verdict": "not applicable", "reason": "kinds_differ", "statistics": []}
    stats = laws.statistics(rec)
    rows = []
    for st in stats:
        fam, key, o = st["family"], tuple(st["key"]), st["o"]
        table = {"B": laws.B, "S": laws.S, "Y": laws.Y}[fam]
        k = key if fam != "S" else key[0]
        tl = table.get(k, "absent")
        tested = fam in families
        if tl is None:
            res = {"holds": False, "decisive": True, "why": {"B": "no_parent", "S": "no_hatchling", "Y": "series_ended"}[fam]}
        elif tl == "absent":
            res = {"holds": False, "decisive": True, "why": "not_in_design"}
        elif normal is not None and (fam, *key) in normal:
            mu, v = normal[(fam, *key)]
            res = fit.outcome_normal(o, mu, v, Z, FLOOR)
        elif normal is not None:
            mom = {"B": laws.Bmoments, "S": laws.Smoments, "Y": laws.Ymoments}[fam][k]
            res = fit.outcome_normal(o, mom[0], mom[1], Z, FLOOR)
        else:
            res = fit.outcome_exact(tl, o, alpha)
        # a decisive failure (the world cannot give the record) counts whatever the criterion's families
        rows.append({**st, **res, "tested": tested or res.get("decisive", False)})
    failing = [r for r in rows if r["tested"] and not r["holds"]]
    verdict = "fails" if failing else "holds"
    counts = {f: {"tested": sum(1 for r in rows if r["family"] == f and r["tested"]),
                  "outside": sum(1 for r in rows if r["family"] == f and r["tested"] and not r["holds"]),
                  "decisive": sum(1 for r in rows if r["family"] == f and r.get("decisive"))} for f in ("B", "S", "Y")}
    return {"verdict": verdict, "reason": None if not failing else "outside", "counts": counts, "statistics": rows,
            "spread": spread(rec)}


def run_cell(p: dict, design: dict, rec: dict, families: tuple = ("B", "S", "Y"), normal: dict | None = None) -> dict:
    return cell(Laws(p, design), rec, families, normal)
