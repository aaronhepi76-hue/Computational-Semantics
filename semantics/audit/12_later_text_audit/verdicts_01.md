---
title: "Later-text audit, verdicts on report 01"
created: 2026-12-10
status: draft
method: "LLM-assisted. One sceptic tried to refute each finding of report 01 that its auditor rated serious, by reading the later text in full, redoing each argument and checking what the finding cites. A finding the sceptic could not confirm does not stand. No second sceptic checked a verdict, and the repository owner has not reviewed it."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
layer: semantics (audit of the later text; see ADR-0005)
---

# Later-text audit, verdicts on report 01

This file judges findings A-01, A-02, A-03 and A-04 of report 01 (`semantics/audit/12_later_text_audit/01_organizations_questions_account.md`), and nothing in it is approved.

Terms used below. The later text is `semantics/claude_fable_semantics_later_text.md` and the baseline is `semantics/claude_fable_semantics.md`; every line number says which text it belongs to. Audit 11 is `semantics/audit/11_later_text_comparison.md`, whose section 8 lists problems 1 to 13. The ledger is `semantics/spec/04_decision_brief.md` and the register is `semantics/audit/10_revision_gap_register.md`. The auditor's script is `.superpowers/audit/2026-12-10-revision/scratch_audit_A/audit_a_cases.py`, and the sceptic's own script, written for these verdicts, is `.superpowers/audit/2026-12-10-revision/scratch_audit_A/sceptic_v01_checks.py`; both use the standard library only and import nothing from the harness. A singleton check is component fidelity (F1) for a set of one active component. A kind relation is the five-clause relation of later lines 160 to 170.

## A-01: stands

Checked: Later line 336 now puts declared subnetwork background into the right side of every singleton (F1) check, and later line 131 says that in a transport check a solution set includes the subnetwork background of its organization, while the signature (K) at later line 156 is still the bare relation of the component.

Later text line 336: "For a single component \(k\), the right-hand side is its own relation together with any declared subnetwork background that constrains it."

Later text line 756: "For a single component \(k\), the left-hand side is its signature, read at the translated pairs."

I re-ran the auditor's case 1 and rebuilt it in my own script. Target port u in {0,1} with component j allowing only 0; model port w in {0,1} with active component k allowing both values and a subnetwork background component allowing only 0; one anchor, identity maps; a contract of the identity pair and one edit that replaces j and k and sets the port to {0}. (F1) and (F2) hold at both pairs, and each of the three hypotheses of the corollary (later lines 762 to 764) holds: single anchor with its whole footprint exposed, identity footprint and value bijections, and a one-to-one translation preserving identity, composition, replacement and port-setting with target sets. Yet the bare relations differ at the identity pair, so clause 5 of the kind relation fails and k and j are not of one kind, contrary to later line 766. The same example refutes the claim at later line 342 that (F1) gives every active component its anchor's signature, and the no-third-case argument at later line 378, since (F1) passes although the component is anchored to one of another kind. The variant with background on the target side also fails, because later line 131 makes the anchors' solution set include the target's subnetwork background. I searched the later text for a place that confines the corollary to organizations without background or redefines the signature to include background, and found none; the only candidate is the added proof sentence at later line 756 (the background discipline is the same on both sides), which does not touch (K).

Baseline: the baseline had this right. Its singleton right side is the bare relation, and my script confirms that the baseline singleton check rejects the same transport.

Baseline line 307: "For a single component \(k\) the right-hand side is its own relation, \(L_k(\tau(a),\sigma(b))\)."

So the later text broke a derivation the baseline proved. It is already recorded as audit 11 problem 1 and bears on ledger A7 (whose option 3 the later text takes) and X1; the finding adds a checked counterexample, which audit 11 did not give.

Reason: The defect is real as stated: on the later text's own definitions, Derivation 1's singleton sentence, its corollary and the anchoring argument at later line 378 are false whenever subnetwork background constrains a component or its anchor, and Part XV (later line 744) lists Derivation 1 among the results whose counterexample is a mathematical error.

Severity: serious. Derivation 1 carries the eliminability of kinds that Attack C (later line 731) names as load-bearing, and Derivation 10 (later line 840) and Derivation 2 rely on it; the repair is small, but until it is made the stated theorem is false.

Would show it is not a defect: a statement by the owner, recorded in the text, that signature and kind are meant to be read on a component joined with the background that constrains it (so that (K) itself changes), or that the corollary is meant only for organizations without background.

## A-02: stands with correction

Checked: Derivation 2 (later lines 772 to 774) is word for word the baseline's (baseline lines 697 to 701), and its proof uses Derivation 1's singleton sentence to give each corresponding component the signature of the shared anchor. I re-ran the auditor's case 2: candidate E has k allowing both values plus subnetwork background allowing 0, candidate E′ has k′ allowing 0 alone, both anchored to j, with identity port bijection and identity contract correspondence; both satisfy (F1), (F2) and (A), every stated hypothesis of the second part holds, and k and k′ are not of one kind.

Later text line 772: "then corresponding components are of one kind across that correspondence."

So the background failure inherited from A-01 is confirmed. The finding's second ground, that Derivation 2 lacks Derivation 1's single-anchor hypothesis, is not right as stated: comparing k with k′ needs no single anchor, since Derivation 1's display at later line 754 holds for any anchor set when no background intervenes. What Derivation 2 does lack is replacement alignment, which the kind relation requires (later line 164) and which later line 764 lists apart from structure. My script builds a case without any background in which both candidates satisfy (F1), (F2) and (A), signatures agree, and one candidate translates an edit as replacing its component by the same relation while the other translates it as replacing nothing; neither edit sets a port, so the correspondence of the translated contracts meets the definition at later line 158, yet clause 3 of the kind relation fails. Whether this counts depends on whether respects its structure at later line 772 includes replacement; later line 764 names replacement separately, which suggests it does not.

Baseline: in the baseline Derivation 2 held for the background part, because the baseline singleton was bare (baseline line 307); the replacement gap was already present there, since the baseline's kind relation at baseline line 152 also needed matching edits. Not separately recorded: audit 11 problem 1 names Derivation 1 only, and register T-03 concerns underdetermination, not this proof.

Reason: The kind conclusion of Derivation 2 is false on the later text's definitions, but mainly as a consequence of A-01 and secondly because its hypotheses omit replacement alignment, not single anchors.

Corrected statement: Derivation 2's second part (later lines 772 to 774) is unchanged from the baseline but now fails, because its proof uses Derivation 1's singleton sentence (later line 756), which is false when subnetwork background constrains a component (case 2 of the auditor's script). Separately, its hypotheses do not include replacement alignment, which the kind relation requires (later line 164); a case without background, in which one candidate translates an edit as a same-relation replacement of its component and the other as replacing nothing, meets every stated hypothesis and still yields components that are not of one kind, unless respects its structure is read to include replacement. The single-anchor hypothesis of Derivation 1's corollary is not needed for this comparison.

Severity: moderate. The main failure shares its cause and its repair with A-01; the remaining gap is a missing hypothesis, which the text can state without changing the theory.

Would show it is not a defect: the owner confirming that respects its structure at later line 772 includes replacement and port-setting alignment, together with a repair of A-01, would leave nothing of this finding.

## A-03: stands with correction

Checked: Later line 219 makes a missing scope leave the assessment unsettled, and later line 714 says the same for any missing declared input, the scope of a contract being one (later line 712). Later line 356 makes non-vacuity require that every admitted edit excluded from C be excluded by a stated scope, not silently, so a silent exclusion makes Account false by (E) at later line 360; later line 372 and Grievance 4 (later line 65) say the same.

Later text line 219: "A missing scope, an undeclared setting on which the question depends, or an unstated component relation leaves the corresponding assessment unsettled."

Later text line 356: "every admitted edit excluded from \(C\) is excluded by a stated scope, not silently."

I looked for a reading on which both clauses hold. Every question carries a contract C (later line 189), so a missing scope cannot mean a missing C; and a missing scope matters only when C leaves out admitted changes, since otherwise nothing needs to be stated. That case, a contract omitting admitted changes with no stated scope, is exactly an exclusion found only by comparing the claim with the target's admitted changes, which later line 219 calls silent. The one reconciling reading, that a missing scope means the target's admitted changes are not supplied so no comparison can be made, makes the missing input the admitted set rather than the scope, and the text never says so. The third sentence of later line 219 groups both kinds of exclusion with missing inputs, which strengthens the overlap rather than resolving it. Against the finding's severity: both verdicts deny a successful account, so no failing claim is passed; the conflict is between unsettled and false, and which governs is the owner's call. Audit 11 records the later text as taking ledger A3's option 3 and notes only that a stated-but-unjustified exclusion gets no verdict; it does not record this overlap, and the ledger's A3 option 2 itself assumed the two cases are disjoint.

Reason: The two clauses give two verdicts for one case, but neither verdict yields a successful account, so the defect is an indeterminate verdict between unsettled and false rather than a soundness failure.

Corrected statement: A contract that leaves out admitted changes and states no scope falls under both later line 219, as a missing scope (unsettled, as later line 714 also says for any missing declared input), and later line 356, as a silent exclusion (non-vacuity fails, so Account is false by (E)); the later text gives no rule saying which governs, so the same claim is unsettled on one clause and refuted on the other. Neither verdict certifies the account. The overlap disappears only if a missing scope means that the target's admitted changes were not supplied, which the text does not say.

Severity: moderate. It leaves the central predicate without a determinate verdict in a common case, and it is the case ledger A3 was written to separate, but it cannot turn a failure into a success.

Would show it is not a defect: the owner stating that a missing scope means only the absence of the target's admitted set (so that no comparison is possible), which keeps the two cases disjoint as ledger A3 option 2 intended.

## A-04: stands with correction

Checked: Substantive question construction is at later lines 565 to 572; Derivation 5's proof (later line 802) and Attack E (later line 740) rely on its claim that padding is excluded. I tested each of the auditor's three arguments. The clause 1 argument (an added pair shrinks the domain of the answer profile) does not survive: by (Q) at later line 193 the answer at a pair does not depend on C, so on the natural reading a removed pair changes no answer and clause 1 is simply not met by a pair addition. The clause 4 argument from case 7 does not survive either: clause 4 asks for a change in the target coupling or inquiry obligations, and adding a pair to C changes neither, as the finding concedes. The clause 3 argument does survive.

Later text line 569: "removing it changes the criticisms, tests, or checking methods that can be represented and used;"

Later text line 542: "A receipt from tests covers the pairs tested."

Later text line 572: "An inert addition or relabelling fails every clause because removing it leaves the inquiry unchanged."

Every pair of C is checked by (F1), (F2) and (A), so an added pair is a test that can be used, and removing it removes that test. This holds even for a pair whose edit is a renamed copy of an edit already in C, with the same replaced components and the same relations: a candidate that translates the copy differently fails at it (the auditor's case 7 shows the same effect with a no-op replacement edit). Inert is not defined anywhere in the later text (searched also as unexercised at later line 802 and padding at later line 740), and the closest prior contract is undefined, as audit 11 problem 12 records, so line 572's claim is asserted, not derived, and the text gives no way to classify such a duplicate as inert. Against the finding: (G) also needs Build, and later line 555 says that filling a selected or induced format with a value of its kind is not a nontrivial binding, which may reject padding before this test is reached; the auditor did not check this and neither did I, and it would not cover a declared or constructed contract format. I found no reading on which the clauses reject a genuine new contrast, so the finding's claim that every reading either admits padding or rejects a genuine contrast is shown only for the first horn. Ledger X4 already asks that Build be tested first and that any replacement for CFS-S07 have a witness and a near-neighbour control; audit 11 records X4 as settled another way with no witness or control, and register G-03 is adjacent.

Reason: Clause 3, read with later line 542, is met by any added pair, including a renamed duplicate of an existing edit, so the claim at later line 572 that an inert addition fails every clause rests on an undefined word, and Derivation 5 and Attack E inherit that gap; the finding's clause 1 and clause 4 arguments and its second horn are not established.

Corrected statement: The substantive-construction test (later lines 565 to 572) does not, by its own clauses, separate padding from a genuine new contrast for additions of edit-boundary pairs: clause 3 is met by every added pair, since each is a test (later line 542) at which a candidate can fail, and this includes a pair whose edit merely duplicates one already in C under a new name. Later line 572's claim that an inert addition fails every clause therefore holds only on an unstated definition of inert that excludes such pairs, and Derivation 5's proof (later line 802) and Attack E's exclusion of padding (later line 740) depend on it. Clauses 1 and 4 are not met by pair additions and do not add to the defect. Whether Build (later line 555) already rejects such padding is unchecked.

Severity: moderate. It bears on a load-bearing claim (question-finding, Attack E), but the gap is an undefined term in a new clause rather than a demonstrated false theorem, and Build may already close part of it.

Would show it is not a defect: a check showing that Build (later line 555), or New with its recoding relation (later line 561), already rejects a contract that differs from its predecessor only by a duplicated edit, or the owner stating that any added pair which candidates must translate is meant to count as substantive.
