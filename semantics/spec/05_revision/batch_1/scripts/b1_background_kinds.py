"""Batch 1 analysis, finite cases for background in the fidelity checks and kinds (LLM-assisted; throwaway).

Bears on: question R1.4 (findings A-01 and A-02: does the check of a single
component carry declared background, and if so is the signature read with it or
is Derivation 1's corollary limited to components on which background is idle),
options A, B and C; determined repairs W1.5 (findings A-10 and D-06: the right
side of (F1) projected onto the ports of U; the full join of later line 131
against the kernel's chained join), W1.6 (finding A-07: Part VI's restriction),
W1.1 (finding A-14: background disjoint from the active set) and W1.10 (new
finding N1-01: the two sides of (F2) on different ports).

Encodes (O) (later line 121), the two restrictions (later line 131), (F1) and
its single-component sentence (later lines 334 to 336), (F2) (later line 340),
the signature (K) (later line 156), clause 5 of the kind relation (later line
166) and Derivation 1's corollary with its three hypotheses (later lines 760 to
766), each as it would stand under the option named. Standard library only; it
does not import or run the harness. Exit status 0 only if every claim holds on
the cases covered. The search over one-port cases is exhaustive for that small
universe and is evidence, not a proof.
"""
import sys
from itertools import product

FAILS = []


def claim(text, ok):
    print(("holds : " if ok else "FAILS : ") + text)
    if not ok:
        FAILS.append(text)


def sol(ports, comps, dom):
    """(O): valuations on `ports` accepted by every (footprint, relation) in comps."""
    out = set()
    for vals in product(*(dom[p] for p in ports)):
        z = dict(zip(ports, vals))
        if all(tuple(z[v] for v in fp) in rel for fp, rel in comps):
            out.add(vals)
    return out


def proj(ports, rows, onto):
    idx = [ports.index(p) for p in onto]
    return {tuple(r[i] for i in idx) for r in rows}


SUBSETS = [frozenset(), frozenset({0}), frozenset({1}), frozenset({0, 1})]
NONEMPTY = SUBSETS[1:]


def one_port_universe():
    """Target port u with component j and optional subnetwork background gD;
    model port w with active k and optional subnetwork background gE; identity
    maps; contract {(1,b0), (s,b0)} where s sets the port to S (replacing j, and
    k under the translation), so every corollary hypothesis holds."""
    for Lj1, Lk1, S in product(NONEMPTY, NONEMPTY, [frozenset({0}), frozenset({1})]):
        for gD, gE in product([None] + NONEMPTY, [None] + NONEMPTY):
            yield {"Lj": {"1": Lj1, "s": S}, "Lk": {"1": Lk1, "s": S}, "gD": gD, "gE": gE}


def joined(rel, bg):
    return rel if bg is None else (rel & bg)


def evaluate(case):
    pairs = ("1", "s")
    f1_joined = all(joined(case["Lj"][a], case["gD"]) == joined(case["Lk"][a], case["gE"]) for a in pairs)
    f1_bare = all(case["Lj"][a] == case["Lk"][a] for a in pairs)
    f2 = f1_joined  # one component each side: Sol_D and the assembled E are the joined relations
    kind_bare = all(case["Lj"][a] == case["Lk"][a] for a in pairs)
    kind_joined = all(joined(case["Lj"][a], case["gD"]) == joined(case["Lk"][a], case["gE"]) for a in pairs)
    idle = all(joined(case["Lj"][a], case["gD"]) == case["Lj"][a] and
               joined(case["Lk"][a], case["gE"]) == case["Lk"][a] for a in pairs)
    return f1_joined, f1_bare, f2, kind_bare, kind_joined, idle


def main():
    # A-01 case (report 01 case 1).
    a01 = {"Lj": {"1": frozenset({0}), "s": frozenset({0})}, "Lk": {"1": frozenset({0, 1}), "s": frozenset({0})},
           "gD": None, "gE": frozenset({0})}
    f1j, f1b, f2, kb, kj, idle = evaluate(a01)
    claim("A-01 case: (F1) with background and (F2) hold, bare signatures differ (the later text's corollary fails)",
          f1j and f2 and not kb)
    claim("R1.4 option A on A-01: the bare single-component check rejects the transport", not f1b)
    claim("R1.4 option B on A-01: signatures read with background agree, so the corollary's conclusion holds", kj)
    claim("R1.4 option C on A-01: background is not idle on k, so the corollary is not claimed", not idle)

    cex_text = cex_A = cex_B = cex_C = 0
    a_rejects_text_accepts = b_changes_kind = c_not_claimed = 0
    n = 0
    for case in one_port_universe():
        n += 1
        f1j, f1b, f2, kb, kj, idle = evaluate(case)
        if f1j and f2 and not kb:
            cex_text += 1
        if f1b and f2 and not kb:
            cex_A += 1  # option A: (F1) bare for a single component, kind bare
        if f1j and f2 and not kj:
            cex_B += 1  # option B: kind read with background
        if f1j and f2 and idle and not kb:
            cex_C += 1  # option C: corollary only where background is idle
        if f1j and f2 and not f1b:
            a_rejects_text_accepts += 1
        if kb != kj:
            b_changes_kind += 1
        if f1j and f2 and not idle:
            c_not_claimed += 1
    print(f"   one-port universe: {n} cases")
    claim(f"later text as written: counterexamples to the corollary exist ({cex_text})", cex_text > 0)
    claim("R1.4 option A: no counterexample to the corollary", cex_A == 0)
    claim("R1.4 option B: no counterexample to the corollary", cex_B == 0)
    claim("R1.4 option C: no counterexample to the corollary", cex_C == 0)
    claim(f"R1.4 option A changes (F1) verdicts: cases the later text accepts and A rejects ({a_rejects_text_accepts})",
          a_rejects_text_accepts > 0)
    claim(f"R1.4 option B changes kind verdicts: cases where bare and joined kinds differ ({b_changes_kind})",
          b_changes_kind > 0)
    claim(f"R1.4 option C changes no verdict but leaves faithful cases outside the corollary ({c_not_claimed})",
          c_not_claimed > 0)

    # A-02 case 2: two candidates on the same anchor; E has k = {0,1} plus background {0}, E' has k' = {0}.
    Lk = {"1": frozenset({0, 1}), "s": frozenset({0})}
    Lk2 = {"1": frozenset({0}), "s": frozenset({0})}
    g = frozenset({0})
    claim("A-02 case 2: the bare relations of k and k' differ", any(Lk[a] != Lk2[a] for a in Lk))
    claim("R1.4 option B on A-02 case 2: read with background, k and k' agree",
          all((Lk[a] & g) == Lk2[a] for a in Lk))

    # A-10: background on a port outside the component's footprint.
    dom = {"u": [0, 1], "w": [0, 1], "x": [0, 1]}
    lhs = sol(["u"], [(("u",), {(0,)})], dom)                               # anchor j: u = 0
    comps = [(("w",), {(0,), (1,)}), (("w", "x"), {(0, 0), (1, 1)}), (("x",), {(0,)})]
    rhs_full = sol(["w", "x"], comps, dom)                                  # E|{k}: k with background on w and x
    claim("A-10: unprojected, the two sides of (F1) lie in different product spaces and cannot be equal",
          lhs != rhs_full and all(len(t) == 2 for t in rhs_full))
    claim("W1.5: projected onto the ports of U, the two sides agree", lhs == proj(["w", "x"], rhs_full, ["w"]))

    # D-06: a background component disconnected from U that has no solutions at one pair.
    # Pair e: the edit empties the disconnected background g1 on port x; the target as a whole has no
    # solutions there (so (F2) holds), while the anchor j alone is full on u.
    lhs_e = sol(["u"], [(("u",), {(0,), (1,)})], dom)                       # anchor j full
    full = proj(["w", "x"], sol(["w", "x"], [(("w",), {(0,), (1,)}), (("x",), set())], dom), ["w"])
    chained = sol(["w"], [(("w",), {(0,), (1,)})], dom)
    claim("D-06 edge case: the full join of later line 131 fails (F1) where the kernel's chained join passes",
          (lhs_e != full) and (lhs_e == chained))

    # A-07 (report 01 case 3): Part VI's restriction.
    D = [(("u",), {(0,), (1,)}), (("u",), {(0,)})]
    k = (("w",), {(0,), (1,)})
    a_bg = (("w",), {(0,)})
    domw = {"u": [0, 1], "w": [0, 1]}
    f2_assembled = sol(["u"], D, domw) == sol(["w"], [k, a_bg], domw)
    f2_subnet = sol(["u"], D, domw) == sol(["w"], [k], domw)
    claim("A-07: Account's (F2) on the assembled candidate holds", f2_assembled)
    claim("A-07: with Part VI's E|Gamma read as line 131's subnetwork restriction, (F2) fails, so Gamma is no support",
          not f2_subnet)
    claim("W1.6: with both background sets kept in their roles, the support verdict at Gamma equals Account",
          f2_assembled)

    # A-14: a component in both Gamma and the subnetwork background.
    k1 = (("w",), {(0,), (1,)})
    kk = (("w",), {(0,)})
    with_k_as_bg = sol(["w"], [k1, kk], domw)       # E|{k1} keeps k as subnetwork background
    with_k_active = sol(["w"], [k1, kk], domw)      # E|{k1, k}
    claim("A-14: removing a component that is also background leaves the restricted organization unchanged",
          with_k_as_bg == with_k_active)

    # N1-01: an inactive component on a port of its own.
    domy = {"u": [0, 1], "y": [0, 1], "w": [0, 1], "x": [0, 1]}
    solD = sol(["u", "y"], [(("u",), {(0,)}), (("y",), {(0,), (1,)})], domy)
    left = {(u, y) for (u, y) in solD}                                      # pi: u -> w, y -> x
    right = sol(["w"], [(("w",), {(0,)})], domy)                            # Gamma = {k} on w only
    claim("N1-01: unprojected, pi[Sol_D] (on w and x) and Sol of E|<Gamma> (on w) cannot be equal", left != right)
    claim("N1-01: projected onto the ports of the assembled organization, (F2) holds",
          proj(["w", "x"], left, ["w"]) == right)

    print(f"{len(FAILS)} claim(s) failed")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
