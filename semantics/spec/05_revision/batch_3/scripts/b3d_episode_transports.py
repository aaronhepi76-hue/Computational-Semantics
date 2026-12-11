#!/usr/bin/env python3
# LLM-assisted. Batch 3 of the CFS revision (transports), drafting file 03_amendments.md.
#
# Bears on: finding N3-04 (carried item 4: Derivation 10's closing claim); question R3.7,
# option A, as ruling 2 of batch 3 requires it to be checked; repair W3.7 (amendments
# 3.19 to 3.21); and, as evidence for the owner only, question R3.2, option A
# (amendment 3.04).
#
# Encodes the definitions as the candidate draft
# (.superpowers/audit/2026-12-10-revision/revision/batch_3/candidate/cfs_revision_draft.md)
# states them:
#   - organizations, components, footprints, solution sets (draft lines 111 to 121);
#   - declared background and restriction (draft lines 127 and 129);
#   - a transport with anchors outside the source's declared background, exposed ports,
#     port-by-port maps (draft line 246, amendment 3.02);
#   - (F1) with the projection onto V_U (draft line 334) and (F2) on the ports of the
#     assembled active organization (draft lines 338 and 340), with tau(1) = 1 and
#     tau(a2 a1) = tau(a2) tau(a1);
#   - the induced query, (A) and the block witness of non-circular dependence (draft
#     lines 348 to 354);
#   - the assembled source of a second transport, which counts both background sets in
#     every check (draft line 252, amendment 3.04), and condition 3 of Derivation 11 with
#     P(U) the exposed ports of the second transport's anchors (draft lines 855 to 861);
#   - Derivation 10: P (draft line 835, amendment 3.19: an occluded cell shows as empty
#     at every step), S_1 and t_1 (draft line 841, amendment 3.20: an occlusion is
#     translated into the readout edit that shows the cell as empty at every step), and
#     the transport r from S_1 to the content organization Q (draft line 843,
#     amendment 3.21).
#
# Modelling choices the draft does not fix, stated so that a reader can judge them:
#   - velocities take values -1, 0 and 1; positions take values 0 to 5 (the bounded line),
#     so a transition that would leave the line has no solution;
#   - each continuity (persistence) component carries x(s+1) = x(s) + v(s) and
#     v(s+1) = v(s) for s = 1, 2; each initial-state component fixes x(1) and v(1);
#   - P's sensory field is one component whose footprint is every position port and the
#     three occupancy ports, with occ(s) = {x1(s), x2(s)} minus occluded cells; S_1 and Q
#     have a readout of the same form;
#   - an edit is represented by its effect: overrides of a continuity rule at a step
#     ("displace" sets x(s), "set velocity" sets v(s), from that step on), overrides of an
#     initial state (a displacement or velocity edit at step 1), and a set of occluded
#     cells; the composite of two edits merges their effects, the later winning where both
#     override one port at one step. t_1 translates a step-1 displacement or velocity
#     edit into the same change of S_1's initial-state component (the draft states the
#     translation only for later steps);
#   - the extended contract is the baseline, every single edit and every composite of two
#     single edits, at one boundary, minus the pairs at which P has no solution; the swap
#     edit is left out, since the contracts of t_0 and t_1 are made of displacements,
#     velocity changes and occlusions (draft line 837).
# A plain run takes about 65 seconds. Prints one line per claim; exits 0 only if every claim
# holds. A finite check, not a proof.

import itertools
import sys

STEPS = (1, 2, 3)
POS = range(6)
VEL = (-1, 0, 1)
THINGS = (1, 2)


def dom(port):
    kind = port.split("_")[-2][0]
    return POS if kind == "x" else VEL


# ---------------------------------------------------------------- ports and components

def pname(prefix, kind, i, s):
    return f"{prefix}{kind}{i}_{s}"


def occ(prefix, s):
    return f"{prefix}occ_{s}"


class Org:
    def __init__(self, prefix, comps, active, gsub=(), gasm=()):
        self.prefix = prefix
        self.comps = comps            # name -> (role, thing or None)
        self.active = tuple(active)
        self.gsub = tuple(gsub)
        self.gasm = tuple(gasm)

    def footprint(self, name):
        role, i = self.comps[name]
        p = self.prefix
        if role == "cont":
            return [pname(p, k, i, s) for s in STEPS for k in ("x", "v")]
        if role == "init":
            return [pname(p, "x", i, 1), pname(p, "v", i, 1)]
        if role == "read":
            return [pname(p, "x", j, s) for j in THINGS for s in STEPS] + [occ(p, s) for s in STEPS]
        raise ValueError(role)

    def ports_of(self, names):
        out = []
        for n in names:
            for q in self.footprint(n):
                if q not in out:
                    out.append(q)
        return out


# An edit (effect): (cont overrides thing 1, thing 2, init overrides thing 1, thing 2,
# occluded cells). Overrides are frozensets of ((kind, step), value).
IDENT = (frozenset(), frozenset(), frozenset(), frozenset(), frozenset())


def merge_over(first, second):
    d = dict(first)
    d.update(dict(second))
    return frozenset(d.items())


def compose(a2, a1):
    """a2 after a1."""
    return tuple(merge_over(a1[k], a2[k]) for k in range(4)) + (a1[4] | a2[4],)


def single_edits():
    out = []
    for i in THINGS:
        for s in STEPS:
            for c in POS:
                out.append(("disp", i, s, c))
            for v in VEL:
                out.append(("vel", i, s, v))
    for c in POS:
        out.append(("occ", c))
    return out


def effect(e):
    eff = [set(), set(), set(), set(), set()]
    if e[0] in ("disp", "vel"):
        _, i, s, val = e
        kind = "x" if e[0] == "disp" else "v"
        slot = (2 + i - 1) if s == 1 else (i - 1)
        eff[slot].add(((kind, s), val))
    else:
        eff[4].add(e[1])
    return tuple(frozenset(x) for x in eff)


def relation_atoms(org, name, a):
    """Atoms (ports, predicate) of the relation of component `name` under edit a."""
    role, i = org.comps[name]
    p = org.prefix
    atoms = []
    if role == "cont":
        over = dict(a[i - 1])
        for s in (2, 3):
            xs, xp, vp, vs = (pname(p, "x", i, s), pname(p, "x", i, s - 1),
                              pname(p, "v", i, s - 1), pname(p, "v", i, s))
            if ("x", s) in over:
                c = over[("x", s)]
                atoms.append(((xs,), lambda z, xs=xs, c=c: z[xs] == c))
            else:
                atoms.append(((xs, xp, vp), lambda z, xs=xs, xp=xp, vp=vp: z[xs] == z[xp] + z[vp]))
            if ("v", s) in over:
                v = over[("v", s)]
                atoms.append(((vs,), lambda z, vs=vs, v=v: z[vs] == v))
            else:
                atoms.append(((vs, pname(p, "v", i, s - 1)),
                              lambda z, vs=vs, vq=pname(p, "v", i, s - 1): z[vs] == z[vq]))
        # an override at step 1 of the continuity rule does not arise (step-1 edits go to
        # the initial-state component)
    elif role == "init":
        over = dict(a[2 + i - 1])
        x0, v0 = (1, 1) if i == 1 else (5, 0)
        x0 = over.get(("x", 1), x0)
        v0 = over.get(("v", 1), v0)
        xp, vp = pname(p, "x", i, 1), pname(p, "v", i, 1)
        atoms.append(((xp,), lambda z, xp=xp, x0=x0: z[xp] == x0))
        atoms.append(((vp,), lambda z, vp=vp, v0=v0: z[vp] == v0))
    elif role == "read":
        blank = a[4]
        for s in STEPS:
            xs = (pname(p, "x", 1, s), pname(p, "x", 2, s))
            o = occ(p, s)
            atoms.append((xs + (o,), lambda z, xs=xs, blank=blank:
                          frozenset({z[xs[0]], z[xs[1]]}) - blank))
    return atoms


def sol(org, names, a):
    """Sol of the listed components under edit a, as a set of frozenset(port, value)."""
    ports = org.ports_of(names)
    occ_ports = [q for q in ports if "occ_" in q]
    free = [q for q in ports if q not in occ_ports]
    atoms = []
    for n in names:
        atoms.extend(relation_atoms(org, n, a))
    plain = [(ps, f) for ps, f in atoms if not any("occ_" in q for q in ps)]
    reads = [(ps, f) for ps, f in atoms if any("occ_" in q for q in ps)]
    out = set()

    def bt(k, z):
        if k == len(free):
            zz = dict(z)
            for o in occ_ports:
                vals = {f(zz) for ps, f in reads if ps[-1] == o}
                if len(vals) != 1:
                    return
                zz[o] = vals.pop()
            out.add(frozenset(zz.items()))
            return
        q = free[k]
        for val in dom(q):
            z[q] = val
            ok = True
            for ps, f in plain:
                if q in ps and all(x in z for x in ps):
                    if not f(z):
                        ok = False
                        break
            if ok:
                bt(k + 1, z)
            del z[q]

    bt(0, {})
    return out


def proj(solset, ports):
    return {tuple(dict(s)[q] for q in ports) for s in solset}


# ---------------------------------------------------------------- transports

class Transport:
    def __init__(self, src, tgt, lam, rename, tau):
        self.src, self.tgt, self.lam = src, tgt, lam
        self.rename = rename  # target port -> source port (each pi_w copies one port)
        self.tau = tau        # edit effect -> edit effect

    def exposed(self, k):
        return self.src.ports_of(self.lam[k])


def well_formed(t):
    src, tgt = t.src, t.tgt
    bg = set(src.gsub) | set(src.gasm)
    for k in tgt.active:
        anc = t.lam[k]
        if not anc or any(x in bg for x in anc) or any(x not in src.comps for x in anc):
            return False
        ex = set(t.exposed(k))
        anc_ports = set(src.ports_of(anc))
        rest = [n for n in src.comps if n not in anc]
        shared = anc_ports & set(src.ports_of(rest))
        if not shared <= ex:  # exposure-complete (draft line 246)
            return False
        for w in tgt.footprint(k):
            if t.rename[w] not in ex:
                return False
    return True


def image(t, solset, ports):
    return {tuple(dict(s)[t.rename[w]] for w in ports) for s in solset}


def f1_at(t, a, src_view=None):
    """(F1) at every nonempty set of active components; src_view gives the components a
    restriction of the source retains besides the anchors (default: its subnetwork
    background)."""
    src, tgt = t.src, t.tgt
    extra = src.gsub if src_view is None else src_view
    for r in range(1, len(tgt.active) + 1):
        for U in itertools.combinations(tgt.active, r):
            anc = []
            for k in U:
                for x in t.lam[k]:
                    if x not in anc:
                        anc.append(x)
            left_sol = sol(src, tuple(anc) + tuple(extra), a)
            vu = tgt.ports_of(U)
            left = image(t, left_sol, vu)
            right = proj(sol(tgt, U + tgt.gsub, t.tau(a)), vu)
            if left != right:
                return False
    return True


def f2_at(t, a):
    src, tgt = t.src, t.tgt
    names = tgt.active + tgt.gsub + tgt.gasm
    vg = tgt.ports_of(names)
    left = image(t, sol(src, tuple(src.comps), a), vg)
    right = proj(sol(tgt, names, t.tau(a)), vg)
    return left == right


def tau_hom(t, edits_set):
    if t.tau(IDENT) != IDENT:
        return False
    for a1 in edits_set:
        for a2 in edits_set:
            c = compose(a2, a1)
            if c in edits_set and t.tau(c) != compose(t.tau(a2), t.tau(a1)):
                return False
    return True


# ---------------------------------------------------------------- the episode

def build():
    P = Org("p_", {"cont1": ("cont", 1), "cont2": ("cont", 2), "init1": ("init", 1),
                   "init2": ("init", 2), "sense": ("read", None)},
            active=(), gsub=(), gasm=())  # P declares no background (draft line 835)
    S1 = Org("s_", {"pers1": ("cont", 1), "pers2": ("cont", 2), "init1": ("init", 1),
                    "init2": ("init", 2), "read": ("read", None)},
             active=("pers1", "pers2"), gsub=(), gasm=("init1", "init2", "read"))
    Q = Org("q_", {"cq1": ("cont", 1), "cq2": ("cont", 2), "iq1": ("init", 1),
                   "iq2": ("init", 2), "rq": ("read", None)},
            active=("cq1", "cq2"), gsub=(), gasm=("iq1", "iq2", "rq"))

    def rn(prefix_from, prefix_to, org_to):
        allp = org_to.ports_of(tuple(org_to.comps))
        return {w: prefix_from + w[len(prefix_to):] for w in allp}

    ident_tau = lambda a: a
    t1 = Transport(P, S1, {"pers1": ("cont1",), "pers2": ("cont2",)}, rn("p_", "s_", S1), ident_tau)
    r = Transport(S1, Q, {"cq1": ("pers1",), "cq2": ("pers2",)}, rn("s_", "q_", Q), ident_tau)
    tQ = Transport(P, Q, {"cq1": ("cont1",), "cq2": ("cont2",)}, rn("p_", "q_", Q), ident_tau)
    return P, S1, Q, t1, r, tQ


def occupancy_run(org, a):
    s = sol(org, tuple(org.comps), a)
    return [sorted({tuple(sorted(dict(z)[occ(org.prefix, st)])) for z in s}) for st in STEPS]


def main():
    claims = []
    P, S1, Q, t1, r, tQ = build()

    singles = [effect(e) for e in single_edits()]
    universe = {IDENT}
    universe.update(singles)
    for a1 in singles:
        for a2 in singles:
            universe.add(compose(a2, a1))
    C_ext = sorted((a for a in universe if sol(P, tuple(P.comps), a)), key=repr)
    excluded = len(universe) - len(C_ext)
    claims.append((f"extended contract: {len(C_ext)} on-line pairs (baseline, single edits and "
                   f"composites of two), {excluded} excluded as leaving the line", len(C_ext) > 60))

    # stated runs (draft line 841), with an occlusion hiding its cell at every step
    occ2 = effect(("occ", 2))
    vel0 = effect(("vel", 1, 2, 0))
    run_alone = occupancy_run(P, occ2)
    run_comp = occupancy_run(P, compose(occ2, vel0))
    claims.append(("P unedited runs {1,5},{2,5},{3,5}",
                   occupancy_run(P, IDENT) == [[(1, 5)], [(2, 5)], [(3, 5)]]))
    claims.append(("P under the occlusion of cell 2 runs {1,5},{5},{3,5} and under it composed "
                   "with the first thing's velocity set to zero at step 2 runs {1,5},{5},{5}",
                   run_alone == [[(1, 5)], [(5,)], [(3, 5)]] and run_comp == [[(1, 5)], [(5,)], [(5,)]]))

    # t_1 (amendment 3.20) is well formed and faithful on the extended contract
    claims.append(("t_1 is well formed: anchors outside P's background, exposure-complete, each "
                   "port of S_1 computed from exposed ports", well_formed(t1)))
    bad = [a for a in C_ext if not (f1_at(t1, a) and f2_at(t1, a))]
    claims.append((f"t_1 satisfies (F1) and (F2) at all {len(C_ext)} pairs of the extended "
                   f"contract, occlusions translated into the readout edit at every step",
                   not bad))
    claims.append(("t_1's edit translation keeps the identity and composition on the extended "
                   "contract", tau_hom(t1, set(C_ext))))

    # without the occlusion translation, t_1 fails (F2) at the occlusion pairs (W3.7 (c))
    t1_noocc = Transport(P, S1, t1.lam, t1.rename,
                         lambda a: a[:4] + (frozenset(),))
    claims.append(("a t_1 that leaves occlusions untranslated fails (F2) at the occlusion of cell 2",
                   not f2_at(t1_noocc, occ2)))

    # (A) and the block witness for S_1's account and for Q's account
    def ans_P(a):
        return occupancy_run(P, a)

    def ans(org, a):
        return occupancy_run(org, a)

    claims.append(("(A): the occupancy query on S_1's assembled organization equals P's at every "
                   "pair of the extended contract",
                   all(ans(S1, t1.tau(a)) == ans_P(a) for a in C_ext)))
    witness = effect(("vel", 1, 2, 0))
    claims.append(("block witness: the velocity edit at step 2 replaces only a persistence "
                   "component, no component assigning an occupancy port, and changes the answer",
                   witness in C_ext and ans_P(witness) != ans_P(IDENT)))

    # C_o and r (amendment 3.21; ruling 2 of batch 3)
    C_o = sorted({t1.tau(a) for a in C_ext}, key=repr)
    claims.append(("r is well formed: anchors are S_1's persistence components, outside its "
                   "declared background, all their ports exposed", well_formed(r)))
    bad_r = [a for a in C_o if not (f1_at(r, a) and f2_at(r, a))]
    claims.append((f"r is faithful on C_o: (F1) and (F2) hold at all {len(C_o)} pairs to which "
                   f"t_1 translates the extended contract", not bad_r))
    claims.append(("r's translation keeps the identity and composition on C_o, so the "
                   "interpretation it defines preserves them", tau_hom(r, set(C_o))))

    # the candidate making up the content: t_Q faithful, (A) holds, block witness exists
    bad_q = [a for a in C_ext if not (f1_at(tQ, a) and f2_at(tQ, a))]
    claims.append(("t_Q (t_1 with each part of S_1 replaced by its counterpart in Q) is well "
                   "formed and faithful on the extended contract",
                   well_formed(tQ) and not bad_q))
    claims.append(("(A) holds for Q's candidate: its occupancy query equals P's at every pair",
                   all(ans(Q, tQ.tau(a)) == ans_P(a) for a in C_ext)))

    # Evidence on R3.2, option A (amendment 3.04), not a claim of Derivation 10: S_1's
    # assembly background (initial states, readout) constrains its persistence
    # components, so S_1 is not an object of the category of draft line 863, r read as a
    # second transport after t_1 (from S_1's assembled organization, both background sets
    # in every check) fails (F1), and condition 3 fails for (t_1, r).
    both = S1.gsub + S1.gasm
    claims.append(("evidence for R3.2: S_1's assembly background constrains a persistence "
                   "component (joining it changes the component's solutions on its ports)",
                   proj(sol(S1, ("pers1",) + both, IDENT), S1.ports_of(("pers1",)))
                   != proj(sol(S1, ("pers1",), IDENT), S1.ports_of(("pers1",)))))
    claims.append(("evidence for R3.2: r read as a second transport after t_1 fails (F1) at the "
                   "baseline, while r as the transport (R) names, from S_1 itself, is faithful",
                   (not f1_at(r, IDENT, src_view=both)) and f1_at(r, IDENT)))
    U = ("cq1",)
    Pu = S1.ports_of(r.lam["cq1"])
    c3 = proj(sol(S1, r.lam["cq1"] + both, IDENT), Pu) == proj(sol(S1, r.lam["cq1"] + S1.gsub, IDENT), Pu)
    claims.append(("evidence for R3.2: condition 3 of Derivation 11 fails for (t_1, r) at U = {cq1}",
                   not c3))

    ok = True
    for text, holds in claims:
        print(("HOLDS " if holds else "FAILS ") + text)
        ok = ok and holds
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
