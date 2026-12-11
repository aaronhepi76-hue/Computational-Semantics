"""Batch 1 analysis, Derivation 10's bounded line and the exchange of the two things (LLM-assisted; throwaway).

Bears on: question R1.5 (finding B-01: is the extended contract of Derivation
10 meant to be closed under exchanging the two things, with the in-line edits
that closure drops listed as stated exclusions), options A and B.

Encodes the primitive layer of later line 834 (six cells 0 to 5, no
wraparound, no clamping, three steps; the first thing starts at cell 1 with
velocity 1, the second rests at cell 5), single displacement and velocity edits
(displace thing i at step s to cell c; set thing i's velocity at step s to v),
the rule that an edit whose trajectory leaves the line is outside the contract
(later line 834), clause 4 of the kind relation (later line 165) read port by
port with identity value maps, and the separation of t1 from its relabelled
rival by displacing the first thing (later line 844). Velocity ranges are not
stated in the text; the script tries -1..1, -2..2 and -3..3. Occlusion and
swap edits are addressed to neither thing alone and are not counted. Standard
library only; it does not import or run the harness. Exit status 0 only if every
claim holds on these cases. A finite check, not a proof.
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


def in_line(edit):
    """edit: frozenset of (thing, kind, step, value)."""
    for thing in (1, 2):
        e = {(k, s): v for (t, k, s, v) in edit if t == thing}
        if any(q < 0 or q > 5 for q in trajectory(thing, e)):
            return False
    return True


def exchange(edit):
    return frozenset((3 - t, k, s, v) for (t, k, s, v) in edit)


def singles(vrange):
    out = []
    for t in (1, 2):
        for s in (1, 2, 3):
            for c in range(6):
                out.append(frozenset({(t, "pos", s, c)}))
        for s in (1, 2):
            for v in vrange:
                out.append(frozenset({(t, "vel", s, v)}))
    return out


def profile(edits, thing):
    """For each port of `thing`, the set of target values some edit in `edits` gives it."""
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
        inl = [e for e in S if in_line(e)]
        closed = [e for e in inl if in_line(exchange(e))]
        dropped = [sorted(e)[0] for e in inl if e not in closed]
        pairs = [a | b for a, b in combinations(S, 2)
                 if len({(t, kk, s) for (t, kk, s, _) in a | b}) == 2]
        pin = [e for e in pairs if in_line(e)]
        pclosed = [e for e in pin if in_line(exchange(e))]
        print(f"   velocities -{k}..{k}: single edits in line {len(inl)}, exchange-closed {len(closed)}; "
              f"pairs in line {len(pin)}, exchange-closed {len(pclosed)}")
        print(f"   in-line single edits the closure drops: {dropped}")
        p1, p2 = profile(inl, 1), profile(inl, 2)
        claim(f"B-01 (velocities -{k}..{k}): on the in-line contract the two things' port profiles differ, "
              f"so clause 4 fails under the exchange", p1 != p2)
        c1, c2 = profile(closed, 1), profile(closed, 2)
        claim(f"R1.5 option A (velocities -{k}..{k}): on the exchange-closed part the profiles match port by port",
              c1 == c2)
        claim(f"R1.5 option A (velocities -{k}..{k}): the closed part is closed under the exchange",
              all(exchange(e) in set(closed) for e in closed))
        claim(f"R1.5 option A (velocities -{k}..{k}): the closure drops at least one in-line edit, "
              f"which a stated exclusion must then list", len(dropped) > 0)
        sep = frozenset({(1, "pos", 1, 0)})
        claim(f"R1.5 option A (velocities -{k}..{k}): displacing the first thing stays in the closed part "
              f"and moves only the first thing, so the relabelled rival is still separated",
              sep in set(closed) and trajectory(1, {("pos", 1): 0}) != trajectory(1, {})
              and trajectory(2, {}) == [5, 5, 5])
        claim(f"Derivation 10 (velocities -{k}..{k}): unedited trajectories are 1,2,3 and 5,5,5",
              trajectory(1, {}) == [1, 2, 3] and trajectory(2, {}) == [5, 5, 5])

    print(f"{len(FAILS)} claim(s) failed")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
