---
title: "CFS revision, batch 1 (the base): the sceptic's verdicts on the amendments"
created: 2026-12-11
status: draft
method: "LLM-assisted. One fresh research agent built the candidate draft from the amendments, tried to find a counterexample to every derivation and attack the batch touches, checked every changed clause against the unchanged text, and checked that each amendment does what its finding and the recorded answer say and no more. An amendment the sceptic could not confirm does not stand. It did not run the kernel or the test suite, proved nothing mechanically, and searched only small hand-built and random finite cases. No second sceptic checked a verdict, except in the re-check that the last section records if there was a repair round. The repository owner has not reviewed it."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
amendments: "semantics/spec/05_revision/batch_1/03_amendments.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 1 (the base): the sceptic's verdicts on the amendments

This file judges the thirty-five amendments of batch 1 against the findings, the answers recorded in the ledger and the unchanged text, and nothing in it is approved.

## 1. What was checked and what was not

"The draft" here is the candidate draft that I built myself with the batch's build command, writing to `.superpowers/audit/2026-12-10-revision/revision/batch_1/candidate_sceptic/`. The build succeeded: thirty-five amendments applied, 870 lines in and 873 lines out. Its draft lines equal the later text's lines minus two up to later line 150, equal them from later line 151 to later line 764, and are one more from later line 765 on. "R1.k" names a question of the batch and "W1.k" a determined repair, as in the analysis (`semantics/spec/05_revision/batch_1/01_analysis.md`).

Checked:

- The later text, Parts 0 to VI and XIV to XVI in full, and the rest by search for every use of a notion an amendment changes (setting, port-setting, downstream, unknown, background, active component, (F1), (F2), kind, correspondence, restriction).
- The difference file the build wrote, word by word under each amendment.
- The findings of the batch in their reports, with the verdicts of the audit's sceptics on A-01, A-02, B-01 and D-03, the analysis, the code-runs file and the recorded answers in section 8 of the ledger (`semantics/spec/04_decision_brief.md`).
- Every derivation and attack the batch touches, re-derived from the draft before reading the drafter's account. The drafter's three scripts were run and pass; they encode the draft's definitions as the drafter reads them.
- Three scripts of my own, in `semantics/spec/05_revision/batch_1/scripts/sceptic/`, all exiting 0: `sk_b1_roles_rulechange.py` (two stated counterexamples to the roles amendments), `sk_b1_portset_corr.py` (two stated counterexamples on setting and correspondences) and `sk_b1_kinds_search.py` (a random search of 60000 two-port cases for Derivation 1, 11220 of which meet (F1) and all four hypotheses, and one stated case for Derivation 2). A search that finds no counterexample is evidence, not a proof.

Not checked: see section 8.

## 2. Verdicts on the amendments

| Amendment | Verdict | Reason in one sentence |
|---|---|---|
| 1.01 | stands | Part 0 now names the five clauses the body's kind relation reads, which closes C-03 as corrected and needs no background scope under R1.4 option C. |
| 1.02 | stands | Grievance 1 is scoped as R1.4 option C requires. |
| 1.03 | stands | Grievance 2 restates the kind criterion in the words of 1.01. |
| 1.04 | stands with correction | The definition of setting closes A-13's undefined target sets, but it lets the whole value domain be a target set, so deleting the component that assigns a port becomes port-setting, which changes the block witness of non-circular dependence and the input role without a decision. |
| 1.05 | stands | Background is now disjoint from the active components, which closes A-14 and changes no other verdict. |
| 1.06 | stands | It carries out R1.1 option A. |
| 1.07 | stands with correction | "Sets u alone" still lets the tested edit change another component's rule in the same edit, and then an independent port comes out downstream, the defect of A-09's second half by another route. |
| 1.08 | stands with correction | The exhaustive-holding condition counts holding edits that also change rules, and on such a contract it declares absent a dependence that plainly exists. |
| 1.09 | stands with correction | Its first sentence states the rule for every verdict built from parts, beyond R1.3's roles, and so already contradicts later line 219 on an unstated relation; and it presupposes an unknown value for the second downstream condition that no clause defines. |
| 1.10 | stands with correction | The new claim that inverses are again correspondences "because each of these conditions runs both ways" is false: the identity clause runs one way, and the action on edits need not be one-to-one. |
| 1.11 | stands | The idle-part sentence has its ground again, as W1.4 says. |
| 1.12 | stands | The statement of component fidelity now names both backgrounds and the projection. |
| 1.13 | stands with correction | Sound in itself, but Derivation 11's displays at later lines 869 to 875 still state (F1) without the projection, a conflict this amendment creates. |
| 1.14 | stands with correction | The join is now one rule, but the clause defining "constrains" is used by nothing, since the word's only use was removed. |
| 1.15 | stands | It defines the port set that 1.16 uses. |
| 1.16 | stands with correction | Sound in itself, but Derivation 11's display at later line 866 still states (F2) without the projection. |
| 1.17 | stands | It defines "makes no difference" and scopes the entailment as R1.4 option C says. |
| 1.18 | stands | The anchoring argument is scoped as R1.4 option C says. |
| 1.19 | stands with correction | It fixes Part VI's restriction, but leaves the same paragraph and later line 712 saying that a restriction operation is declared, which now has nothing to declare. |
| 1.20 | stands | (S) now evaluates Account on E with W as the active set. |
| 1.21 | stands | The dependence order now names the contract for roles. |
| 1.22 | stands | Attack C's scope now matches the derivations it attacks. |
| 1.23 | stands | Derivation 1's display follows (F1). |
| 1.24 | stands | The singleton reading is scoped. |
| 1.25 | stands | The short corollary is scoped. |
| 1.26 | stands | Hypothesis 3 runs both ways, as clauses 3 and 4 need. |
| 1.27 | stands | Hypothesis 4 is added. |
| 1.28 | stands | The reason for hypothesis 4 is given. |
| 1.29 | stands | The eliminability claim is scoped. |
| 1.30 | stands | Derivation 2 gets the hypotheses Derivation 1's kind clauses need. |
| 1.31 | stands | Derivation 2 gets the background hypothesis; its reach is narrower than needed (section 5). |
| 1.32 | stands | The proof names the added conditions. |
| 1.33 | stands | The target layer's initial states are not background, which hypothesis 4's anchor side needs. |
| 1.34 | stands | It carries out R1.5 option A. |
| 1.35 | stands | The simulation layer's initial states are assembly background, which closes D-07. |

### 1.01: stands

Checked: the old and new line word by word; the kind relation at later lines 160 to 170; C-03 as the analysis corrects it.
Draft line 31: "which of them replace it, and which set its ports to what values"
Reason: The added words name clauses 3, 4 and 5, and "under one correspondence of the changes and of the components' ports and values" names clauses 1 and 2 and the correspondence. Under R1.4 option C the kind relation reads bare relations, so no background scope is due here. C-03's own case (an edit that replaces j by its own relation and leaves j′) is now one in which an admitted change separates the two components by replacement, so the sentence is true of it.

### 1.02: stands

Checked: R1.4 option C; Derivation 1 as amended. The added scope is the one the recorded answer names. The grievance does not mention hypotheses 1 to 3 of the corollary; that was already so in the later text and is a summary pointing to Derivation 1, so it is not a fault of this amendment.

### 1.03: stands

Checked: agreement with 1.01 and the body. No change beyond the restatement.

### 1.04: stands with correction

Checked: A-13, W1.3, every use of "set", "sets" and "port-setting" in the draft (draft lines 121, 133 to 144, 158, 165, 354, 764, 773).
Draft line 121: "A deleted component imposes the full relation on its ports."
Reason: The definition closes the undefined target set. But nothing bars the target set from being the whole domain X_v, and the cylinder with S_v = X_v is the full relation, which is what a deleted component imposes. So deleting the component that assigns v now sets v. Three things change without a decision. Non-circular dependence asks for a block witness that "does not itself set the queried port":
Later text line 354: "and that does not itself set the queried port"
Under the draft, deleting the component that assigns the queried port can no longer be that witness. `sk_b1_portset_corr.py` (part A) builds the case: E has x fixed at 0 by background and one active component k with y = x; the query reads y; C holds the identity and the deletion of k. Deleting k makes the answer cease to be determined, so on the reading on which a deletion sets no port it is a witness; under the draft it sets y to X_y and is not, and non-circular dependence fails. Second, every port whose assigning component some admitted edit deletes becomes an input (draft line 133). Third, deletions now fall under clause 4 of the kind relation and the port-setting clause of correspondences. The later text listed deletion and setting as two operations (later line 123), which favours keeping them apart.
What a correct amendment must do: keep the definition but say that a deletion sets no port, for example by requiring the target set to be a proper subset of X_v, or else leave deletion inside the definition and send its consequence for the block witness to the owner as a question (it belongs with group 8 of the audit, batch 2). Either way the analysis's W1.3 should say which.

### 1.05: stands

Checked: every use of "active component" (draft lines 129, 246, 252, 332, 342, 752, 773, 851). The amendment does not say whether a transport's anchors count as active components of the target. It therefore does not decide B-02 (anchors in background, batch 3), and no clause of this batch needs it to.

### 1.06: stands

Checked: R1.1 option A; the three kinds of comparison in the roles paragraph (the first test, the second condition, masking, with the boundary masker). The rule covers all three. What it leaves open for the second condition is taken up under 1.09.

### 1.07: stands with correction

Checked: A-09's second half, W1.2, the input definition (draft line 133), draft line 121.
Draft line 137: "some edit \(a_u\) in \(C\) that sets \(u\) alone changes the values \(w\) takes"
Reason: Under draft line 121 an edit sets a port only by replacing that port's assigning component by a cylinder. An edit that sets u and, in the same edit, replaces some other component by a relation that is not a cylinder (a changed rule, which later line 123 admits) still sets u alone. `sk_b1_roles_rulechange.py` (case 1): u and w independent, x a copy of w; the edit sets u to 1 and changes x's rule to "x = 0 and w = 0". It sets only u, it changes the values w takes, the edit setting w leaves u as it was, so w comes out downstream of u although no edit that replaces only u's component moves w. This is the defect A-09's second half names, reached through a rule change instead of a second setting. The input definition already says "replacing the component that assigns it", which W1.2 meant to match.
What a correct amendment must do: require that a_u replace only the component assigning u, as the input definition does, for example "sets u alone, replacing only the component that assigns it".

### 1.08: stands with correction

Checked: R1.2 option A as recorded; draft lines 135, 140 and 144; the drafter's and the analysis's encodings, which build holding edits that replace only the assigning components and so cannot see this case.
Draft line 144: "an edit that sets exactly those ports to those values (the identity, for the empty set)"
Reason: A holding edit may set exactly the other ports and also change a rule. `sk_b1_roles_rulechange.py` (case 2): w is the exclusive-or of u and v; each holding edit sets v to a value and changes w's rule to w = v, which is not a cylinder on w and so sets no port. The contract lists, at one boundary, the identity and setting u alone to each value, and each holding edit with its composites with setting u alone to each value. No supplied comparison shows a dependence, the condition of draft line 144 is met, and the draft declares the dependence of w on u absent. With holding edits that replace only v's component, the masking comparison shows the dependence. The recorded answer says the contract's comparisons "hold" the other ports; an edit that also rewrites w's rule does more than hold them. So the wording admits a false absent verdict that the recorded option does not.
What a correct amendment must do: require that the holding edits, and the edit that sets u, replace only the components assigning the ports they set. The same phrase as in the correction to 1.07 would serve both. The shorter statement the brief invited was rightly not used: the drafter shows that holding all other ports at once gives different verdicts.

### 1.09: stands with correction

Checked: R1.3 option A as recorded; the ledger's note that batch 2's question on unsettled verdicts is to be answered the same way; every use of "unknown", "unstated" and "unsettled" (later lines 117, 146, 219, 311, 356, 714).
Draft line 150: "A verdict built from parts, some of them unknown, is settled wherever every way of settling the unknown parts gives the same verdict, and is unknown otherwise."
Reason, first point: the recorded answer concerns "a role built from other roles". The first sentence is about every verdict, and the text calls an unstated relation unknown:
Later text line 117: "Unknown behaviour is marked as unstated and cannot be used as a witness that a deleted component is unconstrained."
So the sentence now settles, for example, an (F2) verdict that every completion of an unstated target relation fails, while later line 219 still says the assessment is unsettled:
Later text line 219: "or an unstated component relation leaves the corresponding assessment unsettled."
That is finding A-08's case, which belongs to batch 2. Before this amendment the text was only silent on combination; after it, two clauses disagree. The brief asked for wording that batch 2 can reuse, not for a rule that already reaches (E).
Reason, second point: the second sentence makes downstream a conjunction of the dependence and "its second condition" and says it "is unknown otherwise". Draft line 144 says when the dependence is unknown; nothing says when the second condition is. Under 1.06 a comparison of an edit setting w at a boundary whose unedited pair is missing "establishes nothing", which is neither true nor false. The drafter's script treats it as unknown; the text does not say so.
What a correct amendment must do: confine the first sentence to roles in this batch (for example "A role built from parts, some of them unknown, ..."), leaving batch 2 to widen it and to align later line 219 at the same time; and say that a part of a role whose comparison is not supplied is unknown, so that the second condition has the three values the second sentence uses.

### 1.10: stands with correction

Checked: A-13; draft line 158; the symmetry and isomorphism-class claims at later line 170.
Draft line 158: "Correspondences used as isomorphisms have inverses, which are again correspondences because each of these conditions runs both ways"
Reason: The port-setting clause now runs both ways, which is what A-13 asked. But the added reason is false for the rest of the definition. The identity clause says only that the identity goes to the identity, and the action on edits is not required to be one-to-one (only the map on pairs is). `sk_b1_portset_corr.py` (part B): C = {(1, b0), (e, b1)} with e a non-identity edit that sets no port and composes with itself to itself; C′ = {(1, c0), (1, c1)}; the map sends e to the identity and b0, b1 to c0, c1. It meets every condition of draft line 158. Its inverse sends the identity edit of C′ to both 1 and e, so it does not act on edits by a map and is not a correspondence. Two one-port components with the same relation are of one kind across it, and no correspondence from C′ onto C exists, so the relation is not symmetric on that pair of contracts. Within one finite contract a counting argument restores the identity clause, so the claims of later line 170 about one contract are safe there; the new sentence speaks of every correspondence.
What a correct amendment must do: make the identity clause and the action on edits run both ways too, for example "sends an edit to the identity edit exactly when it is the identity edit" and "acting on edits and boundaries by one-to-one maps", or drop the added reason and keep only the port-setting change.

### 1.11: stands

Checked: every condition of (E) reads E only through E|U or E|⟨Γ⟩; with 1.16, (F2) no longer reads idle ports either. A-11 as corrected by the analysis is closed.

### 1.12: stands

Checked: Part II at draft line 129 already joins the target's subnetwork background in a transport check; the amendment says so where (F1) is stated and names V_U. D-05 stays a code matter.

### 1.13: stands with correction

Checked: every restatement of (F1). Derivation 1's display is amended (1.23). Derivation 11's are not.
Later text line 869: "(F1) for \(t\) at \(V\) gives"
Reason: After this amendment the display that follows (draft line 872) and the display for t′ (draft line 876) no longer say what (F1) gives. I checked that the proof goes through with the projections when the second transport's anchors are active components of E (projection onto the exposed ports factors through the projection onto V_V); when they are not, the step already failed in the later text (B-02, batch 3). The drafter records the stale displays (its section 10) but leaves them, against the design's rule that the draft agree with itself after every batch.
What a correct amendment must do: add amendments in this batch that put the projection onto V_V and V_U into the right-hand sides of the displays at later lines 871 and 875, as 1.23 does for Derivation 1, or state in the batch's hand-over that the draft does not agree with itself until batch 3.

### 1.14: stands with correction

Checked: every use of "constrain" in the draft.
Draft line 336: "background constrains \(k\) exactly where it changes this projection."
Reason: The join is now the one rule of Part II with its projection, which settles the text part of D-06. But the amendment removed the only use of "constrains" (the old relative clause) and then defines the word; no condition, derivation or attack uses it, and 1.17 defines "makes no difference" separately. That is an unused clause.
What a correct amendment must do: drop the clause after the semicolon, or define "makes no difference" in 1.17 through it.

### 1.15: stands

Checked: the new symbol is defined before use and used by 1.16.

### 1.16: stands with correction

Checked: every restatement of (F2).
Reason: The composite's (F2) in Derivation 11 (later line 866, draft line 867) still writes π applied to the target's solutions as equal to the assembled solutions without the projection. The proof goes through with the projection; the display is stale for the same reason as under 1.13.
What a correct amendment must do: amend that display with the projection, together with the correction to 1.13.

### 1.17: stands

Checked: the definition against R1.4 option C ("on the model side and on the anchor side" in the analysis), Derivation 1's proof and the A-01 case. The definition is used by 1.18, 1.22, 1.24, 1.25, 1.27, 1.29, 1.31 and 1.35. Its anchor-side half is stronger than Derivation 2 needs (section 5).

### 1.18: stands

Checked: within the scope, the redundant-or-unevaluable argument holds on the grounds of Derivation 1. The pointer "(see (F1))" points to the paragraph after (F2) where the term is defined; that is loose but findable.

### 1.19: stands with correction

Checked: A-07, W1.6, later line 712.
Draft line 407: "evaluate (E) with \(W\) as the active set and both background sets in the roles Part II gives them"
Reason: The new evaluation makes (S) at W = Γ be Account, which closes A-07. But the paragraph still opens by fixing "a declared restriction operation", and later line 712 still lists it among declared inputs, while the paragraph now fixes the restriction completely. Either the declared operation does nothing, or it conflicts with the fixed evaluation.
Later text line 712: "the restriction operation and the family of variations in an assessment of support or boundary (Part VI)"
What a correct amendment must do: drop "and a declared restriction operation" from draft line 407 and "the restriction operation and" from later line 712, or say what of the restriction is still declared.

### 1.20 to 1.35: stand

1.20 writes (S) with E and W as the active set, as 1.19 says. 1.21 carries R1.1 into the dependence order. 1.22, 1.24, 1.25, 1.27, 1.28 and 1.29 carry R1.4 option C into Attack C and Derivation 1, and 1.23 follows 1.13. 1.26 makes hypothesis 3 run both ways, which clauses 3 and 4 of the kind relation need; the old one-way hypothesis let a translated edit replace k where the original did not replace j, which fails clause 3. 1.30 to 1.32 put into Derivation 2 the value, replacement and port-setting conditions (W1.7) and the background hypothesis (R1.4); I found no counterexample (section 3). 1.33 and 1.35 place the initial states (W1.8): not background in P, which hypothesis 4's anchor side needs, and assembly background in S₁, which its model side needs. 1.34 carries out R1.5 option A; the drafter's script, re-run, shows the closed contract is exchange-closed, the port profiles match and the displacement that separates the relabelled rival stays in it at three velocity ranges. None of them writes anything about the document's history.

## 3. Derivations and attacks

| Derivation or attack | The drafter's status | Result | Counterexample or reason | Script |
|---|---|---|---|---|
| Derivation 1, claim and corollary | holds with a hypothesis the amended text states | confirmed | Under hypothesis 4 both joins leave the singleton sides bare, so (F1) gives clause 5; hypotheses 1 to 3 give clauses 1 to 4. No counterexample in 11220 random two-port cases meeting (F1) and all four hypotheses, with background reaching a further port on both sides; 12 cases show hypothesis 4 does work. | `sk_b1_kinds_search.py`; drafter's `b1d_background_kinds_amended.py` |
| Derivation 2 | holds with a hypothesis the amended text states | confirmed | The added conditions give every clause; the agreement part rests on (A) and the projected (F2). Its background hypothesis is stronger than needed: with background only on the target side, two candidates can be of one kind and the claim is silent (section 5). | `sk_b1_kinds_search.py` |
| Derivation 10 | holds with a hypothesis the amended text states | confirmed | The exchange is a self-correspondence of the closed contract; with the initial states outside subnetwork background the two laws are bare and of one form. One modelling point is unstated (section 8): if a persistence component is a single component over all steps, a displacement translated into S₁ must be a changed rule, not a port-setting edit, or (F1) fails after it. | drafter's `b1d_deriv10_amended.py` |
| Attack C (as far as it rests on Derivation 1's corollary) | holds with a hypothesis the amended text states | confirmed | Its scope now matches the derivations' claims. | none |
| Part V, the inference that a same-kind condition is idle | holds with a hypothesis the amended text states | confirmed | Same grounds as Derivation 1. | as Derivation 1 |
| Derivation 11 | holds as stated | confirmed, with a conflict in its displays | The proof goes through with the projections when the second transport's anchors are active; its displays at later lines 866, 871 and 875 now misstate (F1) and (F2) (section 4). | none |
| Part VI, finite monotone and block theorems | holds as stated | confirmed | The proofs use only upward closure, finiteness and Γ being a support. | none |
| (FS) and (FC) | holds as stated | confirmed | The fidelity set takes the projections with (F1) and (F2). | none |
| Part VII, production and direction | holds as stated | confirmed | s is downstream of h and θ (shown, and the second condition holds); h is not downstream of s (its second condition fails); h is not the shadow relation's output (that relation does not assign h). Those verdicts are settled. h on θ is unknown, since real values can never be held exhaustively, but the paragraph claims nothing about it. | drafter's `b1d_roles_amended.py` |
| Roles of Part II (downstream, absent and unknown) | every finite case gives the analysis's verdicts | refuted | Case 1 makes an independent port downstream through a rule change riding on the tested edit; case 2 declares a real dependence absent through holding edits that change a rule. | `sk_b1_roles_rulechange.py` |
| Non-circular dependence, block witness (later line 354) | not listed | refuted (reach changed) | Under 1.04 the deletion of the component assigning the queried port sets that port, so it is no longer a block witness; a candidate whose only witness it is passes on the other reading and fails under the draft. | `sk_b1_portset_corr.py` |
| Symmetry of "of one kind across" (later line 170, with draft line 158) | not listed | refuted for correspondences between two contracts | The map of 1.10's counterexample is a correspondence whose inverse is not; the relation is not symmetric on that pair. Within one finite contract the claim survives. | `sk_b1_portset_corr.py` |

The drafter's three scripts encode the amended definitions, not the old ones, and they test what the drafter's section 4 says they test, with two limits: the roles script builds every edit as pure settings, so it cannot meet the rule-change cases, and it gives the second condition an unknown value that the text does not define (1.09). The Derivation 10 script models a displacement as keeping the law after the displaced step, which is the changed-rule reading noted in the table.

## 4. Conflicts with the unchanged text

1. Derivation 11's displays against the amended (F1) and (F2). Created by 1.13 and 1.16. Later text line 866 states the composite's (F2) without the projection, and the displays after later lines 869 and 873 state (F1) without it. Composition and anchors in background are audit group 3 (batch 3), but this textual disagreement is new: before the batch the displays copied (F1) and (F2) exactly.
2. Draft line 150 against later line 219. Created by the general first sentence of 1.09: a verdict that every completion of an unstated relation settles is settled by draft line 150 and unsettled by later line 219. The underlying question is A-08, batch 2.
3. Draft line 407 against itself and later line 712. Created by 1.19: a restriction operation is still said to be declared, and listed as a declared input, while the paragraph now fixes it.
4. Draft line 121 against later line 354. Created by 1.04: the block witness's exclusion of edits that set the queried port now excludes the deletion of the answer's assigning component (section 5).
5. Not a conflict, but an interaction to watch: 1.05 makes background disjoint from "the active components" without saying whether a transport's anchors in the target are active. Batch 3 (B-02) should read it together with that finding.
6. Already in the later text and listed under a later batch, not faults of this batch: the composite translation π′π at later line 252 needs the projection onto the intermediate assembled organization's ports to be typed (group 3); question fidelity's induced query at later line 348 reads through π and not through the projection (group 5, as the drafter notes).

## 5. Changes in what the theory claims without a decision

- **1.04 (marked "wording").** Deleting the component that assigns a port now sets that port. This changes which edits can be block witnesses of non-circular dependence (later line 354), which ports are inputs (later line 133, draft line 133), and which edits the port-setting clauses of correspondences and of the kind relation cover. No question of the batch decides it.
- **1.09 (decision R1.3).** The first sentence reaches every verdict built from parts, not only roles, and so decides for (E) and its unstated relations what batch 2's question on unsettled verdicts is meant to decide.
- **1.07 and 1.08 (W1.2 and R1.2).** As worded they give verdicts the recorded answer and the determined repair do not: an independent port downstream (1.07), and a dependence absent that exists (1.08). These are faults of wording against the decision rather than new decisions, and the corrections in section 2 restore the decided content.

### Answers left to the recommendation

- **R1.1 (option A).** Nothing found in the text that points the other way. A consequence the analysis did not state: with the drafter's reading of the second condition, adding to a contract one pair that sets w at a boundary whose unedited pair is missing turns a settled "downstream" into unknown, so adding pairs can unsettle a role. The text itself does not yet say this (see 1.09).
- **R1.2 (option A, strongest condition).** Consequences the analysis did not state, though the drafter notes the first: a boundary that fixes a masker can show a dependence (later line 146) but never counts towards its absence, since draft line 144 counts only edits; a dependence can never be absent when some other port has no assigning component or an infinite domain, so in Part VII's real-valued shadow example every dependence that no comparison shows is unknown. On evidence of intent, later line 146 speaks of "the masked role", which presupposes a known masker and so leans to the structural option B; the analysis weighed this.
- **R1.3 (option A).** Found no evidence against the option. Its drafted wording reaches beyond roles (section 5), so batch 2's answer is in effect already given unless the correction is made.
- **R1.4 (option C).** A consequence the analysis did not state: the defined term includes the anchor side, and Derivation 2 now requires it of both candidates, although both share the anchor and so its joined relation. With subnetwork background only on the target side (`sk_b1_kinds_search.py`, last claim) two candidates meet (F1) and are of one kind, and the amended Derivation 2 is silent on a case that the unamended text claimed and that is true. A model-side hypothesis would be enough for Derivation 2. On intent: draft line 756 keeps the sentence "The background discipline is the same on both sides by Part II", which was the later text's hint towards option B and now does no work.
- **R1.5 (option A).** The exclusion is written into the description of P (draft line 835), so it binds every contract of Derivation 10, the sensory contract and the history H₀ included, not only "the extended contract" that the recorded answer names. No result of the derivation changes by it, so this is a reach the owner should see rather than a fault. Which in-line edits are excluded depends on a velocity range the text does not state, as the analysis said.

## 6. The table of outcomes

Every finding of the batch appears exactly once (sixteen, and the analysis's new N1-01). Two points are wrong:

- D-03 is recorded as "does not stand" with "By: none", while amendment 1.09 lists D-03 among its findings. One of the two must change; the simplest is to cite the unchecked item (a) in 1.09 rather than D-03.
- A-09 and A-13 are recorded as amended; on the corrections to 1.07, 1.08, 1.04 and 1.10 above, they are amended only once those corrections are made.

The reasons for "no change needed"-type outcomes hold: D-05 and D-08 are code matters, and the text's verdict on D-08's hand case is correct (the draft keeps no proviso); D-03 does not stand as a defect of the text.

## 7. The sentences that restate the batch

- Part 0: later lines 33, 59 and 61 are amended and agree with the body. Draft line 81 names Attack C as "the eliminability of kinds", which is still a fair name for the scoped claim.
- Part VI: later line 407 is amended, with the leftover named under 1.19. The redundant-routes and interference examples (later lines 431 and 433) stipulate supports and still read correctly.
- Part XIV: the dependence order (later line 718) is amended. Missed: the declared inputs at later line 712 still list the restriction operation of Part VI (see 1.19). The derived list at later line 710 ("Roles, from admitted edits") does not mention the contract; it is a paraphrase and not wrong.
- Part XV: Attack C (later line 731) is amended; the mathematical-error clause at later line 744 says "under their stated assumptions", so hypothesis 4 is covered.
- Part XVI: Derivation 11's displays are missed (section 4).
- Section 9 of the amendments file sends nothing to the owner. Three things should go: the consequence of 1.04 for the block witness, unless the correction keeps deletion apart from setting; the reach of 1.09's first sentence, unless it is confined to roles; and the reach of R1.4 option C into true cases of Derivation 2 (section 5).

## 8. What this check did not cover

- No proof was checked mechanically. My search for Derivation 1 is random over Boolean two-port components with one edit kind per pair and no composition of non-identity edits; Derivation 2 was checked by reasoning and one stated case.
- I did not build an exhaustive search over roles; the two role cases are hand-built counterexamples.
- Derivation 10 was not encoded as organizations with (F1) checked pair by pair. I re-ran the drafter's exchange script and reasoned about the rest. Whether a persistence component is one component over all steps or one per step is not stated; under the draft's definition of setting the first reading forces displacements in S₁ to be changed rules.
- "Assigns" stays undefined, and both an initial-state component and a continuity component constrain a thing's first position; this predates the batch and is noted by the drafter.
- I did not run the kernel, the harness or the test suite, and I did not read specs 00 to 03 beyond the definition of setting in CFS-S04.
- I did not check Derivations 3 to 9 beyond searching them for amended notions.
