#!/usr/bin/env python3
# LLM-assisted. Batch 3 of the CFS revision (transports), analysis file 01_analysis.md.
#
# Bears on: carried item 4 (Derivation 10's closing claim), points (c) and (d); repair
# W3.7. Encodes the primitive layer P of Derivation 10 (later line 834, unchanged in the
# draft at draft line 835): a bounded line of cells 0 to 5, three steps, the first thing
# starting at cell 1 with velocity 1, the second resting at cell 5; the sensory field is
# the occupancy of cells, and an occluded cell shows as empty. Encodes the two runs stated
# at draft line 841: under the occlusion alone, {1,5},{5},{3,5}; under the occlusion
# composed with setting the first thing's velocity to zero while it is hidden,
# {1,5},{5},{5}. And the readout component of S_1 (draft line 841), which assigns
# occupancy from the things' positions.
#
# Claims: (d) only an occlusion that hides its cell at step 3 as well as step 2 gives the
# second stated run, and an occlusion at every step gives both; (c) an unedited readout
# disagrees with P's occupancy at the occlusion pair, so t_1 is faithful there only if it
# translates the occlusion into the readout edit that shows the cell as empty at the
# steps the occlusion covers.
#
# Prints one line per claim; exits 0 only if every claim holds. Runs in under a second.

import sys

STEPS = 3


def positions(vel_zero_at=None):
    """Positions of the two things at steps 1..3. vel_zero_at: step (1-based) at which
    the first thing's velocity is set to zero, taking effect for the next move."""
    p1, v1, p2 = 1, 1, 5
    out = []
    for step in range(1, STEPS + 1):
        if vel_zero_at is not None and step == vel_zero_at:
            v1 = 0
        out.append((p1, p2))
        p1 = p1 + v1
    return out


def occupancy(pos, hidden_cell=None, hidden_steps=()):
    run = []
    for step, (a, b) in enumerate(pos, start=1):
        cells = {a, b}
        if hidden_cell is not None and step in hidden_steps:
            cells.discard(hidden_cell)
        run.append(cells)
    return run


def readout(pos, blank=None, blank_steps=()):
    # S_1's readout component: occupancy assigned from positions, with an optional edit
    # that shows one cell as empty at the listed steps.
    return occupancy(pos, blank, blank_steps)


def main():
    claims = []
    unedited = occupancy(positions())
    claims.append(("unedited run is {1,5},{2,5},{3,5}",
                   unedited == [{1, 5}, {2, 5}, {3, 5}]))

    stated_alone = [{1, 5}, {5}, {3, 5}]
    stated_comp = [{1, 5}, {5}, {5}]
    schedules = {
        "step 2 only": (2,),
        "steps 2 and 3": (2, 3),
        "every step": (1, 2, 3),
    }
    alone = {k: occupancy(positions(), 2, s) for k, s in schedules.items()}
    comp = {k: occupancy(positions(vel_zero_at=2), 2, s) for k, s in schedules.items()}
    claims.append(("occlusion of cell 2 at step 2 only gives the first stated run",
                   alone["step 2 only"] == stated_alone))
    claims.append(("occlusion of cell 2 at step 2 only does not give the second stated run "
                   f"(it gives {[sorted(c) for c in comp['step 2 only']]})",
                   comp["step 2 only"] != stated_comp))
    claims.append(("occlusion of cell 2 at every step gives both stated runs",
                   alone["every step"] == stated_alone and comp["every step"] == stated_comp))
    claims.append(("the two stated runs agree up to step 2 and differ at step 3",
                   stated_alone[:2] == stated_comp[:2] and stated_alone[2] != stated_comp[2]))

    # (c) The readout of S_1 without an occlusion edit shows the hidden thing.
    pos = positions(vel_zero_at=2)
    unedited_readout = readout(pos)
    claims.append(("S_1's unedited readout disagrees with P's occupancy at the composite "
                   "occlusion pair", unedited_readout != comp["every step"]))
    edited_readout = readout(pos, 2, (1, 2, 3))
    claims.append(("S_1's readout with the matching edit (cell 2 shown empty at every step) "
                   "agrees with P's occupancy at both occlusion pairs",
                   edited_readout == comp["every step"]
                   and readout(positions(), 2, (1, 2, 3)) == alone["every step"]))

    ok = True
    for text, holds in claims:
        print(("HOLDS " if holds else "FAILS ") + text)
        ok = ok and holds
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
