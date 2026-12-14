#!/usr/bin/env python3
# LLM-assisted. Final check of the CFS revision, formal core (01_formal_core.md).
#
# Bears on: finding FC-13 (Derivation 10, draft lines 835, 839 and 841) and handed-over
# point 6; question R1.5, option A, and question R3.7, option A.
#
# Encodes, from the draft semantics/spec/05_revision/draft/cfs_revision_draft.md:
#   - the definition of setting a port (line 121): an edit sets v when it replaces the
#     component assigning v by a relation on v alone, so every other port that component
#     assigns is left free;
#   - the primitive layer P of line 835: six cells 0..5, three steps, thing 1 at cell 1 with
#     velocity 1, thing 2 at cell 5 at rest, one continuity component per thing assigning its
#     later positions and velocities, one initial-state component per thing, a sensory field
#     of occupancy in which an occluded cell shows empty at every step;
#   - the two changes of line 841: the occlusion of cell 2, and that occlusion composed with
#     the first thing's velocity set to zero while it is hidden, with the runs the text gives.
#
# Claims checked:
#   (1) read as a rule change of the continuity component from the hidden step on, the
#       composite runs {1,5},{5},{5}, as line 841 says;
#   (2) read as a setting in the sense of line 121, it does not: the last occupancy is not
#       determined;
#   (3) the step "no rule that predicts occupancy from earlier occupancy fits both" does not
#       follow once each change of P is translated into an edit of the simulation: a predictor
#       that reads the two earlier occupancies and whose translation of the velocity edit
#       replaces its last-step rule by "copy the previous occupancy" gives the target's last
#       occupancy under the baseline, the velocity edit, the occlusion and their composite;
#   (4) so does a translation that sets the last occupancy beneath the occlusion;
#   (5) the step holds where the translated velocity edit leaves the prediction of the last
#       occupancy a function of the earlier occupancies alone.
# Universe: the stated cases; (4) searches every set of at most two cells for the last
# occupancy. A check
# of stated cases, not a proof. Runs in under a second.
import itertools
import sys

CELLS = range(6)
VEL = (-1, 0, 1)
STEPS = (1, 2, 3)


def runs(rule_change_at=None, set_reading=False, occluded=frozenset()):
    """Set of occupancy histories over all solutions of P."""
    out = set()
    for x2, x3, v2, v3 in itertools.product(CELLS, CELLS, VEL, VEL):
        x1, v1 = 1, 1                       # initial-state component of thing 1
        x = {1: x1, 2: x2, 3: x3}
        v = {1: v1, 2: v2, 3: v3}
        if set_reading:
            # continuity of thing 1 replaced by {v(2) = 0}: only that constraint remains
            ok = v[2] == 0
        else:
            ok = True
            for s in (1, 2):
                vs = 0 if (rule_change_at is not None and s >= rule_change_at) else v[s]
                ok = ok and x[s + 1] == x[s] + vs and v[s + 1] == vs
        if not ok:
            continue
        occ = tuple(frozenset({x[s], 5}) - occluded for s in STEPS)
        out.add(occ)
    return out


fmt = lambda h: ",".join("{" + ",".join(map(str, sorted(o))) + "}" for o in h)
claims = []
occl = frozenset({2})
r_occ = runs(occluded=occl)
claims.append(("occlusion alone runs {1,5},{5},{3,5}", {fmt(h) for h in r_occ} == {"{1,5},{5},{3,5}"}))
r_rule = runs(rule_change_at=2, occluded=occl)
claims.append(("(1) rule-change reading: occlusion with velocity zero from step 2 runs "
               "{1,5},{5},{5}", {fmt(h) for h in r_rule} == {"{1,5},{5},{5}"}))
r_set = runs(set_reading=True, occluded=occl)
last = {h[2] for h in r_set}
claims.append(("(2) setting reading (line 121): the last occupancy is not determined "
               f"({len(last)} values)", len(last) > 1))

# (3) targets' occupancy histories under four changes (rule-change reading)
target = {"base": runs(), "vel": runs(rule_change_at=2), "occ": r_occ, "occ+vel": r_rule}
target = {k: next(iter(v)) for k, v in target.items()}


def predictor(o1, o2, edits):
    # translated edits: occlusion -> blank cell 2 in every occupancy; velocity edit -> the
    # last-step rule is replaced by "copy the previous occupancy"
    if "vel" in edits:
        o3 = o2
    else:                       # unedited rule: reads two earlier occupancies
        moved = sorted(o1 - o2 - {5})
        o3 = frozenset({5} | ({m + 2 for m in moved} if moved else
                              {c + 1 for c in o2 - {5}}))
    if "occ" in edits:
        o3 = o3 - occl
    return o3


fits = True
for name, edits in (("base", ()), ("vel", ("vel",)), ("occ", ("occ",)), ("occ+vel", ("occ", "vel"))):
    o1, o2, o3 = target[name]
    fits = fits and predictor(o1, o2, edits) == o3
claims.append(("(3) a predictor from occupancy whose translation of the velocity edit changes "
               "its rule fits all four changes", fits))
# (4) translations that set the last occupancy port: tau(vel) sets o3 to S beneath the
# occlusion's readout edit, which still blanks cell 2
some_fit = any(S == target["vel"][2] and S - occl == target["occ+vel"][2]
               for S in [frozenset(c) for r in range(0, 3) for c in itertools.combinations(CELLS, r)])
claims.append(("(4) a translation that sets the last occupancy to {2,5} beneath the occlusion "
               "also fits the velocity edit and its composite with the occlusion", some_fit))
# (5) the reading under which line 841's step holds: the velocity edit leaves the last-step
# prediction a function of the earlier occupancies alone, so the occlusion and its composite,
# which agree on the earlier occupancies, get one prediction
same_input = target["occ"][:2] == target["occ+vel"][:2]
claims.append(("(5) if the translated velocity edit leaves the predictor reading only the "
               "earlier occupancies, the two changes get one prediction and differ in the "
               "target, so no member fits both", same_input and target["occ"][2] != target["occ+vel"][2]))
ok = True
for text, holds in claims:
    print(("HOLDS  " if holds else "FAILS  ") + text)
    ok = ok and holds
sys.exit(0 if ok else 1)
