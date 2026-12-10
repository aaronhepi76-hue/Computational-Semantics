---
title: "Revision stock-take 01: the decisions ledger, the semantics audits and the specs"
created: 2026-12-10
status: draft
method: "LLM-assisted. One reader, not independently checked. Read the baseline in full, the ledger, the semantics README, audits 00, 06, 07 and 08 in full, the opening and cited findings of audit 05, the summaries of audits 01 to 04, specs 00 (decisions) and 01 in full, specs 02 and 03 and research 00 to 03 by headings and stated results, and the two package START_HERE files; the rest of the packages, the code, the tests and the reproduction scripts were not read."
baseline: "semantics/claude_fable_semantics.md (not edited)"
sources:
  - semantics/claude_fable_semantics.md
  - semantics/spec/04_decision_brief.md
  - semantics/README.md
  - semantics/audit/00_audit_summary.md
  - semantics/audit/01_fidelity_to_semantics.md
  - semantics/audit/04_build_proposal_audit.md
  - semantics/audit/05_owner_additions_audit.md
  - semantics/audit/06_reader_guide_comparison_and_kernel_check.md
  - semantics/audit/07_kernel_followup_fidelity_and_clamp.md
  - semantics/audit/08_imported_packages_verification.md
  - semantics/spec/00_build_proposal_overview.md
  - semantics/spec/01_cfs_strengthening_proposals.md
  - semantics/spec/02_cfs_ir_and_driver_protocol_spec.md
  - semantics/spec/03_verification_kernel_and_witness_spec.md
  - semantics/research/00_gaps_1_2_5_research_agenda.md
  - semantics/research/01_cfs_ir_and_llm_protocol.md
  - semantics/research/02_solver_algorithms_z3_clingo.md
  - semantics/research/03_witnesses_and_part_xv_workbench.md
  - semantics/imports/2026-12-10_cfs_research_review/START_HERE.md
  - semantics/imports/2026-12-10_social_embedding_of_understanding/START_HERE.md
layer: semantics (audit; revision stock-take; see ADR-0005)
---

# Revision stock-take 01: the decisions ledger, the semantics audits and the specs

Nothing in this file edits the baseline, a spec, the kernel or the tests, and nothing in it is approved.

Terms. The baseline is `semantics/claude_fable_semantics.md`; line N is a line of it. The ledger is `semantics/spec/04_decision_brief.md` (ids A1 to A17, B1 to B12, C1 to C10, X1 to X20). CFS-S01 to CFS-S12 are spec 01's candidate strengthenings. Ids such as L4-01 are audit 05 findings; L1 to L6, CP-L1 to CP-L6 and K1 to K3 are audit 06's. R1 and R2 are audit 07's two readings of component fidelity: a set U of active parts checked alone (R1), or joined with the declared background it touches (R2). strict_baseline and strengthened_v1 are the kernel's two modes. Package 1 is the imported review of CFS; package 2 the imported review of the social embedding of understanding. Marr levels are not at issue here, and nothing here concerns the baseline's grain index.

## 1. What was read, and what was not

Read in full: the baseline (785 lines, in three parts); the ledger; `semantics/README.md`; audits 00, 06, 07 and 08; spec 00 section 5 (its eight decisions); spec 01. From audit 05: lines 1 to 180 (counts, lane verdicts, critical finding L7-01) and, by line, the findings the ledger cites: L3-04, L3-05, L3-06, L3-10, L4-01 to L4-15, L5-01, L5-03, L7-02, with the opening lines of L6-02 to L6-04, L7-06 to L7-08 and L9-05. Audits 01 to 04: summaries only (audit 00 for 01 to 03; audit 04's verdict), plus audit 01's m9 and C3 passages. Specs 02 and 03: headings, plus spec 02 line 455. Research 00 to 03: headings, headline findings, research 03 sections 1, 5 and 7, research 01 section 7 and research 00 section 5.3. The packages: the two START_HERE files; audit 08 for the rest.

Not read: the code, the tests, the reproduction scripts, the notation probe, the bodies of audits 01 to 04 and specs 02 and 03, most minor and info findings of audit 05, and every other package file. Nothing was run.

## 2. What it shows

**LA-1. The baseline's non-circularity clause rejects p because p as written; strict_baseline does not implement it.** Line 325 has a structural sentence (the target's answer may not appear as an unanalysed boundary input or as a component) and an existential block-removal clause. strict_baseline keeps only the second and certifies p because p and the bell beside the tide (audit 05 L4-01, confirmed and reproduced; L4-13 traces the reduced reading to audit 01 C2). Research 02's Theorem NC-1 therefore refutes a reduced reading, not the baseline; audit 08 pass 2 adds that strict_baseline also takes reading R2. The structural sentence has no decision procedure; spec 01 calls CFS-S01 a soundness repair, which audit 05 calls a misframing.

Baseline line 343: "packaging a genuine dependence that answers a different question beside it does not repair this (the bell does not explain the tide)."

**LA-2. The baseline is silent on whether component fidelity for two or more parts includes declared background.** Line 307 settles single parts; line 299 attaches the background clause to E|Γ; for larger sets the text says nothing (audit 07 §2; confidence high for the mechanism, medium for no spec defect, since that rests on R2). Both specs take R2 unannounced, and all nine fidelity failures audit 07 traced in mirror encodings follow from R2 plus input parts placed in subnetwork background.

Baseline line 299: "with any declared background held fixed"

**LA-3. The word restates at line 343 does not settle two kinds of case.** CFS-S01's clamp test rejects case 2d, which line 325's existential clause accepts, whenever the target's answer is the whole codomain; audit 07 §3 calls this a spec defect (confidence medium; two diagnostics over 46 cases, no proof). Exempting whole-codomain answers outright would admit a restater (check j1, written by the judging pass, not checked by a second agent) that lines 343 and 664 reject. Whether line 343 covers case 3B-1, a multi-element answer a part reproduces only with declared background, audit 07 calls undetermined: it turns on the owner's intent.

**LA-4. The baseline points two ways on a missing scope.** Line 650 makes the verdict unsettled when a declared input is missing; lines 327 and 345 make a silent exclusion fail non-vacuity (audit 06 K1, partly: the kernel never answers unsettled; the baseline does not settle which line governs). Audit 06 L6 adds that boundary and continuity are both declared indices, not truth-apt (lines 53, 652), and declared inputs (line 650); CP-L6 asks how the two relate.

Baseline line 650: "where the input is missing, the verdict is unsettled and the semantics says so rather than choosing the input from the verdict wanted."

**LA-5. A part whose behaviour was never stated is not a baseline notion.** The interpretation supplies every relation (line 113 onward); line 127 gives the full relation only to a deleted part. Audit 06 K2 (core confirmed) traced the probe's non-circularity failures to unstated parts written as the full relation, a defect of the harness format, outside line 650.

**LA-6. The baseline's query is general and its list of question kinds open.** Line 180 allows any set-theoretic operation on D, its solutions and its component structure; line 190's five kinds are not said to be exhaustive. The IR's closed five-kind union is an undeclared narrowing (audit 06 K3, partly, settled by reading).

**LA-7. Question fidelity is scoped in the baseline; the kernel's test is stricter.** Line 232 defines the state map on the stated scope. CFS-S05's iff is false: full-domain factorization is sufficient, not necessary, and over-rejects a faithful-sensor case in both modes (audit 05 L4-04, confirmed and reproduced).

**LA-8. Line 140's masking clause, read as written, finds a dependence CFS-S04 misses.** On the Collider Trap (up = u XOR v, no edit setting v) interventional masking reports no dependence of up on u; a brute force of the baseline's prose finds it (audit 05 L4-03, confirmed; spec 01's claim of full exactness is false). Track R1 had called line 140's holding of a port ambiguous between slicing and intervention (research 01 section 7, CS3); the text does not say how a port is held when no admitted edit sets it.

**LA-9. Lines 137 to 138 compare (a,b) with (1,b), but line 180 guarantees only (1,b0) in the contract** (research 01 CS2; part of CFS-S04).

**LA-10. Kind is an equivalence only with invertible translations, which line 158 already implies; the Derivation 1 corollary lacks replacement alignment.** Theorem K-1 (research 02) shows non-bijective value translations break symmetry. Audit 08 pass 1 calls package 1's kinds defect a misreading or at most a wording gap, since line 695 already assumes a bijection. The real gap (research 03 S-D1, witness t09) is that line 695's hypotheses do not force an edit to replace j exactly when its image replaces k, nor matching port-setting targets.

Baseline line 158: "signatures and the correspondences between them form a category, and a kind is an isomorphism class in it."

**LA-11. Derivation 11's conditions are not all stated where the category is asserted.** Scope inclusion is in the hypothesis at line 775 but not in line 234's category sentence (audit 08 §3.1). Research 03 S-D11 (witness t12) gives a composite that fails when background touches the exposed ports; nobody has analysed empty anchors (audit 08 §7). Audit 08 calls composition a silence that CFS-S03 repairs, pending A7.

**LA-12. (I2) at line 421 is the one literal defect in the baseline as worded, and it is degenerate**: with no admitted states, a nonempty reading space and an empty feature space, no total f̄ exists (research 03 S-I2, witness t03; audit 08 pass 1, confirmed).

**LA-13. (CT2) and (T2) are not refuted.** With an empty task domain (CT2) holds trivially; witness t07 is an edge case; only spec 03's rejection rule would break the equivalence (audit 05 L4-09, partly). The metric and Lipschitz clauses CFS-S09 adds are implied by line 462.

**LA-14. Whether padding a contract trivializes question-finding is open.** Research 03 (S-AttE) found that appending an unexercised edit yields a new contract-content. CFS-S07's gate cannot fire on padding of a non-vacuous contract (audit 05 L4-08, confirmed). The verifier and package 1 both suggest Build's nontriviality condition (line 510) may already exclude it; nobody has tested this (X4).

**LA-15. Several relation names in the baseline's displays have no definition.** Audit 01 m9 had already said Lic, Scope and Live are undefined and must be taken as supplied; ledger X11 names only ProducesVia and Lic. My search by operator name gives:

| Name | Used at | Where defined |
|---|---|---|
| ProducesVia | 553 | Nowhere; its arity differs from ProducedBy's |
| Result | 552 | Nowhere; Δ is not typed in (P) or (EK) |
| Lic, Scope, Live | 495 | Nowhere; Scope_s(u) is not the scope of a contract (Part III); line 498 glosses withdrawal as removing a license |
| Prem | 492, 495 | Glossed as essential premises; essential is undefined |
| Enable | 628, 631 | Nowhere; line 637 restricts χ only |
| Attempt | 522, 525 | One-clause gloss at 522; use is defined for reasons (line 490), not contents |
| Exec | 584 | Not defined; plausibly a Θ input (line 645), unstated |
| Prod | 268 | Line 271 |
| ProducedBy | 541 | Line 544 |
| CreativeCriticalEpisode | 550 | Line 532 in prose; connected to its inquiry is undefined |
| Faithful, Dir, Rep, Org | 258 to 281 | Line 232 and Part V; lines 258 to 261; (R); Θ (lines 281, 645) |
| Usable, Can, CanAdv, Use, RetReal, UU, UC, RC | 495, 584 to 637 | Each by its own display |

Baseline line 544: "\(\operatorname{ProducedBy}\) holds when an active route (Part IX) runs from \(\Delta\) to the repair"

**LA-16. Audit 06 found five loose spots, each phrased as a candidate proposal (CP-L1 to CP-L5).** L1 (real): (R) at lines 265 and 268 is faithful on c's contract, Part V on a contract of the source organization, and no rule links them. L2 (partly): line 559's lineage history is a record of comparisons, while H at line 240 is a set of edit–boundary pairs. L3 (partly): nothing fixes line 607's population before Derivation 3 is applied, unlike scopes (lines 200, 252). L4 (partly): line 288 names no transport or contract, and line 719 glosses C against line 198. L5 (real): line 490 requires recodings to reach the same transition while line 472 expects them to differ in tractability. Audit 06 checked spec 01 for these by keyword only.

Baseline line 559: "The history of that selection is the record of comparisons among the variants, not of changes applied to one transport."

**LA-17. Two wording points came out of audit 06's comparison with the reader's guide.** Line 597 invites reading (CT4) as defining possibility, though line 600 states an inclusion (D6, partly). Line 508's retained capability is not said to mean Can (D5, partly). Neither is in the ledger.

**LA-18. The contrast classes of a standard need not cover the contract** (lines 359 to 365; research 01 CS6; CFS-S08). An unflagged remainder can hide failing pairs. Line 365 already makes a graded claim a claim at a new index, so this is a silence.

**LA-19. Narrowing after failure is handled by the baseline (lines 198, 200, 557); spec 02 section 2.7.2 falls short**, letting a swapped-out failing pair keep its id (audit 05 L5-03, partly; the verifier puts the gap in the spec).

**LA-20. The research tracks' verified results were qualified later, but no qualification refutes a baseline theorem.** Research 03 reported all twelve Part XV results model-checked with hypothesis drops, all assertions passing (sections 1, 5). Later: the research files self-labelled verified and their scripts are outside the repository (audit 05 lane L3, L3-02, L3-03); research 03's row 1 is incomplete and W6-T01's value wrong (L4-07); W1-02a/b pair one track's contract with another's outputs (L4-05); CA-2's abstraction half is unchecked though plausibly true (L3-06, partly); the exact FPT bound is misattributed (L3-04, partly); the complexity table mislabels a row (L3-05); audit 04's full pass cannot be relied on (L4-06). NC-1, S04's exactness and S05's iff fall as in LA-1, LA-7 and LA-8.

**LA-21. Audit 08 distils from the packages proposals about the reasoner's setting, several partly in the baseline already.** X9: targets and transports are defined only between organizations (line 256), so informal requirements have no place; pass 3 calls this the one real gap among package 1's missing parts and rejects method-choice expertise and interactive reasoning as missing. X7: record who wrote an account's evaluator and keep evaluator ids after failure (partly A13). X12: layered provenance with institutional authorization, in tension with line 89 unless modelled as Lic; pass 4 calls it new, pass 9 finds four of five kinds already present. X13: joint commitment as more than members' states. X14: receipts sharing a source counted once, inert without a counting rule (pass 9). X15: record which rival each added job rules out; line 409 partly answers it. X16: a mechanistic justification for Θ. X19: claims resting on package 1's books are unchecked, and package 2's claim that this repository verified one of them is refuted (§4.5).

Baseline line 89: "Whether a transport is faithful on a contract is independent of whether anyone accepts it."

**LA-22. On the individual reasoner, audit 08 pass 9 is balanced.** At the verifier's strength, individual inference, memory and perception remain active constraints; some error correction and shared meaning arise in exchange and institutions only under conditions; nothing verified shows the individual redundant (§4.5; rows C09 to C12, L02, L03, S13, R7.2). Several rows rest on abstracts or secondary descriptions; C10 is one study.

## 3. What it does not show

- No audit read here refutes a theorem line 679 lists, under its stated assumptions. The (I2) defect is degenerate; the kinds and composition findings are wording gaps or silences.
- Audit 07's diagnostics D-proper and D-touch are instruments, not proposals; no proof exists that a touch-based clamp rule is sound (audit 07 §6).
- The readings of lines 299 and 343 cannot be settled by experiment (audit 07 §6).
- Audit 06 K1 varied only the scope among line 650's inputs; its spec 01 coverage search was by keyword.
- Derivation 11's empty-anchor case is unanalysed, and no proof or full counterexample under a single reading exists (audit 08 §7).
- Whether Build already excludes padded contracts is untested.
- Audit 05's findings had an adversarial verifier per lane; audits 06 and 07 a re-running judge; audit 08's nine passes did not check each other, and many package claims were checked only against abstracts. None has been reviewed by the owner.
- The track scripts live outside the repository; their labels cannot be rechecked from the tree, and I did not try.
- LA-15's table is my own operator-name search, unchecked; terms not written as operators (line 508's nontrivial use respect, line 490's operative deliberative rule) were not catalogued.
- Package 2 omits failed replications of language effects and a published challenge to the collective-intelligence factor (audit 08 §4.2, §4.3); any use for the baseline inherits these limits.

## 4. Bearing on the baseline

| Finding | Baseline location | Relation | Kind of change it points to |
|---|---|---|---|
| LA-1 | Line 325 (E); lines 343, 664 | supports the text as written | the owner's intent decides |
| LA-2 | Lines 299, 307 (F1), 379 (S) | the text is silent | the owner's intent decides |
| LA-3 | Lines 343, 325 | the text uses a term it does not define | define a term |
| LA-4 | Line 650 against 327, 345; lines 53, 652 | the text says something different | clarify wording |
| LA-5 | Lines 113, 127, 433 | no bearing | none |
| LA-6 | Lines 180 (Q), 190 | supports the text as written | none |
| LA-7 | Lines 232, 320 (A) | supports the text as written | none |
| LA-8 | Line 140 | the text uses a term it does not define | clarify wording |
| LA-9 | Lines 137 to 138 against 180 | the text is silent | add a condition |
| LA-10 | Lines 152 to 158 (K); line 695 | the text claims more than this supports | add a condition |
| LA-11 | Lines 234, 775 | the text is silent | add a condition |
| LA-12 | Line 421 (I2) | challenges the text | add a condition |
| LA-13 | Lines 462 (T2), 584 to 589 (CT1), (CT2) | supports the text as written | none |
| LA-14 | Lines 510, 525 (G); 677; 727 to 729 | the text is silent | the owner's intent decides |
| LA-15 | Lines 495 (K2); 552 to 553 (EK); 628, 631 (U1), (U2); 522; 584 | the text uses a term it does not define | define a term |
| LA-16 L1 | Lines 265, 268 (R) | the text is silent | clarify wording |
| LA-16 L2 | Line 559 against 240 | the text says something different | clarify wording |
| LA-16 L3 | Line 607 against 200, 252 | the text is silent | add a condition |
| LA-16 L4 | Line 288; 719 against 198 | the text says something different | clarify wording |
| LA-16 L5 | Line 490 against 472 | the text says something different | the owner's intent decides |
| LA-17 | Lines 597, 600 (CT4); 508 | the text uses a term it does not define | clarify wording |
| LA-18 | Lines 359 to 365 (FS) | the text is silent | the owner's intent decides |
| LA-19 | Lines 198, 200, 557 | supports the text as written | none |
| LA-20 | Line 679; Parts VI, VII, XVI | supports the text as written | none |
| LA-21 X9 | Line 256 | the text is silent | the owner's intent decides |
| LA-21 X12, X13 | Lines 89, 530, 559 | the text is silent | the owner's intent decides |
| LA-21 X14 | Line 502 | the text is silent | add a condition |
| LA-21 X15 | Line 409 | supports the text as written | none |
| LA-21 X16 | Lines 53, 281, 645 | no bearing | none |
| LA-22 | Lines 49, 771 | no bearing | none |

X16 is marked no bearing because Θ is a declared primitive (line 53), a deliberate limit rather than a gap.

Baseline line 409: "More reach constrains variation; the containment need not be strict; counting jobs is not a warrant."

Baseline line 502: "and supports generated from a conclusion are not receipts for it however many there are."

The findings meet at three places. Part V's account conditions (lines 299 to 345) gather LA-1 to LA-4, LA-7 and LA-19, and LA-2's background reading decides whether case 3B-1 in LA-3 is the encoding's fault or the rule's. Part IX's standing and receipts (lines 492 to 502) and (EK) (lines 550 to 553) hold LA-15's undefined names exactly where LA-21's social proposals would attach. The kind and composition machinery (lines 152 to 158, 234, 695, 775) carries LA-10 and LA-11, both asking for hypotheses the proofs use but the statements omit, and LA-11 waits on LA-2.

## 5. Bearing on open ledger items

- LA-1: A2, B1 (CFS-S01). LA-2: A7, and through it A2, A8, X2, B1 (CFS-S03).
- LA-3: A5, A8; A6 is adjacent. LA-4: A3 (CP-L6 in option 3). LA-5: A4. LA-6: A9; C9 adjacent.
- LA-7: A12. LA-8: A11. LA-9: only inside B1 (CFS-S04).
- LA-10: X1, B1. LA-11: X2. LA-12, LA-13: X3, B1. LA-14: X4, B1.
- LA-15: X11 covers ProducesVia and Lic only.
- LA-16: B6 to B10. LA-17: none. LA-18: B3. LA-19: A13.
- LA-20: B4, C10, X5, X6. LA-21: X7, X9, X12 (with B7, C6), X13, X14, X15, X16, X19. LA-22: none.

Not in the ledger at all: Result, Scope, Live, Enable and the essential premise (LA-15); boundary-baseline closure as its own decision (LA-9); the line 597 and 508 wording points (LA-17); and the missing `word-list.md` that line 19 names (audit 05 L3-10, info; line 17 says the navigation header is not part of the theory).

Baseline line 19: "For ordinary skill use, consult only the relevant section through `word-list.md`."

Order of settlement. A7 comes before A2's literal mode, A8, X2 and any decision on CFS-S03. B1 follows A2, A5, A11 and A12 (ledger B1, option 2), with X1 and X3 to X6 as sub-decisions feeding it. A3 precedes A4, which the ledger says fits A3. A15 precedes B12 and bears on A17. A13 precedes X7. B2, the revision's name, precedes X20. Of the baseline readings, A7 (line 299) and A3 (line 650 against 327) are those most other answers depend on.

## 6. Questions only the owner can answer

1. Does line 299's background clause apply when component fidelity is checked on a set of two or more active parts (R2), or only to E|Γ as a whole (R1)?
2. When a declared input such as a contract's scope is absent, is the verdict unsettled (line 650) or refuted as a silent exclusion (lines 327, 345), and does an undeclared grain, boundary or continuity count as a missing input?
3. Does restating the answer (line 343) cover an answer a part reproduces only with declared background, or an answer that is the whole range of the queried port; and should line 325's structural sentence become a decidable condition in the text?
4. Are ProducesVia, Result, Lic, Scope, Live and Enable notions the text should define, or declared inputs to add to Part XIV's list?
5. Is the semantics meant to represent group attitudes and institutional authorization (joint commitment, layered provenance, receipts counted by common source), or is it deliberately limited to one system under a declared boundary?
