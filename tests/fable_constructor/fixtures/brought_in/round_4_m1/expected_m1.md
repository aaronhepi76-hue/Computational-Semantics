---
title: "M1 trial build (round 4): expectations filed before the first run"
created: 2026-12-16
method: "LLM-assisted. Written before any code of this build was run. Copied from 02_milestones.md M1 'Done when', plus the builder's own further anchor map (item B9) with its expected verdicts."
writer: round-4 build agent
accepted_by: nobody (no person has accepted any input of this build)
---

# Filed before any run (2026-12-16, 20:15 UTC)

Checker: `src/fable_harness` at commit bbe94755cc4004906eac6f16e4153897c5a04082 (last commit touching it);
working tree for that path clean. A run that finds another commit, or a dirty tree, fails.

## Part (a): X008's own compile, one target per world

A1. `strengthened_v1`: G certified in W1..W5; O certified in W1, W5; O refuted in W2, W3, W4, each at the
    identity pair, witness p0 = 2.
A2. Seven cells marked *same relation*: G in W1..W5, O in W1 and W5. No refuted cell is so marked.
A3. Runner, part A: O fails 54/80 (W2), 80/80 (W3), 80/80 (W4), 20/120 (W6); G holds everywhere it applies.
A4. Runner, part B: Ob fails 54/67 in W2; Cb fails 40/80 in W5 and 21/120 in W6 (and fails where Ob fails).
A5. Refusals: T1 four reasons, two with lines 107 and 108, two with none; W7 one; M one; Xb three, lines 33, 34, 35.
A6. `strengthened_v2`: every compiled cell (10) has conjunct `NonCircular` = false with rule `read_port_assigned`,
    read from the conjunct statuses / NC rule details, not the envelope's counterexample.

## Part (b): one target, one question per world

Target: every parameter (p0, sAA, sAa, saa, t) a component at W0's value; one joint edit per world W1..W5;
question per world, contract {id, e_W}. Bounds [0,1] and positivity (mean survival > 0) in each update relation,
both sides. Variant G under the glossary transport. Variant O (no t port, update passes 1/2) under the anchor map
filed in `anchor_maps.json` as `filed`: O_Gen -> [Gen, Kt], each O parameter component -> its counterpart.

B1. Both modes: G certified W1..W5.
B2. Both modes: O certified W1, W5; refuted W2, W3, W4 at each world's own edit (pair e_W, not id).
B3. In W2, O's conjuncts `NonVacuous` and `NonCircular` are false as well (F1 false everywhere O is refuted).
B4. Every certified cell (G x5, O in W1 and W5) marked *same relation* (computed target side after transport).
B5. Every refutation's witness reported as no world's state.
B6. The seven distinct anchor maps of round 3's swap give round 3's filed verdicts (strengthened_v1, bounded):
    filed {Gen,Kt}: c r r r c at e_W; {Gen}: all r at id; glossary: all r at id; {Gen,Kt,Init}: all r at id;
    {Gen,Kt,KsAA}: all r at id; {Gen,Init,KsAA,KsAa,Ksaa}: all r at id; {Gen,Kt,KsAA,KsAa,Ksaa}: all r at id.
B7. Probe worlds: Wc (sAA 1/100, rest W0) gives O certified; Wt (p0 1/2, t 51/100) gives O refuted.
B8. Timeouts recorded as `timeout`; a timed-out cell is re-run once and both results kept.
B9. Further map, stated here by this build's writer (not the try's writer), before any run:
    **O_Gen -> [Gen, Kt, KsAa]**, other anchors as in `filed`.
    Expected (low confidence; by analogy with round 3's S1e, which adds KsAA): O refuted in all of W1..W5 at
    the identity pair. Reported whatever it gives.
