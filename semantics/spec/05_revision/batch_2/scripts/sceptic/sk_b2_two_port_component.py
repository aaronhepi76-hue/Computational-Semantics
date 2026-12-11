"""Sceptic check, batch 2. Bears on finding N2-03, question R2.8 (option A), amendment 2.03,
and the drafter's section 9, point 1.

Encodes the candidate draft's lines 121 (setting a port: the assigning component is replaced
by the cylinder on that port), 133 (input, and the rule of amendment 2.03 that a role reads an
edit that sets a port only when it sets every port assigned by each component it replaces),
137-138 (the two conditions of downstream) and 150 (the second condition fails where C has no
part). The batch-1 reading drops the rule of amendment 2.03.

Case: two-valued ports u, w, x. Component cu assigns u (u free). Component cwx assigns w and x,
relation w == u and x == 0 (footprint u, w, x). Contract at one boundary: identity, the edits
setting u to {0} and to {1}, and the edit setting w to {0} (it replaces cwx by the cylinder on
w, which frees x). The ideal intervention on w alone keeps x == 0.
One case, checked by hand-sized enumeration; it is a counterexample, not a search.
Prints one line per claim; exits 0 only if every claim holds.
"""
import itertools, sys

PORTS = ("u", "w", "x")
VALS = (0, 1)
ALL = [dict(zip(PORTS, v)) for v in itertools.product(VALS, repeat=3)]

BASE = {
    "cu": (("u",), lambda z: True),
    "cwx": (("w", "x"), lambda z: z["w"] == z["u"] and z["x"] == 0),
}
ASSIGNS = {"u": "cu", "w": "cwx", "x": "cwx"}


def cyl(port, target, extra=None):
    return lambda z: z[port] in target and (extra is None or extra(z))


# an edit: (name, {component: new relation}, {port: target set it sets})
EDITS = {
    "1": ({}, {}),
    "u0": ({"cu": cyl("u", {0})}, {"u": {0}}),
    "u1": ({"cu": cyl("u", {1})}, {"u": {1}}),
    "w0": ({"cwx": cyl("w", {0})}, {"w": {0}}),
}
C = ["1", "u0", "u1", "w0"]


def sol(edit):
    repl, _ = EDITS[edit]
    rels = {j: repl.get(j, BASE[j][1]) for j in BASE}
    return [z for z in ALL if all(r(z) for r in rels.values())]


def proj(port, edit):
    return frozenset(z[port] for z in sol(edit))


def pure(edit):
    repl, sets = EDITS[edit]
    return set(repl) == {ASSIGNS[p] for p in sets}


def read_by_role(edit, rule_203):
    repl, sets = EDITS[edit]
    if not rule_203:
        return True
    assigned = {p for p, j in ASSIGNS.items() if j in repl}
    return assigned <= set(sets)


def sets_alone(edit, port):
    return set(EDITS[edit][1]) == {port}


def downstream(u, w, rule_203):
    dep = any(sets_alone(e, u) and pure(e) and read_by_role(e, rule_203)
              and proj(w, e) != proj(w, "1") for e in C)
    parts = [e for e in C if sets_alone(e, w) and pure(e) and read_by_role(e, rule_203)]
    if not parts:
        second = "fails"
    else:
        second = "holds" if all(proj(u, e) == proj(u, "1") for e in parts) else "fails"
    if dep and second == "holds":
        return "holds"
    if second == "fails":
        return "fails"
    return "unknown"


ok = True


def claim(name, cond, text):
    global ok
    ok = ok and cond
    print(("HOLDS " if cond else "FAILS ") + name + ": " + text)


amended = downstream("u", "w", True)
batch1 = downstream("u", "w", False)
# ideal intervention on w alone: replace the relation by w == 0 and x == 0, u unchanged
ideal_u = frozenset(z["u"] for z in ALL if z["w"] == 0 and z["x"] == 0)
claim("T1", amended == "fails",
      "under amendment 2.03 with draft line 150, w is settled as not downstream of u "
      f"(verdict {amended}): the only edit setting w alone replaces cwx, which also assigns x")
claim("T2", batch1 == "holds",
      f"on the words before amendment 2.03, w is downstream of u (verdict {batch1})")
claim("T3", ideal_u == proj("u", "1") and proj("w", "u0") != proj("w", "1"),
      "an intervention on w alone that keeps x's assignment leaves u as it was, and setting u "
      "moves w, so w is downstream of u: the settled 'fails' of T1 is wrong, not unknown")
# extension proposed in section 9 point 1: an edit may set w and x together
EDITS["wx0"] = ({"cwx": lambda z: z["w"] == 0 and z["x"] == 0}, {"w": {0}, "x": {0}})
C.append("wx0")
ext = downstream("u", "w", True)
claim("T4", ext == "fails" and not sets_alone("wx0", "w"),
      "even if an edit could set w and x together (section 9, point 1, option A), it does not "
      "set w alone, so the second condition still has no part and still fails, settled")
print("all claims hold" if ok else "some claim fails")
sys.exit(0 if ok else 1)
