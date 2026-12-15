#!/usr/bin/env python3
# LLM-assisted. CFS revision, closing batch: a throwaway finite-case check, not a proof.
#
# Bears on: finding FC-14 (draft lines 835 and 841) and the sceptic's verdict on Derivation 10
# (final_check/03_verdicts.md), Derivation 10's runs and its selection step.
#
# Encodes, from the candidate draft (.superpowers/audit/2026-12-10-revision/revision/
# closing_batch/candidate/cfs_revision_draft.md):
#   - line 835: six cells 0 to 5, three steps; thing 1 starts at cell 1 with velocity 1, thing 2
#     rests at cell 5; a velocity change at a step after the first replaces that thing's
#     continuity component by one whose rule changes its velocity from that step on; the
#     occupancy is assigned by a readout component that an occlusion replaces by one under which
#     the occluded cell shows as empty at every step; unedited occupancy {1,5},{2,5},{3,5};
#   - line 841: the occlusion alone gives {1,5},{5},{3,5}; composed with changing the first
#     thing's velocity to zero while it is hidden, {1,5},{5},{5}; if each member of the
#     population computes the last occupancy by one fixed function of the earlier occupancies,
#     whatever edit its translation makes, no member fits both runs.
# The occluded cell is cell 2, and the velocity change is at the second step (the thing is then
# hidden at cell 2). Runs instantly.
import sys


def run(occlude=None, zero_velocity_from=None):
    pos = {1: 1, 2: 5}
    vel = {1: 1, 2: 0}
    out = []
    for step in range(3):
        if step > 0:
            for k in pos:
                v = vel[k]
                if k == 1 and zero_velocity_from is not None and step >= zero_velocity_from:
                    v = 0
                pos[k] += v
        cells = set(pos.values())
        if occlude is not None:
            cells.discard(occlude)
        out.append(frozenset(cells))
    return out


unedited = run()
occl = run(occlude=2)
comp = run(occlude=2, zero_velocity_from=2)
claims = [
    ("unedited occupancy {1,5},{2,5},{3,5}", unedited == [frozenset({1, 5}), frozenset({2, 5}), frozenset({3, 5})]),
    ("occlusion of cell 2: {1,5},{5},{3,5}", occl == [frozenset({1, 5}), frozenset({5}), frozenset({3, 5})]),
    ("occlusion composed with the velocity change to zero while hidden: {1,5},{5},{5}", comp == [frozenset({1, 5}), frozenset({5}), frozenset({5})]),
    ("the two runs agree up to the last step and differ at it", occl[:2] == comp[:2] and occl[2] != comp[2]),
    ("so no fixed function of the earlier occupancies gives both last occupancies", occl[:2] == comp[:2] and occl[2] != comp[2]),
]
ok = True
for text, holds in claims:
    print(("HOLDS  " if holds else "FAILS  ") + text)
    ok = ok and holds
sys.exit(0 if ok else 1)
