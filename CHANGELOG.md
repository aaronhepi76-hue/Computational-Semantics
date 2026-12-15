# Changelog

All notable changes to the research corpus and its method. Newest first.

## 2026-12-15

### Research note 33: "hard to vary" as a criterion for explanations
- `research_notes/Symbolic cognition across minds and machines/33_hard_to_vary_explanation_criteria.md`
  (draft, 60 cited works, all awaiting verification): what Deutsch means by an explanation being
  hard to vary, the published analyses and the one published critique, the neighbouring criteria,
  and the mechanical procedures that vary or remove parts of a structured object and observe what
  breaks. It ends with nine separately testable conditions and a list of what the literature says
  cannot be captured mechanically. Not yet merged into the bibliography, matrix or chapters.

### Audit of the construction side of the semantics
- `semantics/audit/15_construction_side/`: three independent readers' reports (what the canonical
  text says of how questions, conjectures and accounts are produced; what the harness code and its
  specifications build, search for or return to a proposer; the designs for machine search, the
  notation probe and the repository's research on proposers) and a summary whose writer checked 38
  of their claims against the evidence (33 hold, 5 hold in part, none fails; three corrections
  listed). The answer: almost nothing on the construction side is built. The text states what a
  finished history must show for something to count as constructed and gives no procedure; the
  driver protocol for a language model exists as message formats only; the checker works and its
  refusals support a local repair; the checks that would judge a claim of construction are
  specified and not built; no model has been run as a proposer against the harness.
- No new literature search and no call to a model service were part of the audit. The quotations of
  the canonical text in the four files pass `scripts/check_quotations.py`. The ledger points to the
  summary's ten questions for the owner (end of section 8).

### Harness: second wave, the text's rule against a restated answer (plan 2026-12-15-harness-rule-in-code)
- New semantics mode `strengthened_v2`, which decides non-circular dependence by the canonical text's rule (Part V). The default stays `strengthened_v1`; v1 and strict keep every verdict.
- R5 (assignment as declared data, `CompDecl.assigns`; requirements (i) and (ii); the witness clause; spec 02 section 2, 2.4, 2.7.6 and spec 03 section 4.3) and R6 (the judgment of non-restatement as a declared input, `CandidateAccountIR.restatement_judgment`; spec 02 section 2.6 and spec 03 section 4.3).
- R10 (approximated irrational values named beside the verdict, key `approximate_values` in `details_json`; spec 02 section 2.7.6).
- A brute-force reference of the rule and the measured table E1 recorded as tests; two small tests (strict re-check budget; narrowed exception).
- Suite: `3 failed, 584 passed` in a worktree (expected `2 failed, 585 passed` in the main checkout, where the worktree-only failure does not occur; the others are the allowed ones). Section 9 added to `semantics/audit/13_harness_audit_package/04_hardening_review.md`.
- Fix round of the review: in v2 a pair whose unedited pair has no solution is not a witness (spec 03 section 4.3); the close-out states how the table was re-measured, that v2 with a stated judgment certifies the background co-replacement that v1 refutes, and that organization handles change.
- Open decisions for the owner: the default mode; the four genuine accounts the rule refuses (A1-F5, A2-F2, A1-F5b, `d_univ`); that a stated judgment is trusted; the changed organization handles.
- Review and merge: an independent review of the branch found no critical or important fault and
  six minor ones; one fix round dealt with five of them (the sixth concerns the attribution lines
  of commits, which stay), and a scoped re-review confirmed it, leaving one minor point on a test's
  assertion. On the merged tree: `2 failed, 585 passed` (the two allowed failures), no warning;
  the seven honest accounts stay certified under the default; the outside package's 21 controls
  are confirmed, and its own 59 tests of desired behaviour fail in the same 12 places, by name, as
  before the wave. The ledger records the rulings, the nine marked spec amendments, the decisions
  waiting for the owner and what stays open (end of section 8).

### Harness: first wave of gap repairs (plan 2026-12-15-harness-gap-repairs)
- Repairs made, each test-first with one commit: R1 (an undecided dependence, tautology or
  identification-exception comparison in the semantic re-check gives `timeout`, stage
  `nc_semantic_recheck`; an unstated relation gives `unsettled`), R2 (`cfs_semantics_mode` in
  every verdict's details; the `strict_baseline` warning covers the re-check), R4 (tests for the
  re-check's paths; the all-tautological refutation no longer raises), R7 (the contract history
  compares the stated scope), R8 (the loader refuses a null candidate, empty keys and floats of
  more than 15 digits; `QProd` partition keys normalized), R9 (empty `active_gamma` refused; the
  verdict names the sets checked), R11 (a dual comparison with an incomplete glossary is
  unsettled), R12 (reserved `__` prefix for internal solver names), R15 (compiled organizations
  snapshot their source and refuse staleness).
- Spec sections amended, as marked blocks: spec 03 sections 2.1, 3.3, 4.3 and 7.3; spec 02
  sections 2.1, 2.5, 2.6, 2.7.2 and 2.7.6 (the R10 blocks of 2.1 and 2.7.6 were not entered).
- Not done: R10 (Task 12) was stopped, because the existing test
  `test_w5_06_shadow_discrete_and_continuous_interval_and_algebraic_num` expects a decoded
  irrational value to be a `GroundReal`. Decision D1 and Tasks 3 and 4 moved to the second plan
  (ruling 8), so V5 and V6 stay open.
- Suite: `3 failed, 516 passed` (the two allowed failures, and `test_sla_telemetry` failing for
  missing package metadata in the worktree); honest accounts and the package's controls
  unchanged. Review section 8 records the probe results, one row for each claim line; the
  wrapper `scripts/hr_after_wave1_remaining_claims.py` runs the claims of the two probe scripts
  that now stop at their first (refused) input.
- Review and merge: an independent review of the branch found no critical fault, two important
  ones (a time-out in `strict_baseline` labelled with the other mode; the table of section 8
  incomplete) and six minor ones; one fix round dealt with all but two minor points, which stay
  open (no test for the case where the time budget is spent before the re-check; one test
  accepts any exception). On the merged tree: `2 failed, 517 passed` (the two allowed failures),
  no warning; the seven honest accounts stay certified; the outside package's 21 controls are
  confirmed, and its own 59 tests of desired behaviour fail in the same 12 places as before the
  wave, which repairs variants our review found and not those 12. The ledger records the
  rulings, the eleven marked spec amendments and what stays open (end of section 8).

### Semantics: the canonical text is in place

- `semantics/claude_fable_semantics.md` is now the canonical text of the semantics: the
  owner's later text with the 232 amendments of the revision, under a plain header and with
  no history of versions in it (the owner's Decision 4). It is generated from the revision
  draft by `scripts/place_canonical_text.py`, whose `--check` verifies it, and it is not
  edited by hand.
- The text that file held before is kept, bytes unchanged, as
  `semantics/claude_fable_semantics_first_text.md`. Everything written before 2026-12-15 that
  cites `semantics/claude_fable_semantics.md` by line, or calls it the baseline, means that
  first text; none of those files is rewritten. `CLAUDE.md`, `README.md`,
  `semantics/README.md`, the revision index and the ledger say so, and the batch script reads
  the first text as its baseline.
- Open in the text as placed: the two faults of wording of ruling 18, and the findings of the
  first attack round on the rule of R5.1, which did not hold back the placing (ledger, end of
  section 8). The specs, the kernel and the tests still implement the first text.

### Semantics revision: the closing batch is done

- The closing batch repaired what the final check found, with the owner's answers to R5.1
  (Decision 5: a rule a machine can check against an answer that moves only when it is
  overwritten) and R5.3 (Decision 6: a creative critical episode is a complete critical
  episode). It has 64 amendments after one repair round, and the draft now has 232
  (`semantics/spec/05_revision/draft/`, 883 lines). The files are in
  `semantics/spec/05_revision/closing_batch/`.
- The re-check found each of the 35 points that went to the repair round repaired. It found
  two new faults of wording, which stay open with their repairs (ruling 18 in the ledger): a
  hypothesis in the closing paragraph of Derivation 10 (draft line 843) and the pairs named
  at Attack B (draft line 729).
- Four questions arose in the batch and were answered by the rule of choice (R5.10 to R5.13).
  The ledger (`semantics/spec/04_decision_brief.md`, end of section 8) now records all
  eighteen rulings of the batch with what carried each out, what was found against each
  answer taken, and what is open. The revision index (`semantics/spec/05_revision/00_index.md`)
  is regenerated.
- The checks: the draft builds from the five amendment files with the body of the later text
  unchanged; every script of the batch exits 0; the quotations in the amendments file match
  the draft; `tests/revision` passes (55); `make validate` reports 0 errors. The baseline and
  the later text are not edited.
- Cost: 904,486 agent tokens for the closing batch. The four batches, the final check and the
  closing batch together used 8,601,452.

### Semantics: a first attack round on the new rule

- `semantics/audit/14_rule_attack_round/` records two independent attacks on the rule of R5.1
  as it stands in the draft (draft lines 121, 354, 362, 370 and 729), run as part of a trial
  the owner asked for. Ten findings, seven of them reached by both rounds: two ways to pass
  the conditions a machine can check without a genuine account, two kinds of genuine account
  that the rule refuses and Attack B does not name, two idle clauses and four faults of
  wording. Each round's scripts exit 0. No third party has checked the findings, the text is
  not changed, and the findings wait for the analysis that follows the owner's own attack
  results (Decision 5).

### Harness: review of what the hardening commits close and leave open
- `semantics/audit/13_harness_audit_package/04_hardening_review.md`: the diff of the owner's
  commits `d5ce748` and `d775163` read against the 21 cause groups of the mapping, and
  attacked again with variants of the outside report's cases. Eight probe scripts
  (`scripts/hr_*.py`) reproduce every claim; each exits 0.
- By cause group: 6 are removed, 9 are blocked only for the instance the report gave, and
  6 are not addressed. By the report's 45 scenarios: 11 removed, 22 blocked for the
  instance only, 12 not addressed.
- Fifteen variants (V1 to V15) get a wrong result or get an input accepted that should be
  refused. Five of them are attacks on the new check of non-circular dependence that end
  in certified: a dependence that is real but excludes nothing, a relation the solver gives
  up on, the mode `strict_baseline`, the check called on its own, and identification
  questions. An unstated relation is stopped. Seven honest accounts keep their verdict:
  no reverse error was found.
- The review lists fifteen repairs (R1 to R15). R5 and R6 wait for the rule the closing
  batch of the text's revision fixes; R13 concerns the outside report's own script; R14 is
  two decisions that are the owner's (ledger items B1 and A13). The rest go into a first
  wave of patches, planned in `docs/superpowers/plans/2026-12-15-harness-gap-repairs.md`.
- Two rules are in the code ahead of their specs: the closure rule (B1) and the
  contract-history rule (A13). The review says so and decides neither.
- Cost in agent tokens: 367,714.

### Harness: the owner's hardening commits, and the audit package's cases rerun against them
- The owner pushed two commits to the harness, `d5ce748` and `d775163` (13 files under
  `src/` and `tests/`): stricter validation of the IR, a check of non-circular dependence
  that asks which ports a component's relation really depends on, guards on the contract
  ledger, numeric precision, and shorthands for queries, transports, edits and query ranges.
  The repository's own suite at `d775163`: 543 passed, and the two known failures in
  `tests/fable_harness/test_validate_repo.py`.
- `semantics/audit/13_harness_audit_package/03_replay_after_hardening.md`: every recorded
  case of the outside test report run against the harness at `d775163`. The report states
  results and judges nothing.
- Of the 39 command-line failure scenarios, 28 give a different result and 11 give the
  recorded one. Of the 28, ten are now refuted, fifteen now end in an error, one went from
  refuted to an error, and two (F33, F34) went from a recorded error to certified. All 21
  controls and all 5 limits give the recorded status.
- The package's regression suite: 12 failed and 47 passed (46 failed and 13 passed at
  `84e1880`); nothing that passed before fails now. Of the ten API probes, four give the
  recorded result, three now raise an error and three give different values. Of the 48 runs
  of the preset-answer variants, 40 are refuted and the 8 with a true wire are certified, as
  recorded; no variant without the wire is certified (32 were).
- Cost in agent tokens: 185,214.

### CFS revision: the owner's two answers and the questions of the closing batch
- Ledger (`semantics/spec/04_decision_brief.md`, section 8): Decision 5 and Decision 6, in
  the owner's words with the session's reading. Decision 5: the trick of an account whose
  answer moves only when it is overwritten is to be excluded by a rule a machine can check
  (every port a question reads must be assigned by a component, and a component may assign
  only ports its relation really constrains). Decision 6: a creative critical episode must
  be a complete critical episode.
- Ledger: rows R5.1 to R5.9 in the table of questions (R5.1 and R5.3 are the owner's; the
  other seven are answered in the owner's place and can be reversed), the entry of the final
  check, and three rulings made before the closing batch's drafting.
- `workflows/revision_batches.json` has the closing batch's entry, and the closing mode of
  `workflows/revision_batch.js` now tells its agents which questions the owner answered.

## 2026-12-14

### Outside test report on the harness: imported, replayed and mapped
- `semantics/imports/2026-12-14_fable_harness_audit_84e1880/`: an adversarial test report
  on the harness at commit `84e1880`, supplied by the owner (65 command-line cases, ten API
  probes, a regression suite, and the checker script the report was run through, which is
  not code of this repository).
- `semantics/audit/13_harness_audit_package/01_replay.md`: all 65 command-line cases, the
  API probes, the structure comparisons and the clamp table reproduce against the harness at
  `84e1880`; the package's regression suite gives 46 failed and 13 passed, as it records.
- `semantics/audit/13_harness_audit_package/02_mapping.md`: where each of the 45 failure
  scenarios sits. Seventeen sit in kernel or IR code that does not do what its spec or the
  text asks, fifteen in the reading of input, nine in the checker script alone, and four in
  a spec that the code follows. Nineteen are soundness failures. Twenty-one causes are named
  (G01 to G21), and nine things the harness needs before its verdicts can be relied on are
  listed in priority order.
- Two points reach the text and go to the closing batch of the revision. H-01: the draft
  excludes an account that merely presets its answer only when the component that fixes the
  answer is declared to assign the port the question reads. H-02: the draft does not say
  against which pair the change of answer that the block witness asks for is compared.
- Cost in agent tokens: 115,805 for the replay and 333,317 for the mapping.

### CFS revision: the final check of the whole draft
- `semantics/spec/05_revision/final_check/`: a reader's report on the formal core (findings
  FC-01 to FC-16), a reader's report on the rest and the bookkeeping (FR-01 to FR-22), a
  sceptic's verdicts on what they rated serious, and ten scripts.
- Derivations 1, 2, 3, 4, 5, 7, 8 and 9 hold. Derivations 6, 10 and 11 hold only with a
  condition the text does not state.
- Serious and standing after the sceptic: the sufficient condition for an inert added pair
  (FC-11; draft lines 572 and 803), the closing paragraph of Derivation 10 (FC-15 and FR-21;
  draft line 843), Derivation 10 as a whole, and FR-13, which the sceptic raised to serious:
  the text does not say whether a creative critical episode is a complete critical episode.
- Thirty-seven recorded answers were checked; three are carried out only in part (R4.2,
  R4.9, R4.11).
- Because serious points stand, the repaired text is not put in place until the closing
  batch has run and its sceptic has passed the repairs.
- Cost in agent tokens: 1,001,498, and 493,174 more for a first run that stopped at a usage
  limit before it wrote anything.

## 2026-12-11

### CFS revision: batch 4 (the reasoner) done; all four batches are assembled
- `semantics/spec/05_revision/batch_4/`: the analysis (the fifteen findings of the audit
  re-checked; seven new findings; fourteen determined repairs; thirteen questions),
  sixty-four amendments, the sceptics'
  verdicts and the list of what the harness would need. The amendments change Part 0 (the
  sentences on questions as inputs and on creativity), the setting index, the provenance
  clauses, the restatement judgment, reason use, standing, receipts and shared origin,
  deployment, substantive question construction, episodes, production through an account,
  lineages, institutions, group capability, usability, Part XIV (declared inputs and the
  dependence order), Attacks A, E and F, and Derivations 5 and 10.
- `semantics/spec/05_revision/draft/`: the draft after batch 4, generated from the later
  text and the amendments of batches 1 to 4 (168 amendments; 870 lines in, 873 out; no line
  of the draft moved in batch 4). Neither the later text nor the baseline was edited, and
  nothing under `src/` or `tests/` changed.
- Thirteen questions that change what the theory claims were answered in the owner's place
  and can be reversed (ledger, table "Questions of the repair batches", R4.1 to R4.13).
  Fifteen rulings, the sceptics' doubts about the answers and what is open are recorded
  under that table.
- The first sceptic let 44 of the 58 drafted amendments stand, asked for a correction in 11
  and found that 3 do not stand. The one repair round corrected them, withdrew one amendment
  and added seven; the re-check found every faulted point repaired.
- Two recommended options could not be drafted soundly as the analysis worded them (the five
  organizations of an institution, R4.9; the words for a problem, R4.11), and the rulings say
  how each was drafted instead. Three judgments are now declared inputs: that a component
  does not merely restate the answer, that a representation is integrated into
  problem-directed activity, and that an episode contains a recognized difficulty.
- The answer that costs most is R4.3. Under it a practice kept by criticism that represents
  it is accidental at the lineage, and so represents nothing there, where its retained
  variants arose by unintended variation or were prepared in an episode with no represented
  target. No amendment softens this; the ledger states it and the option the owner may
  prefer.
- Left for the closing batch after the final check: one phrase on an unstated organization
  of an institution (draft line 612) and one letter in Derivation 10 (draft line 843).
- Cost of batch 4 in agent tokens: 1,329,783 (analysis 150,439; drafting and sceptic
  586,965; repair round and re-check 592,379). The four batches together: 6,202,294.

### CFS revision: batch 3 (transports) done
- `semantics/spec/05_revision/batch_3/`: the analysis (the thirteen findings of the audit
  re-checked, all standing; five new findings from points that batches 1 and 2 carried
  over; ten determined repairs; seven questions), six code runs, twenty-eight amendments,
  the sceptics' verdicts and the list of what the harness would need. The amendments change
  Part 0 (the sentence on the category), Part IV (anchors, the map class, composition,
  background compatibility, the population, the subjects of malfunction and limit), Part V
  (an undeclared map class, the value tolerance), Part VIII (the bound (T2)), Part XI
  (lineages), Part XII (who supplies a mechanistic claim's decomposition and map class,
  controls), Part XIV (declared inputs, missing inputs, the derivation and dependence
  orders) and Derivations 3, 8, 10 and 11.
- `semantics/spec/05_revision/draft/`: the draft after batch 3, generated from the later
  text and the amendments of batches 1 to 3 (104 amendments; 870 lines in, 873 out; no line
  of the draft moved in batch 3). Neither the later text nor the baseline was edited, and
  nothing under `src/` or `tests/` changed.
- Seven questions that change what the theory claims were answered in the owner's place and
  can be reversed (ledger, table "Questions of the repair batches", R3.1 to R3.7). Twenty
  rulings, the sceptics' doubts about the answers and what is open are recorded under that
  table.
- Derivation 10's closing claim, which batch 2 left failing, is now derived under hypotheses
  the text states: the episode names a second transport, from the simulation's organization
  to an organization of the two things, and a script finds it faithful on the episode's
  finite contract.
- The answer that costs most is R3.2. Under it the category of organizations and faithful
  transports is smaller than the later text's sentence claimed, and the constructed
  simulation of Derivation 10 is not one of its objects. No amendment changes this; the
  ledger states the consequences and the option the owner may prefer.
- The one repair round left nothing failing. Carried to batch 4: four open points on
  provenance in a lineage, whether a representation claim is a mechanistic claim, the
  sentence of Part XIV on a sketch's transport, and Derivation 10's closing paragraph
  wherever batch 4 amends a definition it reads.
- `workflows/revision_batches.json`: the items batch 3 leaves to batch 4.
- Cost of batch 3 in agent tokens: 1,353,265 (analysis and code runs 376,739; drafting and
  sceptic 520,818; repair round and re-check 455,708).

### CFS revision: batch 2 (the account) done
- `semantics/spec/05_revision/batch_2/`: the analysis (nineteen findings re-checked, four of
  them new and carried from batch 1; five determined repairs; ten questions), ten runs of
  the kernel's two modes, thirty-four amendments, the sceptics' verdicts and the list of
  what the harness would need. The amendments change Part II (which component assigns a
  port, the input and observation roles, composites in role comparisons), Part III (scope
  and exclusions), Part IV (the map class of a claim over transports, the interpretation in
  the representation clause, violation and surprise), Part V (question fidelity,
  non-circular dependence, non-vacuity, standards), Part VI, Part XIV (declared inputs, the
  rule for a verdict that depends on a missing input, the dependence order) and
  Derivations 4 and 10.
- `semantics/spec/05_revision/draft/`: the draft after batch 2, generated from the later
  text and the amendments of batches 1 and 2 (76 amendments; 870 lines in, 873 out).
  Neither the later text nor the baseline was edited, and nothing under `src/` or `tests/`
  changed.
- Eleven questions that change what the theory claims were answered in the owner's place
  and can be reversed (ledger, table "Questions of the repair batches", R2.1 to R2.11; the
  last came up in the repair round). Fifteen rulings, the sceptics' doubts about the answers
  and what is open are recorded under that table.
- Still failing after the one repair round, and carried to batch 3: Derivation 10's closing
  claim is not derived, because its representation claim depends on a declared
  interpretation that the derivation does not state. Carried to batch 4: the representation
  claims that declare no map class or interpretation, and where the judgment of structural
  non-restatement stands among the declared inputs. Batch 2's amendments file was not edited
  after the re-check; the index names the four places where it says more than the re-check
  confirmed.
- Finding A-09 of batch 1 is now amended: batch 2 fixed what a composite of two edits sets
  and replaces where a role comparison reads it, and settled the word "assigns".
- `workflows/revision_batches.json`: the items batch 2 leaves to batches 3 and 4.
- Cost of batch 2 in agent tokens: 1,718,688 (analysis and code runs 512,418; a correction
  of the analysis, which had called recorded answers the owner's, 96,459; drafting and
  sceptic 530,849; repair round and re-check 578,962).

### CFS revision: batch 1 (the base) done
- `semantics/spec/05_revision/batch_1/`: the analysis (seventeen findings re-checked, one
  of them new; ten determined repairs; five questions), twelve runs of the kernel's two
  modes, forty-two amendments, the sceptics' verdicts and the list of what the harness
  would need. The amendments change Part 0, Part II (setting a port, background, roles,
  correspondences), Part V ((F1), (F2) and what it means that background makes no
  difference), Part VI, Part XIV, Attack C and Derivations 1, 2, 10 and 11.
- `semantics/spec/05_revision/draft/`: the draft after batch 1, generated by
  `scripts/build_revision_draft.py` from the later text and the amendments (870 lines in,
  873 out), with the difference from the later text and a line map. Neither the later text
  nor the baseline was edited, and nothing under `src/` or `tests/` changed.
- Six questions that change what the theory claims were answered in the owner's place and
  can be reversed (ledger, table "Questions of the repair batches", R1.1 to R1.6). Thirteen
  rulings made in the repair rounds, the sceptics' doubts about the answers and what is
  open are recorded under that table.
- One departure from the design: batch 1 had a second, narrow correction of the role
  definitions after its repair round, because every later batch reads them. Its re-check
  passed the two corrections and found one more opening of the same kind, which is open:
  the text never says what a composite of two edits sets, so finding A-09 is amended only
  in part. Batch 2 is asked to repair it and to settle the undefined word "assigns".
- `workflows/revision_batch.js`: the later batches' agents are told to close the class of
  a fault and not one instance, to make the text require a restriction and not merely
  permit it, and to keep a script's plain run under two minutes.
  `workflows/revision_batches.json`: the items batch 1 leaves to batches 2, 3 and 4.
- Cost of batch 1 in agent tokens: 1,800,558 (analysis and code runs 497,401; drafting and
  sceptic 288,658; repair round and re-check 594,790; second correction and re-check
  419,709).

### CFS revision: the repair batches begin
- The owner approved the design for repairing the later text group by group ("Yup. Go
  crazy!"), then asked for one canonical text with no version history in it, to be read
  when it is done ("Can you make this canonical without any versioning history in it." and
  "Yeah just do it. I'll read through it when done and hand over my notes"). Ledger
  (`semantics/spec/04_decision_brief.md`, end of section 8): Decisions 3 and 4 with the
  owner's words and a reading, and a table "Questions of the repair batches".
- What Decision 4 changes: the owner is not asked the questions of each batch before it is
  drafted. Each question is still worked out with its options and recorded; the
  recommended answer is drafted and marked "left to the recommendation", which the owner
  can reverse. No amendment writes anything about the document's history into the text.
  When the four batches and the final check are done, the repaired text is put in place as
  `semantics/claude_fable_semantics.md` unless a serious defect still stands.
- `docs/superpowers/plans/2026-12-11-cfs-repair-batches.md`: the plan.
- `scripts/build_revision_draft.py`: builds the draft from the later text and the
  amendment files (exact old and new paragraphs; an old text must occur exactly once),
  with a difference file that marks the changed words and a map from the later text's
  lines to the draft's. `scripts/check_quotations.py`: checks quotations in the reports
  against the line they cite. Tests in `tests/revision/` (55). A reviewer read both
  scripts; two rounds of corrections followed. Nothing under `src/` or
  `tests/fable_harness/` changed.
- `workflows/revision_batch.js` and `workflows/revision_batches.json`: the briefs and the
  order of work for one batch (analysis, code runs, drafting, sceptic, one repair round),
  and the table of the four batches.
- `semantics/spec/05_revision/00_index.md`: the state of each batch, the answers taken and
  the outcome of every one of the fifty-nine findings. Batch 1 (the base: background in
  the fidelity checks, roles and masking, kinds) has started.

## 2026-12-10

### CFS revision: design for repair by group
- The owner chose to repair the later text group by group, in four batches, over an
  amendment list and a fresh restatement ("2 for now").
- `docs/superpowers/specs/2026-12-10-cfs-revision-design.md`: the design. Four batches in
  the order the theory depends on the audit's twelve groups; in each, an analysis that
  re-checks the findings no sceptic judged and works out the options, the owner's answers
  to the questions that change what the theory claims, drafting as exact old and new
  paragraphs, a sceptic, and the owner's approval; a generated draft; a final check. A
  fresh reviewer read it as a builder, and its three questions are answered in the text.
  It is a draft until the owner approves it. Nothing has been drafted.
- Ledger: decision 2 recorded with the owner's words.

### CFS revision: the owner's first decision
- The owner confirmed the role the later text gives a single reasoner (it may propose,
  criticise itself, own its work and create explanatory knowledge alone; help from others
  is recorded and not required) and decided that the partly institutional character of
  knowledge creation is not to be written into the semantics.
- Ledger (`semantics/spec/04_decision_brief.md`): the end of section 8 now lists the
  decisions the owner has taken, with the owner's words and a reading of what they settle.
  For the choices of theory this decides T-02 and T-08 (the theory stays); the rest of
  Y1 to Y5 is open.

### CFS revision: audit of the later text
- `semantics/audit/12_later_text_audit/` (start with `00_index.md`): four auditors checked
  the later text of the semantics (`semantics/claude_fable_semantics_later_text.md`), one
  on organizations, questions and the account, one on transports, composition and the
  derivations, one on the reasoner and the social and physical material, and one on the
  code and the specs. Each wrote an inventory of the changed clauses in its Parts (172 rows
  in all) and numbered findings. The audit reads and reports; it has no amendment wording.
  Neither text was edited, and nothing under `src/` or `tests/` changed.
- Fifty-nine findings: the auditors rated 12 serious, 34 moderate and 13 minor, and marked
  30 as needing the owner's intent. One sceptic per report tried to refute each finding
  rated serious. One stands as serious (A-01). Seven stand with a correction and are
  lowered to moderate (A-02, A-03, A-04, B-01, B-02, C-02, D-04). One turns on the owner's
  intent (C-01). Three do not stand as defects of the later text, because they are
  differences between the kernel and the text that the ledger already holds (D-01, D-02,
  D-03).
- A-01: the later text puts subnetwork background into the fidelity check of a single
  component while the kind signature stays the bare relation. A two-port case meets both
  fidelity conditions and every hypothesis of Derivation 1's corollary, yet the component
  and its anchor are not of one kind. The baseline's bare check rejects the same transport.
- Derivations, on the auditors' reading: 1, 2 and 6 fail as stated (6 as in the baseline);
  3, 8 and 11 hold with an extra hypothesis; 4 holds; 5 has a gap in its proof; 10 fails
  only in its twin-kind claim; 7 and 9 are unaffected.
- The thirteen problems listed in audit 11: seven confirmed, six corrected, none refuted.
- The code: neither kernel mode is the later text. It agrees with the strengthened mode on
  several conventions, differs from both modes on others, and has material with no code at
  all (kinds, composition, substantive question construction, the participant setting).
- `00_index.md` groups the 59 findings into twelve groups, with what only the owner can
  decide in each, and sets the audit beside the twenty positions the later text takes on
  open ledger decisions.
- `scripts/`: the nine short check scripts the auditors and sceptics wrote, copied
  unchanged from the working folder. Each was re-run and prints the figures its report
  gives.
- A script checked the 92 quotations of the two texts and the book in the reports and the
  verdict files; none failed.
- Ledger (`semantics/spec/04_decision_brief.md`): a pointer to the audit and a dated note
  in section 8 (what the audit changes about Y2 and Y5, with X4 and G-04). Nothing is
  approved.
- Plan (`docs/superpowers/plans/2026-12-10-cfs-revision.md`): phase 2b added and carried
  out. Script: `workflows/later_text_audit.js`.
- Not done: 47 of the 59 findings were not put to a sceptic and are one auditor's view;
  each verdict on the other twelve is one sceptic's judgement. Whether the Build step
  already rejects a padded question was not tested. The kernel was not run against the
  later text, and the six short kernel runs that report 04 lists as settling were not
  carried out. No line citation was re-keyed to the later text. The harness suite was not
  re-run, since no code changed.

### CFS revision: stock-take, register of gaps and a later text
- Plan: `docs/superpowers/plans/2026-12-10-cfs-revision.md`. The work so far reads and
  reports. Nothing under `src/` or `tests/` changed, and the baseline
  (`semantics/claude_fable_semantics.md`) was not edited.
- `semantics/audit/09_revision_stocktake/`: twelve reports, one reader each, on what the
  ledger and audits, the code, the notation probe, the first review, research clusters E
  and F and the book behind much of the theory show and do not show about the baseline
  (254 findings). A script checked their 171 quotations of the baseline and the book; none
  failed.
- `semantics/audit/10_revision_gap_register.md`: three registrars proposed 59 entries and
  one sceptic tried to refute each. Eight stood, all with corrections (G-01 to G-08);
  twelve were already in the ledger; sixteen are kept as choices of theory (T-01 to T-16),
  places where the baseline is deliberate and the book or the research notes would go
  elsewhere; twenty-three did not stand. The register has no amendment wording.
- The owner supplied a second text of the semantics.
  `semantics/audit/11_later_text_comparison.md` found it to be later than the baseline:
  363 of the baseline's 433 non-empty lines recur word for word, 70 are rewritten and 163
  lines are new or rewritten. It is now `semantics/claude_fable_semantics_later_text.md`
  (lines 13 to 882 are the supplied file byte for byte). The owner chose it as the text the
  revision starts from. It is not the baseline.
- Ledger (`semantics/spec/04_decision_brief.md`): section 8 added, with pointers to this
  material and five decisions, Y1 to Y5. Nothing is approved.
- Scripts: `workflows/revision_stocktake.js` and `workflows/revision_gaps.js`.
- Harness suite at the start of the revision: 459 passed, 2 failed (the two known failures
  in `tests/fable_harness/test_validate_repo.py`).
- Not done: the later text has not been audited, and neither the kernel nor any witness was
  run against it; the comparer lists thirteen problems it saw in passing. Each register
  verdict is one sceptic's judgement, and the planned completeness critic did not run.
  The four readings of the book were not checked independently. Later-line numbers in
  audits 10 and 11 were raised by 12 by script to match the file in the repository.

### Cluster F opened: the single reasoner's role in the discovery of truth
- Four research briefs (subtopics 28 to 31, cluster F) were added to `workflows/topics.json`
  at the project owner's request, and recorded in `docs/03_search_plan.md` (version 1.3)
  under a provisional question, RQ-F. The charter's research questions are unchanged.
- The briefs ask for evidence in both directions and are evidential content under
  `ADR-0006`: researchers and verifiers do not read `semantics/` or `src/fable_harness/`.
- `docs/01_protocol.md`: the front-matter template lists cluster `F`.
- Note 28 (reasoning alone and with others: experiments) written and verified: 50 sources,
  49 verified and 1 corrected; 8 claims reworded by the verifiers to match their sources.
- Note 29 (the individual in scientific discovery) written and verified: 50 sources, all
  verified; 3 claims reworded by the verifiers to match their sources.
- Note 30 (individual and community in theories of knowledge) written and verified: 50
  sources, all verified; 6 claims reworded by the verifiers to match their sources.
- Note 31 (is reason social in origin or constitution) written and verified: 49 sources,
  all verified; 5 claims reworded by the verifiers to match their sources.
- Cluster F is not yet merged into `bibliography/references.bib`, the evidence matrix or
  any chapter. In notes 29 to 31 the theses of many books come from reviews, abstracts and
  encyclopedia entries, not the full text; each such case is marked in the note's Sources.
- A fifth brief, subtopic 32 (fallibility and the creative process), was added to cluster F
  at the owner's request (`workflows/topics.json`; `docs/03_search_plan.md` version 1.4).
- Note 32 (fallibility and the creative process) written and verified: 60 sources, 59
  verified and 1 corrected; 6 claims reworded by the verifiers to match their sources. Six
  seed works were confirmed to exist but left uncited under the source cap, among them
  Popper's *Conjectures and Refutations* and Deutsch's *The Beginning of Infinity*; the
  note's Gaps section lists them.

### Two owner-supplied packages imported and verified
- `semantics/imports/` holds two packages produced by another LLM-assisted system outside
  this repository's pipeline: a research review of CFS against commit `d23ea42`, and a
  literature review on the social embedding of human understanding. They are not evidential
  content, and none of their references was merged into `bibliography/references.bib`
  (`semantics/imports/README.md`).
- `semantics/audit/08_imported_packages_verification.md` records nine LLM-assisted
  verification passes: per-claim verdicts, corrections, and what was not checked.
- `semantics/spec/04_decision_brief.md` (the decisions ledger) gained section 7 with twenty
  candidate additions, X1–X20. They have no options or recommendations yet and nothing in
  them is approved. `CLAUDE.md`, `README.md` and `semantics/README.md` now point to the ledger.

## 2026-12-08

### Verification kernel fixes after audit 05
LLM-assisted fixes to the verification kernel in `src/fable_harness/`, following
`semantics/audit/05_owner_additions_audit.md` (commits `dc9c517` to `409f825`).

**Fixed**
- L5-01 (in part): CFS-IR now rejects a relation entry for a component outside the edit's
  `repl`, which the kernel would have ignored. The other half of L5-01 (a `rel_replace` edit with
  empty `repl` stays accepted; three witnesses use it on purpose) is not fixed and goes to the
  decision brief.
- L6-01 / L8-01: the r5 section-8 deadline test uses a deterministic stepping clock instead of
  a 50 ms coin flip.
- L7-03: the finite (F1) fast path has an enumeration cap and honours the deadline, falling
  back to the Z3 stages.
- L7-01 and its verifier extension, L7-02, L4-12: rule `NC-F` (one factor at a time; approved
  by the owner on 2026-12-08), written into `semantics/spec/03_verification_kernel_and_witness_spec.md`
  section 4.3 with a pointer in `CFS-S01` of `semantics/spec/01_cfs_strengthening_proposals.md`,
  and implemented in both the Z3 and the finite evaluator. A brute-force reference evaluator in
  the test tree (`tests/fable_harness/nc_reference.py`, with the model families in
  `tests/fable_harness/nc_factor_models.py`) is written from the rule, not from the kernel; the
  reference, finite and Z3 paths agree on the fixed families and the random cases.
- L7-09: one non-circularity driver parameterised by the answer oracle replaces the two
  near-copies.
- L8-04: W4-01 derives the I/O tables from both organizations and has a mutant control; the
  W4-01 row of `tests/fable_harness/normative_coverage.json` now describes this.
- The README link check decodes percent-escapes.
- Small cleanups: the W4-01 manifest row, the spacing in `src/fable_harness/ir/organization.py`
  and an extra blank line in `tests/fable_harness/test_normative_coverage.py`.

**Two defects closed by `NC-F`** (found on 2026-12-08): (i) an edit that empties another part
of the model counted as an answer change, which defeated even the one-port circular account;
(ii) when the question is asked through labels, or a queried port's map is written as a value
table, the component that restates the answer was never recognised. Before the fix the kernel
certified 26 of the 36 circular variants; after it all 36 are refuted, while the genuine
two-factor family G stays certified.

**Test-suite result**: 388 passed, 2 failed (three consecutive full runs of
`tests/fable_harness`). The two failures are
`test_validate_repo.py::test_current_repo_passes_default_and_strict_notes` and
`test_validate_repo.py::test_cli_require_bib_and_require_synthesis_flags`. They assert the live
repository's warning count; their fix is draft pull request #1, which is not merged, by the
owner's decision. The suite is therefore not fully green.

**Not fixed**
- For the decision brief: empty-`repl` `rel_replace` and L6-02; whether "restating" is judged
  against the model's own baseline or the target's; hard or soft deadlines (`CFS-S12`); L4-01,
  L4-03, L4-04, L4-05/L4-06, L4-10, L5-03, L6-03, L7-06, L7-07, L7-08, L9-05; and the
  relation-stage items.
- For a later witness-suite plan: L8-03, L8-05, L8-06, L7-04, L8-09.
- The candidate strengthenings `CFS-S01` to `CFS-S12` remain unapproved; adopting `NC-F` amends
  the wording of `CFS-S01` only and does not approve it.

**Known limitations**
- The real-clock budgets in `tests/fable_harness/test_f1_finite_budget.py` are now 200 ms per
  call and 500 ms per loop times `FABLE_SLA_SCALE`; see the follow-up subsection below for the
  result of a loaded run.
- The finite-oracle decline-and-rerun path in `eval_noncircular` (the finite oracle declining
  and the check re-running on the Z3 driver from the start) has no dedicated test; it was
  checked only by reading against the pre-refactor code.
- `NC-F` judges "restating" against the target's baseline answer, so a standalone
  non-circularity call on a model that already fails question fidelity (A) at the baseline can
  miss a restating component; the full account check still refutes it through (A) and (F2).

#### Follow-up to the review of the kernel fixes (findings R-1 to R-3)
- Provenance: an independent LLM-assisted review of commits `cff6238..08c6610`, run on
  2026-12-08, raised three findings. The owner approved the three changes on 2026-12-08. Plan:
  `docs/superpowers/plans/2026-12-08-kernel-fixes-followup.md`. Commits: `8714325` (R-1),
  `72102cb` (R-2), and the commit that carries this subsection (R-3).
- R-1: spec 03 section 4.3 (rule `NC-F`) and the reference checker
  (`tests/fable_harness/nc_reference.py`) now use the connected-background reading: a clamp
  candidate is checked with every `subnetwork_background` component reachable from it through
  shared ports, directly or through other `subnetwork_background` components. The kernel is
  unchanged. Family B (4 fixed cases) and 60 random background models agree on the reference,
  finite and Z3 paths. The case `B-chain-frees` needs D's baseline answer to differ from E's,
  which is the spec's stated limit for a standalone non-circularity call.
- R-2: a queried E port that lies in no component (and has a port-map entry) is a query factor
  without components and is refuted under `NC-1` on both paths (`failed_clause="NC-1"`, empty
  `factor_comps` and `clamping_comps`). `strict_baseline` verdicts are unchanged; its existing
  warning `BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK` reports the case. No
  pre-existing test had such a port (396 `eval_noncircular` calls checked). Family O (3 cases,
  `orphan_port_cases()`) was added.
- R-3: the real-clock budgets scale with `FABLE_SLA_SCALE`. The stepping-clock deadline test,
  the enumeration cap and the stage and subset-count assertions are unchanged. Before the
  change, under 8 busy loops on this 4-CPU machine at `FABLE_SLA_SCALE=2.0`, every one of 5 runs
  of that file failed 2 or 3 of its 4 tests (`test_large_cluster_skips_finite_enumeration` and
  the `n=12` case of `test_verdict_is_the_same_on_both_sides_of_the_cap` in all five runs, the
  `n=13` case also in run 1). The default-path test
  `test_default_path_matches_expected_and_uses_finite_tables` now also asserts that the finite
  evaluator did not decline outright and that its closures answered at least one check. With the
  finite evaluator forced to decline, that test passed on all 27 fixed cases before the change
  and fails on all 27 after it.
- Agreement: the reference, finite and Z3 evaluators agree on the fixed families (27 cases), the
  background family (4 cases), the orphan-port cases (3 cases) and both random grids (40 random
  models and 60 random background models).
- Test-suite result: 459 passed and 2 failed. The two failures are the `test_validate_repo`
  tests `test_current_repo_passes_default_and_strict_notes` and
  `test_cli_require_bib_and_require_synthesis_flags`; they assert the live repository's warning
  count, and their fix is draft pull request #1, which the owner has decided not to merge. The
  suite is therefore not fully green. `test_f1_finite_budget.py` passed 10 of 10 runs unloaded
  at `FABLE_SLA_SCALE=2.0`.

**Known limitations**
- Spec 03's `strict_baseline` text names a check `len(V_aux) > 0` that the kernel has never made.
- The reference checker covers product (`QProd`) queries only.
- The real-clock half of the r5 deadline test only bounds the elapsed time, which is weaker than
  before the first plan.
- Loaded run after the change (5 runs, 8 busy loops, `FABLE_SLA_SCALE=4.0`, 4-CPU machine): all
  5 runs passed 4 of 4 tests. This is an observation on one machine, not a guarantee.

### Integrated report, research agenda and glossary (layer 4)
- `reports/Symbolic cognition across minds and machines.md`: the integrated synthesis (about
  17,400 words), written blind to `semantics/` and `src/fable_harness/` (ADR-0006). Three
  independent reviewers (framing and honesty, citation fidelity, argument and completeness)
  raised 81 issues, 34 of them major; a reviser applied them, 13 in a modified form where the
  proposed wording conflicted with the chapters or the matrix, and a final check corrected eight
  more claims. Record: `workflows/report_outcomes_2026-12-08.json`.
- `agenda/research_agenda.md`: 50 questions (Q-01 to Q-50; 44 open, 6 partly answered) under
  RQ1 to RQ6, with a top-ten priority list and a map of all 184 chapter open-question bullets.
  An adversarial check made five questions decidable, added missing counter-evidence and
  replies, and marked 12 preprint or non-peer-reviewed keys.
- `docs/02_glossary.md`: 100 terms plus 11 cross-references and an abbreviations table. An
  adversarial check added rival usages, challenges and linking inferences.

### Marked relation sections (ADR-0006, point 2)
- `workflows/relation.js` added one `## Relation to the semantics and harness (non-evidential)`
  section to each of the 14 chapters, the report and the agenda, after the evidential content
  was final. An independent checker reviewed each section and fixed 178 issues across the 16
  documents (fidelity to the baseline and the specs, symmetry, overclaiming, levels). Mechanical
  checks: no line changed outside the sections and the review logs, and no section cites a key
  its evidential part does not cite. Record: `workflows/relation_outcomes_2026-12-08.json`.

### Editorial pass on evidential errors surfaced by the relation stage
- The relation writers, who may not edit evidential text, reported errors in it. One bounded,
  blind pass (`workflows/editorial.js`, items E01 to E15 in
  `workflows/editorial_items_2026-12-08.json`) fixed them, each group checked by an independent
  agent, then a sync stage aligned the report, glossary, agenda, digests, matrix and notes, and a
  relation-aware stage updated six relation sections that relied on the old wording. Main
  corrections:
  - Sutter et al.: the non-linear alignment result assumes a network that solves the task and is
    an existence proof; with disjoint names the trained model still aligned and the random one
    did not. The report had said no alignment was found.
  - Counterfactual inference: adults meet four of the five diagnostics across separate studies;
    multi-step propagation has not been shown without an explicit procedure. Chapter 07 and the
    report had said all five were met.
  - Mystery Blocksworld figures cited to the zero-shot source; Fast Downward's result limited to
    the 600-instance sets; Wu's method 15 of 26 (record corrected); the infant
    approximate-number A row read consistently as a limit; cho2026learning described as a reply;
    the crows' trained depth, the Musso rules, the Hauser caveat, the yes/no-question status, the
    Kallini comparator and arrow-form Marr tags corrected.
- Record: `workflows/editorial_outcomes_2026-12-08.json`. Follow-up blind edits aligned note 11
  (findings 11 and 57) and chapter 09's CounterBench baseline (a trained-expert baseline).

### Known limitations of the review (recorded, not triaged again)
- Three round 2 items were not verified because safeguards stopped the note 08 verifier: S01
  (the rejoinder to the PKMzeta-knockout result), S06 (network-model critiques of Gallistel and
  King) and S08 (Raymond and Medina's independence from the other critics).
- Some sources were read only as abstracts or in another version: monti2012logic,
  monti2009boundaries, reverberi2009cortical, the sea-lion papers (the 1997 chapter unread),
  Leslie and Keeble 1987, Kamil and Jones 1999, Walcott 1973, Dayan 2009 and the Jiang et al.
  Figure S3 supplement; the Meewis et al. figures come from the thesis, not the published text.
  The aphasia status of the samson2004left and apperly2004frontal patients was not checked.
- Chapters run to about 10,000 to 16,000 words against 6,000 to 10,000-word targets, and the
  report to about 17,400 words; accepted as a deviation from the protocol's lengths.
- Remaining editorial items are listed in the residual fields of
  `workflows/residuals3_outcomes_2026-12-07.json` and `workflows/editorial_outcomes_2026-12-08.json`
  (for example: no verified source states that relevance has no agreed formal definition, so
  chapter 13 marks it as its own assessment).
- Issues found on the semantics and harness side during the relation stage are not fixed here;
  they are kept for the semantics area: the specs give Mystery Blocksworld as 0.16% vs 34.6%,
  which matches neither 1 and 210 of 600 nor PlanBench's 26 and 206; `evaluate_provenance` marks
  every induced transport undirected although CFS Part IV allows directed ones (no Audit 05
  finding); and specs 00, 02 and 03 contain stale statements about which code exists.

## 2026-12-07

### Review pipeline: gap round, evidence matrix, chapters and the honesty and verification pass
- Gap round: eight further notes (14 to 21) closing gaps the researchers reported
  (`workflows/research_gaps.json`, `workflows/gap_plan.json`).
- Evidence matrix (`bibliography/evidence_matrix.md`, domain sections E01 to E12 in
  `bibliography/evidence_matrix/`): 424 rows, 22 rated A, 257 B and 145 C; by status 35
  established, 147 replicated with caveats, 113 single studies, 118 contested and 11 failed
  replications.
- Chapters `review/00` to `review/13`, each drafted, reviewed through two adversarial lenses and
  digested (`review/digests/`).
- Honesty and verification pass (charter 4.2), in three rounds:
  - Round 1: the 182 residual concerns from the chapter stage, triaged into 75 items (R); new and
    re-checked records in the p90 files (105 records), 55 earlier records corrected or annotated.
  - Round 2: the 158 items round 1 left open, triaged into 35 (S); 45 new records in the p91
    files; eleven works cited under two keys merged (S21). S01, S06 and S08 were not completed
    (see Known limitations, 2026-12-08).
  - Round 3, the final round: 12 hand-triaged items (T01 to T12) that made statements consistent
    across chapters, the matrix and the notes (for example deduction without the language
    network, the meaning of "replicated", the Lampinen and Zhang results, the infant and sea-lion
    claims). Records were annotated in place. Record:
    `workflows/residuals3_outcomes_2026-12-07.json`.
  - Details of each round are in `bibliography/README.md` ("Honesty and verification pass").

### Marked relation sections and full citation grammar (ADR-0006)
- `docs/decisions/ADR-0006-marked-relation-sections.md` amends point 2 of ADR-0005 (free cross-referencing):
  - Evidential stages are blind to `semantics/` and `src/fable_harness/`.
  - CFS and harness material in `review/`, `reports/` and `agenda/` goes only in one section headed `## Relation to the semantics and harness (non-evidential)`. A separate stage writes it last and an independent checker reviews it.
  - The evidence matrix, digests and glossary never refer to CFS or the harness.
  - The project lead approved the design. `CLAUDE.md`, `README.md` and ADR-0005 now point to it.
- `scripts/validate_repo.py` changes:
  - New containment check (ADR-0006).
  - The citation gate now covers every citation pandoc renders: bare `@key`, `@{key}` and YAML `nocite`. It refuses `nocite: @*` and empty keys. This fixes Audit 05, finding L2-04.
  - Both checks use pandoc's parse (`pandoc -t json`) when pandoc is installed. Otherwise they fall back to an approximate scanner and print a warning; the new `--require-pandoc` flag turns that warning into an error. CI installs pandoc and uses the flag.
  - Two independent adversarial probes of a first, regex-only version found 16 bypasses and 11 false positives.
    - Bypasses included wrapped code spans, unclosed fences, YAML escapes, commented-out or setext headings, footnote definitions and tokens split across lines.
    - False positives included example lists, indented code, math, link titles and `pass@k`.
    - The pandoc-based version closes all of them except one false positive: "CFS" used for another term, such as continuous flash suppression. A writing convention in ADR-0006 and the prompts handles that one.
  - The tests are in `tests/fable_harness/test_validate_cfs_containment.py` (113 tests, including regressions for every probe finding).
- Workflow changes:
  - `workflows/evidence.js`, `chapters.js` and `report.js` now run blind.
  - New `workflows/relation.js` writes and checks the relation sections after the report.

### Audit 05 of the owner commits e47735c to 610d6a1 (`semantics/audit/`)
- Added `semantics/audit/05_owner_additions_audit.md`. The audit had nine read-only lanes: governance and CI; the validator rewrite; semantics research; audits and specs; CFS-IR; the Z3 compiler and role engine; the M2 kernel; tests and SLAs; and the interaction with the review pipeline. An independent adversarial verifier re-checked each lane. The audit reports 112 findings: 77 confirmed and 35 partly confirmed, none refuted. One is critical (L7-01: the finite NC++ path certifies a joint factor that the Z3 path refutes) and 28 are major. The verifiers found 22 further issues. Each finding has a proposed fix.
- Added the auditors' reproduction scripts in `semantics/audit/05_repro/` with a README.
- Sandbox paths quoted from the audited documents are shortened in the audit.

### Verified bibliography (`bibliography/`, `scripts/build_bib.py`)
- Built `bibliography/references.bib` with `scripts/build_bib.py` from 2,578 verification records (2,078 entries; not_found records excluded). It was re-checked against Crossref with `scripts/verify_bib.py`, then audited independently. See `bibliography/README.md`.
- `scripts/build_bib.py` now refuses to write the bibliography when a record has an unknown verification status (found by the Audit 05 L2 verifier).
- The bibliography commit broke two live-repository assertions in `tests/fable_harness/test_validate_repo.py` (Audit 05 L1-06, L2-02). The fix is on branch `claude/fix-validator-live-repo-tests` (draft PR #1).

## 2026-12-06

### Track 1 Hardening: Kernel, Solver, Query, CI, Telemetry & Normative Coverage Gate (`src/fable_harness/`, `tests/fable_harness/`, `scripts/validate_repo.py`, CI & docs)
- Implemented Track 1 (Corrected Option A) engineering, solver, query, CI, telemetry, and documentation remediations while keeping `semantics/claude_fable_semantics.md`, `semantics/research/symbolic_languages_for_fable_harness.md`, `semantics/spec/00_–03_*.md` (Track-2 §5 human checkboxes unchecked), and `semantics/audit/04_build_proposal_audit.md` byte-for-byte frozen:
  - `(F1)` portfolio, `finite_eval.py`, & `check_account`: transitive `_sub_bg_groups` / `_intersecting_sub_bg` closure (`BUG-01`, `BUG-02`), safe `extract_minimal_failing_subset` pass guard, `fold_forward_valid` Stage 1 guard + separate Stage 4 `|U| >= 3` forward checking (`BUG-03`), `strict_baseline` cluster coupling & `|Gamma| == 1` fix (`BUG-04`/`05`), interleaved forward/backward cardinality sweeps (`BUG-06`), `"exposure_complete": True` telemetry (`BUG-07`), component validation, and clean `ExposureDefect` / timeout handling (`[F-10]`).
  - `NC++`, `Q*`, & `_find_queried_e_ports`: evaluate `Ans_{E|{k},i}` / `Ans_{E|Gamma,i}` in `NC++` (`[F-02.2]`, `[F-03]`), enforce non-empty fibre in `QId(identified_bool)` (`[F-04]`) and state-port fidelity in `QId(fibre)` (`[F-04b]`), add `QPurposeAR` conditioned factorization & port checks, enforce `QObs` step invariance without mutating `QObs`'s JSON schema, fix `QRule` coarsened anchors / background inclusion / `s_unmap` (`[F-05]`), enforce `flt1 != flt2` in `QProd(partition_map)`, and isolate per-port `pi_def` constraints with `value_map` union in `_find_queried_e_ports` (`[F-06]`).
  - Solver state, compiler, `algebra_checks.py`, `ir/`, & budgets: `try...finally` `push()/pop()` + aborted-cache guards + slice cap removal + `AlgebraicNumRef` handling (`[F-07]`, `[F-08]`, `BUG-10`), exact loop/call budget enforcement removing `max(100, ...)` clamps (`BUG-08`), `TupleSort` symbol collision avoidance & Euclidean `mod` (`z3_compiler.py`), canonical `GroundReal`/`GroundBitSet` `value_map` keys (`BUG-09`), `TimeoutError` propagation & `EditCompositeTag` cylinder checks (`algebra_checks.py`), and schema-preserving runtime validators / `allow_nan=False` / `(FS)` tightening (`ir/`, `schema_adapters.py`).
  - Tooling, CI, telemetry, validator, docs, & normative coverage gate: portable `Makefile` probing, pinned `constraints-harness.txt`, `.gitignore` (`.agents/`, `uv.lock`), CI `test-harness` job (`.github/workflows/validate.yml` with `FABLE_SLA_SCALE=2.0` + `B118` artifact upload), `sla_telemetry.py` + `conftest.py` (`FABLE_SLA_SCALE=1.0` default + `B118` Python/deps/OS/CPU telemetry across all 39 SLA checks), hardened stdlib-only `scripts/validate_repo.py` (`--require-bib`, `--require-synthesis`, `.rglob("*.md")`, conditional synthesis-without-bib check, multiline/nested `parse_bib`), M1/M2-scoped doc qualifiers (`README.md`, `CHANGELOG.md`, `semantics/README.md`), and CI-enforced 63-row `W1–W6` `tests/fable_harness/normative_coverage.json` (`test_normative_coverage.py`, `test_validate_repo.py`, `test_sla_telemetry.py`, and Track-1 regression suites alongside the `65 baseline M1/M2 tests + Track-1 regression & CI coverage suites`).

### Milestone M2: Hybrid (F1) Portfolio, (F2)/(A)/NC++/NonVacuous Kernel, and M1/M2-Scoped Witness Coverage (36/45 W1–W5 rows + M2 W4-09) (`src/fable_harness/kernel/`, `tests/fable_harness/`)
- Completed M1/M2-scoped baseline of the Slice 1 symbolic verification harness (`65 baseline M1/M2 tests` passing with per-test SLAs met prior to Track-1 regression & CI coverage suites; `make validate` `0` errors):
  - `src/fable_harness/kernel/`: 4-stage hybrid `(F1)` verification portfolio (`f1_portfolio.py`: component-exposure gate, folded forward sweep, independent cluster decomposition, BFS `|U| <= 2`, selector-folded finite MBQI & `QF_LRA` Maximal-Grow CEGAR + `qe` projection, minimal failing subset shrinking), exact relational hash-join fast path for small discrete `ExtRel`/`FullRel` models (`finite_eval.py`, including `ExprConst` maps and `try_finite_query_fidelity`), whole-target `(F2)` & `tau` monoid homomorphism with `(F1)` whole-target short-circuiting, query pushforward & pullback factorization `(A)`, `QRange_C(t)`, `NC++` (`CFS-S01`) vs. `strict_baseline`, `NonVacuous`, and orchestrator `check_account` (`f2_a_nc_nv.py`), plus shared-context prefixing, projection caching, and non-BV `push()/pop()` solver reuse (`z3_compiler.py`, `algebra_checks.py`, `roles.py`).
  - `semantics/spec/03_verification_kernel_and_witness_spec.md`: documented the `W3-01a` `NC (strict / NC++) = True / False` expectation under `CFS-S01` (`NC++` rejects constant auxiliary dummy ports).
  - `tests/fable_harness/`: M1/M2 exit gates and implemented `W1–W5` subset (`36/45` `W1–W5` rows + M2 `(F1)` slice of `W4-09`; `65 baseline M1/M2 tests` across `test_schema_compat.py`, `test_ir_and_algebra.py`, `test_w1_deriv10.py`, `test_w2_grouping.py`, `test_w3_nonaccounts.py`, `test_w4_kernel.py`, `test_w5_part7.py`, with `conftest.py` flushing cross-test Z3 finalizers).
- **Pending:** Milestones M3–M5 (`kinds_equiv.py`, `clingo_support.py`, `clingo_receipts.py`, `mcp/{server,handles,metamorphic}.py`), M3 rows (`W1-05a`, `W1-05b`, `W1-07a`, `W1-07b`, `W1-08`, `W4-02`, `W4-03`, `W4-04`, `W4-05`), M3 `W4-09` sub-benchmarks (`(S)` cache, `(K)`, `≡_ℓ`), and all `18` `W6` rows (`W6-T01`–`W6-T12`, `W6-AttA`–`W6-AttE`, `W6-Meta`).

### Milestone M1: `CFS-IR` v1.0, Z3 Compiler, Role Engine, and Exit Gates (`src/fable_harness/`, `tests/fable_harness/`)
- Implemented Milestone M1 of the Slice 1 symbolic verification harness (`pyproject.toml`, `Makefile` `test-harness` target, `.gitignore`; `semantics/claude_fable_semantics.md` and `semantics/research/symbolic_languages_for_fable_harness.md` preserved byte-for-byte unchanged):
  - `src/fable_harness/ir/`: `CFS-IR` v1.0 strict schemas (`base.py`, `errors.py`, `sorts.py`, `expr_dag.py`, `builders.py`, `organization.py`, `question.py`, `transport.py`, `primitives.py`, `criticism.py`, `verdicts.py`), all 12 MCP tool schemas and phase schedule (`mcp_schemas.py`), and JSON Schema Draft `2020-12` / `sha256:` handle adapters (`schema_adapters.py`).
  - `src/fable_harness/kernel/`: isolated-context multi-sorted Z3 compiler (`z3_compiler.py`), domain/Kleene/cylinder/reporting/exposure checks (`algebra_checks.py`), and `projections_equal`, interventional `derive_roles`, and `infer_respect` (`roles.py`) supporting `strengthened_v1` and `strict_baseline`.
  - `tests/fable_harness/`: all three Milestone M1 exit gates and property/unit tests passing via `make test-harness` (`38 passed`, `0 failed` across `test_schema_compat.py`, `test_w1_deriv10.py`, `test_w5_part7.py`, and `test_ir_and_algebra.py`).
- **Pending:** Milestones M2–M5 (`f1_portfolio.py`, `f2_a_nc_nv.py`, `kinds_equiv.py`, `clingo_support.py`, `clingo_receipts.py`, `mcp/` server/handles/metamorphic, and Suites `W2`–`W4` / `W6`).
- Updated `README.md`, `semantics/README.md`, and `CHANGELOG.md`.

## 2026-12-05

### Slice 1 Build Proposal, Formal Specification Suite, and Two-Lens Audit (`semantics/spec/`, `semantics/audit/`)
- Added normative, pre-coding Slice 1 specification suite (zero production `.py` packages created inside the repository; `semantics/claude_fable_semantics.md` and `semantics/research/symbolic_languages_for_fable_harness.md` preserved byte-for-byte unchanged):
  - `semantics/spec/00_build_proposal_overview.md`: Executive architectural blueprint (`Python 3.12.16 + z3-solver 5.5.0.0 + clingo 5.8.3 + pydantic 2.14.4 + jsonschema 4.26.0`), Slice 1 (Gaps 1, 2, 5) vs. Slice 2 (Gaps 3, 4) vs. external `Θ`/`𝒩` boundary, proposed target package layout (`NOT YET BUILT`), research-to-spec decision table, M1–M5 build milestones & SLAs, and 8-item human audit decision checklist.
  - `semantics/spec/01_cfs_strengthening_proposals.md`: Reconciles all 18 Track R1–R3 findings into 12 canonical proposals (`CFS-S01`–`CFS-S12` across Tiers 1–3) with exact CFS loci/lines, proof/Z3 witness citations, and `strengthened_v1` vs. `strict_baseline` mode contracts.
  - `semantics/spec/02_cfs_ir_and_driver_protocol_spec.md`: Normative `CFS-IR` v1.0 type grammar (`I-01`–`I-08` strict JSON-Schema invariants, `ExprDAG_FlatSSA` zero-`eval()`, external `ThetaInterface`/`NormativeInterface`, `VerdictEnvelope`) and 12-tool MCP driver protocol (`sha256:` handles, `ReplayLogEntry`, phase-active filtering `<= 9 < 16` unions/turn).
  - `semantics/spec/03_verification_kernel_and_witness_spec.md`: Normative Z3 `5.5.0` / Clingo `5.8.3` verification kernel (`derive_roles`, 4-stage hybrid `(F1)` portfolio, `NC++`, `(K)`/`≡_ℓ`, `(S)`/`(H1)–(H3)` guard, open-world `(K2)/(K3)` receipts, complexity envelope) and golden witness / Part XV refutation workbench (`Suites W1–W6`).
- Audited the full specification suite across two adversarial lenses in `semantics/audit/04_build_proposal_audit.md` and updated indexes in `semantics/README.md`, `README.md`, and `CHANGELOG.md`.

### Gaps 1, 2, and 5 Research Agenda & Empirical Reports (`semantics/research/`)
- Added `semantics/research/00_gaps_1_2_5_research_agenda.md` defining Tracks R1–R3 and spec-readiness gates `G1–G4`.
- Added verified empirical & formal reports backed by 47 source verification records (`14 + 23 + 10`) in `semantics/research/verification/` and reproducible scratch-lab benchmarks:
  - `semantics/research/01_cfs_ir_and_llm_protocol.md` (`CS1–CS7`, schema compatibility probes, collider-bias discovery, `300/300` relabelling pass).
  - `semantics/research/02_solver_algorithms_z3_clingo.md` (`R2-S1–R2-S5`, `Theorem CA-1..CA-3` SCM separation, `Theorem NC-1`, `Theorem K-1`, `Lemma S-1` caching, `Theorem C-1..C-3` refuting `E`-only separator injectivity).
  - `semantics/research/03_witnesses_and_part_xv_workbench.md` (`S-NC1`, `S-D1`, `S-D11`, `S-D10`, `S-I2/S-CT2`, `S-AttE`, Derivation 10 `{0..5}`, Part V–VII witnesses, 12/12 Part XV theorem & hypothesis-drop checks, Attacks A–E).

### Governance & Mission Alignment (`ADR-0005`)
- Added `docs/decisions/ADR-0005-semantics-and-harness-mission.md` establishing the twin mission (strengthening/stress-testing CFS and building an LLM-driven symbolic harness) and repealing `ADR-0004`'s cross-reference firewall in favour of evidential hygiene (`ADR-0002` bibliography separation preserved).
- Updated `docs/00_research_charter.md` (`v1.1`), `CLAUDE.md`, `docs/decisions/ADR-0001-theoretical-scope-and-exclusions.md`, `docs/decisions/ADR-0004-semantics-area.md` (marked `superseded by ADR-0005`), and `scripts/validate_repo.py` (removed `FIREWALL_RE` ban; added `semantics/research/verification/*.json` validation and `semantics/spec/` front-matter coverage).

### Semantics area (initial import and Google Doc audits)
- New top-level `semantics/`, firewalled from the review layers by ADR-0004
  (`docs/decisions/ADR-0004-semantics-area.md`): nothing in it may be cited from
  `review/`, `reports/` or `agenda/`, and the semantics must not steer the review.
- Imported the Claude Fable Semantics (`semantics/claude_fable_semantics.md`; user-supplied
  revision, body unchanged) and the owner-supplied Google Doc "Symbolic Languages for
  Fable Harness" (`semantics/research/symbolic_languages_for_fable_harness.md`; mechanical
  export cleanup by `semantics/research/clean_gdoc_export.py`).
- Verified LLM-assisted audits of the Google Doc in `semantics/audit/` (synthesized in
  `00_audit_summary.md`):
  - `01_fidelity_to_semantics.md`: 3 critical, 12 major (M12 noted as arguable rather than
    settled), 15 minor findings against the semantics.
  - `02_citations_and_tool_claims.md`: 126 Works cited audited (97 verified, 8 verified
    [bot wall], 10 corrected, 11 unsupported, 0 not found, 0 dead links) plus benchmark
    and tool-capability verification.
  - `03_repo_crosswalk.md`: one-way crosswalk across 21 verified notes and 2,578
    verification records (2/126 citation overlap; 80 verified/corrected keys mapped in
    6 areas plus tooling).
- `scripts/validate_repo.py`: checks front matter in `semantics/` and fails if a review,
  report or agenda file refers to `semantics/`.
- `CLAUDE.md`: "Semantics firewall" and `make validate` semantics/firewall coverage added.

### Research pass 1 (layer 1)
- Notes for all 13 subtopics in `research_notes/Symbolic cognition across minds and machines/`
  (about 8,000–13,500 words each).
- 1,625 citation records checked by independent verifiers
  (`bibliography/verification/`): 1,585 verified, 37 corrected, 2 unverifiable, 1 not
  found (removed). Claim fidelity: 1,356 supported, 223 partially supported and
  rewritten, 7 misrepresented and rewritten, 39 routine background citations not checked.
- Researcher-reported gaps collected in `workflows/research_gaps.json` for the
  gap-analysis round (`workflows/gap.js`).

### Added
- Research charter, protocol, search plan and chapter map (`docs/`).
- Agent instructions (`CLAUDE.md`, `AGENTS.md`).
- Decision records ADR-0001 (scope, exclusions, honesty clause), ADR-0002 (layered
  provenance and citation verification), ADR-0003 (Marr-level and evidence tagging).
- Topic briefs for 13 subtopics (`workflows/topics.json`) and the research workflow
  (`workflows/research.js`).
- Validation scripts (`scripts/validate_repo.py`, `scripts/verify_bib.py`), `Makefile`,
  CI workflow.
