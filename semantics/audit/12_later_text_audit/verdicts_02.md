---
title: "Later-text audit, verdicts on report 02"
created: 2026-12-10
status: draft
method: "LLM-assisted. One sceptic tried to refute each finding of report 02 that its auditor rated serious, by reading the later text in full, redoing each argument and checking what the finding cites. A finding the sceptic could not confirm does not stand. No second sceptic checked a verdict, and the repository owner has not reviewed it."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
layer: semantics (audit of the later text; see ADR-0005)
---

# Later-text audit, verdicts on report 02

This file judges findings B-01 and B-02 of report 02 (`02_transports_composition_derivations.md`, the report of auditor B), and nothing in it is approved.

Terms. "The later text" is `semantics/claude_fable_semantics_later_text.md`, and "later line N" is a line of it. "The baseline" is `semantics/claude_fable_semantics.md`, and "baseline line N" is a line of it. "Audit 11" is `semantics/audit/11_later_text_comparison.md`, whose section 8 lists thirteen problems, cited as "problem 1" to "problem 13". "The ledger" is `semantics/spec/04_decision_brief.md`, and "the register" is `semantics/audit/10_revision_gap_register.md`. "The auditor's script" is `.superpowers/audit/2026-12-10-revision/scratch_audit_B/cfs_b_checks.py`; "the sceptic's script" is `.superpowers/audit/2026-12-10-revision/scratch_audit_B/sceptic/sceptic_b01_ports.py`, a throwaway standard-library check written for this file. "Clause 4" is the fourth clause of the kind relation at later line 165. "The assembled source" is the organization E restricted to its active set Γ together with both background sets, written E|⟨Γ⟩ at later line 850.

## B-01: stands with correction

Checked: I read Derivation 10 (later lines 832 to 846) against the kind relation (later lines 158 to 172) and Derivation 1 (later lines 760 to 766), ran the auditor's script, and wrote the sceptic's script to test the argument port by port over five velocity domains. The quotations are exact.

Later text line 834: "Transitions that would leave the bounded line are outside the contract and are listed as explicit exclusions rather than silently mapped to another cell."

Later text line 844: "Within \(S_1\), the two persistence components are of one kind on the extended contract, which admits each edit addressed to one thing for the other as well"

Later text line 165: "exact port-setting alignment: an edit sets a port \(v\) to a target set \(S_v\subseteq X_v\) exactly when its image sets \(f(v)\) to \(g_v[S_v]\); and"

The auditor's script reproduces its figures (21 against 22 single-edit pairs and 682 against 693 with pairs of edits on the bounded line; 24 and 24, and 825 and 825, with wraparound). The baseline's Derivation 10 is silent on the ends of the line, as the register records under A-19 (with CD-13); the later text's bounded line removes that silence, and in doing so makes the exclusions differ between the two things.

Baseline line 759: "Stipulate a primitive layer \(P\): a line of six cells, numbered 0 to 5, watched over three steps;"

Reason: The defect is real, but the report's argument and its "against" note need correcting, and the clash is between two clauses rather than a plain failure of one.

First, the counting argument depends on the unstated velocity range, contrary to the report's "against" note. With velocities from -2 to 2, or from -3 to 3, the single-edit counts are equal (24 and 24; 26 and 26), so equal counts do not by themselves decide anything. A sharper argument does not depend on the range. Clause 4 requires one port bijection f and one value bijection for each port, so the set of target values that in-line edits can give a port of the first thing must be carried onto the corresponding set for the matching port of the second thing. The first thing's position at step 1 can be displaced to only four cells (0 to 3) without leaving the line, because it then moves on twice. Each position port of the second thing, which rests, can be displaced to all six cells. The velocity ports differ too. The sceptic's script finds that the profiles of the two things' ports never match for any velocity domain from -1..1 to -5..5. So on the contract later line 834 describes, no correspondence of the contract with itself satisfies clause 4, and the two persistence components are not of one kind. This assumes that each persistence component's footprint includes the positions it carries forward. Later line 840 implies this, and the separate initial-state components (later line 834) assign those ports without removing them from that footprint.

Second, a reading of later line 844 survives. If its relative clause "which admits each edit addressed to one thing for the other as well" restricts the extended contract to the pairs whose exchanged counterparts also stay on the line, then the exchange of the two things satisfies every clause of the kind relation, and the claim holds. The auditor's script finds such a subcontract (39 of 44 single-edit pairs). On that reading, though, the contract drops in-line edits, such as displacing the second thing to cell 4 or 5 at step 1, or setting the first thing's velocity to 1 at step 1. Later line 834 says only that transitions leaving the line are excluded and listed. Those dropped edits are not listed anywhere; they follow only from a relative clause ten lines later. On neither reading are the two sentences in order. Either later line 844 describes the contract falsely and the kind claim fails, or the contract carries exclusions that later line 834's way of listing them does not show. The rest of Derivation 10 is unaffected and checks out: the occupancy runs, the structural failure of occupancy predictors, and the argument that displacing the first thing separates t₁ from its relabelled rival. Audit 11 section 8 does not record this point. Nor does the ledger, which holds CFS-S06 under B1 and the witnesses under B4, or the register, whose A-19 records the baseline's end-cell silence but not the asymmetry the later text's choice creates.

Severity: moderate. The twin-kind claim is a headline of Derivation 10 and the target of CFS-S06, but one reading saves it, and the repair is a statement of scope that leaves the derivation's other results standing.

Corrected statement: On the bounded line of later line 834, the in-line contract is not closed under exchanging the two things. Displacements of the moving first thing are cut short at the right end, and positive velocity settings of the resting second thing leave the line. So clause 4 cannot be met: the first thing's position at step 1 admits four in-line target cells, while every position port of the second thing admits six, whatever the velocity range. On that contract the claim at later line 844, that the two persistence components are of one kind, fails, and the relative clause in later line 844 describes the contract falsely. The claim holds only if later line 844 is read as restricting the extended contract to its exchange-closed part, and then that contract excludes in-line edits that later line 834 neither lists nor mentions. The report's count of 21 against 22 pairs depends on the chosen velocity range and is not the decisive argument.

Would show it is not a defect: the owner states that the extended contract is meant to be the exchange-closed in-line subcontract, and that a closure condition stated at later line 844 counts as a stated scope under non-vacuity (later line 356).

## B-02: stands with correction

Checked: I read the transport and composition definitions (later lines 246 to 254), restriction (later line 131), Derivation 11 and its proof (later lines 850 to 879), and the baseline's composition (baseline line 234) and restriction (baseline line 299). I rebuilt the report's example by hand. I also checked audit 11's problem 10 and the ledger's A8, which already proposes making the anchoring of a background part an error, but for the specs and kernel, not for this text.

Later text line 246: "\(\lambda\) assigns each active component \(k\) of \(E\) a nonempty anchor subnetwork \(\lambda(k)\subseteq J_D\)"

Later text line 131: "For a set \(U\) of active components, \(D|U\) retains \(U\) together with \(G_D^{\mathrm{sub}}\);"

Later text line 860: "The left side uses the second transport's assembled source and the right side uses the subnetwork relations used by the first transport."

Later text line 252: "The identity transport anchors each component to itself, with all its ports exposed."

Reason: The gap in the composite's definition is real, but the report overstates what follows for Derivation 11.

The composite at later line 252 anchors each active component m of F to λ(λ′(m)). The first transport's λ is defined only on active components of E (later line 246). The second transport's anchors may lie anywhere among the components of the assembled source, which include E's background components (later line 131). So whenever λ′(m) contains a background component, the composite has no anchor. In the report's example, E has one port w, one active component k leaving w free, and one assembly-background component g fixing w at 0, and F's single component is anchored to g. The first transport, the second transport, conditions 1 and 2, (F1) and (F2) all check out by hand, and λ(g) is undefined.

The report's further claim, that condition 3 can also hold, does not follow without an extension the text does not make. The right side of condition 3 is the solution set of E|λ′(U), and later line 131 defines that restriction only for a set of active components. Later lines 254 and 860 also call the right side the relations "used by the first transport", which uses restrictions only to subsets of Γ. On this strict reading, condition 3 is defined for every U only when every λ′(U) lies inside Γ. Then the hypothesis the report says is missing is already implicit, and the proof of Derivation 11 goes through. Derivation 11's claim is therefore not open to the example. What remains is the following:

- The restriction to anchors inside Γ is nowhere stated.
- The composite is defined at later line 252 for every second transport from the assembled source, and it is undefined in this case.
- The identity transport on the assembled source anchors each component to itself (later line 252), its background components included. Composing a transport with that identity therefore runs into the gap. So the identity law that later lines 862 and 877 assert is not covered when E has background, unless the identity's active set is taken to exclude background, which the text does not say.

This is the first half of audit 11's problem 10, which the report acknowledges. The baseline had the same gap. It composed through E|Γ "with any declared background held fixed" (baseline lines 234 and 299) and gave no conditions at all. So the later text keeps a gap the baseline had, and its new condition 3 partly closes that gap on a strict reading.

Severity: moderate. Nothing is refuted, the strict reading of condition 3 already supplies the missing hypothesis for Derivation 11, and the gap is recorded as problem 10. What is left is a definitional gap in the composite and in the identity law.

Corrected statement: The composite of later line 252 is undefined whenever the second transport anchors an active component of F to a background component of the assembled source, because the first transport's anchor map is defined only on active components (later line 246). Derivation 11's claim is not thereby open to a counterexample. Its condition 3 uses E|λ′(U), which later line 131 defines only for sets of active components, and which later line 860 describes as relations the first transport uses; read strictly, condition 3 already confines the second transport's anchors to Γ. That confinement is not stated. The definition of composition at later line 252 is not restricted to it. And the identity transport on the assembled source anchors background components to themselves, so the identity law of the category claim (later lines 862 and 877) is not covered when E has background. The finding confirms the first half of audit 11's problem 10.

Would show it is not a defect: the owner states that line 131's restriction "for a set of active components" is meant to confine every anchor of a second transport to Γ, and that an identity transport's active components exclude declared background.
