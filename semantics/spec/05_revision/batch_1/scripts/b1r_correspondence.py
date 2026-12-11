"""Batch 1 repair round: correspondences and their inverses (LLM-assisted; throwaway).

Bears on: finding A-13 (determined repair W1.3), amendment 1.10 as corrected
(a correspondence acts on edits and on boundaries by one-to-one maps; the false
reason that inverses are again correspondences "because each of these
conditions runs both ways" is removed), and amendments 1.26 and 1.27 as
matched to it (hypothesis 3 of Derivation 1 asks tau and sigma to be one-to-one
on the edits and boundaries of C).

Encodes the definition of a correspondence at draft line 158 of the repaired
candidate draft (.superpowers/audit/2026-12-10-revision/revision/batch_1/
candidate/cfs_revision_draft.md): a one-to-one map from C onto C', acting on
edits and on boundaries separately by one-to-one maps, sending the identity
edit to the identity edit, respecting composition (two edits compose exactly
when their images do, and the composite goes to the composite of the images),
and sending an edit to a port-setting edit exactly when the edit is itself
port-setting. Also the definition before the repair (the edit and boundary maps
need not be one-to-one).

Claims checked:
  1. The sceptic's map (sk_b1_portset_corr.py, part B) is not a correspondence
     under the corrected definition, and no correspondence runs either way
     between its two contracts, so the relation "of one kind across" is not
     asymmetric there.
  2. Exhaustively over small abstract contracts (edits 1, e, f; boundaries
     b0, b1; port-setting flags; partial composition tables), the inverse of
     every correspondence is a correspondence and the composite of two is one.
  3. Under the definition before the repair the same enumeration finds maps
     whose inverse is not a correspondence.
  4. The exchange of Derivation 10 (each edit addressed to one thing sent to
     its counterpart for the other, boundaries fixed) is a correspondence of an
     exchange-closed contract with itself, and its own inverse.

Standard library only; it does not import or run the harness. Exit status 0
only if every claim holds. Exhaustive over the small universe stated, so a
proof for that universe only; evidence beyond it.
"""
import sys
from itertools import combinations, permutations, product

FAILS = []


def claim(text, ok):
    print(("holds : " if ok else "FAILS : ") + text)
    if not ok:
        FAILS.append(text)


def edits_of(C):
    return sorted({e for e, _ in C})


def bounds_of(C):
    return sorted({b for _, b in C})


def is_corr(alpha, C, C2, comp, comp2, ps, ps2, one_to_one_parts=True):
    """alpha: dict pair -> pair. comp: dict (a, b) -> composite edit (partial)."""
    if sorted(alpha) != sorted(C) or sorted(alpha.values()) != sorted(C2):
        return False
    if len(set(alpha.values())) != len(C):
        return False
    eA, eB = {}, {}
    for (e, b), (e2, b2) in alpha.items():
        if eA.setdefault(e, e2) != e2 or eB.setdefault(b, b2) != b2:
            return False                      # does not act on edits and boundaries separately
    if one_to_one_parts:
        if len(set(eA.values())) != len(eA) or len(set(eB.values())) != len(eB):
            return False
    if eA.get("1") != "1":
        return False
    E = list(eA)
    for a in E:
        for b in E:
            d1 = (a, b) in comp
            d2 = (eA[a], eA[b]) in comp2
            if d1 != d2:
                return False
            if d1:
                c = comp[(a, b)]
                if c not in eA or eA[c] != comp2[(eA[a], eA[b])]:
                    return False
    if any(ps[a] != ps2[eA[a]] for a in E):
        return False
    return True


def all_maps(C, C2):
    for perm in permutations(C2):
        yield dict(zip(C, perm))


def contracts():
    """Small abstract contracts: pairs over edits {1, e, f} and boundaries {b0, b1},
    containing (1, b0); a port-setting flag per non-identity edit; a composition
    table in which 1 is a unit, each of e and f may compose with itself, and e then f
    may compose, each (if at all) to an edit present."""
    pairs = [(e, b) for e in ("1", "e", "f") for b in ("b0", "b1")]
    rest = [p for p in pairs if p != ("1", "b0")]
    out = []
    for k in range(0, 3):
        for extra in combinations(rest, k):
            C = [("1", "b0")] + list(extra)
            E = edits_of(C)
            non = [e for e in E if e != "1"]
            for flags in product((False, True), repeat=len(non)):
                ps = {"1": False}
                ps.update(dict(zip(non, flags)))
                comp_base = {("1", a): a for a in E}
                comp_base.update({(a, "1"): a for a in E})
                options = [None] + E
                keys = [(a, a) for a in non] + ([("e", "f")] if len(non) == 2 else [])
                for vals in product(options, repeat=len(keys)):
                    comp = dict(comp_base)
                    for key, v in zip(keys, vals):
                        if v is not None:
                            comp[key] = v
                    out.append((tuple(C), ps, comp))
    return out


def main():
    # 1. The sceptic's map.
    C = [("1", "b0"), ("e", "b1")]
    C2 = [("1", "c0"), ("1", "c1")]
    comp = {("1", "1"): "1", ("1", "e"): "e", ("e", "1"): "e", ("e", "e"): "e"}
    comp2 = {("1", "1"): "1"}
    ps, ps2 = {"1": False, "e": False}, {"1": False}
    alpha = {("1", "b0"): ("1", "c0"), ("e", "b1"): ("1", "c1")}
    claim("1: the sceptic's map met the definition before the repair",
          is_corr(alpha, C, C2, comp, comp2, ps, ps2, one_to_one_parts=False))
    claim("1: it is not a correspondence under the corrected definition (its action on edits is not one-to-one)",
          not is_corr(alpha, C, C2, comp, comp2, ps, ps2))
    none_fwd = not any(is_corr(m, C, C2, comp, comp2, ps, ps2) for m in all_maps(C, C2))
    none_bwd = not any(is_corr(m, C2, C, comp2, comp, ps2, ps) for m in all_maps(C2, C))
    claim("1: no correspondence runs from C onto C' or from C' onto C, so being of one kind across a "
          "correspondence holds in neither direction between these contracts and symmetry is not broken",
          none_fwd and none_bwd)

    # 2 and 3. Exhaustive enumeration.
    cs = contracts()
    n_corr = n_inv_bad = n_comp_bad = n_old_bad = 0
    by_size = {}
    for c in cs:
        by_size.setdefault(len(c[0]), []).append(c)
    for size, group in by_size.items():
        for (Ca, psa, compa) in group:
            for (Cb, psb, compb) in group:
                for m in all_maps(list(Ca), list(Cb)):
                    old = is_corr(m, Ca, Cb, compa, compb, psa, psb, one_to_one_parts=False)
                    new = is_corr(m, Ca, Cb, compa, compb, psa, psb)
                    inv = {v: k for k, v in m.items()}
                    if new:
                        n_corr += 1
                        if not is_corr(inv, Cb, Ca, compb, compa, psb, psa):
                            n_inv_bad += 1
                    if old and not is_corr(inv, Cb, Ca, compb, compa, psb, psa, one_to_one_parts=False):
                        n_old_bad += 1
    # composition: within one contract (self-correspondences), all pairs
    for (Ca, psa, compa) in cs:
        selfs = [m for m in all_maps(list(Ca), list(Ca)) if is_corr(m, Ca, Ca, compa, compa, psa, psa)]
        for m1 in selfs:
            for m2 in selfs:
                mc = {k: m2[m1[k]] for k in m1}
                if not is_corr(mc, Ca, Ca, compa, compa, psa, psa):
                    n_comp_bad += 1
    print("   enumeration: %d contracts, %d correspondences under the corrected definition" % (len(cs), n_corr))
    claim("2: the inverse of every correspondence is a correspondence (%d failures)" % n_inv_bad,
          n_corr > 0 and n_inv_bad == 0)
    claim("2: the composite of two self-correspondences is a correspondence (%d failures)" % n_comp_bad,
          n_comp_bad == 0)
    claim("3: under the definition before the repair, %d maps have an inverse that is not one" % n_old_bad,
          n_old_bad > 0)

    # 4. Derivation 10's exchange on an exchange-closed contract.
    C10 = [("1", "b0"), ("d1", "b0"), ("d2", "b0"), ("o", "b0"), ("d1o", "b0"), ("d2o", "b0")]
    ps10 = {"1": False, "d1": True, "d2": True, "o": False, "d1o": True, "d2o": True}
    E10 = edits_of(C10)
    comp10 = {("1", a): a for a in E10}
    comp10.update({(a, "1"): a for a in E10})
    comp10.update({("o", "d1"): "d1o", ("d1", "o"): "d1o", ("o", "d2"): "d2o", ("d2", "o"): "d2o"})
    sw = {"1": "1", "d1": "d2", "d2": "d1", "o": "o", "d1o": "d2o", "d2o": "d1o"}
    ex = {(e, b): (sw[e], b) for e, b in C10}
    claim("4: the exchange of Derivation 10 is a correspondence of the exchange-closed contract with itself, "
          "and its own inverse (displacements of the two things as port-setting edits; occlusion as not)",
          is_corr(ex, C10, C10, comp10, comp10, ps10, ps10) and {v: k for k, v in ex.items()} == ex)
    ps10b = dict(ps10)
    ps10b.update({"d1": False, "d2": False, "d1o": False, "d2o": False})
    claim("4: it remains a correspondence when displacements are changed rules rather than port-setting edits",
          is_corr(ex, C10, C10, comp10, comp10, ps10b, ps10b))

    print("%d claim(s) failed" % len(FAILS))
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
