#!/usr/bin/env python3
# LLM-assisted. Batch 3 of the CFS revision (transports), repair round of 03_amendments.md.
#
# Bears on: finding N3-04 (carried item 4, Derivation 10), the sibling clause the sceptic
# left open at draft line 841 (the translation of a displacement or velocity edit at the
# first step), ruling 12 of batch 3, and amendment 3.20 as corrected. No question R3.k is
# decided here: the check is whether the fidelity claim of Derivation 10 fixes the
# translation, so that stating it is a determined repair.
#
# Encodes the definitions as the candidate draft
# (.superpowers/audit/2026-12-10-revision/revision/batch_3/candidate/cfs_revision_draft.md)
# states them, by reusing the encoding of b3d_episode_transports.py (same directory):
# organizations, footprints and solution sets (draft lines 111 to 121), background and
# restriction (draft lines 127, 129), transports (draft line 246), (F1) and (F2) (draft
# lines 334, 338, 340), and Derivation 10's P, S_1 and t_1 (draft lines 835 and 841).
# In that encoding a displacement or velocity edit at step 1 is an edit of P's component
# that assigns the thing's initial position and velocity, which P does not declare as
# background (draft line 835).
#
# Claims:
#   F1  Under the translation the corrected amendment 3.20 states (a first-step edit goes
#       to the same change of that thing's initial-state component of S_1), t_1 satisfies
#       (F1) and (F2) at every pair of the extended contract that has a first-step factor.
#   F2  At every first-step single edit that changes a thing's initial position or
#       velocity, every solution (F2) requires of S_1 at the translated pair differs from
#       the unedited initial state of that thing, so any translation that leaves that
#       initial-state component of S_1 unreplaced fails (F2) there: the fidelity claim fixes
#       that the translated edit replaces it, with the solutions the stated translation gives.
#   F3  Leaving first-step edits untranslated fails (F2) at some first-step pair.
#   F4  Translating a first-step edit as the same edit at the second step fails (F2) at
#       some first-step pair.
#
# Universe: that of b3d_episode_transports.py (positions 0 to 5, velocities -1 to 1, three
# steps, single edits and composites of two, the swap left out). A plain run takes about
# 10 seconds. Prints one line per claim; exits 0 only if every claim holds. A finite check
# in the script's model, not a proof for every admitted change.

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import b3d_episode_transports as ep  # noqa: E402


def has_first_step(a):
    return bool(a[2]) or bool(a[3])


def main():
    P, S1, Q, t1, r, tQ = ep.build()
    singles_raw = ep.single_edits()
    singles = [ep.effect(e) for e in singles_raw]
    universe = {ep.IDENT}
    universe.update(singles)
    for a1 in singles:
        for a2 in singles:
            universe.add(ep.compose(a2, a1))
    allP = tuple(P.comps)
    C_ext = sorted((a for a in universe if ep.sol(P, allP, a)), key=repr)
    first = [a for a in C_ext if has_first_step(a)]
    claims = []

    bad = [a for a in first if not (ep.f1_at(t1, a) and ep.f2_at(t1, a))]
    claims.append((f"F1 t_1 with first-step edits translated into the same change of S_1's "
                   f"initial-state component satisfies (F1) and (F2) at all {len(first)} pairs "
                   f"with a first-step factor", bool(first) and not bad))

    # F2: the solutions (F2) requires at a changing first-step single edit all differ from
    # the unedited initial state of the thing edited.
    unedited = {1: (1, 1), 2: (5, 0)}
    all_s1 = S1.ports_of(tuple(S1.comps))
    checked = 0
    fixed = True
    for e in singles_raw:
        if e[0] not in ("disp", "vel") or e[2] != 1:
            continue
        _, i, _, val = e
        x0, v0 = unedited[i]
        if (e[0] == "disp" and val == x0) or (e[0] == "vel" and val == v0):
            continue
        a = ep.effect(e)
        if a not in C_ext:
            continue
        required = ep.image(t1, ep.sol(P, allP, a), all_s1)
        xi, vi = all_s1.index(ep.pname("s_", "x", i, 1)), all_s1.index(ep.pname("s_", "v", i, 1))
        checked += 1
        if not required or any((z[xi], z[vi]) == (x0, v0) for z in required):
            fixed = False
    claims.append((f"F2 at all {checked} on-line first-step edits that change an initial position "
                   f"or velocity, (F2) requires solutions none of which keeps that thing's "
                   f"unedited initial state, so a translation leaving S_1's initial-state "
                   f"component unreplaced fails", checked > 0 and fixed))

    untranslated = ep.Transport(P, S1, t1.lam, t1.rename,
                                lambda a: (a[0], a[1], frozenset(), frozenset(), a[4]))
    claims.append(("F3 leaving first-step edits untranslated fails (F2) at some first-step pair",
                   any(not ep.f2_at(untranslated, a) for a in first)))

    def later(a):
        moved = []
        for slot in (0, 1):
            init = {(k, 2): v for (k, s), v in a[2 + slot]}
            d = dict(init)
            d.update(dict(a[slot]))
            moved.append(frozenset(d.items()))
        return (moved[0], moved[1], frozenset(), frozenset(), a[4])

    shifted = ep.Transport(P, S1, t1.lam, t1.rename, later)
    claims.append(("F4 translating a first-step edit as the same edit at the second step fails "
                   "(F2) at some first-step pair",
                   any(not ep.f2_at(shifted, a) for a in first)))

    ok = True
    for text, holds in claims:
        print(("HOLDS " if holds else "FAILS ") + text)
        ok = ok and holds
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
