---
title: "M10 step 12: the second agent's computation of every cell and kept list, and the choices the text left"
created: 2026-12-18
method: "LLM-assisted. Written by the second agent of the M10 measured run, from sections 4.2, 7, 8, 10, 22.2 and 22.7 of semantics/spec/06_constructor_bridge/14_m10_measured_run_specification.md, the phase-A record and the fixtures, as .superpowers/bridge/m10_build/rerun_brief.md asks. The code is rerun_m10.py beside this file. The build's claim_m10.py, fill_m10.py, draws_m10.py, calibrate_m10.py, fit.py, operators_m10.py and m10_driver.py were not opened."
writer: the M10 step-12 second agent
accepted_by: nobody
---

# What was computed

`rerun_m10.py` (run from the repository root with `PYTHONPATH=src .venv/bin/python
tests/fable_constructor/fixtures/m10/rerun/rerun_m10.py`, about one minute) writes `report.json`:

- **1728 cells**: main arm only; K1 under `any` (64 accounts × 12 record sets = 768), K2 and K3 under `any`
  (22 accounts each) and under `single` (18 each), × 12 sets (R1, R2_1.1 to R2_4.2, T1 to T3).
- **5 kept lists** (kept on {T1, T2, T3}): K1 any 25 worlds; K2 any 18; K2 single 18; K3 any 18; K3 single 18.
  Under every one of these tables M5's two readings of theory 9 item 11 and both orders give the same kept list
  (asserted).

What the code does, part by part, and what it takes from where:

- **Statements.** The world statements are read from the phase-A record (`record/phase_a.log`) as lines of JSON and
  parsed with M9's `lang_m9.parse`. The record sets are `draws/*.json`; the kinds are `records/kinds.json` (moss,
  rust). A world's exact young's distribution `Y(m, f)`, its survival and its binary64 series come from
  `runner_m9.Law` and `runner_m9.series`; nothing else of the build is called except
  `retention.runner_relation`.
- **The fill (section 8)** is this file's own: for each of the 36 filed fill outputs it refills the prefixed
  reader world named in the payload's `fills`, from R1, with the lines named in the payload's `from_words` kept.
  **All 36 of my fills give the same survival chances and start shares as the filed fill statements, exactly
  (as fractions), and the same `not_kept` and `not_met` lists.** The cells are computed on my fills, not on the
  filed statements' numbers (they are the same).
- **Operator outputs of fills.** Every operator output that has an account changes only `transmit` lines (checked
  against its source's parsed content); the operator applied to a refilled world is therefore the refilled world
  with the output's `transmit` and `weight`.
- **The refits (22.2, 22.7)** are drawn by this file's own draw at the refit design (survival in year 1, the
  year-1 census, 1000 each), seeds 500001 to 500020, from my fill of each fill output, by M9's section 3.2 order
  (survival by kind in the world's kind order with the exact year-1 shares, then the census from the binary64
  series converted exactly). **All 36 × 20 refit records equal the filed refit draws field for field.**
- **The claim (section 7).** Statistics B, S, Y per 7.2 from each set's own design and record; exact laws per 7.3
  with chances and weights as exact fractions, distributions in `decimal` at 60 digits, half-even; tails per 7.4
  with α = 10⁻⁴; K3 by the normal rule with z = 4 and a variance floor of 1, in exact fractions.
- **The tables (10.1)**: one per criterion and reading, the accounts in filing order, `runner_relation` over the
  twelve sets and the filed `subsets` (main).

# Choices the sections left, and what I chose

1. **x_t in year 1.** 7.3 says x_t is "M9's binary64 series, each value converted exactly". I used the binary64
   series for every year, year 1 included, for B (parents in year 1), S and Y; M9's draw uses the exact x₁ for
   broods and survival in year 1. The difference is in the 17th significant digit and moves no cell here.
2. **The weights of the survival fill** ("weighted by W's year-1 start shares within k"): W's own start shares
   (the reader world's, the unstated last state as 1 minus the others), not the shares after the start fill.
   In these worlds no kind with more than one state has a survive line not from words whose fill depends on the
   weights (moss's q is 1 in R1 and in every refit, and rust has one state), so the choice moves nothing.
3. **A scaled survival chance above 1** ("is set to 1 and the kind is listed as `not_kept`"): set to 1 with no
   redistribution to the kind's other states, so q_k is then not met. Did not arise.
4. **Cases the text does not name**, handled as follows and not arising: the states not from words carry no
   weight (they get q_k, the kind `not_met` if the rest does not meet it); W gives them chance 0 (equal chances
   meeting q_k); no start share not from words to scale (left as computed and flagged).
5. **`not_met` for start** is tested for every kind, also a kind whose states are all from words (the
   P2R2a worlds' moss); this agrees with the filed payloads.
6. **Which worlds have a fill.** The fills are taken as filed (section 8 and 22.7: none where every survive and
   start line is from words; the unstated last state counts as not from words). I could not recompute
   `from_words` (section 6.3 and the units rule were not handed to me), so I checked only that each of the eight
   reader worlds with no fill states all its survive and start lines, the last state's included, each with a
   quotation: all eight do.
7. **Accounts and tables.** The accounts are the filed `account` statements (104). An operator output filed with
   `same_content_as` an earlier statement has no account and is in no table. So K2 and K3 under `single` hold the
   18 fill outputs and no operator output (their shifts have the content of the `any` shifts, filed first), and
   under `any` the 18 fills and four shifts (of `P2R2a.larger_total_cost.fill.any` and `P4R1b.fen_hoppers.fill.any`).
   Section 10.2 says "fill outputs and their operator outputs"; I read "their operator outputs" as those that
   are accounts. The filed `family` inputs list the same members in the same order.
8. **A cell with no statistic.** Under K2 on R2_2.2 (a census-only set) no statistic is tested; 7.4's "holds when
   every statistic the criterion tests holds" makes it hold. This decides the K2 shifts' cells on R2_2.2 (holds,
   every other set fails); it touches no T set.
9. **"W cannot give the record at all"** (7.4: no adult of a parent's kind, marked young of a kind W does not
   hatch, a counted year after the series ends) is checked on every part of the record under every criterion,
   K2's census and K3 included. No world here meets any of them.
10. **K3 and statistics of one possible value.** Under K3 every statistic is judged by the normal rule, B's too
    (for example moss young of rust × rust broods: mean 0, variance 0, holds up to 4); P(X = o) = 0 is not
    checked under K3, only the three conditions of item 9.
11. **var_r μ_r** (10.2) is the population variance over the M = 20 refits (divided by 20), as in the law of
    total variance. With the sample variance (divided by 19) every cell is the same (checked by a run of a
    copy).
12. **Binary64 moments** (22.2): the means and variances of each refit's statistic are computed in binary64 by
    this file's own loops (B: per brood mean y·Σ A A p and second moment Σ A A (y p (1 − p) + y² p²), times the
    broods; S and Y binomial), converted exactly, then averaged and tested in fractions.
13. **"A statistic the refills do not give falls back to the account's own moments"** (22.7): read per statistic:
    if any refilled world does not give it, the account's own binary64 mean and variance are used. It never
    happened.
14. **Tails.** pmf by the ratio recurrence from the mode outwards, each tail summed from its far end in; the
    support is tracked exactly (a chance of 0 or 1, a mixture weight of 0), so P(X = o) = 0 is decided exactly.
15. **Crosses and years.** B's crosses are those of the record in the order they appear, with the record's number
    of broods; Y's years are the record's `which`.
16. **Not applicable** (7.6) tested before anything else; no cell is not applicable (every world is sexed, has
    the kinds moss and rust and 17 years).

How close the verdicts sit to the rules (computed after the report by an instrumented run, not part of it): the
nearest exact tail of any statistic is 0.52 × α/2 below or 1.36 × α/2 above the level; the nearest K3 ratio
(o − μ)² / (16 max(v, 1)) is 0.968 below or 1.059 above 1. No cell turns on the 60-digit arithmetic or on
binary64 rounding.

# Where the text was not enough

- **`from_words`** could not be computed from the sections handed to me (6.3); the brief points to the fill
  payloads, and they were used as filed.
- **Operators**: section 10 says "apply the same operator to the refilled world" but the operators' definitions
  were not handed to me; I used the filed operator outputs' difference from their sources (`transmit` lines only),
  which is exact for the operators that have accounts here (`shift`).
- **The refit draw** for a design without broods is not spelled out in 4.2 beyond "follows M9's section 3.2
  exactly"; I drew no broods and took survival then census, and the result equals every filed refit draw.

# A disclosure

While listing the record's `input` events to find the designs, seeds and subsets, one printed line was the start
of the `survivors` input (seq 2924), and showed the first fifteen names of the build's kept list for K1 any before
my code was written. I read no other part of it, nor any `runner_cell` event or `report/phase_a.json`, before
`report.json` was written and committed.

# Comparison with the build's cells (written after report.json was committed)

Compared with `tests/fable_constructor/fixtures/m10/report/phase_a.json` (its `cells` and `relations`), after
`report.json` was committed unchanged:

- **Cells: 1728 of 1728 agree.** The two reports have the same keys (arm, criterion, reading, world, set), and
  every verdict is the same. There is **no difference** to report.
- **Kept lists: 5 of 5 agree**, name for name and in the same order (K1 any 25; K2 any, K2 single, K3 any,
  K3 single 18 each); the build also reports its readings and orders as agreeing.
- Beside the verdicts (not asked for, checked because the build files them): for every cell and every family B,
  S and Y, the number of statistics tested, the number outside and the number decisive in the build's `counts`
  equal mine. So the agreement is not only at the level of verdicts but of which statistics fail.

What the agreement does and does not show: the two implementations agree on this record, where (from the margins
above) no verdict sits within 3% of a rule, every fill and refit draw is reproduced exactly, and none of the
choices 3, 4, 13 and 16 above was exercised. The choices the text left open that did not arise here (a survival
chance above 1, weights or chances of 0, a refill that cannot give a statistic, a decisive condition under K2 or
K3, a cell not applicable) were therefore not tested by this comparison, and two implementations may still read
them differently. Choice 8 (a cell with no statistic holds) and choice 7 (operator outputs filed with
`same_content_as` are in no table) were exercised, and the build read them the same way.
