---
title: "M5 trial build (round 4): expectations and subsets filed before the first run"
created: 2026-12-16
method: "LLM-assisted. Written after M1's runs, before any M5 code was run. Copied from 02_milestones.md M5 'Done when', with the builder's readings marked."
writer: round-4 build agent
accepted_by: nobody
---

# Filed before any M5 run (2026-12-16)

## Inputs (builder's readings, marked R)

- Checker cells: M1(b) `strengthened_v1`, worlds W1..W5, G under the glossary transport and O under the map
  `filed` ({Gen, Kt}) (R1: M5 says "M1(b)'s checker cells for {G, O}"; M1(b) has eight maps for O; the filed one is
  taken). Repeated with `strengthened_v2` (R2: M5 does not name a mode).
- Runner cells: M1(a) part B, Gb, Ob, Cb over F1 = W0..W6, B1, one claim each, span = the world's `run`.
- Disagreement case: M1(a) `strengthened_v2` checker cells for G and O (X008's per-world compile, ten targets), beside
  M1(a) part A runner cells for G and O (R3: M5 names "the runner cells, where G holds"; G holds only in part A,
  so part A's cells are taken).

## Subsets filed (index 0)

- Checker: all 31 non-empty subsets of {W1..W5}.
- Runner: all 255 non-empty subsets of F1 = {W0..W6, B1} (R4: M5 says "the same list"; the checker list holds no
  W0, W6 or B1, which the runner expectations below need, so the runner list is its own).

## Expected

E1. Pres({W1,W5}) = {G, O}, both modes.
E2. Pres(F) = {G} for every filed F holding any of W2, W3, W4 (24 subsets), both modes.
E3. Same-relation column: G's five cells and O's W1, W5 all marked; content count (certified cells not so marked) 0.
E4. Runner relation, singletons: Ob out at W2, W3, W4, W6; Cb out at W2..W6; Gb kept in W0..W6.
E5. W5 is the only world separating Ob from Cb (runner).
E6. Every runner subset holding B1 is reported not comparable for Gb, Ob and Cb (all three are not applicable at B1);
    never as kept or out.
E7. Hand-made tables (in `test_m5.py`, written before the function was run) give their stated answers.
E8. Disagreement case: G is out of the checker column on every non-empty subset of W1..W5 (refuted, NonCircular
    false, every cell); G kept in the runner column on every runner subset not holding B1 (B1: not comparable, part
    A's G is not applicable there); the report has no row that combines the two relations.
E9. Merged and separate relations agree on all 31 F1 subsets in the main case (as the third round found); this is
    not a test of keeping them apart, only a check.

## Note added after the first run (not part of the filing)

E2's count "24 subsets" was an arithmetic slip of the builder: the non-empty subsets of W1..W5 holding any of
W2..W4 number 31 - 3 = 28. The first run's output is kept as `test_m5_output_first_run.txt`; the test now asserts
28, and the verdicts (Pres = {G} on each) were not changed.
