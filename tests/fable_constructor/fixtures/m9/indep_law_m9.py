# M9 fix round 1, ruling 5: an independent law of a sexed world, brought in unchanged from the second agent's review
# of the M9 build (.superpowers/bridge/m9_build/rerun/mine/mylaw.py), with these comment lines added. That agent wrote
# it from section 2.4 of the M9 specification, without reading runner_m9.py: transmission is enumerated over ordered
# sequences of unit positions (not counts), exactly in fractions; its binary64 series is written afresh in 2.4's
# order. It imports nothing from this repository. test_m9 compares runner_m9 with it on every world on file.
# Header: the M9 build agent (LLM-assisted), 2026-12-18.
"""Second agent's own law of a sexed world, from section 2.4 of the M9 specification (not from runner_m9.py).

Transmission is enumerated over ordered sequences of distinct unit *positions* (each of the parent's n units is a
position), the chance of a sequence being the product of w(unit)/sum of the weights of the positions left; the
young's genotype is the multiset of the drawn units. The egg factor is applied from the mother's key. Exact in
fractions. The series is computed (a) in binary64 in the order 2.4 states, written afresh, and (b) in Decimal at
60 digits as a reference. Tolerances (6.3) are computed from the exact law; V's sigma_g is computed exactly from the
fourth central moment of a brood count (not from draws). Scratch code for the M9 review. LLM-assisted.
"""
from __future__ import annotations

import math
from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import permutations

getcontext().prec = 60


class MyLaw:
    def __init__(self, P):
        self.P = P
        self.units = P["units"]
        self.n = P["per_organism"]
        self.a, self.b = P["transmit"]["mother"], P["transmit"]["father"]
        self.w = {sx: {u: Fraction(P["weight"][sx].get(u, 1)) for u in self.units} for sx in ("mother", "father")}
        self.states = P["states"]
        self.kind = {s: k for k, ss in P["shows"] for s in ss}
        self.kinds = P["kinds"]
        self.surv = {s: Fraction(P["survive"][s]) for s in self.states}
        x = {s: Fraction(P["start"].get(s, 0)) for s in self.states}
        if self.states[-1] not in P["start"]:
            x[self.states[-1]] = 1 - sum(Fraction(v) for v in P["start"].values())
        self.x1 = x
        self.egg = P["egg"]
        self._Y = {}

    def _gametes(self, genotype, k, wt):
        """Distribution of the multiset (as a sorted string) of k units drawn sequentially without replacement."""
        pos = list(genotype)
        out = {}
        for seq in permutations(range(len(pos)), k):
            pr, left = Fraction(1), set(range(len(pos)))
            for i in seq:
                tot = sum(wt[pos[j]] for j in left)
                pr *= wt[pos[i]] / tot
                left.discard(i)
            key = "".join(sorted((pos[i] for i in seq), key=self.units.index))
            out[key] = out.get(key, 0) + pr
        return out

    def Y(self, m, f):
        if (m, f) in self._Y:
            return self._Y[(m, f)]
        gm, gf = m.split("/")[0], f.split("/")[0]
        dm = self._gametes(gm, self.a, self.w["mother"])
        df = self._gametes(gf, self.b, self.w["father"])
        out = {s: Fraction(0) for s in self.states}
        if self.egg:
            em = m.split("/")[1]
            ep = self.P["egg_pass"]
            first = next(iter(ep), None)
            egg_form = None if first is None else ("F" if first in self.egg["states"] else "S")
            key = em if egg_form == "F" else m
            eggd = {e: Fraction(ep[key].get(e, 0)) for e in self.egg["states"]} if key in ep else {em: Fraction(1)}
        for ga, pa in dm.items():
            for gb, pb in df.items():
                g = "".join(sorted(ga + gb, key=self.units.index))
                if self.egg:
                    for e, pe in eggd.items():
                        if pe:
                            out[f"{g}/{e}"] += pa * pb * pe
                else:
                    out[g] += pa * pb
        self._Y[(m, f)] = out
        return out

    def adults(self, x):
        tot = sum(x[s] * self.surv[s] for s in self.states)
        return {s: x[s] * self.surv[s] / tot for s in self.states}

    # ---- series, Decimal reference
    def series_decimal(self):
        Yd = {}
        x = {s: Decimal(v.numerator) / Decimal(v.denominator) for s, v in self.x1.items()}
        sv = {s: Decimal(v.numerator) / Decimal(v.denominator) for s, v in self.surv.items()}
        out = [x]
        for _ in range(self.P["years"] - 1):
            A = {s: x[s] * sv[s] for s in self.states}
            T = sum(A.values())
            A = {s: v / T for s, v in A.items()}
            nx = {s: Decimal(0) for s in self.states}
            for m in self.states:
                for f in self.states:
                    if (m, f) not in Yd:
                        Yd[(m, f)] = {s: Decimal(v.numerator) / Decimal(v.denominator) for s, v in self.Y(m, f).items()}
                    pr = A[m] * A[f]
                    for s in self.states:
                        nx[s] += pr * Yd[(m, f)][s]
            x = nx
            out.append(x)
        return [{k: sum(xx[s] for s in self.states if self.kind[s] == k) for k in self.kinds} for xx in out]

    # ---- series, binary64 in the stated order (2.4)
    def series_b64(self):
        S = self.states
        sv = [float(self.surv[s]) for s in S]
        x = [float(self.x1[s]) for s in S]
        xs = [x]
        Yf = {}
        for _ in range(self.P["years"] - 1):
            ad = [x[i] * sv[i] for i in range(len(S))]
            tot = 0.0
            for v in ad:
                tot += v
            ad = [v / tot for v in ad]
            out = [0.0] * len(S)
            for i, m in enumerate(S):
                if ad[i] == 0:
                    continue
                for j, f in enumerate(S):
                    if ad[j] == 0:
                        continue
                    if (i, j) not in Yf:
                        y = self.Y(m, f)
                        Yf[(i, j)] = [float(y[s]) for s in S]
                    p = ad[i] * ad[j]
                    for k in range(len(S)):
                        out[k] += p * Yf[(i, j)][k]
            x = out
            xs.append(x)
        res = []
        for xx in xs:
            d = {}
            for k in self.kinds:
                acc = 0.0
                for i, s in enumerate(S):
                    if self.kind[s] == k:
                        acc += xx[i]
                d[k] = acc
            res.append(d)
        return res

    # ---- per-cross mixture of the young's kind distribution, exact
    def cross_mixture(self, km, kf):
        A = self.adults(self.x1)
        ms = [s for s in self.states if self.kind[s] == km]
        fs = [s for s in self.states if self.kind[s] == kf]
        tm, tf = sum(A[s] for s in ms), sum(A[s] for s in fs)
        mix = []
        for m in ms:
            for f in fs:
                w = A[m] / tm * A[f] / tf
                if w == 0:
                    continue
                y = self.Y(m, f)
                pk = {k: sum(y[s] for s in self.states if self.kind[s] == k) for k in self.kinds}
                mix.append((w, pk))
        return mix

    def tolerances(self, design, N=60, z=4):
        pc, young, marked = design["broods"]["per_cross"], design["broods"]["young"], design["survival"]["marked"]
        f = z * math.sqrt(2 / N)
        B, V, S = {}, {}, {}
        for km in self.kinds:
            for kf in self.kinds:
                mix = self.cross_mixture(km, kf)
                for k in self.kinds:
                    # brood count of k: mixture over parents of Binomial(young, p)
                    dist = {}
                    for w, pk in mix:
                        p = pk[k]
                        for c in range(young + 1):
                            pr = w * math.comb(young, c) * p ** c * (1 - p) ** (young - c)
                            if pr:
                                dist[c] = dist.get(c, 0) + pr
                    mu = sum(c * q for c, q in dist.items())
                    m2 = sum((c - mu) ** 2 * q for c, q in dist.items())
                    m4 = sum((c - mu) ** 4 * q for c, q in dist.items())
                    key = f"{km}|{kf}|{k}"
                    varB = m2 / (pc * young * young)
                    B[key] = math.sqrt(float(varB))
                    n = pc
                    varV = m4 / n - m2 * m2 * Fraction(n - 3, n * (n - 1))
                    V[key] = math.sqrt(float(varV)) if varV > 0 else 0.0
        for k in self.kinds:
            # the generator's survival is by kind; S is the mean survival of marked young of kind k
            ss = [s for s in self.states if self.kind[s] == k]
            tot = sum(self.x1[s] for s in ss)
            p = sum(self.x1[s] * self.surv[s] for s in ss) / tot
            S[k] = math.sqrt(float(p * (1 - p) / marked))
        tab = {fam: {key: {"sigma_g": s, "t": f * s} for key, s in d.items()} for fam, d in (("B", B), ("V", V), ("S", S))}
        return tab
