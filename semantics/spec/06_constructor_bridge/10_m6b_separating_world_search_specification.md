---
title: "Constructor bridge 10: specification of milestone M6b, a search for a world that separates two accounts"
created: 2026-12-17
status: draft
method: "LLM-assisted. Written by the agent that builds M6b, before any M6b code, from M6b's text in 02_milestones.md (its rules, the table of files to bring in, the first case and M6b itself), sections 4.3, 4.4, 4.4a and 9 of 01_bridge_theory.md, the parts of 03_evidence_from_build_sessions.md M6b cites (X001, X003, X008, X009, X011, X013, C005, C013, C018, C023, C024, sections 6b to 6d), the M1, M2, M4, M5 and M6 specifications, the M3 as-built file, src/fable_constructor/ and the fixtures m1 to m5. The set searched was fixed (section 2) before any result over it was computed; the expected values of section 9 were then computed by hand where the section says so and otherwise by scratch scripts of the same agent, which are not kept; section 0 lists what was seen when. Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests or the other files of the proposal."
sources:
  - semantics/spec/06_constructor_bridge/02_milestones.md
  - semantics/spec/06_constructor_bridge/01_bridge_theory.md
  - semantics/spec/06_constructor_bridge/03_evidence_from_build_sessions.md
  - semantics/spec/06_constructor_bridge/04_m1_fixture_specification.md
  - semantics/spec/06_constructor_bridge/05_m2_language_and_record_specification.md
  - semantics/spec/06_constructor_bridge/06_m3_record_as_built.md
  - semantics/spec/06_constructor_bridge/07_m4_grain_span_and_origin_specification.md
  - semantics/spec/06_constructor_bridge/08_m5_retention_specification.md
  - semantics/spec/06_constructor_bridge/09_m6_operators_specification.md
  - src/fable_constructor/
  - tests/fable_constructor/fixtures/brought_in/x008/
  - tests/fable_constructor/fixtures/m1/expected_m1.json
  - tests/fable_constructor/fixtures/m2/accounts_m2.l2
  - tests/fable_constructor/fixtures/m4/x009.l3
  - tests/fable_constructor/fixtures/m4/expected_m4.json
  - tests/fable_constructor/fixtures/m5/expected_m5.json
layer: semantics (specification for a proposal; see ADR-0005)
---

# Constructor bridge 10: specification of M6b

M6b builds a search over a set of worlds filed first, for a world on which two accounts that tie on every stated
world get different verdicts. The search is handed, per world, only whether the two verdicts differ; it files the
worlds it finds as conjectures written by the search, unadmitted; and the report says, for each tie, whether it
was separated within the tie worlds' lines, separated only by adding a line of a kind they lack, or not separated
in the set. "M6b" is the milestone's text in `02_milestones.md`; "theory" is `01_bridge_theory.md`; "evidence" is
`03_evidence_from_build_sessions.md`; "M1 spec", "M2 spec", "M4 spec", "M5 spec" and "M6 spec" are files 04, 05,
07, 08 and 09 of this folder, and "M3 as built" is file 06. Where M6b's text and this specification differ, the
specification governs and says why (section 12). [Marr:A]

Nothing M6b computes is evidence about the gene-level account, the organism-level account or any theory of
selection. Every world searched, every value set, every account and every expectation below was written by
holders of the gene-level answer (milestones, "The first case"); every world on file is a conjecture and
unadmitted (M2 spec, decisions 12 and 12a), and every world the search finds is filed as one. The owner's
statements recorded in the M2 specification's opening sections apply: a world a search or a model writes "is
itself a conjecture"; nothing in the machine observes, and admission is a person's field ("If that functionality
is missing, don't add it. Just leave as is"); of the two readings of the condition on a verdict steering
variation, (B) "sounds closer", with two marks (a verdict tells two accounts apart if it "adds detail currently
missing", and if it "can be used to criticize"); no reading is fixed by an event. The search reads only whether
two verdicts differ, on unadmitted worlds, and returns worlds proposed for admission: it fits (B), and under (A)
reads nothing that is evidence yet (theory 4.4). It steers nothing: it varies no account and admits no world.

Each decision says what is decided and why. A decision on a point theory section 9 leaves to the owner states the
choice this specification is written under and is marked **(the specification's own)**. Where a reading the text
does not fix changes a result, the results are given under each reading and no answer is asserted.

## 0. What was seen before what

The order in which this file was written, so that a reader can judge which choices could have been steered by
results:

1. Read before writing anything: M6b's text and the files it cites; the figures on file for the three pairs on F1
   and X9 (`expected_m1.json`, `expected_m4.json`, `expected_m5.json`, evidence 6b to 6d). So the tie worlds and
   the separating worlds of every pair on its stated worlds were known before the set was fixed. M6b's text
   states them too.
2. Fixed next: the set searched (section 2), from M6b's text, with the decisions of section 10 on what "changed in
   one line" covers. No verdict on any world of the set outside F1, Wc and Wt had been computed.
3. Computed after the set was fixed, by scratch scripts not kept: the runner verdicts of G, O and Ob on every
   world of the runner sets (X008's library and `lang1b.py`, as brought in), of Gl and Gh on the one-locus grid
   and on X9 (`runner_m4.py`), and the checker statuses of Gu and O_anch on every world of the checker set in
   both configurations, through M3's L2 route in the one-edit form of section 5. Section 9 marks each expected
   value with its source.
4. The rules of sections 3 and 8 (the bit, the tie, the kinds of a line, the outcome) and the checker's form and
   configurations (section 5) were settled before step 3, from the figures on file in step 1; among those figures
   was the M6 specification's table showing that a stretch account is not comparable in any one-locus world. The
   W6 changes were added to `S_OOb` before the scratch run over them. The prose of this file was written after step
   3, and section 9's values come from it; no set, rule or reading was changed after a result over the set was seen.

## 1. Where things are

**Decision 1.** Stage 2 builds:

| File | What |
|---|---|
| `src/fable_constructor/search.py` | the search (section 6): case-free, language-free, importing nothing but `__future__` and `typing`; the `Differ` object it is handed and `sweep` |
| `src/fable_constructor/separation.py` | the per-world bit, from plain tables of cells (section 3): a runner state by `retention.world_state`, a checker verdict by `retention.effective_status`; the tie of a pair on stated worlds; the classification of found worlds (section 8). Imports `record` and `retention` only |
| `tests/fable_constructor/fixtures/m6b/make_set.py` | writes `set_m6b.l2` from section 2's definition; the test runs it again and compares bytes |
| `tests/fable_constructor/fixtures/m6b/set_m6b.l2` | every world of every set, as L2 world blocks, and the problem block P6b naming the sets as families; generated and committed before any run |
| `tests/fable_constructor/fixtures/m6b/kinds_m6b.py` | the line kinds of a world statement (section 8.2), read from its parsed content |
| `tests/fable_constructor/fixtures/m6b/m6b_driver.py` | files the sources, statements, inputs and cells into one record, derives the bits, calls the search, files the search events and the found worlds, replays the runner cells, and builds the report; imports M1's, M2's, M3's and M4's fixture code read-only |
| `tests/fable_constructor/fixtures/m6b/expected_m6b.json` | every expectation of section 9 with its source, filed and committed before the first run |
| `tests/fable_constructor/test_m6b.py` | the test |

Nothing is brought in: the files M6b's rows of the bring-in table name (X008's `lang1.py`, `lang1b.py`,
`statements.l1`, `statements_b.l1`; X009's `run.py`, `run_b.py`) are already under
`tests/fable_constructor/fixtures/brought_in/x008/` and `.../x009/`, with their manifest entries. *Why:* the brief's
division of code (the package knows no language and no case, M3 B1); the search is in the package because it reads
nothing but keys and bits.

**Decision 2: a change to M3's record.** `record.py` gets one rule for the `search` kind, which M2 listed and M3
left unchecked: a `search` event is filed by a writer whose `as` is `search` (an entry in `WRITERS_OF_KIND`), and it
reads exactly one `input` of role `set_searched`. Nothing else in `record.py` changes; the role `set_searched`
exists. The change is made in its own commit before M6b's code, and the M3, M4 and M5 tests are run after it.
*Why:* M2 spec decision 12a has the search as the writer of what it finds; without the rule a model could file a
search event and the record would not refuse it.

## 2. The set searched

### 2.1 The one-locus grid

M6b: "one-locus two-allele copying worlds with `survive` DD, Dd, dd each in {1/2, 7/10, 1}, `pass Dd D` absent or
in {11/20, 9/10}, `start D` in {1/20, 1/10, 1/2}". The **grid** is every combination, 3 × 3 × 3 × 3 × 3 = **243**
worlds. Each is an L2 world block, lines in this order:

```
world g001
  heredity copying
  locus A: D d
  per-organism 2
  survive DD 1/2
  survive Dd 1/2
  survive dd 1/2
  start D 1/20
  run 40
end
```

with `pass Dd D <share>` after the `survive` lines when the pass value is not "absent". The fixed lines
(`heredity copying`, `locus A: D d`, `per-organism 2`, `run 40`) are F1's. **Ids and order:** `g001` to `g243` in
the order of `itertools.product` over (DD, Dd, dd, pass, start), each list in the order written above (survivals
1/2, 7/10, 1; pass absent, 11/20, 9/10; start 1/20, 1/10, 1/2); so `g001` is (1/2, 1/2, 1/2, absent, 1/20) and the
index of (a, b, c, p, s) is 81a + 27b + 9c + 3p + s + 1 with each value replaced by its position (0, 1, 2). Five
grid worlds have the content of F1 worlds: W0 (1, 1, 1, absent, 1/10) is `g236`; W1 (1/2, 1, 1, absent, 1/10) is
`g074`; W2 (1, 1, 1, 9/10, 1/10) is `g242`; W3 (1/2, 1, 1, 9/10, 1/10) is `g080`; W4 (1/2, 1, 1, 11/20, 1/20) is
`g076`. W5 (dd 4/5), W6 (three alleles) and B1 (blending) are not in the grid. [Marr:A]

### 2.2 The tie worlds, each changed in one line

M6b: "each tie world changed in one line, which may add a line of an existing kind (`pass Dd D 9/10` to W0)".

**Decision 3 (what a one-line change is).** A one-line change of a tie world T replaces the value of one of T's
lines `survive DD`, `survive Dd`, `survive dd`, `start D` by another value of the grid's set for that line, or sets
its `pass Dd D` line to another value of the grid's pass set (absent, 11/20, 9/10): adding the line where T has
none, changing it, or removing it. Every other line is unchanged. Lines the grid gives no value set for (`heredity`,
`locus`, `per-organism`, `run`, and in W6 `survive De`, `survive de`, `survive ee`, `start d`) are not changed.
A change that gives the same content as an earlier world of the set (by content digest, M2 decision 15) is not
listed again; a change that L2 refuses is filed as a refusal and not searched. *Why:* M6b names one example, an
addition of `pass` from the pass set; reading every changed value from the grid's own sets keeps the set one that
can be counted from M6b's text alone, and the grid's lines are the only ones it gives values for. Removal is a
change to "absent", a value M6b's set holds. **(The specification's own** where it goes beyond M6b's example.)

**Decision 4 (which tie worlds are changed).** The tie worlds of each pair are those M6b's text names, which the
build checks against the cells (section 3.4):

| Pair, side | Tie worlds | Changed | Left out |
|---|---|---|---|
| G and O, runner | W0, W1, W5 (with every claim under (ii), also B1) | W0, W1, W5 | B1: M6b, "whose changes are left out" |
| G and O_anch, checker | W1, W5, Wc | W1, W5, Wc | — |
| O and Ob, runner | W0 to W6 (section 9.3) | W0 to W6 | B1 is not a tie world (Ob has no verdict there) |
| Gl and Gh, runner | none on one-locus worlds (section 9.4) | none | — |

The changes, in order (tie world, then line in the order `survive DD`, `survive Dd`, `survive dd`, `pass Dd D`,
`start D`, then value in the set's order), with the ids `<tie world>_<line>_<value>` (`/` written `_`, absent
written `absent`):

- **W0, W1, W2, W3, W4:** every one-line change is a grid world (their values all lie in the grid's sets); none is
  listed again. W1's change `survive DD 1` is W0.
- **W5** (DD 7/10, Dd 1, dd 4/5, absent, 1/10): `W5_dd_1_2`, `W5_dd_7_10`, `W5_dd_1` are grid worlds; the other
  **8** are not: `W5_DD_1_2`, `W5_DD_1`, `W5_Dd_1_2`, `W5_Dd_7_10`, `W5_pass_11_20`, `W5_pass_9_10`,
  `W5_start_1_20`, `W5_start_1_2`.
- **Wc** (DD 1/100, Dd 1, dd 1, absent, 1/10): `Wc_DD_1_2`, `Wc_DD_7_10`, `Wc_DD_1` are grid worlds (`Wc_DD_1` is
  W0); the other **8** are not: `Wc_Dd_1_2`, `Wc_Dd_7_10`, `Wc_dd_1_2`, `Wc_dd_7_10`, `Wc_pass_11_20`,
  `Wc_pass_9_10`, `Wc_start_1_20`, `Wc_start_1_2`.
- **W6** (three alleles; DD 1/2, Dd 1, dd 1, `pass Dd D 9/10`, `start D 1/10`, `start d 8/10`): **9** worlds,
  `W6_DD_7_10`, `W6_DD_1`, `W6_Dd_1_2`, `W6_Dd_7_10`, `W6_dd_1_2`, `W6_dd_7_10`, `W6_pass_absent`,
  `W6_pass_11_20`, `W6_start_1_20`; and one refused, `W6_start_1_2` (stated start shares 1/2 and 8/10 sum above 1:
  `value_out_of_range`, M2 decision 2a).

### 2.3 The sets, and their sizes

| Set | Worlds, in order | Size | Swept or sampled |
|---|---|---|---|
| `S_GO` (G and O, runner) | the grid; then W5's 8 | 243 + 8 = **251** | swept |
| `S_ck` (G and O_anch, checker) | the grid without `g236` (W0, the base: its edit is a `no_op` and asks nothing, as X008's `compile_down` says); then W5's 8; then Wc's 8 | 242 + 8 + 8 = **258** | swept |
| `S_OOb` (O and Ob, runner) | the grid; then W5's 8; then W6's 9 | 243 + 8 + 9 = **260** | swept |
| `S_gl1` (Gl and Gh, runner, one-locus lines) | the grid | **243** | swept |
| `S_gl2` (Gl and Gh, runner, two-locus lines) | X9: E0, L0, L001, L01, L05, H0, H001, H01, H05, N (M4's worlds, `x009.l3`) | **10** | swept |

Every set is swept: each world is visited once, in the order of the table. **Decision 5 (no sampling).** No set is
sampled; the search offers only a sweep. *Why:* every set is small enough to sweep at the cost of section 9.6, and a
sweep settles (1) for its set (theory 4.4a: "A swept finite set settles (1) for that set"); a sample would need a
seed and a size filed first and could settle nothing. The report still states "swept" for every set, as M6b asks.

**Decision 6 (one source for all sets).** `set_m6b.l2` holds the 243 grid worlds, the 16 W5 and Wc changes, the 9
W6 changes and the refused `W6_start_1_2` (269 world blocks, one refused), and one problem block:

```
problem P6b
  text: does any world of a set filed first give two accounts that tie on every stated world different verdicts
  family S_GO: g001 ... g243 W5_DD_1_2 ... W5_start_1_2
  family S_ck: g001 ... g235 g237 ... g243 W5_DD_1_2 ... Wc_start_1_2
  family S_OOb: g001 ... g243 W5_DD_1_2 ... W6_start_1_20
  family S_gl1: g001 ... g243
  rivals: G O Ob Gu O_anch Gl Gh
end
```

(each family written out in full, in the order of 2.3). Each world block carries a comment saying what it is (a
grid point, or which tie world's which line was changed). `S_gl2` is the family X9 of `x009.l3`, filed from that
source. `make_set.py` writes the file; the test runs it again and compares the bytes, and parses every block (269
worlds, of which 268 parsed and `W6_start_1_2` refused with `value_out_of_range`; the problem parsed with its
families resolved). Every world of the grid and of the changes is filed as a statement with writer `{name: "the M6b
build agent (set of section 2, written out by make_set.py)", as: "model"}`, boundary `inside_beta` stated by that
agent. *Why model and not script:* the worlds are the build agent's choice, read from M6b's text; a script only
writes them out. So each is a conjecture (M2 decision 12a) before the search touches it.

## 3. Verdicts, the bit, and ties

### 3.1 A runner verdict

A runner account's **state** in a world is M5's (`retention.world_state`, M5 spec decision 16): from the verdicts of
every claim of the account in that world, under reading (i) or (ii) of theory 9 item 11, one of `holds`, `fails`,
`not comparable`. An account with one claim (O, Ob, Gl, Gh) has the same states under both readings; G has three.

### 3.2 A checker verdict

A checker cell's **verdict** is its effective status (`retention.effective_status`: the status, or the re-run's
where the first call timed out, M1 spec decision 16), when that is `certified` or `refuted`. Any other effective
status (`unsettled`, `timeout` after its re-run, `error`) is **no verdict**.

### 3.3 The bit

**Decision 7 (what the search is handed).** For a pair (A, B) and a world, the bit is `True` when both accounts have
a verdict there and the verdicts differ: on the runner, one holds and the other fails (M5 spec decision 18); on the
checker, one is certified and the other refuted. Otherwise the bit is `False`. The search is handed the bit and
nothing else. *Why:* M6b says "whether the two verdicts are the same". A world where an account has no verdict
(`not comparable`; no checker verdict) does not have two verdicts to compare, so it cannot answer "different"; it
is handed as `False`. The bit says nothing about which account holds, and nothing about why a world is not
compared. That a `False` covers both "same" and "not compared" is a loss for the search, which never needs the
difference; the report, computed from the cells and not by the search, keeps it apart (section 8). [Marr:A]

The other reading, "same" as equal states with `not comparable` a state like the others, is not built: it would
make Gl and Gh "different" in every one-locus world (Gl holds; Gh does not apply), which M6b's expectation for that
pair excludes, and it would let the search find worlds where one account merely does not apply. Section 12 states
where M6b's text points both ways.

### 3.4 A tie

**Decision 8 (when two accounts tie).** On a list of stated worlds, a pair is:

- **tied**, if no stated world gives the bit `True` and at least one gives both accounts the same verdict (these are
  its **tie worlds**);
- **separated**, if some stated world gives the bit `True`;
- **not compared**, if no stated world gives both accounts a verdict.

Only a tied pair is searched. The stated worlds of each pair are: on the runner, F1 (W0 to W6, B1), the family the
accounts' claims are stated over (for Gl and Gh, the one-locus part of the question, as section 9.4 says); on the
checker, M1 (b)'s jobs W1 to W5, Wc and Wt. *Why "at least one" world with the same verdict:* M6b says that under
reading (i) G and O have "no tie"; under (i) G has no verdict in any world of F1, so no world separates them, and
without this clause the pair would be called tied on worlds where it is compared nowhere. **(The specification's
own)**, since M6b does not define a tie beyond its examples.

## 4. The runner side

**Decision 9 (which runner for which account).**

| Account | From | Runner | Claims |
|---|---|---|---|
| G, O | `statements.l1` (filed as an L1 source; L2 refuses them as menu forms) | M1's copy of X008's library, `fixtures/m1/lang1_m1.py` (exact fractions, `limit_denominator` each generation), as M3's `runner_A` calls it | G: `follows change copies`, `fades-without-copying`, `knowledge-of`; O: `follows change carriers` |
| Ob | `statements_b.l1` (L1b source) | `lang1b.check_follows_defined`, as M3's `runner_B` calls it | `follows change carriers` |
| Gl, Gh | `x009.l3` (L3 statements) | `fixtures/m4/runner_m4.py` (binary64), `run_cell`, with M4's tolerance input 1e-9 | `predicts next nextg` |

These are the runners M5 read each account's cells from (M5 spec, section 2.2). A world of a set is handed to the
runner as its parsed L2 content, turned into the L1 form X008's library reads by M3's `world_of_content`, or read
by `runner_m4.World` as M4 reads F1. *Why:* M6b: "G and O (M1's copy of X008's library)"; each other account has
one runner on file.

**Decision 10 (the claims searched).** G and O are searched twice: with the `follows` claims alone (one claim
each), and with every claim under reading (ii); under reading (i), with every claim, they are not tied (section 9.1)
and are not searched. O and Ob, and Gl and Gh, have one claim each, so (i) and (ii) give one state per world and the
pair is searched once; the test checks that the two readings give equal states on every cell. *Why:* M6b names the
three cases for G and O.

**Decision 11 (a claim at a world outside its family).** An account's claim names a family (`over F1`, `over X9`);
every world of a set but F1's and X9's own is outside it. The runner evaluates the claim at a set's world as it
does at a world of the family (none of the runners reads the family). Each such cell reads the `set_searched` input
whose world it is, so the record shows that the claim was read at a world the account did not state. *Why:* theory
4.4a: "a found world is a new job", and adding it "makes a new claim at a new index"; the account's statement is
unchanged.

**A runner cell** is a `runner_cell` event as M3 (part A, part B) and M4 file them: the account, the claim, the
world, the verdict and counts as the runner gives them, the runner and its runner part, reading the world statement,
the account's statement or source, the runner input and (Gl, Gh) the tolerance input, and, for a world of a set, every
`set_searched` input that lists the world. Cells are filed once per (account, claim, world) and read by every search that needs them (O's cells
on the 251 worlds of `S_GO` are among those of `S_OOb`).

Cells filed: G 3 × (8 + 251) = 777; O and Ob 8 + 260 = 268 each; Gl and Gh 8 + 243 + 10 = 261 each. Total
**1835**. F1's cells are the tie's stated worlds; the grid's copies of W0 to W4 (`g236`, `g074`, `g242`, `g080`,
`g076`) are filed apart and the test checks that they give F1's verdicts.

## 5. The checker side

**Decision 12 (the route and the target of a world).** G and O_anch are checked as Gu and O_anch of
`accounts_m2.l2`, through M3's L2 route (`compile_m2.compile_spec` as `m3_driver._m2_spec` calls it), with the inputs
M3 files for that route (target update, prefixes `G_` and `O_`, runs, bound setting, scope exclusion template, query,
contract provenance). Each world X of `S_ck` is **one job of its own one-edit target**: M1 (b)'s components at W0's
values (`Init`, `KsAA`, `KsAa`, `Ksaa`, `Kt`, `Gen`), one joint `rel_replace` edit `eX`, the question `q_X` with
contract `[id, eX]` and no scope exclusions (there is no other edit). Its job family input lists W0 as base and X
alone; one `one_target` job set per world and configuration. **(The specification's own.)** *Why one edit:* the
search reads one world at a time, and a target holding all 258 edits would give each question 257 exclusions,
which NonVacuous reads (M2 spec, S3), for no use. *What it costs:* the cells of different worlds are on different
targets, so no \(\operatorname{Pres}\) and no M5 table is computed over `S_ck` (M2 spec S3 refuses a set that mixes
target digests); M6b computes none. The verdict on M1 (b)'s seven-edit target and on the one-edit target may differ
in principle; section 9.2's controls compare them on W1 to W5, Wc and Wt.

**Decision 13 (configurations).** Two, as M6 uses: `strengthened_v1/pos`, and `strengthened_v2_assigned/pos` with
M1's declared assignment and the script-stated judgment `no_component_restates` from M1's `inputs.json` (whose
`statement` field the compile needs). Left out: `strengthened_v2_unassigned`, where every cell on file is refused
at NC-1 before any pair is read (M5 spec 8.1: every cell refuted), so G and O_anch "tie" on every job through a
clause no world reaches, which is the encoding and not the accounts (theory 4.4a, "What would show it wrong"); and
`nopos`, which changes no verdict or witness on file (evidence 6b). *Why:* M6b: "by the checker in both modes"; the
two configurations are the two modes in which the tie of M6b's text holds.

**A checker cell** is filed as M3 files one: a `compile` event (the spec as passed to the loader, the compiler, the
loader record, the content digests) reading the job set, the account statement and the inputs; a `check` event
reading the compile and the family of variants `{Gu, O_anch}` (an input filed once, before any check); its result
(status, every conjunct status, `nc_failed_clause`, the counterexample's kind, pair, direction and both witness
sides, the `details_json` digest), its re-run where it timed out, the call, the checker's provenance (commit of the
last change to `src/fable_harness` with a clean tree, versions), the judgment where the mode needs one, and the
context. No at-state call is made (M1 spec decision 12): the world-state readings are not part of M6b (section 13).
Cells: 258 worlds × 2 accounts × 2 configurations = **1032**, plus the controls W5, Wc and Wt (M1 (b)'s jobs not in
`S_ck`): 3 × 2 × 2 = **12**. M1 (b)'s jobs W1 to W4 are `g074`, `g242`, `g080`, `g076` of `S_ck`.

## 6. The search

### 6.1 The code

`src/fable_constructor/search.py`:

```python
class Differ:
    """Per world key, whether the two verdicts differ. Holds a dict from str to bool and nothing else."""
    __slots__ = ("_bits",)
    def __init__(self, bits: dict) -> None: ...      # refuses (TypeError) a key that is not a str or a value that is not a bool
    def __call__(self, key: str) -> bool: ...         # refuses (KeyError) a key it does not hold

def sweep(keys: list, differ: Differ) -> dict:
    """Visit every key once, in the order given; return
    {"swept": True, "order": keys, "handed": [[key, bit], ...], "found": [keys whose bit is True],
     "first": the first found key or None}."""
```

It imports `from __future__ import annotations` and, at most, names from `typing`; nothing else (N1, section 6.5).
`Differ` refuses a value whose type is not exactly `bool` (so `1` and `0` are refused).

### 6.2 Order, and where the verdicts are computed

The driver, in this order: files every source, statement, input and cell (sections 2, 4, 5); derives each pair's
tie on its stated worlds (`separation.tie`, decision 8) and refuses to search a pair that is not tied, but for Gl
and Gh, which M6b asks for as a control and which are searched with their tie, `not compared`, in the search
event (section 9.4); then, for
each search, builds the bits with `separation.bits(cells, pair, worlds, side, reading)` from the plain tables M5's
functions return (`retention.runner_cells_of`, `retention.checker_cells_of_checks`), wraps them in `Differ`, and calls
`sweep(order, differ)` with the set's world ids in the set's order. The verdicts are computed by the runners and the
checker and stored in the record before the first search event; the search is never given the record, a cell, a
table, an account, a world's content or a verdict.

### 6.3 What the search is handed

Exactly two arguments: a list of world ids (strings), the set's order; and a `Differ` holding, for each of those
ids, one `bool`. A world id names a world; it does not say which account holds there. [Marr:A]

### 6.4 The searches

| Search | Pair | Side | Claims, reading, configuration | Set |
|---|---|---|---|---|
| R1 | G, O | runner | `follows` claims alone | `S_GO` |
| R2 | G, O | runner | every claim, (ii) | `S_GO` |
| — | G, O | runner | every claim, (i): not tied, not searched (9.1) | — |
| C1 | Gu, O_anch | checker | `strengthened_v1/pos` | `S_ck` |
| C2 | Gu, O_anch | checker | `strengthened_v2_assigned/pos` | `S_ck` |
| R3 | O, Ob | runner | one claim each; (i) and (ii) equal | `S_OOb` |
| R4 | Gl, Gh | runner | one claim each; (i) and (ii) equal | `S_gl1` |
| R5 | Gl, Gh | runner | the same | `S_gl2` |

### 6.5 The test that the search reads nothing else

| Check | What it checks |
|---|---|
| N1 (static) | `search.py`'s syntax tree imports only `__future__` and `typing`, and names none of `open`, `eval`, `exec`, `compile`, `__import__`, `globals`, `locals`, `vars`, `getattr`, `setattr`, `delattr`, `input`, `breakpoint`, `importlib`, `sys`, `os`, `builtins`, `subprocess`, `socket`, `pathlib`, `io`, `json`, `pickle`, `inspect`, `gc`, `record`, `retention`, `derive`, `separation`, `fable_harness`; no attribute name it reads begins with `__` other than `__init__`, `__call__`, `__slots__` |
| N2 (at run time) | in a subprocess started with `-I`, `search.py` loaded by path, an audit hook installed after loading, R1's `sweep` on its real ids and bits (passed in as JSON on standard input, read before the hook) raises no `open`, `import`, `os.*`, `subprocess.*`, `socket.*`, `urllib.*`, `ctypes.*`, `sqlite3.*` or `marshal.*` event, and gives R1's result |
| N3 (what it is handed) | in the driver, the two arguments of every `sweep` call are a list of `str` equal to the set's ids in order and a `Differ` whose bits are a `dict` of exactly those ids to values of type `bool`; `Differ` refuses an `int`, a `str`, a dict value and a key not held; an instrumented `Differ` subclass records that `sweep` called it once per id, in the given order, and with nothing else |
| N4 (blind to which account holds) | for each runner search, the cells with every `holds` turned to `fails` and every `fails` to `holds` (both accounts), and with the two accounts' names swapped, give the same bits and the same `sweep` result; for each checker search, the same with `certified` and `refuted` exchanged |
| N5 (the record) | every `search` event is filed by a writer with `as` `search`; reads the events that file the two accounts (for G and O, the one L1 source event), one `set_searched` input, and the cells the bits were derived from, and nothing else; its `handed` list equals the bits `separation.bits` recomputes from those cells; its seq is above every cell it reads |
| N6 (negative control) | N1's checker flags a code string that imports `json` and calls `open`, and one that reads `x.__globals__`; N2's hook flags a function that opens a file |

*What the test does not show:* that a search fed the same bits by another route could not be steered by its caller.
The caller (the driver) holds the record and chooses the set and the order; the test fixes both against the
filed set (N3) and shows that the search itself can reach nothing else. N4 shows that its output cannot depend on
which account holds, given the bits.

## 7. How a found world is filed, and what a reader can take from it

**Decision 14 (the search event).** After the sweep, the driver files one `search` event per search:

- writer `{name: "fable_constructor.search.sweep (<search id>)", as: "search"}`, boundary `inside_beta` (a machine's,
  M2 spec decision 13);
- payload `{search, pair: [{name, event}, {name, event}], tie: tied | not compared, tie_worlds, side, claims,
  reading, configuration, set: <set input digest>, swept: true, order: [...], handed: [[id, bit], ...], found: [{world: id, content_digest, admission:
  null}], code: {file: "src/fable_constructor/search.py", sha256}}`;
- reads: the events that file the two accounts (statements; for G and O the one L1 source, for Ob the L1b source),
  the `set_searched` input, and the cells the bits were derived from.

**Decision 15 (the found worlds).** Then, for each found world, in the order found, one `statement` event: the same
world block text and parsed content as the set's filing of it (so the same content digest), writer `{name:
"fable_constructor.search.sweep (<search id>)", as: "search"}`, boundary `inside_beta`, payload as a statement plus
`found_by: <the search event's digest>`, reading the search event and the set's statement of the world. It is a
duplicate filing of the set's statement (M2 spec decision 15), not a new world. No `admission` event is filed in
M6b's record: every found world is unadmitted (`derive.world_status`: `admitted: false`) and a conjecture
(`conjecture: true`, by the set's model filing and by the search's). *Why:* M2 spec decision 12a and M6b: "Found
worlds are recorded with the search as writer, the two accounts, the set and admission `null`".

**What a later reader of the record can take from a found world:** that, by the named runner or the checker at the
named commit, mode and transport, on this world and under the named reading of item 11, the two accounts' verdicts
differ; that the world was in a set filed before the search, which was swept; that the search was handed only
whether the verdicts differed; who wrote the set (a model) and that nobody admitted the world. **What it cannot
take:** that the world is evidence (it is a conjecture, unadmitted); which account the world favours (the cells are
in the record, but the search did not read them and nothing in the found world's filing says it); that the
difference is at the world's state rather than through the encoding (for checker cells no at-state call is made;
the cell's counterexample names the pair it was decided at, section 8.4); that a world outside the set separates or
fails to; that the separating line kind was produced by the constructor (the kinds were written by the answer
holder, C018); that "none found" holds beyond the set (C013).

## 8. The report

### 8.1 Form

`m6b_driver.report(rec)` returns a JSON object derived from the record and filed in it nowhere:

```
{"record": {"head": {seq, digest}},
 "pairs": {<pair>: {"side", "stated_worlds", "states" | "verdicts": {<account>: {<world>: ...}},
                    "tie": "tied" | "separated" | "not compared", "tie_worlds", "separating", "not_compared"}},
 "searches": {<search id>: {
    "pair", "side", "claims", "reading", "configuration",
    "base", "transport", "background": {"kinds" | "components"}, "language",
    "set": {"input", "name", "size", "swept": true, "parts"},
    "found": [...], "first",
    "found_within": [...], "found_adding": {<world>: [kinds added]},
    "outcome": "separated_within" | "separated_by_adding_kind" | "none_found_in_set",
    "outside_language": {<world>: [kinds]} ,
    "no_verdict_worlds": [...], "pair_of_refutation": {<world>: {<account>: "id" | "e<world>" | null}}}},
 "not_searched": [{"pair", "claims", "reading", "why"}]}
```

### 8.2 Line kinds, background, and the rule between (1) and (2)

**Decision 16 (the kind of a line).** A world statement's lines have kinds read from its parsed content, by
`kinds_m6b.py`: `heredity`; `locus#1` and, in a two-locus world, `locus#2`; `per-organism`; for each `survive` line,
`survive hom@k` or `survive het@k` (homozygote or heterozygote, at locus k); `pass het@1`; `start allele` (one-locus)
or `start haplotype` (two-locus); `survive-across-loci`; `recombine`; `run`; and, in a blending world, `trait`,
`survive trait`, `start dist`. Kinds name what a line is about, not its values or allele names (so `survive DD` and
`survive AA` are one kind; `pass Dd D 11/20` and `pass Dd D 9/10` are one kind). The kinds of **L2** are those of a
one-locus or blending world; **L3** adds `locus#2`, `survive hom@2`, `survive het@2`, `survive-across-loci`,
`recombine`, `start haplotype`. *Why:* theory 4.4a's (2) is "a line of a kind the language has that the background
stated for the target lacks"; a kind keyed by allele names would count every renaming as a new kind.

**Decision 17 (the background of a tie).** On the runner, the union of the kinds of the pair's tie worlds; for Gl
and Gh, which have no tie world on one-locus worlds, the union of the kinds of W0 to W5 (the one-locus worlds M6b's
"one-locus lines" refer to). On the checker, the components of the tie worlds' target, which are the components of
every target in `S_ck`: `Init`, `KsAA`, `KsAa`, `Ksaa`, `Kt`, `Gen`. *Why:* theory 4.4a: "for a runner world its
lines, for a checker target its declared components".

**Decision 18 (the outcome).** For a search with found worlds F:

- a found world is **within** the tie worlds' lines when every kind of its lines is in the background (on the
  checker: when its compile uses no component outside the background, which holds for every world of `S_ck`);
  otherwise it **adds** the kinds outside the background;
- **(1) `separated_within`**: some found world is within: "the tie set missed a world";
- **(2) `separated_by_adding_kind`**: F is not empty and every found world adds a kind; the report lists, per world,
  the kinds added, and, apart, any added kind outside the language the tie's worlds are written in (L2 for every
  tie of the first case): such a world is listed under `outside_language`, which is where theory 4.4a's (3) is read
  (decision 19);
- **`none_found_in_set`**: F is empty; the report says only that none was found in the set, swept, "leaving (1)
  beyond it, (3) and (4) open" (M6b).

The outcome is computed from the found worlds' kinds and the background alone; it reads no verdict beyond the bits.
[Marr:A]

**Decision 19 (Gl and Gh, and reason (3)).** R5's found worlds add `locus#2`, `survive hom@2`, `survive het@2`,
`survive-across-loci`, `recombine` and `start haplotype` to the one-locus background. Relative to L3, in which X9 is
written, that is (2). Relative to L2, the language of the one-locus lines, those kinds are outside the language, and
the report lists them under `outside_language`: a richer language that separates the pair is how theory 4.4a reads
(3) ("a richer language that separates them shows (3)"). Both are reported; neither is asserted as the reason the
pair was tied on one-locus worlds. *Why:* M6b calls Gl and Gh "the pair the theory reads as (3)" and also says
they "show a tie broken by adding lines"; which one holds depends on which language the tie is judged in, and the
proposal leaves that open.

### 8.3 Readings, base, transport, background

| Search | Readings | Base | Transport | Background |
|---|---|---|---|---|
| R1, R2 | item 11: (ii) for R2, none needed for R1 (one claim each); runner G and O by M1's copy of X008's library | none: each world is run from its own start lines | none: runner claims | kinds of W0, W1, W5 |
| C1, C2 | the mode, with or without M1's assignment and script-stated judgment; bound setting `pos` | W0 at the identity pair; each world one edit of M1 (b)'s components | Gu: `transport: glossary`; O_anch: `transport: anchors update -> update pass(Dd,D); parameters -> same` | components `Init`, `KsAA`, `KsAa`, `Ksaa`, `Kt`, `Gen` |
| R3 | item 11 (i) and (ii), equal | none | none | kinds of W0 to W6 |
| R4, R5 | item 11 (i) and (ii), equal; tolerance 1e-9 | none | none | kinds of W0 to W5 |

### 8.4 What else the report carries

For checker searches, per found world, the pair at which each refuted cell was decided (`id` or the world's edit;
`null` for a counterexample with no pair), so that a reader can see whether a separation is at the world's own edit;
no at-state reading is made. For every search, the worlds where the bit was `False` because an account had no
verdict (`no_verdict_worlds`), from the cells, not from the search. The report computes no relation and no
\(\operatorname{Pres}\).

## 9. Expected results ("Done when")

Sources: **[on file]** a figure in a named file; **[hand]** computed by hand in this section; **[scratch]** computed
by a scratch script after the set was fixed (section 0) and asserted; **[reported]** reported by the build, not
asserted. "H", "F", "N" are holds, fails, not comparable.

### 9.1 G and O, runner (R1, R2)

**The tie on F1** [on file: `expected_m5.json` and M5 spec 8.2, from `expected_m1.json`]:

| Claims, reading | G | O | Tie |
|---|---|---|---|
| `follows` alone | H in W0 to W6; N at B1 (`follows change copies` does not apply in a blending world) | H W0, W1, W5, B1; F W2, W3, W4, W6 | tied; tie worlds W0, W1, W5; B1 not compared |
| every claim, (ii) | H in all eight | as above | tied; tie worlds W0, W1, W5, B1 |
| every claim, (i) | N in all eight | as above | not compared: **not searched** |

**The search over `S_GO` (251 worlds)**, the same for R1 and R2 [scratch]: G holds in every world of the set, its
three claims giving `holds`, `not applicable`, `read` in each (so its state is H under (ii) and for `follows` alone);
O holds in 162 and fails in 89. Found: **89** worlds, every one with a `pass Dd D` line:

`g004 g005 g006 g007 g008 g009 g016 g017 g018 g027 g031 g032 g033 g034 g035 g036 g040 g041 g043 g044 g045 g052
g053 g054 g058 g059 g060 g061 g062 g063 g067 g068 g069 g070 g071 g072 g076 g077 g079 g080 g081 g096 g097 g098
g099 g108 g121 g122 g123 g124 g125 g126 g133 g134 g135 g139 g140 g141 g142 g143 g144 g148 g149 g150 g151 g152
g153 g157 g158 g160 g161 g162 g178 g179 g186 g188 g189 g213 g214 g215 g216 g238 g239 g240 g241 g242 g243
W5_pass_11_20 W5_pass_9_10`

First found: `g004` (DD 1/2, Dd 1/2, dd 1/2, `pass Dd D 11/20`, start 1/20). W2, W3, W4's copies (`g242`, `g080`,
`g076`) are among them.

Outcome: **(2) `separated_by_adding_kind`**, each found world adding `pass het@1` to the background (W0, W1, W5
have no `pass` line); `outside_language` empty. *Why no world without `pass` can separate* [hand]: without a
`pass` line every heterozygote passes each allele with share 1/2, so X008's `step_copying` gives
`organism_next = next` exactly, and O's sign equals the sign of the change at every generation; G's `follows`
claim compares the sign of `next/p − 1` with that of `next − p`, equal whenever p > 0, and both 0 at p = 0. So the
89 are among the 164 worlds of `S_GO` with a `pass` line; in the other 75, drive and survival move D the same way at
every generation and O holds [scratch].

*What either outcome would mean.* (2), as expected: the tie on W0, W1, W5 is broken only by a `pass` line, a kind
the tie worlds lack, which is theory 4.4a's reading of the runner; the kind was written by the answer holder
(C018; C024 point 3), and G holds in every world by how a copying world is run (C005), so the result tests the
search, record and report only. (1) would mean a world without `pass` separates them, which the hand argument
above excludes: it would show a fault in a runner or in the bit. None found would contradict W2, W3, W4 on file.

### 9.2 G and O_anch, checker (C1, C2)

**The tie on M1 (b)'s jobs, in the one-edit form** [on file: `expected_m1.json`, `b.with_assignment_or_v1`, and M5
spec 8.1, on M1 (b)'s seven-edit target; asserted here on the one-edit form]: in both configurations Gu certified
in W1 to W5, Wc and Wt; O_anch certified in W1, W5, Wc, refuted in W2, W3, W4, Wt at its own edit. Tied; tie worlds
W1, W5, Wc; separating W2, W3, W4, Wt.

**The search over `S_ck` (258 worlds)** [scratch], the same in both configurations:

| Verdicts (Gu, O_anch) | Worlds | Bit |
|---|---|---|
| certified, refuted | **165**: the 166 worlds of `S_ck` with a `pass Dd D` line except `g188` | `True` |
| certified, certified | **90**: every world of `S_ck` with no `pass` line except `g002` and `g119` | `False` |
| refuted, refuted | **3**: `g002` (every survival 1/2), `g119` (every survival 7/10), `g188` (DD 1, Dd 1/2, dd 1, `pass Dd D 9/10`, start 1/10) | `False` |

The 166 worlds with a `pass` line are the 162 grid worlds `gN` with ((N − 1) div 3) mod 3 ≠ 0 (pass position 1 or
2), `W5_pass_11_20`, `W5_pass_9_10`, `Wc_pass_11_20` and `Wc_pass_9_10`; the 165 found are written out in
`expected_m6b.json`. First found: `g004`. In the three worlds refuted for both, Gu is refuted at `NonCircular`
(`nc_failed_clause` NC-2b: "no contrast pair in C changes the answer"), with no pair: in `g002` and `g119` the edit
scales every survival alike, and in `g188` the reduced heterozygote survival and the drive cancel at W0's frequency
1/10 (next share (1/100 + 18/100 · 1/2 · 9/10) / (91/100) = 1/10), so the world's edit does not change the next share
from the base's. O_anch is refuted at NC-2b in `g002` and `g119`, and at `F1`, forward, at the edit `eg188`, in
`g188` [scratch, v1]. The pair at which each other O_anch refutation was decided is [reported].

Outcome: **(1) `separated_within`**: every world of `S_ck` compiles to the background's components, so every found
world is within; the target holds the passing share as `Kt` for every world, which is why M6b expects (1) on the
checker. `no_verdict_worlds` empty (no cell unsettled, timed out or in error in the scratch run).

`g188` is a world with a `pass` line that the search does not find: both accounts are refuted, Gu through
non-circularity, because the edit leaves the answer where the base had it. The bit is `False` there ("the same
verdict"), and it is so through the encoding, not through what either account says (theory 4.4a, "What would show
it wrong", read for a world not found rather than a world found).

*What either outcome would mean.* (1), as expected: the jobs W1, W5, Wc missed worlds the target could already
state, which is theory 4.4a's reading of the checker ("a tie there is (1), not (2)"); Wt already showed it. On this
anchor map O_anch's verdict turns on the passing share alone (evidence 6a), so the found worlds are the worlds
whose passing share is not 1/2, but for `g188`: the result restates the anchor map. None found would contradict Wt and W2 to W4
on file. A world with a pass line where O_anch is certified, or one without where it is refuted, would show the
verdict turning on something other than the passing share, and would be reported, not fixed.

### 9.3 O and Ob, runner (R3)

**The tie on F1** [on file: M5 spec 8.2]: O H in W0, W1, W5, B1, F in W2, W3, W4, W6; Ob H in W0, W1, W5, F in W2,
W3, W4, W6, N at B1. Tied; tie worlds W0 to W6; B1 not compared.

**The search over `S_OOb` (260 worlds)** [hand, and scratch]: O and Ob give the same verdict in every world. Found:
**none**. Outcome: **`none_found_in_set`**. *Why* [hand]: Ob's quantity is `sum(freq·survive·count/2) / (p ·
sum(freq·survive))`, so `carriers(R) − 1` has the sign of `organism_next(R) − p(R)`, which is O's sign; both are
checked on the same `step_copying` trajectory in exact fractions; O also checks an absent allele, where both signs
are 0, and Ob skips it. So the two checks fail at the same generations in every copying world, three alleles
included.

*What either outcome would mean.* None found, as expected: the report says only that none was found in the swept
set; it cannot show that O and Ob are one account (reason (4); theory 4.4a: "nothing finite shows (4)"). A found
world would separate two transcriptions of one quantity (L1's menu `carriers` and L1b's definition) through how
their checks are run, not through what they say, which is the encoding failure of theory 4.4a's "What would show it
wrong", and would be reported as such.

### 9.4 Gl and Gh, runner (R4, R5)

**On F1** [hand, and on file: M4's Gc on F1, `expected_m4.json`, `one_locus`]: Gl H in W0 to W6 and N at B1; Gh N
in all eight (`runner_m4.applies`: a stretch over A-B needs a locus B). **Not compared** on F1: no one-locus world
gives Gh a verdict. Decision 8 would not search such a pair; M6b asks for it as a control, so R4 and R5 are run and
reported with `tie: "not compared"` on F1.

**R4, over `S_gl1` (the grid, 243 worlds)** [hand, and scratch]: Gl holds in all 243 (its quantity at the locus
grain reads the world's `pass` line, so it is the runner's step; largest error 0 in the scratch run), Gh not
applicable in all 243. Found: **none**. Outcome: **`none_found_in_set`**, with `no_verdict_worlds` all 243.

**R5, over `S_gl2` (X9, 10 worlds)** [on file: `expected_m4.json`, `part_a`]:

| World | E0 | L0 | L001 | L01 | L05 | H0 | H001 | H01 | H05 | N |
|---|---|---|---|---|---|---|---|---|---|---|
| Gl | H | F | F | F | F | F | F | F | F | H |
| Gh | H | H | F | F | F | H | F | F | F | F |

Found: **L0, H0, N** (first: L0). Outcome: **(2) `separated_by_adding_kind`** relative to L3; each found world adds
`locus#2`, `survive hom@2`, `survive het@2`, `survive-across-loci`, `recombine`, `start haplotype`, all outside L2,
so `outside_language` lists them for each (decision 19).

*What either outcome would mean.* As expected: the one-locus lines cannot bring Gh to a verdict, so no one-locus
world separates the pair, and M4's two-locus lines do; this is "a tie broken by adding lines, not the search adding
them" (M6b). It does not show that the pair is tied for want of expression rather than for want of a world: on the
one-locus grid the pair is not compared at all, and that is what M6b's "none found at one-locus lines" comes to here
(section 12). A one-locus found world would show a runner fault (`applies`); an X9 result other than M4's on file
would show a fault in M4's runner or in its file.

### 9.5 The record and the search's tests

| What | Expected | Source |
|---|---|---|
| statements of the set | 268 worlds filed by the model writer of 2.3, one refusal (`W6_start_1_2`, `value_out_of_range`), P6b | [hand] |
| runner cells | 1835 (section 4) | [hand] |
| checker cells | 1044 (1032 + 12), with 2088 `compile` and `check` events | [hand] |
| search events | 7 (R1 to R5, C1, C2), each writer `as` `search`, each reading one `set_searched` input | [hand] |
| found-world statements | 89 + 89 + 165 + 165 + 0 + 0 + 3 = **511**, each a duplicate filing of a set statement, writer `as` `search`, reading its search event | [scratch] for the counts |
| admission events | 0; every world in the record unadmitted and a conjecture | [hand] |
| not searched | G and O, every claim, (i): not compared on F1 | [on file] |
| N1 to N6 | pass | [hand] |
| runner replay | every runner cell recomputed from the record equals its filing, field for field (M4's replay) | [hand] |
| the grid's copies of F1 worlds | `g236`, `g074`, `g242`, `g080`, `g076` give W0 to W4's runner verdicts for G, O, Ob, Gl, Gh | [hand] |

### 9.6 Cost, and what the scratch runs were

The scratch runs (section 0, step 3) were: X008's `lang1.py` and `lang1b.py` (as brought in; M1's copy differs only
in `compile_down`) on `S_GO` and on the W6 changes; `runner_m4.run_cell` on the grid and X9 with M4's tolerance;
and `compile_m2.compile_spec` with `fable_constructor.cells._run_spec` (a call record with no indices passed, the
checker's default caps) on the 258 worlds of `S_ck` and the controls W1, W5, Wc, Wt, both configurations: 1048
checker calls in 528 seconds on this machine, about half a second a call, none timed out. The runner part took
seconds. So `test_m6b.py` is expected to take about ten minutes, nearly all of it the checker. The build's driver
passes the loader's indices as M3 does; the scratch run did not. Section 9.2's checker rows are asserted; if passing
the indices changes a cell, the run shows it, and the expectation is changed in a later commit naming the run (the
milestones' rule).

The controls in the one-edit form, from the same scratch run, in both configurations: W1 (`g074`), W5 and Wc, Gu and
O_anch certified; Wt, Gu certified and O_anch refuted; W2 to W4 (`g242`, `g080`, `g076`) among the 165 found. These
are M1 (b)'s verdicts on its seven-edit target [on file], so the tie of section 9.2 holds in the one-edit form.

## 10. Points M6b's text leaves open, decided

| # | Point | Decision | Why |
|---|---|---|---|
| 3 | What "changed in one line" covers | the grid's lines, to the grid's values, pass added, changed or removed (2.2) | M6b's sets are the only values it states |
| 4 | Which tie worlds are changed | M6b's lists; B1's changes left out (M6b); W6's changed for O and Ob on its lines with stated value sets | W6 is a tie world of O and Ob |
| 5 | Swept or sampled | every set swept; no sampler built | small sets; a sweep settles (1) for its set |
| 7 | What "the same" means when a verdict is missing | the bit is `True` only where both have a verdict and they differ (3.3) | "the two verdicts" presupposes two; M6b's Gl and Gh expectation |
| 8 | What a tie is | tied, separated or not compared, on stated worlds (3.4) | M6b's "no tie" under (i) |
| 9 | Which runners | the runner M5 read each account from (4) | M6b names M1's library for G and O |
| 11 | A claim at a world outside its family | evaluated, with the cell reading the set (4) | theory 4.4a, a new claim at a new index |
| 12 | The checker's target for a searched world | one edit per world (5) | NonVacuous reads exclusions; no relation is computed |
| 13 | Which checker configurations | v1/pos and v2 assigned/pos (5) | the two modes in which M6b's tie holds |
| 16 | What a line's kind is | by what it is about, not by values or names (8.2) | renaming is not a new kind |
| 17 | The background | tie worlds' kinds (runner); target components (checker) (8.2) | theory 4.4a |
| 18 | The rule between (1) and (2) | some found world within → (1); else all add → (2) (8.2) | M6b's "separated only by adding" |
| 19 | (3) for Gl and Gh | reported relative to L2 beside (2) relative to L3 (8.2) | the language a tie is judged in is not fixed |
| 20 | Whether the found world is filed as a new statement | a duplicate filing by the search, of the set's statement (7) | the set's world is already filed; the search's writing is the event that marks it found |
| 21 | Whether found worlds are run again | no; the cells that gave the bit are the found world's cells | a second run is replay's (9.5) |

## 11. Choices that are the owner's (theory section 9)

| Item | The choice this specification is written under |
|---|---|
| 2 (admission) | nothing is admitted; every set world and every found world is a conjecture, unadmitted **(the specification's own)** |
| 5 (transport-only variants) | not reached: M6b compares two accounts, never a family |
| 6 (Pres) | not computed |
| 7 (the checker's mode) | both v1 and v2 with assignment; v2 without assignment left out (decision 13) **(the specification's own)** |
| 8 (blind; the search on unadmitted worlds under the owner's condition) | the search reads the bit only; whether that falls under the condition is not decided here; the search steers nothing |
| 11 (a claim that does not apply) | R2 under (ii); under (i) G and O are not compared and not searched; the other pairs agree under both |
| 12 (tolerance) | M4's 1e-9 for Gl and Gh |
| S-1 (worlds that differ in components) | not reached: every checker world is a parameter edit of M1 (b)'s components; R5's two-locus worlds are runner worlds only |

## 12. What M6b's text cannot have built as written, and what is done instead

1. **"Under (i) there is no tie" and "Gl and Gh, expected none found at one-locus lines" pull two ways.** If a world
   where one account has no verdict counts as "different", G and O have no tie under (i), as M6b says, but Gl and Gh
   are "different" in every one-locus world, against M6b's expectation; if it counts as "same", Gl and Gh find none,
   as M6b says, but G and O under (i) would be "tied" on worlds where G has no verdict at all. Decisions 7 and 8
   satisfy both: the bit is `True` only where two verdicts differ, and a pair compared nowhere is "not compared",
   not tied. So Gl and Gh are, by decision 8, not tied on F1, and are run as a control because M6b asks.
2. **"None found at one-locus lines" for Gl and Gh** holds because Gh has no verdict on any one-locus world, not
   because the two accounts agree there. The report says so (`no_verdict_worlds`).
3. **"G and O tied ... on the checker W2 to W4"**: the checker pair is Gu and O_anch (M6b's "\(O_{\text{anch}}\)
   ties with G"), through M3's L2 route, which is the route that files world statements; M1 (b)'s own G has the
   same spec but for its candidate id (M2 spec 2.9).
4. **"By the checker in both modes"** is two configurations, not the three runs of M1 (decision 13).
5. **"Edits of M1(b)'s target"**: each searched world is the one edit of a target with M1 (b)'s components; it is
   not added to M1 (b)'s seven-edit target (decision 12).
6. **"Leaving (1) beyond it, (3) and (4) open"**: reported as text in the outcome `none_found_in_set`; nothing is
   computed for (3) or (4) except decision 19's `outside_language`.
7. **"A test checks that it reads nothing else"**: N1 to N6 check the search code and its arguments; the driver that
   computes the bits is not blind and is not claimed to be (6.5).

## 13. What this specification does not settle, and what cuts against it

- Everything was written by an answer holder: the grid's value sets (M6b's), the reading of "changed in one line",
  the accounts, the runners, the target and every expectation. The set was fixed before the scratch runs, but its
  writer knew the figures on file for F1 and X9, and knew that a `pass` line is what separates G and O on F1.
- The expected values were computed in scratch by the writer before they were filed; the test compares the build
  with a computation by the same hand (as M6's were), not with a prediction made without results.
- R1 and R2 test search, record and report only: G holds in every copying world by how the world is run (C005), so
  reading only "same or different" cannot be told apart from aiming at O's failure (M6b). Gl and Gh separate both
  ways on X9 (Gl fails where Gh holds at L0 and H0; Gh fails where Gl holds at N), so there the bit is not a proxy
  for one account's failure; on the one-locus grid they are not compared.
- C1 and C2 restate the anchor map: O_anch's verdict turns on the passing share alone (evidence 6a). The search
  finds the worlds with a passing share other than 1/2, which is the line M6b says the answer holder wrote (C018),
  except `g188`, which it misses because Gu is refuted there through non-circularity (9.2).
- No at-state call is made, so whether a checker separation is at the world's state or only through the encoding
  is shown only by the pair the refutation was decided at (8.4), which is not the world-state reading of M1.
- The one-edit targets differ from M1 (b)'s seven-edit target; the controls check seven jobs, not the rule.
- The kinds of decision 16 are this specification's; a coarser or finer kind would move worlds between (1) and (2).
  With these kinds the first case's outcomes are those M6b expects; the kinds were chosen knowing that.
- "None found" is relative to a set an answer holder wrote (C013); every result holds under one reading of item 11
  and one transport; no found world is shown admissible (M6b, "What the test does not show").

## 14. The reading's findings and their answers

*(Stage 2.)*

## 15. As built

*(Stage 2.)*
