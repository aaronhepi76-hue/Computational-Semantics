---
title: "Constructor bridge 05: specification of milestone M2, the constructor's statement language and its record"
created: 2026-12-17
status: draft
method: "LLM-assisted. Written by the agent that builds M2, from M2's text in 02_milestones.md (its rules, the table of files to bring in, the first case and M2 itself), sections 4.1 to 4.6 and 9 of 01_bridge_theory.md, the M1 specification (04_m1_fixture_specification.md) and M1's fixture code, spec 02 (sections 2.7.1, 2.7.2 and 3.2) and the built pieces in src/fable_harness/ir/ (primitives.py, mcp_schemas.py, schema_adapters.py, formula_parser.py, builders.py), and three things the owner said after the proposal's text was last revised (quoted in the introduction). The parse script and its test were written beside it; their expectations were filed and committed before the script first ran. Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests, M1's files or the other files of the proposal. Two agents are to audit it, working apart; their findings and the answers go in section 9."
sources:
  - semantics/spec/06_constructor_bridge/02_milestones.md
  - semantics/spec/06_constructor_bridge/01_bridge_theory.md
  - semantics/spec/06_constructor_bridge/04_m1_fixture_specification.md
  - semantics/spec/02_cfs_ir_and_driver_protocol_spec.md
  - semantics/audit/15_construction_side/00_summary.md
  - src/fable_harness/ir/primitives.py
  - src/fable_harness/ir/mcp_schemas.py
  - src/fable_harness/ir/formula_parser.py
  - tests/fable_constructor/fixtures/brought_in/x008/
  - tests/fable_constructor/fixtures/m1/
  - tests/fable_constructor/fixtures/m2/
layer: semantics (specification for a proposal; see ADR-0005)
---

# Constructor bridge 05: specification of M2

M2 specifies (a) the constructor's statement language, (b) its record and (c) replay and vary, and shows with a
script that the language can be parsed. The record is built in M3, after the audit; nothing here is production
code. "M2" is the milestone's text in `02_milestones.md`; "theory" is `01_bridge_theory.md`; "M1 spec" is
`04_m1_fixture_specification.md`; "spec 02" is `semantics/spec/02_cfs_ir_and_driver_protocol_spec.md`. The
language is called **L2** here: it is L1 (X008's language) with the quantity menu removed, quantities defined by
expression (as in X008's part B), and the `update:` and `transport:` lines added. [Marr:A]

**What the owner has said since the proposal's text was last revised.** The proposal's files are not revised for
these (the owner: "Continue without revising"); this specification follows them and says where.

- On which verdicts may steer variation (theory 4.4, readings (A) and (B)): "B sounds closer. … A verdict can only
  tell two accounts apart if it adds detail currently missing. And if it can be used to criticize." Section 3.7
  says what the record keeps so that this can be applied; which verdicts steer is M6's to settle.
- The theory has a world admitted "by a person or by an observation on file". Nothing in the machine observes, and
  the owner said: "If that functionality is missing, don't add it. Just leave as is." The record keeps a world's
  admission as a field a person fills; no step admits a world from a filed measurement (section 3.3).
- "A world that a search or a model writes is itself a conjecture." Section 3.3 records such a world so.

Each decision says what is decided and why. A decision on a point theory section 9 leaves to the owner says so,
states the choice this specification is written under, and is marked **(the specification's own)**.

## 1. Where things are

**Decision 1.** The specification is this file. The parse script is `tests/fable_constructor/fixtures/m2/lang_m2.py`
(the parser) with `compile_m2.py` (the compile of `update:` and `transport:` lines, which calls no checker); its
test is `tests/fable_constructor/test_m2.py`. The fixtures are `fixtures/m2/accounts_m2.l2` (G and the eight
variants of O of M1 (b) written in L2, and the probe worlds Wc and Wt as world blocks), `fixtures/m2/ill_formed.l2`
(five ill-formed blocks), `fixtures/m2/compile_inputs.json` (the compile's inputs with their writers) and
`fixtures/m2/expected_m2.json` (the expected outcome of every block and of the compile). The fixtures and
expectations were committed before the script first ran. The script imports neither X008's parser nor anything
from `src/`; the test imports M1's `compile_b.py` read-only, to compare. *Why:* M2 asks for "a script"; M1's rule
puts fixture code under `fixtures/`; a parser written apart from X008's shows that the specification, not the old
code, is what is parsed.

## 2. The language (M2 (a))

### 2.1 Blocks and lines

A source is a sequence of blocks. A block begins with `problem <id>`, `world <id>` or `account <id> <name words>`
and ends with a line `end`. One statement per line; `#` begins a comment, which is not part of any statement. A
line outside a block, and a block with no `end`, are refused. Numbers are exact (integers, or fractions `a/b`);
there are no decimal literals. [Marr:A]

### 2.2 Problem blocks

| Line | Form | Required |
|---|---|---|
| text | `text: <words>` | at least one |
| family | `family <id>: <world ids>` | at least one; each names at least one world |
| rivals | `rivals: <account ids>` | at least one; the list is open (later lines may add more) |

**Decision 2.** A family that names no world is refused (`empty_family`); L1 accepted it. *Why:* a claim "over" an
empty family is checked nowhere and would pass vacuously.

### 2.3 World blocks

L1's world lines, unchanged in form and in what is required: `heredity copying|blending`, `locus <name>: <alleles>`,
`per-organism 2`, `survive <genotype> <share>`, `survive <trait> <a> <b>` (blending), `pass <heterozygote>
<allele> <share>`, `start <allele> <share>`, `start <value>:<share> ...` (blending), `trait <name>`, `run <n>`.
A copying world states every genotype's survival and every start share but the last allele's; a heterozygote with
no `pass` line passes each allele with share 1/2 (the runner's rule, X008 `gamete_share`). *Why:* M2 changes the
account side; the worlds on file are written in these lines and M1 reads them. Grain and span lines are M4's (M2,
"Left out"); a world block that defines a quantity is refused as an unknown line.

### 2.4 Account blocks

| Line | Form | Notes |
|---|---|---|
| kind | `kind <name>: <words>` | kept verbatim |
| quantity | `quantity <name>(R) = <expression>` | defined once per account |
| claim | `claim follows change <name> over <family>` | `<name>` is a quantity this account defines |
| update | `update: next(R) = <expression>` | at most one; only with a transport line |
| transport | `transport: glossary` or `transport: anchors <entries>` | at most one; only with an update line |
| unchecked | `unchecked: <words>` | what the account says lies beyond the family |
| words | `words: <words>` | kept verbatim |

An account states at least one claim line. **Expressions** (quantities and updates) are built from integers,
`+ - * /`, unary minus, `p(R)` (the share of allele R now), and `sum(<expression>)` over the genotypes `g` of the
world's locus, inside which `freq(g)` (g's share before survival), `survive(g)`, `share(g,R)` (R's share among g's
gametes) and `count(g,R)` (copies of R in g) may be read; `sum` is not nested, and the four genotype primitives
appear only inside it. This is X008 part B's grammar (`lang1b.py`), with integers only. [Marr:A]

**Decision 3 (the menu is removed).** L1's quantity menu (`change`, `copies`, `carriers`) and its menu claims
(`claim follows <q1> <q2>` over two menu quantities, `claim fades-without-copying`, `knowledge-of`) are refused
as menu forms (`menu_form`) unless the account defines the quantity it names. A claim naming another undefined
quantity is refused as `undefined_quantity`. *Why:* theory 4.1, "Accounts define their own quantities (X008 part
B). A menu of quantities writes the answer in"; M2's "Done when" refuses G and O of `statements.l1` "as menu
forms". The menu's names are kept in the parser only so that a refusal can say which kind of line it refused.

**Decision 4 (one claim kind).** The only claim form is `claim follows change <q> over <family>`: at every
generation of every world of the family and for every allele present, the sign of the allele's change equals the
sign of `q - 1` (X008 part B's reading). *Why:* it is the one claim on file that an account states over quantities
it defines; others (spans, M4) come with their milestones.

### 2.5 The `update:` line and what it compiles to

`update: next(R) = <expression>` states the account's one-generation update: the share of allele R in the next
generation as an expression over the world's named parameters (theory 4.1). It is the account's route to the
checker, together with its transport (section 2.6); the account's claims are its route to the runner. The parser
does not check that the update and the claims agree (section 8).

**Decision 5 (the compile, for one target).** M2 specifies, and `compile_m2.py` carries out, the compile for the
case M1 (b) builds: two-allele one-locus copying worlds that are parameter edits of one base world. Anything else
is refused by the compile (`not_one_target`), not approximated.

- *Port naming* (filed in `compile_inputs.json`). With the locus's alleles (A1, A2) in the order of its `locus`
  line: `p0` is A1's share now and `p1` next; `sAA`, `sAa`, `saa` the survivals of the genotypes, A1 written A
  and A2 written a; `t` A1's share among the heterozygote's gametes. Components: `Init` (holds `p0`), `KsAA`,
  `KsAa`, `Ksaa`, `Kt`, and `Gen` (the update). A candidate's names carry a prefix stated by the compile.
- *The update.* The expression is instantiated at R = A1 (with two alleles the other is fixed). The compile takes
  updates of the form `sum(N) / sum(D)` where each of N and D is a product of primitives and integers containing
  `freq(g)` once, with division by integers only; it refuses others (`update_not_compiled`). Each genotype's term
  is written as `freq(g)` (`p0*p0`, `2*p0*(1-p0)`, `(1-p0)*(1-p0)`), then each parameter read in the order written,
  then the integer factor in parentheses if it is not 1; a term whose integer factor is 0 is dropped. The
  relation is `p1 * (D) == N`.
- *Bounds* are the compile's, not the account's (M1 spec, decision 4): every port has sort `nonneg_real`; the
  relation carries `<= 1` on `p0` and on each parameter it reads, in the order `p0, sAA, sAa, saa, t`; under the
  bound setting `pos` it also carries `(D) > 0`; under `nopos` it does not. The bound setting is an input with a
  writer.
- *Components and edits.* The target holds every parameter as a component at the base world's value; each world of
  the job family is one joint `rel_replace` edit `e<world>` of the components whose values it changes, or a
  `no_op`; a candidate holds as components only the parameters its update reads (O, which passes 1/2, holds no
  `Kt`).
- *The target's update* is the runner's step for copying heredity written as an update:
  `next(R) = sum(freq(g)*survive(g)*share(g,R)) / sum(freq(g)*survive(g))` (X008 `step_copying`), an input with a
  writer. G's update is the same expression (X008 result 2), so G's cells carry `no_receipt` (section 3.4).

*Why:* M2's "Done when" asks that the lines "compile to M1(b)'s relations and transports"; M1 (b) settled the
encoding (M1 spec, decisions 4 to 7). The test compares the compiled target and candidates with what M1 (b)'s
`compile_b.Build` builds, as whole objects (section 6). [Marr:I]

### 2.6 The `transport:` line

- `transport: glossary` maps each of the candidate's ports, components and edits to the target's of the same name.
- `transport: anchors <entry>; <entry>; ...`, where an entry is `<term> -> <term> <term> ...` (the candidate's
  component, then the target components it is anchored to, in order) or the clause `parameters -> same` (each
  parameter component of the candidate is anchored to the target component holding the same parameter). A term
  is `update`, `start(<allele>)`, `survive(<genotype>)` or `pass(<genotype>,<allele>)`: it names a world's
  parameter, never a part of a compiled spec. The edits map `id` to `id` and each world's edit to the candidate's;
  the port map sends each candidate port to the target's port of the same parameter.

**Decision 6 (anchors are stated, not filled).** An anchors line must state the update's anchors and, for each
kind of parameter the update reads (`freq` or `p` reads the start share, `survive` the survivals, `share` the
passing share), either an entry or the `parameters -> same` clause; otherwise it is refused (`anchors_incomplete`).
The compile checks the rest per genotype and refuses a component with no anchors. A term that is not one of the
four forms (for instance `Gen` or `Kt`) is refused (`anchor_term`). An update line without a transport line is
refused (`update_without_transport`), and a transport line without an update (`transport_without_update`).
*Why:* X008's compile "supplied the glossary itself" (theory 4.1), and M1 (b)'s rule that "every O parameter
component is anchored to its counterpart" was the build's (M1 spec, decision 7); in L2 the writer states it.
Anchors in world terms keep the account's writer out of the compile's naming.

**Decision 7 (variants of a transport are separate accounts).** The eight variants of O of M1 (b) are eight
account blocks that differ only in their transport line (`accounts_m2.l2`). *Why:* named options inside one
account (A012) are left out of M2 ("Left out: … options"); a change of transport alone makes another candidate
(theory 9, item 5), so a separate block is the only form L2 has for it. Whether such blocks form one family of
\(\mathcal V\) is the owner's (item 5) and M5's to report both ways.

### 2.7 Refusals

A refusal names the block, the line number (or none, for a missing line), the line, a code and a reason. Every
unread line of a block is refused, not only the first; a block with any refusal is refused as a whole and fills
nothing: a refused line leaves its slot empty, and no line is supplied from a default, from another block or from
the menu. Codes:

| Code | Refused |
|---|---|
| `outside_block`, `no_end` | a line outside any block; a block with no `end` |
| `unknown_line` | a line that is not a line of its block's kind in L2 |
| `number_not_read` | a number that is not an exact number |
| `missing_line` | a required line that is absent (world or problem) |
| `missing_claim` | an account with no claim line |
| `not_a_genotype`, `not_a_heterozygote`, `per_organism` | world lines that do not fit the locus |
| `menu_form` | a claim naming a quantity of L1's menu that the account does not define, or a menu claim |
| `undefined_quantity` | a claim naming any other quantity the account does not define |
| `quantity_not_read`, `update_not_read` | an expression outside the grammar of 2.4 |
| `second_update`, `second_transport`, `second_family` | a line stated twice |
| `update_without_transport`, `transport_without_update` | one half of the checker route |
| `anchor_term`, `anchors_incomplete` | section 2.6 |
| `empty_family` | Decision 2 |

The compile's refusals (`not_one_target`, `update_not_compiled`, `anchor_not_in_target`, `anchor_not_in_account`,
`anchors_incomplete`, `bound_setting`, `boundary_tag`, `no_route`) are of the same form and are recorded as
refusal events (section 3.2).

**Decision 8 (what a parse refusal says).** It says what was not read and why, in terms of the line refused; it
does not list the language's forms and offers no repair. *Why:* refusals that name the language's lines steer a
writer toward its form (theory 4.1, C019); the forms are in this specification, where a writer reads them. L1's
refusals listed every form; L2's do not. (How a checker's refusal says more is decision S8, section 5.)

### 2.8 What the language leaves out

Grain and span lines (M4), readings of the problem's words as their own statements (M8), named options (M6 and
A012), any claim kind but one (decision 4), world lines beyond L1's (M9), and a compile for worlds that are not
parameter edits of one target (theory S-1).

## 3. The record (M2 (b))

### 3.1 Events

The record is an append-only log of events. Every event has these fields, all required (a field that may be
empty is present as `null`):

| Field | What |
|---|---|
| `seq` | its place in the log, from 0, without gaps |
| `kind` | one of section 3.2 |
| `writer` | `{name, as}`; `as` is one of `person`, `model`, `script`, `search`, `operator`, `checker` |
| `acceptor` | `null`, or the person who accepted it when it was filed; a later acceptance is an `acceptance` event |
| `boundary` | `inside_beta` or `outside_beta`, stated by the writer; no default (decision S7) |
| `reads` | the digests of the earlier events it depends on (none may be later than it) |
| `prev` | the digest of event `seq - 1` (`null` for event 0) |
| `at` | the UTC time it was filed |
| `payload` | what is filed, by kind |
| `digest` | `sha256` over the canonical JSON of every other field (section 3.6) |

*Why:* M2 (b) requires writer, acceptor and boundary tag; theory 4.3 keeps "the proposer as writer and the
acceptance as a separate event"; an append-only log cannot fill an acceptor in later, so the field holds the
acceptor at filing and acceptance is derived from later events.

### 3.2 Kinds of event

| Kind | Payload | Reads |
|---|---|---|
| `statement` | a block's text as written, its parsed content and its content digest (section 3.6) | — |
| `refusal` | a refused block or compile: its text and every refusal of section 2.7 | the statement or inputs refused |
| `input` | a stated input with its role: base world, job family, family of variants, target update, bound setting, mode, assignment, restatement judgment, boundary tag, scope exclusions, port naming, timeout scale, set searched | the statements it names |
| `acceptance` | the event accepted | that event |
| `admission` | a world's content digest admitted as evidence, and what the person read | the world's statement |
| `compile` | the compiled spec as passed to the loader (target, question, candidate), its content digest, the compile's version | every statement and input it used |
| `job_set` | a target's content digest, and per job its question: contract pairs and explicit scope exclusions | the compile of the target |
| `check` | one cell (section 3.4) | the compile, the job set, the family, every input the check reads |
| `search` | a search's result (section 3.3) | the two accounts, the set searched |
| `replay`, `vary` | section 4 | the events replayed or varied |

A compiled spec is stored as an input to the checks that read it (M2 (b): "compiled specs stored as inputs"); a
check is run from the stored spec, never from a spec rebuilt at check time.

### 3.3 Worlds: admission, and worlds a search or a model writes

**Decision 9 (admission is a person's field).** A world's admission is an `admission` event whose writer is a
person; the record refuses an admission written by anything else. Until one is filed, the world's derived status
is *unadmitted*, and every check on it is reported "on an unadmitted world". The record offers no step that admits
a world from a filed observation or measurement. *Why:* the owner: "If that functionality is missing, don't add
it. Just leave as is." The theory's other route ("an observation on file") is not built; an admission event may
cite what the person read, and the admission is the person's. Who may admit, on what, is the owner's (theory 9,
item 2). Every world on file is unadmitted.

**Decision 10 (a world written by a search or a model is a conjecture).** A world statement whose writer is a
`search` or a `model` is marked *conjecture* in its derived status, and stays so after a person admits it: the
admission records that a person took it as a test; it does not turn the world into an observation, and its
writer is not changed. A `search` event records the search, the two accounts it aimed at (content digests), the
set searched (an `input` event filed before the search), whether that set was swept or sampled, and the found
world as a world statement with the search as writer and admission `null` (M2 (b); M6b). *Why:* the owner: "A
world that a search or a model writes is itself a conjecture." It can be criticized and varied like an account.

### 3.4 Check events: what a cell carries

A check event's payload is one cell, as M1 records it (M1 spec, decisions 3, 8, 9 and 16): the status as
returned; the conjunct statuses and `nc_failed_clause`, read from the details; for a refutation, the
counterexample's kind, pair, direction and witness sides; the origin; and further:

- **the checker:** the commit of the last change to `src/fable_harness`, whether that path's tree was clean, the
  mode, and the versions of Python, z3-solver, clingo and pydantic, in the string form of `ReplayLogEntry.runtime_versions`;
- **the judgment** it ran under where the mode needs one, with who stated it and `script_stated` where a script did;
- **the timeout scale** (`FABLE_SLA_SCALE`) in force, since it sets when a cell times out;
- **what it read:** the digests of the compile, the job set, the variant's statement, its transport's content, the
  family, and whether a ledger was passed to the checker;
- **the origin:** who wrote the target and from what; `no_receipt: true` where the candidate's update compiles to
  the target's relation (G on this target: `test_same_update_relation_as_target`) or a runner claim is read off
  how the runner computes the world (theory 4.6);
- **the world's status** at the time of the check: admitted or not, conjecture or not.

`unsettled` and `timeout` are kept as returned and never turned into a verdict; a timed-out check is re-run once
and both results kept (M1 spec, decision 16).

### 3.5 Statuses are derived

No event states a status; each is computed from the log when asked, so none goes stale (C026). The derived
statuses are: an input's acceptance (from `acceptance` events); a world's admission and its conjecture mark; a
cell's "on an unadmitted world"; `no_receipt` from the origin; whether a job set is complete (a cell for every
variant of the family on every job); which cells two accounts are separated on (section 3.7); and replay and vary
outcomes (section 4). A derived status is reported with the events it was derived from.

### 3.6 Identity by digests

**Decision 11.** Digests are `sha256` over canonical JSON: sorted keys, separators `,` and `:`, ASCII, as
`compute_ir_handle` serializes (`ir/schema_adapters.py`). Two digests are kept apart:

- an **event digest** identifies one filing (it covers the time, the writer and `prev`, so the log is a hash
  chain: an edit of an earlier event changes its digest and breaks every later `prev`, and is refused);
- a **content digest** identifies what is filed: for a statement, its kind and parsed content **without** its id,
  its name, its comments and its line numbers; for a compiled spec or an input, its payload.

Event identity is over the constructor's own events, not the kernel's handles, which changed with the second
harness wave without any verdict changing (theory 4.5). *Why:* the chain makes M3's "an edit of an earlier event
is refused" checkable from the log alone; the content digest lets two filings of the same thing be seen as one.

**Decision 12 (a variant's identity).** A variant is an account statement; its identity is its content digest.
Two blocks with the same parsed content under different ids are the same account, and the record files the second
as a restatement of the first, not as a new member of a family. A change of transport alone gives another
identity (the eight O variants have eight). *Why:* M2 asks for "a variant's identity"; ties and Pres count
members, and a renamed copy would count twice. The test shows that renaming a block, moving it and adding a
comment leave its identity unchanged, and that the nine accounts of `accounts_m2.l2` have nine.

### 3.7 What the owner's answer on reading (B) asks of the record

The owner leans to (B), with two conditions: a verdict "can only tell two accounts apart if it adds detail
currently missing. And if it can be used to criticize." M2 does not decide which verdicts steer variation (M6
does, and builds no directed operator until a reading is fixed). It records what each condition needs:

- *tells two accounts apart:* two cells of the same job set, run, mode and bound setting, for two accounts, whose
  statuses differ; derived, never stated (section 3.5);
- *adds detail currently missing:* the record can show which verdicts add none that is already fixed when the check
  is filed: a cell marked `no_receipt` (its target was written from the candidate's own update, so its verdict is
  fixed by how the target was written; X008 result 2). Whether that is all the condition excludes is not settled
  here, and the record does not compute a mark for it;
- *can be used to criticize:* for a refutation, the pair, the witness, and M1's world-state readings (r1), (r1′),
  (r2) and (r3), so that a critic can see whether it lands at a world's state or only through the encoding (Draft
  line 518, theory 4.6).

## 4. Replay and vary (M2 (c))

**Replay** re-runs recorded checks from the record. It (1) re-parses each statement and recompiles each spec and
compares their content digests with the record's; (2) checks that the checker is the recorded one (commit, clean
tree, versions, mode, timeout scale), and if not, refuses to call the run a replay (it is a vary with the checker
as the changed input); (3) runs each check from the stored compiled spec; (4) compares each cell, field by field:
status, every conjunct status, `nc_failed_clause`, the counterexample's kind, pair, direction and both witness
sides, and the origin (the fields M1 pins, M1 spec decision 18); (5) appends a `replay` event listing every cell
as same, different (with the fields that differ) or, for a timed-out cell, as decision S2 says. Replay never
edits a cell.

**Vary** re-runs with one stated input changed (a world added, an anchor list changed, the checker's commit, a
bound setting): it appends the changed input as a new event, recompiles, re-runs the checks that read it, appends
the new cells, and appends a `vary` event that names the input changed (old and new content digests) and lists,
for each (variant, job, run, bound setting), the old cell and the new and whether they differ. No earlier event is
touched. Which input changed is stated, never inferred. What vary does when the changed input is a world added to
one target is decision S3.

## 5. The points M2 says the specification must settle

**S1. Whether the record extends `ReplayLogEntry`, `HistoryRecord`, or neither: neither.** The record is its own
event log (section 3.1); it borrows `ReplayLogEntry`'s mode field and `runtime_versions` form and spec 02 §3.2's
canonical serialization, and does not subclass either. *Why:* `ReplayLogEntry` is one record per MCP tool call,
has no writer, acceptor or boundary field, and comes with spec 02 §3.2's requirement that replay be "`100%`
deterministic", which a timed-out cell does not meet (theory 4.5); extending it would either break that rule or
hide timeouts. `HistoryRecord` is a Θ input: the kernel reads it as a fact about a carrier's history (Part IV
provenance), with events as bare strings; making the constructor's log a `HistoryRecord` would make the
constructor's own bookkeeping a primitive the checker takes as given. If Part IV's provenance of what the
constructor makes is ever asked (theory S-3), a `HistoryRecord` can be written *from* the record, as a stated
input with a writer. The same holds for `SelectionThetaRecord`, which M2 lists among the pieces that exist: a
search's or an operator's episode could be written from the record as one for `evaluate_provenance`; whether M6
does so is M6's to say (milestones, M6), and M2 writes none. [Marr:A]

**S2. What replay compares for a timed-out cell.** The recorded cell stays `timeout`. Replay runs it once under
the recorded timeout scale and reports one of: *timeout again* (matches); *settled on replay* with the status
returned, reported as a difference of kind "timeout resolved", never as a match and never written back into the
original cell; or *error*. The replay's result is a new check event. A cell that did not time out and times out on
replay is reported as a difference. *Why:* spec 03 §7.3 says a timeout "MUST NEVER be coerced" into a verdict
(theory 9, item 6 (b)); keeping both and comparing kinds lets M3's (a) be asserted without counting a
timeout as either outcome.

**S3. What *vary* does when a world is added to one target: it re-runs every job on the new target, keeps the old
cells with the digests they were computed on, and refuses to mix digests.** Adding a world adds an edit to the
target and a scope exclusion to every other job's question, and adds the edit to every transport's edit map, so the
target's content digest, every question and every transport's content digest change. Vary therefore recompiles the
target, files a new job set, and runs every (variant, job) on it, the new world's job included. The old cells
remain, with the old digests. A table or relation (M5's Pres, M6's tie counts) takes cells of one target digest
and, per variant, one transport digest, and refuses a set that mixes them. The `vary` event sets old cell beside
new for each job present in both, labelled as computed on different targets. *Why:* M2 offers both options; they
are compatible, and each is needed: Pres takes one transport per variant across the jobs of one target (theory
4.4), so a relation over the old and new worlds needs every job on the new target; and an old cell is a verdict on
a different question (its exclusions differ, and NonVacuous reads exclusions), so it cannot stand for the new one.
M3's (b) (W3′) is to show it, with no earlier event's digest changed.

**S4. Whether a set of jobs is an entry of `ScopeAndNormalLedger`: no.** A set of jobs is a `job_set` event: a
target digest and, per job, its own question with its contract `{id, e_W}` and its explicit exclusions. The
record does not write `ScopeLedgerEntry` objects. It applies the ledger's rule at the level of the job set: a
job set's id is its content digest, so a job set with a world removed, a contract narrowed or an exclusion changed
is a new job set with a new id, and the old one stays as filed; a second `job_set` event that reuses an id with
other content is refused. *Why:* the ledger keys one contract per entry and refuses a narrowing under one contract
id (`ir/primitives.py`, `classify_ledger_transition` and `ScopeAndNormalLedger.append`); a set of jobs is several
contracts, so as one entry it would make dropping a world from the set a refused narrowing rather than a new set.
And a `ScopeLedgerEntry` requires `DeclaredIndices` with a grain, a boundary and a continuity, which L2 does not
state (grain lines are left out of M2); writing them would fill inputs. Whether checks pass a ledger to
`check_account` is recorded per check (section 3.4); M1 passed none.

**S5. That background, boundary and family are recorded before the checks that read them.** A check event lists in
`reads` the digests of the compile (which reads the world statements: for a runner world its lines, for a checker
target its declared components, which is the background stated for the target in the owner's sense, theory 4.4a),
the job set, the family of variants and the boundary tag; the record refuses a check whose `reads` names an event
not earlier in the log, or that lacks any of these. A family of variants is an `input` event; a variant added after
any check of the family makes a new family, with a new id, and the old family's cells stay with it **(the
specification's own**, pending the owner's answer to S-5, theory 9, item 4: it applies by analogy the text's rule
for a population, Draft line 262). *Why:* the text fixes background before assessment (Draft line 127); the hash
chain makes "earlier" checkable.

**S6. A variant's identity.** Decision 12 (section 3.6).

**S7. The loader defaults a compile states, and exclusions given explicitly.** The compact loader defaults
`author_boundary_tag` to `inside_beta` (`ir/formula_parser.py` line 2852), `contract_provenance` to `declared`
(line 2748), a question's mode to `strengthened_v1` (line 2737), a candidate's id to `cand_default` (line 2846) and,
in `make_question`, an automatic exclusion's rationale to "pre-failure formal scope" (`ir/builders.py` line 1070),
and it ignores a stated automatic rationale (theory 4.3). A compile states every one of these in the spec it
stores: the boundary tag is the boundary of the event that filed the account statement (so it is the writer's, not
the loader's); the contract provenance, the question's and the candidate's mode, and the candidate id are stated;
`auto_exclude_other_edits` is never set, and every exclusion is given in `scope_exclusions` with its
`reason_kind` and a rationale that is true of the target and names its writer. A compile that would rely on a
loader default is refused (`boundary_tag`, and the like). **The specification's own** (the default boundary tag
is the owner's, theory 9, item 2): no default is chosen; the tag must be stated. The test's compile states
`inside_beta`, written as matching the value M1's cells record as the loader's default, and marked as not a
person's judgment of where any writer stands (`compile_inputs.json`). *Why:* audit 15, question 3 recommends
requiring the tag explicitly, "since the present default records an outside proposer as inside".

**S8. Refusals that say more (audit 15, question 8).** A parse refusal is as decision 8. A checker's refusal (a
cell whose status is not `certified`) carries every conjunct's status, not only the first failed; the
counterexample as returned; `nc_failed_clause`; every input the compile took from a default, marked (under S7
there are none, and a cell replayed from M1 records M1's `inside_beta` as `defaulted: true`); and the checker's
provenance of section 3.4. It carries no repair hint. **The specification's own** (theory 9, item 9 lists this as
answered by default, for the owner to confirm): the second of audit 15's options. *Why:* Draft line 280 asks that
a checker's "own provenance and reference are recorded"; the current refusal hides the other failed conjuncts
(audit 15); a repair hint would be the checker writing toward the answer.

## 6. The parse script and its test (M2's "Done when")

`test_m2.py`, against `expected_m2.json` (filed first):

- **parses** P1, W0 to W6 and B1 of `statements.l1`; P2, Gb, Ob and Cb of `statements_b.l1`; and every block of
  `accounts_m2.l2` (the problem P1t, the worlds Wc and Wt, and the accounts Gu and the eight O variants);
- **refuses** T1 (lines 107 and 108 unknown, `locus` and `per-organism` missing), W7 (`survive dd` missing), M (no
  claim) and Xb (lines 33 and 34 not read, line 35 an undefined quantity) at the lines and in the numbers M1
  records (`expected_m1.json`, `a.refusals`); G (lines 127 to 129) and O (line 137) of `statements.l1` as menu
  forms; and the five ill-formed blocks: I1, an update with no transport; I2, anchors naming the checker's
  components `Gen` and `Kt`; I3, an update reading `fitness(g)`; I4, anchors that say nothing of the start share
  and the survivals the update reads; I5, a problem whose family names no world;
- **compiles** the `update:` and `transport:` lines of Gu (G of M1 (b)) and the eight O variants, in all three
  runs of M1 (b) and both bound settings, to the candidate `compile_b.Build` builds for that variant (54
  candidates, compared as whole objects), and the target's update to M1 (b)'s target (6 targets); the only
  differences allowed are the candidate's id (`cand_Gu` for `cand_G`) and the boundary tag, which the M2 compile
  states and M1 left to the loader; the worlds the M2 parser reads have M1 (b)'s states;
- shows that a refused line fills nothing, that Gu's update compiles to the target's relation and no O variant's
  does, and the identity rules of decision 12.

The audit's findings and their answers are section 9. A compile from these lines was M2's "Not shown"; it is now
shown for this target, by comparison with M1 (b)'s hand-written encoding, and no checker was called. [Marr:I]

## 7. Choices this specification is written under that are the owner's

| Theory 9 item | The choice here | Where |
|---|---|---|
| 2: who admits, boundary default | a person admits; no observation route; no default tag, the tag is stated | decisions 9, S7 |
| 4: S-5, when the family is fixed | before any check that reads it; a later variant makes a new family | S5 |
| 5: transport-only variants | separate account blocks with separate identities; membership in \(\mathcal V\) left to M5's two reports | decisions 7, 12 |
| 6 (b): timed-out cells | kept as `timeout`, compared by kind on replay | S2 |
| 8: reading (A) or (B) | the record keeps what (B) and the owner's two conditions need; steering is M6's | section 3.7 |
| 9: refusals that say more | audit 15's second option, no repair hint | decision 8, S8 |

## 8. What this specification does not settle, and what cuts against it

- **The update and the claims are not checked against each other.** An account can state an update that its
  claims do not follow; the checker checks the one and the runner the other. On this case Gu's update is
  `p(R)·copies(R)` and the O variants' `p(R)·carriers(R)`, as written; nothing enforces it.
- **The compile covers one target of two-allele worlds.** Worlds that differ in components (W6, B1) are refused by
  the compile, as by M1 (theory S-1).
- **Who wrote it.** The L2 forms of G and the O variants, the target's update, the port naming and the five
  ill-formed blocks were written by an agent that holds the gene-level answer, as every input on file was (theory
  3). The fixture shows machinery only (milestones, "The first case").
- **The comparison is textual.** The compile reproduces M1 (b)'s relations character for character because its
  term-writing rule (section 2.5) was written to; an update equal in value but written in another order would
  compile to a different text and a different content digest. Equivalence of relations is not decided here.
- **"Adds detail currently missing"** (section 3.7) is not read beyond `no_receipt`.

## 9. Audit: findings and answers

Two agents, working apart, are to read this specification. Each finding and its answer will be entered here.
