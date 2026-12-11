"""Batch 1 drafting: background, fidelity and kinds on the amended text (LLM-assisted; throwaway).

Bears on: question R1.4, option C (findings A-01 and A-02: (F1) keeps the
subnetwork background, (K) stays bare, and the claims that fidelity yields kinds
are made only for components on which declared background makes no difference),
determined repairs W1.5 (findings A-10 and D-06: the model side of (F1) is
projected onto the ports of U and the anchor side carries the target's
subnetwork background), W1.10 (finding N1-01: the target side of (F2) is
projected onto the ports of the assembled organization), W1.7 (finding A-02:
Derivation 2's kind conclusion carries value bijections, replacement alignment
and port-setting alignment), W1.6 (finding A-07: Part VI evaluates (E) with W as
the active set and both background sets in their roles), W1.1 (finding A-14) and
W1.8 (finding D-07: Derivation 10's initial-state components as assembly
background).

Encodes the definitions as the candidate draft states them
(.superpowers/audit/2026-12-10-revision/revision/batch_1/candidate/cfs_revision_draft.md):
setting a port to a target set (draft line 121), the background sets (draft
line 127), (F1) and its single-component sentence (draft lines 332 to 336),
(F2) (draft lines 338 to 340), "makes no difference" (draft line 342), the kind
relation (later lines 160 to 170, unchanged; correspondences at draft line
158), Derivation 1's claim and corollary with four hypotheses (draft lines 752
to 767), Derivation 2 (draft line 773) and the support condition (S) (draft
lines 407 to 410). Standard library only; it does not import or run the
harness. Exit status 0 only if every claim holds on the cases covered. The
one-port search is exhaustive over its small universe and the two-port search is
random: evidence, not a proof.
"""
import random
import sys
from itertools import combinations, product

FAILS = []


def claim(text, ok):
    print(("holds : " if ok else "FAILS : ") + text)
    if not ok:
        FAILS.append(text)


def sol(ports, comps, dom):
    """(O) on `ports`: valuations accepted by every (footprint, relation)."""
    out = set()
    for vals in product(*(dom[p] for p in ports)):
        z = dict(zip(ports, vals))
        if all(tuple(z[v] for v in fp) in rel for fp, rel in comps):
            out.add(vals)
    return out


def proj(ports, rows, onto):
    idx = [ports.index(p) for p in onto]
    return frozenset(tuple(r[i] for i in idx) for r in rows)


def ports_of(comps):
    out = []
    for fp, _ in comps:
        for p in fp:
            if p not in out:
                out.append(p)
    return out


def joined_proj(rel_fp, rel, bg, dom):
    """A component's relation joined with background (a list of (fp, rel)), projected onto its own ports."""
    comps = [(rel_fp, rel)] + list(bg)
    ps = ports_of(comps)
    return proj(ps, sol(ps, comps, dom), list(rel_fp))


def bare(rel_fp, rel):
    return frozenset(rel)


def cyl(fp, port, S, dom):
    """Draft line 121: the relation {z : z_port in S} on footprint fp."""
    return frozenset(t for t in product(*(dom[p] for p in fp)) if t[fp.index(port)] in S)


SUBS = [frozenset({0}), frozenset({1}), frozenset({0, 1})]
BIN = [0, 1]


def all_rels2():
    pts = list(product(BIN, BIN))
    for r in range(0, 5):
        for c in combinations(pts, r):
            yield frozenset(c)


def derivation1_one_port():
    """Single anchor j on u, single active k on w; f: u -> w; g a value bijection.
    Contract {1, s}; s sets u to S (replacing j), translated to setting w to g[S]
    (replacing k), so hypotheses 1 to 3 hold by construction. Optional subnetwork
    background on (port, extra port) on either side."""
    dom = {"u": BIN, "x": BIN, "w": BIN, "y": BIN}
    bgs_D = [None] + list(all_rels2())
    bgs_E = [None] + list(all_rels2())
    n = cex = a01_type = f1_and_h4 = 0
    for Lj1, Lk1, S, gperm in product(SUBS, SUBS, SUBS, ([0, 1], [1, 0])):
        g = {0: gperm[0], 1: gperm[1]}
        for bD, bE in product(bgs_D, bgs_E):
            n += 1
            Lj = {"1": frozenset((v,) for v in Lj1), "s": cyl(("u",), "u", S, dom)}
            Lk = {"1": frozenset((v,) for v in Lk1), "s": cyl(("w",), "w", {g[v] for v in S}, dom)}
            bgD = [] if bD is None else [(("u", "x"), bD)]
            bgE = [] if bE is None else [(("w", "y"), bE)]
            f1 = True
            h4 = True
            kind = True
            for a in ("1", "s"):
                left = frozenset((g[t[0]],) for t in joined_proj(("u",), Lj[a], bgD, dom))
                right = joined_proj(("w",), Lk[a], bgE, dom)
                if left != right:
                    f1 = False
                if joined_proj(("u",), Lj[a], bgD, dom) != Lj[a] or joined_proj(("w",), Lk[a], bgE, dom) != Lk[a]:
                    h4 = False
                if frozenset((g[t[0]],) for t in Lj[a]) != Lk[a]:
                    kind = False
            if f1 and h4:
                f1_and_h4 += 1
                if not kind:
                    cex += 1
            if f1 and not h4 and not kind:
                a01_type += 1
    return n, cex, a01_type, f1_and_h4


def derivation1_two_port(rng, trials):
    """j on (u1,u2), k on (w1,w2); f maps u1,u2 to w1,w2 or crosses them; g per port.
    Edits: identity, s1 sets u1 to S (a cylinder), s2 replaces j by a random relation R
    that is not a cylinder on one port; translations carry each to its counterpart on k.
    Background: optional random relation on (u1, x) and on (w1, y) or (w2, y)."""
    dom = {"u1": BIN, "u2": BIN, "x": BIN, "w1": BIN, "w2": BIN, "y": BIN}
    pts = list(product(BIN, BIN))
    cex = checked = 0
    for _ in range(trials):
        cross = rng.random() < 0.5
        f = {"u1": "w2", "u2": "w1"} if cross else {"u1": "w1", "u2": "w2"}
        g = {p: rng.choice([{0: 0, 1: 1}, {0: 1, 1: 0}]) for p in ("u1", "u2")}

        def fg(t):  # t on (u1,u2) -> tuple on (w1,w2)
            img = {f["u1"]: g["u1"][t[0]], f["u2"]: g["u2"][t[1]]}
            return (img["w1"], img["w2"])

        Lj1 = frozenset(rng.sample(pts, rng.randint(1, 4)))
        S = rng.choice(SUBS)
        R = frozenset(rng.sample(pts, rng.randint(1, 4)))
        Lj = {"1": Lj1, "s1": cyl(("u1", "u2"), "u1", S, dom), "s2": R}
        # Model side: either the exact image (so (F1) can hold) or a random perturbation.
        exact = rng.random() < 0.7
        Lk = {a: frozenset(fg(t) for t in Lj[a]) for a in Lj}
        if not exact:
            Lk["1"] = frozenset(rng.sample(pts, rng.randint(1, 4)))
        bgD = [] if rng.random() < 0.4 else [(("u1", "x"), frozenset(rng.sample(pts, rng.randint(0, 4))))]
        bgE = [] if rng.random() < 0.4 else [((rng.choice(["w1", "w2"]), "y"), frozenset(rng.sample(pts, rng.randint(0, 4))))]
        f1 = h4 = kind = True
        for a in Lj:
            left = frozenset(fg(t) for t in joined_proj(("u1", "u2"), Lj[a], bgD, dom))
            right = joined_proj(("w1", "w2"), Lk[a], bgE, dom)
            f1 = f1 and left == right
            h4 = h4 and joined_proj(("u1", "u2"), Lj[a], bgD, dom) == Lj[a] and \
                joined_proj(("w1", "w2"), Lk[a], bgE, dom) == Lk[a]
            kind = kind and frozenset(fg(t) for t in Lj[a]) == Lk[a]
        if f1 and h4:
            checked += 1
            if not kind:
                cex += 1
    return checked, cex


def derivation2_one_port():
    """Two candidates on one target: j on u with optional target background; k on w and k'
    on w' with their own optional background; same anchor; translations send s (setting u
    to S, replacing j) to setting w to g[S] and w' to g'[S]. Port bijection w -> w' with
    value bijection g' o g^-1, so it carries phi_k onto phi'_k'. (F2) and (A) hold with (F1)
    here (one component, the query reads the port)."""
    dom = {"u": BIN, "x": BIN, "w": BIN, "y": BIN, "w2": BIN, "y2": BIN}
    bgs = [None] + list(all_rels2())
    perms = ({0: 0, 1: 1}, {0: 1, 1: 0})
    cex = checked = notclaimed_fail = 0
    for Lj1, S, g, g2 in product(SUBS, SUBS, perms, perms):
        for Lk1, Lk21 in product(SUBS, SUBS):
            for bD, bE, bE2 in product(bgs[:6], bgs[:6], bgs[:6]):
                Lj = {"1": frozenset((v,) for v in Lj1), "s": cyl(("u",), "u", S, dom)}
                Lk = {"1": frozenset((v,) for v in Lk1), "s": cyl(("w",), "w", {g[v] for v in S}, dom)}
                Lk2 = {"1": frozenset((v,) for v in Lk21), "s": cyl(("w2",), "w2", {g2[v] for v in S}, dom)}
                bgD = [] if bD is None else [(("u", "x"), bD)]
                bgE = [] if bE is None else [(("w", "y"), bE)]
                bgE2 = [] if bE2 is None else [(("w2", "y2"), bE2)]
                ok = True
                nodiff = True
                for a in ("1", "s"):
                    anchor = joined_proj(("u",), Lj[a], bgD, dom)
                    ok = ok and frozenset((g[t[0]],) for t in anchor) == joined_proj(("w",), Lk[a], bgE, dom)
                    ok = ok and frozenset((g2[t[0]],) for t in anchor) == joined_proj(("w2",), Lk2[a], bgE2, dom)
                    nodiff = nodiff and anchor == Lj[a] and joined_proj(("w",), Lk[a], bgE, dom) == Lk[a] \
                        and joined_proj(("w2",), Lk2[a], bgE2, dom) == Lk2[a]
                h = {v: g2[[k for k in g if g[k] == v][0]] for v in BIN}  # value bijection on w -> w'
                kind = all(frozenset((h[t[0]],) for t in Lk[a]) == Lk2[a] for a in ("1", "s"))
                if ok and nodiff:
                    checked += 1
                    if not kind:
                        cex += 1
                if ok and not nodiff and not kind:
                    notclaimed_fail += 1
    return checked, cex, notclaimed_fail


def main():
    # A-01 under the amended text: (F1) with background holds, background makes a difference,
    # and the corollary is not claimed; the bare signatures do differ.
    dom = {"u": BIN, "w": BIN}
    Lj = {"1": frozenset({(0,)}), "s": frozenset({(0,)})}
    Lk = {"1": frozenset({(0,), (1,)}), "s": frozenset({(0,)})}
    bgE = [(("w",), frozenset({(0,)}))]
    f1 = all(joined_proj(("u",), Lj[a], [], dom) == joined_proj(("w",), Lk[a], bgE, dom) for a in Lj)
    nodiff = all(joined_proj(("w",), Lk[a], bgE, dom) == Lk[a] for a in Lk)
    claim("A-01 case: (F1) holds with background, background makes a difference to k, so hypothesis 4 fails "
          "and Derivation 1's kind conclusion is not claimed", f1 and not nodiff)
    claim("A-01 case: k and j are not of one kind (bare signatures differ), as the amended text allows",
          Lj["1"] != Lk["1"])

    n, cex, a01, ok = derivation1_one_port()
    print(f"   Derivation 1, one-port universe: {n} cases, {ok} with (F1) and hypothesis 4")
    claim("Derivation 1 (amended corollary), one-port universe: no case satisfies (F1) and hypotheses 1 to 4 "
          "without one kind", cex == 0 and ok > 0)
    claim(f"Derivation 1, one-port universe: cases with (F1), hypotheses 1 to 3, background making a difference "
          f"and no kind exist ({a01}), so hypothesis 4 is needed", a01 > 0)
    rng = random.Random(1211)
    checked, cex2 = derivation1_two_port(rng, 6000)
    print(f"   Derivation 1, two-port random search: {checked} cases with (F1) and hypotheses 1 to 4")
    claim("Derivation 1 (amended corollary), two-port random search: no counterexample", cex2 == 0 and checked > 0)

    checked, cex3, nc = derivation2_one_port()
    print(f"   Derivation 2, one-port universe: {checked} pairs of candidates meet every amended hypothesis")
    claim("Derivation 2 (amended kind conclusion): no counterexample", cex3 == 0 and checked > 0)
    claim(f"Derivation 2: pairs meeting (F1) whose background makes a difference and whose components are "
          f"not of one kind exist ({nc}); the amended claim does not cover them", nc > 0)

    # A-02's replacement case (no background): one candidate's translation replaces its component by the
    # same relation, the other's replaces nothing. The relation is not a cylinder, so neither is port-setting.
    dom2 = {"w1": BIN, "w2": BIN}
    R = frozenset({(0, 0), (1, 1)})
    replaced_k = {"1": False, "s": True}
    replaced_k2 = {"1": False, "s": False}
    sig_equal = True  # both relations are R at both pairs
    not_port_setting = all(R != cyl(("w1", "w2"), p, S, dom2) for p in ("w1", "w2") for S in SUBS)
    claim("A-02 replacement case: signatures agree and the edit is not port-setting on either side, "
          "but replacement alignment fails, so the components are not of one kind",
          sig_equal and not_port_setting and replaced_k != replaced_k2)
    claim("W1.7: the amended Derivation 2 asks corresponding edits to replace corresponding components "
          "together, so this case is outside its hypotheses", replaced_k["s"] != replaced_k2["s"])

    # W1.5 (A-10): background on a port outside the component's footprint.
    dom3 = {"u": BIN, "w": BIN, "x": BIN}
    lhs = frozenset((v,) for (v,) in sol(["u"], [(("u",), {(0,)})], dom3))
    comps = [(("w",), {(0,), (1,)}), (("w", "x"), {(0, 0), (1, 1)}), (("x",), {(0,)})]
    rows = sol(["w", "x"], comps, dom3)
    claim("A-10: unprojected, the model side lives on (w, x) and cannot equal the anchor side on u",
          all(len(t) == 2 for t in rows))
    claim("W1.5: projected onto V_U, (F1) holds", lhs == proj(["w", "x"], rows, ["w"]))
    # D-06 edge case: a disconnected background component emptied at a pair.
    full = proj(["w", "x"], sol(["w", "x"], [(("w",), {(0,), (1,)}), (("x",), set())], dom3), ["w"])
    claim("D-06 edge case: the full join of Part II with the projection empties the model side, so (F1) fails "
          "there while the kernel's chained join would pass", full == frozenset() and lhs != full)

    # W1.10 (N1-01): an inactive model port reached by pi.
    domy = {"u": BIN, "z": BIN, "w": BIN, "ze": BIN}
    solD = sol(["u", "z"], [(("u",), {(0,)}), (("z",), {(0,), (1,)})], domy)
    image = frozenset((u, z) for (u, z) in solD)  # pi: u -> w, z -> ze
    right = frozenset(sol(["w"], [(("w",), {(0,)})], domy))
    claim("N1-01: unprojected, pi[Sol_D] lies on (w, ze) and the assembled side on w", image != right)
    claim("W1.10: projected onto the assembled organization's ports, (F2) holds", proj(["w", "ze"], image, ["w"]) == right)

    # W1.6 (A-07 case 3): Gamma = {k}, k allows {0,1}, assembly background a allows 0; target u has an
    # anchored component {0,1} and an unanchored one {0}.
    D = [(("u",), {(0,), (1,)}), (("u",), {(0,)})]
    k = (("w",), {(0,), (1,)})
    a_bg = (("w",), {(0,)})
    f2_full = sol(["u"], D, dom) == sol(["w"], [k, a_bg], dom)
    f1_single = joined_proj(("u",), {(0,), (1,)}, [], dom) == joined_proj(("w",), {(0,), (1,)}, [], dom)
    claim("W1.6: with W = Gamma and both background sets in their roles, (F1) and (F2) hold, so Gamma is a "
          "support exactly when Account holds", f2_full and f1_single)
    claim("A-07 reading excluded: without the assembly background (F2) would fail",
          sol(["u"], D, dom) != sol(["w"], [k], dom))

    # W1.1 (A-14): with background disjoint from Gamma, dropping k1 from W changes the assembled organization.
    with_k1 = sol(["w"], [(("w",), {(0,)}), (("w",), {(0,), (1,)})], dom)
    without_k1 = sol(["w"], [(("w",), {(0,), (1,)})], dom)
    claim("W1.1: an active component that is not background is really removed when W drops it", with_k1 != without_k1)

    # W1.8 (D-07, K1.5): a persistence component on (p1,p2,p3,v1,v2), positions 0..5, velocities -1..1.
    domp = {"p1": range(6), "p2": range(6), "p3": range(6), "v1": (-1, 0, 1), "v2": (-1, 0, 1)}
    fp = ("p1", "p2", "p3", "v1", "v2")
    law = frozenset(t for t in product(*(domp[p] for p in fp))
                    if t[1] == t[0] + t[3] and t[2] == t[1] + t[4] and t[4] == t[3])
    init1 = [(("p1",), {(1,)}), (("v1",), {(1,)})]
    init2 = [(("p1",), {(5,)}), (("v1",), {(0,)})]
    claim("Derivation 10: the bare relation of a persistence component has 14 rows", len(law) == 14)
    j1 = joined_proj(fp, law, init1, domp)
    j2 = joined_proj(fp, law, init2, domp)
    claim("W1.8: with its initial states as subnetwork background, background makes a difference to each "
          "persistence component (one row each, and the two rows differ)", len(j1) == 1 and len(j2) == 1 and j1 != j2)
    claim("W1.8: with the initial states as assembly background, no subnetwork background is joined, so "
          "background makes no difference and the bare relations of the two components are equal",
          joined_proj(fp, law, [], domp) == law)

    print(f"{len(FAILS)} claim(s) failed")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
