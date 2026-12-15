---
title: "Construction side 00: what is stated, specified, built and shown to work, and what a specification of the conjecture side could start from"
created: 2026-12-15
status: draft
method: "LLM-assisted. The three readers' reports were read in full; 38 of their claims were checked against the canonical text, the ledger, the batch 4 verdicts, specs 00, 02 and 03, the harness code, the test manifest, the probe report, research notes 22, 24, 27 and 32, research tracks 00 and 03, the attack round index and the agenda; ten named tests were run (all passed), reader B's three scratch probes were re-run, and the probe's encoding script was re-run on a scratch copy. Not checked: the kernel bodies, the literature the notes cite, audits 06 and 07, spec 01, and the attack round's scripts (not re-run). The repository owner has not reviewed this report."
sources:
  - semantics/audit/15_construction_side/01_what_the_text_says.md
  - semantics/audit/15_construction_side/02_what_the_code_builds.md
  - semantics/audit/15_construction_side/03_search_design_probe_and_research.md
  - semantics/claude_fable_semantics.md
  - semantics/spec/04_decision_brief.md
  - semantics/spec/05_revision/batch_4/04_verdicts.md
  - semantics/spec/00_build_proposal_overview.md
  - semantics/spec/02_cfs_ir_and_driver_protocol_spec.md
  - semantics/spec/03_verification_kernel_and_witness_spec.md
  - src/fable_harness/ir/formula_parser.py
  - src/fable_harness/ir/builders.py
  - src/fable_harness/ir/mcp_schemas.py
  - src/fable_harness/ir/question.py
  - src/fable_harness/ir/primitives.py
  - src/fable_harness/kernel/f2_a_nc_nv.py
  - tests/fable_harness/normative_coverage.json
  - tests/fable_harness/test_w5_part7.py
  - docs/superpowers/spikes/2026-12-09-notation-probe/report.md
  - docs/superpowers/spikes/2026-12-09-notation-probe/README.md
  - docs/superpowers/spikes/2026-12-09-notation-probe/probe/encode_readings.py
  - .superpowers/audit/2026-12-09-interface-research/00_design_so_far.md
  - semantics/research/00_gaps_1_2_5_research_agenda.md
  - semantics/research/03_witnesses_and_part_xv_workbench.md
  - semantics/audit/09_revision_stocktake/03_probe_and_interface.md
  - semantics/audit/14_rule_attack_round/00_index.md
  - "research_notes/Symbolic cognition across minds and machines/22_machine_written_behavioural_models.md"
  - "research_notes/Symbolic cognition across minds and machines/24_problem_formulation_theory_revision.md"
  - "research_notes/Symbolic cognition across minds and machines/27_category_theory_generalisation.md"
  - "research_notes/Symbolic cognition across minds and machines/32_fallibility_and_creative_process.md"
  - agenda/research_agenda.md
layer: semantics (audit of the construction side; see ADR-0005)
---

# Construction side 00: what is stated, specified, built and shown to work, and what a specification of the conjecture side could start from

## 1. The answer in plain terms

Almost nothing on the construction side is built. No code in the repository proposes a question, a
conjecture or an account, and no code changes a candidate after the checker refuses it. Every candidate the
harness has ever checked was written by a person or by an agent working from a brief, or, when the caller
gives none, is the target itself checked against itself.

What exists is of three kinds. First, the canonical text defines what a finished history must show for
something to count as constructed, new, owned or originative, and gives no procedure for producing
anything; it leaves out questions whose terms are still open and defines no notion of a problem. Second, a
protocol through which a language model would propose accounts is specified, but only its message formats
are built: no server, no loop, and no model has ever proposed through it. A later design, in which the
model offers readings and the person chooses, is written down and not built. Third, the checker is built
and works; its refusals say where a candidate failed, enough for a local repair and no more. The checks
that would judge a claim of construction (is it new, built rather than relayed, a substantive new
question) are specified and not built.

One experiment asked language models to write problems formally; none proposed to the harness. The
research finds machine proposers useful only with a checker outside them.

## 2. The merged inventory

Line numbers without a file are lines of the canonical text. "Probe" is the notation probe of 2026-12-09.
"Absent" in a cell means the reader or I looked and found nothing; the place looked is in the evidence.

| Item | Stated in the text | Specified | Built | Shown to work | What it limits |
|---|---|---|---|---|---|
| Procedure for producing a conjecture or candidate account | absent (whole text; word search, report 01 §1; lines 45, 91) | absent as a procedure; spec 02 line 651 says only that the model "freely analyzes" in a scratchpad | absent (grep of `src/` for propose, generate, search, mutate, enumerate, synthesize: no function) | absent | Every candidate comes from outside the code |
| Finding a question | stated for a question whose contract and query are fixed (lines 35, 799 to 805); open-constraint questions expressly excluded (line 35) | `pose_question` schema (spec 02 §3); a check row W6-AttE (spec 03 line 531) | absent; W6-AttE `pending` in the manifest | absent | No code supports question-finding, not even as a check |
| Notion of a problem | absent, expressly (line 549) | absent | absent | absent | Construction "from an available problem" (line 555) cannot be checked |
| Repair loop: refusal turned into a revised candidate | construction response defined (line 325) | typed first-error feedback table (spec 02 lines 925 to 941) | absent (no function takes a verdict and returns a candidate) | absent | A refusal starts no change |
| Content of a refusal | (line 518: a checking failure is criticism only if the method is faithful) | spec 02 §2.7 | built: failed clause, component or port, edit pair, state (`check_account`) | shown to work: reader B's `probe1.py`, re-run by me | Only the first refuted conjunct's counterexample (`f2_a_nc_nv.py` lines 6450 to 6454); no repair hint; no checker provenance, which line 280 asks for |
| Driver protocol (12 tools, phases A to E) | absent | spec 02 §3 | message formats only (`ir/mcp_schemas.py`); no server, dispatcher, handle store, replay writer or session (grep; spec 00 line 125 plans `mcp/server.py`) | schemas only: `test_all_12_mcp_tools_schema_and_phase_schedule` passed | No language model can drive the harness today |
| Reading-and-choice design (model offers readings, person chooses, tool checks) | absent | design record, uncommitted, not approved (`.superpowers/audit/2026-12-09-interface-research/00_design_so_far.md` lines 13 to 21) | absent (no line-notation parser in `src/`) | absent | Puts the conjecture with the person |
| Provenance classes: Selected, Constructed, Induced, Accidental | stated, definitions (lines 260 to 270) | `ConstructionWitness` record (spec 02 line 374) | `evaluate_provenance` (`ir/primitives.py` line 466) reads caller booleans; called by no kernel function (grep) | one test: `test_part_iv_provenance_order_and_reason_use_record` passed | Provenance is asserted by the caller, not derived |
| A choice among candidates one did not prepare | stated, condition (lines 209, 270, 610) | ledger R4.3 consequence (ledger lines 1300 to 1303; batch 4 verdicts line 451) | absent | absent | A checker that only picks confers no provenance |
| Selection machinery (population, variation, retention) | stated, definition, for selection only (line 260) | absent as a proposer | absent in `src/`; random generators exist in tests only (`nc_rule_reference.py`, `nc_factor_models.py`) | tests only: `test_t7_kernel_agrees_with_the_reference_on_random_organizations` passed | Random, not aimed at a question; used to test the checker |
| Part X evaluators: Build, (New), (G), recoding, repertoire, relay test, kinds | stated, definitions (lines 553 to 584) | spec 03 §5.2, §5.3; Tool 11 (spec 02 lines 897 to 901) | absent (grep for `find_kind_correspondence`, `check_relay_vs_reconstruction`, `strip_labels`; `conditional_certified` is in type declarations only) | absent | No code can assess a claim that anything was constructed or is new |
| Substantive question construction, inert addition | stated, condition (lines 565 to 572) | spec 03 W6-AttE | absent (grep for "inert", "substantive") | absent | Padding cannot be told from question-finding by code; the text quantifies over candidates it does not name (line 572 against line 419) |
| Creative critical episode, created knowledge (EK) | stated, definitions (lines 584, 601 to 608); Decision 6 | Tool 11 | absent | absent | "Can verify externally" (Decision 6) adds no condition (ledger line 1469) |
| Ownership and boundary | stated, definition (line 580; setting, line 551) | `author_boundary_tag` (spec 02 lines 344, 353, 898) | field built; the compact loader and builder default it to `inside_beta` (`formula_parser.py` line 2852, `builders.py` line 1625); the kernel copies it and never reads it | absent (no test of the tag) | An outside proposer is recorded as inside unless the caller says otherwise |
| Self-check default (target as its own candidate) | absent | absent | built (`formula_parser.py` lines 2757 to 2761) | shown to work: `probe2.py` re-run, `certified` | The only candidate the code makes; it is the target |
| Builder completion of input (contract, Γ, backgrounds, indices, author tag) | absent | absent | built (`builders.py` lines 1114 to 1120; `formula_parser.py` 2852 to 2862) | partly: `test_r9_used_sets_reported` passed; `probe3.py` re-run shows `notices: ()` | Changes what is checked; reported only for a supplied Γ |
| Searches inside the checker: roles, minimal failing subset, identification witness, range of answered queries, unsat core | roles stated (line 445); identification stated (line 449) | spec 03 | built (`roles.py`, `f1_portfolio.py`, `f2_a_nc_nv.py`, `algebra_checks.py`) | W5-06, W2-04, `test_t1_1c_...`, `test_m5_q3_...` passed; identification ambiguity shown by `probe2.py` | Search within what the caller supplied; material for a local repair, not a proposal |
| Query kinds | (Derivation 5 encodes a question as an organization) | spec 02 | seven kinds, attribution and consistency added 2026-12-13 (`ir/question.py` line 133; commit 21509cc) | `test_m5_q1_native_qattribute_symbolic_param_and_fairness_exclusion` passed | A closed list; no kind for "find" (a mechanism, a minimal set) and no open-constraint question |
| Bounded attack enumerators (Attacks A to E) | absent | spec 03 rows W6-AttA to W6-AttE (lines 527 to 531) | absent from the repository; reported scripts live in an outside lab (research track 03 §6; no `r3_` file in `git ls-files`) | absent here; planned (`pending`) | Not reproducible here; they enumerate counter-cases to test the checker, not proposals |
| Attack round on a rule (agents construct counter-cases) | absent | brief of audit 14 | built (scripts with their own checker, not the kernel) | reported by reader C (`f1_restater_not_fixing.py` prints HOLDS); not re-run by me | Directed search when target and kind of candidate are given |
| Notation probe: elicitation of formal readings | absent | probe plan | built (spike scripts) | six hand-encoded readings re-run by me: all `refuted`, NC-2b in all six; evaluator path now `mixed` for five | Writer of readings, not a proposer; nothing submitted by a model; not a sample |
| Criticism records, reason use | stated (lines 512 to 526) | spec 02 | schemas and one boolean method (`ir/criticism.py`) | absent beyond schema use | Recorded, never read back |
| Ban on narrowing a contract after failure | stated (line 213) | spec 03 | built (`eval_nonvacuous`, `f2_a_nc_nv.py` lines 5279 to 5281) | reported by reader B from an earlier report; not re-run | The only code that reads a history, and it reads it to forbid, not to guide |
| Metamorphic relabelling gate | absent | spec 02 | schema field only | absent | A proposer's sensitivity to labels is untested (agenda item 8) |
| Merit function, probability of truth, ranking | expressly not supplied; a declared input where needed (lines 45, 712) | absent | absent | absent | No built-in selector among conjectures |
| Proposer experiments (SP-3, SP-4, SP-5, Q-34; note 32's three-arm comparison) | absent | planned (agenda lines 1883 to 1887; note 32) | absent | absent | No data on any proposer against this harness |

## 3. What a specification of the conjecture side could start from

**Reusable as it is.**

- The text's acceptance conditions for a history: the provenance classes (lines 260 to 270), Build, (New),
  (G), Ownership, the complete and the creative critical episode, (EK) (lines 553 to 608), the
  reconstruction-against-relay test (line 555), the exact test against inert questions (line 572), and the
  rule that choosing is not preparing (line 270). They say what a run of a conjecture-side machine must
  record to be credited, and they constrain no procedure. [Marr:C]
- The typed format for organizations, questions, transports and candidates, and the kernel as the
  reference outside the generator that note 22 finds necessary. Its searches (minimal failing subset,
  identification witness, unsat core, derived roles) already return material a proposer can act on.
- The probe's protocol (fixed prompts, two coders, a hand audit, scripted kernel runs) and the attack
  round's pattern (two agents apart, scripts that print checked claims) as templates for proposer
  experiments.

**Exists and would have to change.**

- The refusal: return every refuted conjunct's counterexample, mark builder defaults as defaults, itemize
  the declared inputs, and record the checker's own provenance, which the text asks for:

Canonical text line 280: "Where an evaluator or checker participates, its own provenance and reference are recorded."

- The boundary tag: the built default `inside_beta` records any proposer as inside the system; research
  track 00 (line 155) asks that outside repairs be tagged outside. A specification must say who is inside.
- The proposer's interface: the protocol asks for whole nested objects of 11 to 18 KB in one call; the
  design record reports that models given large forms "invent content or declare the schema broken", and
  the probe found that the best-specified readings left most part behaviours unstated (38 of 43 parts).
- The verdict's dependence on mode: the hardening review (section 9, as reader B reports it; not checked by
  me) finds known tricks certified in the default mode and genuine accounts refused in the stricter one, so
  a refusal may be the checker's artifact (line 518).
- The query kinds: the list is closed; it gained an attribution kind on 2026-12-13 but has no kind for
  finding something and none for a question with open terms.

**Missing, in the order a specification would need them.**

1. *A decision on what the machine is for and where its boundary lies.* Whether the aim is histories that
   meet (G), or useful candidates whatever their provenance, decides everything below. Constraint: by
   line 580 ownership follows the declared boundary, and by line 551 a capability shown only with an outside
   prompt, tool or critic belongs to that setting.
2. *A starting object: a problem, or a question with open terms.* The text represents neither (lines 35,
   549). Constraint: Derivation 5 shows a fixed question can be an organization; anything earlier needs an
   amendment or a layer outside the text. The probe found four kinds of statement the format could not hold
   (README §15).
3. *A proposer interface and a procedure.* Constraint: the text supplies none and forbids none (report 01,
   F1, F7); the research favours small, checked increments with a separately built checker (note 22; note
   32 on self-correction without outside feedback, reported through the note).
4. *A loop with memory: refusal to revision, attempts recorded and read back.* Constraint: line 213 forbids
   narrowing the contract after failure, and `eval_nonvacuous` already enforces it; the refusal content
   bounds what a revision can be told.
5. *A record of preparation.* For a candidate to be constructed, the record must show a represented target
   carried to a process other than the exploiter during preparation:

Canonical text line 264: "it is carried as input to some process of the episode other than the one that exploits it, in particular to a critic."

   Constraint: line 270 says a later choice adds no provenance, and Derivation 9 (line 831) bars reading
   attribution from emitted text alone, so the record cannot be the model's output.
6. *The Part X evaluators* (newness, Build, relay, recoding, substantiveness), without which no claim that
   something was constructed can be checked. Constraint: newness reads the prior repertoire through
   deployment, which is not a declared input (line 563; ledger R5.6), and the substantiveness test ranges
   over candidates the text does not name (line 572).
7. *A measured run.* No proposer has been run against the harness (agenda SP-3 to SP-5 open). Constraint:
   the research says novelty of a method cannot be shown present (note 25 through report 03) and that model
   proposals were reported low in variety in two studies (note 32), so a run must measure variety.

## 4. The owner's three thoughts

**T1. A language model cannot be used as a blind proposer of conjectures.**

- For: the text gives a checker's choice no provenance:

Canonical text line 270: "A choice or retention of a transport by a participant or process that represents it, among candidates that the chooser did not prepare, prepares nothing, however critical the choice"

  so a model used only as a source of candidates contributes construction only if its own preparation
  qualifies. The ledger draws the consequence for a proposer paired with a separately written checker
  (ledger lines 1300 to 1303). The notes find machine successes where people fixed the formulation and
  failures where the system must judge what to ask (note 24), and that intrinsic self-correction did not
  improve answers (note 32). [Marr:C]
- Against: nothing in the text forbids any proposer, and line 264 lets the represented target be held by a
  critic in the same episode (report 01, F4). The protocol of spec 02 is built on the opposite design, a
  model that proposes and a kernel that checks. The notes report model-driven loops with human-written
  evaluators producing new, checked objects on well-specified problems (note 25, through report 03), and
  two agents in this repository produced checkable counter-cases when the target was given (audit 14).
- To settle it: what "blind" means must be fixed first (Campbell's "without foresight of success", which
  note 32 finds unresolved and possibly not empirical; unchecked; or unsteered by a person). Then a
  proposer must be run against the harness under matched budgets with no feedback, accept or reject,
  typed feedback, and another instance as critic, with variety measured and the boundary declared (note 32;
  agenda SP-3). The repository holds no direct test.

**T2. Much of the creativity would have to be left to the machine, which may require it to organise itself.**

- For: only owned work counts for origin (line 580), and help from outside is credited to the setting:

Canonical text line 551: "A capability demonstrated only with an external prompt, tool, or critic is a capability of the system under that setting, not automatically of the system without them."

  Recursive capacity asks for owned continuations in which the system's own contracts and methods become
  targets (lines 675 to 683). Note 24 finds that where machine discovery succeeded, people supplied the
  formulation, which the text would count as outside contributions.
- Against: the text requires ownership, not self-organisation:

Canonical text line 580: "a process that runs inside the boundary is the system's own today whoever wrote it"

  so a loop of model, critic and checker declared as one system can own its construction if the record
  shows a represented target reaching a critic, and an anticipated critic counts as owned (line 580).
  Decision 1 records that a single reasoner may propose, criticise and create alone. The code has no loop,
  no memory read back and nothing that changes its own procedure, so it offers no evidence either way.
- To settle it: the owner's choice of boundary, then a recorded run classified under Parts IV and X, which
  needs the evaluators that are not built. Agenda Q-32 (whether trained models acquire new procedures) is
  open.

**T3. That would need a symbolic dictionary that is not quite mathematics and can do what a conjecturer does.**

- For: every language the repository considered is for stating what is to be checked
  (`symbolic_languages_for_fable_harness.md`, through report 03, finding 15); the present format is a
  closed list of sorts and query kinds compiled to a solver, with no operation that proposes, combines or
  varies an entry (report 02, §5); the probe found statements it could not hold (quantifiers over
  structures, quantities that exist only as differences, fairness of a test, requests to find something);
  note 24 reports Lenat and Brown's account that AM's results rode on a representation fitted to its domain
  and that heuristics lacked one.
- Against: a dictionary need not be new mathematics to count, since a new notation can be originative at the
  carrier's grain (line 563); but filling a format's own slots is "not by itself a nontrivial binding
  construction" (line 555), so a dictionary that only fills slots constructs nothing. The closest measured
  mechanism, library learners that grow their own abstractions, is reported for symbolic learners, while
  libraries built by language models were found almost never reused (note 25, a single workshop paper).
  Category-theoretic routes to transfer have no demonstrated case (note 27).
- To settle it: a stated candidate vocabulary for open questions and conjectures, and a test of whether a
  proposer using it produces candidates the harness accepts more often, or of a kind the present format
  cannot hold. The repository holds no design or test of such a dictionary.

## 5. Where the three reports disagree or leave a gap between them

- **Query kinds.** Report 03 (findings 6 and 15, section 5, question 4) says the format has five query
  kinds and cannot hold a request to find or attribute something. Report 02 says seven. Report 02 is right
  for the code today: `ir/question.py` line 133 lists seven, consistency and attribution added on
  2026-12-13, and the attribution kind is tested. Report 03's statement is true of the format the probe
  used on 2026-12-09; a kind for finding is still absent.
- **The boundary default.** Report 03 (finding 3) says the protocol treats a proposer as outside unless
  declared otherwise. The protocol schema requires the tag with no default, and research track 00 asks for
  the outside tag; but the built loader and builder default it to inside (report 02, F3). In the code as
  built, an undeclared proposer is inside.
- **A generator and a critic in one episode.** Report 03 (finding 4) says the checking step cannot make a
  retained candidate constructed. Report 01 (F4) says the text does not settle whether a critic that holds
  the target inside the preparing episode makes the generator's output constructed (line 264 against line
  270; "prepare" is undefined). Both are right about different cases: a choice after preparation adds
  nothing; a critic during preparation is open.
- **The bounded enumerator.** Report 02 (question 7) offers W6-AttA as a first proposer that is not a
  language model. Spec 03 line 527 describes it as a fixed set of twelve attack candidates for testing the
  checker against a known trick; it is the same family as the Attack A to E scripts that report 03 finds
  only outside the repository. It would need redesign to propose anything.
- **Repair guidance.** Report 02 says nothing returned says which change would repair a candidate. Spec 02
  (lines 925 to 941) specifies "Actionable Repair Guidance" for structural input errors. No reader checked
  whether the built error messages carry it; the account-level refusals checked by reader B do not.
- **Gaps between the reports.** Report 01 read no code and report 02 no research, so neither checks the
  other's statuses; this summary does where section 2 cites both. Nobody read spec 01, audits 06 and 07
  (on which the attribution of the probe's refusals rests), or the outside scripts of research track 03.
  Nobody checked whether the ledger's R4.3 answer, which both reports 02 and 03 use, was approved by the
  owner beyond being drafted in batch 4 (ledger line 1246); the canonical text, put in place under
  Decision 4, carries it at line 270.

## 6. The checks of step 1

"Holds" means the evidence says what the report says. Tests were run from the repository root as the brief
prescribes; the output line of the run of nine named tests was `10 passed in 22.99s` (one test is
parametrized), and of the attribution test `1 passed in 0.59s`. [Marr:I]

| Report | Claim | Where checked | Result |
|---|---|---|---|
| 01 | F1: no construction predicate gives a procedure; "conjecture" occurs at lines 33, 37, 91, 584, 843 | grep of the canonical text | holds |
| 01 | F2: hill-climber as selection (line 260); selected has no represented target (272); quote of line 325 | lines 260, 272, 325 | holds |
| 01 | F3: quotes of lines 270 and 610; rule for contracts at 209 | lines 209, 270, 610 | holds |
| 01 | F4: tension between lines 264 and 270 | lines 264, 270 | holds as a reading; the text states no conflict |
| 01 | F5: open-constraint questions excluded; Derivation 5 conditional | lines 35, 801 | holds |
| 01 | F6: Derivation 10 conditional; quote of line 847 | lines 843, 847 | holds |
| 01 | F7: lines 91, 374, 45 | those lines | holds |
| 01 | F10: Decision 6 wording; ruling 3 adds no condition | ledger lines 710 to 723, 1469 | holds |
| 01 | F12: construction from an available problem; no notion of problem | lines 549, 555 | holds |
| 01 | F13: dependence order says Build depends on histories and (E) | line 718 | holds |
| 01 | F14: possible candidates (572) against written supports (419) | lines 419, 572 | holds |
| 01 | T2: Decision 1 lets a single reasoner construct alone | ledger lines 557 to 572 | holds |
| 02 | F1: no function in `src/` proposes or repairs | grep of `def` names in `src/` | holds |
| 02 | F2: self-check candidate is the target | `formula_parser.py` 2757 to 2761; `probe2.py` re-run | holds |
| 02 | F3: silent defaults; notice only for supplied Γ; author tag `inside_beta` | `formula_parser.py` 2852, 2891 to 2899; `builders.py` 1114 to 1120; `probe3.py` re-run; `test_r9_used_sets_reported` | holds |
| 02 | F4: kernel searches pass their tests | W5-06, W2-04, `test_t1_1c_...`, `test_m5_q3_...` run | holds |
| 02 | F5: no Part X evaluators; `evaluate_provenance` called by no kernel function; `conditional_certified` never issued | grep of `src/` | holds |
| 02 | F6: only the first refuted conjunct's counterexample | `f2_a_nc_nv.py` 6450 to 6454; `probe1.py` re-run (F1, F2, A false; one counterexample) | holds |
| 02 | F7: schemas only, no server; spec 00 line 30 out of date | grep of `src/`, `scripts/`; spec 00 line 30 | holds |
| 02 | F9: manifest 36 present, 27 pending; W6-AttA and W6-AttE pending; last change 2026-12-08 | manifest; `git log` | holds |
| 02 | Question 7: W6-AttA as a first proposer | spec 03 line 527; manifest | holds in part: it is an attack enumerator for testing the checker |
| 02 | Seven query kinds | `ir/question.py` line 133 | holds |
| 02 | Ledger lines 1301 to 1303 on a proposer with a separate checker | ledger lines 1296 to 1306 | holds |
| 02 | F10: random generators in tests only; t7 passes | `test_t7_...` run | holds |
| 03 | Finding 1: quotes of lines 45, 47, 549, 35; "at least half" absent | canonical text; grep | holds |
| 03 | Finding 2: schema test passes; no `mcp/` directory; server planned for M4; "never built" | test run; `ls src/fable_harness`; spec 00 lines 125, 192; design record line 13 | holds |
| 03 | Finding 3: tag field, Tool 11 behaviour, track 00 quote | `mcp_schemas.py` line 125 (report says 124); spec 02 lines 898 to 901; track 00 line 155 | holds; the headline "outside unless declared" holds in part (built default is inside) |
| 03 | Finding 4: quotes of lines 266 and 270; batch 4 verdicts line 451 | those lines | holds; "the checking step cannot make a retained candidate constructed" holds in part (see section 5) |
| 03 | Finding 5: probe counts (19 of 105, 106 of 108, 103 of 108; tests 1 of 105, 98, 103; four reliable codes) | probe report §2 lines 48 to 53, §3 line 75 | holds |
| 03 | Finding 6: six statuses reproduce; path now `mixed` for five | my re-run of `encode_readings.py run` on a scratch copy | holds (times 33 to 341 ms on my run) |
| 03 | Finding 9: attack round seven of ten, 87,408 organizations; `r3_` scripts not in git | audit 14 index lines 54, 60; `git ls-files` | holds; the HOLDS output was not re-run |
| 03 | Finding 10: note 22 "reference outside the generator" | note 22 lines 484 to 492 | holds |
| 03 | Finding 11: note 24 "fixed by people"; AM heuristics | note 24 lines 211, 281 | holds |
| 03 | Finding 12: note 24 gap on machine against human formulation | note 24 line 287 | holds |
| 03 | Finding 13: note 27 "No such case was found" | note 27 line 611 | holds |
| 03 | Finding 14: note 32 on Kronfeldner and the three-arm comparison | note 32 lines 369, 746 | holds |
| 03 | Finding 15: five query kinds cannot hold a find-or-attribute request | `ir/question.py` line 133; commit 21509cc; attribution test | holds in part: true of 2026-12-09; an attribution kind exists since 2026-12-13 |
| 03 | Finding 16: SP-3 to SP-5 open; relabelling tests the kernel's equivariance, "not the LLM's" | agenda lines 1817, 1883 to 1887 | holds |

38 claims checked: 33 hold, 5 hold in part, none fails outright.

**Corrections.**

- Report 03, findings 6 and 15, section 5 and question 4: the format now has seven query kinds, including
  attribution (since 2026-12-13); what remains missing is a kind for finding something and any question
  with open terms.
- Report 03, finding 3: the protocol schema requires the boundary tag, but the built loader and builder
  default it to `inside_beta`; an undeclared proposer is recorded as inside. The tag is at
  `mcp_schemas.py` line 125, not 124.
- Report 03, finding 4: a checker's choice after preparation confers no provenance (line 270); whether a
  critic holding the target during preparation makes the result constructed is not settled by the text
  (report 01, F4).
- Report 02, question 7: W6-AttA is specified as a fixed set of twelve attack candidates for testing the
  checker, not as a proposer.

## 7. What this audit does not show

- Whether the kernel's checks are right; only named tests and probes were run, not the full suite, and the
  kernel bodies were not audited.
- Whether a language model, given any interface here, proposes well or badly: no model has been run as a
  proposer against the harness, and no model service was called in this audit.
- Whether the literature says what the notes say; the notes' verification records were not re-checked, and
  some key works are known to the notes only at second hand or as preprints.
- The claims resting on the hardening review, audits 06 and 07, spec 01 and research track 03's outside
  scripts, which were not checked.
- Whether the owner has approved anything beyond what the canonical text now carries; nothing in the ledger
  is approved until the owner says so.
- How the revision changed the construction side relative to the first and the later text; no reader
  compared them.

## 8. Questions only the owner can answer

1. **What is the conjecture side for?** Options: a machine whose histories meet (G), so that what it
   produces is credited as its own construction; a useful source of candidates whatever their provenance;
   both, as separate claims. Recommendation: decide this first, because the first needs records of
   preparation and the Part X evaluators (section 3, items 5 and 6) and the second needs only the checker.
2. **What does "blind" mean in T1?** Options: without foresight of success; unchecked; not steered by a
   person. The evidence bears differently on each (section 4).
3. **Where is the boundary, and what is the default?** Options: the model inside the system's boundary;
   outside, so its proposals are outside contributions; both, as separate claims at separate settings.
   Recommendation: whatever the answer, require the tag explicitly rather than defaulting to `inside_beta`,
   since the present default records an outside proposer as inside (lines 551, 580).
4. **Does a critic inside the preparing episode make a generator's output constructed** (line 264), or
   does line 270 govern? Options: constructed when the critic holds the target during preparation;
   constructed only when the generator holds it; a new definition of "prepare" by amendment.
5. **Should questions with open terms, and problems, be represented?** Options: amend the text; keep them
   in a layer outside the text; start the conjecture side only once contract and query are fixed (lines 35,
   549, 555).
6. **Which design should a specification build on?** Options: the twelve-tool protocol (specified, formats
   built); the reading-and-choice design (a record, uncommitted); a smaller loop without the protocol. The
   evidence (the design record and the probe's unstated part behaviours) counts against asking a model for
   whole nested objects in one call, so favours small increments, whichever design is chosen.
7. **Must the Part X evaluators come first?** Options: first; in parallel; not needed for a proposer. Linked
   to them: should the prior repertoire be a declared input (ledger R5.6), over which candidates does the
   substantiveness test range (line 572), and does "can verify externally" add a condition (ruling 3 says
   no)? Recommendation: first, if the answer to question 1 includes credited construction, because no claim
   of construction can otherwise be checked.
8. **Should refusals say more?** Options: as now; every refuted conjunct with its counterexample, every
   default marked and the checker's provenance; all of that plus a repair hint; and whether the self-check
   default stays. Recommendation: at least the second, since line 280 asks for the checker's provenance and
   the current refusal hides the other failed conjuncts.
9. **Run proposer experiments before or after writing the specification?** Options: before (agenda SP-3 to
   SP-5, note 32's three-arm comparison); after; alongside. The repository holds no data on any proposer
   against the harness.
10. **What is the "symbolic dictionary" of T3 meant to be?** Options: organizations in the text's sense,
    which Derivation 5 makes mathematical; a separate vocabulary the text classifies but does not define;
    an extension of the present query kinds and sorts.
