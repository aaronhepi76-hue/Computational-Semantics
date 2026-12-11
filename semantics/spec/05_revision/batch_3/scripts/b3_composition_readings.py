#!/usr/bin/env python3
# LLM-assisted. Batch 3 of the CFS revision (transports), analysis file 01_analysis.md.
#
# Bears on: findings B-02, B-03, B-04 and D-14; question R3.1 (options A and B, the
# reading of the assembled source in the second transport's own checks); repair W3.1
# (anchors outside background; the identity's active set); carried items 1 to 3.
#
# Encodes the definitions of: the background partition and restriction (draft lines 127
# and 129); a transport with nonempty anchors, exposed ports that include every shared
# port, and port-by-port maps (later line 246); (F1) with the projection onto V_U
# (draft line 334); (F2) on the ports of the assembled active organization (draft lines
# 338 and 340); composition (later line 252); Derivation 11's conditions 1 to 3 (draft
# lines 851 to 861).
#
# Simplifications, stated so that a reader can judge them: ports are binary; every
# contract is the single unedited pair, so edits and boundaries drop out and only the
# solution-set equations are tested; each map pi_w reads one source port through one of
# four functions; an anchor's exposed ports are all ports of its components, which
# includes every shared port. Three readings of the restriction of the assembled source
# E|<Gamma> are encoded:
#   R3 "assembled": the second transport's restrictions keep both of E's background sets;
#   R1 "keep":      E|<Gamma> keeps E's partition (subnetwork background only);
#   R2 "plain":     restrictions of E|<Gamma> keep no background.
#
# A plain run checks a reduced family in well under two minutes; --full widens the
# family of first organizations and takes longer. Prints one line per claim and exits 0
# only if every claim holds.

import itertools
import sys

FNS = {"id": lambda x: x, "not": lambda x: 1 - x, "c0": lambda x: 0, "c1": lambda x: 1}


class Org:
    def __init__(self, comps, active, gsub=(), gasm=()):
        # comps: name -> (ports tuple, frozenset of value tuples)
        self.comps = dict(comps)
        self.active = tuple(active)
        self.gsub = tuple(gsub)
        self.gasm = tuple(gasm)

    def ports_of(self, names):
        out = []
        for n in names:
            for p in self.comps[n][0]:
                if p not in out:
                    out.append(p)
        return tuple(sorted(out))


def sol(org, names):
    """Solution set, as a set of frozenset((port, value)), of the listed components."""
    ports = org.ports_of(names)
    out = set()
    for vals in itertools.product((0, 1), repeat=len(ports)):
        a = dict(zip(ports, vals))
        if all(tuple(a[p] for p in org.comps[n][0]) in org.comps[n][1] for n in names):
            out.add(frozenset(a.items()))
    return out, ports


def proj(solset, ports):
    return {tuple(dict(s)[p] for p in ports) for s in solset}


def restrict(org, names):
    return tuple(names) + org.gsub


def assembled(org):
    return org.active + org.gsub + org.gasm


class Transport:
    def __init__(self, lam, pimap):
        self.lam = lam      # target active component -> tuple of source components
        self.pimap = pimap  # target port -> (source port, fn name)


def exposed(src, comps):
    return src.ports_of(comps)


def well_formed(t, src, tgt):
    for k in tgt.active:
        anc = t.lam[k]
        if not anc:
            return False
        if any(a not in src.active for a in anc):  # anchors outside background (W3.1)
            return False
        ex = exposed(src, anc)
        for w in tgt.comps[k][0]:
            if t.pimap[w][0] not in ex:
                return False
    return True


def image(t, solset, wports):
    out = set()
    for s in solset:
        a = dict(s)
        out.add(tuple(FNS[t.pimap[w][1]](a[t.pimap[w][0]]) for w in wports))
    return out


def f1(t, src, tgt, U):
    anc = tuple(sorted({a for k in U for a in t.lam[k]}))
    left_sol, _ = sol(src, restrict(src, anc))
    vu = tgt.ports_of(U)
    left = image(t, left_sol, vu)
    right_sol, _ = sol(tgt, restrict(tgt, U))
    right = proj(right_sol, vu)
    return left == right


def f2(t, src, tgt):
    full, _ = sol(src, tuple(src.comps))
    names = assembled(tgt)
    vg = tgt.ports_of(names)
    left = image(t, full, vg)
    right_sol, _ = sol(tgt, names)
    return left == proj(right_sol, vg)


def faithful(t, src, tgt):
    if not well_formed(t, src, tgt):
        return False
    for r in range(1, len(tgt.active) + 1):
        for U in itertools.combinations(tgt.active, r):
            if not f1(t, src, tgt, U):
                return False
    return f2(t, src, tgt)


def assembled_source(E, reading):
    comps = {n: E.comps[n] for n in assembled(E)}
    if reading == "R3":
        return Org(comps, E.active, E.gsub + E.gasm, ())
    if reading == "R1":
        return Org(comps, E.active, E.gsub, E.gasm)
    if reading == "R2":
        return Org(comps, E.active, (), E.gsub + E.gasm)
    raise ValueError(reading)


def condition3(E, S, t2, F):
    for r in range(1, len(F.active) + 1):
        for U in itertools.combinations(F.active, r):
            anc = tuple(sorted({a for m in U for a in t2.lam[m]}))
            P = exposed(S, anc)
            left, _ = sol(S, restrict(S, anc))
            right, _ = sol(E, restrict(E, anc))
            if proj(left, P) != proj(right, P):
                return False
    return True


def compose(t, t2):
    lam = {m: tuple(sorted({a for k in t2.lam[m] for a in t.lam[k]})) for m in t2.lam}
    pimap = {}
    for z, (w, g) in t2.pimap.items():
        u, f = t.pimap[w]
        # compose f then g, by table lookup
        table = tuple(FNS[g](FNS[f](x)) for x in (0, 1))
        name = {(0, 1): "id", (1, 0): "not", (0, 0): "c0", (1, 1): "c1"}[table]
        pimap[z] = (u, name)
    return Transport(lam, pimap)


UN = {"0": frozenset({(0,)}), "1": frozenset({(1,)}), "free": frozenset({(0,), (1,)})}
BI = {"eq": frozenset({(0, 0), (1, 1)}), "neq": frozenset({(0, 1), (1, 0)}),
      "free": frozenset(itertools.product((0, 1), repeat=2))}


def d_family(full):
    a1s = ["0", "1", "free"] if full else ["free", "0"]
    a2s = ["eq", "neq", "free"] if full else ["eq", "free"]
    dss = [None, "0"]
    for a1, a2, ds in itertools.product(a1s, a2s, dss):
        comps = {"a1": (("u1",), UN[a1]), "a2": (("u1", "u2"), BI[a2])}
        gsub = ()
        if ds:
            comps["ds"] = (("u2",), UN[ds])
            gsub = ("ds",)
        yield Org(comps, ("a1", "a2"), gsub, ())


def e_family():
    for k1, k2, gs, ga in itertools.product(["0", "1", "free"], ["eq", "neq", "free"],
                                            [None, ("w2", "0")],
                                            [None, ("w1", "0"), ("w2", "0"), ("w2", "1")]):
        comps = {"k1": (("w1",), UN[k1]), "k2": (("w1", "w2"), BI[k2])}
        gsub, gasm = (), ()
        if gs:
            comps["gs"] = ((gs[0],), UN[gs[1]])
            gsub = ("gs",)
        if ga:
            comps["ga"] = ((ga[0],), UN[ga[1]])
            gasm = ("ga",)
        yield Org(comps, ("k1", "k2"), gsub, gasm)


def f_family():
    for m, h in itertools.product(["0", "1", "free"], [None, "0", "1"]):
        comps = {"m": (("z",), UN[m])}
        gasm = ()
        if h:
            comps["h"] = (("z",), UN[h])
            gasm = ("h",)
        yield Org(comps, ("m",), (), gasm)


def nonempty_subsets(xs):
    for r in range(1, len(xs) + 1):
        for c in itertools.combinations(xs, r):
            yield c


def transports(src, tgt):
    anchors = list(nonempty_subsets(src.active))
    tports = tgt.ports_of(tuple(tgt.comps))
    sports = src.ports_of(tuple(src.comps))
    pchoices = [(p, f) for p in sports for f in FNS]
    for lamc in itertools.product(anchors, repeat=len(tgt.active)):
        lam = dict(zip(tgt.active, lamc))
        for pis in itertools.product(pchoices, repeat=len(tports)):
            t = Transport(lam, dict(zip(tports, pis)))
            if well_formed(t, src, tgt):
                yield t


def search(full):
    stats = {r: {"t2_faithful": 0, "cond3": 0, "both": 0, "counterexamples": 0,
                 "t2_faithful_cond3_fails_composite_fails": 0,
                 "t2_faithful_composite_fails": 0} for r in ("R1", "R2", "R3")}
    n_t = 0
    Fs = list(f_family())
    for D in d_family(full):
        for E in e_family():
            for t in transports(D, E):
                if not faithful(t, D, E):
                    continue
                n_t += 1
                for r in ("R1", "R2", "R3"):
                    S = assembled_source(E, r)
                    for F in Fs:
                        for t2 in transports(S, F):
                            if not faithful(t2, S, F):
                                continue
                            st = stats[r]
                            st["t2_faithful"] += 1
                            c3 = condition3(E, S, t2, F)
                            comp_ok = faithful(compose(t, t2), D, F)
                            if c3:
                                st["both"] += 1
                                if not comp_ok:
                                    st["counterexamples"] += 1
                            else:
                                if not comp_ok:
                                    st["t2_faithful_cond3_fails_composite_fails"] += 1
                            if not comp_ok:
                                st["t2_faithful_composite_fails"] += 1
    return n_t, stats


def main():
    full = "--full" in sys.argv
    claims = []

    # The finite case of W3.1 and R3.1: D has port u and two active components, j1 (u
    # free) and j2 (u = 0); E has port w, active k (w free) and assembly background g
    # (w = 0); t anchors k to {j1} and computes w as u.
    D = Org({"j1": (("u",), UN["free"]), "j2": (("u",), UN["0"])}, ("j1", "j2"))
    E = Org({"k": (("w",), UN["free"]), "g": (("w",), UN["0"])}, ("k",), (), ("g",))
    t = Transport({"k": ("j1",)}, {"w": ("u", "id")})
    claims.append(("finite case: t (k anchored to j1, w = u) is faithful from D to E",
                   faithful(t, D, E)))

    # Anchor in background: a second transport anchoring to g is not well formed once
    # anchors must lie among active components, and the composite anchor lambda(g) is
    # undefined because lambda is defined on E's active components only.
    F1org = Org({"m": (("z",), UN["0"])}, ("m",))
    S3 = assembled_source(E, "R3")
    bad = Transport({"m": ("g",)}, {"z": ("w", "id")})
    claims.append(("an anchor in background is excluded by the active-anchor rule "
                   "(W3.1), and lambda(g) is undefined",
                   (not well_formed(bad, S3, F1org)) and ("g" not in t.lam)))

    # Identity at E, as a second transport from E|<Gamma> back to E, under each reading.
    ident = Transport({"k": ("k",)}, {"w": ("w", "id")})
    res = {}
    for r in ("R1", "R2", "R3"):
        S = assembled_source(E, r)
        res[r] = (faithful(ident, S, E), condition3(E, S, ident, E))
    claims.append(("R3.1 option A (reading R3): the identity at E is not faithful as a "
                   "second transport and condition 3 fails for (t, identity)",
                   res["R3"] == (False, False)))
    claims.append(("R3.1 option B (reading R1): the identity at E is faithful and "
                   "condition 3 holds for (t, identity)", res["R1"] == (True, True)))
    comp_r1 = compose(t, ident)
    claims.append(("reading R1: identity after t is faithful and has t's anchors and maps",
                   faithful(comp_r1, D, E) and comp_r1.lam == {"k": ("j1",)}
                   and comp_r1.pimap == t.pimap))

    # An object whose assembly background makes no difference to its active ports keeps
    # its identity under R3 too.
    E2 = Org({"k": (("w",), UN["0"]), "g": (("w",), UN["0"])}, ("k",), (), ("g",))
    S = assembled_source(E2, "R3")
    claims.append(("reading R3: the identity exists at an object whose assembly "
                   "background makes no difference to its active ports",
                   faithful(ident, S, E2) and condition3(E2, S, ident, E2)))

    n_t, stats = search(full)
    fam = "full" if full else "reduced"
    claims.append((f"search ({fam} family): {n_t} faithful first transports enumerated",
                   n_t > 0))
    for r in ("R1", "R2", "R3"):
        st = stats[r]
        claims.append((f"reading {r}: no counterexample to Derivation 11 "
                       f"({st['both']} pairs meet all conditions, "
                       f"{st['t2_faithful']} faithful second transports)",
                       st["counterexamples"] == 0 and st["both"] > 0))
    claims.append(("reading R1: condition 3 holds for every faithful second transport, "
                   "so faithful transports always compose",
                   stats["R1"]["both"] == stats["R1"]["t2_faithful"]
                   and stats["R1"]["t2_faithful_composite_fails"] == 0))
    claims.append(("reading R3: some faithful second transports fail condition 3 and "
                   f"their composite is not faithful "
                   f"({stats['R3']['t2_faithful_cond3_fails_composite_fails']} cases)",
                   stats["R3"]["t2_faithful_cond3_fails_composite_fails"] > 0))

    ok = True
    for text, holds in claims:
        print(("HOLDS " if holds else "FAILS ") + text)
        ok = ok and holds
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
