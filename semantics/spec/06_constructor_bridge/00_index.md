---
title: "Constructor bridge: index of the proposal"
created: 2026-12-16
status: draft
method: "LLM-assisted. Written by the orchestrating session from the other files of this folder, the reports of the audit rounds, the report and review of the build of milestone M1, and the log of their cost. It records the state of the work. It decides nothing, and the repository owner has not reviewed it."
ledger: "semantics/spec/04_decision_brief.md (section 8, last subsection)"
text: "semantics/claude_fable_semantics.md (not edited)"
layer: semantics (proposal for a constructor above the checker; see ADR-0005)
---

# Constructor bridge: index of the proposal

Nothing in this folder edits the canonical text, a spec, the kernel or the checker's tests. One milestone, M1,
has been built at the owner's instruction, as a test fixture under `tests/fable_constructor/` (section 2a),
and M2, a specification with a parse script for test use, has been written and audited (section 2b). From
M3 on the milestones add code outside the tests, in a new package `src/fable_constructor/`; section 2c says
which of them are built and which have been re-run and reviewed by a second agent. Nothing in it is approved until the owner says so.

## 1. What this folder is

The owner asked for "a strong theory that builds the bridge between the semantics and an actual constructor",
with "clear buildable milestones" that an agent can in fact build, and then for revision and audit cycles on
it "until the revisions become pedantic". The constructor is the layer above the checker: it
takes a problem and helps produce and vary candidate accounts, which the checker then judges.

| File | What it holds |
|---|---|
| `01_bridge_theory.md` | The theory: what the semantics gives a constructor, the six parts of one, why recombination does not make a part, what the semantics does not state and a constructor needs (candidates S-1, S-2, S-3, S-5, S-6), what is not known, what cuts against the theory, and twelve decisions that are the owner's (its section 9). |
| `02_milestones.md` | Eleven milestones, M1 to M10 with M6b after M6, each with what the harness already has of it, what is built, a test, what it leaves out, and what shows an agent can do it; the table of files that have to be brought into the repository first; the proposal for a first case. |
| `03_evidence_from_build_sessions.md` | What the other two files rest on: the sixteen build sessions of 2026-12-16 and the trials run during the audit rounds (its sections 6 to 6d), and a table of which claim rests on what (its section 7). |
| `04_m1_fixture_specification.md` | The specification M1 was built from: eighteen decisions that M1's text leaves open (the one target, what each cell carries, the readings of a failure at a world's state, timeouts, what fails the test), written by the building agent before any run and revised once after a second agent's review. |
| `05_m2_language_and_record_specification.md` | M2: the specification of the constructor's statement language and of its record (events, identity by digests, replay and vary), with the decisions M2's text says it must settle and, in its section 9, an answer to each finding of the two audits. The record itself is M3's to build from it. |
| `06_m3_record_as_built.md` | M3: the choices made in building the record, what the runs showed, what the tests do not show, and where the build goes beyond or against the M2 specification. |
| `07_m4_grain_span_and_origin_specification.md` | M4's specification (grain and span lines, two-locus worlds, the origin of a runner claim), with the reader's findings answered and an "As built" section once it is built. |
| `08_m5_retention_specification.md` | M5's specification (the text's `Pres(F)` over checker cells, the runner relation, the report), likewise. |

## 2. How it was checked

One agent drafted and revised; every round was read by agents who had not seen the proposal before, each with
one job. The jobs were: the proposal against the canonical text, the specs and the code; the proposal against
the record of the build sessions, re-running what it cites; an attempt to build the first milestones from the
document alone (rounds 2 and 4); and a reading of two versions of a passage by readers given no context
(round 3). A finding was counted when it changed a claim or what gets built.

| Round | Readers' jobs | Findings that change a claim or a build |
|---|---|---|
| 1 | text and code; evidence | 29 |
| 2 | trial build of M1 and M5; text and code | 39 |
| 3 | evidence; two versions of a passage read apart | 14 |
| 4 | trial build of M1 and M5; text and code | 32 |
| 5 | text and code; evidence | 23 |
| 6 | text and code; evidence | 15 |
| 7 | the passages changed in revision 6 only | 5 |
| 8 | the passages changed in revision 8 only (the owner's answers and two changes) | 18 |
| 9 | the passages changed in revision 10 only (two further answers from the owner) | 8 |

The fifth revision was a consolidation: statements that had been rewritten in most rounds left the theory, runs
and counts moved to the evidence file, and the milestones were set to measure and report under stated readings
where the text does not fix one. The sixth and seventh revisions were corrections only. The seventh revision
was checked against its diff by the orchestrating session and was not read by a further agent.

On 2026-12-17 the owner answered two of the decisions (natural selection is the first case; the constructor is
for candidates, with credited construction later) and said of two changes put to them: "Work those two changes
into the proposal now". The eighth revision wrote them in: a search for a world that separates two accounts
that tie (theory section 4.4a, milestone M6b), and a narrower rule on inputs (theory section 4.3: the machine
or the model may propose any input, the record says who wrote it, each is fixed before the run that reads it,
and only the admission of a world as evidence is kept outside the machine). A reader of the changed passages
found 18 points, most of them that M6b could not be built as written; the ninth revision corrected them and was
checked against its diff by the orchestrating session, not by a further agent. M6b has not been built in
trial, and the owner has not reviewed the wording of either change.

The owner then answered the two readings that revision had marked as the proposal's own: "background" in a tie
means the background stated for the target, and "more distinctive variations" means both the worlds and the
accounts, "But only if the verifiers output can be used as evidence or refuting competing explanations". The
tenth revision wrote these in (four reasons for a tie in theory section 4.4a and M6b; operators recorded as
blind or directed in section 4.4 and M6). A reader found 8 points, and the eleventh revision corrected them and
was checked against its diff by the orchestrating session. The owner's condition can be read two ways, both set
out in section 4.4 and put to the owner in section 9, item 8; no directed operator is built until that is
settled.

The trial build of round 4 passed the tests the proposal then stated for M1 (98 assertions) and M5 (35
assertions), and a second agent re-ran it with identical cells. The text of M1 and M5 has been revised since,
and the clauses added since have not been built; each milestone lists them under "Shown doable by".

The readers' reports, the revision notes and the trial builds are working material kept outside the tracked
repository. The files a milestone needs from there are listed, with their sha256 prefixes, in the table "What
has to be brought in first" of `02_milestones.md`; bringing them in is for the owner to approve. The files
M1's rows list were brought in on 2026-12-17 (section 2a); the files listed for other milestones were not.

## 2a. Milestone M1 as built (2026-12-17)

The owner said: "Then finish milestone one." That was read as the owner's word to build M1 and to copy in the
files its rows list (ledger, same subsection). One agent built it; a second agent, which had not seen the
build, re-ran it and reviewed it against M1's text; the first agent then made the fixes; the orchestrating
session ran the test and the check below itself.

- **Where it is.** `tests/fable_constructor/`: 21 files copied in unchanged from the build sessions and the
  trial rounds, with their full sha256 in `fixtures/MANIFEST.json` and a test that asserts them; the fixture
  code and inputs under `fixtures/m1/`; the run of record under `fixtures/m1/report/`. It uses the checker as
  it stands (`src/fable_harness`, whose commit the fixture pins) and changes nothing in it. Run it with
  `FABLE_SLA_SCALE=2.0 PYTHONPATH=src .venv/bin/python -m pytest tests/fable_constructor -q -p no:cacheprovider`.
- **What the run of record shows.** 51 tests pass; 3,431 comparisons with the filed expectations, none
  differing; 862 calls to the checker, no timeout, about 140 seconds. In compile (a), session X008's own
  compile, the checker's cells are X008's: under `strengthened_v1` the gene-level account is certified in W1
  to W5 and the organism-level account is certified in W1 and W5 and refuted in W2 to W4; under
  `strengthened_v2` with no assignment all ten are refuted on `NonCircular`. In compile (b), one target serves
  eight worlds and nine accounts (the gene-level account and eight variants of the organism-level one): the
  gene-level account is certified in all seven jobs, the anchored variant is certified in W1, W5 and Wc and refuted in W2, W3, W4 and Wt, and the
  other seven variants are refuted in all seven jobs at the identity pair. Asked at each world's own state,
  the gene-level account's `F1` holds in all eight worlds and every organism-level variant's fails in W2, W3,
  W4 and Wt and holds in W0, W1, W5 and Wc; on W0 to W5 this agrees with the runner's verdicts.
- **The readings of a failure at a world's state**, over the 53 cells of a mode whose `F1` is false: the
  reported witness is that world's state in 0 cells reading both sides and in 7 reading the model side only
  (the evidence file's "0 to 7" is these two readings); the reported pair's own world gives a failure in 4;
  some pair of the contract that is a world's state gives one in 32.
- **What the build found wrong in this folder.** `03_evidence_from_build_sessions.md`, section 6b, says the
  positivity bound changes no verdict or witness. It changes no verdict, and it does change the identity-pair
  witness of four variants (S1d, S1e, far, B9). The sentence is not yet corrected; it goes into the next
  revision. The first specification also gave a false reason for leaving two readings out of compile (a);
  the review found it and the specification now asks them.
- **How the test was checked.** The second agent's re-run gave the same cells (2,290 records, none differing),
  and so did the orchestrating session's run after the fixes (every field but the timings). The review found
  that the first test compared only part of each cell: 5 of 15 single changes to the output went unnoticed.
  Every field of every checker cell is now compared with values taken from the run of record. Those values
  are marked as taken after the run, not predicted before it; they guard against change. All 15 changes, and
  three timeout cases, now behave as they should.
- **What it does not show.** No world of the fixture is admitted as evidence (every input's acceptor is
  `null`), so under the first reading of the owner's condition (theory section 4.4) no cell yet counts as
  evidence. The worlds that separate the two accounts were written by sessions that held the gene-level
  theory. M1 builds no part of the constructor: it fixes the ground the later milestones are tested on.

## 2b. Milestone M2 as written and audited (2026-12-17)

The owner said: "Continue without revising. See what happens". That was read as going on with the milestones
in order, with the three files of the proposal left as they stand; where the owner's later answers differ from
their text (the second reading of which verdicts may steer variation; nothing that observes), the builder was
told the answers and the specification says which it followed.

- **What it is.** `05_m2_language_and_record_specification.md`, and under `tests/fable_constructor/` a parse
  script, a compile of `update:` and `transport:` lines, fixtures and a test (`fixtures/m2/`, `test_m2.py`).
  The script parses the problems, worlds and accounts M2 lists, refuses the ones M2 says to refuse and
  eighteen ill-formed blocks, each filed before the script that reads it ran (the second file of them after
  the audit), and compiles the gene-level account and the eight variants of
  the organism-level account to the specs M1's compile (b) builds: all 378 one-target specs and all 432
  at-state specs match whole, apart from the candidate's id and the boundary tag, which M2's compile states and
  M1 left to the loader. 16 tests; the folder's 67 pass.
- **The audit.** Two agents read the first specification working apart, one against the proposal, the specs
  and the code, the other as the agent who would build M3 from it. They reported 35 points that change what
  gets built (some found by both), 20 that change a claim and 11 of wording. The weightiest: two of M3's five
  clauses could not be built from it (M1 kept no log to replay, and the record had no place for the runner's
  cells, the calls at a world's state, or built IR); the variable it recorded for timeouts decides none (the
  resource caps passed to the checker do); its rule on loader defaults refused its own compile; and the parse
  script accepted blocks the grammar refuses. The builder answered every finding; section 9 of the
  specification has a row for each. The answers were checked by the orchestrating session for completeness
  and by re-running the tests, and were not read by a further agent; M3's builder is the next reader.
- **What it settles that the proposal left open, as the specification's own choice** where the choice is the
  owner's by theory section 9: no default boundary tag; a family of variants is fixed before any check that
  reads it; refusals give a reason and no repair hint; a world's admission is a field only a person writes;
  every world a search or a model writes is marked a conjecture, and the mark stays after admission.
- **For the next revision of the proposal** (not made, by the owner's instruction): M3's clause (a) should say
  M1's runs are made again with the record on and that record replayed; M3 cites `ReplayLogEntry` at the wrong
  file; M3's clause (e) covers the witnesses' `check_account` calls only; M2's "lines for G and O" against the
  refusal of their menu forms; the theory's "or an observation on file".
- **A fault found later and fixed (2026-12-18).** An outside model, working on a search job built on this
  folder's code, reported that the compile accepted an update whose divisor itself divides by a primitive
  (`/(1/share(g,R))`). The code negated the power on the right operand of a division, so the nested division
  compiled as a product, and the checker certified an account that the runner reports as undefined at the same
  worlds. The orchestrating session reproduced the lead on the code as it stood (certified under two of three
  settings of the restatement judgment) before routing it. Specification section 2.5 already said the compile
  divides by integer subexpressions only; the code now refuses any division whose right operand holds a call,
  at any depth (`update_not_compiled`), with tests that failed before the change (eight of the 33 now in
  `test_m2.py`), and section 9.3 of the specification records it. No filed update has a primitive in a
  divisor, so no expected value, report or figure changes. The compile file's digest is on the 406 compile
  events of M8's filed record; a replay of that record on the current tree already read `other version`
  throughout, because its driver changed after the run, and section 9.3 says what the byte change alone does
  at the commit where the record was made. The orchestrating session ran the tests of M2, M3, M6, M6b, M8 and
  the record schema at the fix (33, 29, 25, 86, 40 and 41 passed). Two further leads from the same return are
  kept and not yet checked: survival is capped at 1 in the compile and not in the world language, and the
  answer port has no bound. [Marr:A]

## 2c. Milestones from M3 on (2026-12-17 onward)

The owner said: "That's fine. Keep going. No need to consult me. Finish build first, look at what's missing,
ask good questions, then start again." So the milestones are built in order without stopping for the owner,
and each specification states the choices it is written under where a choice is the owner's. Each milestone
runs the same way: the builder writes its specification and stops; a second agent reads it; the builder
answers each finding and builds; another agent re-runs the tests and reads the build; the builder fixes. The
branch is pushed as work lands, so the remote can hold a milestone that is built and not yet reviewed; the
table says which.

| Milestone | State | Where |
|---|---|---|
| M3, the record with replay and vary | built; re-run and reviewed by a second agent; fixes made; tests run by the orchestrating session | `src/fable_constructor/`, `tests/fable_constructor/test_m3.py`, `06_m3_record_as_built.md` |
| M4, grain and span lines, two-locus worlds, the origin of a runner claim | built; re-run and reviewed by a second agent; fixes made; tests run by the orchestrating session | `07_m4_grain_span_and_origin_specification.md`, `src/fable_constructor/origin.py`, `tests/fable_constructor/fixtures/m4/`, `test_m4.py` |
| M5, retention | built; re-run and reviewed by a second agent; fixes made; tests run by the orchestrating session | `08_m5_retention_specification.md`, `src/fable_constructor/retention.py`, `tests/fable_constructor/fixtures/m5/`, `test_m5.py` |
| M6, operators | built; re-run and reviewed by a second agent; fixes made; test run by the orchestrating session | `09_m6_operators_specification.md`, `src/fable_constructor/variation.py`, `applier.py`, `tests/fable_constructor/fixtures/m6/`, `test_m6.py` |
| M6b, the search for a separating world | built; re-run and reviewed by a second agent; fixes made; test run by the orchestrating session | `10_m6b_separating_world_search_specification.md`, `src/fable_constructor/search.py`, `separation.py`, `tests/fable_constructor/fixtures/m6b/`, `test_m6b.py` |
| M7, how much of a claim the checker can settle | built; re-run and reviewed by a second agent; fixes made; test run by the orchestrating session | `11_m7_checker_share_specification.md`, `src/fable_constructor/footprint.py`, `tests/fable_constructor/fixtures/m7/`, `fixtures/brought_in/x010/`, `test_m7.py` |
| M8, the parser sheet | built; re-run and reviewed by a second agent; fixes made; test run by the orchestrating session | `12_m8_parser_sheet_specification.md`, `tests/fable_constructor/fixtures/m8/` (the sheet, the quoting script, the driver, the two replies, the run of record), `test_m8.py` |
| M9, world lines for the sealed problem | built; re-run and reviewed by a second agent; fixes made; test run by the orchestrating session | `13_m9_world_lines_specification.md`, `src/fable_constructor/draws.py`, `tests/fable_constructor/fixtures/m9/`, `fixtures/brought_in/x005/` (the generator and its mechanism file only), `test_m9.py` |
| M10, a measured run on a sealed problem | built and run (main arm, outside arm, opening, closing phase); re-run and read twice by a second agent; fixes made; test run by the orchestrating session | `14_m10_measured_run_specification.md`, `src/fable_constructor/seal.py`, `fit.py`, `tests/fable_constructor/fixtures/m10/` (the sheets, requests, replies, readers' worlds, record, opened world and reports; `report/closing.txt` is the closing report), `test_m10.py` |
| Second pass, first item: the record's rules as a schema with a checker | built; specification read by a second agent; build re-run and reviewed by another; fixes made; tests run by the orchestrating session | `15_record_schema_specification.md`, `src/fable_constructor/schema.py`, `logcheck.py`, `tests/fable_constructor/test_record_schema.py`, `conforms.py`, `raw_writer.py`, `fixtures/record_schema/` |

**M3.** M1's runs were made again with the record on (about 1,900 events: every source, statement, input,
compile, check and runner cell, each with its writer), and a replay of that record gave the same result for
all of them; the tables rebuilt from the record equal M1's run of record in every field compared, except one
mark on four cells, which is the first of two findings against the M2 specification (its textual rule for a
cell that is no receipt gives another value than M1 stored for the organism-level account in W1 and W5 of
compile (a); and its rule on loader defaults fires for all twenty of compile (a)'s specs). Adding a world to
the target and running *vary* added the new cells and changed no earlier event; an event without a writer is
refused; an edit to an earlier event is refused; the checker's seven Derivation 10 witness calls replay to
their verdicts. The second agent's re-run agreed, and it found eight points where the build was weaker than
the specification says, chiefly that replay read its inputs from disk and compared digests where it should
have re-checked the stored content, and that a check could be filed by any writer. They are fixed, and its own
scripts now show each change it had made unnoticed being refused or coming out `different` on replay, with one
exception that the as-built file
states: dropping the last events and rewriting the head file is not detected, because no record is committed.
In a clean checkout the folder gives 73 passed and 21 skipped (the skipped ones compare the copied-in files
with their sources, which are working material outside the repository); it takes about seventeen minutes.

**M4.** The statement language gained lines for a second locus, for the stretch an account is about and for
its span, and a claim that predicts the next state. From statements in that language the two-locus runner
reproduces the table of the earlier trial it was specified against in all 30 cells (failure counts and first
failures in every cell; largest errors to three figures in the cells with a failure, and at most 1e-12 in the
others), and its populations equal that trial's bit for bit. Each
runner claim carries marks of where its quantity comes from (the run's own state; the unit the runner passes on
whole). The second agent's re-run agreed on every figure the milestone asks for and found eight points where
the tests were weaker than they looked; they are fixed, and the changes it had made unnoticed are now caught.
Three things stand as written and go to the owner's questions: the mark for a claim that only repeats the
world's own lines is decided by the claim's text, so the same claim spelled another way is not marked (fixtures
now show this); an empty set of marks does not show that a pass adds detail; and ten cells take different marks
under two readings of "the unit the runner transmits", reported under each.

**M5.** Retention is computed two ways and the two are never merged: the text's `Pres(F)`, by the rule of
spec 03 in Clingo with a twin in plain Python, over the checker's cells for six configurations and nine
families of variants; and the constructor's runner relation over the runner's cells, under both readings of a
claim that does not apply and both orders between a failure and a world that cannot be compared (the theory
fixes neither, so each is computed against a table filed first and none is called the answer). The witness
W4-04 comes out as spec 03 expects, with eight boundary pairs when they are counted per job and ten under the
rule read literally. The second agent's own recomputation from the raw record agreed with every filed value it
sampled; it found one fault (a solve that ran out of time was reported as a failed result; fixed) and seven
places where tests compared counts and not contents (fixed). What stands and is said in the as-built section:
the Clingo program and its twin are one reading of the rule written twice, so the twin catches a slip of
encoding and not a shared misreading; no real run has had an undecided checker cell or a timed-out solve, so
those rows are exercised only by hand-made tables; the pair families were filed after the verdicts they are
computed over. In a clean checkout at this point the folder gives 147 passed and 26 skipped (the skipped ones
compare copied-in files with working material outside the repository) in about twenty-three minutes.

**M6.** The language gained drive at a two-locus world and an `options` block, and six blind operators (cross,
drop, mirror, stretch, span, transport) now vary filed accounts; a directed operator is specified and has no
body. From the first case's accounts they give 110 outputs: 46 members (40 of them with runner verdicts), 32
duplicates of an account already on file and 32 refusals, in nine groups of members no world on file tells
apart. No starting account is accommodated at the three contrary worlds stated. The second agent's own
recomputation agreed with every filed figure it sampled, and it got past the test that the operators read no
verdict: a module of its own passed all six checks while reading every expected verdict from disk, by changing
the guard's state from inside. After the fix round the guard keeps no state the guarded code can reach, is in
place before the operators are imported and ends the process at the first event it does not allow; the
reviewer's module and five other routes are controls the test expects to be stopped. What stands and is said
in the specification's opening: a guard inside the same Python process is not a boundary against an operator
written to get round it, so the test shows that the operators as filed cause no refused event, and no more;
the meaning of `share` at a stretch grain in a drive world decides whether one of the contrary worlds is
contrary at all, and is reported under both meanings; the contrary world L0 was designated after its results
were known.

**M6b.** A search now runs over a set of worlds filed first and is handed, for each position in the set, only
whether the two accounts' verdicts differ there; the worlds it finds are filed as conjectures of the search,
unadmitted. On the first case it finds 89 worlds where the runner separates the gene-level and the
organism-level account, and 165 where the checker separates their checker forms, in both configurations tried;
it finds none for the organism-level account and its restatement. Every one of these outcomes was fixed before
the run, because each tie was made by leaving out worlds the writer knew to separate the pair, or (for the
organism-level account and its restatement) holds by an identity of the runner in every copying world; only the lists
of worlds were open. The second agent's own recomputation agreed with the filed figures, and it showed three
weaknesses: a search of its own that read the caller's frames passed every check; the record's rule for a
search accepted ten events it should refuse; and the test that the bits come from the cells did not recompute
them. After the fix round every filed sweep runs in a guarded process that ends at the first event it does not
allow (the reviewer's search and seven other routes are controls the test expects to be stopped; on the bits of
two of the filed searches the reviewer's search behaves, returns the filed result and is not stopped), the record
refuses the ten events and ten further controls, the bits are recomputed from the cells the record says were
read, and each world of the set is checked against the set's definition by code that does not share the
generator. The second agent did not re-run after the fixes; the orchestrating session ran the test (84
passed). What stands: a guard inside the same Python process is not a boundary; and a checker call's first
result is not stable between runs on this machine (one cell timed out on its first call in one run and settled
on the re-run), so cells are read through the re-run and the report lists the cells that were.

**M7.** The thirty checks of the earlier two-locus trial (three accounts in ten worlds) are written again in
the constructor's form and run through the present checker under four alternatives (the main form under two
bounds, the contract's pairs in the other order, a base that is a world's own state, and the trial's own form
of the gene-level mean), with the anchor lists a model stated and the lists
the footprint rule gives under two readings: 270 cells, 120 further calls at a state, and the trial's own
thirty as a control. Each cell that settles reports its verdict, the pair it was decided at and what it turned on. The
first result is a negative one. Where the coarse part of the gene-level mean has to answer for several fine
parts at once, the checker returns no verdict at these caps: 38 cells of 38 time out in every run on hand,
and all twenty of the first alternative's again at three times the cap. The second agent's re-run failed one
test (a control cell timed out on both calls where only one outcome was allowed) and its reading changed what
the milestone can be said to show. The trial's own "certified" for that account is a check of a relation
against a copy of itself that the trial added to its target, which is another question; the same encoding
with the anchors on the step itself is refuted at a point the model's own organization excludes in six worlds
and times out in the other four. Ten refutations of one variant are at points off the simplex and say nothing
about the account; they are reported apart and every count is given with and without them. No test had fixed
the compiled rows: ten changes to the compile passed unnoticed. After the fix round each cell files the one
outcome it must have if it settles, and a cell that times out passes and is listed first in the report (five
cells have moved between a timeout and a settled outcome across the runs on hand, so widening an expectation
after each run did not converge); what the run of record showed is asserted over its stored cells; every
compiled relation is compared with the trial's text by code that does not share the compile; the records of
the second run, the long-cap run and the third run are kept and the stored cells are derived from them again; and the 24 changes the reviewer made are all
noticed. The second agent did not re-run after the fixes; the orchestrating session ran the test in a clean
checkout (34 passed in fifty-five minutes; 50 of 270 cells timed out, the same 50 as in the builder's last
run; every main and at-state outcome equalled that run's, two control cells that had timed out there settled,
and one cell differed from the pinned run). What stands: the timeouts are this machine's at these caps,
and nothing shows that a longer cap would not settle them; no cell of the many-to-one form has ever settled,
so the outcome filed for it has never been tested; a live run in which every cell timed out would pass; 52 of
the counts filed before the first run did not hold and were regenerated; no person stated a transport, and
for two of the three accounts the stated lists equal the rule's; the one-to-one claims that do settle are
refuted at a pair off the world's own state, so in most cells only one of the first milestone's three
readings carries information. [Marr:A]

**M8.** A sheet hands a reader four short texts and the description of the statement language and asks for
what the texts say, as statements, each line quoting its words; a script lists the units of the texts that no
line quotes. Two readers were started by the orchestrating session with no tools, an empty system prompt and
the sheet (less its final line break) as the one message, after the expectations had been committed. Both replies parse whole (6 and 12
blocks, nothing refused), every unit is quoted under both readings of the quoting rule, and the runner, the
checker route (for the one reader account that carries an update and a transport) and the retention step of
M5 were run on each reader's accounts. What the replies show is narrow, and the report's opening says so:
three of the four texts are the answer holder's, the readers bring their own knowledge of the case, the
sheet's terms lead to the earlier trial's quantity, and no one has judged whether a reader's account restates
another's. Every gene-level account a reader wrote behaves as the trial's gene-level account does on the
pool, and its holding cells carry the mark of a claim that repeats the world's own lines; one reader's
gene-level quantity is the trial's own expression and the two readers' organism-level expressions are the
same as the parser normalises them. Four of the five guesses filed before the readers ran did not hold. The
second agent's re-run passed and its own recomputation of every runner cell, quotation and table agreed with
the stored run; it found that one comparison still counted claims where it should compare quantities (so the
report said no expression matched any other), that under one reading of the retention step every account of
both replies is "not comparable" in every world for any reply written one claim to a one-world family, that
fourteen changes to the report or the code passed the tests unnoticed, and that the write-up misreported a
checker cell that had timed out once. After the fix round the two comparisons are reported under both rules
(the second written after the replies had been read and the run of record on them seen), the as-written tables under two rules for a claim
outside its family with neither asserted, the report is derived again from the stored record by a test, the
run of record was made once more, and every change the reviewer had made is noticed. The second agent did
not re-run after the fixes; the orchestrating session ran the test (39 passed, with M2's 17). What stands:
M8 shows that the route runs on a reader's words, and nothing about a reader finding an account; which rule
an as-written table should use is the owner's; the sheet's own example carries the run length of the trial's
worlds, and one reader wrote it; the client that starts a reader adds context the session cannot see; the
description of what each reader wrote is a model's prose; and M8 changed two earlier parsers' behaviour or
version (a family restated with other worlds is now refused). [Marr:A]

**M9.** The statement language gains the lines a sexed world needs: two sexes, units passed on by each parent
in unequal numbers and with unequal chances, a factor carried in the egg, and a yearly series. A reader, an
exact law of the young of a pair, a yearly series in binary64 and a way of drawing records were built for it,
and the generator of the earlier blind-proposer bench was brought in (its two code files only, by digest) to
stand on the other side: for three worlds, sixty records drawn from the world as written here and sixty from
the generator at the parameters the reader derives are summarised alike and compared within a tolerance filed
first. All three match (the largest difference is about two thirds of a tolerance); four control worlds that
differ in what is passed on do not, three of them by sixteen to twenty-one tolerances and one, made to sit near
the line, by 1.4. The specification's opening says what this does not show: for any change of a world's values
the match is decided by the yearly series, which has no noise, and the draws test the way of drawing and the
one pair of worlds the series cannot tell apart; both sides read one parse; every world was written by an agent
that had read the generator, so a match says nothing about anyone writing such a world without it; and the
generator's instances are drawn at seeds chosen here, not the bench's own two, whose parameters are its answer
key and stay outside the repository. The second agent's re-run passed, and its own reader, law, series,
tolerances and draws, written from the specification's text, agreed with the build everywhere; but seven of
the twenty changes it made to copies of the code passed the tests unnoticed (a comparison rule ten times
looser, a replay that compared nothing, a runner that ignored part of the egg factor that M10 relies on), the
only test tying two worlds to the generator's own instances was an expectation the reader itself had filed,
no draw could show whether parents are weighted by their survival, and the record accepted a draw whose side
contradicted what it read. After the fix round the comparison rule and the summary routine are held by cases
worked by hand, the generator's own instance routine is run and compared, the second agent's law is kept as
an independent implementation and compared with the runner on fourteen worlds (the shapes M10 calls among
them), a world whose survival differs within a kind shows the weighting by a cross worked by hand, replay is
shown to fail on a changed draw and runs from the record file alone, the record binds a draw's side to its
source, and all twenty changes are noticed. The second agent did not re-run after the fixes; the orchestrating
session ran the test in a clean checkout (36 passed). The same round corrected three specifications (M2's,
M6b's and M9's) that had put a sentence in quotation marks as the owner's which is the orchestrating session's
reading of the owner's answer; the mistake began in that session's brief. What stands: the tolerance rule is
the specification's own and by theory section 9 the owner's; the draws under other interpreter versions are
the second agent's check, held by no test; a comparison of two world-side sets may read any world's tolerance;
and M9 gives no way to keep a world statement from a reader of the record, which is M10's to specify. [Marr:A]

**M10.** One run on one sealed problem. A session with no tools wrote a hidden world in M9's lines from a
sheet; the world was kept in a folder outside the repository under a commitment filed here, and opened only
after every statement of the first phase was filed. Proposers with no tools were shown records drawn from the
world and no statement, could ask for further records through a rule, and wrote their accounts in their own
words over two rounds; readers turned those words into world statements on M8's kind of sheet; numbers the
words did not give were filled from the first records; M6's operators were run on the results; and everything
was tested on record sets held out from every source, under a criterion named before any reply from a table of
fixture worlds. The specification was read before the build (19 points that change the build or the run).
The main arm (four proposers, sessions of the same model family as everything else here) gave 26 reader
worlds, 36 fills and 42 operator outputs, 104 accounts in all; under the criterion named, 18 were kept, no
operator output among them, and all 18 state one mechanism. An outside arm, whose proposers were sessions of
an outside model service, gave 70 accounts with 4 kept under the same criterion; its statements were filed
after the held-out sets were in the repository, so it is reported beside the main arm and names no survivors.
At the opening the commitment matched at the first try, all 21 record sets drawn again from the opened world
equal the filed ones, and every survivor of both arms has every mechanism part of the hidden world: one locus
with two kinds of unit, one unit from each parent, one kind of unit dominant in what shows, and a survival
cost on the other form. The guess filed beforehand, that no survivor would have every part, was missed. The
survivors' numbers are not the hidden world's (in the main arm none of the 18 has every number; survival of
the costly form runs from 19/40 to 103/200 against 1/2), and the held-out sets do not decide among them. What
the second agent's two readings found is what limits this. The first, of the main arm, found that the closing
phase asserted nothing, that no test read what the run produced, that the three criteria decide nothing
between worlds of one mechanism with other numbers, and that the sealing script wrote into the repository by
default; a fix round answered each before the outside arm and the opening. The second found that the hidden
world is the example world of the sealing sheet, which was also on every reader's sheet, with a dominance and
a survival cost added: of its three mechanism parts only what shows was on no sheet, and it was first stated
by a proposer in all 18 survivors; for the other two the run cannot tell a reader who found them in the
records from one who kept the sheet's example. It also found that eight of eleven changes made to copies of
the filed reports and the driver passed the tests unnoticed. After the last fix round the closing report is
generated from the filed files and opens with the comparison of the hidden world with the sheet's example,
the tests recompute the closing phase's findings, and the builder reports all eleven changes noticed; the
orchestrating session ran the test (46 passed) and made four changed copies of its own, each noticed. The
second agent did not re-run after that round. What stands: every session that wrote, proposed, read, built or
checked is of one model family, so a proposer that states a part of the hidden world may share a prior with
the session that wrote it; the files cannot tell whether the hidden world's closeness to the sheet's example
is the sealing session's choice or the sheet's conditions; the table drawn from the opened world has no
neighbour of the same mechanism with other numbers, so it says nothing about the only competition among the
survivors; two of the 18 fail a record set on file that is not among the held-out sets; no operator output
was kept, which is a result about M6's operators on this mechanism; the kept counts of most runs of the
opened world's table are checked against their filed values and not drawn again by the test; which of the
readers' worlds that were not kept have each part of the hidden world is not built; and the test of first
staters uses the driver's own code. A later check of 68 leads (audit 18) found 24 places where this
milestone's code or report differs from its specification and 15 statements a test could hold and did not,
none of which changes a reported result. In the fix round that followed, three places in the code were
changed to the specification with a test each, the other sentences of the specification were corrected to
the code or to the filed report, and a test now recomputes the figures of the main arm's report from the
filed record, so that each of the six changed copies of the report that the audit's script showed passing
is noticed; the orchestrating session ran the tests (55 passed) and that script. Both logs and every filed
figure are byte for byte as before. One difference is left and stated in the specification (an empty
design is drawn and not refused, because the file that would change has its digest on every draw event of
the filed record); the count of flagged quotations stays as filed, with the counts under the specification's
own word list and under the reading in use recomputed beside it by a test. No model or service is named in
the repository. [Marr:A]

**Second pass, first item: record schema 1.** The first build left the record's rules spread over M3's code,
each milestone's specification and tests by example. They are now one schema held as data (the kinds of event,
who may write each, what each must hold and may read, the roles of an input) and a list of named properties
over a log: its chain, its writers, payload references, cells, replay and vary, what an operator's or a
machine's account may read, what a search's events may read, and stored digests. `append` refuses an event
that breaks a property within its own log, and a checker reads a whole log to the end and reports every break
by property and place. Specification 15 also answers each of audit 17's leads on the record, replay and vary.
The checker was run on the six logs on file (M7's three, M8's, and M10's two): each has breaks, which are
filed by property and place with why each is left, and none changes a reported value; the thirteen logs the
tests write again conform with no break, after changes to the drivers of M3 to M10 that the specification
lists. The reading of the specification found ten points that changed the build and nine corrections. The
review of the build re-ran every test file (all passed) and found eleven points needing a change, eight
corrections and four it was unsure of: the checker stopped on a malformed field; a replay that compared
nothing was accepted; the list of compared keys was tied to the replay code by nothing; M10's count of blocks
refused by readers would have moved from 1 to 0; and each of five places where the grammar had been made as
wide as what was built let something through. The fix round answered each, and its new test tying the compared
keys to the replay code found that a check's re-run was not compared when the first call had settled, now
fixed. One ruling was carried out otherwise than given: a script may file a restatement judgment in the one
form M1's specification uses, named narrowly, where the alternative was to change M1's record. The
orchestrating session ran every touched test file at the final commit (record schema with M4, 68 passed; M3
29; M5 44; M6 25; M6b 86; the whole of M7 with its live record, 35; M8 40; M9 37; M10 47 (55 after the later fix round); M1 8; M2 17; the
manifest 67) and made four changed copies of its own, each noticed by a test. The second agent did not re-run
after the fix round. What stands: `append` decides the two cross-log reading rules within one log only, and
the whole-log checker decides them when the other log is handed in; the rule that an operator's output is
checked asks for one verdict-bearing read and does not read the text; every reading property is over declared
reads, so a writer that reads something and does not declare it passes (process isolation of model-written
operators and searches is the next item); the grammar ratifies some of what was built, a script filing
certain roles among them; the breaks on the six filed logs are recorded and left, and a re-run of M8's run of
record would now report a partial replay, naming the checks left out, where the filed report says a replay; a
rewrite inside a filed log with every digest remapped and the anchors updated in the same commit is held only
by the repository's history; and the loader record of a spec as the log stores it equals the filed one only up
to list order in 120 sampled compiles, which does not affect the replays the milestones run because they
rebuild the spec. [Marr:A]

## 3. What waits for the owner

The twelve decisions of `01_bridge_theory.md`, section 9, of which the owner has answered items 1 and 3 and item 8 in part, and
the candidates S-1, S-2, S-3, S-5 and S-6 of its section 6. They are recorded in the ledger, `semantics/spec/04_decision_brief.md`, in the subsection of
its section 8 headed "Proposal for a constructor above the checker". Under the repository's rule that formal specs are audited before production code is written, no
milestone that adds production code starts before its own specification has been written and audited (M2 is
the first).

The build of M1 to M10 is finished. What it left missing, five questions for the owner with what the second
pass does if not told otherwise, and the words of the owner that this proposal quotes are in the ledger's entry
"The constructor's first build is finished" (2026-12-18), after the entry for this proposal.
