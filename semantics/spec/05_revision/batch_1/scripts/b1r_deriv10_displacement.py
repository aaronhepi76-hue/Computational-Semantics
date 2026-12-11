"""Batch 1 repair round: how Derivation 10 translates a displacement (LLM-assisted; throwaway).

Bears on: finding A-13 (determined repair W1.3, amendment 1.04: setting a port
replaces the component assigning it by the cylinder on that port) and its
consequence for Derivation 10 (new amendment 1.40, wording: a displacement or
velocity edit is translated into S_1 as a change of the persistence
component's rule from the edited step on, not as a setting of a port).

Encodes one thing of Derivation 10 (later line 834 and draft line 841): in the
primitive layer P, position ports p0..p2 on cells 0..5 and velocity ports
v0..v2 in -1..1; continuity components per step, c1: p1 = p0 + v0,
c2: p2 = p1 + v1, and (a reading of "carry forward") cv1: v1 = v0,
cv2: v2 = v1; their union is the thing's continuity subnetwork, the anchor
of its persistence component; the initial-state components are outside the
anchor. In S_1, one persistence component k on all six ports whose relation
is the conjunction of the four laws (a persistence component per thing,
later line 840). Value maps are identities. Single-component (F1) (draft
lines 332 to 336) with no subnetwork background on either side.

Claims checked:
  1. At the unedited pair, (F1) holds for k.
  2. A displacement of the thing at step 1 is a port-setting edit in P
     (it replaces c1 by the cylinder p1 = c).
  3. If the displacement is translated into S_1 as setting p1 (replacing k by
     the cylinder on p1), (F1) fails: the model's later positions and the
     velocities become unconstrained.
  4. If it is translated as k's rule with the step-1 law replaced by p1 = c,
     (F1) holds.
  5. The same two results for an edit setting the velocity at step 1.

Standard library only; it does not import or run the harness. Exit status 0
only if every claim holds. Exhaustive over the stated finite case.
"""
import sys
from itertools import product

FAILS = []


def claim(text, ok):
    print(("holds : " if ok else "FAILS : ") + text)
    if not ok:
        FAILS.append(text)


CELLS = range(6)
VEL = (-1, 0, 1)
PORTS = ("p0", "p1", "p2", "v0", "v1", "v2")
DOM = {"p0": CELLS, "p1": CELLS, "p2": CELLS, "v0": VEL, "v1": VEL, "v2": VEL}
ALL = [dict(zip(PORTS, t)) for t in product(*(DOM[p] for p in PORTS))]

LAWS = {
    "c1": lambda z: z["p1"] == z["p0"] + z["v0"],
    "c2": lambda z: z["p2"] == z["p1"] + z["v1"],
    "cv1": lambda z: z["v1"] == z["v0"],
    "cv2": lambda z: z["v2"] == z["v1"],
}


def key(z):
    return tuple(z[p] for p in PORTS)


def anchor(edit):
    """Joint solutions of the continuity subnetwork under an edit (dict law -> predicate)."""
    laws = dict(LAWS)
    laws.update(edit)
    return frozenset(key(z) for z in ALL if all(f(z) for f in laws.values()))


def model(rel):
    return frozenset(key(z) for z in ALL if rel(z))


def k_rule(edit):
    laws = dict(LAWS)
    laws.update(edit)
    return lambda z: all(f(z) for f in laws.values())


def main():
    claim("1: at the unedited pair, (F1) holds for the persistence component", anchor({}) == model(k_rule({})))
    c = 4
    disp = {"c1": (lambda z: z["p1"] == c)}
    rel = anchor(disp)
    cyl = frozenset(key(z) for z in ALL if z["p1"] == c)
    claim("2: the displacement replaces c1 by the cylinder p1 = %d, a port-setting edit in P" % c,
          model(disp["c1"]) == cyl and len(cyl) < len(ALL))
    as_setting = model(lambda z: z["p1"] == c)
    claim("3: translated as setting p1 in S_1 (k replaced by the cylinder), (F1) fails", as_setting != rel)
    claim("4: translated as k's rule with the step-1 law changed to p1 = %d, (F1) holds" % c,
          model(k_rule(disp)) == rel)
    s = 0
    vel = {"cv1": (lambda z: z["v1"] == s)}
    relv = anchor(vel)
    claim("5: for a velocity edit at step 1, setting v1 in S_1 fails (F1) and the changed rule meets it",
          model(lambda z: z["v1"] == s) != relv and model(k_rule(vel)) == relv)
    print("%d claim(s) failed" % len(FAILS))
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
