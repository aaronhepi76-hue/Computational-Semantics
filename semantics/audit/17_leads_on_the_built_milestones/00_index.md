---
title: "Leads on the built milestones, checked one by one"
created: 2026-12-18
status: draft
method: "LLM-assisted. The 97 leads came from a bulk reading pass by a second reader over the specifications of the built milestones M1 to M9 of the constructor bridge and the code that builds them. Each lead was checked here by reading the specification's passage (with the later dated sections that amend it) against the code it names, and, where a small case can show the outcome, by a script in scripts/ that calls the code directly. No test file was run (the long ones take 11 and 50 minutes); no file of a milestone was changed. No third party has checked the result."
text: "semantics/spec/06_constructor_bridge/04_ to 13_ (the milestone specifications, with their as-built and fix-round sections), src/fable_constructor/, and tests/fable_constructor/ (fixtures, drivers and tests), as of 2026-12-18"
layer: semantics (audit of the built milestones; see ADR-0005)
---

# Leads on the built milestones, checked one by one

## 1. What this folder is

A second reader compared the specifications of the built milestones of the constructor bridge
(`semantics/spec/06_constructor_bridge/`, files `04_` to `13_`) with their code and listed
97 points where the code seemed to differ from what was specified. Each point quoted the
specification and the code. They were leads and had not been checked. This folder records the outcome of each one. It
**stands**, it **does not stand** (with the reason), or it **turns on a reading** of the
specification (with both readings). For a lead that stands, the folder says what it bears on.
That is a result the milestone reports (which result, and whether it would change), a claim
in the specification's text only, or neither (the code accepts or does something the
specification excludes, but nothing on file goes through that path).

Several specifications add dated sections that take earlier statements back: M3's as-built
file (`06_`, sections 5.1 to 5.7 and choices B1 to B14), M4 sections 11 and 12, M6b 15 and 17,
M7 13 and 14, M8 13 and 14, and M9 15 and 16. A lead was checked against the latest
statement in force. Where a later section had already recorded the departure, the lead does not
stand.

Nothing here changes a specification, the code, a test or a fixture. Corrections belong to
the milestones' builders, and nothing here is approved.

| File | What it is |
|---|---|
| `leads.jsonl` | The 97 leads as listed, one per line, numbered `n`, with `outcome`, a one-line `reason` and, for a lead that stands, `bears_on`. |
| `scripts/m1_constants_check.py` | Leads 2, 5, 8. Recomputes compile (a)'s (r1) and (r1′) for the 6 asked cells in `m1_cells.json` with and without the written-in constants: 0 change. |
| `scripts/parser_probes.py` | Leads 10–15, 49–52, 58. Small sources handed to `lang_m2`, `lang_m4` and `lang_m6`. |
| `scripts/compile_probes.py` | Leads 17, 18. `compile_m2` on a doubled transport entry and on a world on another locus. |
| `scripts/record_probes.py` | Leads 19, 24/42, 43, 44, 45, 46, 70, 91. Events appended to a scratch record, each against a control the record refuses. |
| `scripts/replay_probes.py` | Leads 28/40, 34, 35, 41, 57. The vary event's digest, error capture in replay, `diff_fields`, `retention.checker_table`. |
| `scripts/m6b_set_bytes.py` | Lead 69. A CRLF copy of `set_m6b.l2` against the test's comparison. |
| `scripts/m8_attribution.py` | Lead 87. Which refused world a family refusal is marked as following from. |
| `scripts/m9_sexed_block.py` | Lead 94. What `lang_m6` gives the sexed block G1. |
| `scripts/m9_brood_order.py` | Lead 92. A G1 draw with its brood rows reversed against the test's shape checks. |

Run each from the repository root:
`PYTHONPATH=src python3 semantics/audit/17_leads_on_the_built_milestones/scripts/<name>.py`
(`m1_constants_check.py` and `m6b_set_bytes.py` need no `PYTHONPATH`). Each writes nothing
in the repository, and prints `ACCEPTED`/`REFUSED`, `True`/`False` or the values a lead is about.

## 2. Counts

| Milestone | Leads | Stands | Turns on a reading | Does not stand |
|---|---|---|---|---|
| M1 | 9 | 6 | 3 | 0 |
| M2 | 22 | 14 | 2 | 6 |
| M3 | 15 | 12 | 1 | 2 |
| M4 | 8 | 3 | 2 | 3 |
| M5 | 3 | 1 | 0 | 2 |
| M6 | 10 | 8 | 2 | 0 |
| M6b | 5 | 4 | 1 | 0 |
| M7 | 10 | 8 | 2 | 0 |
| M8 | 5 | 5 | 0 | 0 |
| M9 | 10 | 8 | 2 | 0 |
| **All** | **97** | **69** | **15** | **13** |

Milestones are as the leads file assigns them. Leads 24 to 31 are about the package
`record.py`, `derive.py` and `replay.py` as M2 specifies them and are counted under M2. Some leads repeat
one point: 4 and 7; 6 and 9; 2, 5 and 8; 10 and 50; 11 and 51; 24 and 42; 28 and 40.

Of the 69 that stand, **none changes a figure, status or count that a milestone reports**
[Marr:A]. Three bear on a filed artefact of a run of record: lead 1 (the M1 cells
file) and leads 28 and 40 (one field of a filed M3 vary event). 30 bear on a claim in a
specification's text, or on a report's wording, only. Among them are 77 and 78 (what the M7
cells file holds, which the kept record makes up for). 36 are "neither": paths the code
allows and the specification excludes, which nothing on file takes.

## 3. Leads that stand, weightiest first

### 3.1 Bearing on a filed artefact of a run of record

- **28 and 40. The vary event names the wrong digest** [Marr:I]. `replay.vary_event` names
  the changed input by `content_digest('input', payload)` over the whole payload, which includes
  the payload's own `content_digest`. The input's content digest (over role and value) is a different
  value. Places: M2 section 4 and M3 as built B11 (the vary event names old and new by
  content digest); `src/fable_constructor/replay.py`. Known by `replay_probes.py`. The digest is
  equal to the input's own digest: False. It is equal to the whole-payload digest: True. The vary
  event filed in M3's run (b) names both the old and the new input this way. No pairing,
  comparison or count reads that field, so no reported result changes, but the field does not
  name what it says it names.
- **1. Compile (a) drops the raw counterexample** [Marr:I]. M1 decision 8 says a
  counterexample of another kind is kept as the checker returns it. `compile_a.py` pops `raw`
  from every counterexample, and the 7 NonCircularityDefect cells of (a) in
  `tests/fable_constructor/fixtures/m1/report/m1_cells.json` keep only kind and empty sides.
  They lose `failed_clause`, `factor_comps` and `reason`, while (b) and the at-state calls keep
  them. M3 as built 5.2 notes the drop, and decision 8 was not amended. Known by reading
  the cells file. No status, count or `nc_failed_clause` changes.
- **77 and 78. The M7 cells file is thinner than 3.4 and decision 13 say** [Marr:I].
  `m7_cells.json` keeps for each variant only its name, labels and λ. It has no input events,
  no writers of the maps, no `details_sha256` and no call with its caps. Since fix round 1
  the kept record `m7_record.jsonl.xz` and `provenance.json` hold them, so nothing is lost.
  But the cells file is not what the specification describes. These leads are counted as
  bearing on the text, since the kept record holds what the text asks for.

### 3.2 The record and replay accept what the as-built text says they refuse

M3 as built 5.3 says the record "refuses" or "digests again" in these cases. Each was appended
to a scratch record by `record_probes.py` (or called by `replay_probes.py`) beside a control
that is refused. No event on file takes any of these paths. They bear on the as-built
text, and on what the record guarantees for later milestones [Marr:I].

- **24 and 42.** A `compile_down` compile that reads only its job set is ACCEPTED, against 5.3's
  "the source whose block it compiles". The control, the same compile in an `at_state` job set, is
  REFUSED (`reads`). Place: `record.py`, `_validate_kind`, compile rule.
- **43.** A `one_target` compile whose only account read is a source is ACCEPTED, where
  5.3 allows a source only for compile (a). The control, with a world statement only, is REFUSED.
- **44.** A statement that names a source in its payload with `reads` empty is ACCEPTED, against
  the `payload_ref` rule. `m3_driver` and the M4 driver file every statement this way.
- **45.** A source with neither text nor sha256 is ACCEPTED. The control, a wrong sha256, is
  REFUSED (`content_digest`).
- **46.** A compile with no `question_content_digest`, or with `transport_content_digest`
  null, is ACCEPTED. `cells.file_compile` always writes both, so no filed compile lacks them.
- **34 and 35. B8's refusal becomes an error cell.** B8 says replay refuses a run whose call has other
  indices (`indices_differ`) or was recorded with a ledger (`call_not_replayable`). The error is
  raised inside the timed call, and `_timed` catches every exception. So the cell gets `status:
  error`, replay reports it "different", and the run goes on (`replay_probes.py`). No recorded
  call meets either case.
- **36, 37 and 38.** Statement, compile and derived rows of a replay carry no
  `replayed_sha256`, against B10 ("every row"). Wording only. Check, runner-cell and draw
  rows carry it.
- **41.** `diff_fields` uses `.get`, so a key absent on one side and null on the other is no
  difference (`[]`). The control, a key with value 0, gives `['new_key']`.
- **57.** `retention.checker_table` accepts a cell with no status or status null, which then
  counts as not certified. Decision 8 says any other status raises. The control,
  `conditional_certified`, is REFUSED.
- **90 and 91. M9's draw rules** [Marr:I]. `RUNNER_CELL_META` contains `world`, so
  replay never compares a draw's world. M9 section 3.4 says it is outside the meta set and compared.
  The record's `_draw` rule ties `world` to the statement read on append and load. But that
  rule does not check that the statement read is a world statement: a draw reading an
  account statement is ACCEPTED (`record_probes.py`).
- **19.** A family listing two account statements of one content digest is ACCEPTED. Completeness
  and relations key members by event digest, against decision 15 ("not a new member").
- **70.** A found entry with no `admission` key is accepted like one with null. Minor.

### 3.3 Parsers and compilers accept what the specification refuses

Each is shown by `parser_probes.py` or `compile_probes.py`. No filed source takes these
paths, so no reported result changes [Marr:I].

- **17.** `survive(Aa)` and `survive(aA)` in one update both name KsAa. The parser keeps
  both entries, and `compile_m2.transport` keeps the second silently (`O_KsAa` anchored to
  `['KsAA']`), where `transport_not_read` was specified.
- **10, 11, 50 and 51.** `per-organism 5/2` is accepted and stored as 2, and `run 3/2` is stored as 1, in
  both `lang_m2` and `lang_m4`. The fraction is truncated and nothing is refused.
- **12.** A blending `survive h -1 -2` parses with no refusal, against "may not be negative".
- **49.** In a two-locus world, a locus with one allele beside a two-allele locus parses
  (reader L3) with no refusal, against 2.1's table.
- **58.** `lang_m6` routes a three-locus world with a `pass` line to L4. It refuses
  `too_many_loci` and `missing_line` but not the `pass` line. `lang_m4`, the reader the
  specification routes it to, also refuses `two_locus_not_run`. The block is refused either way.
- **15.** A claim over `change` gets `menu_form`, where decision 3 gives `undefined_quantity`.
- **14.** `kind` words are collapsed to single spaces, and `words:` lines are not. Wording.
- **16.** Refusals from `resolve`, and `not_a_genotype` and `not_a_heterozygote`, carry no line
  text, and the last two carry no line number.
- **3.** In M1's compile (b), an `empty_anchor` counterexample gets r2 and r3 computed
  normally, against decision 13's "false under every reading". No such cell is in the run.

### 3.4 Derived values, drivers and reports

These are known by reading the code against the passage. Each is "neither" or wording, as
`leads.jsonl` records.

- M2/M3: **20** (refused rivals merged into "not filed"), **22** (a narrowed `contract_pairs`
  is not flagged), **23** (five derived functions take no `as_of`), **31** (no check that a
  separating pair's accounts differ).
- M1: **4 and 7** (the copy adds a top-level `_m1_cell`, which the test exempts), **6 and 9** (an undecided
  reading is shown `-`, the mark for "not asked", and has no count. The test fails on any, and the
  run had 0 timeouts).
- M6: **60** (step 5 outputs admitted, but the test pins `V_rn` to the filed 40), **61** (idle rows
  are computed in the test, not in `variation.py`), **62, 63, 64, 66** (the report's order,
  the missing tie vectors, the missing XD and control counts, and the missing refutation locations), **67**
  (the separating jobs are not asserted, but they are consistent with the asserted statuses).
- M6b: **68** (runner cells are filed before the family and checker inputs), **69** (the test
  compares text, so a CRLF copy passes: `m6b_set_bytes.py`), **72** (the guard allows any
  `__pycache__/search.*`).
- M7: **73, 74** (writer names), **75** (no report written without `M7_REPORT_DIR`), **80**
  (every refuted F1-true cell is labelled NC whatever the clause, and all nine in the run are
  NC-2b), **81** (the `other_conjunct` fallback is unchecked and unused), **82** (an error after a
  timeout also counts as read through. The two such cells were refuted).
- M8: **83** (the union of units, not the units per place), **84** (no filed sheet digest. The
  text is compared instead), **85** (configurations are hardcoded. All six are present in the run,
  406 checks), **86** (the order in the checker section), **87** (a family refusal is attributed to any
  refused world in the problem: `m8_attribution.py`).
- M9: **89** (`design=None` bypasses the design checks, and years' digits and the broods per cross
  are unchecked), **92** (a G1 draw with its brood rows reversed passes the shape checks:
  `m9_brood_order.py`. The generator side is covered by byte-equal rendering), **93** (N1's Y is
  not in the summaries), **94** (the as-built statement on G1 is true, and the test asserts less:
  `m9_sexed_block.py`), **95** (`creature()` reads a file not among the runner's data files. Only
  rendered text depends on it), **97** (the exemption for `design` is idle).
- M5: **57**, under 3.2.

## 4. Leads that turn on a reading

| Lead | Readings |
|---|---|
| 2, 5, 8 (M1) | Decision 11 says how a point is built for (b), and decision 14 is silent for (a) on the parameters written into both relations as constants. The code counts them as carried. Left free, they give the same (r1) and (r1′) on all 6 asked cells (`m1_constants_check.py`), so either reading gives the run's values. |
| 18 (M2) | `same_locus` compares allele lists only. If a locus name is part of "edits of one base world", a world on locus M is wrongly compiled with a base on L. If it is not, the code is right (`compile_probes.py`). |
| 29 (M2) | A replay with rows "not recompiled" stays `is_replay` true. Read 4.1 (1) as requiring every input recompiled, and it should not. Read B10 as making "not recompiled" a row outcome, and it may. Every replay on file recompiled everything. |
| 32 (M3) | B1 says a recompiler takes the variant and target inputs from the record. M1's recompilers read no target input (it holds only writer and origin), and `compile_b` writes the target from its own code, which is sha256-checked. "Everything it reads comes from the record" holds, but "it reads the target input" does not, for M1. |
| 52 (M4) | An L3 update line is read by L2's grammar (2.5), so a `run_` update in an account with no `replicator:` line is `update_not_read`. 2.4 and 2.7 say `grain_not_stated`. The block is refused either way (`parser_probes.py`). |
| 54 (M4) | Arguments carry `claim_index`. L3 claims have no name, so "by name" means either their place in the account (the code) or a name the language does not give. |
| 59 (M6) | `static_check` compares an import's root module, so `import re._compiler` passes. Whether a submodule of `re` is "from re" is not said, and the guarded process stands behind it. |
| 65 (M6) | No report entry says in words that W3 and XD leave the gene-level half unasked. The accommodation rows mark each gene-level start `contrary: false`, which says it row by row. |
| 71 (M6b) | A checker search has no claims or reading, and a runner search no configuration. Their nulls are "not applicable" on one reading and missing values beyond the two exceptions on the other. |
| 76 (M7) | The long-cap run files each job set just before its check. 3.5's order is stated for the main record, and the long cap (ruling 4) is a record of its own. |
| 79 (M7) | The report prints a column that depends on the pair (False for Gl-B, Gl-X, Gh-N). Whether that column is 5.2's statement that the pair is an effect of the order turns on how 5.2 is read. |
| 88 (M9) | A `shows` line that repeats a state within itself is refused `second_line`. The row says every state is listed exactly once and names `second_line` only for one "listed by an earlier line". |
| 96 (M9) | The test compares the kind-share series with the independent law. If "every series" means the series a record holds, it holds. If it means every series the runner computes (state-level, `extinct_after`), it does not. |

## 5. Leads that do not stand

- **13** (M2). The repeated line is refused (`second_line`), and a refused block's content is read by nothing (M2 audit 2.6, section 2.7).
- **21** (M2). The base is never among a job family's worlds. "Other worlds" covers a base listed as a world.
- **25** (M2). The readings are fixture code under M3 B1, and test_m3 hands `derive_readings` to replay.
- **26** (M2). `append` refuses a missing read before filing, so nothing is recorded before what it reads.
- **27** (M2). `m3_driver.run_vary_w3p` does the vary sequence. M3 section 4 says other varies are not built.
- **30** (M2). M3 as built 5.5 records the departure.
- **33** (M3). W0, W6 and B1 are not compiled (M1 decision 15) and are filed as refusals, which section 3 (a) counts.
- **39** (M3). The witness at a state is a derived value (M2 3.3), within B10's "readings from the replayed cells".
- **47** (M4). Raised to `lang_m4 2` in M8 fix round 1, ruling 9 (12_m8 section 4). The 07 text was not edited.
- **48** (M4). The K blocks' text is in a source event by the M4 build agent. Refusal events are the parser's (11.1).
- **53** (M4). A `pass` line for a homozygote is refused by the parser, so no parsed world has one.
- **55** (M5). The fixture is module-scoped and used only by `test_m5.py`, so it is built once either way.
- **56** (M5). M4's record holds no check events (07 section 5.1), so there is no checker provenance to compare.

## 6. Limits

No test file was run. `test_m7.py` takes about 50 minutes and `test_m3.py` about 11, and
other long jobs were running on the machine. Where a lead turns on behaviour, the code was
called directly by the scripts above on small cases. Where it turns on a run of record, the
filed artefacts (`m1_cells.json`, the M7 kept record, the M8 counts) were read. "Nothing on
file takes this path" was checked by searching the filed sources, records and expected files
named in each reason, not by an exhaustive replay. The outcomes are one checker's reading,
which no one else has checked.
