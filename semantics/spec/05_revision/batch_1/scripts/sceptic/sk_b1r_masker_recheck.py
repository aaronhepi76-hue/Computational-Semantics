# Re-check after the repair round of batch 1 (LLM-assisted throwaway script).
# Bears on: finding A-09, question R1.2 option A, ruling 2 (edits that also change
# a rule), amendments 1.07 and 1.08 as corrected, and amendment 1.10 as corrected.
# Encodes, on the candidate draft built for the re-check:
#   draft line 121 (setting a port to a proper target set; deletion sets no port),
#   draft line 137 (first downstream test: a_u sets u alone, replacing only the
#     components that assign the ports it sets),
#   later text line 138 (second condition, unchanged),
#   later text line 140 / draft line 140 (masking: compare a_u o a_m with a_m,
#     where a_m sets the masking port u' without setting u),
#   draft line 144 (any edit that sets ports other than u and w, replacing only the
#     components that assign the ports it sets, MAY serve as a_m),
#   draft line 158 and later text line 191 (correspondences; every contract
#     contains the baseline (1,b0)).
# Claims checked:
#   M1-M4: a masker that sets u' and also changes w's rule is admitted by draft
#     line 140 (draft line 144 only permits pure edits; it does not exclude others),
#     and on a contract that contains it w comes out downstream of u, settled,
#     although no edit replacing only assigning components moves w through u.
#   M5: if the masker is required to replace only the components that assign the
#     ports it sets (the reading the repair round reports), the dependence is not
#     shown and is unknown on this contract.
#   I1: with the baseline in every contract (later line 191), an edit map that is
#     one-to-one and sends 1 to 1 sends only 1 to 1, so the identity clause runs
#     both ways (exhaustive over maps between edit sets of size up to 4).
# Exit status 0 only if every claim holds.

import itertools
import sys

FAILED = []


def claim(text, ok):
    print(("holds : " if ok else "FAILS : ") + text)
    if not ok:
        FAILED.append(text)


PORTS = ["u", "up", "w"]
DOM = {p: (0, 1) for p in PORTS}

# Components: name -> (footprint, relation as a predicate on a full valuation),
# plus which port each component assigns.
BASE = {
    "cu": (("u",), lambda z: True),
    "cup": (("up",), lambda z: True),
    "cw": (("u", "w"), lambda z: z["w"] == 0),  # w is constant: independent of u
}
ASSIGNS = {"cu": "u", "cup": "up", "cw": "w"}


def valuations():
    for vals in itertools.product(*(DOM[p] for p in PORTS)):
        yield dict(zip(PORTS, vals))


def apply_edit(edit):
    """edit: dict component -> ('set', port, S) | ('rule', predicate)."""
    comps = dict(BASE)
    for c, act in edit.items():
        fp = BASE[c][0]
        if act[0] == "set":
            _, port, S = act
            comps[c] = (fp, (lambda port, S: lambda z: z[port] in S)(port, S))
        else:
            comps[c] = (fp, act[1])
    return comps


def sol(edit):
    comps = apply_edit(edit)
    return [z for z in valuations() if all(rel(z) for _, rel in comps.values())]


def proj(port, edit):
    return frozenset(z[port] for z in sol(edit))


def sets(edit):
    """Ports set in the sense of draft line 121: the assigning component replaced by
    a cylinder on that port with a proper target set."""
    out = set()
    for c, act in edit.items():
        if act[0] == "set" and act[1] == ASSIGNS[c] and set(act[2]) < set(DOM[act[1]]):
            out.add(act[1])
    return out


def pure(edit):
    """Replaces only the components that assign the ports it sets."""
    s = sets(edit)
    return all(ASSIGNS[c] in s for c in edit)


def compose(*edits):
    out = {}
    for e in edits:
        out.update(e)
    return out


ID = {}
a_u = {"cu": ("set", "u", {1})}
a_m = {"cup": ("set", "up", {0}), "cw": ("rule", lambda z: z["w"] == z["u"])}
s_w = {"cw": ("set", "w", {0})}
C = [ID, a_u, a_m, compose(a_u, a_m), s_w]  # all at one boundary b0


def in_C(e):
    return any(e == x for x in C)


# First test (draft line 137): a_u pure, sets u alone.
first = sets(a_u) == {"u"} and pure(a_u) and proj("w", a_u) != proj("w", ID)
claim("M1: a_u sets u alone and replaces only cu, and the first test of draft line 137 shows nothing (w stays 0)",
      sets(a_u) == {"u"} and pure(a_u) and not first)

# Masking as draft line 140 defines it: a_m sets u' without setting u.
am_ok_140 = "up" in sets(a_m) and "u" not in sets(a_m) and in_C(compose(a_u, a_m)) and in_C(a_m)
shown_140 = am_ok_140 and proj("w", compose(a_u, a_m)) != proj("w", a_m)
claim("M2: a_m sets u' without setting u (draft line 140) and also changes w's rule, so it is not pure; "
      "the masking comparison it supplies shows the values of w moving with u",
      am_ok_140 and not pure(a_m) and shown_140)

# Second condition (later line 138, as 1.09 states its parts): every pair setting w without u
# keeps u's values; (1,b0) is in C.
parts = [e for e in C if "w" in sets(e) and "u" not in sets(e)]
second = bool(parts) and all(proj("u", e) == proj("u", ID) for e in parts)
claim("M3: the second condition holds, settled (one part, s_w, and it keeps u's values)", second)

# True dependence: under pure edits, does w ever move with u?
true_dep = False
for hold in [{}, {"cup": ("set", "up", {0})}, {"cup": ("set", "up", {1})}]:
    for x in (0, 1):
        e = compose(hold, {"cu": ("set", "u", {x})})
        if proj("w", e) != proj("w", hold):
            true_dep = True
claim("M4: so the candidate draft makes w downstream of u, settled, although no pure edit moves w with u "
      "(the defect of A-09's second half, by the masker)", shown_140 and second and not true_dep)

# The reading the repair round reports: maskers must be pure.
shown_pure = any(
    pure(am) and "u" not in sets(am) and sets(am) and in_C(am) and in_C(compose(a_u, am))
    and proj("w", compose(a_u, am)) != proj("w", am)
    for am in C)
# exhaustive holding condition of draft line 144 over the other port up: needs pure holdings
need = [compose({"cup": ("set", "up", {v})}, {"cu": ("set", "u", {x})}) for v in (0, 1) for x in (0, 1)]
need += [{"cup": ("set", "up", {v})} for v in (0, 1)] + [{"cu": ("set", "u", {x})} for x in (0, 1)]
exhaustive = all(in_C(e) for e in need)
claim("M5: with maskers required to be pure, no comparison shows the dependence and the contract is not "
      "exhaustive, so the dependence is unknown, not shown", (not shown_pure) and not exhaustive)

# I1: identity clause both ways when both contracts contain the identity edit.
ok = True
for n in range(1, 5):
    edits = ["1"] + ["e%d" % i for i in range(1, n)]
    for perm in itertools.permutations(edits):
        f = dict(zip(edits, perm))
        if f["1"] != "1":
            continue
        inv = {v: k for k, v in f.items()}
        if inv["1"] != "1":
            ok = False
claim("I1: with the baseline (1,b0) in both contracts, a one-to-one edit map sending 1 to 1 has an inverse "
      "sending 1 to 1 (edit sets of size 1 to 4)", ok)

print("%d claim(s) failed" % len(FAILED))
sys.exit(1 if FAILED else 0)
