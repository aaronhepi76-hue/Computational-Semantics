#!/usr/bin/env python3
# LLM-assisted. Batch 3 of the CFS revision (transports), drafting file 03_amendments.md.
#
# Bears on: findings B-02, B-03, B-04, B-15, N3-01, N3-02 and N3-03; question R3.2,
# option A (the answer recorded); repairs W3.1, W3.2, W3.3 and W3.8 (amendments 3.01,
# 3.02, 3.04, 3.05 and 3.22 to 3.26). Counterpart, for the amended text, of the
# analysis script b3_composition_readings.py, whose reading R3 is the one drafted.
#
# Encodes the definitions as the candidate draft
# (.superpowers/audit/2026-12-10-revision/revision/batch_3/candidate/cfs_revision_draft.md)
# states them:
#   - background partition and restriction (draft lines 127 and 129);
#   - a transport whose anchors are nonempty, lie among the source's components outside
#     its declared background and are exposure-complete, with port-by-port maps (draft
#     line 246, amendment 3.02);
#   - (F1) with the projection onto V_U (draft line 334); (F2) on V_<Gamma>, defined for
#     any organization and active set (draft lines 252, 338 and 340);
#   - composition: pi' proj_{V_<Gamma>} pi, anchors lambda(lambda'(m)); as the source of
#     the second transport, E|<Gamma> has both of E's background sets as subnetwork
#     background (draft line 252, amendment 3.04); the identity transport has the
#     non-background components as its active set;
#   - Derivation 11's conditions 1 and 3, with P(U) the exposed ports of the second
#     transport's anchors (draft lines 853 to 861, amendments 3.22 and 3.23);
#   - the category of draft line 863 (amendment 3.24): objects are organizations every
#     port of which lies in a footprint and whose assembly background constrains no set
#     of their other components; arrows are faithful transports whose active components
#     are all the target's components outside its declared background.
#
# Simplifications, as in the analysis script: binary ports; every contract is the single
# unedited pair, so edits and boundaries drop out (condition 2 holds trivially); each map
# pi_w reads one source port through one of four functions; an anchor's exposed ports are
# all ports of its components. The search is evidence, not a proof.
#
# A plain run takes about 35 seconds. Prints one line per claim; exits 0 only if every
# claim holds.

import itertools
import sys

FNS = {"id": lambda x: x, "not": lambda x: 1 - x, "c0": lambda x: 0, "c1": lambda x: 1}
TABLE = {(0, 1): "id", (1, 0): "not", (0, 0): "c0", (1, 1): "c1"}


class Org:
    def __init__(self, comps, active, gsub=(), gasm=()):
        self.comps = dict(comps)
        self.active = tuple(active)
        self.gsub = tuple(gsub)
        self.gasm = tuple(gasm)

    def ports_of(self, names):
        out = set()
        for n in names:
            out.update(self.comps[n][0])
        return tuple(sorted(out))

    def bg(self):
        return set(self.gsub) | set(self.gasm)

    def key(self):
        return (tuple(sorted((k, v[0], tuple(sorted(v[1]))) for k, v in self.comps.items())),
                self.active, self.gsub, self.gasm)


def sol(org, names):
    ports = org.ports_of(names)
    out = set()
    for vals in itertools.product((0, 1), repeat=len(ports)):
        a = dict(zip(ports, vals))
        if all(tuple(a[p] for p in org.comps[n][0]) in org.comps[n][1] for n in names):
            out.add(frozenset(a.items()))
    return out


def proj(solset, ports):
    return {tuple(dict(s)[p] for p in ports) for s in solset}


def restrict(org, names):
    return tuple(names) + org.gsub


def assembled(org):
    return org.active + org.gsub + org.gasm


def as_source(E):
    """E|<Gamma> as the source of a second transport (draft line 252)."""
    comps = {n: E.comps[n] for n in assembled(E)}
    return Org(comps, E.active, E.gsub + E.gasm, ())


class Transport:
    def __init__(self, lam, pimap):
        self.lam = lam
        self.pimap = pimap

    def key(self):
        return (tuple(sorted(self.lam.items())), tuple(sorted(self.pimap.items())))


def well_formed(t, src, tgt):
    for k in tgt.active:
        anc = t.lam[k]
        if not anc or any(a in src.bg() or a not in src.comps for a in anc):
            return False
        ex = set(src.ports_of(anc))  # all ports exposed: exposure-complete
        for w in tgt.comps[k][0]:
            if t.pimap[w][0] not in ex:
                return False
    return True


def image(t, solset, wports):
    return {tuple(FNS[t.pimap[w][1]](dict(s)[t.pimap[w][0]]) for w in wports) for s in solset}


def anchors(t, U):
    return tuple(sorted({a for k in U for a in t.lam[k]}))


def f1(t, src, tgt, U):
    left = image(t, sol(src, restrict(src, anchors(t, U))), tgt.ports_of(U))
    right = proj(sol(tgt, restrict(tgt, U)), tgt.ports_of(U))
    return left == right


def f2(t, src, tgt):
    names = assembled(tgt)
    vg = tgt.ports_of(names)
    return image(t, sol(src, tuple(src.comps)), vg) == proj(sol(tgt, names), vg)


def subsets(xs):
    for r in range(1, len(xs) + 1):
        yield from itertools.combinations(xs, r)


def faithful(t, src, tgt):
    if not well_formed(t, src, tgt):
        return False
    return all(f1(t, src, tgt, U) for U in subsets(tgt.active)) and f2(t, src, tgt)


def condition3(E, t2, F):
    S = as_source(E)
    for U in subsets(F.active):
        anc = anchors(t2, U)
        P = S.ports_of(anc)  # P(U): the exposed ports of the second transport's anchors
        if proj(sol(S, restrict(S, anc)), P) != proj(sol(E, restrict(E, anc)), P):
            return False
    return True


def compose(t, t2, E):
    """t2 o t, translating by pi' proj_{V_<Gamma>} pi."""
    vg = set(E.ports_of(assembled(E)))
    lam = {m: tuple(sorted({a for k in t2.lam[m] for a in t.lam[k]})) for m in t2.lam}
    pimap = {}
    for z, (w, g) in t2.pimap.items():
        assert w in vg  # the projection keeps every port the second map reads
        u, f = t.pimap[w]
        pimap[z] = (u, TABLE[tuple(FNS[g](FNS[f](x)) for x in (0, 1))])
    return Transport(lam, pimap)


def identity(E):
    act = tuple(n for n in E.comps if n not in E.bg())
    return Transport({k: (k,) for k in act}, {w: (w, "id") for w in E.ports_of(tuple(E.comps))})


def no_asm_constraint(E):
    """Assembly background constrains no set of the components outside the background."""
    others = [n for n in E.comps if n not in E.bg()]
    for U in subsets(others):
        vu = E.ports_of(U)
        if proj(sol(E, U + E.gsub + E.gasm), vu) != proj(sol(E, U + E.gsub), vu):
            return False
    return True


def ports_in_footprints(E):
    return True  # every port of the encoded organizations lies in a footprint


UN = {"0": frozenset({(0,)}), "1": frozenset({(1,)}), "free": frozenset({(0,), (1,)})}
BI = {"eq": frozenset({(0, 0), (1, 1)}), "neq": frozenset({(0, 1), (1, 0)}),
      "free": frozenset(itertools.product((0, 1), repeat=2))}


def d_family():
    for a1, a2, ds in itertools.product(["free", "0"], ["eq", "free"], [None, "0"]):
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


def transports(src, tgt):
    anc_choices = list(subsets(tuple(n for n in src.comps if n not in src.bg())))
    tports = tgt.ports_of(tuple(tgt.comps))
    pchoices = [(p, f) for p in src.ports_of(tuple(src.comps)) for f in FNS]
    for lamc in itertools.product(anc_choices, repeat=len(tgt.active)):
        lam = dict(zip(tgt.active, lamc))
        for pis in itertools.product(pchoices, repeat=len(tports)):
            t = Transport(lam, dict(zip(tports, pis)))
            if well_formed(t, src, tgt):
                yield t


def main():
    claims = []

    # W3.1: an anchor in background is not a transport; the identity's active set.
    E = Org({"k": (("w",), UN["free"]), "g": (("w",), UN["0"])}, ("k",), (), ("g",))
    D = Org({"j1": (("u",), UN["free"]), "j2": (("u",), UN["0"])}, ("j1", "j2"))
    t = Transport({"k": ("j1",)}, {"w": ("u", "id")})
    Fz = Org({"m": (("z",), UN["0"])}, ("m",))
    bad = Transport({"m": ("g",)}, {"z": ("w", "id")})
    claims.append(("W3.1: a second transport anchored in E's background is not a transport from "
                   "the assembled source, whose background is both of E's sets",
                   faithful(t, D, E) and not well_formed(bad, as_source(E), Fz)))
    claims.append(("W3.1: the identity transport's active components are those outside the "
                   "declared background", set(identity(E).lam) == {"k"}))

    # R3.2 option A: the identity at an object whose assembly background constrains an
    # active component is not faithful as a second transport, and condition 3 fails.
    idE = identity(E)
    claims.append(("R3.2 (A): at E (k free, assembly background g: w = 0) the identity as a "
                   "second transport is not faithful and condition 3 fails for (t, identity)",
                   (not faithful(idE, as_source(E), E)) and not condition3(E, idE, E)
                   and not no_asm_constraint(E)))

    # Search: Derivation 11 on the amended definitions; condition 3 rejects composites.
    Ds, Es, Fs = list(d_family()), list(e_family()), list(f_family())
    firsts = []
    for Dd in Ds:
        for Ee in Es:
            for tt in transports(Dd, Ee):
                if faithful(tt, Dd, Ee):
                    firsts.append((Dd, Ee, tt))
    seconds = {}
    for Ee in Es:
        S = as_source(Ee)
        for Ff in Fs:
            seconds[(Ee.key(), Ff.key())] = [t2 for t2 in transports(S, Ff) if faithful(t2, S, Ff)]
    n_pairs = n_meet = n_counter = n_rejected = 0
    meeting = []
    for (Dd, Ee, tt) in firsts:
        for Ff in Fs:
            for t2 in seconds[(Ee.key(), Ff.key())]:
                n_pairs += 1
                c3 = condition3(Ee, t2, Ff)
                comp_ok = faithful(compose(tt, t2, Ee), Dd, Ff)
                if c3:
                    n_meet += 1
                    meeting.append((Dd, Ee, tt, Ff, t2))
                    if not comp_ok:
                        n_counter += 1
                elif not comp_ok:
                    n_rejected += 1
    claims.append((f"Derivation 11: no counterexample ({len(firsts)} faithful first transports, "
                   f"{n_pairs} faithful second transports, {n_meet} pairs meet conditions 1 to 3, "
                   f"every composite of those faithful)", n_counter == 0 and n_meet > 0))
    claims.append((f"R3.2 (A): condition 3 rejects {n_rejected} pairs of faithful transports whose "
                   f"composite is not faithful", n_rejected > 0))

    # Closure and associativity on triples D -> E -> F1 -> F2 (every 7th meeting pair).
    third = {}
    for F1o in Fs:
        S = as_source(F1o)
        for F2o in Fs:
            third[(F1o.key(), F2o.key())] = [t3 for t3 in transports(S, F2o) if faithful(t3, S, F2o)]
    n_tri = closure_bad = assoc_bad = 0
    for idx, (Dd, Ee, tt, Ff, t2) in enumerate(meeting):
        if idx % 7:
            continue
        for F2o in Fs:
            for t3 in third[(Ff.key(), F2o.key())]:
                if not condition3(Ff, t3, F2o):
                    continue
                n_tri += 1
                c12 = compose(tt, t2, Ee)        # t2 o t : D -> F
                c23 = compose(t2, t3, Ff)        # t3 o t2 : E|<Gamma> -> F2
                ok1 = condition3(Ff, t3, F2o) and faithful(c12, Dd, Ff)
                ok2 = (condition3(Ee, c23, F2o) and faithful(c23, as_source(Ee), F2o)
                       and well_formed(c23, as_source(Ee), F2o))
                if not (ok1 and ok2 and faithful(compose(c12, t3, Ff), Dd, F2o)):
                    closure_bad += 1
                if compose(c12, t3, Ff).key() != compose(tt, c23, Ee).key():
                    assoc_bad += 1
    claims.append((f"closure: on {n_tri} triples whose two pairs meet the conditions, t3 may follow "
                   f"t2 o t and t3 o t2 may follow t, and the composite is faithful",
                   closure_bad == 0 and n_tri > 0))
    claims.append((f"associativity: the two bracketings are one transport on those {n_tri} triples",
                   assoc_bad == 0))

    # The category of draft line 863: objects and arrows.
    objE = [Ee for Ee in Es if no_asm_constraint(Ee)]
    objF = [Ff for Ff in Fs if no_asm_constraint(Ff)]
    objEk = {Ee.key() for Ee in objE}
    objFk = {Ff.key() for Ff in objF}
    cat_pairs = cat_bad = id_bad = read_bad = 0
    for (Dd, Ee, tt) in firsts:
        if Ee.key() not in objEk:
            continue
        # identity laws at E and at D
        idE2 = identity(Ee)
        if not (faithful(idE2, Ee, Ee) and condition3(Ee, idE2, Ee)
                and compose(tt, idE2, Ee).key() == tt.key()):
            id_bad += 1
        idD = identity(Dd)
        if not (condition3(Dd, tt, Ee) and faithful(tt, as_source(Dd), Ee)
                and compose(idD, tt, Dd).key() == tt.key()):
            id_bad += 1
        for Ff in objF:
            # arrows E -> F read from E itself coincide with second transports from E|<Gamma>
            plain = [t2 for t2 in transports(Ee, Ff) if faithful(t2, Ee, Ff)]
            as_second = seconds[(Ee.key(), Ff.key())]
            if {x.key() for x in plain} != {x.key() for x in as_second}:
                read_bad += 1
            for t2 in plain:
                cat_pairs += 1
                if not (condition3(Ee, t2, Ff) and faithful(compose(tt, t2, Ee), Dd, Ff)):
                    cat_bad += 1
    claims.append((f"category: {len(objE)} of {len(Es)} middle organizations and {len(objF)} of "
                   f"{len(Fs)} last ones are objects; on {cat_pairs} pairs of arrows condition 3 "
                   f"holds and the composite is an arrow", cat_bad == 0 and cat_pairs > 0))
    claims.append(("category: at every object the identity is an arrow and composing it before or "
                   "after an arrow leaves the arrow unchanged", id_bad == 0))
    claims.append(("category: between objects, an arrow read from E with E's own background "
                   "partition is faithful exactly when it is faithful from E's assembled source",
                   read_bad == 0))

    ok = True
    for text, holds in claims:
        print(("HOLDS " if holds else "FAILS ") + text)
        ok = ok and holds
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
