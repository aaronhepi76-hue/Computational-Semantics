---
title: "Constructor bridge 05: specification of milestone M2, the constructor's statement language and its record"
created: 2026-12-17
status: draft
method: "LLM-assisted. Written by the agent that builds M2, from M2's text in 02_milestones.md (its rules, the table of files to bring in, the first case and M2 itself), sections 4.1 to 4.6 and 9 of 01_bridge_theory.md, the M1 specification (04_m1_fixture_specification.md) and M1's fixture code, spec 02 (sections 2.7.1, 2.7.2 and 3.2) and the built pieces in src/fable_harness/ (ir/primitives.py, ir/mcp_schemas.py, ir/schema_adapters.py, ir/formula_parser.py, ir/builders.py, kernel/f1_portfolio.py, kernel/f2_a_nc_nv.py), and three things the owner said after the proposal's text was last revised (quoted in the introduction). The parse script and its test were written beside it; their expectations were filed and committed before the script first ran. Revised after an audit by two agents working apart (section 9 answers every finding; the revision follows the orchestrating session's rulings for the round, fix_round_1); the new fixture blocks and expectations of the revision were committed before the changed script was run. Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests, M1's files or the other files of the proposal."
sources:
  - semantics/spec/06_constructor_bridge/02_milestones.md
  - semantics/spec/06_constructor_bridge/01_bridge_theory.md
  - semantics/spec/06_constructor_bridge/04_m1_fixture_specification.md
  - semantics/spec/02_cfs_ir_and_driver_protocol_spec.md
  - semantics/audit/15_construction_side/00_summary.md
  - src/fable_harness/ir/primitives.py
  - src/fable_harness/ir/mcp_schemas.py
  - src/fable_harness/ir/formula_parser.py
  - src/fable_harness/ir/builders.py
  - src/fable_harness/kernel/f1_portfolio.py
  - tests/fable_harness/test_w1_deriv10.py
  - tests/fable_constructor/fixtures/brought_in/x008/
  - tests/fable_constructor/fixtures/m1/
  - tests/fable_constructor/fixtures/m2/
layer: semantics (specification for a proposal; see ADR-0005)
---

# Constructor bridge 05: specification of M2

M2 specifies (a) the constructor's statement language, (b) its record and (c) replay and vary, and shows with a
script that the language can be parsed. The record is built in M3, after the audit; nothing here is production
code. "M2" and "M3" are the milestones' texts in `02_milestones.md`; "theory" is `01_bridge_theory.md`; "M1 spec"
is `04_m1_fixture_specification.md`; "spec 02" is `semantics/spec/02_cfs_ir_and_driver_protocol_spec.md`. The
language is called **L2** here: it is L1 (X008's language) with the quantity menu removed, quantities defined by
expression (as in X008's part B), and the `update:` and `transport:` lines added. [Marr:A]

**What the owner has said since the proposal's text was last revised.** The proposal's files are not revised for
these (the owner: "Continue without revising"); this specification follows them and says where.

- On which verdicts may steer variation (theory 4.4, readings (A) and (B)): "B sounds closer. … A verdict can only
  tell two accounts apart if it adds detail currently missing. And if it can be used to criticize." Section 3.8
  says what the record keeps so that this can be applied; which verdicts steer is M6's to settle.
- The theory has a world admitted "by a person or by an observation on file". Nothing in the machine observes, and
  the owner said: "If that functionality is missing, don't add it. Just leave as is." The record keeps a world's
  admission as a field a person fills; no step admits a world from a filed measurement (section 3.4).
- A world that a search or a model writes is itself a conjecture: this is the orchestrating session's reading of the
  owner's answer, not the owner's words. Told that a verdict on a made-up world can show where two accounts disagree
  but cannot say which is false, the owner said: "Which is false because the world in this situation is like a conjecture? If so, that's fine." (ledger, section 8). Section 3.4 records such a world so. Every
  world on file was written by a model session, so every world on file is a conjecture. *(Corrected 2026-12-18, M9
  fix round 1, ruling 16: this sentence stood here in quotation marks as the owner's.)*

Each decision says what is decided and why. A decision on a point theory section 9 leaves to the owner says so,
states the choice this specification is written under, and is marked **(the specification's own)**. Section 9
answers each finding of the audit.

## 1. Where things are

**Decision 1.** The specification is this file. The parse script is `tests/fable_constructor/fixtures/m2/lang_m2.py`
(the parser and the resolution of references) with `compile_m2.py` (the compile of `update:` and `transport:`
lines, of questions and of whole specs, and the record of what the loader fills; it calls no checker); its test is
`tests/fable_constructor/test_m2.py`. The fixtures are `fixtures/m2/accounts_m2.l2` (G and the eight variants of O
of M1 (b) written in L2, and the probe worlds Wc and Wt as world blocks), `fixtures/m2/ill_formed.l2` (five
ill-formed blocks, filed before the first run), `fixtures/m2/ill_formed_2.l2` (blocks filed after the audit, before
the changed script ran), `fixtures/m2/compile_inputs.json` (the compile's inputs with their writers) and
`fixtures/m2/expected_m2.json` (the expected outcome of every block, of the compile and of the loader record). The
script imports neither X008's parser nor anything from `src/` at parse time; the compile's loader record imports
the loader; the test imports M1's `compile_b.py` read-only, to compare. *Why:* M2 asks for "a script"; M1's rule
puts fixture code under `fixtures/`; a parser written apart from X008's shows that the specification, not the old
code, is what is parsed.

## 2. The language (M2 (a))

### 2.1 Blocks and lines

A source is a sequence of blocks. A block begins with a header, `problem <id>`, `world <id>` or `account <id>
<name words>`, and ends with a line `end`. One statement per line; `#` begins a comment, which is not part of any
statement. A line outside a block is refused (`outside_block`). A header met inside an open block closes that
block, refused as `no_end`, and opens the next, so a missing `end` loses no block. **Numbers are exact:** in world
lines a number is written `-?digits` or `-?digits/digits`; in expressions every number is an integer written in
plain decimal digits. Decimal points, exponents, base prefixes (`0x2`) and underscores (`1_0`) are refused
(`number_not_read`). [Marr:A]

### 2.2 Problem blocks

| Line | Form | Required |
|---|---|---|
| text | `text: <words>` | at least one |
| family | `family <id>: <world ids>` | at least one; each names at least one world; each id once in the block |
| rivals | `rivals: <account ids>` | at least one; the list is open (later lines may add more) |

**Decision 2.** A family that names no world is refused (`empty_family`); L1 accepted it. *Why:* a claim "over" an
empty family is checked nowhere and would pass vacuously. A problem's `rivals:` line is a list of names that the
problem proposes; it is not the family of variants a relation is computed over (decision 16).

### 2.3 World blocks

L1's world lines, unchanged in form: `heredity copying|blending`, `locus <name>: <alleles>`, `per-organism 2`,
`survive <genotype> <share>`, `survive <trait> <a> <b>` (blending), `pass <heterozygote> <allele> <share>`,
`start <allele> <share>`, `start <value>:<share> ...` (blending), `trait <name>`, `run <n>`. A copying world
states every genotype's survival and every start share but the last allele's; a heterozygote with no `pass`
line passes each allele with share 1/2 (the runner's rule, X008 `gamete_share`). Grain and span lines are M4's
(M2, "Left out"); a world block that defines a quantity is refused as an unknown line.

**Decision 2a (repeated lines and ranges).** A line that states again what an earlier line of the block stated
(the same genotype's survival, the same heterozygote's passing, a second `run`, `heredity`, `locus`, `trait`,
`per-organism`, or start share of one allele) is refused (`second_line`); the block is refused, so neither value
is used. A survival is a weight: it may not be negative, and it has no upper bound (W6 on file has `survive de
11/10`). A passing share and each start share lie in [0, 1]; stated start shares sum to at most 1, and to exactly
1 when every allele's is stated; a blending start distribution sums to 1; `run` is at least 1. A value outside its
range is refused (`value_out_of_range`). *Why:* L1 kept whichever repeated line came last, and accepted shares
outside [0, 1] (audit 2, 1.22); either would put into the record a world nobody stated.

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
appear only inside it. A quantity's name may not appear in an expression. A division whose divisor is the literal
`0` is refused (`division_by_zero`); a divisor that is zero only once evaluated is refused by the compile (section
2.6). This is X008 part B's grammar (`lang1b.py`), with integers only. [Marr:A]

**Decision 3 (the menu is removed).** L1's quantity menu (`change`, `copies`, `carriers`) is refused as a menu
form (`menu_form`) where a claim names `copies` or `carriers` and the account has no quantity line for it. L1's
menu claims (`claim follows <q1> <q2>`, `claim fades-without-copying`, `knowledge-of`) are refused as menu forms
whatever the account defines: L2 has no such claim form (decision 4). A claim naming another quantity the account
does not define, or one whose definition could not be read, is refused as `undefined_quantity`. *Why:* theory 4.1,
"Accounts define their own quantities (X008 part B). A menu of quantities writes the answer in"; M2's "Done when"
refuses G and O of `statements.l1` "as menu forms". The menu's names are kept in the parser only so that a refusal
can say which kind of line it refused.

**Decision 4 (one claim kind).** The only claim form is `claim follows change <q> over <family>`: at every
generation of every world of the family and for every allele present, the sign of the allele's change equals the
sign of `q - 1` (X008 part B's reading). *Why:* it is the one claim on file that an account states over quantities
it defines; others (spans, M4) come with their milestones.

### 2.5 The `update:` line and what it compiles to

`update: next(R) = <expression>` states the account's one-generation update: the share of allele R in the next
generation, as an expression in the language's primitives. It is the account's route to the checker, together
with its transport (section 2.6); the account's claims are its route to the runner. The parser does not check that
the update and the claims agree (section 8).

**Decision 5 (the compile, for one target).** M2 specifies, and `compile_m2.py` carries out, the compile for the
case M1 (b) builds: two-allele one-locus copying worlds that are parameter edits of one base world. Anything else
is refused by the compile (`not_one_target`), not approximated.

- *Port naming* (filed in `compile_inputs.json`). With the locus's alleles (A1, A2) in the order of its `locus`
  line: `p0` is A1's share now and `p1` next; `sAA`, `sAa`, `saa` the survivals of the genotypes, A1 written A
  and A2 written a; `t` A1's share among the heterozygote's gametes. These are the compile's names for the world's
  parameters. Components: `Init` (holds `p0`), `KsAA`, `KsAa`, `Ksaa`, `Kt`, and `Gen` (the update). A candidate's
  names carry a prefix stated by the compile.
- *The update.* The expression is instantiated at R = A1 (with two alleles the other is fixed). The compile takes
  updates of the form `sum(N) / sum(D)` where each of N and D is a product of primitives and integer
  subexpressions containing `freq(g)` once, with division by integer subexpressions only; it refuses others
  (`update_not_compiled`). Integer subexpressions are evaluated exactly; a zero divisor is refused
  (`division_by_zero`). Each genotype's term is written as `freq(g)` (`p0*p0`, `2*p0*(1-p0)`, `(1-p0)*(1-p0)`),
  then each parameter read in the order written, then the constant factor in parentheses if it is not 1; a term
  whose constant factor is 0 is dropped. The relation is `p1 * (D) == N`.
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
  writer.

*Why:* M2's "Done when" asks that the lines "compile to M1(b)'s relations and transports"; M1 (b) settled the
encoding (M1 spec, decisions 4 to 7). The test compares the whole compiled spec with what M1 (b) builds (section
6). [Marr:I]

### 2.6 The `transport:` line

- `transport: glossary` maps each of the candidate's ports, components and edits to the target's of the same name.
- `transport: anchors <entry>; <entry>; ...`, where an entry is `<term> -> <term> <term> ...` (the candidate's
  component, then the target components it is anchored to, in order) or the clause `parameters -> same` (each
  parameter component of the candidate is anchored to the target component holding the same parameter). A term
  is `update` (the update component) or one of `start(<allele>)`, `survive(<genotype>)`, `pass(<genotype>,<allele>)`
  (the component holding that parameter of the world): it names a part of the world's mechanism, never a name of a
  compiled spec. The edits map `id` to `id` and each world's edit to the candidate's; the port map sends each
  candidate port to the target's port of the same parameter.

**Decision 6 (anchors are stated, not filled).** An anchors line must state the update's anchors and, for each
kind of parameter the update reads (`freq` or `p` reads the start share, `survive` the survivals, `share` the
passing share), either an entry or the `parameters -> same` clause; otherwise it is refused (`anchors_incomplete`).
The compile checks the rest component by component and refuses a candidate component with no anchors
(`anchors_incomplete`), and an anchor naming a part the target or the account does not hold
(`anchor_not_in_target`, `anchor_not_in_account`). A term that is not one of the four forms (for instance `Gen` or
`Kt`) is refused (`anchor_term`); a transport line that cannot be read otherwise (a misspelt kind, an entry
without `->`, a component anchored in two entries) is refused (`transport_not_read`). An update line without a
transport line is refused (`update_without_transport`), and a transport line without an update
(`transport_without_update`). *Why:* X008's compile "supplied the glossary itself" (theory 4.1), and M1 (b)'s rule
that "every O parameter component is anchored to its counterpart" was the build's (M1 spec, decision 7); in L2 the
writer states it.

**Decision 7 (variants of a transport are separate accounts).** The eight variants of O of M1 (b) are eight
account blocks that differ only in their transport line (`accounts_m2.l2`). *Why:* named options inside one
account (A012) are left out of M2 ("Left out: … options"); a change of transport alone makes another candidate
(theory 9, item 5), so a separate block is the only form L2 has for it. Whether such blocks form one family of
\(\mathcal V\) is the owner's (item 5) and M5's to report both ways.

### 2.7 Refusals

A refusal names the block, the line number (or none, for a missing line or a block-level fault), the line, a code
and a reason. Every unread line of a block is refused, not only the first. A block with any refusal is refused as
a whole: it has no identity (section 3.6), nothing reads its content, and a refused line leaves its slot empty
(the script empties the `update` and `transport` slots of a line refused for its pair, and of a refused repeated
line). Nothing is supplied from a default, from another block or from the menu. Codes:

| Code | Refused |
|---|---|
| `outside_block`, `no_end` | a line outside any block; a block with no `end` before the next header or the end of the source |
| `unknown_line` | a line that is not read as a line of its block's kind; a claim line that is not read |
| `number_not_read` | a number that is not written as section 2.1 says |
| `value_out_of_range` | decision 2a |
| `missing_line` | a required world or problem line that is absent or could not be read |
| `missing_claim` | an account with no claim line |
| `not_a_genotype`, `not_a_heterozygote`, `per_organism` | world lines that do not fit the locus |
| `second_line` | decision 2a; a quantity, update, transport or family stated again in the block |
| `menu_form`, `undefined_quantity` | decision 3 |
| `quantity_not_read`, `update_not_read` | an expression outside the grammar of 2.4 |
| `division_by_zero` | a literal zero divisor (section 2.4) |
| `update_without_transport`, `transport_without_update` | one half of the checker route |
| `anchor_term`, `transport_not_read`, `anchors_incomplete` | decision 6 |
| `empty_family` | decision 2 |
| `unresolved_reference`, `duplicate_id` | section 2.8 |

The compile's refusals (`not_one_target`, `update_not_compiled`, `division_by_zero`, `anchor_not_in_target`,
`anchor_not_in_account`, `anchors_incomplete`, `bound_setting`, `boundary_tag`, `no_route`) are of the same form
and are recorded as refusal events (section 3.2).

**Decision 8 (what a parse refusal says).** It says what was not read and why, in terms of the line refused; it
does not list the language's forms and offers no repair. *Why:* refusals that name the language's lines steer a
writer toward its form (theory 4.1, C019); the forms are in this specification, where a writer reads them. The test
checks that no reason carries a form placeholder or a list of names (`test_reasons_list_no_forms`). (How a
checker's refusal says more is decision S8, section 5.)

### 2.8 References between blocks

A claim's `over <family>`, a family's world ids and a `rivals:` list refer to other blocks by id.

**Decision 9 (resolution).** Sources are filed in an order. A block's references resolve against the parsed
(unrefused) blocks of its own source and of sources filed before it. A family's world ids must each resolve to a
world, and a claim's family to a family of a parsed problem; otherwise the line is refused
(`unresolved_reference`). A rival need not resolve: the list is open, and the derived status of a problem lists
its rivals not yet filed and those refused (P1 names G and O, both refused in L2; P2 names Xb). A block id already
filed with other content is refused (`duplicate_id`), and so is a family id already filed with other worlds;
filed again with the same content, it is a duplicate filing (section 3.6). *Why:* both auditors found references
that resolve nowhere accepted (audit 1, A4; audit 2, 2.3); resolution against what is already filed matches the
rule that inputs are fixed before what reads them.

**Decision 10 (identity under references).** A statement's content digest covers the ids it refers to, not the
content of what they name. The statement event's `reads` holds the event digests its references resolved to when
it was filed (section 3.1), so what an id named at filing is kept. Since an id cannot be filed again with other
content, within one record an id names one block and one family; a family with another set of worlds is a new
family id, and an account that claims over it is a new statement. So an account's identity does not change when
something it refers to changes, because nothing it refers to can change: a change is a new id. *Why:* ruling 5 of
the round; audit 1, A4, and audit 2, 2.2, found the earlier text's "identity leaves out ids" true only of the
block's own id.

### 2.9 The question, the whole spec, and the at-state form

**Decision 11 (the question a check asks).** For a job W of the one target, the compile writes the question
`q_<W>`, in the run's mode, with query `{"kind": "production", "target_ports": ["p1"]}` (an input of role `query`:
the next share is what is asked about), contract pairs `[id, e<W>]`, `contract_provenance: declared` (an input
with a writer: the filer of the job family declares the contract), and `scope_exclusions` listing every other
world's edit with the stated `reason_kind` and a rationale formatted from a stated template (an input with a
writer; M1's is `formal_scope` and the template in M1's `inputs.json`). `auto_exclude_other_edits` is never set.
For the **at-state form** (M1 spec, decision 12), the target and candidate are rebuilt with a world X's state as the
base, no edit, every parameter the relation reads pinned as a conjunct of both update relations, and the question
`q_at_state` with contract `[id]` and no exclusions. *Why:* both auditors found the question unspecified and
unbuilt (audit 1, A3; audit 2, 1.9); M1 (b)'s checks and at-state calls are what M3 (a) replays.

`compile_m2.compile_spec` writes the whole spec of a cell (target, question, candidate). The test captures, at
its call of the loader and without calling the checker, every spec M1 (b)'s `compile_b` builds (378 one-target
cells and 432 at-state calls) and compares each with M2's, whole; the only differences are the candidate's id
(`cand_Gu` for `cand_G`) and the boundary tag, which M2's compile states and M1 left to the loader.

### 2.10 What the language leaves out

Grain and span lines (M4), readings of the problem's words as their own statements (M8), named options (M6 and
A012), any claim kind but one (decision 4), world lines beyond L1's (M9), and a compile for worlds that are not
parameter edits of one target (theory S-1).

## 3. The record (M2 (b))

### 3.1 Events

The record is an append-only log of events, one JSON object per line. Every event has these fields, all required
(a field that may be empty is present as `null`):

| Field | What |
|---|---|
| `seq` | its place in the log, from 0, without gaps |
| `kind` | one of section 3.2 |
| `writer` | `{name, as}`; `as` is one of `person`, `model`, `script`, `search`, `operator` (an M6 operator applied by the machine), `checker`, `runner` |
| `acceptor` | `null`, or a person who accepts the event in the same act as its filing |
| `boundary` | `inside_beta` or `outside_beta` (decision 13) |
| `reads` | the **event digests** of the earlier events it depends on; none may be later than it |
| `prev` | the event digest of event `seq - 1` (`null` for event 0) |
| `at` | the UTC time it was filed |
| `payload` | what is filed, by kind; content digests (section 3.6) appear here, never in `reads` |
| `digest` | the event digest: `sha256` over the canonical JSON of every other field |

*Why:* M2 (b) requires writer, acceptor and boundary tag; theory 4.3 keeps "the proposer as writer and the
acceptance as a separate event". An event's acceptance is derived from its `acceptor` field and from later
`acceptance` events (section 3.5).

### 3.2 Kinds of event

| Kind | Payload | Reads |
|---|---|---|
| `source` | a source file's text and its sha256, and its language (L1, L1b, L2); used for text in a language L2 does not parse (M1 (a)'s L1 blocks) | — |
| `statement` | a block's text as written, its language (`L2`), the parser's name and version (`PARSER_VERSION`), its parsed content and its content digest | the statements its references resolved to |
| `refusal` | a refused block or compile: its text and every refusal of section 2.7 | the statement, source or inputs refused |
| `input` | a stated input with its role (below) and its value | the statements or inputs it names |
| `acceptance` | the event accepted | that event |
| `admission` | a world statement's content digest admitted as evidence, and what the person read | the world's statement |
| `job_set` | a target's content digest, its form (`one_target`, `at_state`, `compile_down`), and per job the question (section 2.9) | the job family, the inputs of the question |
| `compile` | one cell's spec as passed to the loader (target, question, candidate), the compiler (file and sha256), the **loader record** (decision S7), and the content digests of spec, target and transport | the job set, the account's statement or source, every input used |
| `check` | one checker cell (section 3.3) | the compile, and for the `one_target` form the family of variants |
| `runner_cell` | one runner cell (section 3.3) | the world's and the account's statements or source, the runner input |
| `search` | a search's result (section 3.4) | the two accounts, the set searched |
| `replay`, `vary` | section 4 | the events replayed or varied |

**Input roles:** base world; job family (its world statements, by event digest); family of variants (its
account statements, by event digest; decision 16); target update; port naming; prefixes; bound setting; run (mode
and whether an assignment is declared); assignment; restatement judgment; query; contract provenance;
scope-exclusion reason kind and rationale template; resource caps (decision S2); runner (the runner's file and
sha256); built IR (decision 17); set searched. One `compile` event holds one cell's spec; a check reads its own
compile event and is run from that stored spec, never from a spec rebuilt at check time (M2 (b): "compiled specs
stored as inputs", here stored in the compile event the check reads).

### 3.3 What a cell carries

**A checker cell** (`check`) carries what the checker returned, as M1 records it (M1 spec, decisions 3, 8 and 16):
the status; every conjunct status (`F1`, `F2`, `A`, `NonCircular`, `NonVacuous`, `ExposureComplete`) and
`nc_failed_clause`, read from the details; the envelope's counterexample (its kind, and for an `F1Counterexample`
the pair, the direction and both witness sides); the digest of `details_json`; and, for a timeout, the re-run's
result beside it. And:

- **the call:** every argument passed to `check_account` beyond the four objects: the mode argument, the resource
  caps as values (when none are passed, the values of `KernelResourceCaps()` at the recorded commit, marked as the
  checker's default), whether `indices` were passed and their values, whether a ledger or a new ledger entry was
  passed, `require_scope_exclusions`, `relabelling_edits`, `enforce_respect`;
- **the checker:** the commit of the last change to `src/fable_harness`, whether that path's tree was clean, and
  the versions as M1 records them, a mapping with the keys `python`, `z3-solver`, `clingo`, `pydantic`; where a
  `ReplayLogEntry` string is wanted it is written `python=…;z3-solver=…;clingo=…;pydantic=…` in that order;
- **the judgment** it ran under where the mode needs one, with who stated it and `script_stated` where a script did;
- **context, not identity:** the machine (platform and processor) and, in a test run, `FABLE_SLA_SCALE`. Neither is
  read by the checker (`FABLE_SLA_SCALE` scales the harness tests' time assertions only); the machine's speed bears
  on whether a call times out under the caps.

No status is stored in a cell beyond what the checker returned: the origin's `no_receipt`, a world's admission and
conjecture mark, and the world-state readings are derived (section 3.5).

**A runner cell** (`runner_cell`) carries the world, the account, the claim, the verdict (`holds`, `fails`, `not
applicable`, `read`), the counts as the runner gives them (generations checked, or checks of present variants),
the failures and the first failures, the runner (file and sha256), and the **runner part** the claim's quantity
is read from (for X008's `follows change copies`, the runner's own step; M1 spec, decision 9).

**An at-state cell** is a `check` whose compile belongs to a job set of form `at_state`; the witness at the state
is derived from it (F1 false with direction forward or backward; M1 spec, decision 12).

### 3.4 Worlds: admission, and worlds a search or a model writes

**Decision 12 (admission is a person's field).** A world's admission is an `admission` event whose `writer.as` is
`person`; the record refuses an admission whose `writer.as` is anything else. The record can check only the field
the filer states; it cannot establish that a person wrote it. Admission attaches to the world statement's
**content digest**. Until one is filed, the world is *unadmitted*. The record offers no step that admits a world
from a filed observation or measurement. *Why:* the owner: "If that functionality is missing, don't add it. Just
leave as is." The theory's other route ("an observation on file") is not built; an admission event may cite what
the person read, and the admission is the person's. Who may admit, on what, is the owner's (theory 9, item 2).

**Decision 12a (a world written by a search or a model is a conjecture).** The conjecture mark attaches to a world
statement's content digest and holds if any filing of that content has `writer.as` `search` or `model`. It stays
after a person admits the world: admission records that a person took it as a test; it does not turn the world
into an observation, and its writer is not changed. Writers are filed under the `as` of what they are: X008 (build
session 6) and the rounds' evidence readers are `model`, so **every world on file is a conjecture**, and
unadmitted. A `search` event records the search, the two accounts it aimed at (statements by event digest), the
set searched (an `input` filed before the search), whether that set was swept or sampled, and the found world as a
world statement with the search as writer and no admission (M2 (b); M6b). *Why:* the owner, told that a verdict
on a made-up world cannot say which of two accounts is false: "Which is false because the world in this situation is like a conjecture? If so, that's fine." (ledger, section 8), which the orchestrating session reads as: a
world that a search or a model writes is itself a conjecture *(corrected 2026-12-18, M9 fix round 1, ruling 16: that
reading stood here as the owner's words)*. It can be criticized and varied like an account.

A checker cell reads the states of the worlds its contract contrasts (the base at `id`, the job's world at `e_W`)
on a target that holds every world of its job family as an edit. Its derived status lists each world of its
contract that is unadmitted or a conjecture, and, apart, those of the target's other worlds.

### 3.5 Statuses are derived

No event states a status; each is computed from the log, as of a given `seq`, so none goes stale (C026). The
derived statuses are:

- an event's acceptance (its `acceptor` field, and later `acceptance` events);
- a world's admission and its conjecture mark (decisions 12, 12a), and a cell's worlds as unadmitted or conjectures;
- **`no_receipt`** (decision 14);
- a job set's completeness: a cell for every variant of the family on every job, in every run and bound setting the
  job set's inputs name (on the first case 9 × 7 × 3 × 2 = 378);
- **the world-state readings** (r1), (r1′), (r2), (r3) of each refuted one-target cell, by M1 spec decisions 10 to 14,
  from the cell, the at-state cells of the same run, bound setting and variant, and the states of the target's
  worlds;
- which cells separate two accounts (section 3.8);
- a duplicate filing: a statement whose content digest equals an earlier statement's is a duplicate filing of it,
  not a new member of any family (decision 15);
- a job set filed after a refutation on a job set of the same target whose jobs or exclusions it narrows (the
  ledger's concern, decision S4);
- replay and vary outcomes (section 4).

A derived status is reported with the events it was derived from.

### 3.6 Identity by digests

**Decision 13a (two digests).** Digests are `sha256` over canonical JSON: sorted keys, separators `,` and `:`,
ASCII, `allow_nan=False`, as `canonical_json_bytes` and `compute_ir_handle` serialize (`ir/schema_adapters.py`).

- An **event digest** identifies one filing (it covers the time, the writer and `prev`); `reads` and `prev` hold
  event digests.
- A **content digest** identifies what is filed: for a statement, its kind and parsed content without its own id,
  its name, its comments and its line numbers (decision 10 for the ids it refers to); for a compiled spec, the spec
  as passed to the loader; for a **target**, the compiled `target_org`; for a **transport**, the transport as the
  loader built it (`candidate.transport` in the compile event's loader record), which changes when the target's
  edits change; for an input, its role and value.

Event identity is over the constructor's own events, not the kernel's handles, which changed with the second
harness wave without any verdict changing (theory 4.5).

**Decision 13b (an edit of an earlier event is detected against a head kept outside the log).** After each append
the record writes the head (`seq` and event digest of the last event) to a file beside the log, and both are
committed to git. The record's loader recomputes every event digest and `prev` and refuses the log at the first
mismatch; it then compares its last event with the head file. An edit to an earlier event that recomputes every
later digest and `prev` yields a consistent chain and is caught only by the head; an edit that also rewrites the
head is caught only against the committed history. *Why:* audit 1, A9: a hash chain alone does not make an edit
checkable "from the log alone". M3 (d)'s test edits an earlier event twice, once leaving the chain broken (refused
at that event) and once recomputing the chain (refused at the head).

**Decision 15 (a variant's identity).** A variant is an account statement; its identity is its content digest.
Two blocks with the same parsed content under different ids are the same account: the second is a duplicate filing
(section 3.5), not a new member of a family. A change of transport alone gives another identity (the eight O
variants have eight). *Why:* M2 asks for "a variant's identity"; ties and Pres count members, and a renamed copy
would count twice. The test shows that renaming a block and moving it below a new comment (which shifts its lines)
leave its identity unchanged, and that the nine accounts of `accounts_m2.l2` have nine.

### 3.7 Where each field comes from (one definition each)

**Decision 13 (the boundary tag).** **(The specification's own**, theory 9, item 2.) The system whose boundary β
is meant is the constructor: the record's own processes (`as` `script`, `search`, `operator`, `checker`,
`runner`) are `inside_beta` by this definition, not by default. A `person` or a `model` states its own tag on each
event it files; there is no default for them. A candidate's `author_boundary_tag` is the `boundary` of the
statement event that filed the account. The test's account statements are filed by the M2 build agent, a model,
which states `inside_beta` to match the value M1's cells record as the loader's default (`compile_inputs.json`);
it is not a person's judgment of where any writer stands.

**Decision 14 (`no_receipt`).** Derived, by one rule per kind of cell. A checker cell has `no_receipt` when, in its
compile event's spec, the candidate's update component relation, with the candidate's prefix removed, is the same
text as the target's update component relation: the candidate's verdict is then fixed by how the target was
written (theory 4.6; X008 result 2). A runner cell has it when its runner part is the runner's own step. A check of
built IR with no update component named has none (`null`). On M1's cells this rule and M1's (the target "written
from the candidate's own update", M1 spec, decision 9) give the same values (G true, every O variant false), and
M1's compile (a) applied this very comparison before writing an origin (M1 spec, decision 2). A replayed M1 cell is
compared with M1's by the derived `no_receipt` against M1's stored one, and by the target input's writer and
`written_from` against M1's origin fields; on M1's re-run (section 4.1) the target input is filed from M1's
`inputs.json`, so these are M1's.

**Decision 16 (the family of variants).** The family a relation is computed over is an `input` of role `family`
that lists account statements by event digest, filed before any check that reads it. A problem's `rivals:` line
is not the family: it is the open list of names the problem proposes. The derived status of a family reports
members not among any problem's rivals and rivals not in the family; neither is refused.

### 3.8 What the owner's answer on reading (B) asks of the record

The owner leans to (B), with two conditions: a verdict "can only tell two accounts apart if it adds detail
currently missing. And if it can be used to criticize." M2 does not decide which verdicts steer variation (M6
does, and builds no directed operator until a reading is fixed). It records what each condition needs:

- *tells two accounts apart:* two cells of the same job set, run, mode and bound setting, for two accounts, whose
  statuses differ; derived (section 3.5);
- *adds detail currently missing:* the record can show which verdicts add nothing, being fixed when the check is
  filed: a cell with `no_receipt`. A second reading is on file in the proposal: theory 4.4a's reason (2), a world
  that separates by adding "a line of a kind the language has that the background stated for the target lacks".
  The record keeps each world's lines and each target's components, so for a separating pair of cells it can be
  derived whether the world adds a line of a kind the base lacks; M6b computes it. M2 computes neither as a mark
  that steers;
- *can be used to criticize:* for a refutation, the pair, the witness, and the derived world-state readings, so that
  a critic can see whether it lands at a world's state or only through the encoding (Draft line 518, theory 4.6).

## 4. Replay and vary (M2 (c))

### 4.1 Replay

**Replay** re-runs recorded checks from the record. It (1) re-parses each L2 statement with the recorded parser
version and recompiles each spec with the recorded compiler, and compares content digests with the record's (a
parser or compiler of another version is reported, and the run is a vary with it as the changed input); (2) checks
that the checker is the recorded one (commit, clean tree, versions) and that the recorded caps and call arguments
are passed, and refuses otherwise to call the run a replay; the machine and `FABLE_SLA_SCALE` are reported, not
gated on; (3) runs each check from the stored spec in its compile event, and each runner cell with the recorded
runner; (4) compares, by kind:

| Kind | Compared |
|---|---|
| checker cell (and at-state cell) | status, every conjunct status, `nc_failed_clause`, the counterexample's kind, pair, direction and both witness sides, the `details_json` digest |
| runner cell | verdict, counts, failures, first failures |
| derived readings and `no_receipt` | recomputed from the replayed cells and compared with those derived from the recorded ones |

and (5) appends a `replay` event listing every cell as same or different (with the fields that differ). Replay
never edits a cell. A timed-out cell is compared as decision S2 says.

**M3 (a), replay of M1.** M1 kept no log and no compiled specs (M1 spec, decision 2). M3 (a) is read as: M1's runs
are made once more with the record on, and a replay of that record gives M1's tables. On the re-run:

- compile (b)'s 378 checker cells and 432 at-state calls are filed as `compile` and `check` events of job sets of
  forms `one_target` and `at_state`, the spec of each captured at M1's call of the loader (as `test_m2.py` captures
  them), with M1's `compile_b.py` as the compiler and the inputs of M1's `inputs.json` as `input` events;
- compile (a)'s cells come from L1 blocks that L2 refuses: `statements.l1` is filed as a `source` (language L1),
  and each cell's spec as `compile_down` passes it to the loader is filed as a `compile` event of a job set of form
  `compile_down`, with M1's `lang1_m1.py` as the compiler (M2's text allows compiled specs stored as inputs);
- the runner cells of parts A and B are `runner_cell` events (the runner: M1's copy of X008's library, and
  `lang1b.py`);
- the world-state readings are derived (section 3.5);
- refusals of T1, W7, M and Xb are `refusal` events.

Replay of that record is then compared with M1's run of record (`m1_cells.json`) and with `pinned_from_run_2.json`
field by field, the origin by decision 14 and the boundary tag through the loader record (M1's cells record the
loader's `inside_beta`; the loader record shows it as filled).

**M3 (e), Derivation 10.** Decision 17.

### 4.2 Vary

**Vary** re-runs with one stated input changed (a world added, an anchor list changed, the checker's commit, a
bound setting, the parser's or compiler's version): it appends the changed input as a new event, recompiles,
re-runs the checks that read it, appends the new cells, and appends a `vary` event that names the input changed
(old and new event digests and content digests) and lists, for each (variant, job, run, bound setting), the old
cell and the new and whether they differ. No earlier event is touched. What vary does when a world is added is
decision S3.

## 5. The points M2 says the specification must settle

**S1. Whether the record extends `ReplayLogEntry`, `HistoryRecord`, or neither: neither.** The record is its own
event log (section 3.1); it borrows `ReplayLogEntry`'s mode field and the versions it names, and spec 02 §3.2's
canonical serialization, and subclasses neither. *Why:* `ReplayLogEntry` is one record per MCP tool call, has no
writer, acceptor or boundary field, and comes with spec 02 §3.2's requirement that replay be "`100%`
deterministic", which a timed-out cell does not meet (theory 4.5); extending it would either break that rule or
hide timeouts. `HistoryRecord` is a type of Θ input (`ThetaInterface.histories`), a fact about a carrier's history
for Part IV provenance; no code under `src/` reads `histories` at present (`evaluate_provenance` reads
`selection_episodes`), but making the constructor's own bookkeeping such an input would make it a primitive the
kernel is to take as given. If Part IV's provenance of what the constructor makes is ever asked (theory S-3), a
`HistoryRecord` can be written *from* the record, as a stated input with a writer. The same holds for
`SelectionThetaRecord`, which M2 lists among the pieces that exist: a search's or an operator's episode could be
written from the record as one for `evaluate_provenance`; whether M6 does so is M6's to say (milestones, M6), and
M2 writes none. [Marr:A]

**S2. Timeouts, and what replay compares for a timed-out cell.** What decides a timeout is recorded: the resource
caps passed to `check_account` (`KernelResourceCaps`: `per_call_timeout_ms`, `per_loop_timeout_ms`,
`clingo_solve_timeout_ms`, `overall_timeout_ms` and the exact-check bounds), as values, the checker's defaults
written in when none are passed (M1 passed none); the machine is recorded as context. A call that times out is
re-run once and both results are kept (M1 spec, decision 16), in recording and in replay alike. A cell is compared
through its effective result, the re-run's where the first run timed out, as M1 compares it: the same effective
result is a match, and the timeouts are reported beside it. Where the recorded effective result is `timeout` and
replay's is not, the difference is reported as "timeout resolved", never as a match and never written back; the
reverse is "timeout on replay". A timeout is never turned into a verdict. *Why:* spec 03 §7.3 says a timeout "MUST
NEVER be coerced" into a verdict (theory 9, item 6 (b)); comparing through the re-run keeps M1's own rule, so M3 (a)
can be asserted on M1's terms; no cell of M1's run of record timed out.

**S3. What *vary* does when a world is added to one target: it re-runs every job on the new target, keeps the old
cells with the digests they were computed on, and refuses to mix digests.** Adding a world (M3 (b): W3′) is a new
job-family input listing the world statements by event digest, W3′'s included. It adds an edit to the target, a
scope exclusion to every other job's question, and the edit to every transport's edit map, so the target's, every
question's and every transport's content digests change. Vary recompiles, files a new job set, runs every
(variant, job) on it, the new world's job included, and derives the readings over the new target's worlds (nine).
The old cells remain with the old digests and their readings over the old target's eight. Jobs are paired across
the two targets by their world statement's content digest; the `vary` event sets old cell beside new for each
job present in both, labelled as computed on different targets. A table or relation (M5's Pres, M6's tie counts)
takes cells of one target digest and, per variant, one transport digest, and refuses a set that mixes them.
*Why:* M2 offers both options; they are compatible, and each is needed: Pres takes one transport per variant
across the jobs of one target (theory 4.4), so a relation over the old and new worlds needs every job on the new
target; and an old cell is a verdict on a different question (its exclusions differ, and NonVacuous reads
exclusions). Audit 2 built W3′ on the present code: on the eight-edit target W1's and W3's cells for G, O_anch and
S1c were those of M1's run.

**S4. Whether a set of jobs is an entry of `ScopeAndNormalLedger`: no.** A set of jobs is a `job_set` event: a
target content digest and, per job, its own question with its contract `{id, e_W}` and its explicit exclusions. The
record writes no `ScopeLedgerEntry` and passes no ledger to the checker (M1 passed none; whether one is passed is
recorded per check). *Why:* the ledger keys one contract per entry; a set of jobs is several contracts. As one
entry, a set with a world dropped would be classified a narrowing, refused under the same contract id and accepted
as `NEW_INDEX_CLAIM` under a new one (`classify_ledger_transition`); in the record a job set is identified by its
content digest, so any change, a dropped world, a narrowed contract or a changed exclusion, is a new job set and
the old one stays as filed. What the ledger adds is a flag that a narrowing or a changed exclusion came after a
failure; the record keeps it as a derived status (section 3.5) rather than a refusal, since a new job set is
always a new index here. A ledger entry would also need `DeclaredIndices` (grain, boundary, continuity) that L2
does not state. The loader fills default indices for every check (`l_default`, `b0`, `Omega_default`,
`htv_<question id>`); they are written into the record as the loader's values (S7), not as indices the constructor
states, and they are inert while no ledger is passed.

**S5. That background, boundary and family are recorded before the checks that read them.** Every `reads` must
name events earlier in the log (section 3.1), so the order is checked on append. A `check` of the `one_target`
form must read its compile (which reads the job set, the account statement, whose boundary is the candidate's
tag, and the inputs; the job set reads the job family, whose world statements are the background stated for the
target in the owner's sense, theory 4.4a) and the family of variants; the record refuses one that lacks any of
these. A check of the `at_state` or `compile_down` form reads its compile and enters no relation of variants. A
check of built IR is decision 17. A family of variants is fixed when filed; a variant added after any check of the
family makes a new family, with a new id, and the old family's cells stay with it **(the specification's own**,
pending the owner's answer to S-5, theory 9, item 4: it applies by analogy the text's rule for a population, Draft
line 262). *Why:* the text fixes background before assessment (Draft line 127); the chain makes "earlier"
checkable.

**S6. A variant's identity.** Decision 15 (section 3.6).

**S7. The loader defaults a compile states.** Every value the compact loader would otherwise fill is written into
the record, with the compile as its writer: the `compile` event holds the **loader record**, the objects the loader
built (target and model organizations, question, candidate with its transport, indices) as canonical JSON, and,
by path, each value the loader filled that the spec did not state (`compile_m2.loader_record`, which loads the spec
and calls no checker). The paths are:

| Path | The loader's value |
|---|---|
| `target_org.boundaries`, `model_org.boundaries` | `["b0"]` |
| `target_org.compose_table`, `model_org.compose_table` | `[]` |
| `question.org_handle` | the target's org id |
| `question.baseline_boundary`, `question.contract_pairs.boundary` | `b0`, attached to each edit of the contract |
| `question.obligations_O` | `[]` |
| `question.inferred_respect` | inferred from the query (`production`) |
| `question.contract_provenance`, `question.cfs_semantics_mode` | `declared`, `strengthened_v1` (`formula_parser.py` lines 2748, 2737) |
| `candidate.question_handle` | the question id |
| `candidate.subnetwork_background`, `candidate.assembly_background` | computed by `partition_candidate_background`, which may move components into `active_gamma` (`builders.py`) |
| `candidate.boundary_ans_ports_e` | `[]` |
| `candidate.author_boundary_tag` | `inside_beta` (line 2852) |
| `candidate.restatement_judgment` | none |
| `candidate.candidate_id`, `candidate.cfs_semantics_mode` | `cand_default` (line 2846); the question's mode |
| `transport.transport_id` | `tr_glossary_<src>_to_<dst>` for a glossary, `tr_default` otherwise |
| `transport.direction` | `obf_to_canon` (glossary transports) |
| `transport.sigma` | each boundary to itself |
| `indices` | `default_indices`: `l_default`, `b0`, `Omega_default`, `htv_<question id>` |
| the question's automatic exclusions | rationale "pre-failure formal scope" (`builders.py` line 1070), and a stated automatic rationale is ignored |

The last row never fires: a compile never sets `auto_exclude_other_edits`, and gives every exclusion in
`scope_exclusions` with its `reason_kind` and a rationale from the stated template (decision 11). The compile
states the boundary tag (decision 13), the contract provenance and both modes; for M2's compile of Gu at job W1 the
test checks that the paths filled are exactly those listed for it in `expected_m2.json` and that loading twice
gives the same objects, and that for M1's spec of G the loader also fills `author_boundary_tag` with `inside_beta`.
Values `load_compact_organization` fills inside an organization (port sorts written as records, edit tags) are in
the loader record's objects. **The specification's own** (the default boundary tag is the owner's, theory 9, item
2): no default is chosen for a person's or a model's tag (decision 13). *Why:* M2 asks for "the loader defaults a
compile states"; audit 15, question 3 recommends requiring the tag explicitly, "since the present default records
an outside proposer as inside"; and the earlier rule, refusing a compile that relied on any default, could not be
met by any compile, M2's included (audit 1, A2; audit 2, 1.14).

**S8. Refusals that say more (audit 15, question 8).** A parse refusal is as decision 8. A checker's refusal (a
cell whose status is not `certified`) carries every conjunct's status, not only the first failed; the
envelope's counterexample as returned (the envelope carries one; a counterexample for each refuted conjunct would
need a change to the kernel, which M2 does not ask); `nc_failed_clause`; every value the loader filled, through the
loader record; and the checker's provenance and call (section 3.3). It carries no repair hint. On the question's
last part, the self-check default (the loader checks the target against itself when a spec has no candidate): a
compile always states a candidate, and the compile refuses to write a spec without one. **The specification's
own** (theory 9, item 9 lists this as answered by default, for the owner to confirm): audit 15's second option, as
far as the envelope allows. *Why:* Draft line 280 asks that a checker's "own provenance and reference are
recorded"; the current refusal hides the other failed conjuncts (audit 15); a repair hint would be the checker
writing toward the answer.

### Decision 17: built IR (M3 (e))

Derivation 10's witnesses are built IR (`tests/fable_harness/test_w1_deriv10.py`), with no L2 statement, no worlds
and no family. Built IR enters the record as an `input` of role `built_ir`: the objects as `model_dump(mode="json")`
writes them, with their class names, its writer (the text, Draft lines 835 to 847, and the agents who encoded it,
`m2_witness_builders`), filed before any check that reads it. A check of built IR reads that input and nothing
else beside its call arguments; the objects are rebuilt with `model_validate` (audit 2 found all seven witnesses'
`status` and `details_json` unchanged through this round trip). Its background is in the IR, fixed by the input
before the check; it has no family and no boundary statement, and it enters no relation (a table or relation
refuses a cell without a family of variants). Its `no_receipt` is `null`. M3 (e) replays the `check_account` calls
of W1-03c, W1-04a/b and W1-06a to d. The other kernel calls some of those witnesses rest on (W1-03c's population
query, W1-04a's `verify_f1_portfolio`) are not check events; M3 (e) reports them as not recorded. Whether `indices`
were passed is part of the call (section 3.3): these tests pass none, M1 passes them.

## 6. The parse script and its test (M2's "Done when")

`test_m2.py`, against `expected_m2.json` (filed first; the blocks and expectations added after the audit filed
before the changed script was run):

- **parses**, with the sources filed in the order `statements.l1`, `statements_b.l1`, `accounts_m2.l2`,
  `ill_formed.l2`, `ill_formed_2.l2` and references resolved: P1, W0 to W6 and B1 of `statements.l1`; P2, Gb, Ob
  and Cb of `statements_b.l1`; every block of `accounts_m2.l2`; and J8 of `ill_formed_2.l2`;
- **refuses** T1 (lines 107 and 108 unknown, `locus` and `per-organism` missing), W7 (`survive dd` missing), M (no
  claim) and Xb (lines 33 and 34 not read, line 35 an undefined quantity) at the lines and in the numbers M1
  records (`expected_m1.json`, `a.refusals`); G (lines 127 to 129) and O (line 137) of `statements.l1` as menu
  forms; the five ill-formed blocks of the first filing: I1, an update with no transport; I2, anchors naming the
  checker's components `Gen` and `Kt`; I3, an update reading `fitness(g)`; I4, anchors that say nothing of the
  start share and the survivals the update reads; I5, a problem whose family names no world; and the blocks of
  `ill_formed_2.l2`: a literal zero divisor (J1), decimal and hexadecimal numbers (J2, J3), a repeated survival
  (J4), values out of range (J5, J6), a missing `end` (J7, with J8 after it parsed), unresolved references (J9,
  J10), a family id and a block id filed again with other content (J11, W0), a repeated quantity and an unread
  transport (J12), and a two-quantity claim over defined quantities (J13);
- shows that refused lines fill nothing, that no reason lists the language's forms, and the identity rules;
- **compiles** the `update:` and `transport:` lines of Gu (G of M1 (b)) and the eight O variants, in all three runs
  of M1 (b) and both bound settings, to the candidate `compile_b.Build` builds (54), the target's update to M1 (b)'s
  target (6), and the **whole spec** of every one-target cell (378) and every at-state call (432) to the one M1 (b)
  passes to the loader, the differences allowed being the candidate's id and the boundary tag; a divisor that is
  zero once evaluated is a compile refusal; Gu's update compiles to the target's relation and no O variant's does;
- **records what the loader fills** for a compiled spec (decision S7).

A compile from these lines was M2's "Not shown"; it is now shown for this target, by comparison with M1 (b)'s
hand-written encoding, and no checker was called. [Marr:I]

## 7. Choices this specification is written under that are the owner's

| Theory 9 item | The choice here | Where |
|---|---|---|
| 2: who admits, boundary | a person admits (by the stated `as`); no observation route; β is the constructor, its processes inside; persons and models state their tag; no default | decisions 12, 13, S7 |
| 4: S-5, when the family is fixed | when filed, before any check that reads it; a later variant makes a new family | S5 |
| 5: transport-only variants | separate account blocks with separate identities; membership in \(\mathcal V\) left to M5's two reports | decisions 7, 15 |
| 6 (b): timed-out cells | re-run once, compared through the re-run as M1 does; "timeout resolved" a difference | S2 |
| 8: reading (A) or (B) | the record keeps what (B) and the owner's two conditions need; steering is M6's | section 3.8 |
| 9: refusals that say more | audit 15's second option as far as the envelope allows; no repair hint; no self-check | decision 8, S8 |

## 8. What this specification does not settle, and what cuts against it

- **The update and the claims are not checked against each other.** An account can state an update that its
  claims do not follow; the checker checks the one and the runner the other. On this case Gu's update equals, in
  value, `p(R)` times its quantity `copies(R)`, and each O variant's `p(R)` times `carriers(R)`; L2 cannot write the
  update that way (a quantity's name may not appear in an expression), and nothing checks the equality.
- **The compile covers one target of two-allele worlds.** Worlds that differ in components (W6, B1) are refused by
  the compile, as by M1 (theory S-1). A survival above 1 is a legal world value (decision 2a), but the compile's
  bounds put every survival at most 1, so such a world compiled would have no state the target admits; none on
  file is compiled.
- **Who wrote it.** The L2 forms of G and the O variants, the target's update, the port naming and the ill-formed
  blocks were written by an agent that holds the gene-level answer, as every input on file was (theory 3). The
  fixture shows machinery only (milestones, "The first case").
- **The comparison is textual.** The compile reproduces M1 (b)'s relations character for character because its
  term-writing rule (section 2.5) was written to; an update equal in value but written in another order would
  compile to a different text and a different content digest, and `no_receipt` (decision 14) is textual too.
  Equivalence of relations is not decided here.
- **"Adds detail currently missing"** (section 3.8) is not computed as a mark.

## 9. Audit: findings and answers

Audit 1 read the specification against the proposal, the specs and the code; audit 2 read it as M3's builder,
with sketches. Each row gives the finding's number in its own file and the answer: the section changed, or why the
specification stands. Rows that report one thing point to one answer.

### 9.1 Audit 1

| Finding | Answer |
|---|---|
| A1, the timeout scale sets no timeout | Changed: the caps passed (or the checker's default caps, as values) are recorded and gated on in replay; `FABLE_SLA_SCALE` and the machine are context (3.3, 4.1, S2). |
| A2, the compile relies on loader defaults; S4 and S7 contradict | Changed: every value the loader fills is written into the compile event's loader record by path, with the compile as writer; the full list is in S7; indices are the loader's values, inert while no ledger is passed (S4, S7); `test_loader_filled`. |
| A3, the question is not specified or built | Changed: decision 11 specifies it, `compile_m2.question` and `compile_spec` build it, and the whole spec of all 378 cells and 432 at-state calls is compared with M1 (b)'s (2.9, 6). |
| A4, references are not resolved; identity and ids | Changed: section 2.8 (decisions 9 and 10); fixtures J9, J10, J11, W0. The fixture's accounts claim over F1, which resolves to P1 of `statements.l1`, filed earlier. Family of variants and rivals: decision 16. |
| A5, no place for the world-state readings | Changed: at-state calls are checks of an `at_state` job set; the readings are derived (3.3, 3.5, 4.1). |
| A6, `no_receipt` defined three ways | Changed: one derived rule per kind of cell (decision 14), with how M1's cells are compared. |
| A7, three sources for the boundary tag; machine writers | Changed: decision 13. |
| A8, admission and conjecture keyed differently; which worlds a cell reads | Changed: both attach to the world's content digest; conjecture if any filing was by a search or a model; a cell lists its contract's worlds and, apart, the target's others (decisions 12, 12a; 3.4). |
| A9, the chain alone does not detect an edit | Changed: decision 13b (a head kept outside the log, committed). |
| A10, Derivation 10 cannot be recorded | Changed: decision 17. |
| A11, "restatement" has no event or status | Changed: renamed "duplicate filing", a derived status (3.5, decision 15). |
| A12, no parser version | Changed: statement events carry the parser's name and version (`PARSER_VERSION`); replay reports another version as a vary (3.2, 4.1). |
| B1, section 8's "as written" | Changed: section 8 says equal in value, and that L2 cannot write it so. |
| B2, decimals accepted in world lines | Changed in the script: exact numbers only (2.1); fixture J2. |
| B3, refused lines keep their slots | Changed in the script: refused update and transport lines leave their slots empty (2.7); the test checks I1 and I4. |
| B4, reasons list the forms | Changed in the script: reasons rewritten (decision 8); `test_reasons_list_no_forms`. |
| B5, decision 3 and the two-quantity claim | Changed: decision 3 says menu claims are refused whatever is defined; fixture J13. |
| B6, `HistoryRecord` "read by the kernel" | Changed: S1 says it is a Θ input type that no code reads at present; the conclusion stands. |
| B7, S4's ledger argument | Changed: S4 states what the ledger does under a new id, drops the vacuous duplicate-id rule, and keeps the post-failure concern as a derived status. |
| B8, S8 and one counterexample; the self-check default | Changed: S8 says the envelope carries one counterexample, and answers the self-check default. |
| B9, every world on file is a conjecture | Changed: decision 12a and the introduction say so (the owner: "that's fine"). |
| B10, the nearer reading of "adds detail" | Changed: section 3.8 names theory 4.4a's reason (2) and what the record keeps for M6b to derive it. |
| B11, acceptance at filing and derived acceptance | Changed: the `acceptor` field holds an acceptor who accepts in the same act; acceptance is derived from it and from acceptance events (3.1, 3.5). |
| C1 | Changed: decision 6 says "component by component". |
| C2 | Changed: 2.6 says a term names a part of the world's mechanism; `update` is the update component. |
| C3 | Changed: 2.5 says the update is an expression in the language's primitives, and that the parameter names are the compile's. |
| C4 | Changed in the script and the table: `transport_not_read` for an unreadable transport line, `anchor_term` for terms only. |
| C5 | Changed: 3.8 reworded. |
| C6 | Changed: versions are stored in M1's mapping form; the string form is derived, with its key order (3.3). |
| C7 | Changed: the test renames S1a and puts a comment line before the source, which moves every block down; decision 15 says what the test shows. |

### 9.2 Audit 2

| Finding | Answer |
|---|---|
| 1.1, no record of M1 to replay | Changed: M3 (a) is read as a re-run of M1 with the record on, then replay of that record, compared with M1's run of record and pinned values (4.1). |
| 1.2, compile (a)'s cells read L1 blocks L2 refuses | Changed: a `source` event (language L1) and `compile` events from M1's `compile_down`, job-set form `compile_down` (3.2, 4.1). |
| 1.3, runner cells have no kind | Changed: `runner_cell` (3.2, 3.3). |
| 1.4, the at-state calls and readings | As audit 1, A5; M2's compile now writes the at-state form, compared with M1's 432 calls (2.9). |
| 1.5, origin and boundary of replayed cells | As audit 1, A6 and A7 (decisions 13, 14), and the re-run files M1's own target input; S8's sentence on `defaulted` is replaced by the loader record. |
| 1.6, two answers on timeouts | Changed: S2 compares through the re-run, as M1 does; replay re-runs a timed-out call once. |
| 1.7, gated on a variable the checker never reads | As audit 1, A1. |
| 1.8, two forms of the versions | As audit 1, C6. |
| 1.9, how much one compile covers; where questions come from | Changed: one `compile` event per cell's spec; the question is decision 11, its query and provenance inputs (3.2). |
| 1.10, what vary names as changed; pairing jobs; readings | Changed: the job family input lists world statements by event digest; jobs paired by world content digest; readings derived per target (S3). |
| 1.11, W3′ is buildable (not a gap) | Noted in S3. No change needed. |
| 1.12, the boundary of events that file no account; three sources | As audit 1, A7 (decision 13). |
| 1.13, Derivation 10 | As audit 1, A10 (decision 17), with the other kernel calls and `indices` named. |
| 1.14, S7's list is incomplete | As audit 1, A2 (S7's table). |
| 1.15, statuses in a payload; two criteria for `no_receipt` | Changed: a cell stores only what the checker returned and its call; `no_receipt`, worlds' status and readings are derived (3.3, 3.5, decision 14). |
| 1.16, two sources for the family of variants | Changed: decision 16. |
| 1.17, which `as` back-filed writers get | As audit 1, B9 (decision 12a). |
| 1.18, a zero divisor crashes the compile | Changed: a literal zero is a parse refusal; an evaluated zero a compile refusal (2.4, 2.5); J1 and `test_compile_refusals`. |
| 1.19, transport content digest; `reads` mixes digests | Changed: 3.6 defines each content digest; `reads` holds event digests only (3.1). |
| 1.20, a missing `end` swallows the next block | Changed in the script (2.1); fixtures J7 and J8. |
| 1.21, decimals and exponents | As audit 1, B2; fixtures J2, J3. |
| 1.22, repeated world lines, impossible values | Changed: decision 2a; fixtures J4, J5, J6. |
| 1.23, reasons list the forms | As audit 1, B4. |
| 2.1, S4's duplicate-id rule is vacuous | As audit 1, B7: dropped. |
| 2.2, identity does not leave ids out | As audit 1, A4: decision 10. |
| 2.3, a claim over a family that exists nowhere | As audit 1, A4: fixture J9. |
| 2.4, decisions 3 and 4 disagree | As audit 1, B5. |
| 2.5, codes do not match the table | Changed: `second_line` for every repeated line, `transport_not_read`, and the table (2.7); fixture J12. |
| 2.6, a refused block keeps partial content | As audit 1, B3; 2.7 says a refused block's content is read by nothing. |
| 2.7, Python's integer spellings | Changed: J3 (2.1). |
| 2.8, admission can check only a stated field | Changed: decision 12 says so. |
| 2.9, completeness leaves out runs and bounds | Changed: 3.5. |
| 3.1, a compiled spec is a `compile` event | Changed: 3.2. |
| 3.2, two meanings of "restatement" | As audit 1, A11. |
| 3.3, `operator` undefined | Changed: 3.1. |
| 3.4, M3's "Exists" cites `ReplayLogEntry` at the ledger's lines (in `02_milestones.md`) | Stands here: the proposal's files are not revised in this round; listed for the next revision in the build report. |

### 9.3 Correction of 2026-12-18: a primitive in the divisor of a divisor

*What the code did.* Section 2.5 says the compile divides by integer subexpressions only and refuses other
updates with `update_not_compiled`. `fixtures/m2/compile_m2.py` refused a primitive with a negative power, and
`_factors` passed the right operand of a division with its power negated; so a primitive under two divisions came
back with power +1 and was taken as a factor. `sum(freq(g)*survive(g)/(1/share(g,R))) / sum(freq(g)*survive(g))`
compiled to the relation of `sum(freq(g)*survive(g)*share(g,R)) / sum(freq(g)*survive(g))`, though the runner
holds the written expression undefined where a share is 0. A single division by a primitive was refused, as the
section says.

*The specification was right; the code now holds to it.* `_factors` refuses a division whose right operand holds
a call, at any depth, before the power is negated. Divisions whose right operand is integers only are unchanged,
so every update on file compiles as before.

*Where the lead came from.* An outside model reported it; the orchestrating session checked it through the
repository's own code (on a copying world with two alleles, survival weights 1, start 1/2, a base and an edit
differing in one passing share, 1/2 against 3/4, the job was `certified` under `strengthened_v1` and
`strengthened_v2_assigned` in both bound settings), and the agent of this correction confirmed before the
change that the nested form compiled to the plain product's relation.

*What the tests now hold* (`test_m2.py`, section "a divisor with a primitive"): the nested case, built as a base
world, an edit world and an account, is refused by `compile_spec` with `update_not_compiled` in both runs and both
bound settings; a primitive in a divisor is refused under one to four nested divisions, including the even
numbers of divisions under which the power comes back to +1; division by `2` and by `(1+1)` compiles to the
relation of multiplying by 1/2, and by `(1/2)` to that of multiplying by 2; O's update compiles as filed. Before the change, eight of these failed: the
four cells of the nested case and the four divisors whose primitive came back with power +1 (the others were
already refused).

*What on file depends on the file's bytes.* Its sha256 is named in the 406 compile events of M8's run of record
(`fixtures/m8/report/m8_record.jsonl.xz`), with `lang_m2.py` and `m8_driver.py` as data files. A replay of a
copy of that record reports all 881 rows `other version` before the change and after it: `m8_driver.py` changed
after the run (record schema 1, 15 specification, 7.4), and now `compile_m2.py` is named beside it on the 406
compiles. In the tree in which the record was made (`b56e003`), the replay is `same` throughout (1287 rows,
the 406 derived `no_receipt` rows included); with the changed file it reports the 406 compiles `other version`
and the 475 statement and runner rows `same`, and with the file check set aside all 1287 rows are `same` again:
every filed compile gives its filed spec. No other log on file names the file. The drivers of M3, M6, M6b and M8 import
it and write it into logs written again; their `expected_*.json`, filed reports and figures do not change. M8 has
no `code_changes.json` and no equivalent place; this entry is where the change is written (7.4 of the 15
specification states the same for `m8_driver.py`).

*Statements on file.* No `update:` line in the statement files (`*.l1` to `*.l6`, and the replies, sheet and
checker case of M8) has a divisor that holds a primitive: 19 update lines in six files, every division inside a
sum by an integer.
