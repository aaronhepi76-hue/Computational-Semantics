---
title: "Construction side 02: what the harness code and its specifications build, search for or return to a proposer"
created: 2026-12-15
status: draft
method: "LLM-assisted. One reader read Parts VII and X of the canonical text, spec 00 in full, spec 02 section 3 in full and sections 2.6 and 2.7 selectively, spec 03 by its table of contents and sections 1.2, 5.2, 5.3, 8.5 and 8.6, the earlier code report (audit 09, 02_code.md), section 9 of the hardening review, and the harness code by its public functions, docstrings and the bodies named below; ran 18 single tests (all passed) and three scratch scripts. The kernel bodies beyond the parts named, the full test suite and the literature cited by the specs were not checked. The repository owner has not reviewed this report."
sources:
  - semantics/claude_fable_semantics.md
  - semantics/spec/00_build_proposal_overview.md
  - semantics/spec/02_cfs_ir_and_driver_protocol_spec.md
  - semantics/spec/03_verification_kernel_and_witness_spec.md
  - semantics/audit/09_revision_stocktake/02_code.md
  - semantics/audit/13_harness_audit_package/04_hardening_review.md
  - semantics/spec/04_decision_brief.md
  - src/fable_harness/ir/
  - src/fable_harness/kernel/
  - tests/fable_harness/
  - tests/fable_harness/normative_coverage.json
layer: semantics (audit of the construction side; see ADR-0005)
---

# Construction side 02: what the harness code and its specifications build, search for or return to a proposer

The short answer: nothing in the code proposes a question, an organization, a component, a relation, a
transport or a candidate account, and nothing changes a candidate in response to a refusal. The code builds a
checker. Several of its functions search (for a minimal counterexample, a witness pair, an unsatisfiable core,
derived roles), and its input builders fill gaps in a caller's input by fixed rules, but none of this is
construction in the canonical text's sense. The twelve-tool driver through which a language model would
propose is specified and exists only as schemas: there is no server, session, handle store, replay log or
loop. A refusal carries enough to repair locally at the named component, port or missing declaration, and
not more.

## 1. What was read and what was not

Read: the canonical text, Part VII (lines 441 to 471) and Part X (lines 547 to 586), plus lines 31 to 35,
280, 512 to 518 and 727 to 805 where the text speaks of construction, checkers and question-finding.
Spec 00 in full; spec 02 section 3 (lines 642 to 960) in full and sections 2.6 and 2.7 (lines 314 to 640)
selectively; spec 03 sections 1.2, 5.2, 5.3, 8.5 and 8.6. The earlier code report
`semantics/audit/09_revision_stocktake/02_code.md` (it speaks of the first text and of the code of
2026-12-10; I used its claims as leads and re-checked those I repeat). Section 9 of
`semantics/audit/13_harness_audit_package/04_hardening_review.md`. One passage of the decisions ledger
(`semantics/spec/04_decision_brief.md`, lines 1290 to 1312), found while searching for "proposer".

Code: `ir/__init__.py`, `kernel/__init__.py`, `ir/criticism.py` and `ir/mcp_schemas.py` in full; in
`ir/builders.py` the functions `partition_candidate_background`, `make_question`, `make_transport`,
`make_candidate_account` and `build_glossary_bijection_transport`; `load_compact_spec` in
`ir/formula_parser.py`; the head and the result assembly of `check_account`; signatures and docstrings of
every public kernel function; `ir/verdicts.py` (counterexample types and `VerdictEnvelope`). Tests: test
names by grep, the manifest `tests/fable_harness/normative_coverage.json`, and the bodies of W1-03a/b,
W1-03c, W2-04 and W5-01, and of the random case generators.

Run, from the repository root with `PYTHONPATH=src .venv/bin/python`:

- 18 single tests (the twelve-tool schema test, the canonical-JSON test, W2-04, the minimal-subset test,
  the identifiability and dual-metamorphic test, the provenance test, W1-03c, all six W5 tests, R9, the
  unsat-core test, and the kernel-against-reference test). Output line: `18 passed in 24.12s`. [Marr:I]
- Scratch scripts `probe1.py`, `probe2.py`, `probe3.py` under
  `/tmp/claude-0/s/926410731695/scratchpad/construction/` (outputs quoted in findings 2, 3, 4 and 6).

Not read: the kernel bodies beyond the parts named (most of `roles.py`, `f1_portfolio.py`,
`f2_a_nc_nv.py`, `finite_eval.py`, `z3_compiler.py`); most test bodies; spec 01; the research documents
the specs cite. I did not run the full suite and did not check the literature figures the specs quote.

## 2. Findings

**F1. No code proposes or revises a candidate, a question or any part of one.** [Marr:C] I looked in every
module of `src/fable_harness/` (two packages, `ir` and `kernel`; there is no third), in `scripts/`, and in the
tests. A grep for function names containing propose, suggest, repair, generate, search, mutate, enumerate or
synthesize in `src/` returns nothing. No function takes a verdict as input and returns a changed candidate;
no function returns a new question, contract, component, relation or transport chosen by the code. The
`propose_account` tool exists only as an input schema (`ir/mcp_schemas.py`, `ProposeAccountInput`), and
what it would register is written by the caller. Status of candidate proposal, question proposal and
repair after refusal: absent.

**F2. The only candidate the code makes on its own is the target itself.** [Marr:C] When the compact
input omits the `candidate` key, `load_compact_spec` takes the target organization as the model and
builds a transport that maps every shared identifier to itself (`ir/formula_parser.py` lines 2757 to
2761; `make_transport`, `ir/builders.py` lines 1388 to 1470). The error text calls this a "self-check".
`probe2.py` on a three-component switch-and-lamp target in `strengthened_v1` printed
`SELF-CHECK candidate model_org is target: True`, the identity maps, `active_gamma: ['K_sw', 'Relay',
'Bulb']`, and `verdict: certified`. [Marr:I] This is a fixed rule, not a search, and the candidate it
yields is the question's own organization.

**F3. The builders complete a caller's input by fixed rules, and mostly without saying so.** [Marr:A]
`make_question` fills the contract with every edit of the target when none is given (`ir/builders.py`
lines 1114 to 1120) and copies the respect from the query's kind (line 1156). `make_candidate_account`
chooses Γ when it is not given (lines 1776 to 1793), partitions the remaining components into the two
backgrounds by `partition_candidate_background` (lines 330 to 398), and can promote components whose
replacement a contrast edit names (lines 1801 to 1830). `load_compact_spec` defaults the indices
(`default_indices`), the author tag to `"inside_beta"` and the contract provenance to `"declared"`
(`ir/formula_parser.py` lines 2748, 2852, 2859 to 2862). Only one of these is reported back:
when the caller gives `active_gamma` and the builder changes it, `builder_notices` says so (lines 2891 to
2899). `probe2.py` printed `NOTICE: ("active_gamma supplied as ['Bulb'] was checked as ['Bulb', 'K_sw'];
subnetwork_background []; assembly_background ['Relay']",)`; `probe3.py`, with Γ, contract and indices
omitted, printed the filled contract `[('id', 'b0'), ('toggle', 'b0')]`, indices `l_default`,
`Omega_default`, author `inside_beta`, and `notices: ()`. [Marr:I] These rules change what is checked: the earlier report (CD-15) found that the background placement
decides verdicts, and the builder chooses that placement when the caller does not. They normalise input;
they construct nothing the caller did not already hold. Test: `test_r9_used_sets_reported` (passed).

**F4. What the kernel returns beyond a verdict on its input, and by what method.** [Marr:A] Each item
below was read from the function's signature and docstring and, where named, from a passing test.

| Function (file) | Produces | From | Method | Test |
|---|---|---|---|---|
| `derive_roles` (`kernel/roles.py` 3062) | inputs, downstream pairs, outputs, observations | organization and contract | solver queries comparing projections under single-port and composite edits | W5-06 (`test_w5_06_shadow_qfnra_sla_roles_and_respect`) |
| `infer_respect` (`roles.py` 3712) | the question's respect, or "misposed" | query and edit tags | fixed rule on tags | W5-06 |
| `verify_f1_portfolio`, `extract_minimal_failing_subset` (`f1_portfolio.py` 2289, 1062) | a cardinality-minimal failing subset U with a state pair | candidate and target | staged solver portfolio, subset search | `test_t1_1c_extract_minimal_failing_subset_passing_raw_subset_and_callers` |
| `check_identifiability` (`f2_a_nc_nv.py` 6585) | identified / ambiguous, and a witness pair of states with equal readings and different features | organization, observed ports, feature | solver query | `test_post_m5_one_shot_make_organization_dual_metamorphic_and_identifiability` |
| `compute_qrange` (`f2_a_nc_nv.py` 2845) | which of the supplied queries the candidate answers | candidate and a caller-supplied set of queries | runs (A) per query | W2-04; the five partition queries are written by the test builder `build_b3_partition_queries` (`tests/fable_harness/m2_witness_builders.py` 766) |
| `extract_minimal_unsat_core` (`algebra_checks.py` 786) | a minimal conflicting subset of named axiom components | organization, edit, boundary | solver unsat core | `test_m5_q3_native_qconsistent_and_minimal_unsat_core` |
| `resolve_axiom_bridge_comps` (`algebra_checks.py` 692) | components joining two axioms by a simple path | organization | graph search | in `test_four_structural_changes.py` (not run) |
| `diagnose_background_placement` (`algebra_checks.py` 612) | warnings that a background component may cause a mirror refutation | candidate | fixed rule | in `test_four_structural_changes.py` (not run) |
| `validate_and_echo_organization` (`algebra_checks.py` 495) | up to five sample solutions of the unedited target | organization | solver models | four test files (not run) |
| `compute_effective_component_ports` (`f2_a_nc_nv.py` 5594) | the ports a component actually constrains, and whether it is a tautology | component and pairs | solver queries | `test_harness_gap_repairs.py` (not run) |
| `check_dual_metamorphic` (`f2_a_nc_nv.py` 6845) | a verdict comparing two formalisations | two organizations and a caller's glossary | builds the glossary transport, runs (F1) | test named in row 4 |

Every one of these is a check that happens to search: it finds a counterexample, a witness, a core, a role
or a range inside what the caller supplied. Role derivation is the clearest case of the code computing
what the text says is computed and not labelled:

Canonical text line 445: "Direction is derived from the admitted edits; the nouns "pole" and "shadow" fix nothing."

None of these outputs is a construction in the text's sense. Build requires an actual subhistory owned by
the system that prepares a represented organization and contains a nontrivial binding construction (line
553); a kernel run is a process whose output is a verdict on given content.

**F5. The kernel cannot check construction claims either.** [Marr:C] Spec 03 section 5.2 specifies a
search for kind correspondences (`find_kind_correspondence`) and section 5.3 specifies recoding equivalence,
the repertoire before an episode, (New) and a relay-against-reconstruction test (`check_relay_vs_reconstruction`).
A grep for these names, for `strip_labels`, and for any Clingo call in `src/` finds only a timeout field
(`f1_portfolio.py` line 66). Part X's construction witness is a record of booleans (`ConstructionWitness`,
spec 02 line 374); `evaluate_provenance` (`ir/primitives.py` line 466) reads those booleans, is tested once
(`test_part_iv_provenance_order_and_reason_use_record`, passed) and is called by no kernel function. No code
tests substantive question construction (lines 565 to 572); a grep for "inert" and "substantive" in `src/`
finds nothing. The status `conditional_certified`, which spec 02 assigns to `record_construction_witness`,
appears only in type declarations (`f1_portfolio.py` 2313, `f2_a_nc_nv.py` 212) and is never issued.

**F6. What a proposer gets back.** [Marr:I] `probe1.py` ran the hardening review's switch-and-lamp input
through `load_compact_spec` and `check_account` in four variants:

- With assignments and the judgment stated: `certified`; details carry the status of each conjunct, Γ, the
  two backgrounds, and `nc_rule` with `pairs_examined {"toggle,b0": "witness"}`, `read_ports ["lamp"]` and
  `excluded_components ["Bulb"]`.
- Judgment omitted: `unsettled`, `unsettled_reasons ['restatement_judgment_not_stated: ...']`, conjunct
  `NonCircular: unsettled`, `nc_rule.requirement: "restatement_judgment"`.
- Assignments omitted: `refuted`, counterexample `NC-1`, reason `Read port(s) ['lamp'] have no assigner in
  the assembled candidate.`, `nc_rule.unassigned_read_ports ["lamp"]`.
- A model whose bulb inverts the relay (`lamp == (not mid)`): `refuted`, an `F1Counterexample` naming
  `subset_U ['Bulb']`, pair `(id, b0)`, direction `forward`, and a target state with its image
  (`lamp=False, mid=False`); conjunct status shows F1, F2 and A all false.

In every variant `given` held one generic entry (`candidate_id=c, question_id=q_lamp`). So a refusal names the
failed clause, the component or port, the edit pair and a concrete state; an unsettled verdict names the
missing declaration. That is enough for a proposer to make a local repair at the named place. What is
missing: [Marr:C]

- Only the first refuted conjunct's counterexample is returned (`check_account`, `f2_a_nc_nv.py` lines
  6450 to 6454); for the bulb case F2 and A were also false but carried no witness.
- Nothing says which change would repair the candidate, nor whether the fault lies in the model, the
  transport or the encoding of the target.
- The declared inputs are not itemized in `given`, and builder defaults (F3) are not marked as defaults.
- No field records the checker's own provenance (version, mode default, rule set), which the text asks for:

Canonical text line 280: "Where an evaluator or checker participates, its own provenance and reference are recorded."

- The verdict depends on the mode. The hardening review (section 9 table) reports that in the default
  `strengthened_v1` known tricks (C10, V1, V2, V5, V6) are certified, and that `strengthened_v2` refuses four
  genuine accounts the text does not name. A refusal can therefore be the checker's artifact, and the text
  says when it counts:

Canonical text line 518: "A failure of a checking method is a criticism of the candidate only when the method is faithful to the requirement being checked"

**F7. The driver protocol is specified, and only its schemas are built.** [Marr:C] Built:
`ir/mcp_schemas.py` holds the twelve input and output classes, `MCP_TOOLS`, `MCP_PHASE_SCHEDULE` (seven
phases) and `ReplayLogEntry`; `ir/schema_adapters.py` holds `compute_ir_handle` (line 49) and the schema
transform. Shown to work: `test_all_12_mcp_tools_schema_and_phase_schedule` and
`test_canonical_json_sha256_and_roundtrip_idempotency` (both passed; the second builds one `ReplayLogEntry`
by hand and round-trips it). Absent (grep of `src/` and `scripts/` for `MCP_TOOLS`, `ReplayLogEntry`,
`session_replay`, `FastMCP`, `jsonrpc`, `stdio`): any server, any dispatcher from tool name to function, any
handle registry or store, any writer of the replay log, any session, any loop. Kernel functions exist behind
three tools (`validate_and_echo_organization` for `define_organization`, `derive_roles`, `check_account`);
the other nine have no handler. The metamorphic relabelling gate of `check_account` is a schema field only
(`run_metamorphic_relabelling_trials`); no code relabels. Spec 00 line 30 still says no `src/` code exists;
that sentence is out of date.

Which tools are the proposer's: the ones whose inputs carry content the caller writes, namely
`define_organization`, `pose_question`, `propose_account`, `compose_transports` (a second transport and
model), `record_construction_witness` and `submit_criticism`; `register_theta_inputs`,
`register_normative_relation` and `declare_indices` take declared inputs; `derive_roles`, `check_account`
and `check_support` only check. What the spec says the proposer does between tools is two things: in
Phase 1 it "freely analyzes target phenomena, edit contrasts, component footprints, and boundary
conditions in natural text/math" (spec 02 line 651), and after a failure it receives a typed first-error
diagnostic (spec 02 lines 925 to 941). The spec says nothing about how a candidate is produced, how many
attempts are allowed, when to stop, how to choose among candidates, or how earlier refusals are kept.

**F8. Criticism and history are recorded and not read back to guide anything.** [Marr:C]
`ir/criticism.py` holds schemas only; its one method, `ReasonUseRecord.is_valid_reason_use` (lines 35 to
42), is the conjunction of four caller booleans. No code outside the schemas reads `CriticismIR` or
`ReasonUseRecord` (grep). Bearing (K1) is exercised only by writing the account of the defect and calling
`check_account` on it (W1-03c, passed). The contract history is `ScopeAndNormalLedger`
(`ir/primitives.py` line 400, append-only). `eval_nonvacuous` reads it (`f2_a_nc_nv.py` lines 5296 and
5367) to refuse a contract narrowed after a failure under the same contract id. That is the only code that
reads a history, and it reads it to forbid one response to failure, not to guide a next proposal.
`author_boundary_tag` and `contract_provenance` are copied by the kernel (`f2_a_nc_nv.py` lines 2947, 2966,
6011) and never tested.

**F9. Part VII's constructions exist as hand-written test inputs that the kernel checks.** [Marr:I] W5-01
to W5-06 are present in the manifest and pass (SLA lines: W5-01 11.08 ms, W5-02 17.54 ms, W5-03 16.66 ms,
W5-04 22.87 ms, W5-05 1.81 ms, W5-06 8.65 ms). Each organization is built by hand in
`tests/fable_harness/witness_builders.py`. W5-01 decides identification by Z3 queries written in the test
itself (`test_w5_part7.py` lines 198 to 252), not through `check_identifiability`. W5-04 covers order 3
only. These tests show that the kernel can check a construction someone wrote and, for W5-06, that it
derives the direction the text derives. They show nothing about producing one. The two witness rows of
spec 03 that would enumerate candidates or questions, W6-AttA ("Bounded Candidate Enumerator", twelve
small candidates) and W6-AttE ("Question-Finding"), are `pending` in the manifest, which still counts 36
present and 27 pending; the manifest was last changed on 2026-12-08 (git log).

**F10. Generation exists only in tests, and only to test the checker.** [Marr:A]
`tests/fable_harness/nc_rule_reference.py` (`random_rule_case`, lines 65 to 88) draws random organizations,
edits, assignments, contracts and a query from a seed; `nc_factor_models.py` (`random_case`, line 450) draws
random relation rows; `test_ir_and_algebra.py` (lines 1208 and 1308) has property-based strategies. Their
products are fed to the kernel and to a brute-force reference, and the two are compared
(`test_t7_kernel_agrees_with_the_reference_on_random_organizations`, passed). W1-03a asks Z3 for an
uninterpreted predictor `g(occ_0, occ_1)` that fits the constant-velocity history and gets `sat`; W1-03b
shows that no such predictor fits the occluded runs (`unsat`) (`test_w1_deriv10.py` lines 247 to 278). That
is solver synthesis inside a class of predictors the test author wrote; its model is not used as a
candidate. Neither kind of generation is aimed at a question, and neither is in `src/`.

## 3. Inventory

| Item | Status | Evidence | What it limits |
|---|---|---|---|
| Proposal of a candidate account | absent | F1: grep of `src/`, `scripts/`, tests | Every candidate comes from outside the code |
| Proposal of a question or contract | absent | F1; W6-AttE pending (F9) | Question-finding is not supported, not even as a check |
| Repair of a candidate after refusal | absent | F1 | A refusal starts no change |
| Self-check default candidate (target as its own model) | built; shown to work | F2, `probe2.py` | Only a fixed rule, and the candidate is the target |
| Input completion by builders (contract, Γ, backgrounds, transport, indices, author tag) | built; partly shown to work | F3, `test_r9_used_sets_reported`, `probe2.py`, `probe3.py` | Changes what is checked; reported only for a supplied Γ |
| Role derivation | stated (line 445); specified; built; shown to work | F4, W5-06 | Derives roles from the caller's edits only |
| Respect inference | specified; built; shown to work | F4, W5-06 | Fixed rule on edit tags |
| Minimal (F1) counterexample by search | specified; built; shown to work | F4, `test_t1_1c_...` | One subset and state pair; first conjunct only (F6) |
| Identification witness pair | stated (line 449); built; shown to work | F4, `probe2.py` (two balances: x ambiguous) | A counterexample to identification, not a calibration proposal |
| Range of answered queries (QRange) | specified; built; shown to work | F4, W2-04 | Over queries the caller supplies |
| Minimal unsatisfiable core | built; shown to work | F4, `test_m5_q3_...` | Over axiom components the caller names |
| Bridge-component search, background diagnosis, effective ports | built | F4 (tests not run by me) | Diagnostics on given content |
| Kind-correspondence search under (K) | specified | F5, spec 03 §5.2 | No code can say two components are of one kind |
| Recoding equivalence, repertoire, (New), relay test | specified | F5, spec 03 §5.3 | No code can assess a construction claim |
| Provenance evaluation | built; shown to work (one test) | F5, `evaluate_provenance` | Reads caller booleans; called by no kernel function |
| Substantive question construction check | stated (lines 565 to 572) | F5: absent from code | Padding cannot be told from question-finding by code |
| Returned refusal detail | built; shown to work | F6, `probe1.py` | Local repair only; one counterexample; no checker provenance |
| Driver schemas and phase schedule | specified; built; shown to work | F7, schema tests | Shapes of messages only |
| Driver server, dispatcher, session, handle store, replay log, loop | specified | F7: absent from `src/` and `scripts/` | No language model can drive the harness through it today |
| Metamorphic relabelling gate | specified | F7: schema field only | Label sensitivity of a proposer is untested |
| Criticism record and reason use | specified; built (schemas, boolean method) | F8 | Recorded, never read |
| Contract ledger read back | built; shown to work (per the earlier report; not re-run) | F8 | Read only to forbid post-failure narrowing |
| Bounded candidate enumerator (W6-AttA) | specified; planned | F9, manifest pending | The one planned enumeration is not built |
| Random generation of organizations and candidates | built (tests only); shown to work | F10, `test_t7_...` | Random, not aimed; tests the checker |
| Solver synthesis of a predictor | built (test only); shown to work | F10, W1-03a/b | Within a hand-written class; not fed back |

## 4. What this report does not show

- Whether the kernel's checks are right. I re-ran tests and probes; I did not audit the kernel bodies.
- Whether a language model, given the spec's tools, would propose well or badly. No code connects one, and
  I made no call to any model service.
- The research documents and literature that the specs cite. Where I report a figure from a spec (section
  5), it is the spec's report; I did not check it against the source.
- Whether the owner has approved the ledger passage cited in section 5; I read only lines 1290 to 1312 of
  the ledger and the batch-4 table row that refers to it (line 1246).
- Tests named in F4 as "not run" are the earlier report's or the file's evidence, not mine.

## 5. Bearing on a specification of the conjecture side

**Reusable as it is.** The typed IR is a closed, schema-checked language in which a candidate, a question
and a transport can be written: seven port sorts (`ir/sorts.py` line 117), seven query kinds
(`ir/question.py` line 133; the earlier report counted five), relation specs and edit tags. The kernel is a
critic with typed counterexamples (F4, F6), and some of its searches already return material a proposer
could act on: the minimal failing subset, the identification witness pair, the unsat core, the derived roles.
The content-addressed handle function and the ledger's refusal of post-failure narrowing (F8) are guards a
proposal loop would need. The test-side generators (F10) show the IR can be populated by a program.

**Would have to change.** Return every refuted conjunct's counterexample, not the first (F6). Mark builder
defaults as defaults in the verdict, and stop defaulting the author tag to inside the boundary (F3): a
proposer outside the system's boundary would otherwise be recorded as inside it. Itemize `given` and record
the checker's provenance (line 280). Settle the default mode, since the same candidate is certified or
refused by mode (F6, hardening review section 9).

**Missing.** Everything that produces: a generator of candidates, questions, components, relations or
transports; a loop that turns a refusal into a revised candidate; a record of attempts that is read back;
the driver server itself; and on the checking side, the Part X evaluators (kinds, recoding, (New), relay,
substantive question construction) without which no claim that something was constructed can be assessed.

**T1 (a language model cannot be used as a blind proposer of conjectures).** The code does not test this:
it contains no proposer of any kind. What bears on it is in the specs and the ledger. Spec 02 builds its
whole driver around repairing a model's output, citing reports that structured output parses far more often
than it is semantically right (section 3.4, reporting Zuo and colleagues, 2025: 96.1% parseable against
24.8% correct) and that verifier feedback beats self-critique (reporting Stechly and colleagues, 2025);
that supports caution about an unchecked proposer, not the claim that one cannot be used. The spec's design
is the opposite of T1: a model proposes and the kernel checks. Against a blind proposer, the ledger records
the consequence of one answer (option A of R4.3): "a proposer paired with a separately written checker that
represents its condition is not a selection process, so the programs it keeps have whatever provenance
their generation gave them, and are accidental if it gave none" (ledger line 1301 to 1303, not checked for
approval). On that reading a blind proposer plus this checker yields kept candidates without constructed
provenance, which counts for T1's worry if "use" means use for origination, and not at all if it means use
as a source of candidates to be checked.

**T2 (creativity left to the machine, which may need to organise itself).** My material does not show
self-organisation anywhere: there is no loop, no memory read back, no component that changes the system's
own procedure (F1, F7, F8). The text decides ownership by the declared boundary, not by who wrote the
process: a process that runs inside the boundary is the system's own whoever wrote it (line 580), while work
from outside stays outside:

Canonical text line 580: "Work supplied from outside that boundary, a diagnosis, a decisive question, an instruction about what to read, remains an outside contribution"

So a machine that wraps proposer and checker inside one declared boundary would own their joint work under
the text; nothing in the code requires that the machine also organise itself. Counting against T2's
necessity: the text's line 551 already handles the external-proposer case without self-organisation, by
indexing the capability to the setting.

Canonical text line 551: "A capability demonstrated only with an external prompt, tool, or critic is a capability of the system under that setting"

**T3 (a symbolic dictionary not quite mathematics that can do what a conjecturer does).** The IR is the
nearest thing in the repository to a symbolic dictionary, and it is mathematics: sorts, SMT fragments, a
closed set of query kinds, all compiled to Z3. It can express what a conjecturer writes, and the kernel
derives some vocabulary from edits rather than labels (roles, respect; F4). It has no operation that
proposes, combines or varies an entry, and its query kinds are a closed list, so it cannot hold a question
of a kind not already listed. My material does not show whether a non-mathematical dictionary would do
better; it shows that the present one is a language for checking, with no constructive operations.

## 6. Questions only the owner can answer

1. Should the conjecture side be specified as a loop around the existing kernel (proposer outside,
   checker inside), or as a system whose declared boundary contains both? Options: outside proposer with
   provenance recorded as outside; both inside one boundary; leave open and record the setting.
2. Is the self-check default (F2) wanted? Options: keep it; require an explicit candidate; keep it but
   mark the verdict as a self-check.
3. Should builder completion (F3) remain, and if so must each default be reported in the verdict? Options:
   keep silent defaults; report every default; refuse incomplete input.
4. Should a refusal return every failed conjunct's counterexample and a list of the declarations it lacked?
   Options: first only (now); all conjuncts; all plus a repair hint.
5. Is building the Part X evaluators (kinds, recoding, (New), relay, substantive question construction)
   a precondition of any conjecture-side work? Options: yes, first; in parallel; not needed for a proposer.
6. Is the driver server to be built as specified in spec 02 section 3? Options: as specified; a smaller
   loop without MCP; not at all until the conjecture side is specified.
7. Is W6-AttA (a bounded candidate enumerator) to be built as a first, non-language-model proposer?
   Options: build it as specified; build it aimed at a question; drop it.
8. Should `author_boundary_tag` and `contract_provenance` be read by the kernel, or removed? Options: read
   them in the Part X evaluators; keep as records; remove.
