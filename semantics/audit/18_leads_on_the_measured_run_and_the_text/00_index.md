---
title: "Leads on the measured run (M10) and the canonical text, checked one by one"
created: 2026-12-18
status: draft
method: "LLM-assisted. The 68 leads came from a bulk reading pass by a second reader over M10's specification, its code and tests, and the canonical text. Each lead was checked here by reading the passage (with the dated sections 22.1 to 22.15 that govern over M10's earlier text) against the code, test or filed artefact it names, and, where a case or the files on record can show the outcome, by a script in scripts/ that calls the code or reads the filed run. The scripts ran on a clean checkout of HEAD. test_m10.py was not rerun. No file of M10, and not the canonical text, was changed. No third party has checked the result."
text: "semantics/spec/06_constructor_bridge/14_m10_measured_run_specification.md (with sections 22.1 to 22.15), tests/fable_constructor/fixtures/m10/ (code and the filed run), tests/fable_constructor/test_m10.py, src/fable_constructor/, and semantics/claude_fable_semantics.md, as of 2026-12-18"
layer: semantics (audit of the built milestones and of the canonical text; see ADR-0005)
---

# Leads on the measured run (M10) and the canonical text, checked one by one

## 1. What this folder is

A bulk reading pass by a second reader listed 68 leads in three sets:

- **`m10_drift`** (leads 1–31). M10's code or tests seem to differ from its specification
  (`semantics/spec/06_constructor_bridge/14_m10_measured_run_specification.md`).
- **`text_tension`** (leads 32–35). Two passages of the canonical text
  (`semantics/claude_fable_semantics.md`) seem to pull against each other.
- **`m10_untested`** (leads 36–68). A statement in M10's specification seems to be held by no test.

Each lead was unchecked when listed. This folder records the outcome of each one.

**Drift and text leads.** Each **stands**, **does not stand** (with the reason), or **turns on a
reading** (with both readings). For a drift lead that stands, the folder says what it bears on:

- a result M10 reports (which result, and whether it would change);
- a claim in the specification's text only;
- neither: the code does something the text excludes, but nothing on file goes through that path.

**Untested leads.** Each is sorted into one of three groups:

- **a test could hold it and none does** (with what such a test would assert, and, where
  possible, a changed copy of the filed run that every test still passes);
- **held by a test** (the test is named);
- **no test could hold it** (history, a figure from the reading that preceded the run, or a choice).

**Which text governs.** M10's dated sections 22.1 to 22.15 take back or qualify earlier
statements. A lead was checked against the latest statement in force, and a lead that a dated
section already records as a departure does not stand.

**Text leads and audit 16.** The canonical text has not changed since audit 16
(`semantics/audit/16_leads_on_the_canonical_text/`). Its last change predates that audit. Each
text lead was therefore read beside audit 16's finding on the same lines.

Nothing here changes a specification, the code, a test, a fixture or the canonical text.
Corrections belong to M10's builder and to the amendment procedure of
`semantics/spec/05_revision/`, and nothing here is approved.

| File | What it is |
|---|---|
| `leads.jsonl` | The 68 leads as listed, one per line, numbered `n`, with `outcome`, a one-line `reason` and, for a drift lead that stands, `bears_on`. |
| `scripts/code_probes.py` | Leads 3, 4, 5, 6, 10, 11, 12, 25, 26. Small cases handed to M10's fixture code directly. |
| `scripts/filed_run_checks.py` | Leads 3, 7, 8, 11, 14, 15, 20, 25, 47, 49, 53–58, 62–66. Recomputes from the filed run (record, phase-A, re-run and closing reports, replies). About a minute. |
| `scripts/unnoticed_changes.py` | Leads 47, 49, 54, 56, 62, 63–65. Copies the m10 fixture folder to a temporary folder, makes one change to a filed report, and runs the checks the tests make on the filed run against the copy. A control change (a cell flipped) is noticed. About 11 seconds. |
| `scripts/l6_over_earlier_sources.py` | Lead 29. Every statements source filed by M2 to M9 parsed by `lang_m10` and by `lang_m9`. |
| `scripts/tail_means.py` | Lead 31. Each exact tail's mean against its moment for B, S and Y on the five worlds of the test. |

Run each from the repository root:
`PYTHONPATH=src python3 semantics/audit/18_leads_on_the_measured_run_and_the_text/scripts/<name>.py`.
Each writes nothing in the repository (`unnoticed_changes.py` works in a temporary folder) and
prints the values a lead is about.

## 2. Counts

| Set | Leads | Stands | Turns on a reading | Does not stand |
|---|---|---|---|---|
| `m10_drift` | 31 | 24 | 2 | 5 |
| `text_tension` | 4 | 2 | 2 | 0 |

| Set | Leads | A test could hold it and none does | Held by a test | No test could hold it |
|---|---|---|---|---|
| `m10_untested` | 33 | 15 | 4 | 14 |

**No lead changes a result M10 reports.** None changes a cell, a verdict, a kept list, the
criterion named, a survivor or a guess's outcome. Two leads (8, then 7) bear on a figure the run
reports but does not assert: `number_not_in_words`, 72 lines in 37 worlds. [Marr:I]

## 3. Drift leads that stand, weightiest first

### 3.1 Bearing on a figure the run reports

- **8.** The text says a line from words is flagged when its quotation "holds no numeral,
  fraction word or percentage". `units_m10.NUMBERISH` also counts *none, all, every, no, twice*
  and *double* as numbers.
  - On file, 50 rows that come from words and carry a number escape the flag only because their
    quotation holds one of those words (`filed_run_checks.py`).
  - Under the text's own list, the reported `number_not_in_words` count would rise above 72.
  - Nothing else reads the flag. No fill, cell or survivor changes. [Marr:I]
- **7.** `number_not_in_words` is raised when a quotation is found at all (`bool(found)`), not
  when the line comes from words under the reading in use.
  - On file, all 72 flagged rows come from words under `any`.
  - 3 of them (p3_r2, `survive MR 1`) do not come from words under `single`
    (`filed_run_checks.py`).
  - So the reported list belongs to `any` and is not recomputed for `single`. Same bearing as 8. [Marr:I]

### 3.2 The report holds less than the text lists (reported, not asserted)

- **9.** The quotation-match rows and the unquoted units are computed but not filed or reported.
  The phase-A files hold each reply's unit list only.
- **15.** The Y-left-out rows of K1 and K3 are not built (`FAMILIES` gives one table each, with Y).
  Recomputed from the filed cells, leaving Y out keeps the same accounts:
  - main arm: K1 25, K3 18;
  - outside arm: K1 20, K3 4.

  So the missing rows would repeat the filed ones (`filed_run_checks.py`).
- **16.** The report's cells give outside and decisive counts. They give no smallest tail per
  family and no V. The record's `run_cell` events hold the per-statistic tails and the spread, so
  the values could be reported from what is filed.
- **17.** The readers are compared by content and by parts, not by the units each quotes. 22.7's
  "not built" names only the comparison by state.
- **18.** The re-run comparison covers verdicts and kept lists. That is all the re-run report holds.
  "Field by field" says more than is done.
- **19.** Survivor rows include the values parts. The note the text requires beside them (a value
  read off the records is not "shown") is not written.
- **13.** There is one `operator_outputs_kept` total and no count by operator. On file the total is
  0 in every table, so nothing is hidden.
- **20.** `shown` keeps the label and drops which renaming and which source. On file no survivor
  part is shown "renaming" (`filed_run_checks.py`).

### 3.3 The code does what the text excludes; nothing on file goes through it

- **25.** `one_mechanism` compares the first world with each of the others through
  `parts_m10.compare`. That comparison looks at the parts of its first argument. The two orders of
  one pair give True and False (`code_probes.py`).
  - On file, every survivor has the same parts {shows, transmit, units}, so the reported "one
    mechanism" holds (`filed_run_checks.py`).
  - `compare` is also what guess 5's rule uses. Lead 54 shows that rule's outcome holds in both
    directions on file. [Marr:A]
- **11.** If every free state is weighted 0 and the target is missed, `fill_m10._scale` returns the
  base values without `not_met`. The control, with weight, gives `not_met` (`code_probes.py`).
  None of the 44 filed fills reaches that case.
- **3.** An empty design is accepted. It draws a record holding only `extinct_after`, and the cell
  is not applicable rather than refused (`code_probes.py`). None of the 19 `draw_design` inputs on
  file is empty.
- **24.** Phase C checks only `world.l5` in an opened try (read from the code; not run).
  - A missing `salt.txt` is read unguarded and raises, which exits 1 before any output, not 4.
  - `reply.txt` is not read by phase C, so its absence does not stop it.
  - Every file is present on file.
- **22.** One-part replacements are tried over both arms and every criterion's kept accounts, not
  only the main arm's named survivors. On file phase C lists 0 and makes 0
  (`report/phase_c.json`).
- **6.** The optional `words:` value is stripped, and a trailing comment is dropped. It is not kept
  verbatim (`code_probes.py`). No account on file has a words line.
- **12.** `mirror_sex` drops the comments of the lines it rebuilds (`shift` keeps its weight
  comment). Content digests are unchanged, since comments are not content (`code_probes.py`).

### 3.4 The specification's text only

- **10.** The text gives `run_cell(world_content, design, record, law=None)`. The code takes
  `(p, design, rec, families, normal)`, and `law=` raises TypeError (`code_probes.py`). No dated
  section records the change.
- **26.** `draws_m10`'s record has a field `which` that `runner_m9`'s lacks. The test compares three
  fields, so "field for field" is not what it checks. The shared fields are equal on G1 and N1 at
  seeds 1–5 (`code_probes.py`).

### 3.5 Tests narrower than the text says

In each case below, the property holds where it was checked here.

- **14.** `relations()` compares only the T1–T3 kept list across readings and orders. It appends a
  FAULT note rather than asserting.
  - Recomputed from the filed cells, states (i) and (ii) agree on every set.
  - The kept sets agree over every reading, order and subset, in all 10 tables
    (`filed_run_checks.py`).
- **29.** The test parses two M9 files. All 17 statement files of M2 to M9 and the statements of
  M8's two replies give the same blocks, digests and refusal codes under `lang_m10` as under
  `lang_m9`. None holds a `claim drawn from` line (`l6_over_earlier_sources.py`).
- **31.** The test checks the exact B tails' means only. On G1, G2, N1, N2 and H1 at the base
  design, every exact S and Y tail's mean equals its moment to binary64 (`tail_means.py`).
- **30.** The rate test draws 50 G2 verdicts twice. Neither the filed 7.5 rates nor 10.2's table is
  replayed to the numbers on file. Not replayed here.
- **28.** No test runs `first_stater` or `shown` on scratch statements against filed rows.
  - `test_first_staters_from_the_quotations` is a regression over the 133 filed survivor rows.
  - None of those rows is an operator output, so the operator branch of `first_stater` is not
    exercised.

### 3.6 Text leads that stand

- **33.** Line 321 makes surprise a violation at any pair outside H. Line 789 says surprise comes
  "at new kinds of change rather than at new instances of old ones". Audit 16 section 4.7 found the
  same (its leads 48, 52). [Marr:C]
- **34**, in part. `Repl(a)` is a set of target components (line 115). The witness edit is said to
  replace a block of the model's Γ, which only its image under the transport can be. The intended
  reading is recoverable, as audit 16 section 3.8 found. [Marr:C]

## 4. Leads that turn on a reading

| Lead | The two readings |
|---|---|
| 1 | The refits' seeds come by a second input (22.7). The calibration's seeds are named in the calibration value's rule text, and its draws are not events of the record. If "the seeds input names" them is met by a rule naming them, the lead does not stand. If they must be listed in the step-0 input, it stands, bearing on neither. |
| 4 | `requests_m10` sorts a request naming bare "population" as counts. If "over years" qualifies only "the population", bare "population" is outside the rule. If the list is of terms, it is inside it. The step-0 statement of the rule lists "population" alone. No filed request turns on it. |
| 32 | Part V's sentence at line 378 ("(F1) already fails ... There is no third case") is read within Derivation 1's conditions (line 767: absent one, the corollary is not claimed). Read alone, the sentence says more than (F1) gives without bijectivity and alignment. Audit 16 section 4.4 found the same of the corollary's sentences (its leads 45, 51). [Marr:C] |
| 35 | Not in audit 16. Line 453 says "a carrier faithful to a false theory identifies nothing about the world". Line 89 lets a theory hold "an accurate scoped dependence together with errors elsewhere", and line 307 says a false theory misrepresents its target where the two part. If a false theory may be partly accurate, line 453 says too much and should be scoped to the parts that are false. If "false theory" means false at every pair it covers, there is no conflict. [Marr:C] |

## 5. The rest

### 5.1 Drift leads that do not stand

- **2.** 22.2 puts 10.2's table and 7.5's rates in `calibration/`, with their digests in the input.
  The input names each file's sha256 and holds `named.json`.
- **5.** The claim's `line` is stripped before the content digest, as M2's claims are. Equal
  statements give equal digests (`code_probes.py`).
- **21.** 22.14 and 22.15 record what phase C builds of this row (Z in `closing_m10`) and that the
  all-readers coverage is not built.
- **23.** 22.14 records that phase C does not compare the digests itself and that the test checks
  them instead.
- **27.** Z, in `fixture_seal_worlds.l5`, is a one-kind world. Its expected codes include
  `kinds_out_of_range`, and `test_seal_check_codes` asserts them.

### 5.2 Untested: a test could hold it and none does

Each of these is true on file where it was checked here.

- **47.** The R1-only rows: K1 keeps 23, K2 18, K3 16. A row member dropped from the filed report
  passes every test.
- **49**, in part. The test reads the filed comparison, not the second agent's report.
  Recomputed: 1728 cells and 5 kept lists, 0 differences. A main cell flipped in that report passes
  every test.
- **54.** Guess 5. Across 15 replies with worlds from both readers (43 pairs), none differs in a
  mechanism part, in either direction of comparison. Guess 5 marked held passes every test.
- **56.** Distinct contents: K1 18 of 25, and K2/K3 14 of 18. Merged groups pass every test.
- **62.** 8 main-arm and 20 outside-arm worlds have no fill. One dropped from the report passes
  every test.
- **63**, **65.** `mirror_sex` made 62 outputs, all duplicates. `shift` made 124, of which 82 are
  duplicates, leaving 42 accounts. Changed counts pass every test.
- **64.** `drop` made 0.
- **66.** Operator outputs in the tables: K1 38, all failing a held-out set; K2/K3 `any` 4 each,
  failing likewise; none under `single`.
- **55.** Guess 7. The first staters of the parts shown to no source are proposer (230) and mixed
  (97).
- **53.** p2's round-2 reply holds three tool calls and the quoted sentence.
- **43.** The H1 test never runs the two hand-made records through `cell`. A test would assert one
  holds and one fails.
- **44.** As drift lead 28.
- **52.** The exit-5 path. The specification itself says it is untested. A test would run with a
  bound below the filed count and assert exit 5 and the report's first lines.
- **61.** The sensitivity figures. Not re-run here.

### 5.3 Untested: held by a test

- **42.** `test_first_staters_from_the_quotations` holds the 133 filed rows, all "appears: itself".
- **57**, **58.**
  - `test_closing_report_regenerates` computes `kept_failing_a_set_on_file` from the cells, and
    `test_filed_phase_a_rebuilds_from_its_record` holds those cells against the record.
  - Recomputed: 16 of 18 and 23 of 25.
  - The failing worlds are `P4R2a.from_broods.fill.*` and `P4R2b.brood_carrier_share.fill.*`.
- **59.** `test_outside_arm_phase_a_kept_apart` checks one mechanism. That the held-out sets do not
  decide between kept values follows from the kept rule.

### 5.4 Untested: no test could hold it

- **36–41.** Figures of the reading, or of superseded rules, quoted as reasons for a design choice.
- **45**, **46**, **48**, **50**, **51**, **60**, **68.** History: past test counts, when
  expectations were written, past runs and past releases.
- **67.** A remark on the second agent's weighting. Its cell agreement is lead 49.

## 6. Limits

**Runs.** `test_m10.py` was not rerun. The scripts call the fixture code directly, or read the
filed run, on a clean checkout of HEAD.

**What `unnoticed_changes.py` shows.** It runs the checks that the tests make on the filed run
(the phase-A rebuild, the phase-A and closing regenerations, and the outside-arm test pointed at
the copy), not the whole test file. That a change passes them shows those checks do not hold the
figure. It does not show that no test anywhere could.

**Not run.** Lead 24 was read from the code, not run. Leads 30 and 61 were not replayed.

**The text leads.** These are readings of lines 89, 115, 307, 321, 378, 453, 767 and 789 of the
canonical text beside audit 16. No derivation was rechecked.

**Who checked.** The outcomes are one checker's reading, which no one else has checked.
