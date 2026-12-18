---
title: "Constructor bridge 15: specification of the record's rules as a schema of events with a checker that runs over a whole log (second pass, first item)"
created: 2026-12-18
status: draft
method: "LLM-assisted. Written by the agent given the second pass's first item, before any code of it, from the two record specifications (05_m2_language_and_record_specification.md sections 3 and 4, 06_m3_record_as_built.md), the record sections of the M4 to M10 specifications (07 section 5, 08 section 2.1, 09 sections 8 and 10, 10 sections 6, 9.5, 16 and 17, 13 section 7 and 16, 14 decision 2 and section 12), the index's paragraphs on M3 to M10, audit 17 (00_index.md and leads.jsonl), src/fable_constructor/record.py, replay.py, variation.py and derive.py, and the drivers under tests/fable_constructor/fixtures/. The grammar was read from the code and checked against logs: the six logs on file (M7's three kept records, M8's run of record, M10's phases A and C) and the logs written by running, in a scratch folder, the drivers of M3 (its second recorded run, build_m2_record), M4, M6, M6b and M9 as their tests call them. A prototype of the properties (working notes outside the repository) was run over those eleven logs; the counts in sections 7 and 8 are its output, observed and not asserted. M1's record (M3's build_m1_record, eleven minutes), M5, M7's, M8's and M10's live runs were not run for this specification; what they write is read from their drivers. Nothing here is approved; it changes no code, no test, no fixture and no other file of the proposal."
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
now that has been tested by example: each milestone's test files a few events and shows that the record refuses
them. Audit 17 found 69 standing leads, many of them events the rules should refuse and do not. This file
specifies what replaces the examples: a **grammar of events** (section 3), **properties** over that grammar,
each decided from the log file alone (section 4), and a **checker** that runs every property over a whole log
and reports every break, not only the first (section 6). Section 5 maps audit 17's leads to properties; section 7
says what the checker is run on and what is done with each break; section 8 what stays with tests by example;
section 9 the choices; section 10 what the build touches. [Marr:A]

"The M2 specification" is `05_m2_language_and_record_specification.md`; "M3 as built" is
`06_m3_record_as_built.md`; "M*n* spec" is that milestone's specification in this folder; "audit 17" is
`semantics/audit/17_leads_on_the_built_milestones/`. The proposal's files `01`, `02` and `03` stay as they stand
(the owner); where a choice here is the owner's by theory section 9 it is stated and marked **(the
specification's own)**. Nothing in this file is approved.

## 1. What is built, and where (when the build is approved)

| File | What |
|---|---|
| `src/fable_constructor/schema.py` | the grammar of section 3 as data (kinds, writers, payload fields, input roles, the read tags each may read) and the event-local properties of section 4, as functions of one event and the events before it |
| `src/fable_constructor/logcheck.py` | the checker (section 6): reads a log without stopping at the first fault, runs every property, writes the report; a command `python -m fable_constructor.logcheck` |
| `src/fable_constructor/record.py` | `append` calls the event-local properties of `schema.py` (one definition of each rule, not two); `load` keeps the rules it has today (section 6.4) |
| `src/fable_constructor/replay.py`, `cells.py` | the changes of section 10 (leads 28, 29, 34 to 38, 41, 90) |
| `tests/fable_constructor/test_record_schema.py` | the checker on the logs on file against the list of their breaks; one control per property; audit 17's record probes as controls |
| `tests/fable_constructor/fixtures/record_schema/breaks_on_file.json` | the breaks of each log on file, filed before the checker first runs on them (section 7.2) |

The package stays case-free and language-free (M3 as built, B1): the checker knows kinds, roles, digests and
reads, never a language, a case or a runner.

## 2. Terms

- **Tag** of an event: its `kind`; for an `input`, `input:<role>`; for a `statement`, `statement:<block_kind>`
  (`statement:world`, `statement:account`, `statement:problem`, `statement:options`).
- **Machine writer**: `writer.as` one of `script`, `search`, `operator`, `checker`, `runner` (the M2
  specification, decision 13). **Person or model**: `person`, `model`.
- **Reads**, of an event: its `reads` list. **Read closure**: the events it reads, the events they read, and so
  on.
- **Verdict-bearing event**: a `check`, `runner_cell`, `comparison`, `search`, `replay` or `vary`, or an `input`
  of role `separation_bits` or `survivors` (each holds or is computed from a verdict). A `draw` is not one: it is
  records drawn from a world, data and not a verdict on an account **(the specification's own**, theory 9 item 8,
  section 9).
- **Cell kinds** (for the order rule of operators, as `variation.CELL_KINDS`): `job_set`, `compile`, `check`,
  `runner_cell`.
- **Event digest**: a string `ev_sha256:` followed by 64 lower-case hex digits. **Content digest**: `stmt_sha256:`,
  `input_sha256:`, `spec_sha256:`, `target_sha256:`, `question_sha256:`, `transport_sha256:` and the like (the M2
  specification, 13a).
- **Log on file**: a log committed in the repository (section 7.1). **Re-run log**: a log a milestone's driver
  writes when its test runs.
- **Schema 0**: the rules `record.py` holds at commit `952ed96` (what every log on file was written under).
  **Schema 1**: this file.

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
| `prev` | the digest of event `seq − 1`; `null` for event 0 |
| `at` | ISO 8601 time with offset `+00:00`; not earlier than the `at` of event `seq − 1` |
| `payload` | object |
| `digest` | the event digest: `ev_sha256:` and the sha256 of the canonical JSON of the other nine fields |

### 3.2 Kinds: who writes each, what its payload holds, what it may read

"Required" fields must be present (a field that may be empty is present as `null`); fields not listed are
allowed and not read by the checker unless a property names them. "May read" lists the tags an event of the
kind may read; reading any other tag is a break (G2). Where two milestones write one kind differently, both forms
are given and the one the schema takes is said (and collected in 3.4).

| Kind | Writer (`as`) | Required payload | May read |
|---|---|---|---|
| `source` | person, model, script | `text` (string), `sha256` (of the text's UTF-8 bytes), `language` (string) | nothing, or `source`, `statement:*`, `draw`, `runner_cell`, `input:code_digests` (M8's quoting sources read the source they quote; M10's messages, sheets, replies and reports read what they show) |
| `statement` | person, model, script, operator, search | `text`, `language`, `parser`, `block_kind`, `content`, `content_digest`, `id`, `name` | by writer, 3.2.1 |
| `refusal` | script, operator, checker | `refusals` (list) or `code` (string) | the events refused: `source`, `statement:*`, `input:operator_family`, `input:family` |
| `input` | by role, 3.3 | `role`, `value`, `content_digest` | by role, 3.3 |
| `acceptance` | person | `event` | exactly the event accepted |
| `admission` | person | `world_content_digest` | the world's statement, and anything the person read |
| `job_set` | script | `form` (`one_target`, `at_state`, `compile_down`), `target_content_digest`, `jobs` (a non-empty list of `{job, question}`) | `input:` `job_family`, `base_world`, `bound_setting`, `contract_provenance`, `query`, `run`, `scope_exclusion`, `restatement_judgment`, `assignment`, `target`; `statement:world`; `source` |
| `compile` | script | `spec`, `compiler` (`{name, file, sha256}`, `data_files` optional), `args`, `loader_record`, `spec_content_digest`, `target_content_digest`, `question_content_digest`, `transport_content_digest`, `update_component` | exactly one `job_set`; its account (C1); `input:` `bound_setting`, `prefixes`, `run`, `target`, `restatement_judgment`, `assignment`, `base_world`, `contract_provenance`, `job_family`, `port_naming`, `query`, `resource_caps`, `variant`; `source`; `statement:account` |
| `check` | checker | `result`, `rerun`, `call`, `checker`, `judgment`, `context`, `form`, `label` | exactly one `compile`, with exactly one `input:family` when the compile's job set is `one_target`, and any `input:set_searched` (M6b); or exactly one `input:built_ir` and nothing else (decision 17) |
| `runner_cell` | runner | `verdict`, `runner` (`{name, file, sha256}`, `data_files` optional), `runner_part`, `args`, `account`, `world` | exactly one `input:runner`; at least one `statement:world`; its account (C3); `input:tolerance`, `input:summaries`, `input:set_searched`, `source`, `draw` |
| `search` | search | as `record._search`, with `admission: null` written in every found entry (C6) | one `input:set_searched`, one `input:separation_bits`, two accounts (`statement:account` or `input:account_block`), nothing else |
| `replay` | script | `checker`, `context`, `summary`, `left_out`, `is_replay`, `statements`, `compiles`, `checks`, `runner_cells`, `draws`, `derived` | exactly the events of its rows (R1) |
| `vary` | script | `changed` (`{role, old: {event, content_digest}, new: {event, content_digest}}`), `pairs`, `supporting` | the old and new input, every check its pairs name, every event `supporting` names (R7) |
| `draw` | runner | as `record._draw` (M9 7.2 with its fix round's addition, M10 decision 2 (a)) | as `record._draw` |
| `comparison` | script | as `record._comparison` | draws, one `input:summaries`, one `input:tolerance` |
| `opening` | script | `salt`, `file_sha256`, `commitment`, `matches` (boolean) | exactly one `input:sealed_world` |

The writers of `job_set`, `compile`, `replay`, `vary`, `comparison` and `opening` are given above as `script`
because every one on file is; `record.WRITERS_OF_KIND` allows any machine writer, and the schema keeps that
(any machine writer) and reports the `as` in the checker's summary.

#### 3.2.1 What a statement may read, by writer

| Writer | Form | Reads |
|---|---|---|
| person or model | a block of a source | the `source` it names in its payload (P2), and the statements its references resolve to (`statement:problem`, `statement:world`, `statement:account`, `statement:options`) |
| model | the opened world of a sealed problem (M10 phase C) | one `opening` (`sealed_by`, M10 decision 2 (c)); no source |
| script | a refiling of another statement (M10's prefixed worlds, `refiles`) | the statement it refiles; it names that statement's source |
| script | a fill output (M10 section 8: `fills`, `filled`) | one `statement:world`, one `input:fill_rule`, one `draw` |
| script | an account written by rule for a world (M10) | one `statement:world` |
| operator | an operator output (M6, M10) | exactly one `input:operator_family` and the statements it was made from (O1) |
| search | a found world (M6b) | its `search` and the set's statement of the world found (`record._found_statement`) |

### 3.3 Input roles

Every role of `record.INPUT_ROLES` (61 roles) is in the grammar. "—" means the input reads nothing.
Roles not filed by any milestone run (`target_update`, `steering_reading`) keep the general rule: any writer,
reads nothing.

| Role | Writer (`as`) | Reads | Value checked |
|---|---|---|---|
| `base_world` | person, model | one `statement:world` (the base); or one `source` whose text holds it (M7) | if the value names `statement`, it is that statement's event digest |
| `job_family` | person, model, script | `statement:world` (every world it names, the base included) and the problem they belong to (`statement:problem`); or one `source` (M7: worlds as values from X010's `run.py`) | named statements are world statements, read (record.py's rule) |
| `family` | person, model, script | its members: `statement:account` or `input:variant`, each read | C10 |
| `variant` | person, model, script, operator | —; or `source`, `input:port_naming`, `input:assignment` (M7's anchor maps) | — |
| `target` | person, model | — | — |
| `assignment` | person, model | —; or one `source` (M7) | — |
| `query` | person, model, script | —; or one `source` (M7) | — |
| `operator_family` | model (the family as stated); script (the family expanded, M10) | — (M10 as stated); `statement:account`, `statement:options` (M6: the starts); one `input:operator_family` and `statement:world` (M10 expanded) | — |
| `contrary` | person, model | `statement:world` | — |
| `state_family` | person, model | `source` | — |
| `set_searched`, `stated_worlds` | person, model | `statement:world` (every world named) and, for `set_searched`, the problem | `record._world_list` |
| `separation_bits` | script | one `input:set_searched`; cells (`runner_cell` or `check`) | `record._separation_bits` |
| `account_block` | script | exactly its `source` | `record._account_block` |
| `generator_parameters` | script | exactly one `statement:world` | — |
| `tolerance` | person, model, script | —; or `input:` `draw_design`, `generator_parameters`, `seeds`, `summaries` (M9's computed tolerances) | — |
| `draw_design` | person, model, script | —; or `input:request_rule` and the reply's `source` (M10's request designs); or `input:retention_criterion` (M10) | — |
| `seeds`, `subsets` | person, model, script | —; or one earlier input of the same role (M10's expansions) | — |
| `sealed_world` | script | —; or one `input:prior_record` (phase C's copy, with `copied_from`, L7) | holds `commitment`, no world (record.py) |
| `seal_check` | script | exactly one `input:sealed_world` | — |
| `survivors` | script | `runner_cell` | — |
| `prior_record` | script | — | `{seq, digest, sha256}` of another log (L7) |
| `built_ir` | person, model | — | — |
| every other role (`bound_setting`, `contract_provenance`, `port_naming`, `prefixes`, `restatement_judgment`, `resource_caps`, `run`, `runner`, `scope_exclusion`, `code_digests`, `criterion_table`, `fill_rule`, `kind_names`, `participants`, `request_rule`, `retention_criterion`, `rounds`, `seal_conditions`, `series_treatment`, `sheet_words`, `summaries`, `units_rule`, `target_update`, `steering_reading`) | person, model, script | — | — |

Observed (prototype, re-run and filed logs): every role filed in the eleven logs read is filed with a writer and
reads within this table; `runner` is filed by a `model` writer once in M6b (X008's runner, filed as its writer)
and by `script` elsewhere, both allowed.

### 3.4 Where milestones write one kind differently, and which form the schema takes

| Kind | Forms on file | The schema takes |
|---|---|---|
| `statement` by a model naming a source | reads nothing (M3, M4, M6, M6b, M9); reads its references but not the source (M8); reads the source (M10) | the source is read (P2; lead 44). M3, M4, M6, M6b, M8 and M9's drivers add the read |
| `statement` refiled | reads the statement it refiles and names that statement's source (M10) | accepted as written (3.2.1) |
| `compile` with several accounts | one account (M3, M6, M6b, M8); two or three `variant` inputs whose values differ only in `label`, one cell serving the stated anchor list and the two the footprint rule gives when they are equal (M7) | both: one account, or several `variant` inputs equal outside `label` (C1) |
| `compile_down` compile's account | the source whose block it compiles (M3 compile (a), M7's trial form); `variant` inputs (M7) | any account (C1); a source is an account only for `compile_down` (lead 43) |
| `job_set` jobs | `{job, question}` (M3, M6, M6b, M8; the M2 specification 3.2) | `{job, question}` (C9). M7 writes `{job, contract_pairs}`: its driver adds the question |
| `job_family`, `base_world` | world statements (M3 to M8) | both; worlds as values of a read source (M7) are accepted |
| `check` payload `form`, `label` | the job set's form and the cell's label (M3, M6, M6b, M8); `null` (M7) | the job set's form (C2); M7's driver writes it |
| `check` without a re-run | a timed-out first call re-run once (S2; every milestone); M7's long cap, run once by design (`rerun=False`) | a timed-out result has a re-run unless the call says it was not to be re-run: `call.rerun_on_timeout` `false` (C2); M7's long-cap driver writes it |
| `runner_cell` and its runner | reads the runner input naming the runner (M3, M4, M6, M6b, M8); names the runner in its payload only (M10) | reads the runner input (C3; the M2 specification 3.2). M10's driver adds the read |
| `runner_cell` and its account | the account statement (M4, M6, M6b's M4-route cells, M8, M10); the source holding the account's block, named by id (M3's parts A and B, M6b's L1 cells) | both (C3) |
| `refusal` writer | the parser's or compiler's script, the operator (M3 to M9) | a machine writer (W4; lead 48's reading that a refusal is the parser's act). M10 files a reader's refused block under the reader (`model`): its driver files it under the parser |
| `replay` rows | `replayed_sha256` on check, runner-cell and draw rows only (code); "every row" (M3 as built, B10) | B10: on every `same` or `different` row of statements and compiles too (R5; leads 36, 37) |
| `search` found entries | `admission: null` written (M6b's driver); the key absent is accepted by the code | written (C6; lead 70) |
| search payload `claims`, `reading`, `configuration` | `null` where not applicable (a checker search has no claims or reading, a runner search no configuration) | present, `null` meaning not applicable (lead 71 read as "not applicable") |

## 4. The properties

Each property has an identifier, says what it requires, and is decided from the log file alone, except the
chain's head (L4: the head file beside the log, or a head handed to the checker) and the cross-log properties
(L7: the other log handed in). A break of one property is reported once, under the most specific property that
covers it (P2 before P1, C1 before G2). The event-local properties (marked *local*) need only the event and the
events before it; `record.append` applies them (section 6.4).

### 4.1 The log and its chain (L)

- **L1** (*local*) Each non-empty line is ASCII and is the canonical serialization of the JSON object it holds.
- **L2** (*local*) The object has exactly the ten fields of 3.1.
- **L3** (*local*) `seq` is the line's place among non-empty lines; `prev` is the previous event's digest (`null`
  at 0); `digest` is the event digest of the other nine fields.
- **L4** The head (`{seq, digest}`) equals the last event's; an empty log has head `{seq: null, digest: null}`.
- **L5** (*local*) `reads` is a list of distinct event digests of earlier events of the log.
- **L6** (*local*) `at` parses as ISO 8601 with offset zero and is not earlier than the previous event's.
- **L7** A log that names another: an `input` of role `prior_record` names `{seq, digest, sha256}`; handed that log,
  its file has that sha256, its head is `{seq, digest}`, and it conforms. An event with `copied_from: {seq,
  event_digest, payload_digest}` has, outside `copied_from`, a payload whose sha256 (canonical) is
  `payload_digest`, equal to the payload of the event of the other log at `seq` with `event_digest`, and it reads
  the `prior_record` input (M10 12.2). Not handed the other log, the checker reports L7 as not checked (a note).

**What makes a log one chain**: L1 to L6 over every line, and L4 against the head. Every event digest a `reads` or
a payload holds is of the same log, but at L7's two places. [Marr:I]

### 4.2 Writers and boundary (W)

- **W1** (*local*) `writer` is `{name, as}`, `name` non-empty, `as` one of seven.
- **W2** (*local*) `boundary` is one of two; a machine writer's is `inside_beta`; a person or model states it
  (the M2 specification, decision 13: no default).
- **W3** (*local*) `acceptor` is `null` or a person.
- **W4** (*local*) The writer's `as` is one the kind (3.2) and, for an input, the role (3.3) allows.

### 4.3 Grammar (G) and stored digests (D)

- **G1** (*local*) `kind` is one of the sixteen; an input's `role` one of `INPUT_ROLES`; the payload holds the
  required fields of 3.2 for its kind.
- **G2** (*local*) Every event read has a tag the kind, role or statement writer may read (3.2, 3.2.1, 3.3).
- **D1** (*local*) A source holds `text` and `sha256`, and the sha256 is that of the text (lead 45).
- **D2** (*local*) A statement's `content_digest` is `statement_digest(block_kind, content)`; an input's is
  `content_digest("input", {role, value})` (record.py, ruling 1).
- **D3** (*local*) A compile's spec, target and question digests are those of its spec, `spec.target_org` and
  `spec.question`; `question_content_digest` is present; `transport_content_digest` is that of the loader
  record's `candidate.transport` where the loader built one, and `null` only where it built none (lead 46).

### 4.4 Payload references (P)

- **P1** (*local*) Every event digest held anywhere in a payload names an event in the event's read closure. Two
  places are exempt, both naming another log: the value of a `prior_record` input and a `copied_from` object (L7).
  *Why:* a payload that names an event the event did not read says the event used something the record does not
  show it reading. Read through the closure, so that a search's found entries (the set's statements, which the
  search reads through the set input) and the `survivors` input's rows (the statements its cells read) are
  allowed.
- **P2** (*local*) These places name an event the event reads **directly**, of the tag given: a statement's
  `source` (`source`; for a refiling, 3.2.1), `found_by` (`search`) and `refiles` (`statement`); a family's
  members; a `job_family`'s, `base_world`'s, `set_searched`'s and `stated_worlds`' statements; an
  `account_block`'s `source`; a `separation_bits` input's `set`; a search's `set`, `bits` and `pair`; a draw's
  `design`; an acceptance's `event`; a vary's `changed.old.event`, `changed.new.event`, every pair's `old` and
  `new`, and every event in `supporting`; a replay row's `event`; an operator output's `sources`.
- **P3** (*local*) Content digests named agree with what is read: an admission's `world_content_digest`, a draw's
  `world`, a statement's `sealed_by`, a found statement's `content_digest` (record.py's rules as they stand); a
  compile's `target_content_digest` equals its job set's; a compile's `spec.question` is the `question` of one job
  of its job set; a vary's `changed.old.content_digest` and `changed.new.content_digest` are the `content_digest`
  the two inputs' payloads hold (leads 28, 40).

### 4.5 Cells and what each must name (C)

- **C1 (compile)** (*local*) It reads exactly one `job_set` and at least one account (`statement:account`,
  `input:variant`, or `source`). A `source` is an account only when the job set's form is `compile_down` (leads
  24, 42, 43): a `compile_down` compile reads the source whose block it compiles or the variant inputs it
  compiles, never its job set alone. More than one account only as M7 files them: `variant` inputs whose values
  are equal outside `label`.
- **C2 (check)** (*local*) It reads one `compile` (with one `family` when the compile's job set is `one_target`,
  and the family holds the account the compile reads, `record.py`'s `not_in_family`; plus any `set_searched`), or
  exactly one `built_ir`. Its `form` is its compile's job set's form (`built_ir` for a check of built IR). Its
  `rerun` is non-null exactly when `result.status` is `timeout` and the call does not say
  `rerun_on_timeout: false` (S2). Its call records `ledger_passed` and `new_ledger_entry_passed` false, and, where
  `indices_passed` is true, `indices` equal to the compile's `loader_record.loaded.indices` (leads 34, 35: the two
  calls replay could not repeat are not filed).
- **C3 (runner cell)** (*local*) It reads exactly one `input:runner` whose value names the same `file` and `sha256`
  as the payload's `runner` (and the same `data_files`, where the value lists them); at least one
  `statement:world`; and its account: one `statement:account`, or the `source` holding the account's block (the
  payload's `account` names the block). `verdict` is one of `holds`, `fails`, `not applicable`, `unevaluable`,
  `read`.
- **C4 (draw)** (*local*) `record._draw` as it stands, and a draw of the world side reads a statement whose
  `block_kind` is `world` (lead 91).
- **C5 (comparison)** (*local*) `record._comparison` as it stands.
- **C6 (search and found statement)** (*local*) `record._search` and `record._found_statement` as they stand,
  and every found entry holds the key `admission` with value `null` (lead 70).
- **C7 (opening, sealed statement)** (*local*) `record._opening` and `record._sealed_statement` as they stand.
- **C8 (admission, acceptance)** (*local*) record.py's rules as they stand (decision 12: a person's).
- **C9 (job set)** (*local*) `form` one of three; every job `{job, question}`; a `one_target` job set reads exactly
  one `job_family`; an `at_state` or `compile_down` job set reads the world it is about (a `statement:world`, or a
  `job_family` holding the world as a value, M7).
- **C10 (family)** (*local*) At least one member; each an earlier `statement:account` or `input:variant` the input
  reads; no two members with one content digest (decision 15: the second is a duplicate filing, not a member;
  lead 19).
- **C11 (refusal)** (*local*) It reads what it refuses (at least one event) and is filed by a machine (W4).

### 4.6 Replay and vary (R)

- **R1** (*local*) A replay reads exactly the events its rows name (statement, compile, check, runner-cell and
  draw rows), one row each.
- **R2** (*local*) Each row's outcome is one of `same`, `different`, `timeout resolved`, `timeout on replay`
  (check rows only), `other version`, `not recompiled`, `sealed, not replayed` (draw rows only, for a draw that
  reads a `sealed_world` input of which no `opening` is earlier in the log).
- **R3** (*local*) `summary` counts the rows' outcomes, derived rows included.
- **R4** (*local*) `is_replay` is false exactly when a row is `other version` or `not recompiled` **(the
  specification's own**; lead 29 turns on a reading: 4.1 (1) asks that every statement be re-parsed and every spec
  recompiled, so a run that recompiled nothing for a row is not called a replay). `sealed, not replayed` does not
  make it false: the record says why the draw was not replayed.
- **R5** (*local*) Every `same` or `different` row of statements, compiles, checks, runner cells and draws holds
  `replayed_sha256` (M3 as built, B10; leads 36, 37); every derived row holds `recorded` and `replay` whatever its
  outcome (lead 38).
- **R6** (*local*) `left_out` names, per kind of row, every payload key replay does not compare, the filer's keys
  (`RUNNER_CELL_META`) included, so that a key not compared (lead 90: a draw's `world`) is visible in the replay
  event.
- **R7** (*local*) A vary reads its old and new input (same role, the new filed after the old), every check its
  pairs name, and every event `supporting` names; pairs have distinct keys; each pair's `old` is filed before the
  new input and its `new` after it; a pair's `label` is `different targets` exactly when the two checks' compiles
  have different `target_content_digest`; its `fields` are the keys on which the two checks' effective results
  differ, compared as replay compares them (`replay.compared`, `cells.effective`), and `differ` is whether
  `fields` is non-empty. Everything R7 asks is in the log: the vary's pairing can be recomputed from the two
  checks it names.

### 4.7 What an operator's events may read (O)

- **O1** (*local*) An event an operator writes that is a `statement` or a `refusal` reads exactly one
  `input:operator_family` and the events its payload's operator record names as its sources (P2), nothing else;
  its operator record says `kind: blind` (`variation.record_check`, M6 B4). A directed request's refusal reads the
  family alone.
- **O2** (*local*) Such an event is filed before the first event of a cell kind in its log (M6 10, item 4; M10
  12.2's reason for two logs).
- **O3** No event an operator writes (statements, refusals, and M7's anchor-map `variant` inputs) has a
  verdict-bearing event in its read closure.

O1 to O3 are what "this operator read no verdict" means in the log: what the operator was handed, as the record
shows it. Whether the operator's process reached anything else is the guard's (M6, M6b), not the log's (section
8). [Marr:A]

### 4.8 What a search's events may read (S)

- **S1** (*local*) C6, and the `separation_bits` input it reads is as `record._separation_bits` says.
- **S2** No verdict-bearing event and no `draw` is in the read closure of the search's reads other than its
  `separation_bits` input: the search reaches verdicts through the bits alone.

### 4.9 Notes (reported, not breaks)

- **N1** A `family` input filed after a `check` of one of its members (M5's and M6's pair families, filed after
  the checks their relations are computed over). The M2 specification, S5, fixes a family before any check that
  reads it, which C2 and L5 enforce; a family that no check reads is not a break **(the specification's own**,
  theory 9 item 4 (S-5)); it is reported so that a relation over cells filed before their family is visible.
- **N2** L7 not checked (the other log not handed in).
- **N3** With `--repo`, each file a parser, compiler or runner reference names (with its `data_files`) whose file
  in the working tree has another sha256 or is missing: what replay would report `other version`. This reads the
  working tree, not only the log, and so is a note.

## 5. Audit 17's leads on the record, replay and vary

Every lead that stands (or turns on a reading) and touches `record.py`, `replay.py`, `derive.py` or a log:

| Lead | What | Covered by | What the build does |
|---|---|---|---|
| 19 | a family with two members of one content digest | C10 | rule in `schema.py` |
| 24, 42 | a `compile_down` compile reading only its job set | C1 | rule |
| 43 | a `one_target` compile whose account is a source | C1 | rule |
| 44 | a statement naming a source it does not read | P2 (and P1) | rule; six drivers add the read (7.3) |
| 45 | a source with neither text nor sha256 | D1 | rule |
| 46 | a compile with no question digest, or transport `null` | D3 | rule |
| 28, 40 | the vary names the whole payload's digest, not the input's | P3, R7 | `replay.vary_event` names `payload["content_digest"]` |
| 34, 35 | `indices_differ` and `call_not_replayable` become error cells | C2 covers the recorded side (no such call is filed); none covers replay's side | `cells.run_recorded` refuses the run before the timed call (section 8) |
| 36, 37 | statement and compile rows carry no `replayed_sha256` | R5 | `replay.py` writes it |
| 38 | derived rows carry no digest | R5 (both values always) | `replay.py` |
| 29 | `is_replay` with rows `not recompiled` (turns on a reading) | R4, the reading chosen | `replay.py` |
| 41 | `diff_fields` treats absent and `null` as equal | none: replay stores no replayed result whole, so the log cannot show the two values (section 8) | `replay.diff_fields` compares key presence too |
| 90 | replay never compares a draw's world | R6 makes it visible; the comparison is replay's code (section 8) | a draw's `world` is compared |
| 91 | a draw reading an account statement | C4 | rule |
| 70 | a found entry without the `admission` key | C6 | rule |
| 71 | search nulls (turns on a reading) | 3.4: present and `null` for not applicable | none |
| 68 | M6b files runner cells before the family and checker inputs | none: no runner cell reads them, and order is a property only through reads and O2 (section 8) | none |
| 76 | M7's long cap files each job set just before its check (turns on a reading) | none, as 68 | none |
| 32 | what a recompiler reads (turns on a reading) | none: what code reads from disk is not in the log; the files are named by sha256 (N3) | none |
| 20, 22, 23, 31 | derived statuses (family report, narrowing, `as_of`, separating pairs) | none: derived statuses are not events; they are `derive.py`'s and tested there | none here |
| 1, 77, 78 | the M1 and M7 cells files | none: the checker reads logs; the M7 kept records it does read (7.1) | none |
| 57 | `retention.checker_table` and a missing status | none: not the record | none |

The index's review points on the record are covered as follows: M6's (an operator module reading verdicts
through the guard's state) by O1 to O3 for what the log shows, the guard for the rest (section 8); M6b's (the
record accepted ten search events it should refuse) by C6 and S1, which keep `record._search`; M9's (a draw whose
side contradicted what it read) by C4, which keeps fix round 1's rule.

## 6. The checker

### 6.1 What it is handed

- a log: a path to a plain file or an `.xz` file (M7's and M8's kept records);
- its head: the file `<log>.head` beside it, or, where none is beside it, a head handed as `{seq, digest}` (M7's
  kept records carry theirs in `m7_cells.json` and `m7_longcap.json`, key `head`); with neither, L4 is reported
  not checked;
- optionally, the logs its `prior_record` inputs name (`--prior PATH`), for L7;
- optionally, the list of the log's breaks on file (`--known FILE`, section 7.2);
- optionally, `--repo PATH`, for N3.

It reads the log line by line and does not stop at a break. A line that is not JSON is reported (L1) and the
lines after it are checked against the events before it that parsed; a chain break (L3) is reported once at the
first event where it occurs, and later events are still checked for every other property.

### 6.2 What it reports

A JSON object (and the same as text, one break per line, with `--text`):

```
{"checker": {"name": "fable_constructor.logcheck", "schema": "record schema 1", "file": ..., "sha256": ...},
 "log": {"path": ..., "sha256": ..., "events": n, "head": {"seq": ..., "digest": ...}, "head_from": "file" | "handed" | null},
 "properties": [every identifier checked],
 "breaks": [{"property", "seq", "digest", "tag", "path", "required", "found"}, ...],
 "notes": [{"note", "seq", ...}, ...],
 "counts": {property: number of breaks},
 "known": {"matched": n, "new": [...], "gone": [...]} (only with --known),
 "conforms": true | false}
```

`conforms` is true when there is no break, or, with `--known`, when every break is listed in the file and every
listed break is found (`new` and `gone` both empty). The command exits 0 when it conforms, 1 when not, 2 when the
log cannot be opened.

### 6.3 What a refusal says

Each break names the property, the event (seq, digest, tag), the payload path where one is at issue, what the
property requires and what was found, and the section of this file. For example:

```
P2 at seq 3 (statement:world) ev_sha256:7c1e…: a statement reads the source it names (15, 4.4);
   it names ev_sha256:a90f… (seq 0, source) and reads nothing
C2 at seq 678 (check) ev_sha256:51d0…: a check's form is its compile's job set's form (15, 4.5);
   the job set's form is compile_down, the check's is null
R5 at seq 1313 (replay) ev_sha256:e2b4…: a same or different row holds replayed_sha256 (15, 4.6);
   43 statement rows and 406 compile rows hold none (first: statements[0], ev_sha256:…)
```

A break over many rows of one event is one break with the count and the first row, so that one omission in a
replay of 4,000 rows is one line.

### 6.4 The checker beside `append` and `load`

- **`append`** applies every *local* property before it writes (one definition, in `schema.py`); a break is a
  `RecordError` with the property's identifier as its code. So a driver cannot write an event that breaks schema
  1.
- **`load`** keeps schema 0's rules (today's `validate`, the chain and the head). Every log on file was written
  under schema 0 and breaks schema 1 somewhere (section 7.2); tests and drivers that load them (M5's copies, M7's
  kept records, M8's and M10's runs of record) go on loading them. `Record.load(path, schema=1)` runs the checker
  and refuses at the first break, for a caller that wants it.
- **The checker** applies all of schema 1, the log-level properties (L4, L7, O3, S2) included, and is what
  tests run over a whole log.

*Why load is not tightened:* the alternative, a schema version in the head file, makes every log on file
unreadable by the code that reads them now, or needs every head rewritten; the head files of M8 and M10 are
asserted by their tests and M10 phase C's `prior_record` names phase A's head. **(The specification's own**, not
an owner's choice.)

## 7. What the checker is run on, and what is done with each break

### 7.1 The logs

| Log | Events | Head |
|---|---|---|
| `fixtures/m7/report/m7_record.jsonl.xz` | 1517 | `m7_cells.json` |
| `fixtures/m7/report/m7_longcap_record.jsonl.xz` | 193 | `m7_longcap.json` |
| `fixtures/m7/report_run3/m7_record.jsonl.xz` | 1557 | `report_run3/m7_cells.json` |
| `fixtures/m8/report/m8_record.jsonl.xz` | 1314 | `m8_record.jsonl.head` |
| `fixtures/m10/record/phase_a.log` | 4410 | `phase_a.log.head` |
| `fixtures/m10/record/phase_c.log` | 7 | `phase_c.log.head`; L7 with phase A |

And every re-run log: each milestone test's built record is handed to the checker at the end of its fixture
(one line per test file): M3 (M1's record, with the vary appended, and the second recorded run), M4, M5 (its copies
of M1's and M4's records, with its pair families appended), M6, M6b, M7 (the main record and the long cap), M8
(the reference run and the run of record's rebuild), M9, and M10's run on fixture files (phases A and C).

### 7.2 Breaks on the logs on file (prototype counts, observed, not asserted)

| Log | Property | Events | What |
|---|---|---|---|
| M7 main, run 3 | P3 (question) | 420; 440 | the compile's question is no job's question: M7's jobs carry `contract_pairs`, not the question |
| M7 main, run 3 | C9 | 88; 88 | job sets whose jobs have no `question` |
| M7 main, run 3 | C2 (form) | 420; 440 | checks with `form` `null` |
| M7 long cap | P3, C9, C2 (form) | 20, 20, 20 | as above |
| M7 long cap | C2 (rerun) | 20 | timed-out calls with no re-run, by design (`rerun=False`), not said in the call |
| M8 | P2 | 43 | statements naming their source, not reading it |
| M8 | R5 | 1 replay (43 statement rows, 406 compile rows) | rows without `replayed_sha256` |
| M10 phase A | C3 | 2768 | runner cells reading no runner input |
| M10 phase A | W4 | 1 | a reader's refused block filed with the reader (`model`) as writer |
| M10 phase A | R5 | 1 replay (600 statement rows) | as M8 |
| M10 phase C | R5 | 1 replay (1 statement row) | as M8 |

Every other property holds on these six logs in the prototype: the chain, the envelope, every lead's rule, the
operator properties (M10's operator outputs reach no verdict-bearing event) and the search properties (no search
is in a log on file). By reading, none of these breaks bears on a figure, status or count a milestone reports: each
is a read or a field not written, not a different value. [Marr:I]

**What is done: each is recorded against the filed run and left.** The breaks are listed in
`fixtures/record_schema/breaks_on_file.json` (log path, its sha256, its head, and per property the seqs), with a
line per property saying why it is left, filed before the checker first runs on these logs; the test asserts that
the checker's breaks on each log are exactly those (`--known`), so that a change to a log on file, or a break
nobody listed, fails. Why none of these runs is made again:

- **M7**: five cells have moved between a timeout and a settled outcome across the runs on hand (index, M7); a new
  run of record would not reproduce the kept one, and the kept records are what M7's stored cells are derived
  from. The main record and the long cap already name an older `m7_driver.py`, `compile_m7.py` and
  `inputs_m7.json` than the working tree's (N3).
- **M8**: its checker cells can move the same way (one timed out once, index M8), and the report, its head and
  the cells file are asserted against the record (`test_run_of_record_*`).
- **M10**: phase A had to be filed before the opening; a phase A made now would be filed after it, which takes
  away what the filing order shows. Phase C's `prior_record` names phase A's head and the sha256 of its file, so
  phase A cannot change without phase C, and phase C was made once, at the opening.

### 7.3 Breaks on re-run logs, and the changes that remove them

Prototype on the logs the current drivers write (observed, not asserted; M1's record, M5, M7, M8 and M10's live
runs read from their drivers, not run):

| Driver | Breaks now | Change |
|---|---|---|
| `m3_driver.py` (M1 record; second run) | P2 on every statement (10 and W3′; 19 in the second run); R5 (statement and compile rows); P3 and R7 on the vary (both sides) | `statement()` reads its source; `replay.py` (R5, lead 28) |
| `m4_driver.py` | P2 30; R5 30 rows | the statement reads its source; `replay.py` |
| `m5_driver.py` | N1 only (8 pair families after the checks) | none |
| `m6_driver.py` | P2 28; R5 106 rows; N1 (7 pair families) | the statement reads its source; `replay.py` |
| `m6b_driver.py` | P2 296; R5 804 rows | the statement reads its source; `replay.py` |
| `m7_driver.py` | P3, C9, C2 (form) on every compile, job set and check; C2 (rerun) on the long cap | jobs carry their question; checks carry form and label; the long cap's call says `rerun_on_timeout: false` |
| `m8_driver.py` | P2 on every statement; R5 | the statement reads its source; `replay.py` |
| `m9_driver.py` | P2 9; R5 9 rows | the statement reads its source; `replay.py` |
| `m10_driver.py` | C3 on every runner cell; W4 on a reader's refused block; R5 | runner cells read the runner input of `claim_m10`; refusals filed under the parser, the reader named in the payload; `replay.py` |

After these changes every re-run log is expected to conform with no `--known` list; that is the build's test.

### 7.4 Digests another milestone asserts that the changes move

- **Event digests of re-run logs** change on every run (each holds its time); no test pins one.
- **`m10_driver.py`** is pinned by `code_digests_before_replies.json` and the chain of `code_changes.json`
  (`test_driver_digests_before_replies`): the change needs a new entry in `code_changes.json` naming the digest
  before and after, "with the run that prompted it" (M10, ruling 11). Phase A's runner references already name an
  older driver than the working tree's, so the change makes nothing newly `other version` there.
- **`m8_driver.py`** is named, with its sha256, in 882 references of the M8 run of record (statement parsers and
  runner cells' data files). After the change a replay of that record would report those rows `other version`. No
  test replays the M8 record on file (its tests read the filed replay event), so no test moves; N3 reports it.
- **`m7_driver.py`** is named in the kept records; run 3 names the current file, so after the change run 3 would
  replay `other version` as the main record and the long cap already do. No test replays the kept records.
- **`m3_driver.py`, `m4_driver.py`, `m6_driver.py`, `m6b_driver.py`, `m9_driver.py`** are named only in re-run
  logs, written with the changed file.
- **`record.py`, `replay.py`, `cells.py`**: no log on file, no `code_digests` input and no expectation names their
  sha256 (M10's `code_digests` lists `fit.py` and `seal.py` of the package, not these). M6b's search events name
  `search.py`, which does not change.
- **Content digests** (statements, inputs, specs, targets, questions, transports) do not change: reads are not
  in a content digest, M7's question is added to the job set (which has no content digest of its own) and not to
  the compiled spec, and `compiled_digests_m7.json` pins specs, which are unchanged.
- **Expectations filed by milestones**: no `expected_*.json` holds a statement's reads; M6b's test of a found
  statement's reads (`[search, world]`) and of a search's reads is unchanged.

## 8. What is left to tests by example, and why no property covers it

- **That a filed result is the one the code returns.** A check's `result`, a runner cell's verdict, a draw's
  record, a comparison's `match`, a tolerance: the log holds them and cannot recompute them. Replay does (M3 as
  built, 5.3: "a filed status is tested by replay and by nothing else").
- **Replay's comparisons themselves** (leads 41, 90): replay stores the sha256 of what it compared, not the
  replayed result, so the log cannot show that two values were compared, or compared rightly. R5 and R6 make the
  replay event say what was compared; the comparison is tested by example (audit 17's `replay_probes.py` cases
  become tests).
- **Replay's refusals** (leads 34, 35): a replay that refuses files nothing, so there is no event to check. C2
  keeps calls replay could not repeat out of the log; the refusal is a test of `cells.run_recorded`.
- **That a parser gives a statement's content from its text**: the content is digested on load (D2) but the text
  is re-parsed only by replay, with the parser.
- **That a statement reads every statement its references resolve to**: which ids a block refers to is the
  language's, and the package knows no language (B1). P2 makes the source a fact of the log; references are the
  parser's test.
- **The names a cell writes beside its reads** (`account`, `world`, `claim`): M8 writes `X.W0` for statement
  `W0`, M10 prefixed names; the tie of a name to a read is each driver's (M3 as built, 5.6).
- **Order beyond reads**: a milestone's stated filing order (M6b 6.2, lead 68; M7 3.5, lead 76) is not implied
  by what reads what; only O2's order is a property. The milestone's test keeps it.
- **Who a writer is**: the log holds the `as` a filer states (decision 12); that a person filed an admission is not
  in the log.
- **What a process could reach**: O1 to O3 and S2 are about what the record shows an operator or a search was
  handed. The guard in M6's and M6b's processes, and its controls, are what bear on what else it reached; a guard
  inside one process is not a boundary (M6, M6b).
- **The head against the committed history** (13b, B12): an edit that rewrites the log and its head, or drops the
  last events and rewrites the head, is consistent from the log alone; only git's history catches it.
- **Derived statuses** (leads 20, 22, 23, 31): computed by `derive.py`, not filed; their tests are `derive.py`'s.
- **The cells files** (leads 1, 77, 78): not logs.

## 9. Choices

### 9.1 The owner's, by theory section 9, as this specification takes them

| Item | The choice here | Where |
|---|---|---|
| 2 (who admits; the boundary) | as the M2 specification: an admission is a person's (`as`); machine writers `inside_beta` by definition; a person or model states its tag, no default | W2, C8 **(the specification's own)** |
| 4 (S-5: when a family is fixed) | a family read by a check is filed before it (by L5); a family no check reads may come after the cells (M5's and M6's pair families) and is reported, not refused | C2, N1 **(the specification's own)** |
| 6 (b) (timed-out cells) | S2's outcomes as the only check-row outcomes; a timeout re-run once unless the call says otherwise | C2, R2 **(the specification's own)** |
| 8 (what "blind" means) | an operator's events read no event whose closure reaches a verdict-bearing event; a `draw` is data, not a verdict, so an operator may read worlds filled from draws (M10); a search reaches verdicts only through its bits | 2, O3, S2 **(the specification's own)** |

### 9.2 The specification's other choices

- `load` keeps schema 0; `append` and the checker apply schema 1 (6.4).
- Breaks on the logs on file are recorded and left, not removed by making the runs again (7.2).
- Where milestones differ, the M2 specification's form is taken unless a later milestone's form carries
  something the earlier one cannot (3.4: M7's several equal variants, M10's refiling and sealed statements, M7's
  worlds as values of a source).
- `is_replay` is false on `not recompiled` (R4, lead 29).
- A payload names only events in its read closure, and a fixed list of places names directly read events (P1,
  P2), in place of a rule per field.

## 10. What the build touches

| Code | Change | Size, roughly |
|---|---|---|
| `schema.py` (new) | the grammar tables and the local properties; record.py's `_validate_kind` and its helpers move here | 450 lines |
| `logcheck.py` (new) | reading, the log-level properties, the report, the command | 300 lines |
| `record.py` | `validate` calls `schema.check_event`; `load` unchanged; `load(schema=1)` | about 300 of 586 lines moved out, 20 changed |
| `replay.py` | `vary_event`'s digest (28); `replayed_sha256` on statement and compile rows, derived rows' values (36 to 38); `is_replay` (29); `left_out` with the meta keys (R6); a draw's `world` compared (90); `diff_fields` on key presence (41) | about 30 lines |
| `cells.py` | `indices_differ` and `call_not_replayable` raised before the timed call (34, 35) | about 10 lines |
| drivers | M3, M4, M6, M6b, M8, M9: a statement reads its source (one line each); M7: question, form, label, `rerun_on_timeout` (about 15 lines); M10: runner input read, refusal writer (about 10 lines) and an entry in `code_changes.json` | about 35 lines |
| tests | `test_record_schema.py` (new: the six logs against `breaks_on_file.json`; a control per property; audit 17's `record_probes.py` cases); one line per milestone test (M3 to M10) running the checker on its built record | 350 lines new, 9 lines changed |

No milestone's expectation file changes. The milestones' tests are run after the change in the order the earlier
record changes were (M6b 17.1, M10 decision 2): `record.py` and `replay.py` in their own commit, then M3 to M10.
M3, M6b and M7 take 11, 10 and 50 minutes. [Marr:I]

## 11. What this does not settle, and what cuts against it

- **The grammar was read from what was filed.** Where a milestone wrote something, 3.2 and 3.3 allow it unless a
  specification said otherwise; so the grammar ratifies most of what was built, and a form nobody specified (M7's
  several equal variants, M10's sources that read runner cells) is allowed because it was written. The narrower
  choice, refusing every form not in the M2 specification, would put more breaks on the logs on file and change
  more drivers.
- **Five of the nine re-run logs were not run for this specification.** M1's record, M5, M7, M8 and M10's live
  runs are read from their drivers; their rows in 7.3 are expectations, and the build's first run of the checker on
  them may find forms 3.3 does not list.
- **The prototype is not the checker.** Its counts in 7.2 and 7.3 are observations by code written for these
  notes; `breaks_on_file.json` is filed from the specification's properties before the checker first runs, and a
  difference is a finding.
- **Closure is generous.** P1 allows a payload to name anything in the read closure; a search's found entries need
  that, and so would a payload naming something it reached three steps back that it did not use.
- **Load stays loose.** A log written under schema 1 and edited to break a local property still loads; the
  checker catches it, and tests run the checker, but a caller that only loads does not.
- **"Verdict-bearing" is a list.** A kind added later that holds a verdict must be added to it, or O3 and S2 do
  not see it.
