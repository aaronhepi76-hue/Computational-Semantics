---
title: "Constructor bridge 15: specification of the record's rules as a schema of events with a checker that runs over a whole log (second pass, first item), revised after its reading, built, and revised after the review of the build"
created: 2026-12-18
status: draft
method: "LLM-assisted. First written by the agent given the second pass's first item, before any code of it, from the two record specifications (05_m2_language_and_record_specification.md sections 3 and 4, 06_m3_record_as_built.md), the record sections of the M4 to M10 specifications (07 section 5, 08 section 2.1, 09 sections 8 and 10, 10 sections 6, 9.5, 16 and 17, 13 section 7 and 16, 14 decision 2 and section 12), the index's paragraphs on M3 to M10, audit 17 (00_index.md and leads.jsonl), src/fable_constructor/record.py, replay.py, variation.py and derive.py, and the drivers under tests/fable_constructor/fixtures/. A second agent then read it (a scratch checker written from the text alone, hand-made events, and re-runs of M4 and M9), and the coordinator ruled on each point of that reading; this revision carries out the rulings (section 12 answers every point, one row a point) and was then built: the code, tests and fixture files of section 1. The counts in section 7 are the built checker's output on the logs on file and on the logs the changed drivers wrote when their tests ran; what was expected before those runs is filed in tests/fable_constructor/fixtures/record_schema/expected_reports.json, and section 7.6 says where the runs differed from it. M7's, M8's and M10's live runs were not made again (their logs on file are checked as filed). A second agent then reviewed the build (probes of its own, re-runs of the milestones' tests), the coordinator ruled on each point, and the code, tests and this file were changed again (section 13 answers every point of that review, one row a point). M7's whole test file, live record included, was run by the coordinating session at the build's first commit set (9b44509); after this round's change to its conformance call only its part that builds no record was run again. Nothing here is approved."
sources:
  - semantics/spec/06_constructor_bridge/05_m2_language_and_record_specification.md
  - semantics/spec/06_constructor_bridge/06_m3_record_as_built.md
  - semantics/spec/06_constructor_bridge/07_m4_grain_span_and_origin_specification.md
  - semantics/spec/06_constructor_bridge/08_m5_retention_specification.md
  - semantics/spec/06_constructor_bridge/09_m6_operators_specification.md
  - semantics/spec/06_constructor_bridge/10_m6b_separating_world_search_specification.md
  - semantics/spec/06_constructor_bridge/11_m7_checker_share_specification.md
  - semantics/spec/06_constructor_bridge/12_m8_parser_sheet_specification.md
  - semantics/spec/06_constructor_bridge/13_m9_world_lines_specification.md
  - semantics/spec/06_constructor_bridge/14_m10_measured_run_specification.md
  - semantics/spec/06_constructor_bridge/00_index.md
  - semantics/spec/04_decision_brief.md
  - semantics/audit/17_leads_on_the_built_milestones/
  - src/fable_constructor/
  - tests/fable_constructor/
layer: semantics (specification for a proposal; see ADR-0005)
---

# Constructor bridge 15: the record's rules as a schema with a checker

The record (`src/fable_constructor/record.py`, `replay.py`) is meant to say, by itself, what each step read and
wrote, so that a result can be replayed and so that "this operator read no verdict" is a fact of the log. Until
now that was tested by example: each milestone's test filed a few events and showed that the record refused
them. Audit 17 found 69 standing leads, many of them events the rules should refuse and did not. This file
specifies what replaces the examples: a **grammar of events** (section 3), **properties** over that grammar,
each decided from the log (section 4), and a **checker** that runs every property over a whole log and reports
every break, not only the first (section 6). Section 5 maps audit 17's leads to properties; section 7 says what
the checker is run on, what it found and what is done with each break; section 8 what stays with tests by
example; section 9 the choices; section 10 what the build touched; section 11 what cuts against it; section 12
answers the reading, and section 13 the review of the build. [Marr:A]

"The M2 specification" is `05_m2_language_and_record_specification.md`; "M3 as built" is
`06_m3_record_as_built.md`; "M*n* spec" is that milestone's specification in this folder; "audit 17" is
`semantics/audit/17_leads_on_the_built_milestones/`; "the reading" is the second agent's reading of the first
version of this file, and "ruling X*n*" the coordinator's ruling on its point X*n* (both kept outside the
repository; section 12 restates each point). "The review" is the second agent's review of the build, and "ruling
*n*" (1.1 to 1.11, 2.1 to 2.8) the coordinator's ruling on its point *n*; both are kept outside the repository too,
and section 13 restates each point. The proposal's files `01`, `02` and `03` stay as they stand (the
owner); where a choice here is the owner's by theory section 9 it is stated and marked **(the specification's
own)**. Nothing in this file is approved.

## 1. What is built, and where

| File | What |
|---|---|
| `src/fable_constructor/schema.py` | the grammar of section 3 as data (kinds, writers, payload fields, input roles, statement forms, the read tags each may read) and every property of section 4 that one event and the events before it decide, as `check_event(event, state)`; `State` holds what the properties need of the events before (the events by digest, the first cell, each event's reach, the sealed inputs opened, the other logs handed in) |
| `src/fable_constructor/logcheck.py` | the checker (section 6): reads a log (plain or `.xz`) without stopping at the first break, runs `check_event` on every line, adds the head (L4) and the cross-log properties (L7), writes the report; the command `python -m fable_constructor.logcheck` |
| `src/fable_constructor/record.py` | `append` applies record.py's own rules first (they keep their codes), then `schema.refuse`: an event with any break is refused, the property as the code; `load` keeps its rules (section 6.4), and `load(path, schema=1)` refuses at the first break of schema 1 |
| `src/fable_constructor/replay.py` | the changes of section 10 (leads 28, 29, 36 to 38, 41, 90; rulings A3 and A6) |
| `src/fable_constructor/cells.py` | a call that cannot be repeated from the record (`indices_differ`, `call_not_replayable`) is refused before the timed call, not filed as an error cell (leads 34, 35) |
| `src/fable_constructor/variation.py` | `record_check` is a call into the schema's O1 to O3 (ruling A4) |
| `tests/fable_constructor/test_record_schema.py` | the checker on the logs on file against the list of their breaks; the logs' anchors; controls for the properties (every property but L4, which the anchors' test holds, and C6 and S1, which M6b's search tests hold, has at least one; rulings 1.1 to 1.9 added those for malformed fields, the cross-log rules, R1, R4, R5, C5, C7, C8, R7, P3.vary, L7's copies, O4, the script-filed subjects and the narrowed widenings); audit 17's record probes written again; the cases the reading and the review found getting through; the test that holds `schema.COMPARED` to what `replay.py` compares (ruling 1.4) |
| `tests/fable_constructor/raw_writer.py` | the raw writer for test grounds that break schema 1 on purpose (ruling A1) |
| `tests/fable_constructor/conforms.py` | the one line each milestone's test calls on the record it built: `assert_conforms(path, entry, prior=…)` checks the log, with the log its `prior_record` names handed in, against its entry in `expected_reports.json` (breaks and notes); a note that a named log was not handed in fails it (rulings 1.2, 1.11) |
| `tests/fable_constructor/fixtures/record_schema/expected_reports.json` | what the checker was expected to report on each log, filed before it was run on the logs written again; for the logs written again, the breaks and notes `assert_conforms` asserts (section 7.6, ruling 1.11) |
| `tests/fable_constructor/fixtures/record_schema/breaks_on_file.json` | the breaks of each log on file, by property and seq, each with why it is left (section 7.2) |
| `tests/fable_constructor/fixtures/record_schema/logs_on_file.json` | the sha256, number of events and head of each log on file (ruling C; section 7.5) |

The package stays case-free and language-free (M3 as built, B1): the checker knows kinds, roles, digests and
reads, never a language, a case or a runner.

## 2. Terms

- **Tag** of an event: its `kind`; for an `input`, `input:<role>`; for a `statement`, `statement:<block_kind>`
  (`statement:world`, `statement:account`, `statement:problem`, `statement:options`).
- **Machine writer**: `writer.as` one of `script`, `search`, `operator`, `checker`, `runner` (the M2
  specification, decision 13). **Person or model**: `person`, `model`.
- **Reads**, of an event: its `reads` list. **Read closure**: the events it reads, the events they read, and so
  on.
- **Outcome source**: a `source` filed by a machine writer whose `text`, read as JSON, holds an object with a key
  `verdict` or a string that is one of `holds`, `fails`, `not applicable`, `unevaluable` (ruling A5 (ii)). A text
  that is not JSON is not examined (section 11).
- **Verdict-bearing event**: a `check`, `runner_cell`, `comparison`, `search`, `replay` or `vary`; an `input` of
  role `separation_bits` or `survivors`; an outcome source. Each holds or is computed from a verdict. A `draw` is
  not one: it is records drawn from a world, data and not a verdict on an account **(the specification's own**,
  theory 9 item 8, section 9).
- **Reach** of an event: 1 when its read closure holds a verdict-bearing event (or, for S2, a draw), 0 when it
  holds none, 2 (unknown) when the closure passes through a `prior_record` input whose log was not handed in. A
  `prior_record` input's reach is the reach, in the other log, of the event it names (the other log's head); the
  checker follows it only when that log is handed in (the rulings' unsure item).
- **Cell kinds** (for the order rule of operators, as `variation.CELL_KINDS`): `job_set`, `compile`, `check`,
  `runner_cell`.
- **Event digest**: a string `ev_sha256:` followed by 64 lower-case hex digits. **Content digest**: `stmt_sha256:`,
  `input_sha256:`, `spec_sha256:`, `target_sha256:`, `question_sha256:`, `transport_sha256:` and the like (the M2
  specification, 13a).
- **Log on file**: a log committed in the repository (section 7.1). **Log written again**: a log a milestone's
  driver writes when its test runs.
- **Schema 0**: the rules `record.py` held at commit `952ed96`, under which every log on file loads. Not every log
  on file was written under them: M7's kept records (17 December) and M8's run of record (`b56e003`) were written
  before `ae9afb9` (the draw side rule) and `86bee07` (M10's opening, roles and sealed draws) changed `record.py`
  again; neither change bears on the kinds those logs hold (reading B2). **Schema 1**: this file.

## 3. The grammar

### 3.1 The envelope (every event)

Every non-empty line of a log is one event: a JSON object with exactly these ten fields (the M2 specification,
3.1), serialized canonically (13a: sorted keys, separators `,` and `:`, ASCII, no NaN), so that the line is the
canonical bytes of the object it holds.

| Field | Form |
|---|---|
| `seq` | integer, the event's place from 0 |
| `kind` | one of the sixteen kinds of 3.2 |
| `writer` | object with exactly `name` (non-empty string) and `as` (one of `person`, `model`, `script`, `search`, `operator`, `checker`, `runner`) |
| `acceptor` | `null`, or an object with `as` `person` and a non-empty `name` |
| `boundary` | `inside_beta` or `outside_beta`; `inside_beta` for a machine writer |
| `reads` | list of distinct event digests, each of an earlier event of the same log |
| `prev` | the stated digest of event `seq − 1`; `null` for event 0 |
| `at` | ISO 8601 time with offset zero; not earlier than the `at` of event `seq − 1` (equal times allowed) |
| `payload` | object |
| `digest` | the event digest: `ev_sha256:` and the sha256 of the canonical JSON of the other nine fields |

### 3.2 Kinds: who writes each, what its payload holds, what it may read

"Required" fields must be present (a field that may be empty is present as `null`); fields not listed are
allowed and not read by the checker unless a property names them. "May read" lists the tags an event of the
kind may read; reading any other tag is a break (G2). Where `record.py`'s own rules (`_search`, `_draw`,
`_comparison`, `_opening`) say more of a kind's payload, they are applied as they stand and reported under the
property 3.2 names for them (C4 to C7, S1); the required fields below are what G1 itself asks (reading E2).

| Kind | Writer (`as`) | Required payload | May read |
|---|---|---|---|
| `source` | person, model, script | `text` (string), `sha256` (of the text's UTF-8 bytes), `language` (string) | nothing, or `source`, `statement:*`, `draw`, `runner_cell`, `input:code_digests`, `input:prior_record` (M8's quoting sources read the source they quote; M10's messages, sheets, replies and reports read what they show; phase C's controls read the input naming phase A, O4) |
| `statement` | person, model, script, operator, search | `text`, `language`, `parser`, `block_kind`, `content`, `content_digest`, `id`, `name` | by form, 3.2.1 |
| `refusal` | any machine writer | `refusals` (list) or `code` (string); optional `refuses`, the kind refused (a kind of this table; `statement` where absent) | what an event of the kind it refuses may read. A refused statement (every refusal on file): what any form of statement may read (`source`, `statement:*`, `input:operator_family`, `input:fill_rule`, `draw`, `search`, `opening`, `input:prior_record`) and `input:family` (M6's directed request, refused by the family alone, W4). A compiler's refusal names `refuses: compile` and reads what the compile would have read (M8's checker route; ruling on the widenings, 13) |
| `input` | by role, 3.3 | `role`, `value`, `content_digest` | by role, 3.3 |
| `acceptance` | person | `event` | exactly the event accepted (record.py) |
| `admission` | person | `world_content_digest` | the world's statement, and anything the person read |
| `job_set` | any machine writer | `form` (`one_target`, `at_state`, `compile_down`), `target_content_digest`, `jobs` (C9) | `input:` `job_family`, `base_world`, `bound_setting`, `contract_provenance`, `query`, `run`, `scope_exclusion`, `restatement_judgment`, `assignment`, `target`; `statement:world`; `source` |
| `compile` | any machine writer | `spec`, `compiler`, `args`, `loader_record`, `spec_content_digest`, `target_content_digest`, `question_content_digest`, `transport_content_digest`, `update_component` | exactly one `job_set`; its account (C1); `input:` `bound_setting`, `prefixes`, `run`, `target`, `restatement_judgment`, `assignment`, `base_world`, `contract_provenance`, `job_family`, `port_naming`, `query`, `resource_caps`, `variant`, `scope_exclusion`; `source`; `statement:account` |
| `check` | checker | `result`, `rerun`, `call`, `checker`, `judgment`, `context`, `form`, `label` | one `compile`, with one `input:family` when the compile's job set is `one_target`, and any `input:set_searched` (M6b); or one `input:built_ir` and nothing else (decision 17) |
| `runner_cell` | runner | `verdict`, `runner`, `runner_part`, `args`, `account`, `world` | one `input:runner`; `statement:world`; its account (C3); `input:tolerance`, `input:summaries`, `input:set_searched`, `source`, `draw` |
| `search` | search | as `record._search` (S1) | one `input:set_searched`, one `input:separation_bits`, two accounts (`statement:account` or `input:account_block`), nothing else |
| `replay` | any machine writer | `checker`, `context`, `summary`, `left_out`, `is_replay`, `statements`, `compiles`, `checks`, `runner_cells`, `draws`, `derived` | the events of its rows (R1) |
| `vary` | any machine writer | `changed`, `pairs`, `supporting` | R7 |
| `draw` | runner | as `record._draw` (C4) | `input:runner`, `input:draw_design`, `input:seeds`, and one of `statement:world`, `input:generator_parameters`, `input:sealed_world` |
| `comparison` | any machine writer | as `record._comparison` (C5) | draws, one `input:summaries`, one `input:tolerance` |
| `opening` | any machine writer | `salt`, `file_sha256`, `commitment`, `matches` | exactly one `input:sealed_world` |

Every `job_set`, `compile`, `replay`, `vary`, `comparison` and `opening` on file is filed by a `script`;
`record.WRITERS_OF_KIND` allows any machine writer and the schema keeps that.

#### 3.2.1 The forms of a statement, and what each may read

A statement's form is told apart by its payload keys and its writer, in this order (ruling A10):

| Form | Told by | Reads |
|---|---|---|
| found | writer `search`, or the key `found_by` | its `search` and the set's statement of the world found (`record._found_statement`) |
| operator output | writer `operator`, or the key `operator` | exactly one `input:operator_family` and the statements it was made from (O1) |
| refiling | the key `refiles` | the statement it refiles (any `statement:*`); its `source` is that statement's `source` (P2) |
| fill | the key `fills` or `filled` | `statement:world`, `input:fill_rule`, `draw` |
| opened world | the key `sealed_by` | one `opening` (M10 decision 2 (c)); no source |
| block of a source | the key `source`, or a person or model writer | the `source` it names (P2) and the statements its references resolve to (`statement:problem`, `statement:world`, `statement:account`, `statement:options`) |
| by rule | otherwise (a machine writer, none of the keys above) | `statement:world` (M10's accounts by rule; M10 phase C's one-part replacements), `input:prior_record` (a replacement names its survivor's statement in phase A, P1) |

### 3.3 Input roles

Every role of `record.INPUT_ROLES` (48 roles; reading B1) is in the grammar. "—" means the input reads nothing.
The writers were first given as each role was filed by the logs read for the first version. The build widened
them where M1's record files a role by a `script` (section 7.6); the review's ruling on that widening narrowed it
again: a script may file a person-or-model role only where a record on file or written again has a script filing
it, and each such role is listed here (`schema.SCRIPT_ROLES`) with whether the script **computes** the value or
**files** a value it states as a fixture:

| Role a script may file | Computes or files | Where |
|---|---|---|
| `runner` | computes: the runner's file, sha256 and data files | M3 to M10 |
| `tolerance` | computes: from the generator parameters, design and seeds | M9 |
| `draw_design` | computes: from the request rule and the retention criterion | M10 |
| `seeds`, `subsets` | computes: from earlier seeds, from the sets drawn | M10 |
| `family` | computes: the members, from the statements it reads | M5, M6, M6b, M10 |
| `job_family` | computes: one job's family, from the statements it reads | M6b |
| `operator_family` | computes: the expanded family | M10 |
| `query`, `contract_provenance`, `assignment` | files: the value M1's fixture script states | M1's record |
| `scope_exclusion` | files: the exclusions M1's fixture script states | M1, M3, M6, M6b, M8 |
| `restatement_judgment` | files: only in the form **SCRIPT_JUDGMENT**, a value whose `stated_by` is the script's own name (M1's fixture states "nobody judged it"; M6, M6b and M8 file it so) | M1, M6, M6b, M8 |

The roles that hold a judgment (`restatement_judgment` outside SCRIPT_JUDGMENT, `steering_reading`,
`retention_criterion`, `criterion_table`, `contrary`, `target`, `base_world`, `state_family`, `set_searched`,
`stated_worlds`, `built_ir` and every role of the last row not listed above) stay with a person or a model; a
script filing one breaks W4 (a control). For a script's filing of a "files" role, the writer says who filed the
input, not who wrote what it holds (section 11).

| Role | Writer (`as`) | Reads | Value checked |
|---|---|---|---|
| `base_world` | person, model | one `statement:world` (the base); or one `source` whose text holds it (M7) | record.py: a named statement is read |
| `job_family` | person, model, script | `statement:world` and `statement:problem`; or one `source` (M7: worlds as values) | record.py: named statements are read |
| `family` | person, model, script | its members: `statement:account` or `input:variant` | C10 |
| `variant` | person, model, script, operator | —; or `source`, `input:port_naming`, `input:assignment` (M7's anchor maps) | —; a script's or operator's `variant` is a subject of O2 and O3 (4.7) |
| `assignment`, `query` | person, model, script | —; or one `source` (M7) | — |
| `operator_family` | model, script | —; `statement:account`, `statement:options` (M6: the starts); `input:operator_family`, `statement:world` (M10 expanded) | — |
| `contrary` | person, model | `statement:world` | — |
| `state_family` | person, model | `source` | — |
| `set_searched`, `stated_worlds` | person, model | `statement:world`, and for `set_searched` `statement:problem` | `record._world_list` |
| `separation_bits` | script | one `input:set_searched`; `runner_cell`, `check` | `record._separation_bits` (S1) |
| `account_block` | script | its `source` | `record._account_block`; a subject of O2 and O3 (4.7) |
| `generator_parameters` | script | one `statement:world` | — |
| `tolerance` | person, model, script (computes) | —; or `input:` `draw_design`, `generator_parameters`, `seeds`, `summaries` (M9) | — |
| `draw_design` | person, model, script | —; or `input:request_rule`, `source`, `input:retention_criterion` (M10) | — |
| `seeds`, `subsets` | person, model, script | —; or an earlier input of the same role (M10) | — |
| `sealed_world` | script | —; or one `input:prior_record` (phase C's copy, L7) | holds `commitment`, no world (record.py) |
| `seal_check` | script | one `input:sealed_world` | — |
| `survivors` | script | `runner_cell` | — |
| `prior_record` | script | — | `{event_digest, file, seq, sha256}` (L7) |
| `target`, `built_ir` | person, model | — | — |
| every other role (`bound_setting`, `code_digests`, `contract_provenance`, `criterion_table`, `fill_rule`, `kind_names`, `participants`, `port_naming`, `prefixes`, `request_rule`, `resource_caps`, `restatement_judgment`, `retention_criterion`, `rounds`, `run`, `runner`, `scope_exclusion`, `seal_conditions`, `series_treatment`, `sheet_words`, `steering_reading`, `summaries`, `target_update`, `units_rule`) | person, model; and script for those in the table above | — | — |

### 3.4 Where milestones write one kind differently, and which form the schema takes

| Kind | Forms on file | The schema takes |
|---|---|---|
| `statement` naming a source | reads nothing (M3, M4, M6, M6b, M9); reads its references, not the source (M8); reads the source (M10) | the source is read (P2; lead 44). M3, M4, M6, M6b, M8 and M9's drivers now add the read. This is not the M2 specification's form (its statement reads "the statements its references resolved to", `05_…` 3.2): it follows M3 as built 5.3, lead 44 and M10 (reading B5) |
| `statement` refiled | reads the statement it refiles, names that statement's source (M10) | accepted (3.2.1); the source must be the refiled statement's (P2) |
| `compile` with several accounts | one account (M3, M6, M6b, M8); two or three `variant` inputs whose values differ only in `label` (M7) | both (C1.several) |
| a compile whose account is a source | `compile_down` (M3 compile (a), M7's trial form); `at_state` (M1's part (a) compiles, which read X008's source and name the account in their arguments) | any form but `one_target` (C1.source; lead 43). The first version allowed a source only for `compile_down`; M1's record broke it (section 7.6) |
| `job_set` jobs | `{job, question}` (M3, M6, M6b, M8; the M2 specification 3.2); `{job, contract_pairs}` (M7) | `{job, question}` (C9). M7's driver now writes the question beside the contract pairs; for the 880 compiles of the three kept records the question it writes is the one the compile holds (checked offline) |
| `check` `form` | the job set's form (M3, M6, M6b, M8), `built_ir` for a check of built IR (M1's Derivation 10 cells); `null` (M7) | the job set's form, `built_ir` for built IR (C2.form); M7's driver now writes it |
| `check` without a re-run | a timed-out first call re-run once (S2); M7's long cap, run once by design | a timed-out result has a re-run unless the call says `rerun_on_timeout: false` (C2.rerun); M7's long cap now writes it |
| `runner_cell` and its runner | reads the runner input (M3, M4, M6, M6b, M8); names the runner in its payload only (M10) | reads it (C3.runner); M10's driver now adds the read |
| `runner_cell` and its account | the account statement (M4, M6, M6b's M4-route cells, M8, M10); the source holding the account's block (M3's parts A and B, M6b's L1 cells) | both (C3.account) |
| `refusal` writer | the parser's or compiler's script, the operator (M3 to M9); the reader (`model`, M10's seq 237) | a machine writer (W4); M10's driver now files a refused block under the parser and names the reader in the payload |
| `replay` rows | `replayed_sha256` on check, runner-cell and draw rows only; "every row" (M3 as built, B10) | on every `same` or `different` row (R5; leads 36, 37); replay.py now writes it |
| `replay` `left_out` | the checks' and runner cells' `secs` only | every payload key and every kind not compared, with its reason (R1, R6; rulings A3, A6); replay.py now writes it |
| `search` found entries | `admission: null` written (M6b); the key absent accepted by record.py | written (C6; lead 70) |
| search payload `claims`, `reading`, `configuration` | `null` where not applicable | present, `null` meaning not applicable (lead 71). Not checked by the schema: record.py's `_search` reads none of them |

## 4. The properties

Each property has an identifier and says what it requires. All but L4 and L7 are decided by `check_event` from
the event and the events before it in the log; L4 needs the head (the file beside the log, or one handed in), L7
the other log. A property with several rules has a sub-identifier per rule (C1.account, C2.form, …), and a break
is kept once per sub-identifier per event (ruling A9). Where one place falls under two properties it is reported
under the more specific (P2 before P1). `record.append` applies every property `check_event` decides (section
6.4), O3 and S2 included (ruling A4), within its own log: it is handed no other log, so what holds across logs (L7,
P1's allowance, O3 and S2 through a `prior_record`) is the whole-log checker's with the other log handed in
(ruling 1.2). A malformed field (a list where a string is asked, an object missing, a value of the wrong type) is
a break of the property that covers the field, G1 where none does, on the checker and on `append` alike; neither
stops at it (ruling 1.1).

### 4.1 The log and its chain (L)

- **L1** Each non-empty line is ASCII JSON and is the canonical serialization of the object it holds. A line with a
  byte outside ASCII is an L1 break and is read on (ruling 1.1).
- **L2** The object has exactly the ten fields of 3.1.
- **L3** `seq` is an integer (not `7.0`) and is the event's place; `prev` is the stated `digest` of the line before (`null` at 0); `digest` is
  the event digest of the other nine fields. The chain is checked against what each line states, so that after a
  break the check restarts at the stated `prev`: each edited event is reported, the first does not hide the next
  (ruling A7).
- **L4** The head (`{seq, digest}`) equals the last event's; an empty log's is `{seq: null, digest: null}`.
- **L5** `reads` is a list of distinct event digests of earlier events of the log.
- **L6** `at` is ISO 8601 at offset zero and not earlier than the previous event's.
- **L7** A `prior_record` input's value is `{event_digest, file, seq, sha256}` (reading A2's correction). Handed
  the log it names, that log's file has the sha256, its head is `{seq, event_digest}`, and it conforms: it has no
  break other than those listed for it in `breaks_on_file.json` (ruling A2; the checker takes the other log's known
  list too). Handed other logs of which none is the one the input names (`file`, matched on its path's last
  parts), it is an L7 break: the log handed in is not the one named (ruling 1.2). An event whose payload has
  `copied_from` is a copy: `copied_from` is an object `{seq, event_digest, payload_digest}`, the event reads
  exactly one `prior_record` input, and its payload outside `copied_from` has the canonical sha256
  `payload_digest`; a `copied_from` in an event that reads no `prior_record` input (in particular, in a log with
  none) is an L7 break (ruling 1.6). The copy is checked against the log of the `prior_record` it reads, and
  against no other: there it equals the payload of the event at `seq` with `event_digest`. Not handed that log, the
  checker notes that L7 was not checked (N2).

**What makes a log one chain**: L1 to L6 over every line, and L4 against the head. Every event digest held in
`reads` or, as a whole string, in a payload is of the same log, but at L7's two places. [Marr:I]

### 4.2 Writers and boundary (W)

- **W1** `writer` is `{name, as}`, `name` non-empty, `as` one of seven.
- **W2** `boundary` is one of two; a machine writer's is `inside_beta`; a person or model states it (the M2
  specification, decision 13: no default).
- **W3** `acceptor` is `null` or a person.
- **W4** The writer's `as` is one the kind (3.2) and, for an input, the role (3.3) allows. A refusal is a
  machine's (the parser's, the compiler's, the operator's); M6's refusal of a directed request is the script's,
  reading the family alone (reading B8).

### 4.3 Grammar (G) and stored digests (D)

- **G1** `kind` is one of the sixteen; an input's `role` one of `INPUT_ROLES`; the payload holds the required
  fields of 3.2.
- **G2** Every event read has a tag the kind, the role or the statement's form may read (3.2, 3.2.1, 3.3).
- **D1** A source holds `text` and `sha256`, and the sha256 is that of the text (lead 45).
- **D2** A statement's `content_digest` is `statement_digest(block_kind, content)`; an input's is
  `content_digest("input", {role, value})` (record.py, ruling 1 of M3's review).
- **D3** A compile's spec, target, question and transport digests are those of what it holds (record.py);
  `question_content_digest` is not null; `transport_content_digest` is null only where the loader record holds no
  transport (lead 46).

### 4.4 Payload references (P)

- **P1** Every string held in a payload that is wholly an event digest names an event in the event's read
  closure. A digest inside a longer string is text and is not a reference (ruling A8). Exempt: the value of a
  `prior_record` input and a `copied_from` object (both name another log, L7), the places P2 and R1 check, and a
  digest of no event of the log held by an event that reads a `prior_record` input: it names an event of the other
  log (M10 phase C's one-part replacements name their survivors in phase A; found when M10's test ran, 7.6). With
  that log handed in, the digest must be of one of its events, or it is a P1 break; not handed in, it is not
  checked (ruling 1.2; section 11).
  *Why:* a payload naming an event the event did not read says the event used something the record does not show
  it reading. Read through the closure, so that a search's found entries and the `survivors` input's rows (named
  through what they read) are allowed.
- **P2** These places name an event the event reads directly, of the tag given: a statement's `source` (a
  `source`; for a refiling, the refiled statement's `source`, and `refiles` read); `found_by` (record.py); a
  family's members, a `job_family`'s, `base_world`'s, `set_searched`'s and `stated_worlds`' statements, an
  `account_block`'s `source`, a `separation_bits` input's `set`, a search's `set`, `bits` and `pair`, a draw's
  `design`, an acceptance's `event` (record.py's rules, reported under P2 or the property 3.2 names); a vary's
  events (R7); a replay's rows (R1); an operator output's `sources` (O1).
- **P3** Content digests named agree with what is read: an admission's `world_content_digest`, a draw's `world`, a
  statement's `sealed_by`, a found statement's `content_digest` (record.py); **P3.target**: a compile's
  `target_content_digest` is its job set's; **P3.question**: a compile's `spec.question` is the `question` of one
  job of its job set; **P3.vary**: a vary's `changed.old.content_digest` and `changed.new.content_digest` are the
  `content_digest` the two inputs hold (leads 28, 40).

### 4.5 Cells and what each must name (C)

- **C1 (compile)** It reads exactly one `job_set` (record.py). Its accounts are the `variant` inputs it reads if
  any, else the `statement:account` and `source` events it reads. **C1.account**: at least one (leads 24, 42: a
  `compile_down` compile reading its job set alone breaks it). **C1.source**: a `one_target` compile's account is
  not a source (lead 43), and an `at_state` compile's source account reaches no verdict-bearing event: an outcome
  source, or a source reading a cell, is refused there as for `one_target` (ruling on the widenings; 13).
  **C1.several**: more than one account only as `variant` inputs whose values are equal
  outside `label` (M7).
- **C2 (check)** **C2.v0**: what it reads is record.py's rule (one compile, the family of a `one_target` compile
  holding the compile's account, or one `built_ir`), with record.py's other rules on a check's payload. **C2.form**: its `form` is its compile's job set's form, `built_ir` for a
  check of built IR. **C2.rerun**: `rerun` is non-null exactly when `result.status` is `timeout` and the call does
  not say `rerun_on_timeout: false`. **C2.ledger**: the call records `ledger_passed` and
  `new_ledger_entry_passed` false. **C2.indices**: where `indices_passed`, the `indices` are the compile's loader
  record's; a check of built IR passes none (lead 35's other half, `cells.py`'s `call_not_replayable` for built
  IR; reading B6). C2.ledger and C2.indices keep out of the log the calls replay cannot repeat (leads 34, 35).
- **C3 (runner cell)** **C3.runner**: it reads exactly one `input:runner`, whose value names the payload's
  `runner` (`file`, `sha256`, and `data_files` where the value lists them). **C3.world**: it reads at least one
  `statement:world`. **C3.account**: it reads its account, a `statement:account` or a `source` (the source
  holding the account's block; the package, being language-free, cannot tell which source holds a block, so any
  `source` read counts; review 2.4). **C3.verdict**: `verdict` is one of `holds`, `fails`, `not applicable`, `unevaluable`, `read`.
- **C4 (draw)** `record._draw` as it stands, and a draw of the world side that reads a statement reads a world
  statement (lead 91).
- **C5 (comparison)** `record._comparison` as it stands.
- **C6 (search)** `record._search`'s rules on found entries, and every found entry holds the key `admission`
  (lead 70); `record._found_statement` for a found statement.
- **C7 (opening, opened world)** `record._opening` and `record._sealed_statement` as they stand.
- **C8 (admission, acceptance)** record.py's rules as they stand (decision 12: a person's).
- **C9 (job set)** Its jobs are a non-empty list of `{job, question}`; a `one_target` job set reads exactly one
  `job_family`. (The first version also asked an `at_state` or `compile_down` job set to read the world it is
  about; that rule is not built: M1's `compile_down` job sets read the world's statement, M7's read a
  `job_family` holding worlds as values, and no form of "the world it is about" was found that the log decides
  for both.)
- **C10 (family)** At least one member; no two members with one content digest (decision 15; lead 19). That each
  member is an account statement or a variant the input reads is record.py's rule.
- **C11 (refusal)** It reads at least one event (what it refuses).

### 4.6 Replay and vary (R)

- **R1** A replay holds at least one row; it reads exactly the events its rows name, one row each; and for each
  kind of row (statements, compiles, checks, runner cells, draws), either every event of that kind before the
  replay has a row, or `left_out.kinds` names the kind with a reason (ruling A6). A replay that compares nothing is
  refused: one with no row, and one whose `left_out` names, for every kind with rows, every key `COMPARED` lists
  for it, so that no compared key is left to compare (ruling 1.3; the review's probe 2).
- **R2** Each row's outcome is one of `same`, `different`, `timeout resolved` and `timeout on replay` (check rows
  only), `other version`, `not recompiled`, `sealed, not replayed` (draw rows only, for a draw reading a
  `sealed_world` input that no earlier `opening` reads). As a replay is filed at the end of its log, "no earlier
  opening" is the code's "the record holds no opening" (reading E4).
- **R3** `summary` counts the rows' outcomes, derived rows included.
- **R4** `is_replay` is true exactly when every kind is covered (no `left_out.kinds`), `left_out` names no key
  `COMPARED` lists (ruling 1.3), and no row is `other version` or `not recompiled` **(the specification's own**; lead 29 and ruling A6: 4.1 (1) asks that every
  statement be re-parsed and every spec recompiled). `sealed, not replayed` does not make it false: the record says
  why the draw was not replayed.
- **R5** Every `same` or `different` row of statements, compiles, checks, runner cells and draws holds
  `replayed_sha256`, 64 lower-case hexadecimal characters (M3 as built, B10; leads 36, 37; ruling 1.3); every derived row holds `recorded` and `replay` (lead 38).
- **R6** `left_out` names, for each kind of row, every payload key of the rows' events that replay does not
  compare, each with its reason (`replay.KEY_REASONS`), and for checks `result.secs` (ruling A3). What replay
  compares, by kind (`schema.COMPARED`): a statement's `text` (parsed again), `content`, `content_digest`,
  `block_kind`; a compile's `spec`, `spec_content_digest`, `loader_record`; a check's `result` and `rerun` through
  the effective result, `secs` left out; a runner cell's or draw's every key but the filer's (`RUNNER_CELL_META`;
  for a draw `DRAW_META`, which no longer holds `world`, lead 90) and `secs`. A compile's `update_component` is not
  compared (`replay.py` does not recompute it from what the compile reads): it is in `left_out` with its reason
  (ruling 1.4). **`COMPARED` is a declaration**, and the log cannot show that it is true; what holds it to the code
  is a test (`test_the_compared_keys_are_what_replay_compares`): on a small record, for each kind and each key
  `COMPARED` lists, a copy with that stored value changed replays with a row that is not `same`. Before that test,
  R6 checked `left_out` against a list the same build wrote, which the review called circular (1.4).
- **R7** A vary reads exactly: its old and new input (the role `changed.role`, the new filed after the old), every
  check its pairs name, and every event `supporting` names. Pairs have distinct keys; a pair's `old` is filed
  before the new input and its `new` after it; either may be `null` (a key on one side only, `replay.py`). Where
  both are present, the pair's `label` is `different targets` exactly when the two checks' compiles have
  different `target_content_digest`, its `fields` are the keys on which the two checks' effective results differ
  (as replay compares them), and `differ` is whether `fields` is non-empty. What the log decides is each pair's
  label, fields and differ; the pairing key itself is the caller's (`key` in `replay.vary_event`) and is not
  checked (reading B7).

### 4.7 What an operator's and a machine's account may read (O)

The subjects of O2 and O3 are every event an operator writes, every account statement a machine writer files,
whatever form of 3.2.1 it takes (ruling A5 (i)), and every `variant` or `account_block` input a machine writer
files (ruling 1.8): the label on the writer, and whether the account is filed as a statement or an input, do not
decide it.

- **O1** A statement or refusal an operator writes reads exactly one `input:operator_family` and the events its
  operator record names as its `sources`, nothing else, and its operator record says `kind: blind` (M6 B4).
- **O2** A subject is filed before the first event of a cell kind in its log (M6
  10, item 4; M10 12.2's reason for two logs).
- **O3** No subject has reach 1: its read closure holds no verdict-bearing event (followed into another log
  through `prior_record` when that log is handed in; unknown, a note N2, when not).
- **O4** An outcome source reads at least one verdict-bearing event (another outcome source among them), a draw,
  or a `prior_record` input (ruling A5 (ii), ruling 1.7). **What it does not hold**: that every outcome the text
  states is among its reads, because the package does not read the text. It asks that a machine stating cells'
  outcomes name some source of them, not all.

O1 to O4 are what "this operator read no verdict" means in the log: what it was handed, as the record declares
it. Section 11 says what that leaves out. [Marr:A]

### 4.8 What a search's events may read (S)

- **S1** `record._search` and `record._separation_bits` as they stand.
- **S2** No event read by a search other than its `separation_bits` input has reach 1 counting draws: the search
  reaches verdicts through its bits alone.

### 4.9 Notes (reported, not breaks)

- **N1** A `family` input filed after a `check` of one of its members (M5's and M6's pair families). The M2
  specification, S5, fixes a family before any check that reads it, which C2 and L5 enforce; a family no check
  reads is not a break **(the specification's own**, theory 9 item 4 (S-5)).
- **N2** L7 not checked, or O3, S2 or P1's allowance not decided, because a log `prior_record` names was not
  handed in. The repository's own logs are checked with it handed in: `assert_conforms` fails on an N2 (ruling 1.2).
- **N3** With `--repo`, each file a parser, compiler or runner reference names whose file in the working tree has
  another sha256 or is missing: what replay would report `other version`.

## 5. Audit 17's leads on the record, replay and vary

Every lead that stands or turns on a reading and touches `record.py`, `replay.py`, `derive.py`, a log, or the
guard the record's blindness rests on (reading B6 added 54, 59, 73, 74 and 95, and the partial coverage of 19, 24
and 35):

| Lead | What | Covered by | What the build did |
|---|---|---|---|
| 19 | a family with two members of one content digest | C10, for the family. In part: `derive`'s keying of completeness and relations by event digest stays `derive.py`'s | rule |
| 24, 42 | a `compile_down` compile reading only its job set | C1.account. In part: 24's other half, "every input used" (`05_…` 3.2), has no property: G2 lists what may be read, not what must be | rule |
| 43 | a `one_target` compile whose account is a source | C1.source | rule |
| 44 | a statement naming a source it does not read | P2 | rule; six drivers add the read |
| 45 | a source with neither text nor sha256 | D1 | rule |
| 46 | a compile with no question digest, or transport `null` | D3 | rule |
| 28, 40 | the vary names the whole payload's digest, not the input's | P3.vary | `replay.vary_event` names the input's `content_digest` |
| 34 | `indices_differ` becomes an error cell | C2.indices (the recorded side) | `cells.run_recorded` refuses before the timed call |
| 35 | `call_not_replayable` becomes an error cell | C2.ledger and, for built IR with indices, C2.indices | as 34 |
| 36, 37 | statement and compile rows carry no `replayed_sha256` | R5 | `replay.py` writes it |
| 38 | derived rows carry no digest | R5 | `replay.py` writes both values |
| 29 | `is_replay` with rows `not recompiled` (a reading) | R4, the reading chosen | `replay.py` |
| 41 | `diff_fields` treats absent and `null` as equal | none: the log holds no replayed result whole (section 8) | `replay.diff_fields` compares key presence; no re-run row turned `different` (7.3) |
| 90 | replay never compares a draw's world | R6 shows what is not compared; the comparison is replay's code | a draw's `world` is compared; M9's and M10's fixture draws replay `same` (7.3) |
| 91 | a draw reading an account statement | C4 | rule |
| 70 | a found entry without the `admission` key | C6 | rule |
| 71 | search nulls (a reading) | 3.4: `null` for not applicable | none |
| 54 | replay arguments carry `claim_index`, not a claim name (M4, a reading) | none: what a runner's arguments name is the driver's | none |
| 95 | `gen_runner` reads `expected_m9.json`, outside the record and its `data_files` | none: what code reads from disk is not in the log (section 8, beside 32) | none |
| 73, 74 | writer names in M7's log | none: who a writer is (section 8) | none |
| 59 | an import escape from the guard (a reading) | none: what a process reaches beyond what it is handed is the guard's, and the guard is not a boundary (section 11) | none |
| 68 | M6b files runner cells before the family and checker inputs | none: order is a property only through reads and O2 | none |
| 76 | M7's long cap files each job set just before its check (a reading) | none, as 68 | none |
| 32 | what a recompiler reads (a reading) | none: what code reads from disk is not in the log; files are named by sha256 (N3) | none |
| 20, 22, 23, 31 | derived statuses | none: not events; `derive.py`'s tests | none |
| 1, 77, 78 | the M1 and M7 cells files | none: not logs; the M7 kept records are checked (7.2) | none |
| 57 | `retention.checker_table` and a missing status | none: not the record | none |

## 6. The checker

### 6.1 What it is handed

- a log: a plain file or an `.xz` file;
- its head: the file beside it, `<log>.head` with a final `.xz` stripped (so `m8_record.jsonl.xz` has
  `m8_record.jsonl.head`; reading B4), or a head handed in (`--head FILE`, `--head-json`; M7's kept records carry
  theirs in `m7_cells.json` and `m7_longcap.json`, key `head`, beside other keys the checker ignores); with
  neither, L4 is noted as not checked;
- optionally the logs its `prior_record` inputs name (`--prior PATH`), for L7, P1's allowance, O3 and S2; each is
  checked first, against its own entry in the known list, and is matched to the input naming it by the input's
  `file` (the last parts of the path); a log handed in that no input names is not used;
- optionally a known list (`--known breaks_on_file.json`);
- optionally `--repo PATH`, for N3.

It reads every line and does not stop at a break. A line that is not a JSON object is an L1 break and is skipped;
a line with a byte outside ASCII is an L1 break and is read on; an event whose reads name no earlier event is an L5
break, and the properties that need its reads are not checked for it; a field of the wrong form, where a property
would otherwise fail to run, is a break of that property, G1 where none covers the field (ruling 1.1: the build
had stopped with an exception at three such lines).

### 6.2 What it reports

```
{"checker": {"name": "fable_constructor.logcheck", "schema": "record schema 1", "file": ..., "sha256": ..., "schema_sha256": ...},
 "log": {"path", "sha256", "events", "head", "head_from": "file" | "handed" | null},
 "properties": [...],
 "breaks": [{"property", "seq", "digest", "tag", "path", "required", "found"}, ...],
 "notes": [{"note", "seq", "why"}, ...],
 "counts": {property: n},
 "known": {"matched", "new", "gone"}   (with --known),
 "conforms": true | false}
```

`conforms` is true when there is no break, or, with a known list, when the breaks are exactly those listed for the
log (`new` and `gone` empty). The command exits 0 when the log conforms, 1 when not, 2 when the log cannot be
opened. `--text` gives one line a break.

### 6.3 What a refusal says

```
P2 at seq 3 (statement:world) ev_sha256:7c1e…: a statement reads the source it names; found ev_sha256:a90f… [15, 4.4]
C2.form at seq 678 (check) ev_sha256:51d0…: a check's form is its compile's job set's form; found None [15, 4.5]
R5 at seq 1313 (replay) ev_sha256:e2b4…: every same or different row holds replayed_sha256; every derived row its two values; found {'statements': 43, 'compiles': 406} [15, 4.6]
```

`Record.append` raises `RecordError` with the first break's property as its code and the same text. A break over
many rows of one event is one break with the counts.

### 6.4 The checker beside `append` and `load`

- **`append`** applies record.py's own rules first (they keep their codes, which the milestones' tests assert), then
  every property `check_event` decides; a break is refused with the property as the code, a malformed field
  included (ruling 1.1). It decides O3 and S2 **within its own log only**: it is handed no other log, so a
  `prior_record` read has reach unknown, and neither O3 nor S2 is broken through it; P1's allowance and L7 are not
  decided either (ruling 1.2). A driver cannot write an event that breaks schema 1 within the log; what holds
  across logs is the checker's.
- **`assert_conforms`** (`tests/fable_constructor/conforms.py`), which every milestone's test calls on the log it
  wrote, runs the checker with the log the `prior_record` names handed in, and fails on an N2: the repository's
  own logs are held to the cross-log properties (ruling 1.2).
- **`load`** keeps schema 0's rules, so that the logs on file, which break schema 1 at the places of 7.2, go on
  loading where tests and drivers load them (M5's copies, M7's kept records, M8's and M10's runs of record).
  `Record.load(path, schema=1)` refuses at the first break of schema 1.
- **The checker** applies all of schema 1 and is what tests run over a whole log.

The envelope rules (seq, prev, writer, boundary, acceptor, reads) are written twice: in `record.validate`, which
`load` applies, and in `schema.check_event`, which reports instead of raising. The kind rules record.py already
held are written once: the schema calls them and reports what they refuse. **(The specification's own.)**

## 7. What the checker is run on, what it found, and what is done with each break

### 7.1 The logs

The six logs on file, by `test_record_schema.py` against `breaks_on_file.json`:

| Log | Events | Head |
|---|---|---|
| `fixtures/m7/report/m7_record.jsonl.xz` | 1517 | `m7_cells.json` |
| `fixtures/m7/report/m7_longcap_record.jsonl.xz` | 193 | `m7_longcap.json` |
| `fixtures/m7/report_run3/m7_record.jsonl.xz` | 1557 | `report_run3/m7_cells.json` |
| `fixtures/m8/report/m8_record.jsonl.xz` | 1314 | `m8_record.jsonl.head` |
| `fixtures/m10/record/phase_a.log` | 4410 | `phase_a.log.head` |
| `fixtures/m10/record/phase_c.log` | 7 | `phase_c.log.head`; L7 with phase A handed in |

And every log written again, by one test in each milestone's test file (`conforms.assert_conforms`): M1's record
with its replay and vary, and M3's second recorded run (`test_m3.py`); M4; M5's copies of M1's and M4's records
with its pair families; M6; M6b after its searches and replay; M7's live record (only when its long test runs);
M8's reference and trial runs; M9; M10's fixture run, phases A and C. Each is checked against its entry in
`expected_reports.json` (breaks and notes), and a log with a `prior_record` input with the named log handed in
(rulings 1.2, 1.11). M7's live record was built and found to conform once, when the coordinating session ran the
whole of `test_m7.py` at `9b44509` (35 passed in 3328.25 s, the pins test among them); it was not built again in
the review's round.

### 7.2 Breaks on the logs on file, and why each is left

| Log | Property | Events | What |
|---|---|---|---|
| M7 main, run 3 | P3.question | 420; 440 | the compile's question is no job's question: the jobs carry `contract_pairs` |
| M7 main, run 3 | C9 | 88; 88 | job sets whose jobs have no `question` |
| M7 main, run 3 | C2.form | 420; 440 | checks with `form` `null` |
| M7 long cap | P3.question, C9, C2.form | 20, 20, 20 | as above |
| M7 long cap | C2.rerun | 20 | timed-out calls run once by design, which the call does not say |
| M8 | P2 | 43 | statements naming their source, not reading it |
| M8 | R1, R4 | 1, 1 | the replay leaves the checks out (decision 23) without saying so in `left_out`, and says `is_replay` true |
| M8 | R5, R6 | 1, 1 | 43 statement and 406 compile rows without `replayed_sha256`; `left_out` names only `secs` |
| M10 phase A | C3.runner | 2768 | runner cells reading no runner input |
| M10 phase A | W4 | 1 | a reader's refused block filed with the reader (`model`) as writer (seq 237) |
| M10 phase A | R5, R6 | 1, 1 | 600 statement rows without `replayed_sha256`; `left_out` names only `secs` |
| M10 phase C | O4 | 1 | the controls (seq 5) state cells' verdicts as text and read only H's statement |
| M10 phase C | R5, R6 | 1, 1 | as phase A (one statement row) |

Every other property holds on these six logs: the chain, the envelope, the rules of every lead, O1 to O3 (phase
A's first operator output is at seq 377, its first cell at 1638) and L7 (phase C names phase A's sha256 and head,
and its copy of seq 27 holds that event's payload).

No break changes a value: each is a read not declared, a field not written, or `left_out` and `is_replay` saying
less than they should. But reported figures rest on the broken events (ruling C):

- **M7**: every count M7 reports rests on the 420 (run 3: 440) checks with `form` `null` and their compiles; the
  long cap's settled count rests on its 20 timeouts with no re-run.
- **M8**: the report's line "is_replay True" rests on the replay event that breaks R4.
- **M10 phase A**: the survivors (`input:survivors`, seq 4407) and the report source (seq 4409) read the 2768 cells
  that break C3.runner. What the break means is that "this cell ran this runner" is in the log only as the
  payload's name: the runner input at seq 24 holds the same file, sha256 and nine data files, and no cell reads
  it. Replay still checks the files' sha256.
- **M10 phase C**: its findings rest on two script sources (seq 4, the re-draws; seq 5, the controls and 11.5's
  comparison) that hold re-drawn records and verdicts as text, not as draws or cells (section 8).

**What is done: each is recorded against the filed run and left.** `breaks_on_file.json` lists, per log, the seqs
of each property's breaks and why each is left; the test asserts that the checker's breaks on each log are
exactly those. Why none of these runs is made again:

- **M7**: five cells have moved between a timeout and a settled outcome across the runs on hand (index, M7); a new
  run would not reproduce the kept one, from which M7's stored cells are derived.
- **M8**: its checker cells can move the same way, and the report, its head and its cells file are asserted
  against the record (`test_run_of_record_*`).
- **M10**: phase A had to be filed before the opening; one made now would be filed after it. Phase C's
  `prior_record` names phase A's head and sha256, and phase C was made once, at the opening.

### 7.3 Logs written again: the changes, and what the checker found

| Driver | Breaks the first version expected | Change | Test file, after the change (first build; then the review's round) |
|---|---|---|---|
| `m3_driver.py` (M1's record; the second run) | P2; R5; P3.vary | `statement()` reads its source; `replay.py` | `test_m3.py`: 28 passed (after the grammar changes of 7.6); both records conform. Review's round: 29 passed (the raw grounds' properties asserted) |
| `m4_driver.py` | P2 30; R5 | the statement reads its source | `test_m4.py`: 27 passed; conforms. Review's round: 27 passed |
| `m5_driver.py` | N1 only | none | `test_m5.py`: 44 passed; both copies conform, N1 on M1's. Review's round: 44 passed; N1 8 on M1's copy, as filed in its entry |
| `m6_driver.py` | P2 28; R5; N1 | the statement reads its source; the replay names the kinds it leaves out (compiles, checks: M6 10 item 9) | `test_m6.py`: 25 passed; conforms, N1. Review's round: 25 passed; N1 7, as filed |
| `m6b_driver.py` | P2 296; R5 | as M6 | `test_m6b.py`: 83 passed and 2 failed in the whole run; the 2 (its record tests, 7.6) pass with the ground written raw; conforms. Review's round: 86 passed (the raw ground's properties asserted; the replay leaves out compiles and checks, `is_replay` false) |
| `m7_driver.py` | P3.question, C9, C2.form; C2.rerun (long cap) | jobs carry their question; checks carry the job set's form; the long cap's call says `rerun_on_timeout: false` | `test_m7.py` without the 13 tests that build its live record: 22 passed. The whole file, run by the coordinating session at `9b44509`: 35 passed in 3328.25 s; the live record conforms and the pins of run 2 hold. Review's round: the driver is unchanged; only the conformance call changed (it names its entry), and the file without its 13 live-build tests: 22 passed, 13 deselected |
| `m8_driver.py` | P2; R5 | the statement reads its source; the replay names the checks as left out (decision 23), and its summary carries `left_out_kinds`; in the review's round, a compiler's refusal names `refuses: compile` | `test_m8.py`: 40 passed (first run: 2 errors, 7.6); the reference and trial runs conform. Review's round: 40 passed (first run: 1 failed, 7.6) |
| `m9_driver.py` | P2 9; R5 | the statement reads its source | `test_m9.py`: 37 passed; conforms. Review's round: 37 passed |
| `m10_driver.py` | C3.runner, W4, R5 | runner cells read `claim_m10`'s runner input; a refused block is filed under the parser (`W_PARSE`) with the reader named; phase C's controls source and its one-part replacements read the `prior_record` input (O4, P1); in the review's round, refusals are counted by `refusal_by` (1.5) | `test_m10.py`: 46 passed (first run: 3 failed, 7.6); the fixture run's phases A and C conform. Review's round: 47 passed (the refusal count's test added) |

After these changes the first version expected every log written again to conform with no known list. Two
consequences of the rulings follow for the milestones' tests: a replay that leaves a kind out now says
`is_replay` false (R4). The first build's assertions in `test_m6b.py` and `test_m8.py` passed either way (review
1.10); they now pin the kinds each run leaves out (ruling 1.10). M6b's record, opened: it holds compiles and checks, and
its replay's `left_out.kinds` names exactly `compiles` and `checks` (M6 10 item 9), so `is_replay` is false. M8's
reference and trial runs: the checker route does not run (the test asserts it for the reference run), nothing is
left out, `is_replay` true; M8's checker case: the route runs, `left_out.kinds` names `checks` alone, `is_replay` false.

### 7.4 Digests another milestone asserts that the changes move

- **Event digests of logs written again** change on every run (each holds its time); no test pins one.
- **`m10_driver.py`** is pinned by `code_digests_before_replies.json` and the chain of `code_changes.json`: the
  change has a new entry in `code_changes.json` naming the digest before and after and the run that prompted it.
  Phase A's runner references already name an older driver, so the change makes nothing newly `other version`.
- **`m8_driver.py`** is named with its sha256 in 882 references of M8's run of record: 432 runner cells' and 406
  compiles' `data_files`, 43 statement parsers and the runner input (reading B3). After the change a replay of that
  record would report all those rows `other version`. No test replays the M8 record on file.
- **`m7_driver.py`** is named in the kept records; run 3 names the current file, so after the change run 3 would
  replay `other version` as the main record and the long cap already do. No test replays the kept records.
- **`m3_driver.py`, `m4_driver.py`, `m6_driver.py`, `m6b_driver.py`, `m9_driver.py`** are named only in logs
  written again, with the changed file.
- **`record.py`, `replay.py`, `cells.py`, `schema.py`**: no log on file, no `code_digests` input and no expectation
  names their sha256.
- **Content digests** do not change: reads are not in a content digest, M7's question goes into the job set (which
  has none) and not into the spec, and `compiled_digests_m7.json` pins specs, which are unchanged.

Reported figures a re-run moves (the review, 1.5 and 2.3):

- **M10's `refusals`** (`report/phase_a_statements.json`): the first build's driver counted a refusal by its writer,
  so filing a reader's refused block under the parser moved `by_readers` from 1 to 0 and `other` from 0 to 1, and
  `code_changes.json`'s entry for that change said wrongly that no count changes. **Put back** (ruling 1.5):
  `summary_statements` counts a refusal as a reader's when its payload names the reader (the form since schema 1)
  or its writer is a `model` (the form on file); a test holds the count on a case of each form and against the
  filed figure. A new `code_changes.json` entry names the change and corrects the earlier entry's sentence, which is
  left as written.
- **M8's `is_replay`** (`fixtures/m8/report/report.json` and `report.txt`, "is_replay True"): a re-run of the run
  of record, whose checker route runs, reports `is_replay` false and adds `left_out_kinds` naming the checks.
  **Left to move**: the filed line rests on the replay event that breaks R4 (7.2), and the re-run's value is the one
  R4 asks. M8's tests build the reference and trial runs, whose checker route does not run (`is_replay` true,
  nothing left out), and the checker case, whose route runs (`is_replay` false, the checks left out); the M8 record
  on file is not made again.
- **M8's compile refusals** now hold `refuses: compile` (3.2); no figure counts that field.

### 7.5 What anchors a log

- **A log on file**: its sha256, number of events and head are kept in `logs_on_file.json` and asserted by
  `test_record_schema.py` (ruling C). A rewrite of events in the middle with every later digest remapped passes
  every property of this file (reading C, case 5b); the sha256 is what catches it, and git's history, and for
  phase A also phase C's `prior_record`. The known list catches some removals too, because its breaks are listed
  by seq: a removal before a listed break shifts it (new and gone), and the removal of a listed break makes it gone.
  A removal after the last listed break, or from a log with none, passes the known list; the anchors catch every
  case (review 2.1).
- **A log written again**: nothing anchors it but the test that writes it. Each test asserts what its milestone
  expects of the content (its `expected_*.json`) and that the log conforms; neither would see a rewrite of the
  chain made between the writing and the check, which no one is placed to make.

### 7.6 Expected and found

What the checker was expected to report was filed in `expected_reports.json` before it was run on the logs
written again. On the six logs on file it had been run once while it was being built, before that file was
written; the expectation filed for them is section 7.2 of the first version with what rulings A3, A5 (ii) and A6
add. Where the runs differed:

- **M8's R1 and R4** on the logs on file were noticed from that first run, not foreseen.
- **M1's record** broke three rules of the first version's grammar on its first run: an `assignment` input filed
  by a script (3.3 had given person or model), a check of built IR with `form` `built_ir` (the build had read 4.5's
  "`built_ir`" as null; 4.5 had it right), and `at_state` compiles reading X008's source as their account (C1 had
  allowed a source only for `compile_down`). The grammar was widened (3.3: every person-or-model role also a
  script's; C1.source: only `one_target`), not the driver changed: each form is what M1 was specified to file. This
  is the grammar ratifying what was built (section 11).
- **M6b's record tests** (`_small`) built their ground with `append`; its statements name no source and its cells
  no runner, so `append` refused the ground (G1). The ground is now written raw (ruling A1); the probes are refused
  and the searches accepted as before.
- **M8's checker case**: a compiler's refusal reads the inputs the compile would have read (bound setting, prefixes,
  run, target), which 3.2 had not listed for a refusal (G2). The grammar was widened (3.2), not the driver changed.
- **M10**: phase C's one-part replacements name their survivor's statement in phase A, a digest of another log (P1);
  the controls source read the `prior_record` input, which 3.2 had not listed for a source (G2); and a test's opened
  statement held no `id` and `name` (G1). The driver now has the replacements read the `prior_record` input, P1
  allows a digest of another log to an event that reads one, a source may read it, and the test's statement holds
  its id and name. The two logs of phase C on file are unaffected (phase C stopped before making a replacement).
- `test_m1.py`, `test_m2.py` and `test_manifest.py`: 92 passed together, unchanged.

**The review's round.** `expected_reports.json` now holds, for each log written again, the breaks and notes
`assert_conforms` asserts (ruling 1.11; thirteen entries: M1's record, M3's second run, M4, M5's two copies, M6,
M6b, M7's live record, M8's reference and trial runs, M9, M10's phases A and C), filed before the checker ran on
any of them in this round; the six logs on file keep their entries, unchanged. Every entry's breaks are none; the
notes are N1 8 on M5's copy of M1's record and N1 7 on M6's. Where the round's runs differed from it, or from what
was expected of the code:

- **Ruling 1.8's cases met**: none. No record written again in this round files a `variant` or `account_block`
  input by a script that breaks O2 or O3 (M6b's script-filed account blocks come before its first cell and read
  sources only), and no driver files a judgment's role by a script outside SCRIPT_JUDGMENT (M1's record, and M6,
  M6b and M8's restatement judgments, are in that form). No driver was changed and no case named in the grammar
  beyond 3.3's table. M7's live record was not built in this round; its driver is unchanged, and the three kept
  records it wrote hold the same breaks as before (7.2).
- **M8's reference run**: the test first asserted that its checker route runs; it does not (no account of a reply
  has a route), and the test now asserts that, with nothing left out (1 failed on the first run).
- **The COMPARED test (ruling 1.4)** found that a check's `rerun`, which `COMPARED` lists, was not compared when the
  first call did not time out; `replay.py` now makes that row `different`. It was built on M7 run 3's compile and
  check (seqs 861, 862). Its compile row came out `different` before any change, because the loader record filed
  is not the one `loader_record` gives for the spec as the log stores it: the loader's lists follow the spec's key
  order, and the log stores the spec with its keys sorted. In 120 compiles sampled from M7 run 3 and M8's run of
  record, the two are equal up to the order of lists and never as filed. Replay is unaffected where the recompiler
  rebuilds the spec, as the milestones' recompilers do (M8's replay of its compiles is `same`); a recompiler that
  returned the stored spec would make every compile row `different`. The test uses the loader record of the stored
  spec.
- `test_record_schema.py`: 41 passed. `test_m1.py`, `test_m2.py` and `test_manifest.py`, run one at a time because
  `schema.py` changed what `append` refuses: 8, 17 and 67 passed, unchanged.

## 8. What is left to tests by example, and why no property covers it

- **That a filed result is the one the code returns.** A check's `result`, a runner cell's verdict, a draw's
  record, a comparison's `match`, a tolerance: the log holds them and cannot recompute them. Replay does.
- **Replay's comparisons themselves** (leads 41, 90): replay stores the sha256 of what it compared, not the
  replayed result, so the log cannot show that two values were compared rightly. R5 and R6 make the replay event
  say what was and was not compared.
- **Replay's refusals** (leads 34, 35): a replay that refuses files nothing. C2 keeps such calls out of the log;
  the refusal is `cells.run_recorded`'s.
- **That a parser gives a statement's content from its text**, and **that a statement reads every statement its
  references resolve to**: the language's, which the package does not know (B1).
- **The names a cell writes beside its reads** (`account`, `world`, `claim`; M8's `X.W0`; lead 54's
  `claim_index`).
- **Order beyond reads** (M6b 6.2, lead 68; M7 3.5, lead 76): only O2's order is a property.
- **Who a writer is** (decision 12; leads 73, 74).
- **What code reads from disk** (leads 32, 95): files are named by sha256 in references; a file a runner reads
  and does not list (`gen_runner` reading `expected_m9.json`) is outside the record.
- **Phase C's findings held as text** (ruling C): seq 4's re-drawn records and seq 5's control verdicts are in
  sources, not draws or cells; no replay reaches them, and O4 asks only that seq 5 name, by `prior_record`, the log
  whose draws it used.
- **A rewrite of events with every later digest remapped**, or the last events dropped with the head rewritten
  (13b, B12): consistent from the log alone; caught for the logs on file by their filed sha256 (7.5) and by git, and
  in some cases by the known list (a removal before a listed break, or of one; 7.5).
- **Derived statuses** (leads 20, 22, 23, 31), **the cells files** (leads 1, 77, 78), **retention** (lead 57).

## 9. Choices

### 9.1 The owner's, by theory section 9, as this specification takes them

| Item | The choice here | Where |
|---|---|---|
| 2 (who admits; the boundary) | as the M2 specification: an admission is a person's; machine writers `inside_beta` by definition; a person or model states its tag, no default | W2, C8 **(the specification's own)** |
| 4 (S-5: when a family is fixed) | a family read by a check is filed before it; a family no check reads may come after the cells and is noted, not refused | C2, N1 **(the specification's own)** |
| 6 (b) (how a timed-out cell counts) | not answered here: the record keeps the outcomes S2 gives a timed-out cell and replay's two timeout outcomes; how they count in Pres stays with each milestone. What the record adds is narrower: whether a timed-out call was to be re-run is said in the call (`rerun_on_timeout`) (reading B9) | C2.rerun, R2 **(the specification's own)** |
| 8 (what "blind" means) | read no verdict-bearing event through declared reads; a `draw` is data, not a verdict; a machine's source stating outcomes is verdict-bearing; a search reaches verdicts only through its bits | 2, O1 to O4, S2 **(the specification's own)** |
| 10 (a machine adding variants by the footprint rule) | M7's operator-filed `variant` inputs are allowed, and several of them may be one compile's accounts when equal outside `label` | 3.3, C1.several **(the specification's own)** |

### 9.2 The specification's other choices

- `load` keeps schema 0; `append` and the checker apply schema 1 (6.4).
- Breaks on the logs on file are recorded and left (7.2).
- Where milestones differ, the M2 specification's form is taken unless a later form carries something it cannot
  (M7's several equal variants, M10's refiling, opened and filled statements, M7's worlds as values of a source).
  Two exceptions take a later form over the M2 specification's on purpose (reading B5): a statement reads its
  source (M3 as built 5.3, lead 44, M10), and a source may read runner cells and draws (M10's reports).
- The grammar was widened where M1's record files a form nobody had refused (7.6).
- `is_replay` is false on `not recompiled` and on a kind left out (R4).
- P1 is checked through the closure, with P2's fixed list of places read directly.

## 10. What the build touched

| Code | Change |
|---|---|
| `schema.py` (new, about 830 lines) | the grammar and every property `check_event` decides |
| `logcheck.py` (new, about 230 lines) | reading, L4, L7, the notes, the report, the command |
| `record.py` | `append` calls `schema.refuse` after its own rules and keeps the schema's state; `load(schema=1)`; about 25 lines |
| `replay.py` | `DRAW_META` (lead 90); `diff_fields` on key presence (41); `replayed_sha256` on statement and compile rows (36, 37); derived rows always with both values (38); `left_out` by kind and key with reasons, and `left_out.kinds` (A3, A6); `is_replay` (29, A6); `vary_event`'s digests (28, 40); about 80 lines |
| `cells.py` | `run_recorded` refuses `indices_differ` and `call_not_replayable` before the timed call (34, 35); about 12 lines |
| `variation.py` | `record_check` calls the schema's O1 to O3 (A4); about 20 lines |
| drivers | M3, M4, M6, M6b, M8, M9: a statement reads its source (one line each); M6, M6b, M8: the replay names the kinds it leaves out (2 to 5 lines); M7: the question, the form, `rerun_on_timeout` (about 12 lines); M10: the runner read, the refusal's writer, the controls' and replacements' reads (about 14 lines), and an entry in `code_changes.json` |
| tests | `test_record_schema.py` (new); `raw_writer.py` and `conforms.py` (new); one conformance test in each of `test_m3.py` to `test_m10.py`; `test_m3.py`'s refusal grounds (`small_record`, `small_cells`, the grounds inside two refusal tests) written raw (A1); `test_m6b.py`'s record ground (`_small`) written raw; `test_m10.py`'s opened statement given its id and name; the assertions on partial replays in `test_m6b.py` and `test_m8.py` |
| fixtures | `record_schema/expected_reports.json`, `breaks_on_file.json`, `logs_on_file.json` (new) |

The review's round (section 13) touched:

| Code | Change |
|---|---|
| `schema.py` (now about 990 lines) | malformed fields as breaks (`guarded`), an integer `seq` (1.1, unsure item); the other log matched by name, P1's allowance against it, a copy's form and its one `prior_record` (1.2, 1.6); R1, R4, R5 by compared keys and 64 hex characters, `update_component` out of `COMPARED` (1.3, 1.4); script-filed `variant` and `account_block` as subjects, O4 as stated (1.7, 1.8); `SCRIPT_ROLES` and SCRIPT_JUDGMENT, a refusal's reads by the kind it names, C1.source by reach (the widenings); `C2.v0` in `PROPERTIES` (2.5) |
| `logcheck.py` | reads bytes, a non-ASCII line an L1 break (1.1); the other log matched to the input naming it, L7 when none matches; a copy checked against its own `prior_record`'s log (1.2, 1.6) |
| `replay.py` | `update_component` in `KEY_REASONS` (1.4); a check row is `different` on `rerun` when a re-run is filed beside a first call that did not time out, so that `rerun`, which `COMPARED` lists, is compared (1.4: the COMPARED test found it was not) |
| `variation.py` | `record_check` takes every blind subject (1.8) |
| drivers | M8: a compiler's refusal names `refuses: compile` (the widenings); M10: `refusal_by` and `refusal_counts` (1.5), with a new `code_changes.json` entry. The M7 driver is unchanged |
| tests | `conforms.py` takes the entry and the prior log (1.2, 1.11); every conformance call names its entry; `test_record_schema.py` gains the controls of 1.1 to 1.9, the COMPARED test and the narrowed widenings; `test_m3.py` and `test_m6b.py` assert the checker's properties on their raw grounds (2.2); `test_m6b.py` and `test_m8.py` pin the kinds each replay leaves out (1.10); `test_m10.py` holds the refusal count (1.5) |
| fixtures | `expected_reports.json`: `written_again` by entry, breaks and notes, asserted (1.11) |

Audit 17's scripts under `semantics/audit/17_leads_on_the_built_milestones/scripts/` are an audit's filed scripts
and are not changed: they were run against the commit the audit names (`record_probes.py` builds grounds that
`append` now refuses before its probes are reached). The controls taken from them are written again in
`test_record_schema.py` (ruling A1); those for the comparison, opening and admission rules (C5, C7, C8) were not,
until the review found it (2.8) and ruling 1.9 added them.

The rulings' two items to find out in the build:

- **M10's draw runner and `world`**: phase A's fixture run's draws replay `same` with `world` compared (the M10
  test's assertion on the replay counts holds); M9's draws too.
- **Lead 41's change**: no row of the re-run logs turned `different` (M3's, M4's, M6's, M9's and M10's replays
  are asserted `same` by their tests and pass).

## 11. What this does not settle, and what cuts against it

- **The properties are over declared reads** (ruling A5 (iii)). A writer that reads a verdict and declares nothing
  passes O1 to O4: the log shows what an operator was handed as the filer says it, not what its process could
  reach. That is settled only by running the operator apart, with nothing else in reach, which is the second
  pass's next item and not this one. The guard inside M6's and M6b's processes is not a boundary (lead 59).
- **"Verdict-bearing" is a list, and an outcome source is found by reading JSON.** A kind added later that holds a
  verdict must be added, and a machine's source that states outcomes in a text that is not JSON, or by other
  words, is not seen.
- **O4 is weaker than "names the cells".** It asks that an outcome source read at least one verdict-bearing event
  or a `prior_record`; it does not hold that every outcome the text states is among its reads, because the package
  does not read the text (ruling 1.7). A source stating a hundred verdicts and reading one cell passes.
- **The grammar ratifies most of what was built.** Where a milestone wrote something, 3.2 and 3.3 allow it unless a
  specification said otherwise. The build widened it further when M1's record broke it (7.6); the review's rulings
  narrowed the widenings again (3.2's refusals by the kind they name, 3.3's script roles, C1.source by reach), but
  the narrowed grammar still allows every form a record on file or written again holds. The narrower choice would
  have changed more drivers and found more breaks on file.
- **A script's filing says who filed, not who wrote.** For the roles 3.3 lists as "files" (M1's fixture values, and
  a `restatement_judgment` in the form SCRIPT_JUDGMENT), the writer `script` says which process put the input in
  the log, not who wrote or judged what it holds; the value's own `stated_by`, where there is one, says more, and
  the log cannot check it (ruling 1.8).
- **Closure is generous.** P1 allows a payload to name anything in the read closure, and an event reading a
  `prior_record` input to name a digest that is no event of its own log; with the other log handed in, the digest
  must be of one of its events (ruling 1.2), but any of them, not one the event could have used.
- **What `append` alone lets through** (ruling 1.2). `append` is handed no other log, so a driver can write: an
  event that reaches a verdict only through a `prior_record` (O3 and S2 see reach unknown, not a break); a digest of
  no event of either log beside a `prior_record` read (P1's allowance); a `prior_record` input whose sha256 or head
  is not the named log's, and a copy whose payload is not the other log's (L7). Each is a break when the checker is
  run with the other log handed in, as `assert_conforms` runs it on every log a milestone's test writes; a log
  written outside those tests and only loaded is held to none of them.
- **`rerun_on_timeout` is the call's word.** Only the schema reads the flag (C2.rerun); `cells.with_rerun` and
  replay do not. Nothing holds it to M7's long cap, the one place it is meant for: any call that says it switches
  C2.rerun off for itself (the review's unsure item).
- **Load stays loose.** A log written under schema 1 and then edited to break a property still loads under schema
  0; tests run the checker, a caller that only loads does not.
- **R1 makes partial replays say so, not stop.** A replay that leaves out a kind with any reason is accepted, with
  `is_replay` false; the reason is the caller's text.

## 12. The reading, point by point

| Point | What was done, or why not |
|---|---|
| A1 test grounds refused by `append` | Done: `append` is not weakened; grounds that exist to set up a refusal are written by `tests/fable_constructor/raw_writer.py`, and each such test says which property it expects (`test_m3.py`'s grounds; `test_m6b.py`'s probe ground). Audit 17's scripts are left as filed and the controls taken from them written again (section 10). Corrected after the review (2.2): the docstrings had named the properties partly wrongly and no test asserted them; `test_m3.py` and `test_m6b.py` now assert the checker's set of properties on each raw ground |
| A2 L7 and "conforms" | Done: conforms means no break other than those listed for that log; the checker takes the other log's known list; the field names are `{event_digest, file, seq, sha256}` (4.1) |
| A3 R6 | Done: `replay.py` writes a `left_out` naming every key and kind not compared; every replay on file has its R6 line in `breaks_on_file.json`; the sentence that every other property holds is corrected (7.2) |
| A4 O3 and S2 local | Done within one log: `append` applies them to what its own log decides; across logs they are the checker's with the other log handed in (6.4; ruling 1.2). `variation.record_check` calls the schema with its verdict list, and since ruling 1.8 takes every blind subject (machine-filed account statements, a script's `variant` and `account_block` inputs) where the old one took operator events only. What was compared (review 2.6): its result where it is called, which is empty in each, as the old one's was: on M6's record (`test_m6.py` asserts it), on M10's fixture run (the driver stops on a non-empty result) and on `test_m10.py`'s small case; M6b does not call it. No record was run through both the old and the new |
| A5 what "read no verdict" covers | (i) Done, widened by ruling 1.8: O2 and O3 apply to every machine-filed account statement and to a machine's `variant` and `account_block` inputs (4.7). (ii) Done to this extent (ruling 1.7): O4 asks that an outcome source read at least one verdict-bearing event or a `prior_record`; it does not hold that every outcome the text states is among its reads, because the package does not read the text (4.7, section 11). Phase C's seq 5 breaks it and is recorded and left, and M10's driver now reads the `prior_record` input there. (iii) Section 11 |
| A6 a replay that compares nothing | Done after the review (1.3; the first build had accepted a replay whose `left_out` named every compared key, `is_replay` true): R1 asks a row for every event of each kind or a `left_out.kinds` reason, and refuses a replay with no row or with no compared key left to compare; `is_replay` is true only when every kind is covered and `left_out` names no compared key. M6, M6b and M8's drivers give their reasons |
| A7 L3 restarts | Done (4.1); a control edits two events and both are reported |
| A8 P1 on digests inside strings | Done: only a string that is wholly a digest is a reference; phase C seq 5's 267 digests in its text are text |
| A9 C2 sub-identifiers | Done: C2.v0 (record.py's own rule on a check, named in 4.5 and in `schema.PROPERTIES` after the review, 2.5), C2.form, C2.rerun, C2.ledger, C2.indices (and C1, C3, P3 likewise); a break is kept per sub-identifier per event |
| A10 the forms of 3.2.1 | Done: told apart by payload keys in a stated order (3.2.1); a refiling's `source` is checked to be the refiled statement's |
| B1 61 roles | Corrected: 48 |
| B2 schema 0 | Corrected (section 2): the rules the logs on file load under, not those all were written under |
| B3 the 882 references | Corrected (7.4): 432 runner cells, 406 compiles, 43 parsers, 1 input; the compile rows would also be `other version` |
| B4 the head beside an `.xz` | Corrected (6.1): the `.xz` is stripped |
| B5 9.2's rule and its exceptions | Corrected: the two exceptions are named (3.4, 9.2) |
| B6 leads missing and covered in part | Corrected: 54, 59, 73, 74, 95 added; 19, 24, 35 marked in part (section 5) |
| B7 R7's pairing | Corrected: the log decides label, fields and differ; the key is the caller's; null sides allowed (4.6) |
| B8 the directed refusal | Moved: under W4 (4.2) |
| B9 theory 9 item 6 (b) | Corrected: the record's choice answers a narrower question, said in 9.1 |
| C1 figures resting on broken events | Done: the "left" lines say which figures rest on them (7.2) |
| C2 phase C's findings as text | Done: section 8 names them |
| C3 a rewrite with digests remapped | Done: section 8 says it passes every property; the sha256 and head of every log on file are filed in `logs_on_file.json` and asserted; 7.5 says what anchors a log written again (nothing but its test) |
| D case 1a, 1d | Refused by O2 and O3 (a control) |
| D cases 1b, 1c | Now refused: 1b by O4, 1c by O2 and O3 (controls) |
| D case 2 | Refused by L5 (P2 for a source not read); cannot be made otherwise |
| D case 3, an empty replay | Now refused by R1 (a control) |
| D case 4 | Refused by C4 (record.py's `_draw`) and, for 4c, by C4's added rule (a control) |
| D case 5, a removal with the chain mended | Passes every property, as section 8 grants; caught for logs on file by `logs_on_file.json` (7.5), and in some cases by the known list (review 2.1) |
| E1 `operator_family`'s writer for M6 | Model or script, with the union of the reads (3.3) |
| E2 "as `record._search`" and the like | Said: G1 asks the fields of 3.2; record.py's rules are reported under C4 to C7 and S1 (3.2) |
| E3 a `compile_down` compile reading a source and variants | Said: the variants are the accounts when any is read (C1) |
| E4 R2's "earlier opening" | Said: the same as the code's for a replay filed at the end of its log (R2) |
| E5 L6 with equal times | Said: allowed (3.1) |
| E6 O3 across logs | Ruled and built in the checker: followed through `prior_record` when the other log is handed in, a note when not (2, 4.7). Not in `append`, which is handed no other log (6.4, section 11; ruling 1.2); `assert_conforms` hands the other log in and fails on the note |
| F, what section 10 did not list | Listed now (section 10): the test grounds, `variation.py`, `DRAW_META`, lead 41's change, the `left_out` entries |
| The unsure items | O3 and S2 across logs: built as ruled. M10's draw runner and `world`, and lead 41's effect on re-runs: found in the build (section 10) |

## 13. The review of the build, point by point

A second agent reviewed the build at `9b44509` (probes of its own, re-runs of the milestones' tests, mutations of
the fixtures); the coordinator ruled on each point. Every point of the review and every ruling on the widenings of
7.6 has a row. "Done" means the ruling is carried out as given; "done otherwise" says how and why. [Marr:I]

| Point | What was done, or why not |
|---|---|
| 1.1 the checker stops at malformed lines | Done: each check of `check_event` runs guarded, and a field of the wrong form is a break of the property that covers it, G1 where none does, on the checker and on `append` (`RecordError`); a line with a byte outside ASCII is an L1 break and is read on (4, 4.1, 6.1). Controls in `test_malformed_fields_are_breaks_not_errors`: `source` a list (P2), `refiles` a list (P2), `copied_from` not an object (L7), a non-ASCII byte (L1) |
| 1.2 `append` across logs | Done: `append` decides O3 and S2 within its own log only (4, 6.4, section 12 rows A4 and E6); with the other log handed in, P1's allowance asks a digest of that log's events and a `prior_record` naming a log other than the one handed in is an L7 break (4.1, 4.4); `assert_conforms` hands the other log in and fails on N2 (1, 4.9, 6.4); section 11 says what `append` alone lets through. Control: `test_across_logs_is_the_checkers_with_the_other_log` |
| 1.3 a replay that compares nothing | Done: R1 refuses a replay with no compared key left to compare; R4 asks that `left_out` name no compared key; R5 asks 64 hexadecimal characters (4.6). Controls in `test_a_replay_compares_something`, the review's probe 2 among them |
| 1.4 R6 circular; `update_component` | Done: `update_component` is left out with its reason (`replay.py` passes it as filed to both sides of the derivation and does not recompute it); `test_the_compared_keys_are_what_replay_compares` builds a record with one event of each of the five kinds with rows (a statement, a compile, a check, a runner cell and a draw) that replays `same`, changes each compared key in turn (at least fourteen) and finds that row not `same`; R6 says `COMPARED` is a declaration held to the code by that test (4.6). The test found `rerun` not compared, and `replay.py` was changed (10, 7.6) |
| 1.5 M10's `by_readers` | Done: the count is by the reader the payload names, or a `model` writer for records filed before; `test_refusal_counts_are_the_same_for_either_form` holds both forms and the filed figure; a new `code_changes.json` entry corrects the earlier one's sentence; 7.4 says what moved and was put back |
| 1.6 L7's copies | Done: a `copied_from` in an event reading no `prior_record` input is an L7 break, and a copy is checked against the log of the `prior_record` it reads, no other (4.1). Controls from probes 4 and 4c′ in `test_copies_are_checked_against_their_own_prior_record` |
| 1.7 O4 | Done: an outcome source may read another outcome source; the rule is stated as what it is in 4.7 and section 11, and section 12's row A5 (ii) says the ruling is carried out to that extent. Control: `test_o4_as_built` |
| 1.8 a machine's `variant` or `account_block` | Done: both are subjects of O2 and O3 (4.7; `variation.record_check` too). No record written again broke, so no driver changed and no case was named beyond 3.3's table (7.6); section 11 says that for a script's "files" role the writer says who filed the input. Control: `test_a_scripts_variant_and_account_block_are_subjects` |
| 1.9 controls for C5, C7, C8, R7, P3.vary | Done: `test_c5_c7_c8`, `test_r7_and_p3_vary` (the review's `probe_vary` cases); and `test_c2_v0` for 2.5 |
| 1.10 partial replays in M6b and M8 | Done: M6b's record holds compiles and checks, and its replay leaves exactly those out, `is_replay` false; M8's runs with checks assert `left_out.kinds` `{checks}` and `is_replay` false, those without none and true (7.3) |
| 1.11 `expected_reports.json` | Done by asserting it: `assert_conforms` takes each log's entry and asserts its breaks and notes; `notes_expected` is folded into the entries (1, 7.6) |
| 2.1 a removal and the known list | Corrected: 7.5, section 8 and section 12's row D case 5 say the known list catches some removals |
| 2.2 the raw grounds' docstrings | Corrected: the docstrings of `test_m3.py`'s `small_record` and `small_cells` and `test_m6b.py`'s `_small` name what the checker reports, and `test_raw_grounds_break_what_they_say` (M3) and `test_small_ground_breaks_what_it_says` (M6b) assert the set of properties |
| 2.3 M8's `is_replay` | Corrected: 7.4 lists it as a reported figure a re-run moves, left to move because the filed line rests on the R4 break |
| 2.4 C3.account | Corrected: "a `statement:account` or a `source`", with why (4.5) |
| 2.5 `C2.v0` | Corrected: named in 4.5 and in `schema.PROPERTIES` (with every sub-identifier, `schema.SUB_IDS`); a control |
| 2.6 row A4 | Corrected: the row says what was compared |
| 2.7 rows A6, E6 and 6.4 | Corrected, with 1.2 and 1.3 carried out |
| 2.8 "one control per property" | Corrected: section 1 says which properties have controls and where the others are held; section 10 says the C5, C7 and C8 controls came with 1.9 |
| Unsure: `seq` `7.0` | Done: L3 asks an integer (4.1); control `test_seq_is_an_integer` |
| Unsure: `rerun_on_timeout` | Left as built; section 11 says nothing holds the flag to M7's long cap |
| Unsure: M6b's replay | Settled under 1.10 |
| Unsure: M7's live record | The coordinating session's run of the whole of `test_m7.py` at `9b44509`: 35 passed in 3328.25 s; the live record conforms (7.1, 7.3). This round changed only the test's conformance call (it names its entry), not the driver; the file without its 13 live-build tests was run (7.3). The long test should be run again for the changed call |
| Widening: a script filing a person-or-model role | Narrowed: a script may file only the roles 3.3's table lists, each marked computes or files; the roles that hold a judgment stay with a person or a model (a control: a script filing `restatement_judgment`, `steering_reading`, `retention_criterion`, `criterion_table`, `contrary`, `target` or `base_world` breaks W4). **Done otherwise in one place**: M1's fixture script files a `restatement_judgment` that says nobody judged it, and M6, M6b and M8 file one so; that is a script filing a judgment's role, which M1's specification has it do. Per ruling 1.8, the grammar names the case narrowly (SCRIPT_JUDGMENT: the value's `stated_by` is the script's own name) rather than changing M1's record |
| Widening: a refusal's reads | Done: a refusal names the kind it refuses (`refuses`; a statement where absent, as every refusal on file) and may read what that kind may read; a `refuses` that is no kind is G1 (3.2). M8's compiler refusal now names `refuses: compile`. Control in `test_the_widenings_as_narrowed` (the review's probe 7b: a script refusal reading a job set and an account breaks G2 unless it names `compile`) |
| Widening: a source reading `prior_record` | Stands, under 1.2: with the other log handed in its reach is that log's |
| Widening: P1's allowance | Stands, under 1.2: with the other log handed in the digest must be one of its events (the review's probes 3 and 3b) |
| Widening: C1.source | Done: an `at_state` compile's source account must reach no verdict-bearing event (4.5); the review's probe 7c is the control |
