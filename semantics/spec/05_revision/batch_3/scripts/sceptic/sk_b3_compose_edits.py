#!/usr/bin/env python3
# LLM-assisted. Sceptic of batch 3 of the CFS revision (transports), file 04_verdicts.md.
#
# Bears on: findings B-02, B-03, B-04, N3-01, N3-03 (Derivation 11 and the category);
# question R3.2, option A (the answer recorded); amendments 3.01, 3.02, 3.04, 3.22 to 3.26.
#
# Encodes the definitions as the sceptic's candidate draft
# (.superpowers/audit/2026-12-10-revision/revision/batch_3/candidate_sceptic/cfs_revision_draft.md)
# states them:
#   - organizations with footprints, edits that replace components, solution sets (draft
#     lines 111 to 121); background partition and restriction D|U, D|<U> (draft lines 127, 129);
#   - a transport: anchors nonempty, among the source's components outside its declared
#     background (draft line 246, amendment 3.02), exposure-complete (here every port of an
#     anchor is exposed); each target port computed by one map from a fixed set of source
#     ports exposed by the anchor of every active component that has it (draft line 246);
#   - (F1) with the projection onto V_U (draft line 334), (F2) on V_<Gamma> (draft lines 338,
#     340) with tau keeping the identity edit;
#   - composition pi' proj_{V_<Gamma>} pi, anchors lambda(lambda'(m)); as the source of t',
#     E|<Gamma> has both of E's background sets as subnetwork background (draft line 252,
#     amendment 3.04); condition 3 with P(U) = the exposed ports of lambda'(U) (draft
#     lines 855 to 861).
#
# What this adds to the drafter's b3d_composition_amended.py: contracts with two pairs (the
# baseline and one edit that replaces a component, translated edit to edit), first
# transports whose active set is a proper subset of the non-background components, and
# maps that read two source ports (exclusive-or) as well as one.
#
# Claims:
#   C1  Derivation 11: every pair meeting conditions 1 to 3 has a faithful composite.
#   C2  Condition 3 rejects some pair of faithful transports whose composite is not faithful.
#   C3  Part 0 (draft line 31, amendment 3.01): an organization with no assembly background
#       but with a port in no component's footprint has no identity: for a faithful t into it,
#       no transport i from its assembled source back to it gives i o t = t. So the class
#       Part 0 names (organizations whose assembly background constrains none of their other
#       components, with the faithful transports between them) is not a category, while the
#       class draft line 863 names (which also requires every port in a footprint) is not
#       touched by the case.
#   C4  Between objects of draft line 863 (every port in a footprint, assembly background
#       constraining no set of the other components), a transport read from E with E's own
#       partition is faithful exactly when it is faithful from E|<Gamma>, Gamma the
#       non-background components. The proof at draft line 878 uses this without stating it.
#
# Universe (a plain run takes about 16 seconds): binary ports; D has ports u1, u2 and
# components a1 on u1, a2 on (u1, u2), with one edit e replacing a1; E has ports w1, w2,
# components k1 on w1, k2 on (w1, w2), an optional background component g (subnetwork on
# w2, or assembly on w1, on w2 or on both), one edit f
# replacing k1; F has port z and component m, one edit h replacing m (an edit may replace a
# component by the relation it had). Transports translate
# 1 -> 1 and e -> f (f -> h). A search that finds no counterexample is evidence, not a proof.
# Prints one line per claim; exits 0 only if every claim holds.

import itertools
import sys

UN = {"0": frozenset({(0,)}), "1": frozenset({(1,)}), "free": frozenset({(0,), (1,)})}
BI = {"eq": frozenset({(0, 0), (1, 1)}), "neq": frozenset({(0, 1), (1, 0)}),
      "free": frozenset(itertools.product((0, 1), repeat=2))}


class Org:
    def __init__(self, ports, comps, rels, repl, gsub=(), gasm=()):
        self.ports = tuple(ports)          # every port of the organization
        self.comps = dict(comps)           # name -> footprint
        self.rels = dict(rels)             # (name, edit) -> relation; edit "1" is baseline
        self.repl = dict(repl)             # edit -> set of replaced components
        self.gsub = tuple(gsub)
        self.gasm = tuple(gasm)
        self._cache = {}

    def bg(self):
        return set(self.gsub) | set(self.gasm)

    def nonbg(self):
        return tuple(n for n in self.comps if n not in self.bg())

    def ports_of(self, names):
        out = set()
        for n in names:
            out.update(self.comps[n])
        return tuple(sorted(out))

    def rel(self, n, edit):
        if n in self.repl.get(edit, ()):
            return self.rels[(n, edit)]
        return self.rels[(n, "1")]

    def sol(self, names, edit):
        key = (tuple(sorted(names)), edit)
        if key in self._cache:
            return self._cache[key]
        ports = self.ports_of(names)
        out = set()
        for vals in itertools.product((0, 1), repeat=len(ports)):
            a = dict(zip(ports, vals))
            if all(tuple(a[p] for p in self.comps[n]) in self.rel(n, edit) for n in names):
                out.add(vals)
        res = (ports, frozenset(out))
        self._cache[key] = res
        return res

    def key(self):
        return (self.ports, tuple(sorted(self.comps.items())),
                tuple(sorted((k, tuple(sorted(v))) for k, v in self.rels.items())),
                self.gsub, self.gasm)


def proj(solpair, ports):
    sp, ss = solpair
    idx = [sp.index(p) for p in ports]
    return frozenset(tuple(s[i] for i in idx) for s in ss)


def assembled_source(E, gamma):
    """E|<Gamma> as the source of a second transport: both background sets as subnetwork
    background, no assembly background (draft line 252)."""
    names = tuple(gamma) + E.gsub + E.gasm
    comps = {n: E.comps[n] for n in names}
    rels = {k: v for k, v in E.rels.items() if k[0] in names}
    return Org(E.ports_of(names), comps, rels, E.repl, E.gsub + E.gasm, ())


# A map is (tuple of source ports, function name); functions on one or two bits.
F1FN = {"id": lambda x: x[0], "not": lambda x: 1 - x[0], "c0": lambda x: 0, "c1": lambda x: 1}
F2FN = {"xor": lambda x: x[0] ^ x[1]}


def apply_map(m, vals):
    ports, fn = m
    fns = F1FN if len(ports) == 1 else F2FN
    return fns[fn](tuple(vals[p] for p in ports))


class T:
    def __init__(self, active, lam, pi, tau):
        self.active = tuple(active)
        self.lam = dict(lam)
        self.pi = dict(pi)                 # target port -> map
        self.tau = dict(tau)

    def key(self):
        return (self.active, tuple(sorted(self.lam.items())), tuple(sorted(self.pi.items())),
                tuple(sorted(self.tau.items())))


def anchors(t, U):
    return tuple(sorted({a for k in U for a in t.lam[k]}))


def well_formed(t, src, tgt):
    for k in t.active:
        anc = t.lam[k]
        if not anc or any(a not in src.comps or a in src.bg() for a in anc):
            return False
    for w in tgt.ports:
        if w not in t.pi:
            return False
        if any(p not in src.ports for p in t.pi[w][0]):
            return False
        for k in t.active:
            if w in tgt.comps[k] and not set(t.pi[w][0]) <= set(src.ports_of(t.lam[k])):
                return False
    return True


def image(t, src_solpair, wports):
    sp, ss = src_solpair
    out = set()
    for s in ss:
        vals = dict(zip(sp, s))
        out.add(tuple(apply_map(t.pi[w], vals) for w in wports))
    return frozenset(out)


def subsets(xs):
    for r in range(1, len(xs) + 1):
        yield from itertools.combinations(xs, r)


def faithful(t, src, tgt, pairs):
    if not well_formed(t, src, tgt):
        return False
    vg_names = tuple(t.active) + tgt.gsub + tgt.gasm
    vg = tgt.ports_of(vg_names)
    for e in pairs:
        te = t.tau[e]
        for U in subsets(t.active):
            anc = anchors(t, U)
            left = image(t, src.sol(anc + src.gsub, e), tgt.ports_of(U))
            right = proj(tgt.sol(tuple(U) + tgt.gsub, te), tgt.ports_of(U))
            if left != right:
                return False
        left = image(t, src.sol(tuple(src.comps), e), vg)
        right = proj(tgt.sol(vg_names, te), vg)
        if left != right:
            return False
    return True


def condition3(E, t, t2, pairs):
    S = assembled_source(E, t.active)
    for e in pairs:
        te = t.tau[e]
        for U in subsets(t2.active):
            anc = anchors(t2, U)
            P = S.ports_of(anc)
            if proj(S.sol(anc + S.gsub, te), P) != proj(E.sol(anc + E.gsub, te), P):
                return False
    return True


def compose(t, t2, E):
    vg = set(E.ports_of(tuple(t.active) + E.gsub + E.gasm))
    lam = {m: tuple(sorted({a for k in t2.lam[m] for a in t.lam[k]})) for m in t2.active}
    pi = {}
    for z, (ps, fn) in t2.pi.items():
        assert set(ps) <= vg
        pi[z] = ("composite", ps, fn, tuple(t.pi[p] for p in ps))
    tau = {e: t2.tau[t.tau[e]] for e in t.tau}
    return CT(t2.active, lam, pi, tau)


class CT(T):
    pass


def apply_any(m, vals):
    if m[0] == "composite":
        _, ps, fn, inner = m
        mid = {p: apply_any(im, vals) for p, im in zip(ps, inner)}
        return apply_map((ps, fn), mid)
    return apply_map(m, vals)


def image_any(t, src_solpair, wports):
    sp, ss = src_solpair
    return frozenset(tuple(apply_any(t.pi[w], dict(zip(sp, s))) for w in wports) for s in ss)


def faithful_any(t, src, tgt, pairs):
    vg_names = tuple(t.active) + tgt.gsub + tgt.gasm
    vg = tgt.ports_of(vg_names)
    for e in pairs:
        te = t.tau[e]
        for U in subsets(t.active):
            anc = anchors(t, U)
            left = image_any(t, src.sol(anc + src.gsub, e), tgt.ports_of(U))
            right = proj(tgt.sol(tuple(U) + tgt.gsub, te), tgt.ports_of(U))
            if left != right:
                return False
        if image_any(t, src.sol(tuple(src.comps), e), vg) != proj(tgt.sol(vg_names, te), vg):
            return False
    return True


def map_choices(src_ports):
    out = [((p,), f) for p in src_ports for f in F1FN]
    out += [(pp, "xor") for pp in itertools.combinations(src_ports, 2)]
    return out


def transports(src, tgt, active, tau):
    anc_choices = list(subsets(src.nonbg()))
    mc = map_choices(src.ports)
    for lamc in itertools.product(anc_choices, repeat=len(active)):
        lam = dict(zip(active, lamc))
        for pis in itertools.product(mc, repeat=len(tgt.ports)):
            t = T(active, lam, dict(zip(tgt.ports, pis)), tau)
            if well_formed(t, src, tgt):
                yield t


def d_family():
    for a1, a1e, a2 in itertools.product(["free", "0"], ["0", "1"], ["eq", "free"]):
        yield Org(("u1", "u2"), {"a1": ("u1",), "a2": ("u1", "u2")},
                  {("a1", "1"): UN[a1], ("a1", "e"): UN[a1e], ("a2", "1"): BI[a2]},
                  {"e": {"a1"}})


def e_family():
    bgs = [None, ("sub", ("w2",), UN["0"]), ("asm", ("w2",), UN["0"]),
           ("asm", ("w1", "w2"), BI["eq"]), ("asm", ("w1",), UN["1"]), ("asm", ("w1",), UN["0"])]
    for k1, k1f, k2, bg in itertools.product(["free", "0", "1"], ["0", "1"],
                                              ["eq", "neq", "free"], bgs):
        comps = {"k1": ("w1",), "k2": ("w1", "w2")}
        rels = {("k1", "1"): UN[k1], ("k1", "f"): UN[k1f], ("k2", "1"): BI[k2]}
        gsub, gasm = (), ()
        if bg:
            comps["g"] = bg[1]
            rels[("g", "1")] = bg[2]
            if bg[0] == "sub":
                gsub = ("g",)
            else:
                gasm = ("g",)
        yield Org(("w1", "w2"), comps, rels, {"f": {"k1"}}, gsub, gasm)


def f_family():
    for m, mh in itertools.product(["free", "0", "1"], ["0", "1"]):
        yield Org(("z",), {"m": ("z",)}, {("m", "1"): UN[m], ("m", "h"): UN[mh]}, {"h": {"m"}})


def no_asm_constraint(E, pairs):
    others = E.nonbg()
    for e in pairs:
        for U in subsets(others):
            vu = E.ports_of(U)
            if proj(E.sol(U + E.gsub + E.gasm, e), vu) != proj(E.sol(U + E.gsub, e), vu):
                return False
    return True


def main():
    claims = []
    Ds, Es, Fs = list(d_family()), list(e_family()), list(f_family())
    tauDE = {"1": "1", "e": "f"}
    tauEF = {"1": "1", "f": "h"}
    gammas = [("k1", "k2"), ("k1",), ("k2",)]

    firsts = []
    for D in Ds:
        for E in Es:
            for g in gammas:
                for t in transports(D, E, g, tauDE):
                    if faithful(t, D, E, ("1", "e")):
                        firsts.append((D, E, t))
    seconds = {}
    n_pairs = n_meet = n_bad = n_rej = 0
    for (D, E, t) in firsts:
        S = assembled_source(E, t.active)
        for F in Fs:
            k = (E.key(), t.active, F.key())
            if k not in seconds:
                seconds[k] = [t2 for t2 in transports(S, F, ("m",), tauEF)
                              if faithful(t2, S, F, ("1", "f"))]
            for t2 in seconds[k]:
                n_pairs += 1
                ok = faithful_any(compose(t, t2, E), D, F, ("1", "e"))
                if condition3(E, t, t2, ("1", "e")):
                    n_meet += 1
                    if not ok:
                        n_bad += 1
                elif not ok:
                    n_rej += 1
    claims.append((f"C1 Derivation 11 with edits, proper active sets and two-port maps: "
                   f"{len(firsts)} faithful first transports, {n_pairs} pairs with a faithful second, "
                   f"{n_meet} meet conditions 1 to 3, {n_bad} composites of those not faithful",
                   n_bad == 0 and n_meet > 0))
    claims.append((f"C2 condition 3 rejects {n_rej} pairs whose composite is not faithful", n_rej > 0))

    # C3: Part 0's class has an object with no identity.
    D = Org(("u1", "u2"), {"a1": ("u1",), "a2": ("u2",)},
            {("a1", "1"): UN["free"], ("a2", "1"): UN["free"]}, {})
    E = Org(("w", "w0"), {"k": ("w",)}, {("k", "1"): UN["free"]}, {})   # w0 in no footprint
    t = T(("k",), {"k": ("a1",)}, {"w": (("u1",), "id"), "w0": (("u2",), "id")}, {"1": "1"})
    S = assembled_source(E, ("k",))                                      # ports: w only
    t_ok = faithful(t, D, E, ("1",)) and no_asm_constraint(E, ("1",))
    any_unit = False
    for i in transports(S, E, ("k",), {"1": "1"}):
        c = compose(t, i, E)
        same = all(apply_any(c.pi[w], dict(zip(("u1", "u2"), v))) ==
                   apply_map(t.pi[w], dict(zip(("u1", "u2"), v)))
                   for w in E.ports for v in itertools.product((0, 1), repeat=2))
        if same:
            any_unit = True
    claims.append(("C3 Part 0's class (draft line 31) contains an organization (no assembly "
                   "background, a port in no footprint) at which no transport from its assembled "
                   "source is a left unit for a faithful arrow into it, so that class is not a "
                   "category", t_ok and not any_unit))

    # C4: between objects, faithful from E (own partition) iff faithful from E|<Gamma>.
    mism = checked = 0
    for E in Es:
        if not no_asm_constraint(E, ("1", "f")):
            continue
        gam = E.nonbg()
        S = assembled_source(E, gam)
        for F in Fs:
            if not no_asm_constraint(F, ("1", "h")):
                continue
            for t2 in transports(E, F, ("m",), tauEF):
                checked += 1
                if faithful(t2, E, F, ("1", "f")) != faithful(t2, S, F, ("1", "f")):
                    mism += 1
    claims.append((f"C4 between objects, {checked} transports E -> F: faithful from E exactly when "
                   f"faithful from E|<Gamma> ({mism} mismatches)", mism == 0 and checked > 0))

    ok = True
    for text, holds in claims:
        print(("HOLDS " if holds else "FAILS ") + text)
        ok = ok and holds
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
