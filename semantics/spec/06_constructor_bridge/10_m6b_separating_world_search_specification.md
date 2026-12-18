---
title: "Constructor bridge 10: specification of milestone M6b, a search for a world that separates two accounts"
created: 2026-12-17
status: draft
method: "LLM-assisted. Written by the agent that builds M6b, before any M6b code, from M6b's text in 02_milestones.md (its rules, the table of files to bring in, the first case and M6b itself), sections 4.3, 4.4, 4.4a and 9 of 01_bridge_theory.md, the parts of 03_evidence_from_build_sessions.md M6b cites (X001, X003, X008, X009, X011, X013, C005, C013, C018, C023, C024, sections 6b to 6d), the M1, M2, M4, M5 and M6 specifications, the M3 as-built file, src/fable_constructor/ and the fixtures m1 to m6. The set searched was fixed (section 2) before any result over it was computed; the expected values of section 9 were then computed by hand where the section says so and otherwise by scratch scripts of the same agent, which are not kept; section 0 lists what was seen when. Stage 2: a second agent read the specification and recomputed every set and sweep; its findings, and the rulings on them, were answered by revising the passages they name (section 14 lists each answer) before any M6b code was written; the expectations were then filed. Fix round 1: a second agent re-ran and read the build; its findings, and the rulings on them, were answered by changing the record's rule, the driver, the test and this file (section 16 lists each answer; section 17 says what was built and run), with the round's expectations committed before the round's code. Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests or the other files of the proposal."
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
  - tests/fable_constructor/fixtures/m6/m6_driver.py
layer: semantics (specification for a proposal; see ADR-0005)
---

# Constructor bridge 10: specification of M6b

M6b builds a search over a set of worlds filed first, for a world on which two accounts that tie on a stated list
of worlds get different verdicts. The search is handed, per position in the set, only whether the two verdicts
differ; the worlds it finds are filed as conjectures written by the search, unadmitted; and the report says, for
each tie, whether it was separated within the tie worlds' lines, separated only by adding a line of a kind they
lack, or not separated in the set. "M6b" is the milestone's text in `02_milestones.md`; "theory" is
`01_bridge_theory.md`; "evidence" is `03_evidence_from_build_sessions.md`; "M1 spec", "M2 spec", "M4 spec", "M5
spec" and "M6 spec" are files 04, 05, 07, 08 and 09 of this folder, and "M3 as built" is file 06. Where M6b's text
and this specification differ, the specification governs and says why (section 12). [Marr:A]

**Every tie below was made by leaving out worlds the writer knew to separate the pair.** M6b gets the ties of G
and O so ("tied by leaving out the F1 worlds that separate them"), and on the checker this specification leaves out
Wt as well (section 3.4). The report says so in its first lines.

**A guard inside the same Python process is not a boundary against a search written to get round it** (fix round
1). Every filed sweep runs in a guarded process that ends at the first event it does not allow; what the tests show
is that the search as filed, named by its sha256, causes no refused event in any filed sweep, and that the routes
tried against the guard are stopped (6.5). **Every search's outcome was fixed before the run**; what was open was
the list of worlds where O fails (R1, R2) and the list of found worlds (C1, C2) (decision 18). The report says both
in its first lines.

Nothing M6b computes is evidence about the gene-level account, the organism-level account or any theory of
selection. Every world searched, every value set, every account and every expectation below was written by
holders of the gene-level answer (milestones, "The first case"); every world on file is a conjecture and
unadmitted (M2 spec, decisions 12 and 12a), and every world the search finds is filed as one. The owner's
statements recorded in the M2 specification's opening sections apply: the owner's "Which is false because the world in this situation is like a conjecture? If so, that's fine." (ledger, section 8),
which the orchestrating session reads as "a world a search or a model writes is itself a conjecture" *(corrected
2026-12-18, M9 fix round 1, ruling 16: that reading stood here in quotation marks as the owner's)*; nothing in the machine observes, and admission is a person's field ("If that functionality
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
   W6 changes were added to `S_OOb` before the scratch run over them. The prose of stage 1 was written after step
   3, and section 9's values come from it; no set, rule or reading was changed after a result over the set was seen.
5. Stage 2. A second agent read stage 1 and recomputed every set and every sweep in full, the checker set included
   (its scratch scripts and outputs are in the working folder of the bridge, not in the repository). It agreed with
   every count of stage 1 and found one expectation wrong: the non-circularity clause in the second configuration
   (section 14, A7). The rulings on its findings changed the form of the record and the report (the stated worlds
   as an input, the bits as an event, positions in place of world ids, the report's fields), dropped R5 as a
   search (X9 is Gl and Gh's own family) and added four controls on the checker; no set and no verdict changed.
   What git shows: `expected_m6b.json` was committed in `b957d97` (2026-12-17 13:47:42 +0000), the change to
   `record.py` in `ff1b978` (13:48:13) and the code in `c3e3e8d` (13:54:36), so the expectations were committed
   before the code was committed. The code was written before the expectations were committed; that none of it was
   run before `b957d97` is the builder's statement, which git cannot show (section 16, 2.2). The
   expectations that are new in stage 2 (the per-configuration clause, the six found worlds where O_anch is also
   refuted by a clause, the controls W1 to W4 in the one-edit form) were read from the reader's checker output,
   which the build's first run recomputes.
6. Fix round 1. A second agent re-ran the build at `03f277b` (32 passed in 634.86 s), recomputed the sets and the
   runner verdicts with its own code and a sample of the checker set, and read the build. Everything it recomputed
   agreed with `expected_m6b.json`. Its findings changed what the search may read and what the record refuses, not a
   set, a verdict or a found list. The round's expectations (`expected_m6b.json`, key `fix_round_1`) were committed in
   `695a0c1` after run 1 and the review and before the round's code; the event at which each guard control is
   stopped was read from a trial run of the controls against the new guarded process before that commit.

## 1. Where things are

**Decision 1.** Stage 2 builds:

| File | What |
|---|---|
| `src/fable_constructor/search.py` | the search (section 6): case-free, language-free, importing nothing but `__future__`; the `Differ` object it is handed and `sweep` |
| `src/fable_constructor/separation.py` | case-free: a verdict pair's bit (section 3), the tie of a pair on a list of worlds, the classes of a sweep's worlds, and the outcome rule (section 8). Imports `retention` only |
| `tests/fable_constructor/fixtures/m6b/make_set.py` | writes `set_m6b.l2` from section 2's definition; the test runs it again and compares bytes |
| `tests/fable_constructor/fixtures/m6b/set_m6b.l2` | every world of every set, as world blocks, and the problem block P6b naming the sets as families; generated and committed before any run |
| `tests/fable_constructor/fixtures/m6b/kinds_m6b.py` | the line kinds of a world statement (section 8.2), read from its parsed content |
| `tests/fable_constructor/fixtures/m6b/m6b_driver.py` | files the sources, statements, inputs and cells into one record; the runner functions of decision 9; derives and files the bits, calls the search, files the search events and the found worlds, replays the statements and runner cells, and builds the report from the record; the static check of section 6.5. Imports M1's, M2's, M3's, M4's and M6's fixture code read-only |
| `tests/fable_constructor/fixtures/m6b/guarded_sweep.py` | the guarded process every filed sweep runs in (6.2, 6.5; fix round 1, replacing `n2_sweep.py`) |
| `tests/fable_constructor/fixtures/m6b/guard_controls/` | the routes tried against the guard, each expected stopped (6.5; fix round 1) |
| `tests/fable_constructor/fixtures/m6b/expected_m6b.json` | every expectation of section 9 with its source, filed and committed before the first run |
| `tests/fable_constructor/test_m6b.py` | the test |

Nothing is brought in: the files M6b's rows of the bring-in table name (X008's `lang1.py`, `lang1b.py`,
`statements.l1`, `statements_b.l1`; X009's `run.py`, `run_b.py`) are already under
`tests/fable_constructor/fixtures/brought_in/x008/` and `.../x009/`, with their manifest entries. *Why:* the brief's
division of code (the package knows no language and no case, M3 B1); the search is in the package because it reads
nothing but positions and bits.

**Decision 2: a change to M3's record.** `record.py` gets, in its own commit before M6b's code:

- two input roles, `stated_worlds` (section 3.4) and `separation_bits` (section 6.2);
- the rule that an input of role `set_searched` or `stated_worlds` reads every statement its value names (as a
  `job_family` input already must), and that a `separation_bits` input reads exactly one `set_searched` input;
- one rule for the `search` kind, which M2 listed and M3 left unchecked: a `search` event is filed by a writer whose
  `as` is `search` (an entry in `WRITERS_OF_KIND`), reads exactly one `set_searched` input and exactly one
  `separation_bits` input, and reads nothing else but accounts (`record.is_account`: any account statement, any
  source and any variant input, whatever it holds; a source can hold worlds and a variant input a verdict table).

As first built (`ff1b978`) that was all, and the record accepted the ten events the review wrote (section 16, 1.2).
**Since fix round 1** (`8dde297`) the rule is:

- a `search` event is filed by a writer `as` `search`; reads exactly one `set_searched` input, exactly one
  `separation_bits` input, which reads that same set, and two accounts, each an account statement or an input of the
  new role `account_block`, and nothing else; its payload's `set`, `bits` and `pair` name what it reads; its
  `handed` list is the bits input's bits, position by position; every `found` entry is at a position of the set whose
  bit is `True`, names the set's statement at that position and has `admission: null`; and when it says it swept,
  its found positions are every position whose bit is `True`, in order;
- a `separation_bits` input is filed by a script; reads exactly one `set_searched` input and, besides it, only
  cells (runner cells or checks), each on one world of that set (a runner cell's world statement; a check's job
  family's worlds), with a cell on every world of the set; holds one `bool` per world of the set; and, if its value
  names a set, names that one;
- a statement written `as` `search` reads exactly one search event and the set's statement of a world that search
  found, names that search as `found_by` and has that statement's content digest;
- a `set_searched` or `stated_worlds` input's value is an object naming at least one world, and every world it
  names (left-out ones too) is a world statement it reads;
- an `account_block` input names an account, a source and a text; reads that source and nothing else; its text is
  in the source's text, opens with `account <the account>` and is one block. (This reads the first two words of a
  block, the only place the record reads a language's words; `record.is_account`, which a compile reads, is
  unchanged.)

Nothing else in `record.py` changes. *Why:* M2 spec decision 12a has the search as the writer of what it finds;
without the rule a model could file a search event and the record would not refuse it; and the record itself, not
the driver, then says what a search was handed (ruling 3 of stage 2).

## 2. The set searched

### 2.1 The one-locus grid

M6b: "one-locus two-allele copying worlds with `survive` DD, Dd, dd each in {1/2, 7/10, 1}, `pass Dd D` absent or
in {11/20, 9/10}, `start D` in {1/20, 1/10, 1/2}". The **grid** is every combination, 3 × 3 × 3 × 3 × 3 = **243**
worlds. Each is a world block, lines in this order:

```
world g001  # grid: DD 1/2, Dd 1/2, dd 1/2, pass absent, start 1/20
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
`g076`. W5 (dd 4/5), W6 (three alleles) and B1 (blending) are not in the grid. The id of a grid world, read with the
index formula, gives every line of the world; the search is not handed ids (section 6.3). [Marr:A]

### 2.2 The tie worlds, each changed in one line

M6b: "each tie world changed in one line, which may add a line of an existing kind (`pass Dd D 9/10` to W0)".

**Decision 3 (what a one-line change is).** A one-line change of a tie world T replaces the value of one of T's
lines `survive DD`, `survive Dd`, `survive dd`, `start D` by another value of the grid's set for that line, or sets
its `pass Dd D` line to another value of the grid's pass set (absent, 11/20, 9/10): adding the line where T has
none, changing it, or removing it. Every other line is unchanged. Lines the grid gives no value set for (`heredity`,
`locus`, `per-organism`, `run`, and in W6 `survive De`, `survive de`, `survive ee`, `start d`) are not changed.
A change that gives the content of a grid world is not listed again (its world is the grid's; a world's content
digest and its duplicate filing are M2 spec sections 3.5 and 3.6); a change that L2 refuses is filed as a refusal
and not searched. *Why:* M6b names one example, an addition of `pass` from the pass set; reading every changed value
from the grid's own sets keeps the set one that can be counted from M6b's text alone. Removal is a change to
"absent", a value M6b's set holds. **(The specification's own** where it goes beyond M6b's example.)

For W0 to W5 the only line of an existing kind that a one-line change can add is `pass Dd D`, so there the decision
covers every addition M6b's words allow. **W6's set is narrower than M6b's words (the specification's own):** W6 has
three alleles, so `pass De D`, `pass De e`, `pass de d` and `pass de e`, with values from M6b's pass set, are
additions of a line of an existing kind that M6b's words include and this set leaves out. They are left out
because the grid states its pass values for `Dd` only; no result is expected to change (section 9.3's hand argument
covers every copying world, three alleles included), but the set does not test that.

**Decision 4 (which tie worlds are changed).** The tie worlds of each pair are those of its tie on its stated list
(section 3.4), which the build derives from the cells:

| Pair, side | Tie worlds | Changed | Left out |
|---|---|---|---|
| G and O, runner | W0, W1, W5 (with every claim under (ii), also B1) | W0, W1, W5 | B1: M6b, "whose changes are left out" |
| Gu and O_anch, checker | W1, W5, Wc | W1, W5, Wc | — |
| O and Ob, runner | W0 to W6 (section 9.3) | W0 to W6 | B1 is not a tie world (Ob has no verdict there) |
| Gl and Gh, runner | none: not compared on one-locus worlds, separated on X9 (section 9.4) | none | — |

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
| `S_ck` (Gu and O_anch, checker) | the grid without `g236` (W0, the base: its edit is a `no_op` and asks nothing, as X008's `compile_down` says); then W5's 8; then Wc's 8 | 242 + 8 + 8 = **258** | swept |
| `S_OOb` (O and Ob, runner) | the grid; then W5's 8; then W6's 9 | 243 + 8 + 9 = **260** | swept |
| `S_gl1` (Gl and Gh, runner, one-locus lines) | the grid | **243** | swept |

Every set is swept: each world is visited once, in the order of the table. **Decision 5 (no sampling).** No set is
sampled; the search offers only a sweep. *Why:* every set is small enough to sweep at the cost of section 9.6, and a
sweep settles (1) for its set (theory 4.4a: "A swept finite set settles (1) for that set"); a sample would need a
seed and a size filed first and could settle nothing. The report still states "swept" for every set, as M6b asks.
X9, the family Gl and Gh's claims are stated over, is not a set searched: it is the pair's own stated list (3.4).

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
grid point, or which tie world's which line was changed). `make_set.py` writes the file; the test runs it again and
compares the bytes, and parses every block with L2 (269 worlds, of which 268 parsed and `W6_start_1_2` refused with
`value_out_of_range`; the problem parsed with its four families). The record's parser is M6's `lang_m6` (L4), which
reads L1's world blocks, L2, L3 and L4 alike, so that every statement of the record has one parser (as M6's record
does); the test checks that L2 and L4 give the same refusals on this file. Every world of the grid and of the changes
is filed as a statement with writer `{name: "the M6b build agent (set of section 2, written out by make_set.py)", as:
"model"}`, boundary `inside_beta` stated by that agent. *Why model and not script:* the worlds are the build agent's
choice, read from M6b's text; a script only writes them out. So each is a conjecture (M2 decision 12a) before the
search touches it.

**Decision 6a (the set input).** Each set is filed as one input of role `set_searched`, after the statements and
before any cell:

- value `{name: "S_GO", problem: "P6b", family: "S_GO", worlds: [{id, statement: <event digest>}, ...] (in the
  set's order), swept: true}`;
- reads the P6b statement and every world statement the value names (the record refuses it otherwise, decision 2);
- writer `{name: "the M6b build agent (set of section 2)", as: "model"}`, boundary `inside_beta` stated by that
  agent.

A position in a set is the index of a world in its `worlds` list (0 to size − 1). Every cell computed on a world of
a set, runner or checker, reads the set inputs of the sets it was computed for that list the world (decision 11,
section 5).

## 3. Verdicts, the bit, and ties

### 3.1 A runner verdict

A runner account's **state** in a world is M5's (`retention.world_state`, M5 spec decision 16): from the verdicts of
the account's claims in that world (every claim, or the `follows` claims alone, as the search names), under
reading (i) or (ii) of theory 9 item 11, one of `holds`, `fails`, `not comparable`. An account with one claim (O,
Ob, Gl, Gh) has the same states under both readings; G has three.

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
compared. That a `False` covers "same" and "not compared" is a loss for the search, which never needs the
difference; the report, computed from the cells and not by the search, keeps them apart (section 8). [Marr:A]

The other reading, "same" as equal states with `not comparable` a state like the others, is not built: it would
make Gl and Gh "different" in every one-locus world (Gl holds; Gh does not apply), which M6b's expectation for that
pair excludes, and it would let the search find worlds where one account merely does not apply. Section 12 states
where M6b's text points both ways.

### 3.4 A tie, and the stated worlds it is taken over

**Decision 8 (when two accounts tie).** On a list of stated worlds, a pair is:

- **tied**, if no stated world gives the bit `True` and at least one gives both accounts the same verdict (these are
  its **tie worlds**);
- **separated**, if some stated world gives the bit `True` (these are its **separating** worlds);
- **not compared**, if no stated world gives both accounts a verdict.

*Why "at least one" world with the same verdict:* M6b says that under reading (i) G and O have "no tie"; under (i)
G has no verdict in any world of F1, so no world separates them, and without this clause the pair would be called
tied on worlds where it is compared nowhere. **(The specification's own)**, since M6b does not define a tie beyond
its examples.

**Decision 8a (the stated worlds, filed first).** The list a tie is taken over is filed as an input of role
`stated_worlds` before any cell: value `{pair: [A, B], side, list: <name>, worlds: [{id, statement}], left_out:
[{id, statement, why}], left_out_known_to_separate: true | false}`, reading every statement it names, writer `{name:
"the M6b build agent (stated worlds of section 3.4, from M6b's text)", as: "model"}`. The lists:

| Input | Pair, side | List | Worlds | Left out (known to separate the pair) |
|---|---|---|---|---|
| `T_GO` | G and O, runner | F1 | W0, W1, W5, B1 | W2, W3, W4, W6 (M6b: "tied by leaving out the F1 worlds that separate them") |
| `T_ck` | Gu and O_anch, checker | M1 (b)'s jobs | W1, W5, Wc | W2, W3, W4 (M6b), and Wt (this specification: M6b itself says "Wt already separates G and O on the checker") |
| `T_OOb` | O and Ob, runner | F1 | W0 to W6, B1 | none |
| `T_gl1` | Gl and Gh, runner | F1, the one-locus lines | W0 to W6, B1 | none |
| `T_gl2` | Gl and Gh, runner | X9, the family their claims are stated over | E0, L0, L001, L01, L05, H0, H001, H01, H05, N | none |

The tie is derived from the cells on the list's worlds (the left-out worlds' cells are filed too and shown in the
report as what was left out). A pair that is not tied on its list is not searched, with one exception M6b asks
for: Gl and Gh, not compared on `T_gl1`, are searched over `S_gl1` as a control (section 9.4), and the search event
says nothing of a tie; the report shows the pair's state on both its lists. *Why an input:* the rules for every
milestone file every choice before the result it bears on; a tie made by leaving out worlds is a choice, and a later
reader has to see the list and what was left out.

## 4. The runner side

**Decision 9 (which runner for which account).**

| Account | From | Runner function (in `m6b_driver.py`) | Claims |
|---|---|---|---|
| G, O | `statements.l1` (filed as an L1 source; L2 refuses them as menu forms) | `run_x008(world_text, l1_text, account, claim_index)`: the world statement's text parsed by M1's copy of X008's library (`fixtures/m1/lang1_m1.py`, exact fractions), the account parsed from the L1 source's text by the same library, the claim checked as M3's `_runner_A` checks it (`L.CHECKS[kind](claim, world, L.run_world(world))`), the same output fields | G: `follows change copies`, `fades-without-copying`, `knowledge-of`; O: `follows change carriers` |
| Ob | `statements_b.l1` (L1b source) | `run_lang1b(world_text, l1b_text, account, claim_index)`: the world as above, the account from the L1b source by `lang1b`, the claim by `lang1b.check_follows_defined`, as M3's `_runner_B` | `follows change carriers` |
| Gl, Gh | `x009.l3` (L3 statements) | M6's runner, `runner_m6.run_cell(world_content, account_content, 0, tolerance)` (M4's `runner_m4.run_cell` in every world without a two-locus `pass` line, which is every world here), as M6's `runner_from_record` calls it | `predicts next nextg` |

Each takes a world statement (its text or its parsed content), not a world id looked up in a source: M3's
`_runner_A` and `_runner_B` look the world up by id in the L1 source, where no world of the sets is. Each is filed in
a `runner` input (name, file, sha256, and the files it reads: `lang1_m1.py`, `compile_a.py` and `m3_driver.py` for
the runner part, `m6b_driver.py`; `lang1b.py`, `lang1.py`, `m6b_driver.py`; M6's runner reference unchanged), and
the replay is handed the same functions, which read the world statement, the source or account statement and (Gl,
Gh) the tolerance from the events the cell reads. These are the runners M5 read each account's cells from (M5 spec,
section 2.2), with only the world's way in changed. *Why:* M6b: "G and O (M1's copy of X008's library)"; each other
account has one runner on file; ruling 6 of stage 2.

**Decision 10 (the claims searched).** G and O are searched twice: with the `follows` claims alone (one claim
each), and with every claim under reading (ii); under reading (i), with every claim, they are not compared on
`T_GO` (section 9.1) and are not searched. O and Ob, and Gl and Gh, have one claim each, so (i) and (ii) give one
state per world and the pair is searched once; the driver checks that the two readings give equal states on every
cell it uses. *Why:* M6b names the three cases for G and O.

**Decision 11 (a claim at a world outside its family).** An account's claim names a family (`over F1`, `over X9`);
every world of a set but F1's own copies is outside it. The runner evaluates the claim at a set's world as it does
at a world of the family (none of the runners reads the family). Each such cell reads the set inputs of the sets it
was computed for that list its world (G: `S_GO`; O: `S_GO` and `S_OOb`; Ob: `S_OOb`; Gl and Gh: `S_gl1`), so the
record shows that the claim was read at a world the account did not state. *Why:* theory 4.4a: "a found world is a
new job", and adding it "makes a new claim at a new index"; the account's statement is unchanged.

**A runner cell** is a `runner_cell` event as M3 (part A, part B) and M4 file them: the account, the claim, the
world, the verdict and counts as the runner gives them, the runner and its runner part, the arguments, reading the
world statement, the account's source (G, O: the L1 source; Ob: the L1b source) or statement (Gl, Gh), the runner
input and (Gl, Gh) the tolerance input, and the set inputs of decision 11. Cells are filed once per (account, claim,
world) and used by every search that needs them (O's cells on the 251 worlds of `S_GO` are among those of
`S_OOb`).

Cells filed: G 3 × (8 + 251) = 777; O and Ob 8 + 260 = 268 each; Gl and Gh 8 + 10 + 243 = 261 each. Total
**1835**. F1's and X9's cells are the stated worlds' cells; the grid's copies of W0 to W4 (`g236`, `g074`, `g242`,
`g080`, `g076`) are filed apart and the test checks that they give F1's verdicts.

## 5. The checker side

**Decision 12 (the route and the target of a world).** G and O_anch are checked as Gu and O_anch of
`accounts_m2.l2`, through M3's L2 route as M6 built it (`m6_driver.m6_spec`: `compile_m2.compile_spec` with the
restatement judgment the compile reads passed, section 5's decision 13), with the inputs M3 files for that route
(target update, prefixes `G_` and `O_`, runs, bound setting, scope exclusion template, query, contract provenance)
and the judgment. Each world X of `S_ck` is **one job of its own one-edit target**: M1 (b)'s components at W0's
values (`Init`, `KsAA`, `KsAa`, `Ksaa`, `Kt`, `Gen`), one joint `rel_replace` edit `eX`, the question `q_X` with
contract `[id, eX]` and no scope exclusions (there is no other edit). Its job family input (`{problem: "P6b",
family: "S_ck", base: W0, worlds: [X]}`) lists W0 as base and X alone; one `one_target` job set per world and
configuration. **(The specification's own.)** *Why one edit:* the search reads one world at a time, and a target
holding all 258 edits would give each question 257 exclusions, which NonVacuous reads (M2 spec, S3), for no use.
*What it costs:* the cells of different worlds are on different targets, so no \(\operatorname{Pres}\) and no M5
table is computed over `S_ck` (M2 spec S3 refuses a set that mixes target digests), and the bits are taken one
world at a time (section 6.2); M6b computes none. The verdict on M1 (b)'s seven-edit target and on the one-edit
target may differ in principle; the stated worlds of `T_ck` (M1 (b)'s jobs W1 to W5, Wc and Wt) are checked in the
same one-edit form, with job family `{problem: "P1t", family: "F1t", base: W0, worlds: [X]}`, and compared with M1
(b)'s verdicts on file (section 9.2).

**Decision 13 (configurations, and the judgment).** Two, as M6 uses: `strengthened_v1/pos`, and
`strengthened_v2_assigned/pos` with M1's declared assignment and the script-stated judgment `no_component_restates`
from M1's `inputs.json`. The judgment is filed as an input of role `restatement_judgment`, writer `{name: "the M1
fixture script (not a person)", as: "script"}`, and every compile reads it; `m6_driver.m6_spec` takes it from the
compile's reads and passes it to `compile_m2.compile_spec`, which reads its `statement` field only where the mode is
assigned (M3's `_m2_spec` passes `None` there and so cannot run the second configuration). Each check of the second
configuration records the judgment as M6 does (`m6_driver.judgment_of`: the judgment, who stated it, and
`script_stated: true`). Left out: `strengthened_v2_unassigned`, where every cell on file is refused at NC-1 before
any pair is read (M5 spec 8.1: every cell refuted), so G and O_anch "tie" on every job through a clause no world
reaches, which is the encoding and not the accounts (theory 4.4a, "What would show it wrong"); and `nopos`, which
changes no verdict or witness on file (evidence 6b). *Why:* M6b: "by the checker in both modes"; the two
configurations are the two modes in which the tie of M6b's text holds.

**A checker cell** is filed as M3 and M6 file one: a `compile` event (the spec as passed to the loader, the
compiler, the loader record, the content digests) reading the job set, the account statement and the inputs
(target, prefixes, runs, bound setting, judgment); a `check` event reading the compile, the family of variants
`{Gu, O_anch}` (an input filed once, before any check) and, for a world of `S_ck`, the `S_ck` set input; its result
(status, every conjunct status, `nc_failed_clause`, the counterexample's kind, pair, direction and both witness
sides, the `details_json` digest), its re-run where it timed out, the call (with the loader's indices passed, as M3
passes them), the checker's provenance (commit of the last change to `src/fable_harness` with a clean tree,
versions), the judgment where the mode needs one, and the context. No at-state call is made (M1 spec decision 12):
the world-state readings are not part of M6b (section 13). Cells: 258 worlds × 2 accounts × 2 configurations =
**1032**, plus the stated worlds of `T_ck`, W1 to W5, Wc and Wt: 7 × 2 × 2 = **28**; **1060** in all.

## 6. The search

### 6.1 The code

`src/fable_constructor/search.py`:

```python
class Differ:
    """Per position, whether the two verdicts differ. Holds a dict from int to bool and nothing else."""
    __slots__ = ("_bits",)
    def __init__(self, bits: dict) -> None: ...   # refuses (TypeError) a key whose type is not exactly int, a value whose type is not exactly bool
    def __call__(self, position: int) -> bool: ...  # refuses (KeyError) a position it does not hold

def sweep(positions: list, differ: Differ) -> dict:
    """Visit every position once, in the order given; return
    {"swept": True, "order": positions, "handed": [[position, bit], ...], "found": [positions whose bit is True],
     "first": the first found position or None}."""
```

It imports `from __future__ import annotations` and nothing else (N1, section 6.5).

### 6.2 Order, and where the verdicts are computed

The driver, in this order: files every source and statement; the set inputs and the stated-world inputs; the
runner, tolerance, family and checker inputs; every cell (sections 4, 5). Then, per pair, it derives the tie on its
stated list (`separation.tie`) and refuses to search a pair that is not tied, but for Gl and Gh's control (3.4).
Then, for each search:

1. **The bits.** For each position of the set, the two verdicts are read from the record's cells: on the runner,
   from `retention.runner_cells_of` over the two accounts' cells on that world (the claims the search names), each
   account's state by `retention.world_state`; on the checker, **one world and one configuration at a time**, from
   `retention.checker_cells_of_checks` over the two checks of that world's job set (each world has its own target,
   so a call over the checks of several worlds is refused, `mixed_digests`), each verdict by
   `retention.effective_status`. `separation.bit` gives the bit. The bits are filed as one input of role
   `separation_bits`, writer `{name: "fable_constructor.separation (m6b driver)", as: "script"}`, value `{search,
   pair, side, claims, reading, configuration, set: <set input digest>, bits: [bit at position 0, bit at position
   1, ...]}`, reading the set input and every cell the bits were derived from.
2. **The sweep**, in the guarded process (fix round 1, ruling 1): the driver starts
   `fixtures/m6b/guarded_sweep.py` with `-I -B` and hands it the search's path, the positions and the bits as JSON on
   standard input; the process installs its audit hook, then loads `search.py` by path, wraps `{position: bit}` in
   `Differ` and calls `sweep(list(range(size)), differ)`, and writes the result. What the search event files is that
   result; a sweep the guard stops (exit 97) is not filed and the driver raises. The search event names the guarded
   process, its sha256, its exit code and the events it allowed.
3. **The search event** (section 7), reading the bits input, the set input and the two accounts' events (for G, O
   and Ob, since fix round 1, the `account_block` input naming the account's block of its source), nothing else.

The verdicts are computed by the runners and the checker and stored in the record before the first bits input; the
search is never given the record, a cell, a table, an account, a world's id, a world's content or a verdict. As first
built, the filed sweeps ran in the driver's process, where a search could reach all of these through the caller's
frames (section 16, 1.1); since fix round 1 the frames a filed sweep can reach hold the request (positions, bits and
the search's path) and the guarded process's own names, nothing of the record.

### 6.3 What the search is handed

Exactly two arguments: a list of positions (the integers 0 to size − 1, the set's order); and a `Differ` holding,
for each position, one `bool`. The map from positions to world ids and lines stays in the driver (the set input
holds it). A position carries nothing of a world's lines; a world id would (2.1). [Marr:A]

### 6.4 The searches

| Search | Pair | Side | Claims, reading, configuration | Set |
|---|---|---|---|---|
| R1 | G, O | runner | `follows` claims alone; (i) and (ii) equal | `S_GO` |
| R2 | G, O | runner | every claim, (ii) | `S_GO` |
| — | G, O | runner | every claim, (i): not compared on `T_GO`, not searched (9.1) | — |
| C1 | Gu, O_anch | checker | `strengthened_v1/pos` | `S_ck` |
| C2 | Gu, O_anch | checker | `strengthened_v2_assigned/pos` | `S_ck` |
| R3 | O, Ob | runner | one claim each; (i) and (ii) equal | `S_OOb` |
| R4 | Gl, Gh | runner | one claim each; (i) and (ii) equal; control, not tied | `S_gl1` |

Gl and Gh on X9 are not a search: X9 is the family their claims are stated over (`T_gl2`), so its worlds are stated
worlds, not new jobs, and none of them is filed as found or written by the search (9.4).

### 6.5 The tests of what the search reads

What the tests show, and all they show (narrowed in fix round 1, section 16, 1.1): **the search as filed, named by
its sha256 in every search event, causes no event the guard refuses in any filed sweep; the routes tried against the
guard (listed in N2) are stopped; the search is handed two arguments, and with the ids replaced by positions those
arguments carry nothing of a world's lines.** A guard inside the same Python process is not a boundary against a
search written to get round it: a route nobody tried, or one CPython does not audit, is not excluded, and a search
that reaches its caller's frames in the guarded process finds only the request there.

| Check | What it checks |
|---|---|
| N1 (static) | `search.py`'s syntax tree imports only `__future__`; it names none of `open`, `eval`, `exec`, `compile`, `__import__`, `globals`, `locals`, `vars`, `getattr`, `setattr`, `delattr`, `input`, `breakpoint`, `importlib`, `sys`, `os`, `builtins`, `subprocess`, `socket`, `pathlib`, `io`, `json`, `pickle`, `inspect`, `gc`, `modules`, `record`, `retention`, `derive`, `separation`, `fable_harness`, and (fix round 1) `linecache`, `traceback`, `ctypes`, `marshal`, `types`, `weakref`, `getmembers`, `currentframe`, `exc_info` and the frame, generator, coroutine and traceback attributes `f_back`, `f_locals`, `f_globals`, `f_builtins`, `f_code`, `f_trace`, `tb_frame`, `tb_next`, `gi_frame`, `gi_code`, `gi_yieldfrom`, `cr_frame`, `cr_code`, `cr_await`, `ag_frame`, `ag_code`, `ag_await`, as a name or an attribute; no name, attribute, function or argument name in it begins with two underscores other than `__init__`, `__call__`, `__slots__`, or (fix round 1) with one underscore other than `_bits`, `Differ`'s slot; no string constant in it is one of those names |
| N2 (at run time; fix round 1) | every filed sweep runs in `guarded_sweep.py` (6.2 step 2): started with `-I -B`; the request read; an audit hook installed whose allowed events are fixed when it is made (immutable default arguments) and which no frame reaches; then `search.py` loaded by path. The hook allows `open` of the search's file or its cached bytecode, `compile`, `exec` of code with that file name and `marshal.loads`, writes every event it sees to standard error, and at the first other event ends the process (exit 97), so nothing is returned. Every search event names the process, its sha256, exit 0 and the events allowed. The controls in `guard_controls/`, each run on every filed search's own bits, are stopped at: the reviewer's frame-walking search, `object.__getattr__` (`gi_frame`), except on R1's and R2's 251 positions, where it behaves; a sweep calling `sys._getframe`, `sys._getframe`; one reaching a frame through a traceback, `object.__getattr__` (`tb_frame`); one opening another file, `open`; one listing a folder, `os.listdir`; one importing `gc`, `import`; and at load, a module opening another file, `open`, and one importing `subprocess`, `import`. CPython does not audit `f_back` or `f_locals`, and importing a module already loaded raises no event |
| N3 (what it is handed) | the positions handed equal `range(size)` and the bits handed equal the filed bits input's, every value of type `bool`; the search event's `handed` equals them; `Differ` refuses an `int` value, a `str` key, a `bool` key and a position not held; an instrumented `Differ` subclass records that `sweep` called it once per position, in the given order, and with nothing else (in the test's process, not filed) |
| N4 (a property of `separation.bit`, not of the search) | for each runner search, the cells with every `holds` turned to `fails` and every `fails` to `holds` (both accounts), and with the two accounts swapped, give the same bits and the same `sweep` result; for each checker search, the same with `certified` and `refuted` exchanged |
| N5 (the record) | every `search` event is filed by a writer with `as` `search` and reads exactly its bits input, its set input and the events that file the two accounts (for G, O and Ob their `account_block` inputs; for Gu, O_anch, Gl, Gh their statements); the bits are recomputed from the cells the bits input reads and from nothing else (fix round 1, ruling 3), and those cells are exactly the set's worlds for the pair, the claims named and, on the checker, the configuration named; the search event's `handed` equals the bits. The record refuses each event the review found it accepted (decision 2) |
| N6 (negative controls) | N1's check flags every name it lists, as a name, an attribute and a string, and code that imports `json` or anything from `os`, reads `x.__globals__`, calls `__builtins__["open"]` or `__loader__.get_data(__file__)`, reads a private attribute or defines a private name, or walks `gi_frame.f_back.f_locals`; and it flags the reviewer's search |

*What the tests do not show:* that a search fed the same bits by another route could not be steered by its caller.
The caller (the driver) holds the record and chooses the set and the order; the tests fix both against the filed set
(N3, N5). They do not show that no route round the guard exists: only the routes listed are tried. N4 shows that the
bits cannot depend on which account holds; it is a property of the bit, not of the search.

## 7. How a found world is filed, and what a reader can take from it

**Decision 14 (the search event).** After the sweep, the driver files one `search` event per search:

- writer `{name: "fable_constructor.search.sweep (<search id>)", as: "search"}`, boundary `inside_beta` (a machine's,
  M2 spec decision 13);
- payload `{search, pair: [{name, event}, {name, event}], side, claims, reading, configuration, set: <set input
  digest>, bits: <bits input digest>, swept: true, positions: size, handed: [[position, bit], ...], found:
  [{position, world: id, statement: <event digest>, content_digest, admission: null}], first, code: {file:
  "src/fable_constructor/search.py", sha256}}` (the driver maps found positions to worlds through the set input);
- reads: the bits input, the set input, and the events that file the two accounts (since fix round 1, for G, O and
  Ob the `account_block` input naming each one's block of its source; as first built, the L1 source for G and O and
  the L1b source for Ob, which hold F1's worlds too; for the others their statements), and nothing else (decision 2);
- since fix round 1 the payload also has `guard: {process, sha256, flags, returncode, events}` (6.2 step 2).

**Decision 15 (the found worlds).** Then, for each found world, in the order found, one `statement` event: the same
world block text and parsed content as the set's filing of it (so the same content digest), writer `{name:
"fable_constructor.search.sweep (<search id>)", as: "search"}`, boundary `inside_beta`, payload as a statement plus
`found_by: <the search event's digest>`, reading the search event and the set's statement of the world. It is a
duplicate filing of the set's statement (M2 spec sections 3.5 and 3.6: same content digest), not a new world. No
`admission` event is filed in M6b's record: every found world is unadmitted (`derive.world_status`: `admitted:
false`) and a conjecture (`conjecture: true`, by the set's model filing and by the search's). *Why:* M2 spec decision
12a and M6b: "Found worlds are recorded with the search as writer, the two accounts, the set and admission `null`".

**What a later reader of the record can take from a found world:** that, by the named runner or the checker at the
named commit, mode and transport, on this world and under the named reading of item 11, the two accounts' verdicts
differ; that the world was in a set filed before the search, which was swept; that the search was handed only a
position and a bit per world (the search event reads the bits input and nothing that holds a verdict); who wrote the
set (a model) and that nobody admitted the world. **What it cannot take:** that the world is evidence (it is a
conjecture, unadmitted); which account the world favours (the cells are in the record, but the search did not read
them and nothing in the found world's filing says it); that the difference is at the world's state rather than
through the encoding (for checker cells no at-state call is made; the cell's counterexample names the pair it was
decided at, section 8.4); that a world outside the set separates or fails to; that the separating line kind was
produced by the constructor (the kinds were written by the answer holder, C018); that "none found" holds beyond the
set (C013).

## 8. The report

### 8.1 Form

`m6b_driver.report(rec)` returns a JSON object derived from the record and filed in it nowhere:

```
{"record": {"head": {seq, digest}},
 "notice": [the first lines (fix round 1, ruling 5): M6b's own list of what the test does not show (search, record
            and report tested, not finding the unknown; everything written by holders of the gene-level answer, every
            world unadmitted; G holds in every copying world (C005), so for G and O the bit cannot be told from aiming
            at O's failure, and every search's outcome was fixed before the run; the passing share a line the answer
            holder wrote, and Wt already separating the pair on the checker; one target's parameter edits (S-1);
            "none found" relative to the set (C013), one reading of item 11, one transport, no world shown
            admissible); that a guard inside the same Python process is not a boundary against a search written to
            get round it, and what the guard does show, with the search's sha256; then each tie made by leaving out
            worlds the writer knew to separate the pair (named per tie); X9's worlds are Gl and Gh's stated worlds,
            and the tie at one-locus lines was broken by lines the specification added, not by the search],
 "ties": {<stated-worlds input>: {"pair", "side", "list", "worlds", "left_out": [{"id", "why"}],
          "left_out_known_to_separate",
          "by": {<claims, reading or configuration>: {"tie": "tied" | "separated" | "not compared",
                 "tie_worlds", "separating", "not_compared", "left_out_separating"}}}},
 "searches": {<search id>: {
    "pair", "side", "claims", "reading", "configuration", "control": true | false,
    "base", "transport", "background": {"kinds" | "components"}, "language",
    "set": {"input", "name", "size", "swept": true},
    "bits": <bits input digest>, "found": [world ids], "first",
    "classes": {"differ": [...], "same": {<verdict>: [...]}, "no_verdict": [...]},
    "found_within": [...], "found_adding": {<world>: [kinds added]},
    "outcome": "separated_within" | "separated_by_adding_kind" | "none_found_in_set",
    "outside_language": {<world>: [kinds]},
    "refutations": {<world>: {<account>: {"kind", "nc_failed_clause", "failed_conjuncts", "pair"}}},
    "fixed_before_run": {"fixed", "by", "open"},
    "code": {"file", "sha256"}, "guard": {"process", "sha256", "flags", "returncode"}}},
 "read_through_rerun": [{"world", "configuration", "variant", "status"}],
 "gl_gh": {"by_language": {"L2": {...}, "L3": {...}}},
 "not_searched": [{"pair", "claims", "reading", "why"}]}
```

`classes` sorts every world of the set: `differ` (the bit `True`), `same` by the shared verdict (`holds` and `fails`
on the runner, `certified` and `refuted` on the checker), `no_verdict` (an account has none). So a world where both
accounts are refuted, one where both are certified and one where they differ are told apart by the report's own
fields. `refutations` (checker searches) lists every world with a refuted cell, found or not, and for each refuted
cell its counterexample's kind, `nc_failed_clause`, failed conjuncts and the pair it was decided at, written `id`,
`e<world>` or `none` (a refutation with no pair, such as a non-circularity defect). A certified cell has no entry,
so an absent entry means "not refuted" and nothing else; no field holds `null` for a missing value except
`first` when nothing was found and `fixed_before_run.open` when nothing was open. `fixed_before_run` (fix round 1)
says, per search, whether its outcome was fixed before the run, by what, and what was open (decision 18).
`read_through_rerun` (fix round 1) lists every checker cell whose first call timed out and whose re-run gave a
status, with that status; such a cell is read through its re-run, as `retention.effective_status` reads it, and a
cell that timed out twice has no verdict and is in `classes.no_verdict`.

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

**Decision 17 (the background of a tie).** On the runner, the union of the kinds of the pair's tie worlds, under the
claims and reading of the search (so R1's is the kinds of W0, W1, W5, and R2's adds B1's); for Gl and Gh, which have
no tie world on their one-locus list, the union of the kinds of that list's worlds, W0 to W6 and B1 (W6's kinds are
W0 to W5's with `pass het@1`; B1's are the blending kinds). On the checker, the components of the tie worlds'
target, which are the components of every target in `S_ck`: `Init`, `KsAA`, `KsAa`, `Ksaa`, `Kt`, `Gen` (the report
reads them from the compiles). *Why:* theory 4.4a: "for a runner world its lines, for a checker target its declared
components".

**Decision 18 (the outcome).** For a search with found worlds F:

- a found world is **within** the tie worlds' lines when every kind of its lines is in the background (on the
  checker: when its target declares no component outside the background); otherwise it **adds** the kinds outside
  the background;
- **(1) `separated_within`**: some found world is within: "the tie set missed a world";
- **(2) `separated_by_adding_kind`**: F is not empty and every found world adds a kind; the report lists, per world,
  the kinds added, and, apart, any added kind outside L2, the language the tie worlds of every search are written in
  (`outside_language`), which is where theory 4.4a's (3) is read (decision 19);
- **`none_found_in_set`**: F is empty; the report says only that none was found in the set, swept, "leaving (1)
  beyond it, (3) and (4) open" (M6b).

The outcome is computed from the found worlds' kinds and the background alone; it reads no verdict beyond the bits.
[Marr:A] **Where the set fixes the outcome before the run:** every world of `S_ck` has a target with the
background's components, so C1 and C2 can only be (1) or none found, and (2) is excluded by how the set is built,
not by a result. Every world of `S_gl1` is one-locus, where `runner_m4.applies` gives Gh no verdict, so R4 can only
be none found: the control has no power on its set, by how the set and the runner are built. As stage 1 had it,
only R1, R2 and R3 could come out more than one way; the review showed otherwise (section 16, 2.1). R3 is fixed by
9.3's identity, which holds in every copying world, so O and Ob agree on any world anyone could add. For R1 and R2
the outcome rests on O's verdicts alone, since G holds in every copying world (C005): the bit is whether O fails;
the grid's copies of W2, W3 and W4 are in `S_GO`, so something is found, and by 9.1's hand argument every found
world has a `pass` line, so the outcome is (2). On the checker the same copies are in `S_ck`, so C1 and C2 find
something and give (1). So with these runners and sets every search's outcome was fixed before the run; what was
open was the list of worlds where O fails (R1, R2) and the list of found worlds (C1, C2). The report says so per
search (`fixed_before_run`).

**Decision 19 (Gl and Gh, and reason (3)).** Gl and Gh are reported against both of their lists and per language,
and no single outcome is asserted for the pair:

- **L2** (the one-locus lines, `T_gl1` and the search R4 over `S_gl1`): not compared on F1, none found on the grid;
- **L3** (`T_gl2`, X9, the family their claims are stated over): already separated, at L0, H0 and N, by worlds whose
  kinds add `locus#2`, `survive hom@2`, `survive het@2`, `survive-across-loci`, `recombine` and `start haplotype` to
  the one-locus background, every one outside L2.

Relative to L3 that is a separation by adding kinds the one-locus worlds lack, (2) in L3's terms; relative to L2 the
added kinds are outside the language, which is how theory 4.4a reads (3) ("a richer language that separates them
shows (3)"). Both are reported; neither is asserted as the reason the pair was not separated on one-locus worlds.
X9's worlds are not filed as found or as written by the search: the report says that the tie at one-locus lines
was broken by lines the specification added (M4's two-locus worlds, already on file), not by the search. *Why:* M6b
calls Gl and Gh "the pair the theory reads as (3)" and also says they "show a tie broken by adding lines, not the
search adding them"; which one holds depends on which language the tie is judged in, and the proposal leaves that
open.

### 8.3 Readings, base, transport, background

| Search | Readings | Base | Transport | Background |
|---|---|---|---|---|
| R1 | item 11: none needed (one claim each; the driver checks (i) and (ii) equal); runner G and O by M1's copy of X008's library | none: each world is run from its own start lines | none: runner claims | kinds of W0, W1, W5 |
| R2 | item 11 (ii) | none | none | kinds of W0, W1, W5, B1 |
| C1, C2 | the mode, with or without M1's assignment and script-stated judgment; bound setting `pos` | W0 at the identity pair; each world one edit of M1 (b)'s components | Gu: `transport: glossary`; O_anch: `transport: anchors update -> update pass(Dd,D); parameters -> same` | components `Init`, `KsAA`, `KsAa`, `Ksaa`, `Kt`, `Gen` |
| R3 | item 11 (i) and (ii), equal | none | none | kinds of W0 to W6 |
| R4 | item 11 (i) and (ii), equal; tolerance 1e-9 | none | none | kinds of F1 (W0 to W6, B1) |

### 8.4 What else the report carries

For checker searches, `refutations` (8.1), so that a reader can see whether a separation is at the world's own edit
and where both accounts were refuted and how; no at-state reading is made. For every search, the worlds where the
bit was `False` because an account had no verdict (`classes.no_verdict`), from the cells, not from the search. The
report computes no relation and no \(\operatorname{Pres}\).

## 9. Expected results ("Done when")

Sources: **[on file]** a figure in a named file; **[hand]** computed by hand in this section; **[scratch]** computed
by a scratch script after the set was fixed (section 0) and asserted; **[reported]** reported by the build, not
asserted. "H", "F", "N" are holds, fails, not comparable. Every asserted value is in `expected_m6b.json`.

### 9.1 G and O, runner (R1, R2)

**The tie on `T_GO`** [on file: `expected_m5.json` and M5 spec 8.2, from `expected_m1.json`]:

| Claims, reading | G on F1 | O on F1 | On `T_GO` (W0, W1, W5, B1) |
|---|---|---|---|
| `follows` alone | H in W0 to W6; N at B1 (`follows change copies` does not apply in a blending world) | H W0, W1, W5, B1; F W2, W3, W4, W6 | tied; tie worlds W0, W1, W5; B1 not compared |
| every claim, (ii) | H in all eight | as above | tied; tie worlds W0, W1, W5, B1 |
| every claim, (i) | N in all eight | as above | not compared: **not searched** |

The left-out worlds W2, W3, W4 and W6 separate the pair in the first two rows (G holds, O fails), which is why they
were left out.

**The search over `S_GO` (251 worlds)**, the same for R1 and R2 [scratch]: G holds in every world of the set, its
three claims giving `holds`, `not applicable`, `read` in each (so its state is H under (ii) and for `follows` alone);
O holds in 162 and fails in 89. Found: **89** worlds, every one with a `pass Dd D` line:

`g004 g005 g006 g007 g008 g009 g016 g017 g018 g027 g031 g032 g033 g034 g035 g036 g040 g041 g043 g044 g045 g052
g053 g054 g058 g059 g060 g061 g062 g063 g067 g068 g069 g070 g071 g072 g076 g077 g079 g080 g081 g096 g097 g098
g099 g108 g121 g122 g123 g124 g125 g126 g133 g134 g135 g139 g140 g141 g142 g143 g144 g148 g149 g150 g151 g152
g153 g157 g158 g160 g161 g162 g178 g179 g186 g188 g189 g213 g214 g215 g216 g238 g239 g240 g241 g242 g243
W5_pass_11_20 W5_pass_9_10`

First found: `g004` (DD 1/2, Dd 1/2, dd 1/2, `pass Dd D 11/20`, start 1/20). W2, W3, W4's copies (`g242`, `g080`,
`g076`) are among them. Classes: `differ` 89, `same.holds` 162, `same.fails` 0, `no_verdict` 0.

Outcome: **(2) `separated_by_adding_kind`**, each found world adding `pass het@1` to the background (W0, W1, W5,
and for R2 B1, have no `pass` line); `outside_language` empty. *Why no world without `pass` can separate* [hand]:
without a `pass` line every heterozygote passes each allele with share 1/2, so X008's `step_copying` gives
`organism_next = next` exactly, and O's sign equals the sign of the change at every generation; G's `follows` claim
compares the sign of `next/p − 1` with that of `next − p`, equal whenever p > 0, and both 0 at p = 0. So the 89 are
among the 164 worlds of `S_GO` with a `pass` line. In the other 75, O holds because at every generation the sign of
the organism-level change agrees with the sign of the change itself; that includes worlds where the drive and
survival pull D opposite ways and the net change has the sign of the survival-only change (`g022` to `g024`: DD 1/2,
Dd 1/2, dd 1, `pass Dd D 11/20`, where the drive moves D up, survival moves it down, and D falls) [scratch, as the
second reader found].

*What either outcome would mean.* (2), as expected: the tie on W0, W1, W5 is broken only by a `pass` line, a kind
the tie worlds lack, which is theory 4.4a's reading of the runner; the kind was written by the answer holder
(C018; C024 point 3), and G holds in every world by how a copying world is run (C005), so the result tests the
search, record and report only. (1) would mean a world without `pass` separates them, which the hand argument
above excludes: it would show a fault in a runner or in the bit. None found would contradict W2, W3, W4 on file.

### 9.2 Gu and O_anch, checker (C1, C2)

**The tie on `T_ck`, in the one-edit form** [on file: `expected_m1.json`, `b.with_assignment_or_v1`, and M5 spec 8.1,
on M1 (b)'s seven-edit target; asserted here on the one-edit form, scratch]: in both configurations Gu certified in
W1 to W5, Wc and Wt; O_anch certified in W1, W5, Wc, refuted in W2, W3, W4, Wt at its own edit (F1 counterexample).
On M1 (b)'s full list the pair is separated (W2, W3, W4, Wt); on `T_ck`, with those four left out, tied, tie worlds
W1, W5, Wc. M6b's "on the checker W2 to W4" leaves Wt in, which would not give a tie (section 12).

**The search over `S_ck` (258 worlds)** [scratch], the same verdicts in both configurations:

| Verdicts (Gu, O_anch) | Worlds | Bit | Class |
|---|---|---|---|
| certified, refuted | **165**: the 166 worlds of `S_ck` with a `pass Dd D` line except `g188` | `True` | `differ` |
| certified, certified | **90**: every world of `S_ck` with no `pass` line except `g002` and `g119` | `False` | `same.certified` |
| refuted, refuted | **3**: `g002` (every survival 1/2), `g119` (every survival 7/10), `g188` (DD 1, Dd 1/2, dd 1, `pass Dd D 9/10`, start 1/10) | `False` | `same.refuted` |

The 166 worlds with a `pass` line are the 162 grid worlds `gN` with ((N − 1) div 3) mod 3 ≠ 0 (pass position 1 or
2), `W5_pass_11_20`, `W5_pass_9_10`, `Wc_pass_11_20` and `Wc_pass_9_10`; the 165 found are written out in
`expected_m6b.json`. First found: `g004`.

The clauses, **per configuration** [scratch]: in the three worlds refuted for both, Gu is refuted at `NonCircular`
with no pair (a non-circularity defect), with `nc_failed_clause` **NC-2b in `strengthened_v1` and NC-3 in
`strengthened_v2_assigned`**; O_anch likewise in `g002` and `g119`; in `g188` O_anch is refuted by an F1
counterexample, forward, at the world's own edit `eg188`, in both. Every O_anch refutation among the 165 found is
an F1 counterexample, forward, at the world's own edit; in six of them (`g005`, `g008`, `g122`, `g125`, `g239`,
`g242`) O_anch's non-circularity conjunct fails as well, with NC-2b in the first configuration and NC-3 in the
second. Gu is certified in all 165. *Why the edit leaves the answer at* `g002`, `g119`, `g188` [hand]: in `g002`
and `g119` the edit scales every survival alike, and in `g188` the reduced heterozygote survival and the drive
cancel at W0's frequency 1/10 (next share (1/100 + 18/100 · 1/2 · 9/10) / (91/100) = 1/10), so the world's edit
does not change the next share from the base's. The kernel's recorded reason for each clause is [reported].

Outcome: **(1) `separated_within`** in both configurations: every world of `S_ck` compiles to the background's
components, so every found world is within, which the set fixes before the run (decision 18); the target holds the
passing share as `Kt` for every world, which is why M6b expects (1) on the checker. `classes.no_verdict` empty (no
cell unsettled, timed out or in error in either scratch run).

`g188` is a world with a `pass` line that the search does not find: both accounts are refuted, Gu through
non-circularity, because the edit leaves the answer where the base had it. The bit is `False` there ("the same
verdict"), and it is so through the encoding, not through what either account says (theory 4.4a, "What would show
it wrong", read for a world not found rather than a world found). The report shows it under `same.refuted` and
`refutations`.

*What either outcome would mean.* (1), as expected: the jobs W1, W5, Wc missed worlds the target could already
state, which is theory 4.4a's reading of the checker ("a tie there is (1), not (2)"); Wt already showed it. On this
anchor map O_anch's verdict turns on the passing share alone (evidence 6a), so the found worlds are the worlds whose
passing share is not 1/2, but for `g188`: the result restates the anchor map. (2) cannot come out (decision 18). None
found would contradict Wt and W2 to W4 on file. A world with a pass line where O_anch is certified, or one without
where it is refuted, would show the verdict turning on something other than the passing share, and would be
reported, not fixed.

### 9.3 O and Ob, runner (R3)

**The tie on `T_OOb`** [on file: M5 spec 8.2]: O H in W0, W1, W5, B1, F in W2, W3, W4, W6; Ob H in W0, W1, W5, F in
W2, W3, W4, W6, N at B1. Tied; tie worlds W0 to W6; B1 not compared. Nothing left out.

**The search over `S_OOb` (260 worlds)** [hand, and scratch]: O and Ob give the same verdict in every world (both
hold in 163, both fail in 97). Found: **none**. Outcome: **`none_found_in_set`**. *Why* [hand]: Ob's quantity is
`sum(freq·survive·count/2) / (p · sum(freq·survive))`, so `carriers(R) − 1` has the sign of `organism_next(R) − p(R)`,
which is O's sign; both are checked on the same `step_copying` trajectory in exact fractions; O also checks an
absent allele, where both signs are 0, and Ob skips it. So the two checks fail at the same generations in every
copying world, three alleles included.

*What either outcome would mean.* None found, as expected: the report says only that none was found in the swept
set; it cannot show that O and Ob are one account (reason (4); theory 4.4a: "nothing finite shows (4)"). A found
world would separate two transcriptions of one quantity (L1's menu `carriers` and L1b's definition) through how
their checks are run, not through what they say, which is the encoding failure of theory 4.4a's "What would show it
wrong", and would be reported as such.

### 9.4 Gl and Gh, runner (R4, and the pair on X9)

**On `T_gl1` (F1)** [hand, and on file: M4's Gc on F1, `expected_m4.json`, `one_locus`]: Gl H in W0 to W6 and N at
B1; Gh N in all eight (`runner_m4.applies`: a stretch over A-B needs a locus B). **Not compared**: no one-locus
world gives Gh a verdict. Decision 8 would not search such a pair; M6b asks for it as a control, so R4 is run, marked
`control: true`.

**R4, over `S_gl1` (the grid, 243 worlds)** [hand, and scratch]: Gl holds in all 243 (its quantity at the locus
grain reads the world's `pass` line, so it is the runner's step; largest error 0 in the scratch run), Gh not
applicable in all 243. Found: **none**. Outcome: **`none_found_in_set`**, with `classes.no_verdict` all 243; fixed
before the run by `applies` (decision 18).

**On `T_gl2` (X9, 10 worlds)** [on file: `expected_m4.json`, `part_a`]:

| World | E0 | L0 | L001 | L01 | L05 | H0 | H001 | H01 | H05 | N |
|---|---|---|---|---|---|---|---|---|---|---|
| Gl | H | F | F | F | F | F | F | F | F | H |
| Gh | H | H | F | F | F | H | F | F | F | F |

**Separated** on X9, separating L0, H0, N; tie-free. By language (decision 19): **L2**, not compared on F1 and none
found on the grid; **L3**, separated on X9, each separating world adding `locus#2`, `survive hom@2`, `survive het@2`,
`survive-across-loci`, `recombine`, `start haplotype` to the F1 background, all outside L2.

*What either outcome would mean.* As expected: the one-locus lines cannot bring Gh to a verdict, so no one-locus
world separates the pair, and M4's two-locus lines do; this is "a tie broken by adding lines, not the search adding
them" (M6b). It does not show that the pair is tied for want of expression rather than for want of a world: on the
one-locus grid the pair is not compared at all, and that is what M6b's "none found at one-locus lines" comes to here
(section 12). A one-locus found world would show a runner fault (`applies`); an X9 result other than M4's on file
would show a fault in M4's runner or in its file.

### 9.5 The record and the search's tests

| What | Expected | Source |
|---|---|---|
| statements of the set | 268 worlds and P6b filed by the model writer of 2.3; one refusal (`W6_start_1_2`, `value_out_of_range`) | [hand] |
| set inputs | 4 (`S_GO`, `S_ck`, `S_OOb`, `S_gl1`), sizes 251, 258, 260, 243 | [hand] |
| stated-world inputs | 5 (`T_GO`, `T_ck`, `T_OOb`, `T_gl1`, `T_gl2`), filed before any cell | [hand] |
| runner cells | 1835 (section 4) | [hand] |
| checker cells | 1060 (1032 + 28), each with a `compile` and a `check` event | [hand] |
| bits inputs | 6 (R1 to R4, C1, C2), each reading one set input and only cells on its set's worlds | [hand] |
| search events | 6, each writer `as` `search`, each reading exactly its bits input, its set input and the two accounts (fix round 1: for G, O and Ob their `account_block` inputs, 3 in all; no search reads a source); each sweep run in the guarded process, exit 0 | [hand] |
| found-world statements | 89 + 89 + 165 + 165 + 0 + 0 = **508**, each a duplicate filing of a set statement, writer `as` `search`, reading its search event | [scratch] for the counts |
| admission events | 0; every world in the record unadmitted and a conjecture | [hand] |
| not searched | G and O, every claim, (i): not compared on `T_GO` | [on file] |
| refused search | a search of Gu and O_anch over `S_ck` on M1 (b)'s full list (nothing left out) is refused by the driver: separated | [on file] |
| N1 to N6 | pass; with fix round 1, every guard control stopped on every filed search's bits but the reviewer's search on R1's and R2's, and the record's 20 controls refused | [hand] |
| replay | every statement and runner cell recomputed from the record equals its filing (M4's replay); the checks are not re-run | [hand] |
| the grid's copies of F1 worlds | `g236`, `g074`, `g242`, `g080`, `g076` give W0 to W4's runner verdicts for G, O, Ob, Gl, Gh; `g074`, `g242`, `g080`, `g076` give W1 to W4's checker verdicts | [hand] |

### 9.6 Cost, and what the scratch runs were

The scratch runs of stage 1 (section 0, step 3) were: X008's `lang1.py` and `lang1b.py` (as brought in; M1's copy
differs only in `compile_down`) on `S_GO` and on the W6 changes; `runner_m4.run_cell` on the grid and X9 with M4's
tolerance; and `compile_m2.compile_spec` with `fable_constructor.cells._run_spec` (a call record with no indices
passed, the checker's default caps) on the 258 worlds of `S_ck` and the controls W1, W5, Wc and Wt, both
configurations: 1048 checker calls (258 + 4 worlds, × 2 accounts × 2 configurations; W1 was run beside its grid copy
`g074`) in 528 seconds, about half a second a call, none timed out. The second reader's run was 1044 calls (the 258
worlds and W5, Wc, Wt; W1's role taken by `g074`) with the indices passed, in 548 seconds, with the same statuses.
The build files 1060 (section 5). So `test_m6b.py` is expected to take about ten minutes, nearly all of it the
checker.

## 10. Points M6b's text leaves open, decided

| # | Point | Decision | Why |
|---|---|---|---|
| 2 | Who may file a search, and what it reads | a writer `as` `search`; exactly one set input, one bits input, and accounts (1) | the record says what the search was handed |
| 3 | What "changed in one line" covers | the grid's lines, to the grid's values, pass added, changed or removed (2.2); W6's narrower | M6b's sets are the only values it states |
| 4 | Which tie worlds are changed | the tie worlds of each tie; B1's changes left out (M6b); W6's changed for O and Ob | W6 is a tie world of O and Ob |
| 5 | Swept or sampled | every set swept; no sampler built | small sets; a sweep settles (1) for its set |
| 6a | The set input | value, reads, writer (2.3) | a cell reads it |
| 7 | What "the same" means when a verdict is missing | the bit is `True` only where both have a verdict and they differ (3.3) | "the two verdicts" presupposes two; M6b's Gl and Gh expectation |
| 8 | What a tie is | tied, separated or not compared, on stated worlds (3.4) | M6b's "no tie" under (i) |
| 8a | Over which worlds | a list filed first, with what was left out (3.4) | M6b's ties are made by leaving out worlds |
| 9 | Which runners | the runner M5 read each account from, taking a world statement (4) | M6b names M1's library for G and O |
| 11 | A claim at a world outside its family | evaluated, with the cell reading the set (4) | theory 4.4a, a new claim at a new index |
| 12 | The checker's target for a searched world | one edit per world (5) | NonVacuous reads exclusions; no relation is computed |
| 13 | Which checker configurations | v1/pos and v2 assigned/pos, with the judgment an input (5) | the two modes in which M6b's tie holds |
| 16 | What a line's kind is | by what it is about, not by values or names (8.2) | renaming is not a new kind |
| 17 | The background | tie worlds' kinds (runner); target components (checker) (8.2) | theory 4.4a |
| 18 | The rule between (1) and (2) | some found world within → (1); else all add → (2) (8.2) | M6b's "separated only by adding" |
| 19 | (3) for Gl and Gh | reported per language, against both lists (8.2) | the language a tie is judged in is not fixed |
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
| S-1 (worlds that differ in components) | not reached: every checker world is a parameter edit of M1 (b)'s components; X9's two-locus worlds are runner worlds only |

## 12. What M6b's text cannot have built as written, and what is done instead

1. **"Under (i) there is no tie" and "Gl and Gh, expected none found at one-locus lines" pull two ways.** If a world
   where one account has no verdict counts as "different", G and O have no tie under (i), as M6b says, but Gl and Gh
   are "different" in every one-locus world, against M6b's expectation; if it counts as "same", Gl and Gh find none,
   as M6b says, but G and O under (i) would be "tied" on worlds where G has no verdict at all. Decisions 7 and 8
   satisfy both: the bit is `True` only where two verdicts differ, and a pair compared nowhere is "not compared",
   not tied. So Gl and Gh are, by decision 8, not tied on F1, and are run as a control because M6b asks.
2. **"None found at one-locus lines" for Gl and Gh** holds because Gh has no verdict on any one-locus world, not
   because the two accounts agree there; the control has no power on its set (decision 18). The report says so
   (`classes.no_verdict`).
3. **"G and O tied ... on the checker W2 to W4" cannot give a tie as written.** Wt separates the pair on the checker
   as W2 to W4 do (M6b says so itself), so leaving out W2 to W4 alone leaves the pair separated. `T_ck` leaves out Wt
   as well, and the report says that it was left out because it was known to separate the pair (3.4).
4. **"G and O ... on the checker"**: the checker pair is Gu and O_anch (M6b's "\(O_{\text{anch}}\) ties with G"),
   through M3's L2 route as M6 built it, which is the route that files world statements; M1 (b)'s own G has the same
   spec but for its candidate's id (`cand_Gu` for `cand_G`) and the boundary tag (M2 spec 2.9).
5. **"By the checker in both modes"** is two configurations, not the three runs of M1 (decision 13).
6. **"Edits of M1(b)'s target"**: each searched world is the one edit of a target with M1 (b)'s components; it is
   not added to M1 (b)'s seven-edit target (decision 12).
7. **"Found worlds are recorded with ... the two accounts"**: for G and O (and Ob) the accounts are not statements,
   since L2 refuses G and O as menu forms; this departs from M2 spec decision 12a's "the two accounts it aimed at
   (statements by event digest)". As first built the search read the L1 source for G and O and the L1b source for
   Ob; the L1 source holds F1's world blocks, W2, W3, W4 and W6 among them, the very worlds left out to make the tie,
   so by the record the search read the lines of the separating worlds (section 16, 1.2 and wording 5). Since fix
   round 1 it reads one `account_block` input per account, naming that account's block of the source and nothing
   else.
8. **"Leaving (1) beyond it, (3) and (4) open"**: reported as text in the outcome `none_found_in_set`; nothing is
   computed for (3) or (4) except decision 19's report by language.
9. **"A test checks that it reads nothing else"**: N1 to N6 check the search code and its arguments; the driver that
   computes the bits is not blind and is not claimed to be (6.5).
10. **Gl and Gh "separated by two-locus lines"**: the two-locus lines are X9's, the family the pair's claims are
    stated over, so on X9 the pair is not a tie the search breaks; it was never tied there (9.4).

## 13. What this specification does not settle, and what cuts against it

- Everything was written by an answer holder: the grid's value sets (M6b's), the reading of "changed in one line",
  the accounts, the runners, the target, the lists of stated worlds and what was left out of them, and every
  expectation. The set was fixed before the scratch runs, but its writer knew the figures on file for F1 and X9, and
  knew that a `pass` line is what separates G and O on F1.
- Every tie searched was made by leaving out worlds known to separate the pair; nothing here finds a tie.
- The expected values were computed in scratch by the writer, and again by a second reader, before they were filed;
  the test compares the build with a computation by the same hand (as M6's were), not with a prediction made
  without results.
- R1 and R2 test search, record and report only: G holds in every copying world by how the world is run (C005), so
  reading only "same or different" cannot be told apart from aiming at O's failure (M6b). Gl and Gh separate both
  ways on X9 (Gl fails where Gh holds at L0 and H0; Gh fails where Gl holds at N), so there the bit is not a proxy
  for one account's failure; but X9 is not searched, and on the one-locus grid they are not compared.
- C1 and C2 restate the anchor map: O_anch's verdict turns on the passing share alone (evidence 6a). The search
  finds the worlds with a passing share other than 1/2, which is the line M6b says the answer holder wrote (C018),
  except `g188`, which it misses because Gu is refuted there through non-circularity (9.2).
- Every search's outcome was fixed before the run (decision 18, as corrected in fix round 1): C1, C2 and R4 by how
  their sets are built, R3 by 9.3's identity, R1 and R2 by G holding in every copying world, the copies of W2 to W4
  in the set and 9.1's hand argument. What was open was R1's and R2's list of worlds where O fails and C1's and
  C2's list of found worlds.
- The guard of N2 is inside the process the search runs in; it is not a boundary against a search written to get
  round it (6.5).
- No at-state call is made, so whether a checker separation is at the world's state or only through the encoding
  is shown only by the pair the refutation was decided at (8.4), which is not the world-state reading of M1.
- The one-edit targets differ from M1 (b)'s seven-edit target; the controls check seven jobs, not the rule.
- The kinds of decision 16 are this specification's; a coarser or finer kind would move worlds between (1) and (2).
  With these kinds the first case's outcomes are those M6b expects; the kinds were chosen knowing that.
- Handing positions instead of ids keeps a world's lines from the search, but the search's output is the same
  either way on this case; the tests show what the search reads, not that it could not have been aimed.
- "None found" is relative to a set an answer holder wrote (C013); every result holds under one reading of item 11
  and one transport; no found world is shown admissible (M6b, "What the test does not show").

## 14. The reading's findings and their answers

The second reader's findings are in the bridge's working folder (`m6b_build/audit.md`), under its own numbers; the
rulings on them are in the same folder (`stage_2.md`). Each row says what was changed.

| Finding | Answer |
|---|---|
| A1 (decision 8 on the named stated worlds gives no tie for G and O or for Gu and O_anch) | Right. The stated worlds of a tie are now a list filed as a `stated_worlds` input before any cell, with the worlds left out and why (decision 8a, a new role, decision 2); `T_GO` leaves out W2, W3, W4, W6, `T_ck` leaves out W2, W3, W4 and Wt. Section 12 item 3 says that M6b's "W2 to W4" cannot give a tie; the report's first lines say each tie was made by leaving out worlds known to separate the pair (8.1, and the opening of this file). 9.1 and 9.2 now state the tie on the list and the separation on the full list |
| A2 (Gl and Gh: the tie, the outcome and decision 19 disagree; X9 is their own family) | Right. Gl and Gh are reported against both their lists, F1 (not compared) and X9 (separated at L0, H0, N), and per language (L2, L3), with no single outcome (decision 19, 8.1 `gl_gh`, 9.4). R5 is no longer a search: X9's worlds are not filed as found or as written by the search, and the report says the tie at one-locus lines was broken by lines the specification added (6.4, section 12 item 10) |
| A3 (the search event reads every cell) | Right. The bits are their own input (role `separation_bits`, a script as writer, reading the set input and the cells); the search event reads the bits input, the set input and the two accounts, and the record refuses anything else (decision 2, 6.2, decision 14); N5 checks the bits input against a recomputation and the search event against the bits input |
| A4 (`checker_cells_of_checks` refuses the checks of several worlds) | Right. The checker bits are taken one world and one configuration at a time, from the two checks of that world's job set (6.2 step 1, decision 12) |
| A5 (the second configuration cannot go through `m3_driver._m2_spec`) | Right. The judgment is an input every compile reads, and the route is M6's `m6_driver.m6_spec`, which passes it (decision 13); each check of the second configuration records the judgment marked as script-stated (`m6_driver.judgment_of`) |
| A6 (M3's runners cannot run a world of the sets) | Right. Decision 9 names three runner functions that take a world statement: `run_x008` and `run_lang1b` in `m6b_driver.py`, and M6's `runner_m6.run_cell` for Gl and Gh; each is filed in a runner input with its files and handed to replay |
| A7 (the clause in the second configuration is NC-3, not NC-2b) | Right; stage 1's expectation was wrong. 9.2 files the clause per configuration (NC-2b in v1, NC-3 in v2 assigned), and `expected_m6b.json` holds it per configuration |
| A8 (the report cannot show `g188`, `g002`, `g119`; `null` means two things) | Right. `classes` sorts every world into `differ`, `same` by verdict and `no_verdict`; `refutations` gives every refuted cell, found or not, with its kind, clause, failed conjuncts and pair (`id`, `e<world>` or `none`); an absent entry means not refuted (8.1, 8.4) |
| A9 (R2's background stated two ways) | Decision 17 is kept (the union of the tie worlds' kinds, under the search's claims and reading); table 8.3 was changed: R2's background is the kinds of W0, W1, W5 and B1 |
| A10 (the set input is not specified) | Decision 6a: value (name, problem, family, worlds with statement digests in order, swept), reads (P6b and every world it names; the record refuses less, decision 2), writer (the build agent, as model); checker cells read `S_ck` as runner cells read their sets (section 5) |
| A11 (N1 misses `__builtins__["open"]`) | Right. N1 now refuses every name, attribute, function and argument name beginning with two underscores other than `__init__`, `__call__`, `__slots__`, and every string constant that is a forbidden name; N6's negative controls include `__builtins__["open"]`, `__loader__.get_data(__file__)` and `"open"` as a string (6.5) |
| B1 (what the reads-nothing-else test shows is narrower) | Right. The search is now handed positions, not ids; the map stays in the driver (6.3). The claim in 6.5 and in the test's name is what the tests show: the search reads its two arguments and nothing else, and with ids replaced by positions those arguments carry nothing of a world's lines; N4 is named as a property of the bit |
| B2 (the explanation of the 75 `pass` worlds where O holds) | Right; 9.1 now says O holds wherever the sign of the organism-level change agrees with that of the change at every generation, which includes a drive weaker than selection against D (`g022` to `g024`) |
| B3 (W6's changes leave out additions M6b's words include) | Right; 2.2 now says W6's set is narrower than M6b's words (`pass De D`, `pass De e`, `pass de d`, `pass de e` left out) and marks it as the specification's own |
| B4 (the search event's accounts are sources for G, O, Ob) | Right; said in section 12 item 7 as a departure from M2 spec decision 12a |
| B5 (on the checker the outcome is fixed before the run) | Right; decision 18 says where an outcome is fixed by how the set is built (C1 and C2 can only be (1) or none found; R4 can only be none found), and 9.2, 9.4 and 13 repeat it |
| C1 (wrong citation for a world's duplicate filing) | Corrected to M2 spec sections 3.5 and 3.6 (2.2, decision 15) |
| C2 (a quotation of NC-2b that is not the kernel's text) | Dropped; 9.2 names the clause and leaves the recorded reason to the report |
| C3 (M2 2.9 names the boundary tag as well as the id) | Corrected (section 12 item 4) |
| C4 (1048 against 1044 calls) | Explained in 9.6: stage 1 ran W1 beside `g074`; the reader did not; the build files 1060 (the 28 stated-world cells) |
| C5 (N5's seq clause checks nothing the record does not) | Dropped from N5 |
| C6 (W6 left out of Gl and Gh's background without a reason) | Decision 17 now takes the whole one-locus list, W0 to W6 and B1, for Gl and Gh's background, and says what W6 and B1 add |

## 15. As built

### 15.1 Commits, in order

1. `b957d97` (13:47:42 +0000): this specification after the reading (section 14), with `make_set.py`, `set_m6b.l2`
   and `expected_m6b.json`, committed before any M6b code was committed (the code was written before; that it was
   not run before is the builder's statement: section 0 item 5).
2. `ff1b978` (13:48:13): the change to `record.py` (decision 2), alone.
3. `c3e3e8d` (13:54:36): `search.py`, `separation.py`, `kinds_m6b.py`, `m6b_driver.py`, `n2_sweep.py` and `test_m6b.py`.
4. This section.

Nothing was brought in and the manifest is unchanged (decision 1).

### 15.2 Choices made while building

- **The runner functions** (decision 9) read the world statement's text with `lang1_m1.parse` (G, O, Ob) or its
  parsed content with `runner_m6.run_cell` (Gl, Gh); the account is parsed from the source text the cell reads, cached
  per text. Their references are `x008_runner_m6b` (`lang1_m1.py`, with `compile_a.py`, `m3_driver.py` and the
  driver as the files it reads) and `lang1b_m6b` (`lang1b.py`, with `lang1.py`, `m3_driver.py` and the driver); Gl and
  Gh use M6's runner reference unchanged and M6's `runner_from_record` on replay. The runner part of a G, O or Ob
  cell is M3's `runner_part`.
- **The checker's verdicts** are read by grouping the checks by job set (one world and one configuration each) and
  calling `retention.checker_cells_of_checks` on each group, so each call has one target (A4). The route is M6's
  `m6_driver.m6_spec`; the compile reference names it (`route: m6_driver.m6_spec`).
- **The bits of a runner search** read only the cells of the claims the search names: R1's bits input reads G's
  `follows` cells and O's cells, not G's other two claims. (As first built no test checked this, section 16, 2.4;
  since fix round 1, N5 checks that the cells read are exactly the set's worlds × the pair × the claims named.)
- **R1, R3 and R4** are computed under reading (i), and the driver asserts that (ii) gives the same verdict pair on
  every world of the set before it files the bits.
- **R4's background**, where the pair has no tie world, is the kinds of every world of its stated list (decision
  17).
- **The refutation fields** carry the counterexample's kind, the clause, the failed conjuncts and the pair. The
  kernel's recorded reason for a clause, which 9.2 marked [reported], is not carried into the report: the cell holds
  only the digest of `details_json`. That part of 9.2 is not built.
- **A smoke parameter**: `build_record(..., only_jobs=[...])` restricted the checker cells to named worlds. It was used
  once, before the test's first run, on 11 worlds; the test never passed it. Taken out in fix round 1 (ruling 7).
- **The record rule of decision 2** is tested on a small record the test builds, with negative controls for a
  search filed by a model, a search that reads a cell, a search that reads no bits, a set that does not read the
  statement it names, and bits that read no set. (As first built the rule accepted the review's ten events, and there
  was no control for a search without a set or for a `stated_worlds` input, section 16, 2.4; fix round 1 changed the
  rule and replaced these controls by the twenty of `expected_m6b.json`, `fix_round_1.record_controls`.)

### 15.3 What the runs showed

- **Run 1 of `test_m6b.py`** (at `c3e3e8d`, `FABLE_SLA_SCALE=2.0`): 32 passed in 652 s. No expectation was changed
  after a run. The record held 5595 events: the 1060 checks agreed with the filed checker table in both
  configurations, including the 3 worlds where both accounts are refuted, with the clause per configuration (A7).
  The replay of the statements and runner cells gave `same` for every row.
- **The whole folder** (`tests/fable_constructor`, after `c3e3e8d`): 229 passed in 2247 s. The record change broke
  nothing in M1 to M6.
- Before the test's first run, the driver was run twice from scratch: the runner part alone, and the checker on 11
  worlds. Both agreed with the filed expectations.

### 15.4 Whether each item of "Done when" is shown

| M6b's "Done when" | Shown? |
|---|---|
| the search has run on the three pairs, each result next to an expectation filed first | yes: R1, R2 (G and O, runner), C1, C2 (Gu and O_anch, checker), R3 (O and Ob), R4 (Gl and Gh on the grid), plus the pair on X9 as a stated list, all beside `expected_m6b.json` (`b957d97`, committed before the code was committed) |
| either outcome completing it | yes: the outcomes are (2) for R1 and R2, (1) for C1 and C2, and none found for R3 and R4. Gl and Gh are reported per language |
| for O and Ob the report says only that none was found | yes: `none_found_in_set`, with the text "none found in the set, swept; leaving (1) beyond it, (3) and (4) open" |
| the reads-nothing-else test passes | as first built, N1 to N6 passed, and they would have passed for a search reading the caller's frames (section 16, 1.1 and 2.3); since fix round 1, only as 6.5 now narrows it: the search as filed caused no refused event in any filed sweep, and the routes tried are stopped |
| a second agent re-runs it | yes: 32 passed in 634.86 s at `03f277b` (section 16, 2.5) |

### 15.5 What the tests do not show

- That the search could not have been aimed. The tests show what `search.py` reads, and that positions carry no lines.
  The driver chooses the set and the order and holds the map from positions to worlds.
- N1 is syntactic. It refuses the names and attributes it lists, every name beginning with two underscores, and the
  listed names as strings. A route that builds a forbidden name at run time from other strings is caught only by N2's
  hook, and only for the events the hook lists. (As first built a route that names nothing forbidden, frame
  attributes, passed N1, and N2's hook saw only R1's sweep, section 16, 2.3; since fix round 1 the frame attributes
  are listed, every filed sweep is guarded, and the guard is still not a boundary, 6.5.)
- The checks are not re-run by the replay, only the statements and runner cells. The checker table rests on the one
  run inside the test, compared with the filed expectations.
- That the one-edit form gives M1 (b)'s verdicts beyond the seven jobs checked.
- Anything about the accounts. Every outcome holds for the sets, runners, target, kinds and stated lists written by an
  answer holder, and three of the six searches (C1, C2, R4) could only come out as they did, given how their sets are
  built (decision 18). (Corrected in fix round 1, section 16, 2.1: all six could only come out as they did; R3 by
  9.3's identity, and R1 and R2 rest on O's verdicts alone; what was open was the list of worlds where O fails.)

## 16. After the review

A second agent re-ran the build at `03f277b` and read it; its findings are in the bridge's working folder
(`m6b_build/review.md`), under its own numbers, with the rulings on them in `m6b_build/fix_round_1.md`. One row per
finding: what was changed and where, or why not.

| Finding | What was done |
|---|---|
| 1.1 (a search reading the record through the caller's frames passed N1 to N6 and the 32 tests) | Right. Every sweep whose result is filed now runs in `guarded_sweep.py`, built on M6's reworked guarded process (fixtures/m6/guarded_apply.py): the hook is made with its allowed events as immutable default arguments and reached by no frame, is installed before `search.py` is loaded by path, and ends the process (exit 97) at the first event it does not allow; what is filed is what that process returns, and the search event names the process, its sha256, its exit code and the events allowed (6.2, decision 14). M6's process fitted with one change: it allows what loading one file by path needs, and nothing at the sweep. N1 lists the frame, generator, coroutine and traceback attributes and bans private names (6.5). The reviewer's search is a control (`guard_controls/search_frames.py`), stopped on every filed search's bits but R1's and R2's, where it behaves and returns the filed result. The claim is cut (6.5, 15.4, the report's first lines): the search as filed, named by its sha256, causes no refused event in any filed sweep, the routes listed are stopped, and a guard inside the same Python process is not a boundary against a search written to get round it |
| 1.2 (the record accepts a search that reads verdicts, or bits of another set) | Right. Decision 2 now states the rule of `8dde297`: the set a search reads is the one its bits read; `handed` is the bits position by position; every found entry is the set's statement at a position whose bit is `True`, unadmitted, and all of them when swept; the payload names what is read; a bits input is a script's, reads one set and cells each on one world of it, every world covered, one bool per world; a statement by a search reads that search and a world it found; a set or stated-worlds input names world statements and reads them; a search reads two accounts, account statements or `account_block` inputs, nothing wider. For G, O and Ob the search reads an `account_block` input per account, not the source (section 12 item 7). The review's ten events and the ruling's further controls are refused, twenty in all (N5) |
| 1.3 (N5 does not recompute the bits from the cells read) | Right. N5 now recomputes the bits from the cells the bits input reads and nothing else, and checks those cells are exactly the set's worlds × the pair × the claims named, and on the checker the configuration named (6.5) |
| 1.4 (things the tests claim that can change unnoticed) | Taken row by row. Every world of every set is checked against 2.1 to 2.3 by code in the test that does not import `make_set.py` (the grid from the index rule on W0's lines, the one-line changes of W5, Wc and W6 from decision 3, the refused change, the four orders). Every entry of `expected_m6b.json` is now read by a test: `runner` (G's three verdicts on every world of `S_GO`, O's counts, O and Ob's, Gl holds and Gh not applicable on the grid, Gl's largest error 0), `set.parsed`, `stated_worlds.*.list` (its name, before the driver's gloss in brackets), `checker_found_O_anch.at_own_edit`, each search's `pair` and `set`, and the checker's `first`. The swapped configurations are caught by N5's check of the configuration of the cells read. Every name N1 lists has a control as a name, an attribute and a string; the guard now allows four events and refuses everything else, and the routes tried are the controls of 6.5. The record's rules for a stated-worlds input and a search without a set have controls. A checker cell whose status is not a verdict (`unsettled`, `error`, `timeout`, `timeout` twice) has a control on a small fixture. The driver's check that readings (i) and (ii) agree stays a guard in the driver, not a test |
| 1.5 (the report's first lines do not say what the milestone does not show) | Right. The notice opens with M6b's own list of what the test does not show and the guard sentence; each search has `fixed_before_run` (8.1) |
| 2.1 (only R1, R2 and R3 can come out more than one way) | Right: R3 is fixed by 9.3's identity, and R1 and R2 rest on O's verdicts alone; so is every outcome, and what was open was the list of worlds where O fails (R1, R2) and the found list (C1, C2). Decision 18, 13 and 15.5 corrected; the report says so per search |
| 2.2 (filed before any code ran) | Right. Section 0 item 5 and 15.1 now say what git shows, with the commit times: expectations committed (`b957d97`, 13:47:42) before the code was committed (`c3e3e8d`, 13:54:36), `ff1b978` (13:48:13) between; that no code was run before is the builder's statement. 15.3's two smoke runs were before the test's first run; git cannot date them against `b957d97` |
| 2.3 (15.4's reads-nothing-else row and 15.5's second bullet) | Right; both narrowed (15.4, 15.5) |
| 2.4 (15.2 on the bits' cells and the record rule's controls) | Right; 15.2 notes both, and N5 and the record's controls now check them |
| 2.5 (15.4, a second agent re-runs it) | Done by the review: 32 passed in 634.86 s at `03f277b`; 15.4 says so |
| 2.6 (`only_jobs`) | Taken out of `build_record` (ruling 7); 15.2 says so |
| 2.7 (the clause and the kernel's reason) | Confirmed; nothing to change: 15.2 already says the report carries the clause and failed conjuncts and not the kernel's reason |
| Wording 1 (N2's hook described as refusing `object.__getattr__` on a frame or code object) | N2 is rewritten for the new process and says what the code does: an allow-list of four events; everything else, `object.__getattr__` on any object included, ends the process |
| Wording 2 (N5's "from the cells it reads") | The test was changed to match the words (1.3) |
| Wording 3 (`is_account` counts any source and any variant input) | Decision 2 says so of the first rule, and states the rule that replaced it for a search |
| Wording 4 (9.1, 9.4, 9.5 values no test read) | Asserted now (1.4); `_sources`' "every asserted value is in expected_m6b.json" now holds both ways, but for two entries of the round's key (`guard.filed_sweeps`, `o_anch_direction`) that describe in words what a test checks |
| Wording 5 (the L1 source holds F1's worlds, the left-out ones included) | Section 12 item 7 says so, and that the search now reads account blocks |

**The failure of a combined run** (fix round 1's message). In a run of `test_m6.py` and `test_m6b.py` in one process,
`test_found_O_anch_direction` failed once with "a counterexample with no direction". That test read each found
world's O_anch cell's *first* result, while every other reading of a checker cell goes through `effective_status`
or `cells.effective`, which read a re-run where the first call timed out. A first call that timed out (the kernel's
time limit, the more likely under the load of two tests in one process) has no counterexample, though its re-run
does. That is the one thing found that can move between runs; it was not reproduced. The dependence is removed: the
test reads through the re-run, and the report lists every cell read through a re-run (`read_through_rerun`). A cell
that timed out twice has no verdict and is filed as what it is, a `timeout`, which `classes.no_verdict` counts; the
test then fails on the classes, saying which cell.


## 17. As built in fix round 1

### 17.1 Commits, in order

1. `695a0c1` (2026-12-17 16:23:56 +0000): the round's expectations (`expected_m6b.json`, key `fix_round_1`) and the
   guard controls (`guard_controls/`), filed after run 1 of stage 2 and the review and before the round's code.
2. `8dde297`: the change to `record.py` (decision 2, since fix round 1), alone; the tests of M3 to M6 run after it.
3. `0f296d3` (17:12:04): `guarded_sweep.py` (replacing `n2_sweep.py`, removed), `m6b_driver.py` and `test_m6b.py`.
   `search.py` and `separation.py` are unchanged.
4. This section and sections 0, 1, 6.2, 6.5, 7, 8.1, 8.2, 9.5, 12, 13, 15 and 16 as corrected.

### 17.2 Choices made while building

- **The guarded process** is M6's, cut to a sweep: it imports what it needs (`__future__`, `importlib.util`, `json`,
  `os`, `sys`) before the hook, reads the request, installs the hook, then loads `search.py` by path. It allows
  `open` of the search's file or its cached bytecode, `compile`, `exec` of code with that file name and
  `marshal.loads`; nothing else, at load or during the sweep. A sweep may therefore open its own source again; that
  is allowed because loading needs it, and it gives the search nothing it does not hold.
- **The account block** is filed by the driver as a script: the L1 or L1b parser's block text for the account, which
  the record checks is in the source's text, opens with `account <id>` and is one block. `search.py` is unchanged, so
  every search event names the same sha256 as stage 2's.
- **N1 allows one private name**, `_bits`, `Differ`'s slot, and bans every other name beginning with one underscore.
- **The stated lists' names.** `expected_m6b.json` files `T_gl1`'s list as `F1` and `T_gl2`'s as `X9`; the driver
  files `F1 (one-locus lines)` and `X9 (the family the claims are stated over)`. The test reads the name and allows a
  gloss in brackets after it. This was a value no test read before the round (section 16, wording 4).
- **The guard controls' events** were read from a trial run of the controls against the new guarded process, before
  `695a0c1`; `expected_m6b.json` says so.

### 17.3 What the runs showed

- **M3 to M6 after `8dde297`**: 120 passed in 1218.63 s.
- **Run 1 of the round** (the code of `0f296d3` before two test lines were corrected): 82 passed, 2 failed in 640 s.
  Both failures were faults of the new test, not of an expectation or of the code: the stated list's name was read
  by cutting at `" ("`, which cuts `M1 (b) jobs`; and a set was popped inside a generator, once per line. Both were
  corrected before the commit. No expectation was changed.
- **Run 2 of the round** (at `0f296d3`, `FABLE_SLA_SCALE=2.0`): 84 passed in 608 s. The record held 5598 events (stage
  2's 5595 and the three account blocks). One checker cell (`g118`, `strengthened_v1/pos`, Gu) timed out at its first
  call and was read through its re-run, `certified`; the report lists it under `read_through_rerun`. In run 1 of the
  round no cell was. So a first call's result does move between runs, which is what the combined run's failure needed.
- **The whole folder**: see 17.4.

### 17.4 The whole folder

`tests/fable_constructor` at `0f296d3`, in one process (so `test_m6.py` and `test_m6b.py` together, the run in
which the direction test once failed): 285 passed in 1615.52 s.

### 17.5 What the round does not show

- That no route round the guard exists. The guard is inside the process the search runs in; the routes tried are
  the eight controls; CPython does not audit `f_back` or `f_locals`, and an import of a module already loaded raises
  no event. A search that reaches a frame in the guarded process finds the request and the process's own names.
- That the search could not have been aimed. The driver still chooses the set and the order and holds the map from
  positions to worlds; the record now says, and refuses otherwise, that the search was handed the bits of the cells
  over its set, position by position.
- That a cell timed out twice would leave the found lists as filed: such a cell has no verdict, and the test would
  fail on the classes. No cell timed out twice in the round's runs.
