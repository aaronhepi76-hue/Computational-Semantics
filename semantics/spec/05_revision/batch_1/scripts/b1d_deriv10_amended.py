"""Batch 1 drafting: Derivation 10 on the amended text (LLM-assisted; throwaway).

Bears on: question R1.5, option A (finding B-01: the extended contract admits
each edit addressed to one thing for the other as well, and the in-line edits
whose exchanged counterparts would leave the line are stated exclusions) and
determined repair W1.8 (finding D-07: the initial-state components are not
declared background in P and are assembly background in S_1).

Encodes the candidate draft's Derivation 10
(.superpowers/audit/2026-12-10-revision/revision/batch_1/candidate/cfs_revision_draft.md,
draft line 835 for the primitive layer and its contract, draft line 841 for S_1,
draft line 845 for the exchange and the relabelled rival; later lines 837 and
839, unchanged, for the occlusion runs). Six cells 0 to 5, no wraparound, no
clamping, three steps; the first thing starts at cell 1 with velocity 1, the
second rests at cell 5. Edits: displace a thing at a step, set a thing's
velocity at a step, occlude a cell, swap the identities, and compositions of
two single edits. An occlusion hides its cell at every
step, which is the reading under which later line 839's two runs come out as
stated. Velocity ranges are not stated in the text; the script tries
-1..1, -2..2 and -3..3. Standard library only; it does not import or run the
harness. Exit status 0 only if every claim holds on these cases. A finite check,
not a proof.
"""
import sys
from itertools import combinations

FAILS = []


def claim(text, ok):
    print(("holds : " if ok else "FAILS : ") + text)
    if not ok:
        FAILS.append(text)


INIT = {1: (1, 1), 2: (5, 0)}


def trajectory(thing, edits):
    """edits: dict (kind, step) -> value for this thing."""
    p, v = INIT[thing]
    vel = {1: v, 2: v}
    for (kind, step), val in edits.items():
        if kind == "vel":
            vel[step] = val
    out, cur = [], p
    for s in (1, 2, 3):
        if ("pos", s) in edits:
            cur = edits[("pos", s)]
        out.append(cur)
        if s < 3:
            cur = cur + vel[s]
    return out


def thing_edits(edit, thing):
    return {(k, s): v for (t, k, s, v) in edit if t == thing}


def run(edit):
    """Trajectories of the two things (after a swap, if any) and the occupancy field."""
    tr = {t: trajectory(t, thing_edits(edit, t)) for t in (1, 2)}
    if any(k == "swap" for (_, k, _, _) in edit):
        tr = {1: tr[2], 2: tr[1]}
    hidden = frozenset(c for (_, k, _, c) in edit if k == "occ")
    occ = [frozenset(tr[t][s - 1] for t in (1, 2)) - hidden for s in (1, 2, 3)]
    return tr, occ


def in_line(edit):
    tr, _ = run(edit)
    return all(0 <= q <= 5 for t in (1, 2) for q in tr[t])


def exchange(edit):
    return frozenset(((3 - t) if t in (1, 2) else t, k, s, v) for (t, k, s, v) in edit)


def singles(vrange):
    out = []
    for t in (1, 2):
        for s in (1, 2, 3):
            for c in range(6):
                out.append(frozenset({(t, "pos", s, c)}))
        for s in (1, 2):
            for v in vrange:
                out.append(frozenset({(t, "vel", s, v)}))
    for c in range(6):
        out.append(frozenset({(0, "occ", 0, c)}))
    out.append(frozenset({(0, "swap", 0, 0)}))
    return out


def profile(edits, thing):
    prof = {}
    for e in edits:
        for (t, k, s, v) in e:
            if t == thing:
                prof.setdefault((k, s), set()).add(v)
    return prof


def main():
    for k in (1, 2, 3):
        vr = range(-k, k + 1)
        S = singles(vr)
        pairs = [a | b for a, b in combinations(S, 2)
                 if len({(t, kk, s) for (t, kk, s, _) in a | b}) == 2]
        allx = S + pairs
        contract = [e for e in allx if in_line(e) and in_line(exchange(e))]
        cset = set(contract)
        dropped = [e for e in allx if in_line(e) and not in_line(exchange(e))]
        dsingles = sorted(sorted(e)[0] for e in dropped if len(e) == 1)
        print(f"   velocities -{k}..{k}: {len(contract)} edits in the contract; "
              f"{len(dropped)} in-line edits are stated exclusions, {len(dsingles)} of them single: {dsingles}")
        claim(f"R1.5 A (velocities -{k}..{k}): the contract of draft line 835 is closed under the exchange",
              all(exchange(e) in cset for e in contract))
        claim(f"R1.5 A (velocities -{k}..{k}): the two things' port profiles agree port by port "
              f"(clause 4 under the exchange)", profile(contract, 1) == profile(contract, 2))
        if k == 1:
            claim("R1.5 A (velocities -1..1): the closure drops exactly 5 single edits", len(dsingles) == 5)
        sep = frozenset({(1, "pos", 1, 0)})
        tr, _ = run(sep)
        # t_1 ties model thing i to target thing i; the rival ties model thing 1 to target thing 2.
        # Both translate the edit as t_1 does, so the model moves its first thing. The target's first
        # thing moves: t_1 matches it, the rival predicts a move of the target's second thing.
        target_moves = [t for t in (1, 2) if tr[t] != run(frozenset())[0][t]]
        rival_predicts = [3 - t for t in target_moves]
        claim(f"Derivation 10 (velocities -{k}..{k}): displacing the first thing is in the contract and "
              f"separates t_1 from the relabelled rival", sep in cset and target_moves == [1] and rival_predicts == [2])

    _, base = run(frozenset())
    _, occ = run(frozenset({(0, "occ", 0, 2)}))
    _, occv = run(frozenset({(0, "occ", 0, 2), (1, "vel", 2, 0)}))
    _, sw = run(frozenset({(0, "swap", 0, 0)}))
    claim("Derivation 10: unedited occupancy runs {1,5},{2,5},{3,5}", base == [{1, 5}, {2, 5}, {3, 5}])
    claim("Derivation 10: under the occlusion of cell 2 it runs {1,5},{5},{3,5}", occ == [{1, 5}, {5}, {3, 5}])
    claim("Derivation 10: with the hidden thing's velocity set to 0 it runs {1,5},{5},{5}",
          occv == [{1, 5}, {5}, {5}])
    claim("Derivation 10: the occlusion composed with the velocity edit stays in the contract",
          in_line(frozenset({(0, "occ", 0, 2), (1, "vel", 2, 0)})) and
          in_line(exchange(frozenset({(0, "occ", 0, 2), (1, "vel", 2, 0)}))))
    claim("Derivation 10: on the sensory contract (baseline, occlusion, swap) the last occupancy is {3,5} "
          "throughout, so non-circular dependence fails", base[2] == occ[2] == sw[2] == {3, 5})
    claim("Derivation 10: the swap is invisible in the occupancy field", sw == base)

    print(f"{len(FAILS)} claim(s) failed")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
