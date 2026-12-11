"""Batch 1 analysis, finite cases for derived roles (LLM-assisted; throwaway).

Bears on: question R1.1 (finding D-12: must the unedited pair at a compared
boundary be in the contract), question R1.2 (finding A-09, first half: when a
dependence that no comparison shows is unknown rather than absent), question
R1.3 (the audit's unchecked item (a): what output and observation give when a
downstream role is unknown), determined repair W1.2 (finding A-09, second
half: the tested edit must set u alone), and finding D-08 (the kernel's
masker proviso).

Encodes the later text's definitions of downstream (later lines 137 to 140),
interventional masking and the unknown role (later lines 142 to 146), output
(later line 148), observation (later line 150) and (O) (later line 121), with
port-setting edits read as replacing the assigning component by the cylinder
on the target set (later line 123). Each option is encoded as it would stand
under that option. Standard library only; it does not import or run the
harness. Exit status 0 only if every claim below holds on these cases. These
are hand-built finite cases, not a proof.
"""
import sys
from itertools import product, combinations

FAILS = []


def claim(text, ok):
    print(("holds : " if ok else "FAILS : ") + text)
    if not ok:
        FAILS.append(text)


class Org:
    def __init__(self, ports, comps, assigner, boundaries):
        self.ports = ports              # name -> tuple of values
        self.comps = comps              # name -> (footprint, predicate on dict)
        self.assigner = assigner        # port -> component that assigns it
        self.boundaries = boundaries    # b -> {port: set of allowed values}
        self.order = sorted(ports)

    def sol(self, edit, b):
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
            if ok:
                for p, allowed in self.boundaries[b].items():
                    if z[p] not in allowed:
                        ok = False
                        break
            if ok:
                out.add(vals)
        return out

    def proj(self, port, edit, b):
        i = self.order.index(port)
        return {v[i] for v in self.sol(edit, b)}


def E(**kw):
    """A port-setting edit: E(u={1}) sets u to {1}; E() is the identity."""
    return frozenset((p, frozenset(s)) for p, s in kw.items())


ID = E()


def sets(edit):
    return {p for p, _ in edit}


def without(edit, port):
    return frozenset((p, s) for p, s in edit if p != port)


def downstream(org, C, w, u, *, alone=True, ref_in_C=True, masking="A"):
    """True, False or None (unknown) for 'w is downstream of u on C'."""
    def ref_ok(b):
        return (not ref_in_C) or (ID, b) in C

    # Second bullet (later line 140).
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
    # First bullet (later line 139).
    for a, b in C:
        if u in sets(a) and (sets(a) == {u} or not alone) and ref_ok(b):
            if org.proj(w, a, b) != org.proj(w, ID, b):
                shown = True
    # Masking by a composite against the masker alone (later line 142).
    for c, b in C:
        if u in sets(c) and len(sets(c)) > 1 and w not in sets(c):
            am = without(c, u)
            if ref_in_C and (am, b) not in C:
                continue
            if org.proj(w, c, b) != org.proj(w, am, b):
                shown = True
    if shown:
        return True if second is True else None

    others = [p for p in org.order if p not in (u, w)]
    holdings = []
    for r in range(len(others) + 1):
        for M in combinations(others, r):
            for sig in product(*(org.ports[p] for p in M)):
                for x in org.ports[u]:
                    am = E(**{p: {v} for p, v in zip(M, sig)})
                    c = E(**{p: {v} for p, v in zip(M, sig)}, **{u: {x}})
                    holdings.append((c, am))
    if masking == "A":
        # Contract only: absent only when the contract's comparisons are exhaustive.
        exhaustive = all(
            any((c, b) in C and (am, b) in C for b in org.boundaries) for c, am in holdings
        )
        return False if exhaustive else None
    if masking == "B":
        # Structural: hypothetical holdings computed from the supplied relations.
        dep = any(org.proj(w, c, "b0") != org.proj(w, am, "b0") for c, am in holdings)
        return None if dep else False
    raise ValueError(masking)


def k_and(vals, mode):
    if mode == "strong":
        if any(v is False for v in vals):
            return False
        if all(v is True for v in vals):
            return True
        return None
    if mode == "weak":
        if any(v is None for v in vals):
            return None
        return all(vals)
    raise ValueError(mode)


B2 = {0, 1}


def collider(extra_boundary=False):
    ports = {"u": (0, 1), "v": (0, 1), "up": (0, 1), "w": (0, 1)}
    comps = {
        "cu": (("u",), lambda z: True),
        "cv": (("v",), lambda z: True),
        "cup": (("u", "v", "up"), lambda z: z["up"] == z["u"] ^ z["v"]),
        "cw": (("v", "w"), lambda z: z["w"] == z["v"]),
    }
    assigner = {"u": "cu", "v": "cv", "up": "cup", "w": "cw"}
    bnds = {"b0": {}}
    if extra_boundary:
        bnds["b1"] = {"v": {0}}
    return Org(ports, comps, assigner, bnds)


def collider_contract():
    return {(ID, "b0"), (E(u={1}), "b0"), (E(up={0}), "b0"), (E(w={0}), "b0"),
            (E(u={1}, up={0}), "b0")}


def main():
    # R1.2 on the Collider Trap (report 04, D-03; build_collider_trap).
    org, C = collider(), collider_contract()
    for opt in ("A", "B"):
        r_up = downstream(org, C, "up", "u", masking=opt)
        r_w = downstream(org, C, "w", "u", masking=opt)
        if opt == "A":
            claim("R1.2 option A, Collider Trap: up on u is unknown", r_up is None)
            claim("R1.2 option A, Collider Trap: w on u is unknown (v is never held)", r_w is None)
        else:
            claim("R1.2 option B, Collider Trap: up on u is unknown", r_up is None)
            claim("R1.2 option B, Collider Trap: w on u is absent", r_w is False)

    # XOR masker: u, u2 free, w = u XOR u2.
    xor = Org({"u": (0, 1), "u2": (0, 1), "w": (0, 1)},
              {"cu": (("u",), lambda z: True), "cu2": (("u2",), lambda z: True),
               "cw": (("u", "u2", "w"), lambda z: z["w"] == z["u"] ^ z["u2"])},
              {"u": "cu", "u2": "cu2", "w": "cw"}, {"b0": {}})
    Cx = {(ID, "b0"), (E(u={1}), "b0"), (E(u2={0}), "b0"), (E(u={1}, u2={0}), "b0"), (E(w={0}), "b0")}
    for opt in ("A", "B"):
        claim(f"R1.2 option {opt}, XOR masker: w downstream of u", downstream(xor, Cx, "w", "u", masking=opt) is True)

    # D-08: u free, u2 = u, w = u XOR u2 (report 04, run 3).
    d08 = Org({"u": (0, 1), "u2": (0, 1), "w": (0, 1)},
              {"cu": (("u",), lambda z: True), "cu2": (("u", "u2"), lambda z: z["u2"] == z["u"]),
               "cw": (("u", "u2", "w"), lambda z: z["w"] == z["u"] ^ z["u2"])},
              {"u": "cu", "u2": "cu2", "w": "cw"}, {"b0": {}})
    Cd = {(ID, "b0"), (E(u={1}), "b0"), (E(u2={0}), "b0"), (E(u={1}, u2={0}), "b0"), (E(w={0}), "b0")}
    for opt in ("A", "B"):
        claim(f"D-08 under the later text (option {opt}): w downstream of u through a masker that moves with u",
              downstream(d08, Cd, "w", "u", masking=opt) is True)

    # W1.2 (A-09, second half): an edit setting u and w together.
    ind = Org({"u": (0, 1), "w": (0, 1)},
              {"cu": (("u",), lambda z: True), "cw": (("w",), lambda z: True)},
              {"u": "cu", "w": "cw"}, {"b0": {}})
    Ci = {(ID, "b0"), (E(u={1}), "b0"), (E(w={0}), "b0"), (E(u={1}, w={0}), "b0")}
    claim("A-09 literal first bullet: independent w comes out downstream of u",
          downstream(ind, Ci, "w", "u", alone=False, masking="B") is True)
    for opt in ("A", "B"):
        claim(f"W1.2 (u set alone), option {opt}: w is not downstream of u",
              downstream(ind, Ci, "w", "u", alone=True, masking=opt) is not True)

    # R1.3: output of j when one conjunct is unknown and another false.
    prop = Org({"u": (0, 1), "v": (0, 1), "y": (0, 1), "w": (0, 1)},
               {"cu": (("u",), lambda z: True), "cv": (("v",), lambda z: True),
                "j": (("u", "v", "y", "w"), lambda z: z["w"] == z["u"] ^ z["v"]),
                "k": (("w", "y"), lambda z: z["y"] == z["w"])},
               {"u": "cu", "v": "cv", "w": "j", "y": "k"}, {"b0": {}})
    Cp = {(ID, "b0"), (E(u={1}), "b0"), (E(w={0}), "b0"), (E(y={0}), "b0")}
    for opt in ("A", "B"):
        conj = [downstream(prop, Cp, "w", p, masking=opt) for p in ("u", "v", "y")]
        claim(f"R1.3 case, option {opt}: w on u unknown, w on v unknown, w on y false", conj == [None, None, False])
        claim(f"R1.3 option A (settled where every resolution agrees), R1.2 option {opt}: j's output w is not an output",
              k_and(conj, "strong") is False)
        claim(f"R1.3 option B (unknown if any conjunct is), R1.2 option {opt}: j's output w is unknown",
              k_and(conj, "weak") is None)
        # Observation: y of u (downstream unknown, reporting edit present).
        obs_conj = [downstream(prop, Cp, "y", "u", masking=opt), True]
        claim(f"R1.3, R1.2 option {opt}: y as an observation of u is unknown under both readings",
              k_and(obs_conj, "strong") is None and k_and(obs_conj, "weak") is None)

    # R1.1 (D-12): a boundary b1 fixing v = 0 (report 04, run 2).
    orgb = collider(extra_boundary=True)
    Cb = collider_contract() | {(E(u={1}), "b1"), (ID, "b1")}
    Cb_noref = collider_contract() | {(E(u={1}), "b1")}
    for opt in ("A", "B"):
        claim(f"D-12 with (1,b1) in C, R1.2 option {opt}: up downstream of u",
              downstream(orgb, Cb, "up", "u", masking=opt) is True)
        claim(f"D-12 with (1,b1) in C, R1.2 option {opt}: w not shown downstream of u",
              downstream(orgb, Cb, "w", "u", masking=opt) is not True)
        claim(f"R1.1 option A (compared pairs must be in C), (1,b1) missing, R1.2 option {opt}: up not established",
              downstream(orgb, Cb_noref, "up", "u", ref_in_C=True, masking=opt) is not True)
        claim(f"R1.1 option B (reference read anyway), (1,b1) missing, R1.2 option {opt}: up downstream of u",
              downstream(orgb, Cb_noref, "up", "u", ref_in_C=False, masking=opt) is True)

    print(f"{len(FAILS)} claim(s) failed")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
