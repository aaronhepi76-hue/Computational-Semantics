"""Batch 1 drafting: derived roles on the amended text (LLM-assisted; throwaway).

Bears on: question R1.1, option A (finding D-12: every pair a role comparison
reads must be in the contract), question R1.2, option A with its strongest
condition (finding A-09, first half: a dependence no supplied comparison shows
is absent only when the contract holds every set of the other ports at every
combination of single values, for every value of u; unknown otherwise),
question R1.3, option A (a verdict built from parts is settled wherever every
way of settling its unknown parts agrees), determined repair W1.2 (finding
A-09, second half: the first test sets u alone), and finding D-08.

Encodes the definitions as the candidate draft states them
(.superpowers/audit/2026-12-10-revision/revision/batch_1/candidate/cfs_revision_draft.md):
setting a port to a target set (draft line 121), the comparison rule (draft
line 135), the first test (draft line 137), the second condition (draft line
138, later line 140, unchanged), masking (later line 142, unchanged; draft
line 144), the rule for verdicts built from parts (draft line 150), output
(later line 148) and observation (later line 150). Also checks that the
wording of the exhaustiveness condition at draft line 144 gives the same
verdicts as the encoding in the analysis's script b1_roles_cases.py, and that
a shorter condition (all other ports held at once) does not. Standard library
only; it does not import or run the harness. Exit status 0 only if every claim
holds on the cases covered. Finite cases and a random search: evidence, not a
proof.
"""
import random
import sys
from itertools import combinations, product

FAILS = []


def claim(text, ok):
    print(("holds : " if ok else "FAILS : ") + text)
    if not ok:
        FAILS.append(text)


class Org:
    """Ports with finite values; each component has a footprint and a predicate
    and assigns one port; boundaries restrict ports. An edit is a frozenset of
    (port, target set); it replaces the assigning component of each port it sets
    by the cylinder on that port (draft line 121)."""

    def __init__(self, ports, comps, assigner, boundaries):
        self.ports, self.comps, self.assigner, self.boundaries = ports, comps, assigner, boundaries
        self.order = sorted(ports)
        self._cache = {}

    def sol(self, edit, b):
        key = (edit, b)
        if key in self._cache:
            return self._cache[key]
        setp = dict(edit)
        replaced = {self.assigner[p]: p for p in setp}
        out = set()
        for vals in product(*(self.ports[p] for p in self.order)):
            z = dict(zip(self.order, vals))
            ok = True
            for c, (fp, pred) in self.comps.items():
                if c in replaced:
                    if z[replaced[c]] not in setp[replaced[c]]:
                        ok = False
                        break
                elif not pred(z):
                    ok = False
                    break
            if ok and all(z[p] in allowed for p, allowed in self.boundaries[b].items()):
                out.add(vals)
        self._cache[key] = out
        return out

    def proj(self, port, edit, b):
        i = self.order.index(port)
        return frozenset(v[i] for v in self.sol(edit, b))


def E(**kw):
    return frozenset((p, frozenset(s)) for p, s in kw.items())


ID = E()


def sets(edit):
    return {p for p, _ in edit}


def without(edit, port):
    return frozenset((p, s) for p, s in edit if p != port)


def k_and(vals):
    """Draft line 150: fails where one part fails, holds where all hold, else unknown."""
    if any(v is False for v in vals):
        return False
    if all(v is True for v in vals):
        return True
    return None


def holdings(org, u, w):
    others = [p for p in org.order if p not in (u, w)]
    for r in range(len(others) + 1):
        for M in combinations(others, r):
            for sig in product(*(org.ports[p] for p in M)):
                hold = E(**{p: {v} for p, v in zip(M, sig)})
                for x in org.ports[u]:
                    yield hold, E(**{p: {v} for p, v in zip(M, sig)}, **{u: {x}})


def exhaustive_draft(org, C, u, w):
    """Draft line 144, read word by word: for every set of other ports (empty
    included), every choice of single values, every value x of u, C holds at one
    boundary both the holding edit and its composite with setting u alone to {x}."""
    for hold, comp in holdings(org, u, w):
        if not any((hold, b) in C and (comp, b) in C for b in org.boundaries):
            return False
    return True


def exhaustive_all_at_once(org, C, u, w):
    """A shorter condition that is NOT the recorded one: every other port held at once."""
    others = [p for p in org.order if p not in (u, w)]
    for sig in product(*(org.ports[p] for p in others)):
        hold = E(**{p: {v} for p, v in zip(others, sig)})
        for x in org.ports[u]:
            comp = E(**{p: {v} for p, v in zip(others, sig)}, **{u: {x}})
            if not any((hold, b) in C and (comp, b) in C for b in org.boundaries):
                return False
    return True


def dependence(org, C, w, u, exhaust=exhaustive_draft):
    shown = False
    for a, b in C:
        # First test (draft line 137): a_u sets u alone; reference (1,b) must be in C (draft line 135).
        if sets(a) == {u} and (ID, b) in C:
            if org.proj(w, a, b) != org.proj(w, ID, b):
                shown = True
        # Masking (later line 142; draft line 144): a_m sets ports other than u and w.
        if u in sets(a) and len(sets(a)) > 1 and w not in sets(a):
            am = without(a, u)
            if (am, b) in C and org.proj(w, a, b) != org.proj(w, am, b):
                shown = True
    if shown:
        return True
    return False if exhaust(org, C, u, w) else None


def second_condition(org, C, w, u):
    """Later line 140: C contains an edit setting w without u, and no such edit changes u.
    A comparison whose reference (1,b) is missing establishes nothing (draft line 135)."""
    cands = [(a, b) for (a, b) in C if w in sets(a) and u not in sets(a)]
    if not cands:
        return False
    parts = []
    for a, b in cands:
        if (ID, b) not in C:
            parts.append(None)
        else:
            parts.append(org.proj(u, a, b) == org.proj(u, ID, b))
    return k_and(parts)


def downstream(org, C, w, u, exhaust=exhaustive_draft):
    """Draft line 150: downstream is the conjunction of the dependence and the second condition."""
    sc = second_condition(org, C, w, u)
    if sc is False:
        return False
    return k_and([dependence(org, C, w, u, exhaust), sc])


def analysis_downstream(org, C, w, u):
    """The analysis's encoding (b1_roles_cases.py, option A, alone, ref_in_C), copied for comparison."""
    def ref_ok(b):
        return (ID, b) in C
    second = True
    cands = [(a, b) for (a, b) in C if w in sets(a) and u not in sets(a)]
    if not cands:
        second = False
    else:
        for a, b in cands:
            if not ref_ok(b):
                second = None if second is not False else False
                continue
            if org.proj(u, a, b) != org.proj(u, ID, b):
                second = False
    if second is False:
        return False
    shown = False
    for a, b in C:
        if u in sets(a) and sets(a) == {u} and ref_ok(b):
            if org.proj(w, a, b) != org.proj(w, ID, b):
                shown = True
    for c, b in C:
        if u in sets(c) and len(sets(c)) > 1 and w not in sets(c):
            am = without(c, u)
            if (am, b) not in C:
                continue
            if org.proj(w, c, b) != org.proj(w, am, b):
                shown = True
    if shown:
        return True if second is True else None
    hs = list(holdings(org, u, w))
    exhaustive = all(any((c, b) in C and (am, b) in C for b in org.boundaries) for am, c in hs)
    return False if exhaustive else None


def output(org, C, port, comp):
    fp = org.comps[comp][0]
    if org.assigner[port] != comp:
        return False
    return k_and([downstream(org, C, port, q) for q in fp if q != port])


def collider(extra_boundary=False):
    ports = {"u": (0, 1), "v": (0, 1), "up": (0, 1), "w": (0, 1)}
    comps = {"cu": (("u",), lambda z: True), "cv": (("v",), lambda z: True),
             "cup": (("u", "v", "up"), lambda z: z["up"] == z["u"] ^ z["v"]),
             "cw": (("v", "w"), lambda z: z["w"] == z["v"])}
    bnds = {"b0": {}}
    if extra_boundary:
        bnds["b1"] = {"v": {0}}
    return Org(ports, comps, {"u": "cu", "v": "cv", "up": "cup", "w": "cw"}, bnds)


def collider_contract():
    return {(ID, "b0"), (E(u={1}), "b0"), (E(up={0}), "b0"), (E(w={0}), "b0"), (E(u={1}, up={0}), "b0")}


def random_org(rng):
    names = ["p0", "p1", "p2", "p3"][: rng.choice([3, 4])]
    ports = {p: (0, 1) for p in names}
    comps, assigner = {}, {}
    for i, p in enumerate(names):
        parents = [q for q in names[:i] if rng.random() < 0.6]
        table = {vals: rng.choice([0, 1]) for vals in product((0, 1), repeat=len(parents))}
        if not parents and rng.random() < 0.7:
            pred = (lambda z: True)
        else:
            pred = (lambda z, p=p, parents=tuple(parents), table=table:
                    z[p] == table[tuple(z[q] for q in parents)])
        comps["c_" + p] = (tuple(parents) + (p,), pred)
        assigner[p] = "c_" + p
    bnds = {"b0": {}}
    if rng.random() < 0.4:
        bnds["b1"] = {rng.choice(names): {rng.choice([0, 1])}}
    return Org(ports, comps, assigner, bnds)


def random_contract(org, rng):
    names = org.order
    cand = []
    for r in range(0, 3):
        for M in combinations(names, r):
            for sig in product((0, 1), repeat=r):
                cand.append(E(**{p: {v} for p, v in zip(M, sig)}))
    C = set()
    for b in org.boundaries:
        if b == "b0" or rng.random() < 0.7:
            if rng.random() < 0.85:
                C.add((ID, b))
        for e in cand:
            if e != ID and rng.random() < 0.35:
                C.add((e, b))
    return C


def full_contract(org):
    names = org.order
    C = set()
    for r in range(0, len(names) + 1):
        for M in combinations(names, r):
            for sig in product(*(org.ports[p] for p in M)):
                C.add((E(**{p: {v} for p, v in zip(M, sig)}), "b0"))
    return C


def main():
    # R1.2 option A on the Collider Trap.
    org, C = collider(), collider_contract()
    claim("R1.2 A, Collider Trap: up on u is unknown", downstream(org, C, "up", "u") is None)
    claim("R1.2 A, Collider Trap: w on u is unknown, since v is never held", downstream(org, C, "w", "u") is None)

    # XOR masker and D-08.
    xor = Org({"u": (0, 1), "u2": (0, 1), "w": (0, 1)},
              {"cu": (("u",), lambda z: True), "cu2": (("u2",), lambda z: True),
               "cw": (("u", "u2", "w"), lambda z: z["w"] == z["u"] ^ z["u2"])},
              {"u": "cu", "u2": "cu2", "w": "cw"}, {"b0": {}})
    Cx = {(ID, "b0"), (E(u={1}), "b0"), (E(u2={0}), "b0"), (E(u={1}, u2={0}), "b0"), (E(w={0}), "b0")}
    claim("XOR masker: w downstream of u", downstream(xor, Cx, "w", "u") is True)
    d08 = Org({"u": (0, 1), "u2": (0, 1), "w": (0, 1)},
              {"cu": (("u",), lambda z: True), "cu2": (("u", "u2"), lambda z: z["u2"] == z["u"]),
               "cw": (("u", "u2", "w"), lambda z: z["w"] == z["u"] ^ z["u2"])},
              {"u": "cu", "u2": "cu2", "w": "cw"}, {"b0": {}})
    claim("D-08: w downstream of u through a masker that moves with u (no proviso in the draft)",
          downstream(d08, Cx, "w", "u") is True)

    # W1.2: u and w independent.
    ind = Org({"u": (0, 1), "w": (0, 1)},
              {"cu": (("u",), lambda z: True), "cw": (("w",), lambda z: True)},
              {"u": "cu", "w": "cw"}, {"b0": {}})
    claim("W1.2, joint edit only (K1.8 case A): w is not downstream of u",
          downstream(ind, {(ID, "b0"), (E(u={1}, w={0}), "b0")}, "w", "u") is False)
    Ci = {(ID, "b0"), (E(u={1}), "b0"), (E(w={0}), "b0"), (E(u={1}, w={0}), "b0")}
    claim("W1.2 with the strongest R1.2 condition: setting u only to 1 leaves w on u unknown, not downstream",
          downstream(ind, Ci, "w", "u") is None)
    Ci2 = Ci | {(E(u={0}), "b0")}
    claim("W1.2 with u set alone to each value: w is not downstream of u (absent)",
          downstream(ind, Ci2, "w", "u") is False)

    # R1.1 option A on the boundary masker (D-12).
    orgb = collider(extra_boundary=True)
    Cb = collider_contract() | {(E(u={1}), "b1"), (ID, "b1")}
    Cb_noref = collider_contract() | {(E(u={1}), "b1")}
    claim("D-12, (1,b1) in C: up downstream of u", downstream(orgb, Cb, "up", "u") is True)
    claim("D-12, (1,b1) in C: w not shown downstream of u", downstream(orgb, Cb, "w", "u") is not True)
    claim("R1.1 A, (1,b1) missing: up on u not established (unknown)", downstream(orgb, Cb_noref, "up", "u") is None)

    # R1.3 option A: propagation case.
    prop = Org({"u": (0, 1), "v": (0, 1), "y": (0, 1), "w": (0, 1)},
               {"cu": (("u",), lambda z: True), "cv": (("v",), lambda z: True),
                "j": (("u", "v", "y", "w"), lambda z: z["w"] == z["u"] ^ z["v"]),
                "k": (("w", "y"), lambda z: z["y"] == z["w"])},
               {"u": "cu", "v": "cv", "w": "j", "y": "k"}, {"b0": {}})
    Cp = {(ID, "b0"), (E(u={1}), "b0"), (E(w={0}), "b0"), (E(y={0}), "b0")}
    parts = [downstream(prop, Cp, "w", p) for p in ("u", "v", "y")]
    claim("R1.3 case: w on u unknown, w on v unknown, w on y not downstream", parts == [None, None, False])
    claim("R1.3 A: w is settled as not an output of j (one part fails)", output(prop, Cp, "w", "j") is False)
    claim("R1.3 A: y as an observation of u is unknown (its downstream part is unknown, the edit part holds)",
          k_and([downstream(prop, Cp, "y", "u"), True]) is None)

    # Part VII, production and direction, on a finite analogue: s = h * t.
    shadow = Org({"h": (1, 2), "t": (1, 2), "s": (1, 2, 4)},
                 {"ch": (("h",), lambda z: True), "ct": (("t",), lambda z: True),
                  "cs": (("h", "t", "s"), lambda z: z["s"] == z["h"] * z["t"])},
                 {"h": "ch", "t": "ct", "s": "cs"}, {"b0": {}})
    Cs = {(ID, "b0"), (E(h={1}), "b0"), (E(h={2}), "b0"), (E(t={1}), "b0"), (E(t={2}), "b0"), (E(s={2}), "b0")}
    claim("Part VII analogue: s downstream of h and of t", downstream(shadow, Cs, "s", "h") is True
          and downstream(shadow, Cs, "s", "t") is True)
    claim("Part VII analogue: h and t are not downstream of s", downstream(shadow, Cs, "h", "s") is False
          and downstream(shadow, Cs, "t", "s") is False)
    claim("Part VII analogue: s is the output of the shadow relation", output(shadow, Cs, "s", "cs") is True)

    # Equivalence of the draft's wording with the analysis's encoding, and the shorter condition.
    rng = random.Random(20261211)
    agree = disagree = 0
    for _ in range(400):
        org = random_org(rng)
        C = random_contract(org, rng)
        for u in org.order:
            for w in org.order:
                if u != w:
                    if downstream(org, C, w, u) == analysis_downstream(org, C, w, u):
                        agree += 1
                    else:
                        disagree += 1
    print(f"   random organizations: {agree + disagree} verdicts compared")
    claim("draft line 144's wording gives the analysis's verdicts on every random case", disagree == 0)
    chain = Org({"u": (0, 1), "m": (0, 1), "w": (0, 1)},
                {"cu": (("u",), lambda z: True), "cm": (("u", "m"), lambda z: z["m"] == z["u"]),
                 "cw": (("m", "w"), lambda z: z["w"] == z["m"])},
                {"u": "cu", "m": "cm", "w": "cw"}, {"b0": {}})
    Cc = {(ID, "b0"), (E(m={0}), "b0"), (E(m={1}), "b0"), (E(m={0}, u={0}), "b0"), (E(m={0}, u={1}), "b0"),
          (E(m={1}, u={0}), "b0"), (E(m={1}, u={1}), "b0"), (E(w={0}), "b0")}
    claim("the shorter condition (all other ports held at once) calls w on u absent in a chain u -> m -> w "
          "where the recorded condition leaves it unknown",
          downstream(chain, Cc, "w", "u", exhaustive_all_at_once) is False and downstream(chain, Cc, "w", "u") is None)
    claim("in that chain, with u also set alone, the dependence is shown",
          downstream(chain, Cc | {(E(u={1}), "b0")}, "w", "u") is True)
    full_ok = True
    for _ in range(60):
        org = random_org(rng)
        C = full_contract(org)
        for u in org.order:
            for w in org.order:
                if u != w and downstream(org, C, w, u) is None:
                    full_ok = False
    claim("on contracts holding every combination of single values, no dependence is left unknown", full_ok)

    print(f"{len(FAILS)} claim(s) failed")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
