---
title: "Constructor bridge 13: specification of milestone M9, world lines for the sealed problem (sexes, parent-of-origin transmission, unequal numbers from the two parents, a factor carried by the egg, a yearly series), records drawn from such a world, and their comparison with the bench generator's"
created: 2026-12-17
status: draft
method: "LLM-assisted. Written by the agent that builds M9, before any M9 code, from M9's text and its row of the bring-in table in 02_milestones.md (with the rules for every milestone and M10), the parts of 03_evidence_from_build_sessions.md M9 cites (X005, X006 and X015 to X019 in section 4; X020 and X021 in section 3), sections 3, 4.1 to 4.5 and 9 of 01_bridge_theory.md, the M2 specification (opening sections, sections 2 and 3), the M4 specification (sections 2, 3 and 5), the M6 specification (sections 1 to 3), the M3 record as built and src/fable_constructor/ (record.py, replay.py), and the bench generator: gen.py and mech.py of X005 with its README.md and L0_notation.txt (read; X005's hidden/ folder, its records files and its baseline outputs were not opened). The generator's draw_instance was run from a scratch copy at two seeds the agent chose, and the generator's mech.py functions were run from that copy to compute the laws, spreads and control figures of sections 4 to 8; no code of M9 existed then. Revised in stage 2 after a reading by a second agent (its findings and their answers are section 14), under the orchestrating session's rulings for stage 2; the revision was written before any M9 code ran, and section 15 records the build. Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests, the files of M1 to M8 or the other files of the proposal."
sources:
  - semantics/spec/06_constructor_bridge/02_milestones.md
  - semantics/spec/06_constructor_bridge/01_bridge_theory.md
  - semantics/spec/06_constructor_bridge/03_evidence_from_build_sessions.md
  - semantics/spec/06_constructor_bridge/05_m2_language_and_record_specification.md
  - semantics/spec/06_constructor_bridge/06_m3_record_as_built.md
  - semantics/spec/06_constructor_bridge/07_m4_grain_span_and_origin_specification.md
  - semantics/spec/06_constructor_bridge/09_m6_operators_specification.md
  - src/fable_constructor/record.py
  - src/fable_constructor/replay.py
  - tests/fable_constructor/fixtures/m2/lang_m2.py
  - tests/fable_constructor/fixtures/m4/lang_m4.py
  - tests/fable_constructor/fixtures/m6/lang_m6.py
  - .superpowers/construction/env/work/experiments/X005_blind_proposers/gen.py
  - .superpowers/construction/env/work/experiments/X005_blind_proposers/mech.py
layer: semantics (specification for a proposal; see ADR-0005)
---

# Constructor bridge 13: specification of M9

**What M9 does not show, first.** For any change of a world's values the match with the generator is decided by
the yearly series, which has no noise, and not by the draws: all four controls differ from G1's series (by 0.0587,
0.0587, 0.909 and 0.0436), and the series is compared within 1e-12. The draws test the runner's way of drawing
records and the one pair of worlds the series cannot tell apart, C1 against C2 (C1, two units from the father with
the bias in mothers; C2, two units from the mother with the bias in fathers): their series are equal exactly, and the
broods tell them apart. The controls' survival rows repeat G1's draw for draw and are no test. A control whose
mother's weight is 4 instead of 5 (C4) is near the line in the tolerance's unit (its largest brood difference is about
1.1 tolerances by the law) and is separated by the broods in most sets of draws, not in all. **Both sides read one
parse**: the generator's parameters are derived from each world by M9's own reader, so an error of the reader that
changes both sides alike is seen by no comparison; what ties G1 and G2 to the generator is a test that runs the
generator's `draw_instance` at seeds 9101 and 9102 and finds these parameters. The egg factor and the worlds of
three and four kinds of unit have no generator side: they are compared with an independent law that a second agent
wrote from this file's text (every Y(m, f) exactly, every series bit for bit), and the weighting of parents by
survival, which no world of the generator's family can show, with one cross of a world S1 worked by hand. The
comparison rule is held by constructed cases on each side of a tolerance, the summary routine by a record worked by
hand, and replay's power to fail by a record with one draw changed (section 16). Every world below was written by an agent that had read the generator and
its README, which states the shape of X005's instance A, so every world here is an answer holder's world (C002), a
conjecture and unadmitted (M2 spec, decisions 12 and 12a); a match does not show that anyone without the generator
would write such a world, and it shows nothing about M10's newness. The generator's instances compared are drawn at
seeds this agent chose, not X005's instances A and B, whose parameters are the bench's answer key (decision 4). M9
gives no way to keep a world statement from a reader of the record, and runs no claim in a sexed world; both are
M10's to specify. Nothing is compiled to the checker. The report opens with this paragraph. [Marr:A]

M9 adds to the constructor's language a kind of world, the **sexed world**, with lines for two sexes,
parent-of-origin transmission, unequal numbers of units from the two parents, a factor carried by the egg and a
yearly series; a runner that computes such a world's yearly series and draws records from it; the bench generator's
mechanism written as worlds in these lines; and a comparison of records drawn from those worlds with records the
generator's own code draws. "M9" and "M10" are the milestones' texts in `02_milestones.md`; "theory" is
`01_bridge_theory.md`; "evidence" is `03_evidence_from_build_sessions.md`; "M2 spec", "M4 spec", "M6 spec" are files
05, 07 and 09 of this folder and "M3 as built" is file 06; "the generator" is X005's `gen.py` with `mech.py`, cited by
function and line. The language with M9's lines is called **L5** (L4 is M6's). Where M9's text and this
specification differ, this file governs and says why (section 12).

**What the owner has said that bears on M9.** The answers recorded in the M2 spec's opening sections apply: on
observation, "If that functionality is missing, don't add it. Just leave as is" (no world is admitted from a filed
measurement; the records drawn here are a world's, not observations); on worlds a model writes, the owner, told
that a verdict on a made-up world can show where two accounts disagree but cannot say which is false, answered
"Which is false because the world in this situation is like a conjecture? If so, that's fine." (ledger, section 8),
which the orchestrating session reads as: a world that a search or a model writes is itself a conjecture. The owner's instruction for this run is
to build through to the last milestone without stopping to consult, leaving files 01 to 03 as they stand. Each
decision says what is decided and why; a choice on a point theory section 9 leaves to the owner is marked **(the
specification's own)** and listed in section 11.

## 1. Where things are

**Decision 1.** Stage 2 builds:

| File | What |
|---|---|
| `tests/fable_constructor/fixtures/brought_in/x005/gen.py`, `mech.py` | the generator, copied unchanged (sha256 prefixes `7b67262854b11b39`, `923d109495565f51`), with entries in `fixtures/MANIFEST.json`; nothing else of X005 is copied |
| `tests/fable_constructor/fixtures/m9/lang_m9.py` | the reader of L5 (section 2): its own reader for sexed worlds; every other block handed to `lang_m6.parse` unchanged |
| `tests/fable_constructor/fixtures/m9/runner_m9.py` | the runner (sections 2.4 and 3): the exact law of a sexed world, its yearly series in binary64, and draws |
| `tests/fable_constructor/fixtures/m9/generator_m9.py` | the generator side (section 4.5): derives the generator's parameters from a sexed world; runs the brought-in generator in a process of its own (`python -I -B`), which writes nothing beside it; computes the tolerances' spreads (section 6.3) |
| `tests/fable_constructor/fixtures/m9/m9.l5` | the worlds G1, G2 (the generator's), N1, N2, H1 and the controls C1 to C4 (sections 4 and 5) |
| `tests/fable_constructor/fixtures/m9/ill_formed_m9.l5` | the ill-formed blocks of section 2.5, written out in full, with their exact (line, code) pairs in `expected_m9.json`, filed before the reader first runs |
| `tests/fable_constructor/fixtures/m9/expected_m9.json` | every expectation of section 8 with its source, and the per-statistic tolerances of section 6.3, filed and committed before `runner_m9` first runs |
| `tests/fable_constructor/fixtures/m9/m9_driver.py` | files statements and inputs, makes the draws on both sides, files the comparisons, replays, writes the report |
| `src/fable_constructor/draws.py` | language-free and case-free: the summaries of a set of draw payloads and the comparison of two sets under a tolerance table (section 6); the record's rules for a draw and a comparison are in `record.py` (7.2) |
| `tests/fable_constructor/test_m9.py` | the test |

**Decision 2: a change to M3's record**, in its own commit before M9's code, with the M2 to M8 tests run after it:
`record.py` gains the event kinds `draw` and `comparison`, their writers in `WRITERS_OF_KIND` (`draw`: `runner`;
`comparison`: a machine), their read rules (section 7.2), and the input roles `draw_design`, `seeds`, `summaries`
and `generator_parameters` (the role `tolerance` is M4's, reused with another value, 7.1); `replay.py` replays a
`draw` as it replays a `runner_cell` (the same branch, by the runner's name and sha256, comparing every payload key
outside `RUNNER_CELL_META`), lists its rows under a key of their own, `draws`, compares a generator-side draw's years
within the series' tolerance (3.3), and lists draws among the events a replay reads. Nothing else in either file
changes. *Why:* the record refuses an unknown kind or role (M2 spec,
section 3.2); a draw is not a claim's cell (it has no claim and no verdict) and a comparison reads two sets of
draws, so filing either as a `runner_cell` would give that kind's `verdict` field a second meaning that M5 (which
raises on an unknown verdict) would meet. M6b added the `search` kind the same way. Because other agents commit in
this working tree, the commit stages `record.py` and `replay.py` by name after checking that their diff is this
change alone.

The parser, runner and generator side are fixture code (M3 B1: the package knows no language and no case);
`draws.py` reads only payload fields (kinds, counts, shares), as `origin.py` does for M4.

## 2. The language: L5

L5 is L4 (M6 spec, section 2) with the sexed world. Everything not named here is as in L2 to L4: blocks, `end`,
comments, exact numbers (`-?digits` or `-?digits/digits`; M2 spec, section 2.1), refusals that fill nothing and say
what was not read without listing forms or offering a repair (M2 decision 8), references and identity (M2
decisions 9, 10 and 15). [Marr:A]

### 2.1 The reader and its routing

`lang_m9.py` (`PARSER_VERSION = "lang_m9 1"`, reader label `L5`) reads a whole source by running `lang_m6.parse`
on it, so that every block keeps the line numbers, reader label (L2, L3 or L4), refusals and content digest
`lang_m6` gives it. **A `world` block with a line, comments removed, whose first word is `sexes` is then read again by
L5's reader in its place**: its refusals and parsed content are cleared and L5's are put there, with reader label
`L5`. (`lang_m6` itself hands such a block to `lang_m2.parse_world`, which refuses its `sexes`, `transmit` and
other new lines as `unknown_line` and reads the rest as an L2 world; that reading is discarded.) References are
resolved by `lang_m2.resolve` over every source in filing order, as M6 does. A block's id is the header's second
word, whatever it holds: an id with dots (`M10.sealed`) is accepted in a sexed world, as in any block. No earlier source on file has a line whose first word is `sexes`, so no block
filed before M9 changes reader (asserted, section 8.1).

### 2.2 The lines of a sexed world

| Line | Form | Required | Meaning; refused for |
|---|---|---|---|
| sexes | `sexes female male` | yes, once | Two sexes. Each young is female or male with chance 1/2, independently of its state; its mother is an adult female and its father an adult male; adults mate at random. Nothing but transmission depends on sex. Any other words: `unknown_line` (and then `missing_line`) |
| heredity | `heredity copying` | yes | As L2. `blending`: `sexed_not_run` (and then `missing_line`) |
| locus | `locus <L>: <units>` | yes, once | The kinds of hidden unit, two to four, different, each named by **one ASCII letter**, case-sensitive (`X` and `x` are two units) (`unit_name` otherwise); their order is the line's. A second `locus` line: `sexed_one_locus` (at the line; the first is used) |
| per-organism | `per-organism <n>` | yes | Each individual carries n units, an integer 1 ≤ n ≤ 6 (a fraction such as `3/2`, or n outside: `value_out_of_range`; and then `missing_line`) |
| transmit | `transmit mother <a>`, `transmit father <b>` | both | A young gets a units from its mother and b from its father, a, b ≥ 0 integers (a fraction: `value_out_of_range`, and then `missing_line`; a word other than `mother` or `father`: `unknown_line`); a + b = n (`transmit_sum`, block level). **Unequal numbers from the two parents** are a ≠ b; a parent may give none |
| weight | `weight <mother|father> <unit> <w>` | no | **Parent-of-origin transmission**: in a parent of that sex, a unit of that kind is drawn with weight w > 0 against the weights of the other kinds (`value_out_of_range` for w ≤ 0; `not_an_allele` for a unit the locus lacks; `weight_not_used` when that sex transmits 0 units; a second line for the same sex and unit, `second_line`). A unit kind with no line has weight 1 in that sex: the runner's rule, as L2's unstated `pass` is 1/2 (decision 9) |
| egg | `egg <F>: <states>` | no, at most once | **A factor carried by the egg**: every individual carries the factor F in one of its states (two to four, word names without `/`, each once; otherwise `value_out_of_range`); it is passed only from the mother, in her egg. An `egg` line without the colon after F, or with no state, is `unknown_line`. A refused `egg` line leaves the factor absent (the slot is empty and the factor is optional, so no `missing_line` follows): states are then bare genotypes |
| egg-pass | `egg-pass <key> <state> <share>` | no | The chance that a mother of the key puts that state of F in her egg. A key is either a state of F (every mother carrying it) or a whole state (section 2.3) of the mother (`AA/on`), so that the mother's units may set the egg; a key that is neither is `not_a_state`, a second state that is no state of F `not_an_egg_state`, a share outside [0, 1] `value_out_of_range`; one world uses one form of key, the form of its first `egg-pass` line read, and a line of the other form is refused at the line (`egg_keys_mixed`). For each key named, the shares over F's states sum to exactly 1 (`value_out_of_range`, block level); a mother no key names puts her own state of F in her egg (the runner's rule, decision 9). Without an `egg` line: `not_an_egg_state` |
| shows | `shows <kind>: <states>` | yes | The kind seen by eye, at hatching and for life, of each state listed. Every state is listed exactly once over the block's `shows` lines (`missing_line`, one per state not listed, block level). **A `shows` line is read whole or refused whole**: a line naming a state listed by an earlier line, or a kind named by an earlier line, is `second_line`; a line naming something that is no state is `not_a_state`; a refused line lists none of its states, so a state it named that no other line lists is also `missing_line`. Kinds are ordered by their `shows` lines; the states inside one line are stored in state order (2.3), not as written |
| survive | `survive <state> <chance>` | every state | The chance that a young in that state lives to breed, in [0, 1] (`value_out_of_range`; in a sexed world a survival is a chance, not L2's weight) |
| start | `start <state> <share>` | every state but the last, or all | The shares of the states among young at hatching in year 1, as L2's start shares over states |
| years | `years <n>` | yes | **A yearly series**: one generation a year, the population counted at hatching each year, for years 1 to n, n ≥ 1 (`value_out_of_range`; and then `missing_line`). `run` is not read in a sexed world (`unknown_line`) |

A `pass` line in a sexed world is refused (`sexed_not_run`): transmission there is by `transmit` and `weight` lines.
A line of any other kind is `unknown_line`; a number not written as an exact number is `number_not_read`. Repeated
lines are `second_line` as in L2. The `egg-pass`, `shows`, `survive` and `start` lines name states (2.3); while the
locus or the per-organism count is not read, no state is known and those lines are not checked: the block is refused
by the code that left the slot empty and by its `missing_line` (decision 18).

**Parsed content** (its digest by M2's rule, over `{kind, content}` without id, name words, line numbers or
comments): `sexes`, `heredity`, `locus`, `units`, `per_organism`, `transmit` (`{mother, father}`), `weight` (only the
stated lines, `{mother: {unit: w}, father: {unit: w}}`), `egg` (`{name, states}` or `null`), `egg_pass` (only the
stated lines, `{key: {state: share}}`), `states` (2.3), `shows` (`[[kind, [states]], ...]` in the written order),
`kinds`, `survive`, `start` (stated lines only), `years`. A world that states `weight father X 1` and one that leaves
it out run the same and have different digests: identity is textual (M2 decision 15). The order of the `shows` lines
is kept (it is the kinds' order); the order of the states within a `shows` line and of the `survive`, `start`,
`weight` and `egg-pass` lines is not.

### 2.3 States and their order

A **genotype** is a multiset of n units, written as n letters in the locus line's order (with units X, Y and n = 3:
`XXX`, `XXY`, `XYY`, `YYY`). Genotypes are ordered as `itertools.combinations_with_replacement(units, n)` gives them.
Without an egg factor a **state** is a genotype; with one, it is `<genotype>/<F state>`, ordered genotype outer and
F's states inner in the `egg` line's order. All distributions, sums and draws run over states in this order.

### 2.4 What a sexed world means as a step of a run

The run's state in year t is x_t, the shares of the states among young at hatching; x_1 is the `start` lines. One
year, x_t to x_{t+1}:

1. **Survival.** An adult in state s has weight x_t(s)·surv(s); the adults' shares A(s) are these weights over their
   sum w̄. Sex is independent of state and survival does not depend on sex, so adult females and adult males have the
   same shares A.
2. **Mating.** Each young of year t+1 has a mother in state m and a father in state f with chance A(m)·A(f).
3. **Transmission of units.** The young's genotype is the a units drawn from the mother's n and the b units drawn
   from the father's n, together. Each parent's units are drawn **one at a time without replacement**; at each draw
   a unit kind u left c_u times in the parent is drawn with chance c_u·w(sex, u) / Σ_v c_v·w(sex, v). This is the
   generator's `draw_dist` (mech.py lines 21 to 37), generalised from two kinds of unit to the locus's kinds.
4. **The egg factor.** The young's state of F is drawn from the `egg-pass` shares of the mother's key (her state of
   F, or her whole state), independently of the units drawn; the father's state of F plays no part.
5. x_{t+1}(s) = Σ_{m,f} A(m)·A(f)·Y(m, f)(s), where Y(m, f) is the young's distribution over states from 3 and 4.

The **yearly series** is x_1 to x_n and, from it, each kind's share at hatching each year (the sum over its states).
It is the population's expected shares, without sampling, as the generator's `history` is. If w̄ = 0 in some year,
no later year is defined; the series ends there and says so (`extinct_after: t`).

**Arithmetic.** Y(m, f) is computed **exactly**, in fractions, from the world's exact values. The series is
computed in **binary64**: every world value and every entry of Y is converted once by correct rounding, and each
year is computed in this order, which is `mech.next_gen`'s except for one sum: `adult[s] = x[s]*surv[s]` in state
order; `S` their sum **in an explicit loop**, left to right from `0.0` (`mech.next_gen` uses the builtin `sum`, which
since Python 3.12 adds floats with compensation, so its result depends on the Python version; the runner uses the
builtin `sum` nowhere in the series); `adult[s] = adult[s]/S`; then for m in state order (skipping `adult[m] == 0`),
for f in state order (likewise), `p = adult[m]*adult[f]` and for s in state order `out[s] += p*Y[m][f][s]`. A kind's
share is the sum of its states' shares in state order, in an explicit loop; a test pins one year's binary64 value
(8.2). *Why binary64:*
 exact fractions over sixteen years grow without bound
(M4 decision 2; M6 section 3). *Why exact Y:* the draws (section 3) need exact chances.

### 2.5 Refusals and the ill-formed blocks

New codes: `sexed_not_run` (`heredity blending`, a `pass` line, in a sexed world), `sexed_one_locus`, `unit_name`,
`transmit_sum`, `weight_not_used`, `not_a_state`, `not_an_egg_state`, `egg_keys_mixed`; L2's `unknown_line`,
`missing_line`, `second_line`, `value_out_of_range`, `number_not_read`, `not_an_allele` (M6's) with their meanings.
Refusals cascade as in L2 to L4: a refused line leaves its slot empty, and a required slot left empty is also
`missing_line`. **`ill_formed_m9.l5`** writes each block out in full; it and each block's exact (line, code) pairs in
`expected_m9.json` (a block-level refusal with line `null`, compared as a sorted list) are filed and committed before
the reader first runs. Every block is G1 (4.2) with the change named, unless the row says otherwise:

| Block | What is wrong | Codes |
|---|---|---|
| R1 | `run 16` in place of `years` | `unknown_line`; `missing_line` |
| R2 | per-organism 3, `transmit mother 2`, `transmit father 2` | `transmit_sum` |
| R3 | no `transmit father` line | `missing_line` |
| R4 | `weight mother Z 3`, units X Y | `not_an_allele` |
| R5 | `weight father X 0` | `value_out_of_range` |
| R6 | `weight father X 2` with `transmit father 0` | `weight_not_used` |
| R7 | a state in no `shows` line | `missing_line` |
| R8 | `shows rose: XYY XXY` (XXY already listed by `shows slate: XXY XXX`) | `second_line` (line); `missing_line` (block: XYY is then in no line read) |
| R9 | an extra line `shows teal: XXZ` | `not_a_state` |
| R10 | `survive XXY 6/5` | `value_out_of_range`; `missing_line` |
| R11 | a second `locus` line | `sexed_one_locus` |
| R12 | `egg-pass on on 9/10` and no other line for `on` | `value_out_of_range` (block) |
| R13 | `egg-pass on on 1` with no `egg` line | `not_an_egg_state` |
| R14 | `per-organism 7` | `value_out_of_range`; `missing_line` |
| R15 | `locus U: XX YY` | `unit_name`; `missing_line` |
| R16 | `heredity blending` | `sexed_not_run`; `missing_line` |
| R17 | a `pass XXY X 3/5` line | `sexed_not_run` |
| R18 | `sexes female` | `unknown_line`; `missing_line` |
| R19 | all four start shares stated, summing to 11/10 | `value_out_of_range` (block) |
| R20 | `years 0` | `value_out_of_range`; `missing_line` |
| R21 | `egg F: on` (one state), states written as bare genotypes | `value_out_of_range` |
| R22 | an `egg` line, and `survive XXY 1/2` with no egg state | `not_a_state`; `missing_line` |
| R23 | `egg-pass on on 1` and then `egg-pass XXY/off on 1` in one world | `egg_keys_mixed` (at the second line) |
| R24 | `egg-pass XXY on 1` in a world with an egg factor (a bare genotype as key) | `not_a_state` |
| R25 | `egg F on off` (no colon), states written as bare genotypes | `unknown_line` |
| R26 | `per-organism 3/2` | `value_out_of_range`; `missing_line` |
| R27 | `transmit father 1/2` | `value_out_of_range`; `missing_line` |
| R28 | `transmit sister 1` in place of `transmit father 1` | `unknown_line`; `missing_line` |

### 2.6 How L5 sits with L2 to L4

- **Earlier worlds.** A world without a `sexes` line is read by L2, L3 or L4 exactly as before and run by M4's or
  M6's runner, unchanged; `runner_m9` runs sexed worlds only and refuses others (`not_sexed`). Every block of every
  source filed by M2 to M8 parses under `lang_m9` with the same reader, refusals and digest as under `lang_m6`
  (asserted over the sources on file when stage 2 runs, section 8.1).
- **Lines that change meaning inside a sexed world**, and only there: `per-organism` (1 to 6, where L2 runs only 2),
  `survive` (a chance per state, where L2 has a weight per genotype), `start` (over states), and `run`, replaced by
  `years`. L4's `pass` share at one heterozygote and L5's weight are related, for n = 2 and one unit drawn, by
  w = s/(1 − s); L5 does not read `pass` (decision 10).
- **Sexed and two-locus lines are not combined**: a second locus in a sexed world is refused.
- **Accounts.** M9 adds no account line and runs no claim. A problem's family or an account's `over` may name a
  sexed world (references resolve), but no runner on file runs L2's, L3's or L4's claims in one, and M9 files no
  claim cell. How an account is set against records drawn from a sexed world is M10's; the comparison of section 6
  is the form on file for setting one sexed world's draws against another's.
- **Sealing.** A world statement is an event of the record, readable by anyone who reads the log; M9 gives no way to
  keep a world (M10's hidden mechanism) from a proposer, from M8's parser or from M6's operators. That is M10's to
  specify. M6's operators act on L2 to L4 blocks and M5's retention reads runner and checker cells; neither reads a
  sexed world or a draw.

- **Checker.** Nothing compiles: sexed worlds are not parameter edits of one one-locus target (theory S-1; M2
  decision 5 refuses them as `not_one_target`).

## 3. Records drawn from a world

### 3.1 The design of a record

What a record holds is an input of role `draw_design`, not a world line, because it is a choice about what is
recorded, not about the mechanism. The design filed is the generator's (`write_records` and `families`, gen.py lines
64 to 119):

```json
{"broods": {"per_cross": 8, "young": 10, "parents_year": 1},
 "survival": {"marked": 1000, "year": 1},
 "years": {"form": "expected", "digits": 3}}
```

- **Broods**: for each ordered pair of kinds (mother's kind outer, father's kind inner, in the world's kind order),
  `per_cross` broods; each brood has a mother drawn from the adults of year `parents_year` of the mother's kind, a
  father likewise, and `young` young, each counted by kind at hatching.
- **Survival**: for each kind, `marked` young drawn from the hatchlings of year `year` of that kind, each followed to
  see whether it lives to breed.
- **Years**: each kind's share at hatching for years 1 to n. Form `expected`: the series of 2.4 (the generator's
  form, which its README calls the bench's "plain softness": noise-free values, "far more informative than any real
  census"). Form `census` (`{"form": "census", "counted": K}`) is also built: each year, K hatchlings drawn from x_t
  and counted by kind. The generator has no census form, so a census is compared with nothing of the generator's
  (decision 13). `digits` is used only when a record is rendered as text (3.5).

### 3.2 How a draw is made

A draw is a function of the world's parsed content, the design and one integer seed. **Random numbers:**
`rng = random.Random(seed)`, and every random number is `U = Fraction(rng.random())`, the exact value of the double
returned. No other method of `rng` is called. **A categorical draw** over items with exact nonnegative weights w_1 ...
w_k (in a stated order) takes one U and picks the first i with U·W < w_1 + ... + w_i, W the total, compared exactly.
**The order of the random numbers is fixed:**

1. Broods, crosses in the design's order; per brood: one U for the mother's state (weights x_1(s)·surv(s) over the
   states of her kind), one for the father's (likewise), then one per young (weights Y(m, f), over all states), each
   young counted by its state's kind.
2. Survival, kinds in order; per marked young: one U for its state (weights x_1(s) over the kind's states), then one
   U; it lives if U < surv(state).

   *Correction, 2026-12-18 (M10 fix round C, ruling 7):* in items 1 and 2, x_1(s) is to be read as x_t(s) of the design's year (`parents_year` for broods, `year` for survival; exact for year 1, the binary64 shares read exactly after it), as 3.1 says and as `runner_m9._year_weights` computes.
3. Years: form `expected` takes no random number; form `census`, for t = 1 to n, K categorical draws over the states
   with weights the exact values of the binary64 shares x_t (so the census does use the binary64 shares, read
   exactly, as its weights).


If a kind has no adult weight in year `parents_year` (a brood's parent cannot be drawn) or no hatchling share in year
`year`, the draw is refused (`no_parent`, `no_hatchling`), filed as a draw with its refusal and no record. If the
series ends before year n (2.4), the record's years stop there and say so.

### 3.3 The same draws on a second machine

The only random source is `random.Random(seed).random()` with an integer seed, the one part of Python's `random`
module whose sequence its documentation promises not to change across versions; every comparison that turns a
random number into an outcome is exact on fractions, so a draw does not depend on floating-point rounding at all.
The binary64 series depends only on IEEE 754 operations Python's floats perform correctly rounded (`+`, `*`, `/`,
conversion from a fraction) in the fixed order of 2.4, which every platform CPython runs on gives alike. So the same
world, design and seed should give the same record, bit for bit, on another machine and another Python 3. The test
pins the stream: `random.Random(1).random()` gives 0.13436424411240122, 0.8474337369372327, 0.763774618976614 (known
values, filed), and pins one year's binary64 share (8.2). Replay re-draws every recorded draw with the recorded
runner and compares the payload. **What has been shown of this:** the reader of this specification drew from its own
implementation of the world side under Python 3.11.18, 3.12.3 and 3.13.18 on this machine and got the same records
bit for bit; that is the nearest thing to a second machine done here. A second CPU architecture has not been tried,
and a second agent's re-run in this container is a re-run on the same platform, not a second machine.

**The generator side differs between Python versions**, for two reasons: it draws with `random.choices` over float
weights, deterministic on one version but not promised across versions, and its series is `mech.history`, which sums
with the builtin `sum` (compensated since 3.12; the reader found G1's year-17 amber share 8.39508365051911e-09 under
3.11 and 8.395083650519123e-09 under 3.12, with the broods and survival the same). A generator-side draw therefore
records the Python version it was made under (`python`), and its replay compares the broods and survival exactly and
the years within the series' tolerance, 1e-12 (`years_abs`, 7.3).

### 3.4 What a draw holds

The payload: `side` (`world` or `generator`), `world` (the world statement's content digest), `seed`, the design's
digest, and the **record**: `broods` (a list of `[mother_kind, father_kind, {kind: count}]` in drawing order),
`survival` (`{kind: survivors}`), `years` (a list of `{kind: share}` as JSON numbers, binary64, unrounded, or counts
for a census) and `extinct_after` (`null` or a year); or `refused` with its code. A generator-side draw also holds
`python` (the version it was made under) and `years_abs` (`"1e-12"`). **No hidden state is filed**: the parents' and
young's states are not in the record, as a describer could not keep them. `runner`, `runner_part` and `args` as M3's
runner cells carry them (`args`: the world's statement digest or the generator parameters' input event, the seed,
the side). Of these, `side`, `seed`, `design`, `world`, the record or refusal, and on the generator side `years_abs`
are outside `RUNNER_CELL_META` and are compared on replay; `runner`, `runner_part` and `args` are not; `python` is
recorded and not compared.

### 3.5 Rendering a record as text

`runner_m9.render(record, kinds, creature)` writes a record in the generator's layout (`write_records`, gen.py lines
90 to 116: its three sections, column widths and three-decimal years). The layout's words are the generator's and
hold only for the filed design (8 broods of 10 per cross, 1000 marked, years at hatching), three kinds and seventeen
years ("three kinds", "ten young", "17 years" are written into it), so `render` refuses any other record
(`render_not_fit`). `creature` is a pair of words stated by the caller; the test states ("the creatures of world G1",
"creature") for G1 and likewise for G2 and N2. For a generator-side draw, the rendering of the record the generator
returned equals, byte for byte, the file `write_records` wrote (asserted). *Why:* M10 shows proposers records, and
the form on file that proposers were shown is this one; rendering is not filed in the record and decides nothing in
the comparison.

## 4. The generator's mechanism as worlds in these lines

### 4.1 Which instances (decision 4)

`gen.draw_instance(seed, kinds, bias)` draws an instance of the family: n = 3, (a, b) in {(1, 2), (2, 1)}, a map from
the count of X units onto three kinds, a survival chance per kind in [0.45, 0.95] to two decimals, a weight 3, 4 or
5 on X in one sex if `bias`, and a random start; it redraws until its criteria hold (gen.py lines 28 to 61). The
worlds compared are drawn at **seeds 9101 (bias, kinds amber, slate, rose) and 9102 (no bias, kinds dun, jade,
plum)**, chosen by the M9 build agent before any draw. *Why not X005's seeds 501 and 502:* their output is the bench's
answer key, which "is not brought in, and nothing a proposer or reader sees may be derived from it" (milestones,
after the bring-in table); writing it as a world would put the key in the repository. **Rounding.** The start the
generator draws is four floats, `stock[0]` to `stock[3]` by count of X; the worlds write `stock[0]` to `stock[2]`
rounded to the nearest 1/1000 and `stock[3]` (XXX, the last in the generator's order and the first in L5's state
order) as 1 minus the others (for G1, 216/1000 = 1 − 0.219 − 0.244 − 0.321, where `stock[3]` itself rounds to 0.217). Both draws' criteria (`vstock` at least 0.08 per kind; for 9101, X's share rises by more than
0.15 and mean survival falls by more than 0.03 over the sixteen steps; for 9102, some year's change in X's share is
at least 0.005) hold again at the rounded start (computed: 9101, X 0.5113 to 0.9979 and survival 0.706 to 0.620;
9102, X 0.589 to 0.783). The generator side is run at the rounded values (4.5), so the comparison is of one
mechanism.

What `draw_instance` returned (from a scratch copy, stage 1): 9101 after 13 tries: n 3, a 2, b 1, wm 5, wf 1, vis
[amber, rose, slate, slate] by count of X from 0 to 3, surv amber 0.79, slate 0.62, rose 0.82, start 0.21886,
0.24384, 0.32080, 0.21651. 9102 after 9 tries: n 3, a 1, b 2, wm 1, wf 1, vis [plum, dun, dun, jade], surv dun 0.72,
jade 0.87, plum 0.92, start 0.12273, 0.40031, 0.06395, 0.41300.

### 4.2 G1, line by line beside the generator

```
world G1  # X005's generator, draw_instance(9101, [amber, slate, rose], bias), start rounded to 1/1000
  sexes female male
  heredity copying
  locus U: X Y
  per-organism 3
  transmit mother 2
  transmit father 1
  weight mother X 5
  shows amber: YYY
  shows slate: XXY XXX
  shows rose: XYY
  survive XXX 62/100
  survive XXY 62/100
  survive XYY 82/100
  survive YYY 79/100
  start XXX 216/1000
  start XXY 321/1000
  start XYY 244/1000
  start YYY 219/1000
  years 17
end
```

| Line of G1 | The generator |
|---|---|
| `sexes female male` | mech.py docstring: "sex is 1:1 and independent of everything else; adults mate at random"; `next_gen` draws mother and father from one adult distribution (lines 55 to 68) |
| `heredity copying`, `locus U: X Y` | mech.py docstring: "n hidden units, each of one of two sorts (call them X and Y)"; units are copied, not blended |
| `per-organism 3` | `n = 3` (gen.py line 33) |
| `transmit mother 2`, `transmit father 1` | `a, b = (2, 1)` (gen.py line 34); `young_dist` draws `a` from the mother, `b` from the father (mech.py lines 41 to 49) |
| `weight mother X 5`; no `weight father` line | `wm = 5.0`, `wf = 1.0` (gen.py lines 38 to 44); `draw_dist`'s weight w on X against 1 on Y (mech.py lines 21 to 37) |
| the three `shows` lines | `vis = [amber, rose, slate, slate]`: c X units shows `vis[c]` (gen.py line 35; mech.py `visible`); the kind order is the `kinds` argument `draw_instance` and `write_records` are called with, here the world's `shows` order (amber, slate, rose; line 125 is instance A's, unused) |
| the four `survive` lines | `surv[kind]`, by kind (gen.py line 45; mech.py line 55): each state's chance is its kind's |
| the four `start` lines | `stock[c]` (gen.py lines 46 to 47), rounded (4.1); YYY is c = 0 |
| `years 17` | `history(stock, mech, 16)`: years 1 to 17 (gen.py lines 52 and 110 to 115) |
| — (the draw design, 3.1) | `families` and `write_records` (gen.py lines 64 to 119) |
| — (the runner's order of draws, 3.2) | `rng.choices` and `rng.random` (gen.py lines 73 to 89); not reproduced: the world side draws by its own rule, and only the summaries are compared |

### 4.3 G2

```
world G2  # X005's generator, draw_instance(9102, [dun, jade, plum], no bias), start rounded to 1/1000
  sexes female male
  heredity copying
  locus U: X Y
  per-organism 3
  transmit mother 1
  transmit father 2
  shows dun: XXY XYY
  shows jade: XXX
  shows plum: YYY
  survive XXX 87/100
  survive XXY 72/100
  survive XYY 72/100
  survive YYY 92/100
  start XXX 413/1000
  start XXY 64/1000
  start XYY 400/1000
  start YYY 123/1000
  years 17
end
```

G2 maps to the generator as G1 does, with a 1, b 2, no weight line (wm = wf = 1) and vis [plum, dun, dun, jade].

### 4.4 Who wrote these worlds

The M9 build agent, filed as `{as: "model"}`, which read gen.py, mech.py and X005's README before writing them and
ran `draw_instance` at the two seeds; the parameter values are the generator's draws, the rounding and the lines are
the agent's. Every world is a conjecture and unadmitted; no admission is filed. The agent did not open X005's
`hidden/` folder, `records_A.txt`, `records_B.txt` or the baseline outputs.

### 4.5 The generator side

`generator_m9.parameters(world)` derives the generator's `mech` dictionary and `stock` from a sexed world, and
refuses (`not_in_generator_family`) a world outside mech.py's family: more or fewer than two unit kinds, an egg
factor, or survival that differs between two states of one kind. X is the first unit of the locus line; `vis[c]` is
the kind of the genotype with c X units; `surv[kind]` its states' common chance; `wm` = w(mother, X)/w(mother, Y)
and `wf` likewise (a ratio, since the draw depends on weights only through their ratio); `stock[c]` and the
survivals are the exact values converted to binary64. These are filed as an input of role `generator_parameters`,
writer the M9 driver (`script`), reading the world's statement.

**The generator runs in a process of its own**: `generator_m9.py` starts `python -I -B generator_m9.py child` (no
bytecode written, no environment or user site read), which puts the brought-in folder on its path, imports `gen` and
`mech`, and answers one request (a list of draws, the law, or the spread draws of 6.3) as JSON on its standard
output. In it, a generator-side draw with seed s calls the brought-in `gen.write_records(name, creature, kinds, mech,
stock, hist, s)` with `hist = mech.history(stock, mech, years − 1)` and with the module's `HERE` set to a temporary
directory made for the call and removed after it, so that the file it writes goes there. It returns the generator's
broods (whose hidden `cm`, `cf` are dropped before filing), its survival counts, drawn by `random.Random(s + 1000)` as
the generator draws, the years as `mech.visible` of `hist`, the text of the file written, and the Python version.
Every line of the generator that draws is the generator's own. The test asserts after all generator-side work that
the brought-in folder holds exactly `gen.py` and `mech.py` (its listing) and that both keep their sha256.

**A kind the generator cannot draw from.** `families` calls `rng.choices` over the adult weights of a kind's
states; with no adult weight it raises `ValueError` (or `IndexError` with no state of that kind). The generator side
files such a draw as refused with `no_parent`, as the world side does (3.2); no world compared here has such a kind.


## 5. Other worlds the lines state

### 5.1 The family

The lines state every world with: one locus of two to four unit kinds; 1 to 6 units an individual; any split a + b
of them between mother and father, zero included; a weight per sex and unit kind; at most one egg factor of two to
four states whose passing is set by the mother's state of it or by her whole state; any map from states onto kinds;
a survival chance per state; any start; any number of years. mech.py's family is the part with two unit kinds, no
egg factor and survival by kind; `draw_instance`'s is the part of that with n = 3, (a, b) in {(1, 2), (2, 1)}, three
kinds, a weight in {3, 4, 5} in at most one sex and survival in [0.45, 0.95].

### 5.2 Worlds in the family that are not the generator's

M10 needs a new mechanism. Two worlds that `draw_instance` cannot produce, and one worked by hand:

```
world N1  # an egg-borne factor that masks the kind and costs survival; Mendelian units
  sexes female male
  heredity copying
  locus A: A a
  per-organism 2
  transmit mother 1
  transmit father 1
  egg F: on off
  egg-pass on on 9/10
  egg-pass on off 1/10
  shows dark: AA/off Aa/off
  shows grey: aa/off
  shows pale: AA/on Aa/on aa/on
  survive AA/on 3/5
  survive AA/off 1
  survive Aa/on 3/5
  survive Aa/off 1
  survive aa/on 3/5
  survive aa/off 4/5
  start AA/on 1/20
  start AA/off 1/5
  start Aa/on 1/10
  start Aa/off 2/5
  start aa/on 1/20
  years 17
end

world N2  # in mech.py's family, outside draw_instance's: four units, one from the mother and three from the father, bias in fathers
  sexes female male
  heredity copying
  locus V: X Y
  per-organism 4
  transmit mother 1
  transmit father 3
  weight father X 2
  shows ash: YYYY XYYY
  shows fawn: XXYY
  shows sable: XXXY XXXX
  survive XXXX 1/2
  survive XXXY 1/2
  survive XXYY 9/10
  survive XYYY 3/4
  survive YYYY 3/4
  start XXXX 1/5
  start XXXY 1/5
  start XXYY 1/5
  start XYYY 1/5
  years 17
end

world H1  # worked by hand: one unit, from the mother only
  sexes female male
  heredity copying
  locus U: X Y
  per-organism 1
  transmit mother 1
  transmit father 0
  shows kx: X
  shows ky: Y
  survive X 1/2
  survive Y 1
  start X 1/2
  years 3
end
```

N1 is outside mech.py's family (an egg factor). The egg factor is built because M9's text names it ("a factor
carried by the egg"); the generator has none. The evidence file says of X005's proposers that none stated the
off-menu parts and that "all housed the father/mother split elsewhere" (section 4); a factor passed by the mother is
one place such a split can be housed, which is why a line kind for it lets a proposer's account of that shape be
written as a world. N2 is in
mech.py's family, so the generator's code runs it and it is compared like G1 and G2; `draw_instance` cannot draw it
(n = 4). All three were written by the M9 build agent (`model`), conjectures, unadmitted.

### 5.3 Controls: G1 with one part changed

Figures are B statistics (brood shares) by the generator's law, in **the tolerance's unit t** of 6.3 (the law
difference between the control and G1 divided by G1's t for that statistic, N = 60); they say where the expected
difference lies, not what a set of draws gives.

| World | Change from G1 | B by the law, in t | Years, largest difference |
|---|---|---|---|
| C1 | the transmit lines swapped (`mother 1`, `father 2`) | 19 statistics beyond 1 t, 18 beyond 2 t, 3 of them where G1's t is 0 (G1 gives the kind no chance in that cross) and C1's chance is not | 0.0587 |
| C2 | `weight father X 5` in place of `weight mother X 5` | 14 beyond 1 t, 13 beyond 2 t; largest 16.4 t (rose × amber, amber) | 0.0587, **the same series as C1** |
| C3 | no `weight` line | 14 beyond 1 t, 14 beyond 2 t; largest 16.4 t (rose × amber, amber) | 0.909 |
| C4 | `weight mother X 4` | 2 beyond 1 t (largest 1.095 t, rose × amber, amber and rose: one statistic counted twice, B1), none beyond 2 t | 0.0436 |

The reader of this specification simulated 400 pairs of 60 G1-generator and 60 C4-generator draw sets: B alone
separated them in 326 (82%), B or V in 349 (87%); at the filed seeds it found 3 B statistics of C4 outside t (largest
1.39 t). In the first draft these figures were in another unit, the pooled standard deviation of the difference
(√((σ_g² + σ_C²)/N)), and the draft's opening paragraph drew from them that the broods do not separate C4, which is
false in t's unit (finding A2).

The controls' **survival** rows are no test: G1 and C1 to C4 are drawn at the same seeds with the same number of
random numbers before the survival draws and have the same survival chances, so their survival counts are the same
draw for draw, and every control's S row repeats G1-world against G1-generator.


C1 and C2 have the same yearly series, equal exactly (the second agent found them equal to 60 digits; computed in
binary64 by the runner, their kind shares differ by at most 3.3e-16 and their state shares by 2.2e-16, rounding
alone; the 4.4e-16 first written here was stage 1's figure from mech.py's floats): with both sexes' adults alike, a
young draws one unit with weight 5 from one parent and two fairly from the other in both, and the series does not
record which parent is which; the broods do, since they are sorted by the mother's and the father's kind. The
controls are written by the M9 build agent (`model`) from G1.

### 5.4 What the lines cannot state

A second locus or linkage (with sexes); sex-linked units; sex-dependent survival or display; a sex ratio other than
1:1 or sex set by units; a kind that changes between hatching and adulthood (X006's "masking that differs between
hatchling and adult"); expression that depends on which parent a unit came from (imprinting), as against transmission
that depends on it; a father's effect on the egg; mate choice or pairing by kind (X006's "pairing by colour");
deaths before hatching or broods of other sizes (every egg hatches, every brood has `young` young); fecundity
differing by state; overlapping generations or ages; a finite population, drift, density or frequency dependence;
parameters that change from year to year; mutation; more than six units or four unit kinds. A proposer's account
whose mechanism needs one of these is outside L5 and cannot be drawn from or compared by M9's machinery; M10 has to
say what it does with such an account.

## 6. The comparison

### 6.1 Summaries

Computed by `draws.py` from a set of N draw payloads with one design and one kind order:

- **B** (brood shares): for each cross (km, kf) and kind k, the share of kind k among the cross's young in a draw
  (per_cross × young = 80); the statistic is its mean over the N draws. 27 statistics for three kinds.
- **V** (brood spread): for each cross and kind, the sample variance (divisor per_cross − 1) of the per_cross brood
  counts of kind k in a draw; mean over the N draws. 27 statistics. *Why:* B alone does not see whether parents are
  drawn per brood; V does (it carries the mixing of parents' states within a kind).
- **S** (survival): for each kind, survivors over `marked` in a draw; mean over draws. 3 statistics.
- **Y** (years): each kind's share at hatching in each year; the same in every draw of the `expected` form, so
  compared directly. 51 values for three kinds and 17 years.

### 6.2 How many draws, and what "each" ranges over

**N = 60 draws on each side of each comparison.** "At least 12 draws each" is read as: each world compared and each
side of the comparison (the world in the lines, and the generator at that world's parameters) has its own N draws.
World-side seeds are 1 to 60; generator-side seeds are 1 to 60, which the generator turns into `Random(1001)` to
`Random(1060)`. The controls are compared with G1's generator-side draws. *Why 60:* t shrinks as 1/√N; for the
amber × slate brood share it is about 0.115 at N = 12 and 0.052 at N = 60, so a law difference that is 1.1 t at 60
(C4's largest) is about 0.5 t at 12 and would rarely be seen. C1 to C3 are separated at either number. 60 draws on
both sides cost seconds; it is still a choice, and C4 shows its limit. For Y the number of draws is idle: the
`expected` form gives one series in every draw, and Y decides every control but C1 against C2 (opening paragraph).

### 6.3 The tolerance, and its reason **(the specification's own**, theory 9, item 12)

A statistic of B, V or S matches when |mean_world − mean_generator| ≤ t, with

  t = 4 · σ_g · √(2/N),

σ_g the standard deviation of the per-draw statistic under the generator's mechanism. For B and S σ_g is computed
from the generator's law with mech.py's functions (in binary64, as mech.py computes): for B, σ_g is the square root
of the variance of the per-draw share, which is the variance of one brood's count of kind k, young·E[p(1 − p)] +
young²·Var(p) (p the chance of kind k given the parents' states, over the parents' draw), divided by
per_cross·young²; for S, σ_g = √(s(1 − s)/marked). For V, σ_g is the sample standard deviation of V over 4000
generator-side draws at seeds 100001 to 104000 (none used in a comparison). Where σ_g = 0 (a kind no young of that
cross can have, or the only kind it can have), t = 0 and the means must be equal. **Y** matches when every value
differs by at most 1e-12 (the two sides compute one series in binary64 in different orders of states; the bench's
three-decimal values are also compared, a difference allowed only where the generator's value is within 1e-12 of a
rounding boundary; until fix round 1 this rule was counted and reported, not applied). These t are computed by
`generator_m9.py` from the generator's law for B and S and from its draws for V, the draws summarised by the routine
the comparison uses (`draws.per_draw`), at parameters the M9 reader derives from the world (fix round 1), filed
in `expected_m9.json` and committed **before `runner_m9` first runs**; at filing time they are also the value of the
`tolerance` input (7.1), which the comparison reads; the test asserts the input equals the file.

*Why.* Theory 4.3 makes what counts as passing an input; C010 asks a tolerance on observed targets, and none is on
file for records. Four standard errors of a difference of two means of N draws makes a mismatch by chance, if the
world is the generator's mechanism, about 6·10⁻⁵ per statistic; G1 has 39 statistics with σ_g > 0 (18 B, 18 V, 3
S), G2 25 and N2 45, which gives at most about 0.3% in all, by the normal approximation (V's per-draw distribution is
skewed, so its share is less certain). The bound is an upper one: in a cross where only two kinds can occur, the two
B statistics are one statistic (their shares sum to 1) and the two V statistics are equal, so such tests are counted
twice. The reader of this specification simulated two independent sets of 60 generator draws under the filed t 1500
times for each world and found 2 (G1), 5 (G2) and 2 (N2) mismatches.
The seeds are fixed, so the outcome is fixed: a mismatch on G1, G2 or N2 would be reported as such and not re-drawn.
A spread from the generator's law rather than from the draws makes t a number filed first, not one computed from
the draws it judges. Example (G1): the amber × slate cross gives amber with chance 0.1993, σ_g 0.0707, so t =
0.0516; slate × slate gives rose with chance 0.0289, σ_g 0.0228, t = 0.0166 (corrected in fix round 1; it read
0.0167).

### 6.4 What counts as a match

A world **matches** the generator when every statistic of B, V and S is within its t and Y within 1e-12. The report
gives, per comparison, each family apart (B, V, S, Y) with the number of statistics outside tolerance and the largest
|difference|/t, so that "broods alone" and "years alone" can be read off: X006 found the broods did not separate
replies the yearly series did (evidence, section 4), and M10 has to file a treatment of the yearly series.

**Two worlds compared with each other** (C1 against C2, ruling 2 of stage 2): the comparison reads the `tolerance`
input of the generator world the two are controls of, G1's, and applies its t to the difference of the two worlds'
means; Y is compared within 1e-12 as for any pair.


### 6.5 The law, compared exactly beside the draws

Not asked by M9's text, and asserted: for G1, G2 and N2, for every pair of parent states, the world's exact Y(m, f)
converted to binary64 equals mech.py's `young_dist` at the corresponding counts within 1e-12; the year-1 adults'
shares within each kind equal the generator's `adult` weights normalised within the kind (gen.py line 66) within
1e-12; and the series equals `mech.history` within 1e-12. *Why:* the statistical comparison has limited power (C4);
the law check shows the world and the generator are one mechanism where they are, independently of any draw.

## 7. The record

### 7.1 Events, in order, into a new log

1. `statement` events (language `L5` for sexed worlds, else the reader label lang_m6 gives; parser `lang_m9` with its
   `PARSER_VERSION`): every block of `m9.l5` and `ill_formed_m9.l5` (refused blocks as `refusal` events). Writer the
   M9 build agent, `model`, `inside_beta` stated by the agent (M4 decision 19).
2. `input` events, acceptor `null` on all:

| Role | Value | Writer | Reads |
|---|---|---|---|
| `runner` | `runner_m9.py` with sha256, data files `lang_m9.py`, `lang_m6.py`, `lang_m4.py`, `lang_m2.py`; arithmetic "exact draws, binary64 series" | M9 build agent, `script` | — |
| `runner` | the generator: `gen.py`, `mech.py` (brought-in paths, sha256), `generator_m9.py`, the Python version | M9 build agent, `script` | — |
| `draw_design` | 3.1 | `{name: "X005 (build session 4)", as: "model"}`, tagged `inside_beta` by the M9 build agent | — |
| `seeds` | `{world: [1..60], generator: [1..60], spread: [100001..104000]}` | M9 build agent, `model` | — |
| `summaries` | the families B, V, S, Y of 6.1, N, the rule of 6.3 with z = 4 and the series' 1e-12, and the match rule of 6.4 | M9 build agent, `model` | — |
| `generator_parameters` | per world G1, G2, N2 (and G1's for C1 to C4): 4.5 | M9 driver, `script` | the world's statement |
| `tolerance` (M4's role, reused here with another value: not M4's single number but a table) | per generator world, each statistic's σ_g and t, and the series' 1e-12 (6.3) | M9 driver, `script` | that world's `generator_parameters`, `draw_design`, `seeds`, `summaries` |

3. `draw` events, writer `runner`: world side `{name: "runner_m9", as: "runner"}`, 60 per world for G1, G2, N1, N2,
   C1 to C4 (480); generator side `{name: "X005 gen.py via generator_m9", as: "runner"}`, 60 for each of G1, G2, N2
   (180). Each reads its runner input, the `draw_design`, the `seeds` and either the world's statement or its
   `generator_parameters` input. The 4000 spread draws per generator world are not filed: their result is the
   `tolerance` input, which replay recomputes (7.3).
4. `comparison` events, writer `{name: "draws.py via the M9 driver", as: "script"}`: G1, G2, N2 world against
   generator; C1 to C4 world against G1's generator side; C1 world against C2 world, reading G1's `tolerance` input
   (6.4). Payload: the two sides' statistics with their means and standard deviations, each statistic's t, difference
   and outcome, each family's counts, and `match`. Reads: the draws of both sides, the `summaries` input and the one
   `tolerance` input.
5. A `replay` event (M3's replay with decision 2's change): statements re-parsed, draws re-drawn; the driver then
   recomputes every comparison from the replayed draws and the tolerance from the generator, compares each with the
   recorded one, and reports a difference.

No `job_set`, `compile`, `check`, `runner_cell`, `family`, `search` or `admission` event.

### 7.2 What the record checks of the new kinds

A `draw` reads exactly one `runner` input, one `draw_design`, one `seeds`, and one world statement or one
`generator_parameters` input, nothing else; its payload names `side`, `seed`, `runner`, `runner_part` and either
`record` or `refused`; its seed is in the `seeds` input's list for its side. A `comparison` reads draws, exactly one
`summaries` and one `tolerance` input, and nothing else; every draw it reads has the same design. A
`generator_parameters` input reads exactly one statement. These are rules of `record.py`, checked on append and on
load like the others (M3 as built).

*Added 2026-12-18, fix round 1 (ruling 7), before `record.py` was changed.* A draw of `side: world` reads a world
statement and one of `side: generator` reads a `generator_parameters` input; a draw's `world` is the content digest of
the statement it reads, or, on the generator side, of the statement its parameters read; a draw's record holds its
broods (a non-empty list). A comparison reads two sets of draws (by side and world); where one set is the generator's,
the tolerance input it reads is that world's (the tolerance reads the generator parameters of the statement whose
digest the set names). Two world-side sets (C1 against C2) may read any world's tolerance input: the record cannot
tell which world two controls are controls of. Whether a comparison's `match` is right is replay's to show, not
append's: the record does not recompute it.

### 7.3 Replay

Replayed draws are listed under the replay payload's key `draws`, apart from `runner_cells`. World-side draws are
deterministic (3.3); a replayed world-side draw is `same` only if every payload key outside `RUNNER_CELL_META` is
equal. Generator-side draws are replayed with the recorded `gen.py` and `mech.py` (sha256 checked first, as M3 does
for any runner file); since they carry `years_abs`, their broods, survival and other keys are compared exactly and
their years share by share within 1e-12, and `python` is not compared (3.3). The tolerance is recomputed by `generator_m9.py` and compared with
the recorded input; the comparisons are recomputed from the replayed draws and compared field by field.

## 8. Expectations, filed before the first run

All in `expected_m9.json`, with their sources, committed before `runner_m9` first runs; `generator_m9.py` may run
before (it computes the tolerances and the generator-side figures from the generator's code). An expectation changed
after a run is recorded as changed, with the run that prompted it.

### 8.1 Asserted: parsing

- Every block of `m9.l5` parses under L5; every block of `ill_formed_m9.l5` is refused with exactly its filed (line,
  code) pairs; refusal reasons list no forms (M2's check).
- For every block of every source filed by M2 to M8 that is on file when stage 2 runs, `lang_m9` gives the same reader
  label, refusals and content digest as `lang_m6` (the list of sources is filed).
- G1 and C4 differ in digest. A copy of G1 under another id with its `survive` and `start` lines in another order
  has G1's digest (they are stored as mappings); a copy with its `shows` lines in another order has another digest,
  since the `shows` lines' order is the kinds' order, which sets the order of a record's crosses.

### 8.2 Asserted: worked by hand or from the generator's code

- **The random stream**: `Random(1).random()` gives 0.13436424411240122, 0.8474337369372327, 0.763774618976614.
- **Transmission**: in G1, a mother XXY draws two units with X weighted 5: X then X with 10/11 · 5/6 = 25/33; one X
  with 10/11 · 1/6 + 1/11 · 1 = 8/33. With a father YYY, Y(XXY, YYY) = {XXY: 25/33, XYY: 8/33}. A father XXY (weight 1,
  one unit) with a mother YYY: {XYY: 2/3, YYY: 1/3}. With weight 2 (mech.py's `draw_dist(2, 3, 2, 2.0)`, two units
  drawn from a parent XXY): X then X with 4/5 · 2/3 = 8/15; one X with 4/5 · 1/3 + 1/5 · 1 = 7/15; so {2 X: 8/15,

  1 X: 7/15}. (The first draft's example used weight 3, the weight X005's README gives instance A; it is replaced so
  that this file states no value of that instance.)
- **One year's binary64 value, pinned** (ruling 3 of stage 2; filed after the reader's run was seen: the value is
  the reader's implementation's, written from the specification's text): G1's amber share at hatching in year 17 is
  `8.395083650519115e-09` and its slate share in year 2 `0.562896929574824`, bit for bit; N1's pale share in year 2
  is `0.12272727272727271` (27/220 rounded once at each step of the stated order, not 27/220's own nearest double).
- **H1's series** of X at hatching: years 1 to 3, exactly 1/2, 1/3, 1/5 (adults X: (1/2·1/2)/(1/4 + 1/2) = 1/3; then
  (1/3·1/2)/(1/6 + 2/3) = 1/5); the binary64 series within 1e-15. mech.py's `history` at the same values (n 1, a 1, b 0, X's kind
  surviving 0.5) gives X's share 0.5, 0.3333, 0.2000: the same.
- **N1, worked exactly.** Year-1 adults: AA/on 3/88, AA/off 5/22, Aa/on 3/44, Aa/off 5/11, aa/on 3/88, aa/off 2/11.
  A mother Aa/on with a father aa/off: {Aa/on 9/20, Aa/off 1/20, aa/on 9/20, aa/off 1/20}. Year 2: AA/on 621/19360,
  AA/off 4669/19360, Aa/on 27/440, Aa/off 1059/2420, aa/on 567/19360, aa/off 3843/19360; kinds: year 1 dark 3/5,
  grey 1/5, pale 1/5; year 2 dark 13141/19360, grey 3843/19360, pale 27/220. The runner's exact law gives these
  fractions and its binary64 series these values within 1e-15.
- **The law against the generator** (6.5) for G1, G2 and N2, within 1e-12.
- **The generator's world** at the rounded start: G1's year-1, -2 and -17 kind shares are amber 0.219, 0.136, 0.000;
  slate 0.537, 0.563, 1.000; rose 0.244, 0.301, 0.000 (three decimals); G2's dun 0.464, 0.617, 0.499; jade 0.413,
  0.280, 0.488; plum 0.123, 0.103, 0.012.
- **Draw shapes**: every brood row sums to `young`; 72 rows in cross order; survivors at most `marked`; a kind whose
  law chance in a cross is exactly 0 never appears there (G1: amber × amber gives only amber, 1.0; amber × slate never
  slate). Two draws with one seed are identical; two seeds give different records (any of the first five seeds).
- **Rendering**: a generator-side record rendered (3.5) equals the file `write_records` wrote, byte for byte; the
  brought-in folder's sha256s are unchanged after all generator-side draws.

### 8.3 Asserted: the comparisons ("Done when")

| Comparison | Expected |
|---|---|
| G1 world, G1 generator | match: every B, V, S statistic within t; Y within 1e-12 |
| G2 world, G2 generator | match |
| N2 world, N2 generator | match |
| C1 world, G1 generator | no match; at least one B statistic outside t; Y outside 1e-12 |
| C2 world, G1 generator | no match; at least one B statistic outside t; Y outside 1e-12 |
| C3 world, G1 generator | no match; at least one B statistic outside t; Y outside 1e-12 |
| C4 world, G1 generator | Y outside 1e-12 (so no match); B, V, S **reported, not asserted** (by the law its largest B difference is 1.095 t; the reader's simulation separated C4 by B in 82% of draw sets, and found 3 B statistics outside t at the filed seeds) |
| C1 world, C2 world, with G1's tolerance | Y within 1e-12 (the same series); B outside t somewhere (asserted; **filed after the reader's run was seen**, which found 15 B statistics outside, three where G1's t is 0) |

The predicted margins for C1 to C3 (5.3: 13 to 18 B statistics beyond 2 t by the law) make the asserted mismatches
safe; at the filed seeds the reader found 19, 13 and 14 B statistics outside t, and Y apart by 0.0587, 0.0587 and
0.909 (filed after the reader's run was seen: these counts are reported beside the run, not asserted);

the chance that G1, G2 or N2 fails to match although it is the generator's mechanism is about 0.3% each (6.3) and is
not hedged: a failure is reported and the expectation is not changed.

### 8.4 Reported, not asserted

Every statistic's difference over t for every comparison; C4's B, V and S; which family (B, V, S, Y) separates each
control; N1's summaries (no generator side exists); a census-form draw set of G1 (K = 1000 a year, 60 draws), with
each year's mean count over draws against the expected share (reported with its binomial spread); the year-17 values
of N1 and N2; the time taken.

## 9. The report's first lines

The driver writes `report.txt` and `report.json` under the test's scratch directory, the first lines being the
paragraph "What M9 does not show, first" above, followed by: the comparisons' outcomes against section 8.3; any
expectation missed, first; then the tables.

## 10. Points M9's text leaves open, decided

| # | Point | Decision | Reason |
|---|---|---|---|
| 1 | Where the lines go and how a block is routed | A sexed world, by its `sexes` line; everything else to `lang_m6` unchanged (2.1) | Earlier sources keep reader and digest; no earlier block has the word |
| 2 | What "sexes" is | Two sexes 1:1, independent of state, random mating; only transmission depends on sex (2.2) | The generator's mechanism (mech.py docstring); a sex ratio is idle under these rules, so no line states one |
| 3 | What "parent-of-origin transmission" is | A weight per sex and unit kind in a sequential draw without replacement (2.4) | The generator's `wm`, `wf` and `draw_dist`; imprinted expression is not stated (5.4) |
| 4 | Which instances are compared | `draw_instance` at seeds 9101 and 9102, start rounded to 1/1000; not X005's 501 and 502 | The bench's answer key is not brought in and nothing a proposer or reader sees may be derived from it (4.1) |
| 5 | What "unequal numbers" is | `transmit` lines, a + b = n, zeros allowed | gen.py lines 33 to 34; a zero gives uniparental units (H1) |
| 6 | What "a factor carried by the egg" is | A factor with states, passed only by the mother, set by her state of it or her whole state; it may change kind and survival through the states | M9's text names it; the generator has none. A mother-passed factor is one place a proposer can house the father/mother split (5.2); the whole-state key lets a mother's units set her eggs (a maternal effect) |
| 7 | What "a yearly series" is | A world line `years n` (one generation a year, counted at hatching), the series being expected shares; the record's form is in the design | The generator's `history` and section 3 of its records; the census form is built for M10's choice |
| 8 | Survival in a sexed world | A chance per state in [0, 1] | Records count survivors of marked young; by state, so that an egg factor can cost survival; the generator's is by kind, written as equal chances within a kind |
| 9 | Defaults | An unstated weight is 1; a mother no `egg-pass` key names passes her own state of F; neither is filled into the content | L2's precedent for `pass` ("the runner's rule"); the content keeps what was stated |
| 10 | L4's `pass` in a sexed world | Refused | Two ways of stating one transmission would give one mechanism two forms; the relation w = s/(1 − s) is stated (2.6) |
| 11 | Unit names | One letter | A genotype is written by concatenation, as L2 writes `Aa`; longer names make it ambiguous |
| 12 | What a record is | The design of 3.1 as an input; the visible record only, no hidden state | A design is a choice about recording, not mechanism; a describer could not keep states |
| 13 | Census years | Built, compared with nothing of the generator's | The README names noise-free years as the bench's softness; M10 files the treatment |
| 14 | Draws and machine independence | `Random(seed).random()` only, exact categorical draws; binary64 series in a fixed order | 3.3 |
| 15 | Which summaries | B, V, S, Y (6.1) | The three sections of the generator's records, and V for how parents are drawn |
| 16 | The tolerance | 4 · σ_g · √(2/N), σ_g from the generator's law (B, S) or 4000 generator draws (V); Y 1e-12 **(the specification's own)** | 6.3 |
| 17 | How many draws; "each" | 60 per side per comparison; each world compared and each side | 6.2 |
| 18 | Lines naming states when no state is known | Not checked; the block is refused by the code that emptied the slot and `missing_line` | Otherwise one fault gives a refusal per state line, and the codes would depend on the fault's position |
| 19 | Who writes the worlds and the inputs | 4.4, 5.2, 7.1 | M3 B4; theory 4.3 |
| 20 | A law check beside the statistical one | Asserted (6.5) | The draws' comparison has limited power (C4) |
| 21 | Where the generator runs and writes | In a process of its own (`python -I -B`), with `gen.HERE` set to a temporary directory for each call; the brought-in folder's listing and digests are asserted | Importing gen.py in the test's process would write `__pycache__` beside it and change `sys.path` (finding A6) |
| 22 | Record kinds | `draw`, `comparison`, four input roles; replay of draws by M3's runner branch (decision 2) | A draw has no claim or verdict |

## 11. Choices that are the owner's

| Theory 9 item | The choice here | Where |
|---|---|---|
| 2: admission | every world here is a model's conjecture, unadmitted; nothing admits | 4.4, 5.2 |
| 12: a world where targets are observed, and the tolerance (C010) | the tolerance of 6.3 **(the specification's own)**; records drawn here are a world's, not observations | 6.3 |
| 9: what a proposer is shown (bears on M10) | nothing: M9 shows no proposer anything; it renders records in the form proposers were shown | 3.5 |

## 12. What M9's text cannot have built as written, and what is done instead

- **"Match the generator's"**: the generator's records on file are of X005's hidden instances, whose parameters are
  the answer key, not brought in. M9 compares with records the generator's own code draws at instances it drew at
  other seeds (4.1), and at the parameters of N2, which it did not draw.
- **"Within a tolerance filed first"**: both sides are random, so a tolerance is a rule with a spread, and a match is
  a statement at a stated chance of error, not a proof that the world is the generator's mechanism (C4 at 60 draws;
  C1 and C2 on the years alone). The law check (6.5) is added for that reason. And for any change of a world's
  values the match is decided by the noise-free series, not by the draws: the draw comparison tests the runner's
  drawing and the one pair the series cannot tell apart, not the mechanism's values.
- **"World lines the bench's kind of mechanism needs"**: of the five things M9 names, a factor carried by the egg is
  not in the generator, and a yearly series is a part of the records more than of the mechanism. The first is built
  as the proposers' kind of part (5.2); the second as a world line for the census plus a design input for the record.
- **"L1 lacks"**: L1's successors L2 to L4 lack them too; the lines are added to L4 (L5).

## 13. What this specification does not settle, and what cuts against it

- Every world was written by an answer holder; the family's edges (one locus, at most one egg factor, nothing
  sex-dependent but transmission) were set by an agent that knew which parts the bench's mechanism and its rivals
  have. A mechanism outside the family (5.4) cannot be the sealed problem of M10, and a proposer's account outside it
  cannot be drawn from; the family therefore shapes what M10 can measure (C009, C018 in another form).
- The tolerance's 4 and N = 60 are this file's; a different choice moves C4 across the line. What a tolerance on
  real records should be (C010) is not answered.
- The yearly series in the `expected` form is noise-free, as the generator's is, and dominated the bench's fits
  (about 99% of every total, evidence section 3); M9 compares it exactly and leaves its treatment to M10.
- Rounding the start to 1/1000 changes the generator's instance; the comparison is at the rounded values on both
  sides, so it does not hide a difference, but G1 and G2 are not exactly what `draw_instance` returned.
- `random.choices` and the builtin `sum` (through `mech.history`) make the generator side depend on the Python
  version; a generator-side replay on another version compares its years within 1e-12 and may still differ in its
  broods if `random.choices` changed. The world side's independence of version rests on the reader's runs under three
  versions on one machine; a second architecture has not been tried.
- M9 gives no way to keep a world statement from a reader of the record and runs no claim in a sexed world (2.6);
  M10 needs both.

- Whether a statistical match between two worlds' draws is the right relation for M10's retention, or only a fit, is
  not settled here (evidence: "on the bench retention was by fit", section 7).

## 14. The reading's findings and their answers

A second agent read the first draft before anything was built, wrote a reader, runner and generator side from its
text alone (in `.superpowers/bridge/m9_build/audit_scratch/`), and ran the whole comparison at the filed seeds. It
confirmed the instances, G1 and G2 line for line against the generator, every worked figure of 8.2, the law check
(to 1e-16), every comparison of 8.3 and the error rate (by simulation), and found world-side draws identical under
three Python versions. Its findings, under its own numbers, with the orchestrating session's rulings for stage 2:

| Finding | What it said | Answer, and where |
|---|---|---|
| A1 | C1 against C2: 7.1 reported its broods, 8.3 asserted them, and no t was named for it | It reads G1's `tolerance` input (6.4, 7.1); Y is asserted equal, B asserted outside t somewhere, filed after the reader's run (8.3) |
| A2 | 5.3's figures were in the pooled unit; in t's unit C4 is past the line and the broods catch it in most draw sets; the opening paragraph would be filed false | The opening paragraph is rewritten (ruling 1): the match is decided by the series for any change of values; the draws test the drawing and the C1/C2 pair; C4 is near the line and separated in most draw sets. 5.3 gives every figure in t's unit; 6.2 likewise; C4's B stays reported. My own figures in t's unit give C2's and C3's largest as 16.4 t, not the 65.7 the finding gives (rose × amber, amber: law difference 0.2857, t 0.0174). *Fix round 1:* 65.7 = 4 × 16.43, the figure in units of t/4 (σ_g·√(2/N)), as the second agent showed; nothing rests on it |
| A3 | `mech.next_gen` uses the builtin `sum`, compensated since 3.12; the generator side's years differ between versions | The runner sums in explicit loops and uses `sum` nowhere in the series (2.4); one year's value is pinned (8.2); 3.3 and 13 name `sum` beside `random.choices`; a generator-side draw records `python` and replays its years within 1e-12 (3.4, 7.3, `replay.py`) |
| A4 | `lang_m6.parse` takes a whole source; there is no per-block entry | `lang_m9` runs `lang_m6.parse` on the whole source and reads the sexed blocks again in their place; what `lang_m6` gives such a block is said (2.1) |
| A5 | Ill-formed blocks whose codes depend on how they are written; cases with no code or level | The blocks are written out in full with exact pairs, filed before the reader runs (2.5); R8's rule is one: a `shows` line is read or refused whole, and its states then lie in no line (2.2); R12, R19 block level, R23 at the second line; a key that is neither form is `not_a_state` (R24); an `egg` line without its colon is `unknown_line` and leaves the factor absent (R25); a fraction in `per-organism` or `transmit` is `value_out_of_range` (R26, R27); the contradictory parenthesis is gone |
| A6 | Importing the generator writes `__pycache__` beside it; only two digests were to be checked | The generator runs in a process of its own with `-I -B`; the folder's listing is asserted as well (4.5; decision 21 in section 10) |
| A7 | The generator's layout hard-codes words; `creature` comes from nowhere; a kind with no adult has no outcome on the generator side | `render` is restricted to the filed design, three kinds and seventeen years, and refuses others (`render_not_fit`); the creature is stated by the caller (3.5); the generator side files `no_parent` (4.5) |
| B1 | Counts of statistics, and pairs that are one statistic | Corrected (39, 25, 45) and the bound called an upper one (6.3); C4's two statistics are one (5.3) |
| B2 | σ_g was written as a variance, and mech.py computes in floats | Corrected (6.3) |
| B3 | The egg factor's quoted provenance and "commonest" are not in any cited source | Removed; the egg factor is built because M9's text names it, and the evidence file's sentence is cited for what it says (5.2; section 10, item 6) |
| B4 | "17 to 53 spreads" and "at the line" were in the pooled unit | 6.2 rewritten in t's unit |
| B5 | A second agent's re-run in this container is no second machine | Said; the reader's three-version runs cited as the nearest thing done; a second architecture not tried (3.3, 13) |
| B6 | gen.py line 125 is instance A's `kinds` | Corrected: the order is the `kinds` argument, the world's `shows` order (4.2) |
| B7 | The controls' survival rows repeat G1's draw for draw | Said in 5.3 and in the opening paragraph |
| B8 | M9 keeps no world from a reader and runs no claim in a sexed world; 8.2's weight-3 example is instance A's | Both said to be M10's (opening paragraph, 2.6, 13); the example replaced by weight 2 (8.2) |
| B9 | `tolerance` is M4's role | Said: M4's role reused with another value (decision 2, 7.1) |
| C1 | "The last" start share | Said: `stock[3]`, XXX, last in the generator's order (4.1) |
| C2 | The parenthesis on an unread `egg` line contradicts itself | Replaced by the rule in 2.2 (a refused `egg` line leaves the factor absent) |
| C3 | Whether the states inside a `shows` line keep their order | They do not: stored in state order (2.2) |
| C4 | The record checks of draws in two places | One place, `record.py` (section 1, 7.2) |
| C5 | Replay's key for draws; what the draw's runner returns | Draws under `draws`; the keys compared and not compared are listed (3.4, 7.3) |

## 15. As built

Built in stage 2 on 2026-12-18, in this order of commits: the generator brought in (a0ba8bd); the change to
`record.py` and `replay.py` (a0e9373), after which the tests of M2 to M6b ran (221 passed); this file's revision
(4784023); the worlds, the ill-formed blocks in full and every expectation but the tolerances (98fe20d), before the
reader or the runner first ran; the reader, the generator side, `draws.py` and the tolerances computed from the
generator's code (96cdf16), before the runner first ran; the runner, the driver and `test_m9.py` (b5c3855).

**Callable, read-only functions** (stage 2 ruling 10). In `runner_m9.py`, each taking a sexed world's parsed content
from `lang_m9`: `young_distribution(p, m, f)`, the young's exact distribution over states for a mother in state m and
a father in state f; `series(p)`, the yearly series in binary64 (`states`, `kinds`, `extinct_after`); `draw(p, design,
seed)`, one record or a refusal; `render(record, kinds, creature, design)`; and the class `Law` beneath them
(`Y`, `adults`, `step_exact`, `kind_shares_exact`). In `generator_m9.py`: `parameters(p)`, `draws`, `law` and
`tolerance_table`. In `src/fable_constructor/draws.py`: `per_draw`, `summaries`, `compare`, `sample_sd`. **The census
form uses the binary64 shares, read exactly, as its weights** (3.2, item 3); it is drawn in the report only. **An id
with dots** (`M10.sealed`) is accepted in a sexed world, with G1's digest (tested). The names `draw`,
`draw_design`, `seeds`, `summaries` and `generator_parameters` are kept; the `seeds` input is keyed by side
(`world`, `generator`, `spread`).

**What `lang_m6` gives a sexed block** (2.1): reader label L2 and the refusals `unknown_line` (the `sexes`,
`transmit`, `weight`, `shows` and `years` lines), `not_a_genotype`, `per_organism` (where n ≠ 2) and `missing_line`;
`lang_m9` discards that reading (tested on G1).

**Choices made while building**, none of which changes a filed expectation:

- A block's `no_end` refusal, which the splitter makes and not `lang_m2.parse_world`, is kept when L5 reads the block
  again.
- While the locus is unread, `weight` lines are not checked against the units, as state-naming lines are not
  (decision 18); R15 depends on it. The number and range of a `survive`, `start` or `egg-pass` line are checked even
  while no state is known; only the state named is not.
- A `locus` line with fewer than two, more than four, repeated or longer-than-one-letter unit names is `unit_name`
  (5.1 gives two to four kinds).
- R6 has `transmit mother 3` as well as `transmit father 0`, so that the sum holds and the block's one code is
  `weight_not_used`; the blocks that need an egg factor (R12, R22 to R24) are G1 with the factor written out over its
  eight states. Each block's comment in `ill_formed_m9.l5` says what it changes.
- A design whose parents or marked young are of a year after the first draws them from the exact values of that
  year's binary64 shares, as the census does; the filed design uses year 1, whose shares are exact.
- σ_g for a B statistic is set to 0 where every parent pair of the cross gives the kind exactly 0.0 in mech.py's
  `young_dist`, or gives the other kinds exactly 0.0; E[p(1 − p)] is computed as E[p·q] with q the sum of the other
  kinds' entries. Otherwise a sum of entries rounded to 0.9999999999999999 would give a t of about 1e-9 where the
  specification says t = 0.
- The generator side's `runner` input also lists `lang_m9.py` among its data files (`parameters` reads a parsed world).
- H1 is in mech.py's family (n 1, a 1, b 0), so its mech.py series is read through `generator_m9.law`.
- Replay is called with `checker_now = {}`: M9's record holds no check, and nothing compiles.

**What the runs showed.** Every ill-formed block gave exactly its filed pairs at the reader's first run. The pinned
binary64 values (8.2) came out bit for bit; every worked fraction of 8.2 came out exactly. The tolerances, computed
first, had 39, 25 and 45 statistics with σ_g > 0 for G1, G2 and N2, as 6.3 said, and the two worked examples of 6.3
(t 0.0516 and 0.01664; 6.3 now gives 0.0166). The comparisons at the filed seeds (largest |difference|/t over statistics with t > 0):

| Comparison | B outside (at t = 0) | V outside | S outside | Y largest difference | Match |
|---|---|---|---|---|---|
| G1 world, G1 generator | 0 (largest 0.672 t) | 0 | 0 | 4.4e-16 | yes |
| G2 world, G2 generator | 0 (0.609 t) | 0 | 0 | 4.4e-16 | yes |
| N2 world, N2 generator | 0 (0.678 t) | 0 | 0 | 1.7e-16 | yes |
| C1 world, G1 generator | 19 (3), largest 21.0 t | 14 (3) | 0 | 0.0587 | no |
| C2 world, G1 generator | 13 (0), 16.2 t | 8 | 0 | 0.0587 | no |
| C3 world, G1 generator | 14 (0), 16.2 t | 10 | 0 | 0.909 | no |
| C4 world, G1 generator | 3 (0), 1.385 t | 0 | 0 | 0.0436 | no (by Y) |
| C1 world, C2 world, G1's t | 15 (3), 13.9 t | 8 (3) | 0 | 3.3e-16 | no (by B) |

These are the reader's figures (8.3), statistic for statistic where it gave them. C4's broods put three statistics
outside t at these seeds; they are reported, not asserted. Replay re-drew all 660 draws and re-read the 9 statements
(669 `same`; the 28 refused blocks are filed as refusals and are not replayed), and the recomputed tolerances and
comparisons equal the recorded ones. The G1 census set (60 draws of 1000 a year) has every year's mean count within
2.50 binomial standard deviations of the expected count [corrected in fix round 1: it read 2.51; the largest is
2.503; and the "(3)" for V in the C1 rows was missing]. The brought-in
folder held `gen.py` and `mech.py` only, with their digests, after every generator-side run. Building the record takes
about 15 seconds; `test_m9.py` runs 27 tests in about 40 seconds.

*Corrections in fix round 1 to the claims above and below.* "Filed before ... ran": the history holds that the
worlds, the ill-formed pairs and every expectation but the tolerances and the generator parameters (98fe20d) were
committed before the reader's code was, and that the tolerances (96cdf16) were committed before the runner's code was
(b5c3855); that the reader and the runner did not run before those commits rests on the builder's word (the runner's
file was written before the tolerances were computed, and not run until after). `generator_parameters` was filed in
96cdf16 with the reader, from the reader's output, not before it ran. The tolerances are "from the generator's code"
for B and S only: see 6.3 as corrected. The three-decimal rule of 6.3 was counted and reported, not applied, until
fix round 1. The generator side's runner input did not list `lang_m6.py`, `lang_m4.py` and `lang_m2.py`, which its
reader imports, and its replay did not compare the parameters it derived again with the filed ones; both are mended
(section 16). After the record change of a0e9373 only the tests of M2 to M6b were run, not M7's and M8's, which
existed. The record rules of 7.2 accepted draws and comparisons that contradict their reads (section 16, 1.7).

**What the tests do not show.** No second machine or CPU architecture was tried, and no generator-side replay under
another Python version; the world side's independence of version rests on the reader's three versions (3.3). The
separation of C4 by the broods is shown at the filed seeds only. The check that the generator writes nothing beside
itself is a listing of its folder after the runs, not a sandbox: a write elsewhere is not watched. ~~The egg-pass key
of the whole-state form is parsed (R23) but no world of that form is run; no world with three or four unit kinds is
run.~~ [Corrected in fix round 1: such worlds are now run, E3, U3 and U4 of `shapes_m9.l5`, against an independent law
(section 16).] Rendering is shown only for the filed design. ~~`test_every_expectation_is_read` depends on the file's
tests running in order.~~ [Corrected in fix round 1: it also failed when run alone, and showed that a key was read, not
that it was compared; it is replaced by a table from each key to the tests that assert it (section 16).] The report's opening paragraph is read from this file when the report is written, so it says what this file
says at that time.

## 16. Fix round 1: the review's findings and what changed

A second agent re-ran the build at f689445 and read it (`.superpowers/bridge/m9_build/review.md`): its own reader,
law, series, tolerances and draws agree with the build everywhere, and seven of its twenty changes to copies of the
code passed the tests unnoticed. The orchestrating session ruled on each finding (`fix_round_1.md`). This section
answers each finding by its number and says what changed; section 15 is corrected in place, with each correction
marked. The round's expectations (16.1, 16.2, the instances and the independent law's worlds) were filed in 38cc3bb
before the round's tests ran; before filing, the build agent had run the new worlds once through the runner and the
independent law to see that they parse and run, and had printed S1's year-1 adults.

### 16.1 A record worked by hand, for the summary routine (ruling 2)

Kinds a, b; design 2 broods of 3 young per cross, 10 marked; two records with the same broods and survival
{a 7, b 4} and {a 9, b 4}; years [{a 1/4, b 3/4}]. The broods, as counts of (a, b) in each of the two broods of a
cross: a × a (3, 0), (1, 2); a × b (2, 1), (2, 1); b × a (0, 3), (3, 0); b × b (1, 2), (0, 3).

- **B** (a cross's young of the kind over 2 · 3 = 6): a × a: a 4/6 = 2/3, b 2/6 = 1/3; a × b: a 2/3, b 1/3; b × a: a
  3/6 = 1/2, b 1/2; b × b: a 1/6, b 5/6.
- **V** (sample variance of the two counts, divisor 1): a × a: a's counts 3, 1, mean 2, (1 + 1)/1 = 2; b's 0, 2, also
  2. a × b: 2, 2 and 1, 1: 0. b × a: 0, 3, mean 3/2, (9/4 + 9/4)/1 = 9/2, and likewise for b. b × b: 1, 0, mean 1/2,
  (1/4 + 1/4)/1 = 1/2, and likewise for b.
- **S** of the first record: a 7/10, b 4/10 = 2/5. Over the two records: a's mean (7/10 + 9/10)/2 = 4/5, its sample
  standard deviation √(((−1/10)² + (1/10)²)/1) = √(1/50); b's mean 2/5, deviation 0. Every B and V deviation is 0.
- **Y**: `1|a` 0.25, `1|b` 0.75, the same in both records.

### 16.2 The weighting of parents by survival, by hand (ruling 4)

The ruling asked for a cross of N1. N1's survival is equal within each of its kinds (dark: AA/off and Aa/off 1;
pale: all three 3/5; grey one state), so in N1, as in the generator's family, drawing parents by x(s)·surv(s) within a
kind is the same as drawing by x(s), and no cross of N1 can show it. The review's premise that N1's survival differs
within a kind is mistaken. The world **S1** (`shapes_m9.l5`) is added for this: units X Y, n 2, one unit from each
parent, no weight; kinds dk (XX, XY) and lt (YY); survival XX 1/5, XY 1, YY 1; start XX 1/2, XY 1/4 (YY 1/4).

Cross dk × lt. Year-1 adult weights x·surv: XX 1/2 · 1/5 = 1/10, XY 1/4 · 1 = 1/4, YY 1/4. A mother of kind dk is XX
with chance (1/10)/(1/10 + 1/4) = 2/7 and XY with 5/7; the father is YY. Y(XX, YY) = {XY 1}; Y(XY, YY) = {XY 1/2,
YY 1/2}. So a young of the cross is dk with chance 2/7 · 1 + 5/7 · 1/2 = 9/14. Drawn by x alone the mother would be
XX with 2/3 and the chance 2/3 + 1/3 · 1/2 = 5/6. For the tolerance, with p the chance given the mother (1 or 1/2):
E[p(1 − p)] = 5/7 · 1/4 = 5/28; Var(p) = 2/7 · (5/14)² + 5/7 · (1/7)² = 50/1372 + 20/1372 = 5/98; one brood's count
has variance 10 · 5/28 + 100 · 5/98 = 1175/98, and the per-draw share (8 broods of 10) variance 1175/(98 · 800) =
47/3136, so σ_g = √47/56 ≈ 0.1224. A mean over N = 60 draws compared with the exact chance (one sample, 6.3's form):
t = 4 · σ_g/√60 ≈ 0.0632. The test asserts the runner's law exactly (2/7, 5/7, the two Y and 9/14), the mean of the
dk × lt B share of dk over the world-side draws at seeds 1 to 60 within t of 9/14, and that 5/6 lies beyond t
(0.190 ≈ 3.0 t). In the generator's family survival is by kind, so no comparison with the generator tests this
weighting; S1 is what does.

### 16.3 Each finding

| Finding | What changed |
|---|---|
| 1.1 No test holds the comparison rule | `test_compare_rule_on_constructed_summaries`: a difference just inside and just outside t in each of B, V and S, at t = 0, and in Y about 1e-12; section 15's counts filed after the run (`section15_table`, marked) and asserted against change by `test_section_15_table` |
| 1.2 The shared summary routine | `test_summary_routine_worked_by_hand`, on the record of 16.1 |
| 1.3 One parse for both sides | `test_G1_G2_are_the_generators_instances` runs `draw_instance` at 9101 and 9102 in the generator's process (`generator_m9.instance`) and finds `parameters(G1)` and `parameters(G2)`, start rounded as 4.1 says, and the tries 13 and 9. The opening paragraph says both sides read one parse. `_about` says `generator_parameters` was filed with the reader, from its output |
| 1.4 Survival weighting not testable | S1 (16.2), `test_survival_weighting_by_S1` |
| 1.5 Shapes M10 calls, not run | The second agent's law brought in as `fixtures/m9/indep_law_m9.py` (unchanged but for a comment header; it names no model or service); U3 (three units, weights in both sexes), U4 (four units, n 3), E3 (whole-state egg-pass keys, three egg states), E4 (a = 0, state-keyed egg factor) and S1 in `shapes_m9.l5`; `test_runner_against_the_independent_law` on all fourteen worlds on file: every Y(m, f) exactly, every series bit for bit, a draw made |
| 1.6 Replay cannot fail | `test_replay_notices_a_changed_draw`: a small record whose first world-side draw has one survival count changed after drawing, and whose generator-side draw has one young moved between kinds, replayed through the driver's runners: `different` for both (fields `record`, `record.broods`), `same` for an unchanged draw. `run_replay` now takes a record and nothing else: tolerances recomputed from the record's `generator_parameters`, `draw_design`, `seeds` and `summaries` inputs, comparisons from the replayed draws and the record's inputs; the test's replay loads the log from disk. The replay's outcome stays in the report, as M3 has it; it is not filed |
| 1.7 Record rules too loose | 7.2's dated addition, then `record.py` (ae9afb9); `test_record_refuses_draws_and_comparisons_that_contradict_their_reads` on a copy of the record: six of the second agent's seven probes refused; the seventh (a comparison with `match` flipped) accepted, since whether `match` is right is replay's to show |
| 1.8 The folder check ran too early | A module-scope finaliser checks the brought-in folder's listing and digests after every test of the module |
| 1.9 `test_every_expectation_is_read` | Replaced by `KEY_TESTS`, a table from each key to the tests that assert it, checked against the file's text (each named test exists and names its key); `reported_not_asserted` is named as a list no test asserts; it passes run alone |
| 2.1 A2's 65.7 | Section 14: 65.7 = 4 × 16.43, in units of t/4; nothing rests on it |
| 2.2 "Filed first" and the history | Section 15, corrections paragraph; `_about` of `expected_m9.json` |
| 2.3 "From the generator's code alone" | 6.3, section 15 and `_tolerances_about` reworded: the generator's law for B and S, its draws for V summarised by the comparison's routine, at parameters the M9 reader derives |
| 2.4 The opening paragraph | Rewritten: all four controls differ from G1's series; C1 against C2 equal exactly; one parse; what ties G1 and G2 to the generator; what the egg factor and the three- and four-unit worlds are compared with; what holds the rule and replay. 5.3's 4.4e-16 is reconciled with the table's 3.3e-16 |
| 2.5 The three-decimal rule counted, not applied | `compare` applies it: a three-decimal value that differs is outside unless the second side's value lies within `years_abs` of a rounding boundary (`near_boundary`); `test_three_decimal_rule_each_branch`. As written, with the boundary's tolerance equal to the series' 1e-12, the rule can make no value outside that the 1e-12 rule leaves inside (two values within 1e-12 that round differently have a boundary between them, so the second lies within 1e-12 of it); the test shows each branch, the outside one with a tolerance of 1e-4. No outcome at the filed seeds changed |
| 2.6 Other Python versions | The second agent's draws under 3.11.18, 3.12.3 and 3.13.18 are that agent's check (world side identical; generator side's broods, survival and text identical, years within 3.3e-16 under 3.11); no test holds them; replay under another version was not run |
| 2.7 The generator's runner input | `GEN_RUNNER` lists `lang_m6.py`, `lang_m4.py` and `lang_m2.py`; a generator-side draw carries `parameters`, the content digest of the generator parameters it was made at; on replay `gen_runner` derives them again from the statement, and a difference replays `different`. The run of record was made again |
| 2.8 Tests after the record change | Section 15 says only M2 to M6b ran after a0e9373; after ae9afb9 see 16.4 |
| 2.9 | As 1.9 |
| 2.10 | As 1.7; 7.2 says what the record does not check |
| 3.1 2.51 | 2.50, marked in section 15 |
| 3.2 "(at t = 0)" for V | Given in section 15's table |
| 3.3 669 | 660 draws and 9 statements; the 28 refusals are not replayed (section 15) |
| 3.4, 3.5 Table 2.2 | "two to four, different, one ASCII letter, case-sensitive" |
| Ruling 16 | The sentence "A world that a search or a model writes is itself a conjecture" no longer stands as the owner's words in specifications 05 (two places), 10 and this one; each gives the owner's answer from the ledger and the sentence as the session's reading |

### 16.4 What the round's runs showed

The run of record was made again (`FABLE_SLA_SCALE=2.0`): `test_m9.py` 36 passed. Every comparison's counts are as
in section 15's table, now filed (`section15_table`, marked as taken from the run) and asserted; the three-decimal
rule, now applied, changed no outcome. The independent law and the runner agree on all fourteen worlds (Y exactly,
series bit for bit). `draw_instance` at 9101 and 9102, in the generator's process, gives G1's and G2's parameters.
S1's drawn dk × lt share lies within t of 9/14. Replay of the small record gives `different` for the two changed
draws and `same` for the unchanged one; the full replay, from the record file, gives 669 `same`, and every tolerance
and comparison recomputed from the record's inputs equals the recorded one. After the record change of ae9afb9,
`test_m2.py` to `test_m6b.py`, `test_m8.py` and `test_manifest.py` together gave 327 passed (20 min); `test_m7.py`
was not run (the orchestrating session runs the whole folder after this round).

**The second agent's twenty changes, run again** on a copy of the repository at b88b0ff with its own `mutate.py`
(only the folder it writes to changed): all twenty are noticed.

| Change | Noticed by |
|---|---|
| reader drops `weight father` lines | `test_generator_parameters_and_folder`, `test_inputs_as_filed`, `test_comparisons_done_when`, `test_section_15_table` |
| an ill-formed block's line (R4 78 → 79) | `test_ill_formed_blocks_refused_with_their_pairs` |
| reader without `weight_not_used` | `test_ill_formed_blocks_refused_with_their_pairs` |
| an exact transmission value | `test_transmission` |
| runner ignoring whole-state egg keys | `test_runner_against_the_independent_law` |
| one filed t × 1.5 | `test_inputs_as_filed` |
| comparison rule `d > 10 t` | `test_compare_rule_on_constructed_summaries`, `test_section_15_table` |
| comparison ignoring V and S | `test_compare_rule_on_constructed_summaries`, `test_section_15_table` |
| summary routine's B divisor + 1 | `test_summary_routine_worked_by_hand`, `test_section_15_table` |
| parents not weighted by survival | `test_survival_weighting_by_S1`, `test_draw_refused_on_both_sides` |
| G2's expected match flipped | `test_comparisons_done_when` |
| C4 made G1 in law with another digest | `test_comparisons_done_when`, `test_section_15_table` |
| a pinned value's last digit | `test_pinned_binary64_values` |
| the series' inner loop reversed | `test_pinned_binary64_values`, `test_runner_against_the_independent_law`, `test_section_15_table` |
| the adults' sum reversed | the same three |
| replay comparing nothing for draws | `test_replay_notices_a_changed_draw` |
| replay's world runner returning the recorded payload | `test_replay_notices_a_changed_draw` |
| the manifest's sha256 of gen.py | `test_manifest.py` (`test_copy_digest`) |
| one byte of gen.py | `test_manifest.py`, `test_generator_parameters_and_folder`, the folder finaliser |
| a file written beside the generator after the folder check | the folder finaliser (an error at the module's teardown) |

**What the round does not show.** The tests are held against these twenty changes, not against every change. The
record still does not recompute a comparison's `match` on append, and two world-side sets may read any world's
tolerance. The three-decimal rule, as written, cannot by itself put a value outside (2.5 in 16.3). The draws of other
Python versions are the second agent's check and held by no test; no replay was run under another version, and no
second machine was tried. S1 shows the weighting by survival in one cross of one world.
