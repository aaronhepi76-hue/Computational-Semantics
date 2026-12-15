---
title: "CFS revision, batch 5 (the closing batch): amendments"
created: 2026-12-15
status: draft
method: "LLM-assisted. One research agent wrote the amendments from the final check of the whole draft and the answers recorded in the ledger, checked by script that each applies to the draft as it stood, and re-checked the derivations and attacks the batch touches against the amended text. It did not run the harness or the test suite, did not read the stock-take, the research notes or the book, and did not re-check the derivations no amendment of this batch touches beyond the final check's verdict on them. A sceptic then judged every amendment; the verdicts are in 04_verdicts.md. If the sceptic faulted an amendment, one repair round followed, and the last section of this file records it. The repository owner has not approved any amendment."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
final_check: "semantics/spec/05_revision/final_check/"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 5 (the closing batch): amendments

Nothing in this file edits the later text or the baseline, and no amendment is approved until the owner says so.

## 1. What this file is

This file holds the amendments of the closing batch of the repair of the later text. The batch answers the final check of the whole draft (`final_check/01_formal_core.md`, `final_check/02_rest_and_bookkeeping.md` and the sceptic's `final_check/03_verdicts.md`), points H-01 and H-02 of `semantics/audit/13_harness_audit_package/02_mapping.md`, and questions R5.1 to R5.9 of the ledger (`semantics/spec/04_decision_brief.md`, section 8). The owner answered R5.1 (Decision 5) and R5.3 (Decision 6); the closing batch's rulings 1 to 3 say how this batch reads those answers. Every other answer is the answer recorded for its question, left to the recommendation, and the owner can reverse it.

The amendments apply, in order, after those of batches 1 to 4, by `scripts/build_revision_draft.py`. All 64 are replacements of one line each; six lines are replaced twice (draft lines 33, 354, 584, 610, 729 and 843), the second amendment's old text being the first one's new text, so that an answer resting on its own question can be undone alone. The candidate draft has the same line numbers as the draft it amends (`semantics/spec/05_revision/draft/cfs_revision_draft.md`, 883 lines); every draft line cited below is a line of the candidate draft, built at `.superpowers/audit/2026-12-10-revision/revision/closing_batch/candidate/`. The field "later lines" gives the later-text line of the amended line, or the amendment that inserted it.

The main repair is the rule the owner chose for an account whose answer moves only when it is overwritten (amendments 5.08, 5.17 and 5.56, with the examples checked against it in 5.18, 5.21, 5.22 and 5.44, and the accounts it refuses named at Attack B in 5.62 and 5.63). The other repairs close the final check's serious findings (FC-11, FC-15, FR-13 and FR-21: amendments 5.30, 5.32, 5.47, 5.52, 5.58, 5.61 and 5.64) and its moderate and minor ones. Section 4 re-checks every derivation and attack the batch touches and records the attacks tried on the rule. Section 9 lists for the owner every answer this batch took without the owner, with what it costs; no point is left open except FC-02, which ruling 2 records without a change. Section 11 records the repair round.

## 2. Summary

| Amendment | Kind | Later lines | Findings | Decision | What changes |
|---|---|---|---|---|---|
| 5.01 | replace | 35 | FR-02 | wording | Part 0 calls the five provenances provenances, not kinds. |
| 5.02 | replace | amendment 4.02 (draft line 35) | FR-03 | R5.9 | Part 0 says the semantics represents the finding of a question once its contract and query are fixed, and claims nothing of a question whose constraints are still open. |
| 5.03 | replace | 47 | FR-04 | wording | Part 0 sends worth and aesthetics to the normative relation and the other three items to the declared inputs. |
| 5.04 | replace | 53 | FR-01, FR-05 | R5.8 | Part 0 names the three declared judgments as stated inputs and lists the resource and time indices. |
| 5.05 | replace | 71 | FR-06 | wording | A proof explains only when it meets every condition of an account, with the restatement judgment stated. |
| 5.06 | replace | 73 | FR-04 | wording | Aesthetics goes through the normative relation, a primitive taken as an input. |
| 5.07 | replace | 83 | FR-07 | wording | Part 0's list of load-bearing claims adds the primitive layer to Attack D and adds a mathematical error. |
| 5.08 | replace | 123 | H-01, FC-08 | R5.1 | Part II defines when a component constrains a port at a pair and on a set of pairs; the setting relation constrains no port other than v. |
| 5.09 | replace | amendment 2.03 (draft line 133) | FR-12 | wording | The role paragraph's first use of C points at Part III. |
| 5.10 | replace | amendment 4.03 (draft line 150) | FC-01 | wording | The second downstream condition counts as parts only the edits the rule for unread edits reads, and is unknown where every candidate edit is unread. |
| 5.11 | replace | 252 | FC-16 | wording | Exposed ports named for anchors are not a coordinate of a transport, and (F1) and (F2) read only the ports the maps compute from. |
| 5.12 | replace | 260 | FC-03 | wording | The retention condition may be enacted by the environment or by a learner that represents neither the candidates nor the condition. |
| 5.13 | replace | 266 | FR-02 | wording | An induced transport takes its builder's provenance. |
| 5.14 | replace | 270 | FR-02 | wording | The Accidental clause speaks of histories and processes that the provenance clauses name. |
| 5.15 | replace | 288 | FC-05 | wording | Faithful at a pair is pointed at the fidelity set of Part V. |
| 5.16 | replace | 311 | FR-09 | wording | Where a carrier's history cannot be recovered, the semantics gives no verdict on whether it represents. |
| 5.17 | replace | 354 | H-01, H-02, FC-08 | R5.1 | Non-circular dependence requires every port of the assembled candidate that the query reads to be assigned and every assignment to fall on a constrained port; the witness's translated edit replaces no assigner and no constrainer of such a port, and is measured against the unedited pair of its boundary, which must be in C; a chain is left to the judgment. |
| 5.18 | replace | 366 | FC-06 | wording | A table that encodes every response fares under each condition of (E) as the decomposition it encodes does. |
| 5.19 | replace | 374 | FR-06 | wording | A proof that satisfies (E), its judgment stated, does not thereby answer what caused the result. |
| 5.20 | replace | 390 | FC-07 | wording | The never-firing detector meets a whole-contract standard only with a positive tolerance. |
| 5.21 | replace | 451 | FC-08 | R5.1 | The balances example states its question, who assigns each port, a calibration in its contract, and a witness that replaces no assigner or constrainer of a read port. |
| 5.22 | replace | 467 | H-01 | R5.1 | The odd-order example states the unedited family in its contract and who assigns the determinant; removal of skewness, which replaces no component that assigns or constrains the determinant, is the witness, and removal of oddness, which replaces the determinant's assigner, is not. |
| 5.23 | replace | 477 | FC-09 | wording | Functional transport says that edits act on states by maps that respect composition. |
| 5.24 | replace | 488 | FC-10 | wording | The relation maps into both systems, not onto them. |
| 5.25 | replace | 508 | FR-08 | R5.5 | In Parts IX and X a represented input, distinction, objection, connection, account or organization is carried as input to another process, with no claim under (R) unless the sentence names it. |
| 5.26 | replace | 536 | FR-10 | R5.7 | A receipt is usable unless an exclusion of this paragraph or the next applies; (K2) does not govern receipts. |
| 5.27 | replace | 549 | FR-11, FR-20 | R5.6 | The repertoire is the contents deployable for some declared use task with a nonempty, independently specified input domain; the integration judgment inspects no label. |
| 5.28 | replace | 553 | FR-12 | wording | Build's owned subhistory points at Ownership. |
| 5.29 | replace | 563 | FR-11, FR-12 | R5.6 | A newness verdict reads the deployment inputs of prior contents and is unsettled where one is missing and decides it; (G) points at Origin. |
| 5.30 | replace | 572 | FC-11 | wording | An added pair meets the sufficient condition for inertness only if its edit composes with no edit but the identity and is no composite of two other edits; the target's components outside its declared background replace its active components. |
| 5.31 | replace | 574 | FC-12 | R5.4 | Attempt holds when an active route of the episode runs from a represented input carrying c to a candidate for p or its answer, and nothing more is meant. |
| 5.32 | replace | 584 | FR-13, FR-20 | R5.3 | CreativeCriticalEpisode(s,Δ,h,e) is a complete critical episode of s in h, delimited at e, with change Δ, containing an instance of (G) delimited at some e' ⪯ e within the episode, connected to its inquiry; the judgment inspects no label. |
| 5.33 | replace | amendment 4.29 (draft line 610) | FR-09, FR-14, FR-02 | wording | A selection narrative without pairs gives no verdict; provenance in a mixed lineage is recorded boundary by boundary; Part IV's clauses replace its kinds. |
| 5.34 | replace | amendment 4.31 (draft line 612) | FR-15 | wording | An unstated organization leaves the institutional attribution unsettled exactly where its verdict depends on it. |
| 5.35 | replace | 614 | FR-04 | wording | Part XI takes the normative relation, a primitive, as an input. |
| 5.36 | replace | 626 | FR-04 | wording | The aesthetic relation is taken as an input when aesthetic value is claimed. |
| 5.37 | replace | 640 | FR-12 | wording | Retained realization says the physical module supplies Exec. |
| 5.38 | replace | 668 | FC-03 | wording | A selected provenance's retention condition is enacted by the environment or by such a learner. |
| 5.39 | replace | 710 | FR-01 | R5.8 | Account is derived from fidelity under change and its declared judgment. |
| 5.40 | replace | amendment 4.64 (draft line 712) | FR-04, FR-16 | wording | The declared inputs name a ranking of thinkers in place of a measure of worth, which goes through the normative relation, and name the contents and challenges of universality, pointed at Parts XII and XIII. |
| 5.41 | replace | amendment 3.16 (draft line 714) | FR-17 | wording | The completion rule reaches every verdict of the semantics. |
| 5.42 | replace | 716 | FR-05 | wording | The indices include the resource index and the time index; boundary, continuity, setting, the responder's resources and a contract's scope have one status. |
| 5.43 | replace | amendment 4.63 (draft line 718) | FR-13, FR-18, FR-10 | R5.4 | The dependence order places Attempt, the creative critical episode, active routes and ownership, and places the rest by their definitions. |
| 5.44 | replace | 727 | FC-06 | wording | Attack A's table fares under each condition as the decomposition it encodes does. |
| 5.45 | replace | 731 | FR-19 | wording | Attack C's case refutes Derivations 1 and 2 only where it meets their hypotheses. |
| 5.46 | replace | 784 | FC-13 | wording | Derivation 3's proof reads a member's value as its expectation and uses the differing survivor its claim names. |
| 5.47 | replace | amendment 4.53 (draft line 803) | FC-11 | wording | Derivation 5's two examples of inert additions have edits that compose with no edit but the identity and are no composite of two others. |
| 5.48 | replace | 810 | FC-12, FR-18 | R5.4 | Derivation 6's proof follows the order and each definition. |
| 5.49 | replace | 824 | FR-20 | wording | Derivation 8 transports the stated judgments, which give the same verdict on recoded data. |
| 5.50 | replace | amendment 3.19 (draft line 835) | FC-14 | wording | P's displacement and velocity edits change a continuity rule from their step on, or the initial state at the first step; the occupancy is assigned by a readout that an occlusion replaces. |
| 5.51 | replace | amendment 3.20 (draft line 841) | FC-14 | wording | No member survives where each computes the last occupancy by one fixed function of the earlier occupancies, whatever its translation. |
| 5.52 | replace | amendment 4.65 (draft line 843) | FC-15, FR-21, FR-22, FR-13 | R5.3 | Derivation 10 states every hypothesis its conclusions (G) and (EK) read, and the carrier's contract is C_q. |
| 5.53 | replace | amendment 5.01 (draft line 33) | FC-03 | wording | Part 0's description of selection names the learner beside the environment, as the Selected clause does. |
| 5.54 | replace | 264 | FC-04 | wording | The Constructed clause points to the definition of a target. |
| 5.55 | replace | amendment 2.31 (draft line 330) | H-01 | wording | Part V's opening says that non-circular dependence also reads which component assigns each port. |
| 5.56 | replace | amendment 5.17 (draft line 354) | H-01 | R5.10 | A witness leaves the assembled candidate with a solution at its translated pair; ceasing to be determined covers an answer claimed single that becomes several. |
| 5.57 | replace | amendment 4.10 (draft line 362) | H-01 | wording | The sentence after (E) names the same exception as 5.55. |
| 5.58 | replace | amendment 5.32 (draft line 584) | FR-13 | R5.11 | An instance of (G) is connected to the episode's inquiry when its content is in Result(Δ). |
| 5.59 | replace | amendment 5.33 (draft line 610) | FR-08 | R5.5 | Part XI's represented criticism is criticism that holds the practice as a represented target. |
| 5.60 | replace | 675 | FR-08 | wording | Part XIII's represented target points to the clause that defines it. |
| 5.61 | replace | amendment 4.47 (draft line 720) | FR-13 | R5.12 | The creative-episode class reads a creative critical episode. |
| 5.62 | replace | 729 | H-01 | R5.1 | Attack B names the three kinds of genuine account the rule of non-circular dependence refuses. |
| 5.63 | replace | amendment 5.62 (draft line 729) | H-01 | R5.10 | Attack B names a genuine account whose only contrast leaves no solution. |
| 5.64 | replace | amendment 5.52 (draft line 843) | FR-21, FC-15 | wording | Derivation 10 states the boundary, continuity, resource contract, participant setting, contrasts, occasions and delimiter its conclusions read. |

## 3. The amendments

Each amendment replaces one whole line of the draft as batches 1 to 4 left it, or, for 5.53 to 5.64 where the field "later lines" names an earlier amendment of this batch, the line as that amendment leaves it. The reason field gives the finding and, where a question decides it, its answer.

### Amendment 5.01

- kind: replace
- later lines: 35
- findings: FR-02
- decision: wording
- reason: The five provenances are called provenances, so that kind keeps the one sense of an edit-signature class that Attack C and Derivation 1 make a claim about.

OLD
~~~text
Correspondence between a representation and what it represents is not a primitive here. It is a **relation with a provenance**, directed at a target outside its carrier. A correspondence can be *selected*, retained from varying candidates by a condition the environment enacts on a history of encountered changes; *constructed*, produced by an episode of conjecture and criticism; *induced*, computed from a carrier's own history by a builder that was itself selected or constructed; or merely *declared* by whoever writes the model down. A correspondence with none of these histories is *accidental*. The kinds are told apart by their histories, not their outputs, and the semantics keeps them apart (Part IV). Creativity lives in construction. Selection usually produces the raw material construction works on, directly or through the learners it builds. Declaration is permitted only as a modelling convenience, and a claim about creativity cannot rest on it.
~~~

NEW
~~~text
Correspondence between a representation and what it represents is not a primitive here. It is a **relation with a provenance**, directed at a target outside its carrier. A correspondence can be *selected*, retained from varying candidates by a condition the environment enacts on a history of encountered changes; *constructed*, produced by an episode of conjecture and criticism; *induced*, computed from a carrier's own history by a builder that was itself selected or constructed; or merely *declared* by whoever writes the model down. A correspondence with none of these histories is *accidental*. The provenances are told apart by their histories, not their outputs, and the semantics keeps them apart (Part IV). Creativity lives in construction. Selection usually produces the raw material construction works on, directly or through the learners it builds. Declaration is permitted only as a modelling convenience, and a claim about creativity cannot rest on it.
~~~

### Amendment 5.02

- kind: replace
- later lines: amendment 4.02 (draft line 35)
- findings: FR-03
- decision: R5.9
- derivations: 5
- reason: Part 0 states the limit that Derivation 5 states (draft line 801), in the theory's own voice.

OLD
~~~text
Questions have provenance too. A question, meaning its target, its scope of admitted changes and what it asks, can be found as well as answered, and the semantics represents both (Part III, Derivation 5). This is what separates it from any class that takes questions only as inputs: such a class cannot represent question-finding, and finding a question is a creative act on the same footing as answering one.
~~~

NEW
~~~text
Questions have provenance too. A question, meaning its target, its scope of admitted changes and what it asks, can be found as well as answered, and the semantics represents both once the question's contract and query are fixed; a question whose constraints are still open is not represented as a content, and its finding is not claimed (Part III, Derivation 5). This is what separates it from any class that takes questions only as inputs: such a class cannot represent question-finding, and finding a question is a creative act on the same footing as answering one.
~~~

### Amendment 5.03

- kind: replace
- later lines: 47
- findings: FR-04
- decision: wording
- reason: An objective aesthetics and a measure of worth are read through the normative relation, a primitive taken as an input; the other three items are declared inputs, as Part XIV lists them.

OLD
~~~text
It does not supply an objective aesthetics, a probability of truth, a merit function, a measure of worth, or a ranking of thinkers. Where a claim needs one of these, the semantics takes it as a **declared input** and marks the place (Parts XI, XIV). It does not supply a division of credit among contributors beyond what a history establishes (Part XI).
~~~

NEW
~~~text
It does not supply an objective aesthetics, a probability of truth, a merit function, a measure of worth, or a ranking of thinkers. An objective aesthetics and a measure of worth are claims of worth: where a claim invokes worth, the semantics takes the normative relation, one of its two primitives, as an input and marks the place (Part XI). Where a claim needs a probability of truth, a merit function or a ranking of thinkers, the semantics takes it as a **declared input** and marks the place (Part XIV). It does not supply a division of credit among contributors beyond what a history establishes (Part XI).
~~~

### Amendment 5.04

- kind: replace
- later lines: 53
- findings: FR-01, FR-05
- decision: R5.8
- derivations: 6
- reason: Part 0 says that some claims take stated inputs that are neither primitives, indices nor derived, names the three judgments, and lists the resource and time indices the body uses.

OLD
~~~text
The semantics has two primitives: the **physical module** \(\Theta\), which says what organization a physical occurrence instantiates at a grain, and the **normative relation** \(\mathcal N\), taken as an input wherever a question invokes worth. Grain, boundary, continuity, the contract of admitted changes, and any participant setting on which a claim depends are **declared indices**: every claim is relative to them, and none is a predicate that could be true or false. Everything else is derived, in the order Part XIV states. No predicate meaning "really explains", "is a cause" or "is knowledge" appears anywhere (Derivation 6).
~~~

NEW
~~~text
The semantics has two primitives: the **physical module** \(\Theta\), which says what organization a physical occurrence instantiates at a grain, and the **normative relation** \(\mathcal N\), taken as an input wherever a question invokes worth. Grain, boundary, continuity, the contract of admitted changes, and any participant setting, resource index or time index on which a claim depends are **declared indices**: every claim is relative to them, and none is a predicate that could be true or false. Some claims also take stated inputs that are neither primitives, indices nor derived, which the semantics records and does not supply; among them are three criticizable judgments: that no component of an account merely restates the target's answer, that a representation is integrated into problem-directed activity, and that an episode contains a recognized difficulty (Part XIV). Everything else is derived, in the order Part XIV states. No predicate meaning "really explains", "is a cause" or "is knowledge" appears anywhere (Derivation 6).
~~~

### Amendment 5.05

- kind: replace
- later lines: 71
- findings: FR-06
- decision: wording
- reason: The positive verdict on a proof requires every condition of an account and the restatement judgment, as the body does.

OLD
~~~text
**7. "Mathematics has no interventions."** An admitted change need not be a physical intervention. Removing an axiom, dropping a constraint or changing a dimension are edits on an organization, and fidelity under them is well defined. A proof explains, relative to a question, when its components respond to those edits as the target structure does (Part VII).
~~~

NEW
~~~text
**7. "Mathematics has no interventions."** An admitted change need not be a physical intervention. Removing an axiom, dropping a constraint or changing a dimension are edits on an organization, and fidelity under them is well defined. A proof explains, relative to a question, when it meets every condition of an account on those edits (Part V), its components responding to them as the target structure does, with the judgment stated that none of them merely restates the answer (Part VII).
~~~

### Amendment 5.06

- kind: replace
- later lines: 73
- findings: FR-04
- decision: wording
- reason: Aesthetics is placed under the normative relation with the status Part XIV gives it, a primitive taken as an input.

OLD
~~~text
**8. "Where is aesthetics?"** In Part XI, as a declared normative relation. Artistic effect, artistic purpose and aesthetic reasons get three distinct carriers, and none is defined as another. The semantics does not pretend to know which aesthetic reasons are true.
~~~

NEW
~~~text
**8. "Where is aesthetics?"** In Part XI, through the normative relation, a primitive taken as an input where a claim invokes worth. Artistic effect, artistic purpose and aesthetic reasons get three distinct carriers, and none is defined as another. The semantics does not pretend to know which aesthetic reasons are true.
~~~

### Amendment 5.07

- kind: replace
- later lines: 83
- findings: FR-07
- decision: wording
- reason: Part 0's summary of the load-bearing claims names Attack D's fourth case and the mathematical-error clause that Part XV lists.

OLD
~~~text
The load-bearing claims, in the order of how much falls if they fail, are stated exactly in Part XV together with what would refute each. In short: Attack A, sufficiency of the five conditions of Account; Attack B, their necessity; Attack C, the eliminability of kinds; Attack D, the provenances, their direction at targets, and the underdetermination of selected transports; Attack E, the representability of question-finding; Attack F, the adequacy of social, institutional, and physical realization. Anything else is a detail.
~~~

NEW
~~~text
The load-bearing claims, in the order of how much falls if they fail, are stated exactly in Part XV together with what would refute each. In short: Attack A, sufficiency of the five conditions of Account; Attack B, their necessity; Attack C, the eliminability of kinds; Attack D, the provenances, their direction at targets, the underdetermination of selected transports, and the primitive layer as what explanation operates on; Attack E, the representability of question-finding; Attack F, the adequacy of social, institutional, and physical realization; and a mathematical error, a counterexample to a stated theorem under its stated assumptions. Anything else is a detail.
~~~

### Amendment 5.08

- kind: replace
- later lines: 123
- findings: H-01, FC-08
- decision: R5.1
- reason: Defines constrains exactly and says over which pairs it is taken, as ruling 1 (b) requires, before the rule of non-circular dependence reads it; the setting relation is said to constrain no port other than v, which stays true when the target set is empty.

OLD
~~~text
For a subnetwork \(K\subseteq J\), \(\operatorname{Sol}_K(a,b)\) is defined in the same way on the ports of \(K\) alone. Taken over all subnetworks, these sets form the organization's **solution presheaf**: each \(K\) is assigned \(\operatorname{Sol}_K(a,b)\), and when \(K\subseteq K'\), projecting a solution of \(K'\) onto the ports of \(K\) gives a solution of \(K\). (O) is its value on the whole, the limit of the component relations: the valuations that every component accepts at once. A deleted component imposes the full relation on its ports. An edit **sets** a port \(v\) to a **target set**, a proper subset \(S_v\) of \(X_v\), when it replaces the component assigning \(v\) by the relation \(\{z:z_v\in S_v\}\) on that component's footprint, which constrains \(v\) alone; it does not add an equation beside an incompatible one. Deleting a component therefore sets no port. An edit that sets some port is **port-setting**. A changed rule is a changed component.
~~~

NEW
~~~text
For a subnetwork \(K\subseteq J\), \(\operatorname{Sol}_K(a,b)\) is defined in the same way on the ports of \(K\) alone. Taken over all subnetworks, these sets form the organization's **solution presheaf**: each \(K\) is assigned \(\operatorname{Sol}_K(a,b)\), and when \(K\subseteq K'\), projecting a solution of \(K'\) onto the ports of \(K\) gives a solution of \(K\). (O) is its value on the whole, the limit of the component relations: the valuations that every component accepts at once. A deleted component imposes the full relation on its ports. A component \(j\) **constrains** a port \(v\) of its footprint at a pair \((a,b)\) when \(L_j(a,b)\) contains a valuation of \(V_j\) and omits another that differs from it at \(v\) alone, and it constrains \(v\) on a set of pairs when it does so at some pair of the set. An edit **sets** a port \(v\) to a **target set**, a proper subset \(S_v\) of \(X_v\), when it replaces the component assigning \(v\) by the relation \(\{z:z_v\in S_v\}\) on that component's footprint, which constrains no port other than \(v\); it does not add an equation beside an incompatible one. Deleting a component therefore sets no port. An edit that sets some port is **port-setting**. A changed rule is a changed component.
~~~

### Amendment 5.09

- kind: replace
- later lines: amendment 2.03 (draft line 133)
- findings: FR-12
- decision: wording
- reason: Points the first use of the contract C at its definition.

OLD
~~~text
No role assignment is supplied. A port \(v\) is an **input** under \(A\) when \(A\) contains an edit that sets \(v\) alone, replacing only the component that assigns it. An edit that sets a port is read by a role comparison below only when it sets every port assigned by each component it replaces; where the only edits of \(C\) that a condition below would read are left unread by this rule, the condition is unknown.
~~~

NEW
~~~text
No role assignment is supplied. A port \(v\) is an **input** under \(A\) when \(A\) contains an edit that sets \(v\) alone, replacing only the component that assigns it. An edit that sets a port is read by a role comparison below only when it sets every port assigned by each component it replaces; where the only edits of the contract \(C\) (Part III) that a condition below would read are left unread by this rule, the condition is unknown.
~~~

### Amendment 5.10

- kind: replace
- later lines: amendment 4.03 (draft line 150)
- findings: FC-01
- decision: wording
- reason: The parts of the second downstream condition are only the edits the rule of draft line 133 reads, so lines 133 and 150 give one verdict on the case where every such edit is unread.

OLD
~~~text
A role built from parts, some of them unknown, holds wherever every way of fixing the unknown parts makes it hold, fails wherever every such way makes it fail, and is unknown otherwise. A part of a role whose comparison \(C\) does not supply is unknown. In the second condition of downstream, each pair \((a,b)\) of \(C\) whose edit sets \(w\) alone, replacing only the components that assign the ports it sets, is a part, which holds where \(\operatorname{proj}_u\operatorname{Sol}_D(a,b)=\operatorname{proj}_u\operatorname{Sol}_D(1,b)\), fails where they differ, and is unknown where \(C\) lacks \((1,b)\); the condition fails where \(C\) has no such pair or one of its parts fails, holds where it has one and all of them hold, and is unknown otherwise. Downstream is the conjunction of the dependence and its second condition, and output and observation are conjunctions that include the downstream roles they need, so each of them fails where one of its parts fails, holds where all its parts hold, and is unknown otherwise.
~~~

NEW
~~~text
A role built from parts, some of them unknown, holds wherever every way of fixing the unknown parts makes it hold, fails wherever every such way makes it fail, and is unknown otherwise. A part of a role whose comparison \(C\) does not supply is unknown. In the second condition of downstream, each pair \((a,b)\) of \(C\) whose edit sets \(w\) alone, replacing only the components that assign the ports it sets, and which the rule for unread edits above reads, is a part, which holds where \(\operatorname{proj}_u\operatorname{Sol}_D(a,b)=\operatorname{proj}_u\operatorname{Sol}_D(1,b)\), fails where they differ, and is unknown where \(C\) lacks \((1,b)\); the condition is unknown where \(C\) has pairs whose edit sets \(w\) alone, replacing only the components that assign the ports it sets, and that rule reads none of them, fails where \(C\) has no such pair or one of its parts fails, holds where it has a part and all of them hold, and is unknown otherwise. Downstream is the conjunction of the dependence and its second condition, and output and observation are conjunctions that include the downstream roles they need, so each of them fails where one of its parts fails, holds where all its parts hold, and is unknown otherwise.
~~~

### Amendment 5.11

- kind: replace
- later lines: 252
- findings: FC-16
- decision: wording
- derivations: 11
- reason: A transport is its five coordinates, and the exposed ports named for its anchors are no further coordinate, so the identity law holds as an equality of transports (sceptic's verdict on Derivation 11, first option).

OLD
~~~text
**Composition.** For \(t:D\to E\) with active components \(\Gamma\), and a transport \(t'=(\pi',\tau',\sigma',\lambda',(\phi'_m)_m)\) from \(E|\langle\Gamma\rangle\) to \(F\), the composite \(t'\circ t\) translates by \(\pi'\operatorname{proj}_{V_{\langle\Gamma\rangle}}\pi\), \(\tau'\tau\) and \(\sigma'\sigma\), where, for any organization and set \(U\) of its active components, \(V_{\langle U\rangle}\) is the set of ports of \(U\) and of both background sets; it anchors each active component \(m\) of \(F\) to \(\lambda(\lambda'(m))\), with exposed ports \(\partial\lambda(\lambda'(m))\), and computes each port of \(F\) by composing the maps that compute it. As the source of \(t'\), \(E|\langle\Gamma\rangle\) has both of \(E\)'s background sets as its subnetwork background and no assembly background, so every check of \(t'\) includes all of \(E\)'s declared background, and the anchors of \(t'\) lie in \(\Gamma\). The identity transport on an organization has as its active components those outside its declared background, and anchors each of them to itself, with all its ports exposed.
~~~

NEW
~~~text
**Composition.** For \(t:D\to E\) with active components \(\Gamma\), and a transport \(t'=(\pi',\tau',\sigma',\lambda',(\phi'_m)_m)\) from \(E|\langle\Gamma\rangle\) to \(F\), the composite \(t'\circ t\) translates by \(\pi'\operatorname{proj}_{V_{\langle\Gamma\rangle}}\pi\), \(\tau'\tau\) and \(\sigma'\sigma\), where, for any organization and set \(U\) of its active components, \(V_{\langle U\rangle}\) is the set of ports of \(U\) and of both background sets; it anchors each active component \(m\) of \(F\) to \(\lambda(\lambda'(m))\), with exposed ports \(\partial\lambda(\lambda'(m))\), and computes each port of \(F\) by composing the maps that compute it. As the source of \(t'\), \(E|\langle\Gamma\rangle\) has both of \(E\)'s background sets as its subnetwork background and no assembly background, so every check of \(t'\) includes all of \(E\)'s declared background, and the anchors of \(t'\) lie in \(\Gamma\). The identity transport on an organization has as its active components those outside its declared background, and anchors each of them to itself, with all its ports exposed. A transport is its five coordinates, and the exposed ports named for its anchors are not a further coordinate: two transports with the same coordinates are one transport whichever exposure-complete sets of exposed ports are named for their anchors, each containing the ports from which the maps compute, and (F1) and (F2) give them the same verdicts, since \(\phi_U\) reads only those ports.
~~~

### Amendment 5.12

- kind: replace
- later lines: 260
- findings: FC-03
- decision: wording
- derivations: 3
- reason: The Selected clause names the learner of draft line 266 beside the environment as an enactor of the retention condition, so the clauses read in order give a learner's retention the provenance line 266 states.

OLD
~~~text
**Selected.** There is a population \(\mathcal T\) of candidate transports, present together or one after another, a variation operator \(\mu\) on \(\mathcal T\), a finite history \(H\subseteq C\) of edit–boundary pairs actually encountered, and a **retention condition** \(\rho\) that the environment enacts on the candidates' behaviour at the pairs of \(H\). The transport \(t\) is a member of \(\mathcal T\) that \(\rho\) retained, a survivor of \(H\). No member of the history represents \(t\), \(H\), or \(\rho\). Write \(\operatorname{Sel}(t;\mathcal T,\mu,H,\rho)\), or \(\operatorname{Sel}(t)\) when the data are fixed. The retention condition need not require fidelity. Where errors of different kinds cost differently, it can retain a transport that fails at some pairs of \(H\) by design, as a detector biased toward false alarms fails where nothing was there. A hill-climber that keeps each variant that does better than the last is a population present one member at a time.
~~~

NEW
~~~text
**Selected.** There is a population \(\mathcal T\) of candidate transports, present together or one after another, a variation operator \(\mu\) on \(\mathcal T\), a finite history \(H\subseteq C\) of edit–boundary pairs actually encountered, and a **retention condition** \(\rho\) that the environment, or a learner of the system that represents neither the candidates nor the condition, enacts on the candidates' behaviour at the pairs of \(H\). The transport \(t\) is a member of \(\mathcal T\) that \(\rho\) retained, a survivor of \(H\). No member of the history represents \(t\), \(H\), or \(\rho\). Write \(\operatorname{Sel}(t;\mathcal T,\mu,H,\rho)\), or \(\operatorname{Sel}(t)\) when the data are fixed. The retention condition need not require fidelity. Where errors of different kinds cost differently, it can retain a transport that fails at some pairs of \(H\) by design, as a detector biased toward false alarms fails where nothing was there. A hill-climber that keeps each variant that does better than the last is a population present one member at a time.
~~~

### Amendment 5.13

- kind: replace
- later lines: 266
- findings: FR-02
- decision: wording
- reason: An induced transport takes its builder's provenance, so kind keeps its one sense.

OLD
~~~text
**Induced.** There is a **builder** \(N\), a process of the system that takes the carrier's own history \(e_o\) of inputs and outcomes and returns a transport, with \(t=N(e_o)\), and \(N\) is selected or constructed. Write \(\operatorname{Ind}(t;N,e_o)\). An induced transport takes its builder's kind: it is selected-induced or constructed-induced, and wherever a clause asks for a selected or a constructed transport, an induced one of that kind qualifies, with the carrier's own history added to its builder's. A learner that retains among candidate transports by a condition, representing neither the candidates nor the condition, is a selection process, and what it retains is selected. A builder that computes a transport from the history without retaining among candidates makes induced transports, as a rule does that takes for its reference point whatever point the night sky is seen to turn around.
~~~

NEW
~~~text
**Induced.** There is a **builder** \(N\), a process of the system that takes the carrier's own history \(e_o\) of inputs and outcomes and returns a transport, with \(t=N(e_o)\), and \(N\) is selected or constructed. Write \(\operatorname{Ind}(t;N,e_o)\). An induced transport takes its builder's provenance: it is selected-induced or constructed-induced, and wherever a clause asks for a selected or a constructed transport, an induced one of that provenance qualifies, with the carrier's own history added to its builder's. A learner that retains among candidate transports by a condition, representing neither the candidates nor the condition, is a selection process, and what it retains is selected. A builder that computes a transport from the history without retaining among candidates makes induced transports, as a rule does that takes for its reference point whatever point the night sky is seen to turn around.
~~~

### Amendment 5.14

- kind: replace
- later lines: 270
- findings: FR-02
- decision: wording
- reason: The sibling uses of kinds for the provenances in the Accidental clause name the clauses instead.

OLD
~~~text
**Accidental.** None of the above: a physical transport with no producing history of these kinds, such as a chance match or a duplicate assembled without one. Write \(\operatorname{Acc}(t)\). A choice or retention of a transport by a participant or process that represents it, among candidates that the chooser did not prepare, prepares nothing, however critical the choice, and gives that transport no provenance of its own: the transport keeps the provenance its preparation gave it under these clauses, the choice is recorded as an evaluation (Social and distributed production, below), and a transport that no process of these kinds prepared is accidental, and so makes nothing represent (Representation is derived, below).
~~~

NEW
~~~text
**Accidental.** None of the above: a physical transport with no producing history that these clauses name, such as a chance match or a duplicate assembled without one. Write \(\operatorname{Acc}(t)\). A choice or retention of a transport by a participant or process that represents it, among candidates that the chooser did not prepare, prepares nothing, however critical the choice, and gives that transport no provenance of its own: the transport keeps the provenance its preparation gave it under these clauses, the choice is recorded as an evaluation (Social and distributed production, below), and a transport that no process these clauses name prepared is accidental, and so makes nothing represent (Representation is derived, below).
~~~

### Amendment 5.15

- kind: replace
- later lines: 288
- findings: FC-05
- decision: wording
- reason: Tracking's use of fidelity at a pair points at the fidelity set of Part V.

OLD
~~~text
**Targets.** A **target** of a carrier \(o\) at grain \(\ell\) is an organization \(D\) none of whose components belongs to the organization of \(o\) at \(\ell\), and whose admitted changes on a set \(K\) reach \(o\) only through its inputs: a **coupling** \(\kappa\) sends each pair of \(K\) to the edit–boundary pair it induces at \(o\). Through a content \(c\), \(o\) **tracks** \(D\) at \((a,b)\in K\) when some transport \(t_D:D\to c\) is faithful at \((a,b)\), the transport \(t\) from \(o\)'s organization to \(c\) is faithful at \(\kappa(a,b)\), and the two translate these pairs to the same pair of \(c\): the target's state and the carrier's, each read through \(c\), then agree.
~~~

NEW
~~~text
**Targets.** A **target** of a carrier \(o\) at grain \(\ell\) is an organization \(D\) none of whose components belongs to the organization of \(o\) at \(\ell\), and whose admitted changes on a set \(K\) reach \(o\) only through its inputs: a **coupling** \(\kappa\) sends each pair of \(K\) to the edit–boundary pair it induces at \(o\). Through a content \(c\), \(o\) **tracks** \(D\) at \((a,b)\in K\) when some transport \(t_D:D\to c\) is faithful at \((a,b)\), a pair of its fidelity set (Part V, Fidelity at a standard), the transport \(t\) from \(o\)'s organization to \(c\) is faithful at \(\kappa(a,b)\), and the two translate these pairs to the same pair of \(c\): the target's state and the carrier's, each read through \(c\), then agree.
~~~

### Amendment 5.16

- kind: replace
- later lines: 311
- findings: FR-09
- decision: wording
- reason: The outcome word unknown, outside the vocabulary of verdicts, is replaced by what the sentence means: no verdict and no default.

OLD
~~~text
A declared transport does not make an occurrence represent anything; it makes a modeller assert that it does. An accidental one makes nothing represent: a duplicate assembled by accident, matching a representing system part for part, represents nothing until its own selection, construction or learning gives it directed histories. Representation is a classification by history, not a causal power: two carriers with the same organization and different histories do the same things and differ in what they represent. Where the history cannot be recovered, whether \(o\) represents is unknown, and the semantics supplies no default. A carrier keeps its provenance when present access to it is lost, and a later record derived from the carrier is not a second, independent witness to its history.
~~~

NEW
~~~text
A declared transport does not make an occurrence represent anything; it makes a modeller assert that it does. An accidental one makes nothing represent: a duplicate assembled by accident, matching a representing system part for part, represents nothing until its own selection, construction or learning gives it directed histories. Representation is a classification by history, not a causal power: two carriers with the same organization and different histories do the same things and differ in what they represent. Where the history cannot be recovered, the semantics gives no verdict on whether \(o\) represents, and supplies no default. A carrier keeps its provenance when present access to it is lost, and a later record derived from the carrier is not a second, independent witness to its history.
~~~

### Amendment 5.17

- kind: replace
- later lines: 354
- findings: H-01, H-02, FC-08
- decision: R5.1
- derivations: 1, 2
- reason: Carries out the owner's rule for an account whose answer moves only when it is overwritten (Decision 5, ruling 1 (a) to (c)) and the answer recorded for R5.2, at the level of non-circular dependence; the ports the rule reads are the candidate's, and the edit it reads is the translated one, so that it is decided on translated pairs (ruling 17).

OLD
~~~text
**Non-circular dependence.** The answer follows by evaluating the assembled candidate under its independent boundary conditions. The target's answer does not appear, at the declared grain, as an unanalysed boundary input or as a component; moving an assertion from an input slot into a component named "law" does not discharge this. A component whose role is merely to restate the target's answer is a restatement even if the candidate also contains a genuine account of a different question. There exists \((a,b)\in C\) that removes or replaces a nonempty block of \(\Gamma\) while preserving the other boundary conditions, and that replaces no component assigning a port the query reads, under which the answer profile changes or ceases to be determined in the claimed way. The two requirements are separate: structural non-restatement blocks the answer being hidden in the starting organization, and the block witness shows that active organization does work under change.
~~~

NEW
~~~text
**Non-circular dependence.** The answer follows by evaluating the assembled candidate under its independent boundary conditions. The target's answer does not appear, at the declared grain, as an unanalysed boundary input or as a component; moving an assertion from an input slot into a component named "law" does not discharge this. A component whose role is merely to restate the target's answer is a restatement even if the candidate also contains a genuine account of a different question. Every port of the assembled candidate that the query reads there, through \(\pi\) as (A) reads it, is assigned by a component of the assembled candidate, and each component of the assembled candidate assigns only ports that it constrains on the translated pairs \((\tau(a'),\sigma(b'))\), \((a',b')\in C\) (Part II); where either fails, non-circular dependence fails. There exists \((a,b)\in C\), with the unedited pair \((1,b)\) of the same boundary also in \(C\), that removes or replaces a nonempty block of \(\Gamma\) while preserving the other boundary conditions, and whose translated edit \(\tau(a)\) replaces no component that assigns such a port and none that constrains such a port on the translated pairs, under which the answer profile differs from its value at \((1,b)\) or ceases to be determined in the claimed way. These requirements read each component's own relation: where a replaced component fixes a port from which a port the query reads follows only through other components, these requirements do not exclude the pair, and whether that component merely restates the answer is the judgment of structural non-restatement, so that the account is unsettled there until that judgment is stated. The two requirements are separate: structural non-restatement blocks the answer being hidden in the starting organization, and the block witness shows that active organization does work under change.
~~~

### Amendment 5.18

- kind: replace
- later lines: 366
- findings: FC-06
- decision: wording
- reason: The table is an account exactly when the decomposition it encodes is one, its assignment and the restatement judgment included, and not on (F1) alone.

OLD
~~~text
A **table of observed answers** has no component whose relation is replaced by an intervention; it fails (F1) under any contract containing one. A table that genuinely encodes an organization's response to every admitted change is not a table in that sense: it satisfies (F1) as a decomposition does, and, with the judgment stated that none of its components merely restates the answer (Part V), it is an account. The word "table" settles nothing; the response under the admitted changes does.
~~~

NEW
~~~text
A **table of observed answers** has no component whose relation is replaced by an intervention; it fails (F1) under any contract containing one. A table that genuinely encodes an organization's response to every admitted change is not a table in that sense: it fares under each condition of (E) as the decomposition it encodes does, its assignment of ports and the judgment that none of its components merely restates the answer (Part V) included, and it is an account exactly when that decomposition is one. The word "table" settles nothing; the response under the admitted changes does.
~~~

### Amendment 5.19

- kind: replace
- later lines: 374
- findings: FR-06
- decision: wording
- reason: The sentence on a proof gives no positive verdict without the restatement judgment; it says what a proof that satisfies (E) does not thereby do.

OLD
~~~text
(E) does not exclude a true mechanism guessed for bad reasons; the reasons for adopting it are assessed elsewhere (Part IX). It does not prefer an elegant account to a less elegant one with the same fidelity. It does not reject a coarse dependence for omitting finer workings or an instrument: an account at a coarse grain is an account of the coarse question, and its strength is fixed by its contract, not by what a finer contract would add. A proof answering "why does this follow under these rules?" satisfies (E) for that question without answering "what caused this?"; depth is question-relative and (E) measures none of it. Breadth can be read off a transport: the queries it answers on a contract, \(\operatorname{QRange}_C(t)=\{\mathcal Q:\text{(A) holds for }\mathcal Q\text{ on }C\}\), and a transport with the wider range answers more of what can be asked of its target on that contract. (F1) and (F2) mention no query, so two faithful transports can differ in range, as a coarse model and a fine one do.
~~~

NEW
~~~text
(E) does not exclude a true mechanism guessed for bad reasons; the reasons for adopting it are assessed elsewhere (Part IX). It does not prefer an elegant account to a less elegant one with the same fidelity. It does not reject a coarse dependence for omitting finer workings or an instrument: an account at a coarse grain is an account of the coarse question, and its strength is fixed by its contract, not by what a finer contract would add. A proof that satisfies (E) for "why does this follow under these rules?", with the judgment stated that none of its components merely restates the answer, does not thereby answer "what caused this?"; depth is question-relative and (E) measures none of it. Breadth can be read off a transport: the queries it answers on a contract, \(\operatorname{QRange}_C(t)=\{\mathcal Q:\text{(A) holds for }\mathcal Q\text{ on }C\}\), and a transport with the wider range answers more of what can be asked of its target on that contract. (F1) and (F2) mention no query, so two faithful transports can differ in range, as a coarse model and a fine one do.
~~~

### Amendment 5.20

- kind: replace
- later lines: 390
- findings: FC-07
- decision: wording
- reason: A detector that never fires does not meet a standard whose tolerance is zero, so the sentence is said of standards with a positive tolerance.

OLD
~~~text
Scoring each contrast class separately is what stops a rare contrast from being bought with a common one. A detector that never fires meets any standard scored over \(C\) as a whole once the case it is meant to detect is rare enough, and fails every standard with a class made of the pairs where that case is present. On a countable contract, exact fidelity is the standard whose classes are the singletons of \(C\), each given positive measure, with \(\varepsilon=0\).
~~~

NEW
~~~text
Scoring each contrast class separately is what stops a rare contrast from being bought with a common one. A detector that never fires meets any standard scored over \(C\) as a whole with a positive tolerance once the case it is meant to detect is rare enough, and fails every standard with a class made of the pairs where that case is present. On a countable contract, exact fidelity is the standard whose classes are the singletons of \(C\), each given positive measure, with \(\varepsilon=0\).
~~~

### Amendment 5.21

- kind: replace
- later lines: 451
- findings: FC-08
- decision: R5.1
- reason: States the question, assignment, contract and witness on which the two balances are an account under the rule of draft line 354 (ruling 1 (d)).

OLD
~~~text
For the two balances \(M=\begin{pmatrix}1&1&0\\1&0&1\end{pmatrix}\) on nonnegative masses \((x,b_A,b_B)\), the kernel is spanned by \((1,-1,-1)\); the readings identify \(b_B-b_A\) and not \(x\). With the judgment stated that no component, each a balance's linear relation, merely restates the answer, this is an account of a limitation. "Set \(b_B=0\) because it gives the mass I favour" is not an inference from the readings; its support is circular though its content might be true.
~~~

NEW
~~~text
For the two balances \(M=\begin{pmatrix}1&1&0\\1&0&1\end{pmatrix}\) on nonnegative masses \((x,b_A,b_B)\), the kernel is spanned by \((1,-1,-1)\); the readings identify \(b_B-b_A\) and not \(x\). For the question whether the readings identify \(x\), with each mass held nonnegative by a component that assigns it, each reading assigned by its balance, a contract of the unedited pair and of an edit that sets \(b_A\) to a known value, a calibration under which the readings identify \(x\), and the judgment stated that no component, each a balance's linear relation or a bound on a mass, merely restates the answer, this is an account of a limitation: the calibration replaces only the component of \(b_A\), which neither assigns nor constrains a port the query reads. "Set \(b_B=0\) because it gives the mass I favour" is not an inference from the readings; its support is circular though its content might be true.
~~~

### Amendment 5.22

- kind: replace
- later lines: 467
- findings: H-01
- decision: R5.1
- reason: Checks the odd-order example against the rule of draft line 354 and states the unedited family in its contract (ruling 1 (d), R5.2); removal of oddness replaces the determinant's assigner, so it is no witness under the answer recorded for R2.9 either.

OLD
~~~text
Question: why is every odd-order real skew-symmetric matrix singular? Contract, a formal one: remove skewness; remove oddness; remove both; field arithmetic and determinant–invertibility held fixed. The full Leibniz expansion with skewness substituted satisfies (F1) and (F2): every intermediate product is a determinant suborganization whose hidden ports project away. It satisfies (A): the answer is the absence of invertible matrices in the family, and under each contrast the family contains one. Non-circular dependence is witnessed by \(I_3\) under removal of skewness and by \(\begin{pmatrix}0&1\\-1&0\end{pmatrix}\) under removal of oddness. Non-vacuity is witnessed by any nonzero odd skew matrix. No component merely restates the answer: each is an entry, a product of entries or a sum of such products, and none is the singularity asked about. The expansion is an account. That a three-line proof is shorter is not a sixth condition.
~~~

NEW
~~~text
Question: why is every odd-order real skew-symmetric matrix singular? Contract, a formal one: the unedited family; remove skewness; remove oddness; remove both; field arithmetic and determinant–invertibility held fixed. The full Leibniz expansion with skewness substituted satisfies (F1) and (F2): every intermediate product is a determinant suborganization whose hidden ports project away. It satisfies (A): the answer is the absence of invertible matrices in the family, and under each contrast the family contains one. The query reads only the determinant, which the final sum assigns; each product and sum assigns the port it computes, and no other component assigns a port. Non-circular dependence is witnessed by \(I_3\) under removal of skewness, which replaces no component that assigns or constrains the determinant; under removal of oddness the answer changes too, as \(\begin{pmatrix}0&1\\-1&0\end{pmatrix}\) shows, but that edit replaces the sum, which assigns the determinant, and is no witness. Non-vacuity is witnessed by any nonzero odd skew matrix. No component merely restates the answer: each is an entry, a product of entries or a sum of such products, and none is the singularity asked about. The expansion is an account. That a three-line proof is shorter is not a sixth condition.
~~~

### Amendment 5.23

- kind: replace
- later lines: 477
- findings: FC-09
- decision: wording
- reason: Defines the actions the functional transport reads and the property its extension to compositions needs.

OLD
~~~text
**Functional transport.** If \(\pi\circ S_a=T_{\tau(a)}\circ\pi\) for every generator \(a\), the same holds for every admitted finite composition with matching scopes. *Proof.* \(\pi S_bS_a=T_{\tau(b)}\pi S_a=T_{\tau(b)}T_{\tau(a)}\pi\); induct. ∎ Here \(\tau\) is a homomorphism of edits and \(\pi\) is equivariant along it: equivariance on generators extends to everything they generate.
~~~

NEW
~~~text
**Functional transport.** Let the edits act on the states of the two systems by maps \(S_a\) and \(T_{a'}\) that respect composition, \(S_{ba}=S_bS_a\) and \(T_{b'a'}=T_{b'}T_{a'}\) wherever the composite is admitted. If \(\pi\circ S_a=T_{\tau(a)}\circ\pi\) for every generator \(a\), the same holds for every admitted finite composition with matching scopes. *Proof.* \(\pi S_bS_a=T_{\tau(b)}\pi S_a=T_{\tau(b)}T_{\tau(a)}\pi\); induct. ∎ Here \(\tau\) is a homomorphism of edits and \(\pi\) is equivariant along it: equivariance on generators extends to everything they generate.
~~~

### Amendment 5.24

- kind: replace
- later lines: 488
- findings: FC-10
- decision: wording
- reason: A bisimulation's projections need not be surjective.

OLD
~~~text
Forward preservation alone gives one-sided abstraction; both together make \(\sim\) a bisimulation: viewed as a system of its own, the relation maps onto both systems, and every step on either side lifts along its map. Composition of relations preserves both directions when intermediate scopes agree.
~~~

NEW
~~~text
Forward preservation alone gives one-sided abstraction; both together make \(\sim\) a bisimulation: viewed as a system of its own, the relation maps into both systems, and every step on either side lifts along its map. Composition of relations preserves both directions when intermediate scopes agree.
~~~

### Amendment 5.25

- kind: replace
- later lines: 508
- findings: FR-08
- decision: R5.5
- derivations: 6
- reason: Says once, for Parts IX and X, that a represented item is represented in the operational sense of a represented target and makes no claim under (R) unless the sentence names (R).

OLD
~~~text
**Histories.** A history \(h\) is a set of occurrences with an acyclic causal precedence \(\prec_h\) and a physical interpretation supplying process occurrences, their ports, and the connections actually instantiated. An **active route** is a connected subnetwork of actual occurrences joining a represented input to an operative result, whose components satisfy the applicable relations and which has nonconstant dependence on the represented distinction under the declared contrasts. A route that started and did no work, or that was already at rest when the result occurred, is not active for that result; whether a route is active is read from the history, not from the result.
~~~

NEW
~~~text
**Histories.** A history \(h\) is a set of occurrences with an acyclic causal precedence \(\prec_h\) and a physical interpretation supplying process occurrences, their ports, and the connections actually instantiated. An **active route** is a connected subnetwork of actual occurrences joining a represented input to an operative result, whose components satisfy the applicable relations and which has nonconstant dependence on the represented distinction under the declared contrasts. A route that started and did no work, or that was already at rest when the result occurred, is not active for that result; whether a route is active is read from the history, not from the result. In this Part and Part X, a represented input, distinction, objection, connection, account or organization, what an organization represents as bearing on a target, and the representation such a phrase speaks of are represented in the sense of a represented target (Part IV, Constructed): carried as input to a process other than the one that exploits it. Such a phrase makes no claim under (R) and reads no map class or interpretation; a sentence that names (R), as deployment does, makes one.
~~~

### Amendment 5.26

- kind: replace
- later lines: 536
- findings: FR-10
- decision: R5.7
- reason: Keeps the three uses of usable apart: a receipt is usable unless an exclusion applies, (K2) is said of an argument's application, and the usability of a task is Part XII's.

OLD
~~~text
**Receipts.** An evidence leaf is a reference to an event with an interpreted claim. A receipt is a derivation tree over leaves. For \(\varphi\), \(R^+_s(\varphi)\) and \(R^-_s(\varphi)\) are the usable receipts \(s\) holds for and against it. Negation exchanges them; missing evidence stays missing. A record reconstructed from the claim it is meant to support is not a receipt for that claim, and supports generated from a conclusion are not receipts for it however many there are.
~~~

NEW
~~~text
**Receipts.** An evidence leaf is a reference to an event with an interpreted claim. A receipt is a derivation tree over leaves. For \(\varphi\), \(R^+_s(\varphi)\) and \(R^-_s(\varphi)\) are the usable receipts \(s\) holds for and against it. Negation exchanges them; missing evidence stays missing. A record reconstructed from the claim it is meant to support is not a receipt for that claim, and supports generated from a conclusion are not receipts for it however many there are. A receipt is usable unless an exclusion of this paragraph or the next applies; (K2) is said of an argument's application and not of a receipt, and the usability of a task is that of Part XII.
~~~

### Amendment 5.27

- kind: replace
- later lines: 549
- findings: FR-11, FR-20
- decision: R5.6
- derivations: 8
- reason: Says what makes a use respect nontrivial by what the text requires of a capability claim (draft line 648), and states for the integration judgment what draft line 362 states for the restatement judgment.

OLD
~~~text
**Deployment.** \(\operatorname{Deploy}_{\beta,\ell}(s,c,\xi;U)\) holds when \(s\) at \(\xi\) holds a representation of \(c\), by (R) a faithful transport with provenance directed at a target, integrated into problem-directed activity and supporting the declared use task \(U\) as a retained capability (Part XII). The repertoire \(\operatorname{RepSet}_{\beta,\ell}(s,\xi)\) is the set of contents deployable in some nontrivial use respect. A system may understand a false theory. A narrow retained use is what it is: it establishes neither the wider understanding it falls short of nor a permanent inability to reach it. Problem-directed activity here, and a recognized difficulty in an episode (below), are read in their ordinary sense, and the semantics defines no notion of a problem. That a representation is integrated into problem-directed activity is a criticizable judgment, stated with its ground, and a declared input of a deployment claim (Part XIV), as the use task \(U\) is: where it has not been stated, the claim is unsettled wherever its verdict depends on it, and a positive verdict on deployment states it.
~~~

NEW
~~~text
**Deployment.** \(\operatorname{Deploy}_{\beta,\ell}(s,c,\xi;U)\) holds when \(s\) at \(\xi\) holds a representation of \(c\), by (R) a faithful transport with provenance directed at a target, integrated into problem-directed activity and supporting the declared use task \(U\) as a retained capability (Part XII). The repertoire \(\operatorname{RepSet}_{\beta,\ell}(s,\xi)\) is the set of contents \(c\) for which \(\operatorname{Deploy}_{\beta,\ell}(s,c,\xi;U)\) holds for some declared use task \(U\) in a nontrivial use respect, one whose capability claim has a nonempty, independently specified input domain (Part XII). A system may understand a false theory. A narrow retained use is what it is: it establishes neither the wider understanding it falls short of nor a permanent inability to reach it. Problem-directed activity here, and a recognized difficulty in an episode (below), are read in their ordinary sense, and the semantics defines no notion of a problem. That a representation is integrated into problem-directed activity is a criticizable judgment, stated with its ground, and a declared input of a deployment claim (Part XIV), as the use task \(U\) is: where it has not been stated, the claim is unsettled wherever its verdict depends on it, and a positive verdict on deployment states it. A judgment that tells apart representations that differ only by a structure-preserving recoding inspects a label and is not this judgment (Derivation 8).
~~~

### Amendment 5.28

- kind: replace
- later lines: 553
- findings: FR-12
- decision: wording
- reason: Points owned at its definition.

OLD
~~~text
**Construction.** \(\operatorname{Build}_{\beta,\ell}(s,c,h,e)\) holds when an actual subhistory owned by \(s\) and delimited at \(e\) prepares a represented organization for explanatory use of \(c\), contains a nontrivial binding construction relevant to that use, and is not a composition of content-preserving transfers. A construction witness identifies the controlled processes, the incoming carriers, the bindings constructed, and the resulting representation. Reconstruction by a learner is construction; relay is not.
~~~

NEW
~~~text
**Construction.** \(\operatorname{Build}_{\beta,\ell}(s,c,h,e)\) holds when an actual subhistory owned by \(s\) (Ownership, below) and delimited at \(e\) prepares a represented organization for explanatory use of \(c\), contains a nontrivial binding construction relevant to that use, and is not a composition of content-preserving transfers. A construction witness identifies the controlled processes, the incoming carriers, the bindings constructed, and the resulting representation. Reconstruction by a learner is construction; relay is not.
~~~

### Amendment 5.29

- kind: replace
- later lines: 563
- findings: FR-11, FR-12
- decision: R5.6
- reason: States the consequence of the answer recorded for R5.6 for newness, and points (G) at its definition.

OLD
~~~text
(New) is assessed at the grain of the content. A notation that makes known contents tractable is not new content at that grain; at the grain of the carrier it is a new organization with edits of its own, and its construction can satisfy (G) there.
~~~

NEW
~~~text
(New) is assessed at the grain of the content. A notation that makes known contents tractable is not new content at that grain; at the grain of the carrier it is a new organization with edits of its own, and its construction can satisfy (G) (Origin, below) there. A verdict of newness reads the deployment of the prior contents, their use tasks and integration judgments included, and is unsettled where it depends on one of these that has not been stated (Part XIV).
~~~

### Amendment 5.30

- kind: replace
- later lines: 572
- findings: FC-11
- decision: wording
- derivations: 5
- reason: Narrows the sufficient condition for an inert added pair to an edit that the homomorphism condition of (F2) ties to no other edit, and names the target's components outside its declared background in place of its active components.

OLD
~~~text
Removing a difference meets a clause only when it changes which candidates satisfy (F1), (F2) and (A) for the question, a candidate on the larger contract being compared with its restriction to the smaller. An addition is **inert** when removing it changes no such candidate. An added pair is inert when it has a matched pair in the contract at the same boundary, a pair already there or the unedited pair of that boundary where that pair is itself in the contract, such that the target's solutions under the added pair, of each set of its active components with the subnetwork background and of the whole, are its solutions under the matched pair, as a renamed duplicate's are, and the query reads each of those solutions at the added pair as it reads it at the matched pair, a reading that reads the pair included (Part V), so that the answer, read as (A) reads it, is the answer at the matched pair: every such candidate can translate the added pair as it translates the matched pair. An unchanged answer alone does not make a pair inert: an added pair under which the target's solutions change and the queried answer does not, an invariance contrast, is substantive wherever a candidate that satisfies those conditions on the smaller contract has no translation of it that satisfies them, and the candidates decide each case. An inert addition or relabelling fails every clause because removing it leaves the inquiry unchanged. The test applies to the added difference, not to whether the whole padded contract remains non-vacuous or sensitive because of content already present. A contract constructed from an available problem is assessed against the prior organization actually available, not against an arbitrarily weaker empty contract invented to make the addition look substantive.
~~~

NEW
~~~text
Removing a difference meets a clause only when it changes which candidates satisfy (F1), (F2) and (A) for the question, a candidate on the larger contract being compared with its restriction to the smaller. An addition is **inert** when removing it changes no such candidate. An added pair is inert when its edit has no composite with an edit other than the identity, on either side, and is not the composite of two edits neither of which is the identity, and it has a matched pair in the contract at the same boundary, a pair already there or the unedited pair of that boundary where that pair is itself in the contract, such that the target's solutions under the added pair, of each set of its components outside its declared background, taken with its subnetwork background, and of the whole, are its solutions under the matched pair, as a renamed duplicate's are, and the query reads each of those solutions at the added pair as it reads it at the matched pair, a reading that reads the pair included (Part V), so that the answer, read as (A) reads it, is the answer at the matched pair: every such candidate can translate the added pair as it translates the matched pair, and the homomorphism condition of (F2) ties that translation to no other. Where the added edit is a factor of another edit or a composite of two others, that condition can fix its translation, and the candidates decide whether the pair is inert. An unchanged answer alone does not make a pair inert: an added pair under which the target's solutions change and the queried answer does not, an invariance contrast, is substantive wherever a candidate that satisfies those conditions on the smaller contract has no translation of it that satisfies them, and the candidates decide each case. An inert addition or relabelling fails every clause because removing it leaves the inquiry unchanged. The test applies to the added difference, not to whether the whole padded contract remains non-vacuous or sensitive because of content already present. A contract constructed from an available problem is assessed against the prior organization actually available, not against an arbitrarily weaker empty contract invented to make the addition look substantive.
~~~

### Amendment 5.31

- kind: replace
- later lines: 574
- findings: FC-12
- decision: R5.4
- derivations: 6
- reason: Gives Attempt its base as a fact of the history: an active route of the episode from a represented input carrying the content to a candidate for the question or its answer.

OLD
~~~text
**Origin.** With \(\operatorname{Attempt}(s,c,p,h,e)\) the relation that \(c\) is actually used to address \(p\),
~~~

NEW
~~~text
**Origin.** With \(\operatorname{Attempt}(s,c,p,h,e)\) the relation that \(c\) is actually used to address \(p\): within the episode of \(s\) in \(h\) delimited at \(e\), an active route (Part IX) runs from a represented input carrying \(c\) to an operative result that is a candidate for \(p\) (Part V) or the answer a candidate gives to \(p\), and nothing more is meant,
~~~

### Amendment 5.32

- kind: replace
- later lines: 584
- findings: FR-13, FR-20
- decision: R5.3
- derivations: 10
- reason: Carries out the owner's answer to R5.3: a creative critical episode is a complete critical episode with an instance of (G), delimited anywhere within the episode so that the instance (EK) names at e_c can be it (ruling 6), and the predicate (EK) reads gets its arguments; the recognized-difficulty judgment inspects no label.

OLD
~~~text
**Episodes.** A complete critical episode contains a recognized difficulty, a target available before its criticism, a conjectural objection, and a content-sensitive response. That an episode contains a recognized difficulty is a criticizable judgment, stated with its ground, and a declared input of a claim that reads a complete critical episode (Part XIV): where it has not been stated, the claim is unsettled wherever its verdict depends on it. A creative critical episode contains an instance of (G) connected to its inquiry. Closing an episode is a decision, not a proof. The episode's social setting may supply the difficulty, the objection, the checking practice, or the standards by which it is closed; each supply is recorded in the history rather than treated as self-generated by the eventual answerer.
~~~

NEW
~~~text
**Episodes.** A complete critical episode contains a recognized difficulty, a target available before its criticism, a conjectural objection, and a content-sensitive response. That an episode contains a recognized difficulty is a criticizable judgment, stated with its ground, and a declared input of a claim that reads a complete critical episode (Part XIV): where it has not been stated, the claim is unsettled wherever its verdict depends on it. A judgment that tells apart episodes that differ only by a structure-preserving recoding inspects a label and is not this judgment (Derivation 8). A **creative critical episode** \(\operatorname{CreativeCriticalEpisode}(s,\Delta,h,e)\) is a complete critical episode of \(s\) in \(h\), delimited at \(e\), whose change is \(\Delta\), and which contains an instance of (G) for \(s\) delimited at some \(e'\preceq_h e\) within the episode, connected to its inquiry. Closing an episode is a decision, not a proof. The episode's social setting may supply the difficulty, the objection, the checking practice, or the standards by which it is closed; each supply is recorded in the history rather than treated as self-generated by the eventual answerer.
~~~

### Amendment 5.33

- kind: replace
- later lines: amendment 4.29 (draft line 610)
- findings: FR-09, FR-14, FR-02
- decision: wording
- reason: Replaces the outcome word incomplete, points the layering at the boundaries it reads, and names Part IV's clauses in place of its kinds.

OLD
~~~text
**Lineages.** A practice retained in a lineage by selection among variants of its carriers, which no member holds as a represented target, has selected provenance at the lineage and no owner. The history of that selection is the record of comparisons among the variants, not of changes applied to one transport. When such a history is used with the selection definitions of Part IV, the record identifies the edit–boundary pairs under which each variant was retained; a narrative about comparisons without those pairs leaves the selection claim incomplete. For Derivation 3, the history \(H\) of the retained practice is the set of pairs under which the retained variant was retained, as the record identifies them. A member who holds the practice by relay holds a dependence with a rule's signature, not an account of why it works, and (EK) holds for no one. Where a member reconstructs the practice and its account, (G) and (EK) are assessed for that member. Where members design some variants, or retain variants by criticism that holds the practice as a represented target, provenance is recorded layer by layer (Part IV): read under the lineage's boundary the practice is a transport of the lineage, and read under a member's boundary a variant is a transport of that member (Part XII), and each has exactly one provenance; a variant designed in an episode whose construction witness prepares it, with the practice available in that episode as a represented target, has constructed provenance, owned by its designer, and a variant said to be designed without such an episode is not thereby constructed; a designer whose design comes before the comparisons and who takes no part in them is not a member of the lineage's selection history; where the variants are retained by comparisons that no member represents, the retained practice has, at the lineage, selected provenance; retention by represented criticism is not selection at the lineage, since a member of its history represents the practice; where an episode's construction witness prepares the retained variant and the practice is available in that episode as a represented target, the variant has constructed provenance, and (G) and (EK) are assessed for the member concerned. Retention by represented criticism prepares nothing and gives the practice no provenance of its own (Part IV): the practice has, at the lineage, the provenance that the clauses of Part IV, read in order under the lineage's boundary, give it from the process that prepared the retained variant, a member's process being a process of the lineage, since the member lies inside its boundary. Where that process is an episode of the kind just named, the practice is constructed at the lineage; where it is a member's selected or constructed builder, the practice is selected-induced or constructed-induced there; where it is an episode in which neither the practice nor its target is available as a represented target, no clause before the accidental one applies, and the practice is accidental at the lineage, as is a practice whose retained variants no process of Part IV's kinds prepared, as when they arose by unintended variation; an accidental practice makes nothing represent there.
~~~

NEW
~~~text
**Lineages.** A practice retained in a lineage by selection among variants of its carriers, which no member holds as a represented target, has selected provenance at the lineage and no owner. The history of that selection is the record of comparisons among the variants, not of changes applied to one transport. When such a history is used with the selection definitions of Part IV, the record identifies the edit–boundary pairs under which each variant was retained; a narrative about comparisons without those pairs leaves the selection claim without a verdict, and the semantics supplies no default. For Derivation 3, the history \(H\) of the retained practice is the set of pairs under which the retained variant was retained, as the record identifies them. A member who holds the practice by relay holds a dependence with a rule's signature, not an account of why it works, and (EK) holds for no one. Where a member reconstructs the practice and its account, (G) and (EK) are assessed for that member. Where members design some variants, or retain variants by criticism that holds the practice as a represented target, provenance is recorded boundary by boundary (Parts IV, XII): read under the lineage's boundary the practice is a transport of the lineage, and read under a member's boundary a variant is a transport of that member (Part XII), and each has exactly one provenance; a variant designed in an episode whose construction witness prepares it, with the practice available in that episode as a represented target, has constructed provenance, owned by its designer, and a variant said to be designed without such an episode is not thereby constructed; a designer whose design comes before the comparisons and who takes no part in them is not a member of the lineage's selection history; where the variants are retained by comparisons that no member represents, the retained practice has, at the lineage, selected provenance; retention by represented criticism is not selection at the lineage, since a member of its history represents the practice; where an episode's construction witness prepares the retained variant and the practice is available in that episode as a represented target, the variant has constructed provenance, and (G) and (EK) are assessed for the member concerned. Retention by represented criticism prepares nothing and gives the practice no provenance of its own (Part IV): the practice has, at the lineage, the provenance that the clauses of Part IV, read in order under the lineage's boundary, give it from the process that prepared the retained variant, a member's process being a process of the lineage, since the member lies inside its boundary. Where that process is an episode of the kind just named, the practice is constructed at the lineage; where it is a member's selected or constructed builder, the practice is selected-induced or constructed-induced there; where it is an episode in which neither the practice nor its target is available as a represented target, no clause before the accidental one applies, and the practice is accidental at the lineage, as is a practice whose retained variants no process that Part IV's clauses name prepared, as when they arose by unintended variation; an accidental practice makes nothing represent there.
~~~

### Amendment 5.34

- kind: replace
- later lines: amendment 4.31 (draft line 612)
- findings: FR-15
- decision: wording
- reason: Ruling 13 of batch 4: the attribution is unsettled where its verdict depends on the unstated organization, in the completion rule's words.

OLD
~~~text
**Institutional production.** A claim can be produced, authorized, criticized, and retained by different participants. Institutional standing records that history. It does not identify an individual who understands the claim, and it does not by itself create a collective subject that knows it, a system under an institutional boundary to which (EK) is attributed. Knowledge is attributed to an institution only by an instance of (EK) with the institution as \(s\) under its declared boundary (Part XII). The attribution states, with that boundary declaration, the organizations by which the institution gives access to evidence, interprets it competently, takes responsibility for the claim, retrieves it and corrects it; they are not conditions of the attribution beyond what the conjuncts of (EK) read, as deployment, where the institution's retained capability rests on a member's account, reads the retrieval routes that carry it (Part XII). An organization that the attribution does not state is an unsupplied part of the institution's organization, and the attribution is unsettled exactly where a conjunct of (EK) depends on it (Part XIV). Where all five are stated, the verdict is that of (EK); where one is stated to be absent, the verdict is also that of (EK), and the absence defeats the attribution only where a conjunct of (EK) fails without it. Public acceptance is social endorsement, not by itself an instance of (EK).
~~~

NEW
~~~text
**Institutional production.** A claim can be produced, authorized, criticized, and retained by different participants. Institutional standing records that history. It does not identify an individual who understands the claim, and it does not by itself create a collective subject that knows it, a system under an institutional boundary to which (EK) is attributed. Knowledge is attributed to an institution only by an instance of (EK) with the institution as \(s\) under its declared boundary (Part XII). The attribution states, with that boundary declaration, the organizations by which the institution gives access to evidence, interprets it competently, takes responsibility for the claim, retrieves it and corrects it; they are not conditions of the attribution beyond what the conjuncts of (EK) read, as deployment, where the institution's retained capability rests on a member's account, reads the retrieval routes that carry it (Part XII). An organization that the attribution does not state is an unsupplied part of the institution's organization, and the attribution is unsettled exactly where its verdict depends on it (Part XIV). Where all five are stated, the verdict is that of (EK); where one is stated to be absent, the verdict is also that of (EK), and the absence defeats the attribution only where a conjunct of (EK) fails without it. Public acceptance is social endorsement, not by itself an instance of (EK).
~~~

### Amendment 5.35

- kind: replace
- later lines: 614
- findings: FR-04
- decision: wording
- reason: Calls the normative relation by its one status, a primitive taken as an input.

OLD
~~~text
**Worth, and the normative relation.** Repairing an obligation establishes that it was repaired; it establishes nothing about whether the obligation, or the question that led to it, was worth having. Where a claim invokes worth, the semantics takes a **normative relation** \(\mathcal N\) as a declared input and marks the place (Part XIV). The aesthetic case is one such invocation: an effect organization \(\mathcal R\subseteq\mathrm{Act}\times K\times F\) over actions, contexts and effects; a purpose \(G\subseteq K\times F\); achievement of the purpose by action \(a\) in context \(k\),
~~~

NEW
~~~text
**Worth, and the normative relation.** Repairing an obligation establishes that it was repaired; it establishes nothing about whether the obligation, or the question that led to it, was worth having. Where a claim invokes worth, the semantics takes the **normative relation** \(\mathcal N\), a primitive, as an input and marks the place (Part XIV). The aesthetic case is one such invocation: an effect organization \(\mathcal R\subseteq\mathrm{Act}\times K\times F\) over actions, contexts and effects; a purpose \(G\subseteq K\times F\); achievement of the purpose by action \(a\) in context \(k\),
~~~

### Amendment 5.36

- kind: replace
- later lines: 626
- findings: FR-04
- decision: wording
- reason: The aesthetic relation, an instance of the normative relation, is taken as an input, in the words of draft line 708.

OLD
~~~text
over actions, contexts, aesthetic reasons and values, declared as a substantive input when aesthetic value is claimed. None is defined as another. The semantics does not derive \(\mathcal N\), and no aesthetics follows from achieving a stated effect.
~~~

NEW
~~~text
over actions, contexts, aesthetic reasons and values, taken as an input when aesthetic value is claimed. None is defined as another. The semantics does not derive \(\mathcal N\), and no aesthetics follows from achieving a stated effect.
~~~

### Amendment 5.37

- kind: replace
- later lines: 640
- findings: FR-12
- decision: wording
- reason: Points Exec, used in (CT1), at the physical module that supplies it.

OLD
~~~text
**Retained realization.** For protocol \(\Pi\), task \(T\), constructor attribute \(\mathcal C\), and enabling conditions \(\chi\),
~~~

NEW
~~~text
**Retained realization.** For protocol \(\Pi\), task \(T\), constructor attribute \(\mathcal C\), and enabling conditions \(\chi\), with \(\operatorname{Exec}\) the executions of a protocol that the physical module supplies (Part XIV),
~~~

### Amendment 5.38

- kind: replace
- later lines: 668
- findings: FC-03
- decision: wording
- derivations: 3
- reason: The sibling of draft line 260 in the physical module names the same enactors of retention.

OLD
~~~text
**Selection in the physical module.** A selected provenance \(\operatorname{Sel}(t;\mathcal T,\mu,H,\rho)\) is a claim about a physical history: a population of realized transports, a physically admitted variation operator, and a retention condition enacted by the environment. An induced provenance adds a builder realized in the system and the carrier's own history. Each is fallible and checkable as any physical claim is. The population is the set of transports the physics and the stated construction admit, fixed before the underdetermination claim; a transport that would need a part every member of the population is built without is not in it.
~~~

NEW
~~~text
**Selection in the physical module.** A selected provenance \(\operatorname{Sel}(t;\mathcal T,\mu,H,\rho)\) is a claim about a physical history: a population of realized transports, a physically admitted variation operator, and a retention condition enacted by the environment or by a learner of the system that represents neither the candidates nor the condition (Part IV). An induced provenance adds a builder realized in the system and the carrier's own history. Each is fallible and checkable as any physical claim is. The population is the set of transports the physics and the stated construction admit, fixed before the underdetermination claim; a transport that would need a part every member of the population is built without is not in it.
~~~

### Amendment 5.39

- kind: replace
- later lines: 710
- findings: FR-01
- decision: R5.8
- derivations: 6
- reason: Part XIV's summary names the declared judgment beside fidelity under change.

OLD
~~~text
Everything else is derived. Roles, from admitted edits and how solutions move under them (Part II). Kinds, from signatures (K), as isomorphism classes. The respect of a question, from its query (Part III). Provenance, from physical history (Parts IV, XII). Targets and directedness, from couplings and the dependence of retention or construction on tracking (Part IV). Representation, from fidelity and directed provenance (R). Accuracy, designed error, malfunction and limit of a carrier's tracking, from tracking and normal conditions (Part IV); the malfunction and limit of a physical organization, from its operating conditions, production and history (Part XII). Account, from fidelity under change (E). Fidelity at a standard, from fidelity set by set (Part V). Understanding, construction, newness, origin, repair, knowledge, capability, usability, recursion, universality, from those. Participant and institutional settings are organizations under Part II, not further primitives.
~~~

NEW
~~~text
Everything else is derived. Roles, from admitted edits and how solutions move under them (Part II). Kinds, from signatures (K), as isomorphism classes. The respect of a question, from its query (Part III). Provenance, from physical history (Parts IV, XII). Targets and directedness, from couplings and the dependence of retention or construction on tracking (Part IV). Representation, from fidelity and directed provenance (R). Accuracy, designed error, malfunction and limit of a carrier's tracking, from tracking and normal conditions (Part IV); the malfunction and limit of a physical organization, from its operating conditions, production and history (Part XII). Account, from fidelity under change and its declared judgment (E). Fidelity at a standard, from fidelity set by set (Part V). Understanding, construction, newness, origin, repair, knowledge, capability, usability, recursion, universality, from those. Participant and institutional settings are organizations under Part II, not further primitives.
~~~

### Amendment 5.40

- kind: replace
- later lines: amendment 4.64 (draft line 712)
- findings: FR-04, FR-16
- decision: wording
- reason: Part XIV's entry names the three items Part 0 sends to it, sends a measure of worth to the normative relation, and names the contents and challenges of a universality claim.

OLD
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract (Part III), and, for the separate claim that a restriction is appropriate, what makes it appropriate, which no condition of an account reads (Part III); the judgment of an account claim that no component merely restates the target's answer (Part V); the family of variations in an assessment of support or boundary (Part VI); the convention of a declared recoding of a carrier (Part VIII); the system boundary, continuity and resource contract of an attribution (Part XII); a mechanistic claim's restriction of the admissible map class that the physical module supplies, where it declares one (Part XII), and the map class of any other claim that ranges over transports (Part IV); the interpretation of a representation claim (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the contrasts under which an active route is read (Part IX); the license, scope, essential premises and their liveness in a standing claim (Part IX); the shared-origin relation of a receipt, with the grain at which it compares causal histories (Part IX), and the evaluator provenance of a receipt; the use task of a deployment claim and its judgment that the representation is integrated into problem-directed activity (Part X); the judgment of a claim that reads a complete critical episode that the episode contains a recognized difficulty (Part X); the independently specified input domain of a capability claim, and the independently specified starting configurations of an achievement claim (Part XII); what a carrier was produced to be, where no population or construction fixes it (Part IV); and, where a claim needs one, a probability of truth, a merit function or a measure of worth (Part 0), which no definition of the semantics reads. An input that another Part names as declared, stated or independently specified for a claim is an input of that claim as the listed ones are, and the rule of the next paragraph reads it so.
~~~

NEW
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract (Part III), and, for the separate claim that a restriction is appropriate, what makes it appropriate, which no condition of an account reads (Part III); the judgment of an account claim that no component merely restates the target's answer (Part V); the family of variations in an assessment of support or boundary (Part VI); the convention of a declared recoding of a carrier (Part VIII); the system boundary, continuity and resource contract of an attribution (Part XII); a mechanistic claim's restriction of the admissible map class that the physical module supplies, where it declares one (Part XII), and the map class of any other claim that ranges over transports (Part IV); the interpretation of a representation claim (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the contrasts under which an active route is read (Part IX); the license, scope, essential premises and their liveness in a standing claim (Part IX); the shared-origin relation of a receipt, with the grain at which it compares causal histories (Part IX), and the evaluator provenance of a receipt; the use task of a deployment claim and its judgment that the representation is integrated into problem-directed activity (Part X); the judgment of a claim that reads a complete critical episode that the episode contains a recognized difficulty (Part X); the independently specified input domain of a capability claim, the independently specified starting configurations of an achievement claim, and the explanatory contents and advanceable challenges of a universality claim, specified independently of the candidate (Parts XII, XIII); what a carrier was produced to be, where no population or construction fixes it (Part IV); and, where a claim needs one, a probability of truth, a merit function or a ranking of thinkers (Part 0), which no definition of the semantics reads; a measure of worth, like an objective aesthetics, is a claim of worth and goes through the normative relation (Part XI). An input that another Part names as declared, stated or independently specified for a claim is an input of that claim as the listed ones are, and the rule of the next paragraph reads it so.
~~~

### Amendment 5.41

- kind: replace
- later lines: amendment 3.16 (draft line 714)
- findings: FR-17
- decision: wording
- reason: The completion rule reads every verdict of the semantics; the kinds it names are examples.

OLD
~~~text
Graded and scoped claims add their own: the standard of a graded claim (Part V), including its uncovered contrast region; the restriction of an omission claim to expected actions (Part VII); a measure over admitted states for a graded claim about information (Part VII). A verdict that depends on one of these is a verdict given the input. An input is missing when it is one of these or of the inputs above and has not been stated (the scope of a contract is missing only when the target's admitted changes have not been supplied, Part III), an index the claim needs that has not been declared, a component relation that has not been supplied (Part II), the decomposition or admissible map class of a mechanistic claim where the physical module has not supplied it (Part XII), or the target's admitted changes where they have not been supplied (Part III). A verdict, whether of an account or of one of its conditions, of a role (Part II), of a standard (Part V), or of a support, critical block or boundary (Part VI), depends on its missing inputs when two joint ways of supplying them, each consistent with what has been supplied, give different verdicts; for a role, unknown is one of the verdicts compared. Where every such way gives the same verdict, that verdict is settled; otherwise the verdict is unsettled, and the semantics says so rather than choosing the input from the verdict wanted.
~~~

NEW
~~~text
Graded and scoped claims add their own: the standard of a graded claim (Part V), including its uncovered contrast region; the restriction of an omission claim to expected actions (Part VII); a measure over admitted states for a graded claim about information (Part VII). A verdict that depends on one of these is a verdict given the input. An input is missing when it is one of these or of the inputs above and has not been stated (the scope of a contract is missing only when the target's admitted changes have not been supplied, Part III), an index the claim needs that has not been declared, a component relation that has not been supplied (Part II), the decomposition or admissible map class of a mechanistic claim where the physical module has not supplied it (Part XII), or the target's admitted changes where they have not been supplied (Part III). A verdict of the semantics, among them one of an account or of one of its conditions, of a role (Part II), of a standard (Part V), or of a support, critical block or boundary (Part VI), depends on its missing inputs when two joint ways of supplying them, each consistent with what has been supplied, give different verdicts; for a role, unknown is one of the verdicts compared. Where every such way gives the same verdict, that verdict is settled; otherwise the verdict is unsettled, and the semantics says so rather than choosing the input from the verdict wanted.
~~~

### Amendment 5.42

- kind: replace
- later lines: 716
- findings: FR-05
- decision: wording
- reason: The list of indices names the resource and time indices the body uses, and says that the indices the list of declared inputs also names, the responder's resources among them, have no second status.

OLD
~~~text
**Indices, not primitives.** Grain \(\ell\), boundary \(\beta\), continuity \(\Omega\), contract \(C\), and, where invoked, participant setting \(\zeta\) are declared indices. Every claim is relative to them; none is a predicate that could be true or false. An index that has not been declared is a missing input when the claim needs it. The participant setting records the conditions under which a claim is made; what is the system's own is decided by the boundary (Part X, Ownership). Grain indexes the part–whole level at which an organization is read. A sketch and its completion at one level are not related by a change of level but by a transport from the completion to the sketch; where the sketch's transport from the target is the composite of the completion's transport from the target with that transport, and the conditions of Derivation 11 hold for the two, the sketch's transport is faithful because they are, and where they fail, for instance where background compatibility fails, no such conclusion is drawn. Refining a model at a level and changing level are two operations, and a claim says which it makes.
~~~

NEW
~~~text
**Indices, not primitives.** Grain \(\ell\), boundary \(\beta\), continuity \(\Omega\), contract \(C\), and, where invoked, participant setting \(\zeta\), the resource index of a reason-use or tractability claim (Part IX) and the time index of a fidelity claim about a target that responds to the system (Part XII) are declared indices. The boundary, continuity and participant setting that the declared inputs name are these indices, the responder's resources that they name are the resource index of a reason-use claim, and the scope of a contract is part of the contract; naming them there gives them no second status. Every claim is relative to them; none is a predicate that could be true or false. An index that has not been declared is a missing input when the claim needs it. The participant setting records the conditions under which a claim is made; what is the system's own is decided by the boundary (Part X, Ownership). Grain indexes the part–whole level at which an organization is read. A sketch and its completion at one level are not related by a change of level but by a transport from the completion to the sketch; where the sketch's transport from the target is the composite of the completion's transport from the target with that transport, and the conditions of Derivation 11 hold for the two, the sketch's transport is faithful because they are, and where they fail, for instance where background compatibility fails, no such conclusion is drawn. Refining a model at a level and changing level are two operations, and a claim says which it makes.
~~~

### Amendment 5.43

- kind: replace
- later lines: amendment 4.63 (draft line 718)
- findings: FR-13, FR-18, FR-10
- decision: R5.4
- derivations: 6
- reason: Places Attempt, the creative critical episode, active routes and ownership in the order, says that provenance reads the episodes, builders and populations its clauses name, names the usability of a task, and says how a predicate the order does not name is placed.

OLD
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those and on the declared judgment that no component merely restates the target's answer. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit of a carrier's tracking depend on (R) and normal conditions, and the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII). (K1) depends on (E); (K2) depends on its declared license, scope, essential premises and their liveness. Deploy depends on (R), (CT1), the declared participant setting, the declared use task and the declared judgment that the representation is integrated into problem-directed activity. Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness against each prior contract in \(\operatorname{RepSet}_{<e}(s,h)\), and so on Deploy, and on (F1), (F2) and (A) for the candidates it compares. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build; a complete critical episode, besides its other conditions, on the declared judgment that it contains a recognized difficulty. (P) depends on histories and active routes. The usability of a receipt depends on histories and on the declared shared-origin relation, and so does the recovery of a carrier's history from records. (EK) depends on (G), (P), (E), Deploy, \(\operatorname{Result}\) and \(\operatorname{ProducesVia}\), which depend on histories, (R), active routes and Deploy. (RC), (U1)–(U3) depend on all of the above, usability and \(\operatorname{Enable}\) included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

NEW
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those and on the declared judgment that no component merely restates the target's answer. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history, read through the episodes, builders and populations its clauses name; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit of a carrier's tracking depend on (R) and normal conditions, and the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII). (K1) depends on (E); (K2) depends on its declared license, scope, essential premises and their liveness. Deploy depends on (R), (CT1), the declared participant setting, the declared use task and the declared judgment that the representation is integrated into problem-directed activity. Usability of a task depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness against each prior contract in \(\operatorname{RepSet}_{<e}(s,h)\), and so on Deploy, and on (F1), (F2) and (A) for the candidates it compares. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); Attempt on histories and active routes; (G) on Attempt, (New) and Build; a complete critical episode, besides its other conditions, on the declared judgment that it contains a recognized difficulty. (P) depends on histories and active routes. Active routes depend on histories and the declared contrasts under which they are read; ownership on histories, the declared boundary and the resource contract. The usability of a receipt depends on histories and on the declared shared-origin relation, and so does the recovery of a carrier's history from records. (EK) depends on a creative critical episode, and so on a complete critical episode and (G), and on (P), (E), Deploy, \(\operatorname{Result}\) and \(\operatorname{ProducesVia}\), which depend on histories, (R), active routes and Deploy. (RC), (U1)–(U3) depend on all of the above, usability and \(\operatorname{Enable}\) included. A predicate the order does not name, such as reason use, scrutinizability, expectation, violation, surprise, a capability or an achievement, is placed by what its definition reads. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

### Amendment 5.44

- kind: replace
- later lines: 727
- findings: FC-06
- decision: wording
- reason: The sibling of draft line 366 in Attack A: the table is an account exactly when the decomposition it encodes is one.

OLD
~~~text
**Attack A — Sufficiency.** A candidate meeting all five conditions of (E) on an admitted contract, with a non-declared transport, that plainly provides no account. Part V says which of the five each classic attempt fails: a table of observed answers fails (F1); a reversed calculation fails (F2) under the production contract; conclusion-as-premise, and an answer that moves only when it is overwritten, fail non-circular dependence. A table that encodes the response to every admitted change, with the judgment stated that no entry merely restates the answer, fails none and is an account, so it is not a counterexample; a new attempt must fail none and still explain nothing.
~~~

NEW
~~~text
**Attack A — Sufficiency.** A candidate meeting all five conditions of (E) on an admitted contract, with a non-declared transport, that plainly provides no account. Part V says which of the five each classic attempt fails: a table of observed answers fails (F1); a reversed calculation fails (F2) under the production contract; conclusion-as-premise, and an answer that moves only when it is overwritten, fail non-circular dependence. A table that encodes the response to every admitted change fares under each condition as the decomposition it encodes does, its assignment of ports and the judgment that no entry merely restates the answer included, so it is an account exactly when that decomposition is one, and is not a counterexample; a new attempt must fail none and still explain nothing.
~~~

### Amendment 5.45

- kind: replace
- later lines: 731
- findings: FR-19
- decision: wording
- derivations: 1, 2
- reason: Attack C's case refutes a derivation only within that derivation's hypotheses, as the mathematical-error clause reads them.

OLD
~~~text
**Attack C — Reinstatement of kinds.** A case where a kind-label distinguishes two accounts that share their anchors, on whose components declared background makes no difference, and that no admitted change distinguishes, and the distinction does explanatory work. This refutes Derivations 1 and 2 and reinstates correspondence as primitive.
~~~

NEW
~~~text
**Attack C — Reinstatement of kinds.** A case where a kind-label distinguishes two accounts that share their anchors, on whose components declared background makes no difference, and that no admitted change distinguishes, and the distinction does explanatory work. Where the case meets the hypotheses of Derivations 1 and 2, it refutes them and reinstates correspondence as primitive; a case outside a derivation's hypotheses refutes that derivation only as the mathematical-error clause below reads it, and otherwise refutes nothing.
~~~

### Amendment 5.46

- kind: replace
- later lines: 784
- findings: FC-13
- decision: wording
- derivations: 3
- reason: The proof of Derivation 3 rests on the differing survivor its claim names, not on relations supplied independently pair by pair, which draft line 115 contradicts, and reads members' values as expectations.

OLD
~~~text
*Proof.* The component relations \(L_j(a,b)\) are supplied independently for each \((a,b)\). Retention on \(H\) depends only on the candidates' behaviour at the pairs of \(H\), so it constrains only \(\{L_j(a,b):(a,b)\in H\}\). Where \(\mathcal T\) contains a transport with \(L_{j}(a,b)\) altered to another admitted relation for one \((a,b)\notin H\), that transport behaves as \(t\) does on \(H\), so \(\rho\), which reads only behaviour on \(H\), treats the two alike; it differs at \((a,b)\), and retention on \(H\) cannot select between them. Where \(\mathcal T\) contains no such transport, \(H\) is silent on the value at \((a,b)\) and the population fixes it. ∎
~~~

NEW
~~~text
*Proof.* A member's value at a pair is the expectation it gives there, the answer of the organization it maps to at the pair its translation sends that pair to (Part IV). Retention on \(H\) depends only on the candidates' behaviour at the pairs of \(H\). A member \(t'\) such as the claim names, retained on \(H\) and agreeing with \(t\) at every pair of \(H\), is treated by \(\rho\), which reads only behaviour on \(H\), as \(t\) is; it differs from \(t\) at \((a,b)\), and retention on \(H\) cannot select between them. Where \(\mathcal T\) contains no such transport, \(H\) is silent on the value at \((a,b)\) and the population fixes it. ∎
~~~

### Amendment 5.47

- kind: replace
- later lines: amendment 4.53 (draft line 803)
- findings: FC-11
- decision: wording
- derivations: 5
- reason: Narrows the two examples of inert additions to edits the homomorphism condition ties to no other edit, as draft line 572 requires.

OLD
~~~text
*Proof.* Give the contract-content ports for its edits, boundaries, query distinctions, target couplings, and obligations, the port for its pairs taking as values the pairs of the contract themselves, each read with the target's organization, so that a value carries the edit and boundary it admits and the target's relations under them; components for its closure, coherence, and dependency conditions, each a relation on those values; and admitted edits that add, remove, or alter those structures. It is then a \(D\) in the sense of (O). An encoding that recorded only whether each of a fixed list of pairs is in the contract would admit a recoding of values carrying one contract onto another that differs from it by a pair, and (New) could not tell them apart; with pairs as values, a recoding must carry each pair onto a pair with corresponding relations, and none carries a contract onto one that adds a pair of a new kind. A representation of the contract-content declares its map class and its interpretation (Part IV). Deploy, Build, and New apply. The local witness required for substantive question construction identifies what the new contract can answer, distinguish, test, or couple that a prior contract available to the episode could not, against each such prior contract. Removing the added difference must change one of those organizations, and with it which candidates satisfy (F1), (F2) and (A) (Part X). An inert relabelling or an inert addition, such as a renamed duplicate of a pair of the contract that the query reads as it reads that pair, or a pair whose solutions and readings are those of the unedited pair of a boundary at which that pair is in the contract, supplies no such change and therefore does not supply originative question-finding. ∎
~~~

NEW
~~~text
*Proof.* Give the contract-content ports for its edits, boundaries, query distinctions, target couplings, and obligations, the port for its pairs taking as values the pairs of the contract themselves, each read with the target's organization, so that a value carries the edit and boundary it admits and the target's relations under them; components for its closure, coherence, and dependency conditions, each a relation on those values; and admitted edits that add, remove, or alter those structures. It is then a \(D\) in the sense of (O). An encoding that recorded only whether each of a fixed list of pairs is in the contract would admit a recoding of values carrying one contract onto another that differs from it by a pair, and (New) could not tell them apart; with pairs as values, a recoding must carry each pair onto a pair with corresponding relations, and none carries a contract onto one that adds a pair of a new kind. A representation of the contract-content declares its map class and its interpretation (Part IV). Deploy, Build, and New apply. The local witness required for substantive question construction identifies what the new contract can answer, distinguish, test, or couple that a prior contract available to the episode could not, against each such prior contract. Removing the added difference must change one of those organizations, and with it which candidates satisfy (F1), (F2) and (A) (Part X). An inert relabelling or an inert addition, such as a renamed duplicate of a pair of the contract that the query reads as it reads that pair, or a pair whose solutions and readings are those of the unedited pair of a boundary at which that pair is in the contract, either with an edit that has no composite with an edit other than the identity and is not the composite of two edits neither of which is the identity, supplies no such change and therefore does not supply originative question-finding. ∎
~~~

### Amendment 5.48

- kind: replace
- later lines: 810
- findings: FC-12, FR-18
- decision: R5.4
- derivations: 6
- reason: The proof of Derivation 6 follows the order and, for a predicate the order does not name, its definition.

OLD
~~~text
*Proof.* By the dependence order of Part XIV, following each definition to its base. ∎
~~~

NEW
~~~text
*Proof.* By the dependence order of Part XIV and, for a predicate the order does not name, by its definition, following each definition to its base. ∎
~~~

### Amendment 5.49

- kind: replace
- later lines: 824
- findings: FR-20
- decision: wording
- derivations: 8
- reason: Derivation 8 names the stated judgments among the transported data and says why its proof carries them.

OLD
~~~text
**Claim.** Transporting all carriers, relations, transports, histories, and contracts, with the declared inputs and indices a claim carries (among them its map class, background partition, standard, interpretation, setting, boundary, resource contract and population, and the obligations of a repair with the occasions each covers), along structure-preserving bijections preserves (E), (G), (P), (EK). *Proof.* Each is a conjunction of equalities and existence claims over the transported data; bijections preserve them. ∎ Put categorically, each is stated without reference to how its objects are labelled, and such statements are carried along isomorphisms. The result does not apply to coarsenings, changed boundaries, or lost event identities.
~~~

NEW
~~~text
**Claim.** Transporting all carriers, relations, transports, histories, and contracts, with the declared inputs and indices a claim carries (among them its map class, background partition, standard, interpretation, setting, boundary, resource contract and population, and the obligations of a repair with the occasions each covers, and the judgments it states), along structure-preserving bijections preserves (E), (G), (P), (EK). *Proof.* Each is a conjunction of equalities and existence claims over the transported data and of stated judgments; bijections preserve the first, and a stated judgment gives the same verdict on data that differ only by such a recoding, since a judgment that tells them apart inspects a label and is not that judgment (Parts V, X). ∎ Put categorically, each is stated without reference to how its objects are labelled, and such statements are carried along isomorphisms. The result does not apply to coarsenings, changed boundaries, or lost event identities.
~~~

### Amendment 5.50

- kind: replace
- later lines: amendment 3.19 (draft line 835)
- findings: FC-14
- decision: wording
- derivations: 10
- reason: Derivation 10's edits of P change rules and initial states and not port settings in the sense of Part II, and the sensory field is assigned by a readout that an occlusion replaces.

OLD
~~~text
Stipulate a primitive layer \(P\): a bounded line of six cells, numbered 0 to 5 with neither modulo wraparound nor hard-wall clamping, watched over three steps; two things, each with a position and a velocity, the first starting at cell 1 and moving one cell a step, the second resting at cell 5; shared-form continuity components that carry each thing's position forward by its velocity, with separate components, which \(P\) does not declare as background, assigning their contingent initial positions and velocities; admitted edits: displace a thing, set a thing's velocity at a step, occlude a cell, swap the two identities, and their compositions. Transitions that would leave the bounded line are outside the contract and are listed as explicit exclusions rather than silently mapped to another cell. The sensory field is the occupancy of cells, which cells are filled, without which thing fills them; an occluded cell shows as empty at every step. Unedited, the occupancy runs \(\{1,5\},\{2,5\},\{3,5\}\).
~~~

NEW
~~~text
Stipulate a primitive layer \(P\): a bounded line of six cells, numbered 0 to 5 with neither modulo wraparound nor hard-wall clamping, watched over three steps; two things, each with a position and a velocity, the first starting at cell 1 and moving one cell a step, the second resting at cell 5; shared-form continuity components that carry each thing's position forward by its velocity, with separate components, which \(P\) does not declare as background, assigning their contingent initial positions and velocities; admitted edits: displace a thing, change a thing's velocity at a step, occlude a cell, swap the two identities, and their compositions. A displacement or velocity change at a step after the first replaces that thing's continuity component by one whose rule changes its position or velocity from that step on, and one at the first step replaces the component assigning that thing's initial state. Transitions that would leave the bounded line are outside the contract and are listed as explicit exclusions rather than silently mapped to another cell. The sensory field is the occupancy of cells, which cells are filled, without which thing fills them, assigned by a readout component that an occlusion replaces by one under which the occluded cell shows as empty at every step. Unedited, the occupancy runs \(\{1,5\},\{2,5\},\{3,5\}\).
~~~

### Amendment 5.51

- kind: replace
- later lines: amendment 3.20 (draft line 841)
- findings: FC-14
- decision: wording
- derivations: 10
- reason: Derivation 10's selection step states the limit on the population's translations under which no member survives, and its composite edit changes a velocity.

OLD
~~~text
Two responses. **Selection:** \(H_0\) is extended to include occlusions; \(\mu\) re-tunes \(t_0\) within its population. Two changes in the extended history show what re-tuning faces. Under the occlusion alone, the occupancy runs \(\{1,5\},\{5\},\{3,5\}\). Under the occlusion composed with setting the first thing's velocity to zero while it is hidden, it runs \(\{1,5\},\{5\},\{5\}\). The two agree up to the last step and differ at it, so no rule that predicts occupancy from earlier occupancy fits both. If the population's transports can only predict from occupancy, no member survives the extended history: the fidelity failure is structural, not parametric, and this is Derivation 3's qualification seen from the other side, a population that admits no survivor at the new change. A population whose variation could add a component carrying a thing through occlusion could be repaired by selection; what the construction response below adds is not structure as such but a represented target open to criticism. **Construction:** a new organization \(S_1\) is built with a persistence component per thing that carries its position and velocity through occlusion, separate components for their contingent initial states and a readout component that assigns the occupancy of the cells from the things' positions, which \(S_1\) declares as assembly background, as inputs and readouts are (Part II), so that declared background makes no difference to the persistence components (Part V), and a transport \(t_1\) from \(P\) whose \(\lambda\) sends each persistence component to that thing's continuity subnetwork and whose \(\tau\) translates a displacement or velocity edit at any step after the first into a change of that component's rule from that step on, since setting the edited port would replace the whole component, translates one at the first step into the same change of the component for that thing's initial state, and translates an occlusion of a cell into the edit of the readout component that shows that cell as empty at every step. The query of \(S_1\) is the occupancy of the cells at each step, read through \(t_1\). The two persistence components share the same form of law; the asymmetric initial-state assignments do not break their kind correspondence because they are not fused into those laws. Under (F1) and (F2), \(t_1\) is faithful on the extended contract, whose stated exclusions also list the edits that stay on the line but whose counterparts, with the two things exchanged, would leave it. By Derivation 1, the persistence components have the signature of things on that contract: they respond to displacement and velocity edits as things do, and are invariant under occlusion as things are. No one declared them to be "objects." They are objects because they respond as objects do to what the contract admits.
~~~

NEW
~~~text
Two responses. **Selection:** \(H_0\) is extended to include occlusions; \(\mu\) re-tunes \(t_0\) within its population. Two changes in the extended history show what re-tuning faces. Under the occlusion alone, the occupancy runs \(\{1,5\},\{5\},\{3,5\}\). Under the occlusion composed with changing the first thing's velocity to zero while it is hidden, it runs \(\{1,5\},\{5\},\{5\}\). The two agree up to the last step and differ at it, so no rule that predicts occupancy from earlier occupancy fits both. If each member of the population computes the last occupancy by one fixed function of the earlier occupancies, whatever edit its translation makes, no member survives the extended history: the fidelity failure is structural, not parametric, and this is Derivation 3's qualification seen from the other side, a population that admits no survivor at the new change. A population whose variation could add a component carrying a thing through occlusion could be repaired by selection; what the construction response below adds is not structure as such but a represented target open to criticism. **Construction:** a new organization \(S_1\) is built with a persistence component per thing that carries its position and velocity through occlusion, separate components for their contingent initial states and a readout component that assigns the occupancy of the cells from the things' positions, which \(S_1\) declares as assembly background, as inputs and readouts are (Part II), so that declared background makes no difference to the persistence components (Part V), and a transport \(t_1\) from \(P\) whose \(\lambda\) sends each persistence component to that thing's continuity subnetwork and whose \(\tau\) translates a displacement or velocity edit at any step after the first into a change of that component's rule from that step on, since setting the edited port would replace the whole component, translates one at the first step into the same change of the component for that thing's initial state, and translates an occlusion of a cell into the edit of the readout component that shows that cell as empty at every step. The query of \(S_1\) is the occupancy of the cells at each step, read through \(t_1\). The two persistence components share the same form of law; the asymmetric initial-state assignments do not break their kind correspondence because they are not fused into those laws. Under (F1) and (F2), \(t_1\) is faithful on the extended contract, whose stated exclusions also list the edits that stay on the line but whose counterparts, with the two things exchanged, would leave it. By Derivation 1, the persistence components have the signature of things on that contract: they respond to displacement and velocity edits as things do, and are invariant under occlusion as things are. No one declared them to be "objects." They are objects because they respond as objects do to what the contract admits.
~~~

### Amendment 5.52

- kind: replace
- later lines: amendment 4.65 (draft line 843)
- findings: FC-15, FR-21, FR-22, FR-13
- decision: R5.3
- derivations: 10
- reason: Derivation 10's closing paragraph states Attempt, newness up to recoding, the four parts of a complete critical episode with the connection of (G) to its inquiry, and the declared use task and retained capability, and writes the carrier's contract with q's letter.

OLD
~~~text
The representation the episode deploys is held by the carrier \(q\) whose organization at the episode's grain is \(S_1\). It names a transport \(r\) from \(S_1\) to a content organization \(Q\) of the two things: a continuity component per thing, which \(r\) anchors in that thing's persistence component with all its ports exposed, and, as assembly background, components for the things' initial states and a readout of the occupancy of the cells. \(r\) sends each port, edit and boundary of \(S_1\) to its counterpart in \(Q\); its contract \(C_o\) is the set of pairs to which \(t_1\) translates the extended contract, and the interpretation of the representation claim is \(r\)'s own translation on \(C_o\). \(r\) is faithful on \(C_o\), since at every pair the two sides of (F1) and of (F2) are counterpart relations. The content \(c\) is made up of \(Q\) and the candidate that has the question \(S_1\) answers, the transport \(t_Q\) that anchors and translates as \(t_1\) does with each part of \(S_1\) replaced by its counterpart in \(Q\), and the continuity components of \(Q\) as its active set; that candidate is an account because the candidate of \(S_1\) is one, the judgment that no component of it merely restates the answer included, since its persistence components carry positions forward from velocities and initial states, its initial-state components fix only the things' starting positions and velocities, and none of them holds the occupancy asked about, which the readout computes from the positions, and \(r\) carries the one onto the other (Derivation 8). If \(S_1\) and \(r\) were built by an owned subhistory containing a nontrivial binding construction, the binding of a persistence component to a continuity subnetwork, which held \(P\) as a represented target and prepared \(r\) for use on \(P\), and \(c\) is not in the prior repertoire, then \(q\) represents \(c\) directed at \(P\) by (R), and (G) holds. If that subhistory's change \(\Delta\) repairs the obligation "possess a deployable account of re-emergence after occlusion" while protecting "predict displacements correctly," through an active route that runs through \(q\)'s representation of \(c\), then (P) holds, \(c\) is in \(\operatorname{Result}(\Delta)\), since \(q\) represents it and the history of \(\Delta\) produced \(q\), and \(\operatorname{ProducesVia}\) holds; and if, besides, the judgments are stated that the surprise at the re-emergence is a difficulty the episode recognizes and that \(q\)'s representation of \(c\) is integrated into the problem-directed activity of predicting where the things re-emerge, then, since the account is adequate on its contract and deployable, (EK) holds.
~~~

NEW
~~~text
The representation the episode deploys is held by the carrier \(q\) whose organization at the episode's grain is \(S_1\). It names a transport \(r\) from \(S_1\) to a content organization \(Q\) of the two things: a continuity component per thing, which \(r\) anchors in that thing's persistence component with all its ports exposed, and, as assembly background, components for the things' initial states and a readout of the occupancy of the cells. \(r\) sends each port, edit and boundary of \(S_1\) to its counterpart in \(Q\); its contract \(C_q\) is the set of pairs to which \(t_1\) translates the extended contract, and the interpretation of the representation claim is \(r\)'s own translation on \(C_q\). \(r\) is faithful on \(C_q\), since at every pair the two sides of (F1) and of (F2) are counterpart relations. The content \(c\) is made up of \(Q\) and the candidate that has the question \(S_1\) answers, the transport \(t_Q\) that anchors and translates as \(t_1\) does with each part of \(S_1\) replaced by its counterpart in \(Q\), and the continuity components of \(Q\) as its active set; that candidate is an account because the candidate of \(S_1\) is one, the judgment that no component of it merely restates the answer included, since its persistence components carry positions forward from velocities and initial states, its initial-state components fix only the things' starting positions and velocities, and none of them holds the occupancy asked about, which the readout computes from the positions, and \(r\) carries the one onto the other (Derivation 8). If \(S_1\) and \(r\) were built by an owned subhistory containing a nontrivial binding construction, the binding of a persistence component to a continuity subnetwork, which held \(P\) as a represented target and prepared \(r\) for use on \(P\), then \(q\) represents \(c\) directed at \(P\) by (R). If, besides, no content of the prior repertoire is carried onto \(c\) by a structure-preserving recoding at the episode's grain, so that (New) holds, and within the episode an active route runs from \(q\), carrying \(c\), to the candidate of \(S_1\) for the question \(p\) of the occupancy of \(P\)'s cells on the extended contract, so that Attempt holds for \(p\), then (G) holds. If that subhistory's change \(\Delta\) repairs the obligation "possess a deployable account of re-emergence after occlusion" while protecting "predict displacements correctly," through an active route that runs through \(q\)'s representation of \(c\), then (P) holds, \(c\) is in \(\operatorname{Result}(\Delta)\), since \(q\) represents it and the history of \(\Delta\) produced \(q\), and \(\operatorname{ProducesVia}\) holds. If, besides, the episode, delimited at \(e\) with change \(\Delta\), is a complete critical episode, with the surprise at the re-emergence as its recognized difficulty and the judgment stated that the episode recognizes it, \(P\) held as a represented target before the episode's criticism, as its conjectural objection the conjecture that no predictor from earlier occupancy fits both runs of the extended history, and as its content-sensitive response the construction of \(S_1\) and \(r\), which answers that objection; if the instance of (G) above is connected to the episode's inquiry, its construction being that response and its content in \(\operatorname{Result}(\Delta)\), so that the episode is a creative critical episode; and if the use task \(U\) of predicting where the things re-emerge after an occlusion is declared, \(q\)'s representation of \(c\) supports it as a retained capability whose capability claim has a nonempty, independently specified input domain, the occlusions and velocity changes of the extended contract (Part XII), and the judgment is stated that this representation is integrated into the problem-directed activity of predicting where the things re-emerge, then, since the account is adequate on its contract and deployable, (EK) holds.
~~~

### Amendment 5.53

- kind: replace
- later lines: amendment 5.01 (draft line 33)
- findings: FC-03
- decision: wording
- derivations: 3
- reason: Part 0's description of selection names the enactors the Selected clause names, the environment or a learner of the system that represents neither the candidates nor the condition (ruling 14 (ii)).

OLD
~~~text
Correspondence between a representation and what it represents is not a primitive here. It is a **relation with a provenance**, directed at a target outside its carrier. A correspondence can be *selected*, retained from varying candidates by a condition the environment enacts on a history of encountered changes; *constructed*, produced by an episode of conjecture and criticism; *induced*, computed from a carrier's own history by a builder that was itself selected or constructed; or merely *declared* by whoever writes the model down. A correspondence with none of these histories is *accidental*. The provenances are told apart by their histories, not their outputs, and the semantics keeps them apart (Part IV). Creativity lives in construction. Selection usually produces the raw material construction works on, directly or through the learners it builds. Declaration is permitted only as a modelling convenience, and a claim about creativity cannot rest on it.
~~~

NEW
~~~text
Correspondence between a representation and what it represents is not a primitive here. It is a **relation with a provenance**, directed at a target outside its carrier. A correspondence can be *selected*, retained from varying candidates by a condition that the environment, or a learner of the system that represents neither the candidates nor the condition, enacts on a history of encountered changes; *constructed*, produced by an episode of conjecture and criticism; *induced*, computed from a carrier's own history by a builder that was itself selected or constructed; or merely *declared* by whoever writes the model down. A correspondence with none of these histories is *accidental*. The provenances are told apart by their histories, not their outputs, and the semantics keeps them apart (Part IV). Creativity lives in construction. Selection usually produces the raw material construction works on, directly or through the learners it builds. Declaration is permitted only as a modelling convenience, and a claim about creativity cannot rest on it.
~~~

### Amendment 5.54

- kind: replace
- later lines: 264
- findings: FC-04
- decision: wording
- reason: The Constructed clause points to the definition of a target, which fixes which organization a transport targets (ruling 14 (iv), determined repair W5.4).

OLD
~~~text
**Constructed.** There is an episode (Part X) whose construction witness prepares \(t\), and in which \(t\), or the organization it targets, is available as a represented target: it is carried as input to some process of the episode other than the one that exploits it, in particular to a critic. A process that exploits a regularity, however well, does not thereby make the regularity available to any other process. Write \(\operatorname{Con}(t;h,e)\).
~~~

NEW
~~~text
**Constructed.** There is an episode (Part X) whose construction witness prepares \(t\), and in which \(t\), or the organization it targets (Targets, below), is available as a represented target: it is carried as input to some process of the episode other than the one that exploits it, in particular to a critic. A process that exploits a regularity, however well, does not thereby make the regularity available to any other process. Write \(\operatorname{Con}(t;h,e)\).
~~~

### Amendment 5.55

- kind: replace
- later lines: amendment 2.31 (draft line 330)
- findings: H-01
- decision: wording
- reason: The sentence that each condition of an account is a condition on supplied relations under change names its exception exactly: non-circular dependence also reads which component assigns each port (ruling 14 (i)).

OLD
~~~text
An explanatory candidate for question \(p\) is an organization \(E\), a transport \(t=(\pi,\tau,\sigma,\lambda,(\phi_k)_k)\) from \(D\) to \(E\), and an identified set \(\Gamma\) of active commitments in \(E\). Subnetwork evaluation \(E|U\) includes subnetwork background; assembled evaluation \(E|\langle\Gamma\rangle\) includes subnetwork and assembly background (Part II). Write \(\mathcal E=(E,p,t,\Gamma)\). It satisfies \(\operatorname{Account}(\mathcal E)\), also written \(\operatorname{Account}(E,p,t,\Gamma)\), exactly when the following five conditions hold, each, except structural non-restatement within non-circular dependence, a condition on supplied relations under the changes in \(C\). The conditions evaluate \(E\) only through \(E|U\) and \(E|\langle\Gamma\rangle\), so an error in a part that does no work, outside \(\Gamma\) and both background sets, does not count against the account (Part I).
~~~

NEW
~~~text
An explanatory candidate for question \(p\) is an organization \(E\), a transport \(t=(\pi,\tau,\sigma,\lambda,(\phi_k)_k)\) from \(D\) to \(E\), and an identified set \(\Gamma\) of active commitments in \(E\). Subnetwork evaluation \(E|U\) includes subnetwork background; assembled evaluation \(E|\langle\Gamma\rangle\) includes subnetwork and assembly background (Part II). Write \(\mathcal E=(E,p,t,\Gamma)\). It satisfies \(\operatorname{Account}(\mathcal E)\), also written \(\operatorname{Account}(E,p,t,\Gamma)\), exactly when the following five conditions hold, each, except structural non-restatement within non-circular dependence, a condition on supplied relations under the changes in \(C\), and non-circular dependence also a condition on which component assigns each port (Part II). The conditions evaluate \(E\) only through \(E|U\) and \(E|\langle\Gamma\rangle\), so an error in a part that does no work, outside \(\Gamma\) and both background sets, does not count against the account (Part I).
~~~

### Amendment 5.56

- kind: replace
- later lines: amendment 5.17 (draft line 354)
- findings: H-01
- decision: R5.10
- derivations: 10, Attack A, Attack B
- reason: A witness of non-circular dependence leaves the assembled candidate with a solution at its translated pair, and the words ceases to be determined in the claimed way cover an answer claimed single that the solutions there give more than one value (ruling 7).

OLD
~~~text
**Non-circular dependence.** The answer follows by evaluating the assembled candidate under its independent boundary conditions. The target's answer does not appear, at the declared grain, as an unanalysed boundary input or as a component; moving an assertion from an input slot into a component named "law" does not discharge this. A component whose role is merely to restate the target's answer is a restatement even if the candidate also contains a genuine account of a different question. Every port of the assembled candidate that the query reads there, through \(\pi\) as (A) reads it, is assigned by a component of the assembled candidate, and each component of the assembled candidate assigns only ports that it constrains on the translated pairs \((\tau(a'),\sigma(b'))\), \((a',b')\in C\) (Part II); where either fails, non-circular dependence fails. There exists \((a,b)\in C\), with the unedited pair \((1,b)\) of the same boundary also in \(C\), that removes or replaces a nonempty block of \(\Gamma\) while preserving the other boundary conditions, and whose translated edit \(\tau(a)\) replaces no component that assigns such a port and none that constrains such a port on the translated pairs, under which the answer profile differs from its value at \((1,b)\) or ceases to be determined in the claimed way. These requirements read each component's own relation: where a replaced component fixes a port from which a port the query reads follows only through other components, these requirements do not exclude the pair, and whether that component merely restates the answer is the judgment of structural non-restatement, so that the account is unsettled there until that judgment is stated. The two requirements are separate: structural non-restatement blocks the answer being hidden in the starting organization, and the block witness shows that active organization does work under change.
~~~

NEW
~~~text
**Non-circular dependence.** The answer follows by evaluating the assembled candidate under its independent boundary conditions. The target's answer does not appear, at the declared grain, as an unanalysed boundary input or as a component; moving an assertion from an input slot into a component named "law" does not discharge this. A component whose role is merely to restate the target's answer is a restatement even if the candidate also contains a genuine account of a different question. Every port of the assembled candidate that the query reads there, through \(\pi\) as (A) reads it, is assigned by a component of the assembled candidate, and each component of the assembled candidate assigns only ports that it constrains on the translated pairs \((\tau(a'),\sigma(b'))\), \((a',b')\in C\) (Part II); where either fails, non-circular dependence fails. There exists \((a,b)\in C\), with the unedited pair \((1,b)\) of the same boundary also in \(C\), that removes or replaces a nonempty block of \(\Gamma\) while preserving the other boundary conditions, and whose translated edit \(\tau(a)\) replaces no component that assigns such a port and none that constrains such a port on the translated pairs, at whose translation \((\tau(a),\sigma(b))\) the assembled candidate has a solution, and under which the answer profile differs from its value at \((1,b)\) or ceases to be determined in the claimed way, as an answer that the claim gives as a single value does where the solutions at that pair give it more than one. These requirements read each component's own relation: where a replaced component fixes a port from which a port the query reads follows only through other components, these requirements do not exclude the pair, and whether that component merely restates the answer is the judgment of structural non-restatement, so that the account is unsettled there until that judgment is stated. The two requirements are separate: structural non-restatement blocks the answer being hidden in the starting organization, and the block witness shows that active organization does work under change.
~~~

### Amendment 5.57

- kind: replace
- later lines: amendment 4.10 (draft line 362)
- findings: H-01
- decision: wording
- reason: The restating sentence after (E) names its exception exactly: non-circular dependence also reads which component assigns each port (ruling 14 (i)).

OLD
~~~text
Every conjunct is a condition on how supplied relations behave under the changes in \(C\), except structural non-restatement within non-circular dependence. Whether a component merely restates the target's answer is a criticizable judgment, read through the cases this Part decides ("\(p\) because \(p\)" and the bell beside the tide), and the semantics supplies no rule that certifies it, as it supplies none for the appropriateness of a scope (Part III). The judgment is a declared input of an account claim (Part XIV): where it has not been stated, the account is unsettled wherever its verdict depends on it, and a positive verdict on an account states it. None inspects a label: candidates that differ only by a structure-preserving recoding receive the same verdict on each condition (Derivation 8), and a judgment that tells such candidates apart inspects a label and is not this judgment.
~~~

NEW
~~~text
Every conjunct is a condition on how supplied relations behave under the changes in \(C\), except structural non-restatement within non-circular dependence, and non-circular dependence also reads which component assigns each port, which is part of the organization's data (Part II). Whether a component merely restates the target's answer is a criticizable judgment, read through the cases this Part decides ("\(p\) because \(p\)" and the bell beside the tide), and the semantics supplies no rule that certifies it, as it supplies none for the appropriateness of a scope (Part III). The judgment is a declared input of an account claim (Part XIV): where it has not been stated, the account is unsettled wherever its verdict depends on it, and a positive verdict on an account states it. None inspects a label: candidates that differ only by a structure-preserving recoding receive the same verdict on each condition (Derivation 8), and a judgment that tells such candidates apart inspects a label and is not this judgment.
~~~

### Amendment 5.58

- kind: replace
- later lines: amendment 5.32 (draft line 584)
- findings: FR-13
- decision: R5.11
- derivations: 10
- reason: Says what connects the instance of (G) to the episode's inquiry by the candidate that adds no condition to (EK) beyond its own conjuncts: the content of the instance is in the result of the episode's change (ruling 8).

OLD
~~~text
**Episodes.** A complete critical episode contains a recognized difficulty, a target available before its criticism, a conjectural objection, and a content-sensitive response. That an episode contains a recognized difficulty is a criticizable judgment, stated with its ground, and a declared input of a claim that reads a complete critical episode (Part XIV): where it has not been stated, the claim is unsettled wherever its verdict depends on it. A judgment that tells apart episodes that differ only by a structure-preserving recoding inspects a label and is not this judgment (Derivation 8). A **creative critical episode** \(\operatorname{CreativeCriticalEpisode}(s,\Delta,h,e)\) is a complete critical episode of \(s\) in \(h\), delimited at \(e\), whose change is \(\Delta\), and which contains an instance of (G) for \(s\) delimited at some \(e'\preceq_h e\) within the episode, connected to its inquiry. Closing an episode is a decision, not a proof. The episode's social setting may supply the difficulty, the objection, the checking practice, or the standards by which it is closed; each supply is recorded in the history rather than treated as self-generated by the eventual answerer.
~~~

NEW
~~~text
**Episodes.** A complete critical episode contains a recognized difficulty, a target available before its criticism, a conjectural objection, and a content-sensitive response. That an episode contains a recognized difficulty is a criticizable judgment, stated with its ground, and a declared input of a claim that reads a complete critical episode (Part XIV): where it has not been stated, the claim is unsettled wherever its verdict depends on it. A judgment that tells apart episodes that differ only by a structure-preserving recoding inspects a label and is not this judgment (Derivation 8). A **creative critical episode** \(\operatorname{CreativeCriticalEpisode}(s,\Delta,h,e)\) is a complete critical episode of \(s\) in \(h\), delimited at \(e\), whose change is \(\Delta\), and which contains an instance of (G) for \(s\) delimited at some \(e'\preceq_h e\) within the episode, connected to its inquiry: the content of that instance is in \(\operatorname{Result}(\Delta)\) (Part XI). Closing an episode is a decision, not a proof. The episode's social setting may supply the difficulty, the objection, the checking practice, or the standards by which it is closed; each supply is recorded in the history rather than treated as self-generated by the eventual answerer.
~~~

### Amendment 5.59

- kind: replace
- later lines: amendment 5.33 (draft line 610)
- findings: FR-08
- decision: R5.5
- reason: Part XI's represented criticism is said in the sense of a represented target, as the answer recorded for R5.5 reads represented in Parts IX and X (ruling 14 (iii)).

OLD
~~~text
**Lineages.** A practice retained in a lineage by selection among variants of its carriers, which no member holds as a represented target, has selected provenance at the lineage and no owner. The history of that selection is the record of comparisons among the variants, not of changes applied to one transport. When such a history is used with the selection definitions of Part IV, the record identifies the edit–boundary pairs under which each variant was retained; a narrative about comparisons without those pairs leaves the selection claim without a verdict, and the semantics supplies no default. For Derivation 3, the history \(H\) of the retained practice is the set of pairs under which the retained variant was retained, as the record identifies them. A member who holds the practice by relay holds a dependence with a rule's signature, not an account of why it works, and (EK) holds for no one. Where a member reconstructs the practice and its account, (G) and (EK) are assessed for that member. Where members design some variants, or retain variants by criticism that holds the practice as a represented target, provenance is recorded boundary by boundary (Parts IV, XII): read under the lineage's boundary the practice is a transport of the lineage, and read under a member's boundary a variant is a transport of that member (Part XII), and each has exactly one provenance; a variant designed in an episode whose construction witness prepares it, with the practice available in that episode as a represented target, has constructed provenance, owned by its designer, and a variant said to be designed without such an episode is not thereby constructed; a designer whose design comes before the comparisons and who takes no part in them is not a member of the lineage's selection history; where the variants are retained by comparisons that no member represents, the retained practice has, at the lineage, selected provenance; retention by represented criticism is not selection at the lineage, since a member of its history represents the practice; where an episode's construction witness prepares the retained variant and the practice is available in that episode as a represented target, the variant has constructed provenance, and (G) and (EK) are assessed for the member concerned. Retention by represented criticism prepares nothing and gives the practice no provenance of its own (Part IV): the practice has, at the lineage, the provenance that the clauses of Part IV, read in order under the lineage's boundary, give it from the process that prepared the retained variant, a member's process being a process of the lineage, since the member lies inside its boundary. Where that process is an episode of the kind just named, the practice is constructed at the lineage; where it is a member's selected or constructed builder, the practice is selected-induced or constructed-induced there; where it is an episode in which neither the practice nor its target is available as a represented target, no clause before the accidental one applies, and the practice is accidental at the lineage, as is a practice whose retained variants no process that Part IV's clauses name prepared, as when they arose by unintended variation; an accidental practice makes nothing represent there.
~~~

NEW
~~~text
**Lineages.** A practice retained in a lineage by selection among variants of its carriers, which no member holds as a represented target, has selected provenance at the lineage and no owner. The history of that selection is the record of comparisons among the variants, not of changes applied to one transport. When such a history is used with the selection definitions of Part IV, the record identifies the edit–boundary pairs under which each variant was retained; a narrative about comparisons without those pairs leaves the selection claim without a verdict, and the semantics supplies no default. For Derivation 3, the history \(H\) of the retained practice is the set of pairs under which the retained variant was retained, as the record identifies them. A member who holds the practice by relay holds a dependence with a rule's signature, not an account of why it works, and (EK) holds for no one. Where a member reconstructs the practice and its account, (G) and (EK) are assessed for that member. Where members design some variants, or retain variants by criticism that holds the practice as a represented target, provenance is recorded boundary by boundary (Parts IV, XII): read under the lineage's boundary the practice is a transport of the lineage, and read under a member's boundary a variant is a transport of that member (Part XII), and each has exactly one provenance; a variant designed in an episode whose construction witness prepares it, with the practice available in that episode as a represented target, has constructed provenance, owned by its designer, and a variant said to be designed without such an episode is not thereby constructed; a designer whose design comes before the comparisons and who takes no part in them is not a member of the lineage's selection history; where the variants are retained by comparisons that no member represents, the retained practice has, at the lineage, selected provenance; retention by represented criticism, criticism that holds the practice as a represented target (Part IV, Constructed), is not selection at the lineage, since a member of its history represents the practice; where an episode's construction witness prepares the retained variant and the practice is available in that episode as a represented target, the variant has constructed provenance, and (G) and (EK) are assessed for the member concerned. Retention by represented criticism prepares nothing and gives the practice no provenance of its own (Part IV): the practice has, at the lineage, the provenance that the clauses of Part IV, read in order under the lineage's boundary, give it from the process that prepared the retained variant, a member's process being a process of the lineage, since the member lies inside its boundary. Where that process is an episode of the kind just named, the practice is constructed at the lineage; where it is a member's selected or constructed builder, the practice is selected-induced or constructed-induced there; where it is an episode in which neither the practice nor its target is available as a represented target, no clause before the accidental one applies, and the practice is accidental at the lineage, as is a practice whose retained variants no process that Part IV's clauses name prepared, as when they arose by unintended variation; an accidental practice makes nothing represent there.
~~~

### Amendment 5.60

- kind: replace
- later lines: 675
- findings: FR-08
- decision: wording
- reason: Part XIII's one use of represented, a represented target, points to the clause that defines it (ruling 14 (iii)).

OLD
~~~text
**Scrutinizability.** An aspect \(\mathfrak d\) of a system's practice is scrutinizable at \(\xi\) when there is an owned, admitted continuation in which a description of \(\mathfrak d\) becomes a represented target, criticism can be directed at it, and the result can affect its operative use. Contracts and transports are among the scrutinizable aspects.
~~~

NEW
~~~text
**Scrutinizability.** An aspect \(\mathfrak d\) of a system's practice is scrutinizable at \(\xi\) when there is an owned, admitted continuation in which a description of \(\mathfrak d\) becomes a represented target (Part IV, Constructed), criticism can be directed at it, and the result can affect its operative use. Contracts and transports are among the scrutinizable aspects.
~~~

### Amendment 5.61

- kind: replace
- later lines: amendment 4.47 (draft line 720)
- findings: FR-13
- decision: R5.12
- reason: The creative-episode class reads a creative critical episode, the one sense the owner's answer to R5.3 gives the name (ruling 9).

OLD
~~~text
**Membership.** The base class: interpretations supplying these data with correct typing, satisfying physical realization wherever a physical attribution is made. The creative-episode class: base interpretations with an instance of (G) connected to a critical episode. The knowledge-creation class: an instance of (EK). The recursive class: (RC). The universal class: (U3). A single originative act does not place its author in the universal class. A group output, an institutional endorsement, or a shared linguistic form does not by itself supply membership for any candidate, an individual or a group under a group boundary (Part XII).
~~~

NEW
~~~text
**Membership.** The base class: interpretations supplying these data with correct typing, satisfying physical realization wherever a physical attribution is made. The creative-episode class: base interpretations with a creative critical episode (Part X). The knowledge-creation class: an instance of (EK). The recursive class: (RC). The universal class: (U3). A single originative act does not place its author in the universal class. A group output, an institutional endorsement, or a shared linguistic form does not by itself supply membership for any candidate, an individual or a group under a group boundary (Part XII).
~~~

### Amendment 5.62

- kind: replace
- later lines: 729
- findings: H-01
- decision: R5.1
- derivations: Attack B
- reason: Attack B names the genuine accounts that the rule of non-circular dependence refuses, and what the first must add to pass (ruling 12).

OLD
~~~text
**Attack B — Necessity.** A genuine explanation whose organization no transport can preserve under any admitted contract. Eliminative explanation (Part VII) is the exposed case.
~~~

NEW
~~~text
**Attack B — Necessity.** A genuine explanation whose organization no transport can preserve under any admitted contract. Eliminative explanation (Part VII) is the exposed case. Non-circular dependence (Part V) exposes three more: a genuine account whose only contrast also replaces a component that constrains a port the query reads without assigning it, which passes only where its contract also holds a contrast that replaces no such component; one whose query reads a port that no component assigns, such as a factor the contract holds fixed (Part III); and one with a component that assigns a port it constrains at no pair of the contract.
~~~

### Amendment 5.63

- kind: replace
- later lines: amendment 5.62 (draft line 729)
- findings: H-01
- decision: R5.10
- derivations: Attack B
- reason: Attack B names the exposure that the condition of R5.10 creates: a genuine account whose only contrast leaves no solution (ruling 7 (iv), ruling 12).

OLD
~~~text
**Attack B — Necessity.** A genuine explanation whose organization no transport can preserve under any admitted contract. Eliminative explanation (Part VII) is the exposed case. Non-circular dependence (Part V) exposes three more: a genuine account whose only contrast also replaces a component that constrains a port the query reads without assigning it, which passes only where its contract also holds a contrast that replaces no such component; one whose query reads a port that no component assigns, such as a factor the contract holds fixed (Part III); and one with a component that assigns a port it constrains at no pair of the contract.
~~~

NEW
~~~text
**Attack B — Necessity.** A genuine explanation whose organization no transport can preserve under any admitted contract. Eliminative explanation (Part VII) is the exposed case. Non-circular dependence (Part V) exposes three more: a genuine account whose only contrast also replaces a component that constrains a port the query reads without assigning it, which passes only where its contract also holds a contrast that replaces no such component; one whose query reads a port that no component assigns, such as a factor the contract holds fixed (Part III); and one with a component that assigns a port it constrains at no pair of the contract. It also exposes a genuine account whose only contrast is a change under which no solution remains, since a pair at which no solution remains witnesses nothing (Part V).
~~~

### Amendment 5.64

- kind: replace
- later lines: amendment 5.52 (draft line 843)
- findings: FR-21, FC-15
- decision: wording
- derivations: 10
- reason: Derivation 10's closing paragraph states the declared inputs its conclusions read that it left unstated: the boundary, continuity, resource contract and participant setting under which ownership and deployment are read, the contrasts of its active routes, the occasions of its obligations, and the delimiter of its instance of (G) within the episode (ruling 13, ruling 6).

OLD
~~~text
The representation the episode deploys is held by the carrier \(q\) whose organization at the episode's grain is \(S_1\). It names a transport \(r\) from \(S_1\) to a content organization \(Q\) of the two things: a continuity component per thing, which \(r\) anchors in that thing's persistence component with all its ports exposed, and, as assembly background, components for the things' initial states and a readout of the occupancy of the cells. \(r\) sends each port, edit and boundary of \(S_1\) to its counterpart in \(Q\); its contract \(C_q\) is the set of pairs to which \(t_1\) translates the extended contract, and the interpretation of the representation claim is \(r\)'s own translation on \(C_q\). \(r\) is faithful on \(C_q\), since at every pair the two sides of (F1) and of (F2) are counterpart relations. The content \(c\) is made up of \(Q\) and the candidate that has the question \(S_1\) answers, the transport \(t_Q\) that anchors and translates as \(t_1\) does with each part of \(S_1\) replaced by its counterpart in \(Q\), and the continuity components of \(Q\) as its active set; that candidate is an account because the candidate of \(S_1\) is one, the judgment that no component of it merely restates the answer included, since its persistence components carry positions forward from velocities and initial states, its initial-state components fix only the things' starting positions and velocities, and none of them holds the occupancy asked about, which the readout computes from the positions, and \(r\) carries the one onto the other (Derivation 8). If \(S_1\) and \(r\) were built by an owned subhistory containing a nontrivial binding construction, the binding of a persistence component to a continuity subnetwork, which held \(P\) as a represented target and prepared \(r\) for use on \(P\), then \(q\) represents \(c\) directed at \(P\) by (R). If, besides, no content of the prior repertoire is carried onto \(c\) by a structure-preserving recoding at the episode's grain, so that (New) holds, and within the episode an active route runs from \(q\), carrying \(c\), to the candidate of \(S_1\) for the question \(p\) of the occupancy of \(P\)'s cells on the extended contract, so that Attempt holds for \(p\), then (G) holds. If that subhistory's change \(\Delta\) repairs the obligation "possess a deployable account of re-emergence after occlusion" while protecting "predict displacements correctly," through an active route that runs through \(q\)'s representation of \(c\), then (P) holds, \(c\) is in \(\operatorname{Result}(\Delta)\), since \(q\) represents it and the history of \(\Delta\) produced \(q\), and \(\operatorname{ProducesVia}\) holds. If, besides, the episode, delimited at \(e\) with change \(\Delta\), is a complete critical episode, with the surprise at the re-emergence as its recognized difficulty and the judgment stated that the episode recognizes it, \(P\) held as a represented target before the episode's criticism, as its conjectural objection the conjecture that no predictor from earlier occupancy fits both runs of the extended history, and as its content-sensitive response the construction of \(S_1\) and \(r\), which answers that objection; if the instance of (G) above is connected to the episode's inquiry, its construction being that response and its content in \(\operatorname{Result}(\Delta)\), so that the episode is a creative critical episode; and if the use task \(U\) of predicting where the things re-emerge after an occlusion is declared, \(q\)'s representation of \(c\) supports it as a retained capability whose capability claim has a nonempty, independently specified input domain, the occlusions and velocity changes of the extended contract (Part XII), and the judgment is stated that this representation is integrated into the problem-directed activity of predicting where the things re-emerge, then, since the account is adequate on its contract and deployable, (EK) holds.
~~~

NEW
~~~text
The representation the episode deploys is held by the carrier \(q\) whose organization at the episode's grain is \(S_1\). It names a transport \(r\) from \(S_1\) to a content organization \(Q\) of the two things: a continuity component per thing, which \(r\) anchors in that thing's persistence component with all its ports exposed, and, as assembly background, components for the things' initial states and a readout of the occupancy of the cells. \(r\) sends each port, edit and boundary of \(S_1\) to its counterpart in \(Q\); its contract \(C_q\) is the set of pairs to which \(t_1\) translates the extended contract, and the interpretation of the representation claim is \(r\)'s own translation on \(C_q\). \(r\) is faithful on \(C_q\), since at every pair the two sides of (F1) and of (F2) are counterpart relations. The content \(c\) is made up of \(Q\) and the candidate that has the question \(S_1\) answers, the transport \(t_Q\) that anchors and translates as \(t_1\) does with each part of \(S_1\) replaced by its counterpart in \(Q\), and the continuity components of \(Q\) as its active set; that candidate is an account because the candidate of \(S_1\) is one, the judgment that no component of it merely restates the answer included, since its persistence components carry positions forward from velocities and initial states, its initial-state components fix only the things' starting positions and velocities, and none of them holds the occupancy asked about, which the readout computes from the positions, and \(r\) carries the one onto the other (Derivation 8). If \(S_1\) and \(r\) were built by a subhistory of the system \(s\) that holds \(q\), delimited at \(e_c\) and owned by \(s\), containing a nontrivial binding construction, the binding of a persistence component to a continuity subnetwork, which held \(P\) as a represented target and prepared \(r\) for use on \(P\), then \(q\) represents \(c\) directed at \(P\) by (R). Throughout, the boundary, continuity and resource contract of \(s\) and the participant setting of the claim are declared, the processes of that subhistory run inside that boundary and resource contract, so that \(s\) owns it (Part X, Ownership), and each active route named below is read under declared contrasts, those that vary \(q\)'s representation of \(c\), through which it runs, while the rest of the history is held fixed (Part IX). If, besides, no content of the repertoire of \(s\) before \(e_c\) is carried onto \(c\) by a structure-preserving recoding at the episode's grain, so that (New) holds, and within the episode of \(s\) delimited at \(e_c\) an active route runs from \(q\), carrying \(c\), to the candidate of \(S_1\) for the question \(p\) of the occupancy of \(P\)'s cells on the extended contract, so that Attempt holds for \(p\), then (G) holds for \(s\) at \(e_c\). If that subhistory's change \(\Delta\) repairs the obligation "possess a deployable account of re-emergence after occlusion", stated over the occlusions and velocity changes of the extended contract, while protecting "predict displacements correctly," stated over its displacements, through an active route that runs through \(q\)'s representation of \(c\), then (P) holds, \(c\) is in \(\operatorname{Result}(\Delta)\), since \(q\) represents it and the history of \(\Delta\) produced \(q\), and \(\operatorname{ProducesVia}\) holds. If, besides, the episode, delimited at \(e\) with change \(\Delta\), is a complete critical episode, with the surprise at the re-emergence as its recognized difficulty and the judgment stated that the episode recognizes it, \(P\) held as a represented target before the episode's criticism, as its conjectural objection the conjecture that no predictor from earlier occupancy fits both runs of the extended history, and as its content-sensitive response the construction of \(S_1\) and \(r\), which answers that objection; if the instance of (G) above, delimited at \(e_c\preceq_h e\), lies within the episode and is connected to the episode's inquiry, its construction being that response and its content in \(\operatorname{Result}(\Delta)\), so that the episode is a creative critical episode; and if the use task \(U\) of predicting where the things re-emerge after an occlusion is declared, \(q\)'s representation of \(c\) supports it as a retained capability whose capability claim has a nonempty, independently specified input domain, the occlusions and velocity changes of the extended contract (Part XII), and the judgment is stated that this representation is integrated into the problem-directed activity of predicting where the things re-emerge, then, since the account is adequate on its contract and deployable, (EK) holds.
~~~

## 4. Derivations and attacks after the amendments

Each derivation and attack was read again against the candidate draft built after the repair round. "Not touched" means that no amendment of this batch changes a line the derivation or attack reads, and the final check's verdict on it stands; those were not re-derived.

| Derivation or attack | Status | Reason | Script |
|---|---|---|---|
| Derivation 1 | holds as stated | Not touched; Attack C (amendment 5.45) is bound to its hypotheses. | none |
| Derivation 2 | holds as stated | Not touched; Attack C is bound to its hypotheses. | none |
| Derivation 3 | holds as stated | The proof (amendment 5.46) uses the differing survivor the claim names and reads values as expectations; it does not need relations supplied pair by pair. | none |
| Derivation 4 | holds as stated | Not touched. | none |
| Derivation 5 | holds as stated | The claim is one of possibility; its two examples (amendment 5.47) meet the narrowed sufficient condition of draft line 572, which holds on every checked case. | `cb_inert_isolated.py` |
| Derivation 6 | holds as stated | Attempt has a base in histories and active routes (5.31), the creative critical episode and the other predicates are placed (5.43), and the proof follows each definition (5.48); the creative critical episode now also reads Result, which the order places. | none |
| Derivation 7 | holds as stated | Not touched. | none |
| Derivation 8 | holds as stated | The stated judgments are among the transported data, and each of the three is recoding-invariant by its own clause (draft lines 362, 549, 584). | none |
| Derivation 9 | holds as stated | Not touched. | none |
| Derivation 10 | holds with a hypothesis the amended text states | Its runs and the selection step hold on the edits and the limit the text states (5.50, 5.51); (G) and (EK) follow from the hypotheses the closing paragraph states (5.52, 5.64), every declared input they read included; the instance of (G) lies anywhere within the episode (5.32), so the deploying state need not be e; the rule of draft line 354 holds for S1's candidate. | `cb_episode_runs.py` |
| Derivation 11 | holds as stated | A transport is its five coordinates (5.11), so the identity law holds as an equality. | `cb_exposed_ports.py` |
| Attack A | holds as stated | The table is an account exactly when the decomposition it encodes is one (5.18, 5.44); the overwritten answer fails by the rule of draft line 354, including the edit to the empty relation (5.56), or, in a chain, by the judgment. | `cb_nc_rule.py` |
| Attack B | holds with a hypothesis the amended text states | Non-circular dependence asks more (5.17, 5.56); the genuine accounts it refuses are named at Attack B (5.62, 5.63). | `cb_nc_rule.py` |
| Attack C | holds as stated | A case refutes a derivation only within its hypotheses (5.45). | none |
| Attack D | holds as stated | Not touched in Part XV; Part 0 names its fourth case (5.07). | none |
| Attack E | holds as stated | The inert additions it cites are those of draft line 572 as narrowed (5.30). | `cb_inert_isolated.py` |
| Attack F | holds as stated | Not touched. | none |
| The rule of R5.1 | holds with a hypothesis the amended text states | It stops the preset and its variants, the empty-relation edit included, by computable conditions; a chain goes to the judgment; candidates with a nontrivial transport are judged by their own components at the translated pairs (below). | `cb_nc_rule.py` |

### Derivation 3

The proof's first sentence said that component relations are supplied independently pair by pair, which draft line 115 denies. The amended proof reads a member's value at a pair as the expectation it gives there, the answer of the organization it maps to at the translated pair (Part IV), and uses the member the claim itself names: one retained on H, agreeing with t on H and differing at (a,b). Retention reads only H, so it cannot separate the two there. The second case, where the population holds no such member, is unchanged. The claim is unchanged and the corollary is untouched. In the repair round the words "of the kind the claim names" became "such as the claim names", so that "kind" keeps its edit-signature sense.

Draft line 785: "A member's value at a pair is the expectation it gives there"

### Derivation 5

The claim is that a contract-content can be the content of (G) when its construction is substantive; it is a claim of possibility and needs no inert example to hold. Its proof cites two inert additions as what supplies no change. Both are narrowed to an edit that has no composite with any edit but the identity and is not the composite of two other edits, the hypothesis that amendment 5.30 adds to the sufficient condition. On that hypothesis a candidate on the smaller contract extends to the added pair by translating it as the matched pair: no composite ties the new translation to any other, so the homomorphism condition of (F2) still holds, and the added pair's solutions and readings are those of the matched pair, so (F1), (F2) and (A) hold there. `cb_inert_isolated.py` shows that the four cases V1 to V4 of the sceptic each fail the new clause, that every added pair meeting the amended condition in a seeded random family of 400 small models is inert under both readings of the domain of tau (412 checks), and that dropping the isolation clause admits pairs that are not inert (159 of 1,388 checks).

### Derivation 6

Attempt rests on histories and active routes (draft line 574), both of which the order places; the creative critical episode rests on a complete critical episode, with its declared judgment, on (G) and, after amendment 5.58, on Result, all placed (draft line 718); ownership and active routes are placed; the predicates the order does not name are placed by their definitions, and the proof says it follows them (draft line 811). The rule of draft line 354 reads assignment, which is data of the organization (draft line 111), and constraint, which reads the component relations alone (draft line 121).

### Derivation 8

The proof treated every transported datum as an equality or existence claim. The stated judgments are now among the data, and each of the three clauses that make a judgment a declared input says that a judgment telling apart candidates, representations or episodes that differ only by a structure-preserving recoding is not that judgment. So the judgment's verdict is carried along the bijection. The condition of R5.10 is an existence claim over solutions and is carried as the others are.

### Derivation 10

The runs: with the edits of P read as draft line 835 states them, a velocity change after the first step replacing the thing's continuity component, and the occupancy assigned by a readout that an occlusion replaces, the stated runs follow (`cb_episode_runs.py`, all five claims hold).

The selection step: with the limit of draft line 841, that each member computes the last occupancy by one fixed function of the earlier occupancies whatever its translation does, the two runs agree up to the last step and differ at it, so no member fits both.

The rule of draft line 354, checked by hand on S1's candidate: the query reads the occupancy, which the readout assigns, and the readout is assembly background, so it is a component of the assembled candidate; each persistence component assigns the positions it carries forward and constrains them; each initial-state component assigns and fixes an initial state; the readout assigns and constrains the occupancy. A velocity change after the first step replaces a persistence component, which has no read port in its footprint, so it neither assigns nor constrains one; the trajectory it gives is a solution, so the condition of R5.10 holds; it is a witness provided the unedited pair of its boundary is in the extended contract, which the text takes as given (draft line 191 requires only the baseline \((1,b_0)\)) and this batch did not check further. An occlusion replaces the readout, which assigns the occupancy, and is no witness. The same holds for the content's candidate t_Q, which translates as t1 does.

The closing paragraph (draft line 843), after amendments 5.52 and 5.64, states as hypotheses: Build's subhistory, delimited at e_c and owned by the system s that holds q, with its binding construction; newness against the repertoire of s before e_c, up to recoding; Attempt, by an active route within the episode delimited at e_c from q to the candidate of S1 for the question p it names; the four parts of a complete critical episode delimited at e, with the judgment of the recognized difficulty; that the instance of (G), delimited at e_c ⪯ e, lies within the episode and is connected to its inquiry in a way that meets all three candidates of R5.11 (its construction is the episode's response and its content is in Result(Δ)); and Deploy's declared use task, retained capability with its input domain, and integration judgment. Ruling 13 asked that the paragraph also state every declared input its conclusions read. I went through the list of draft line 712 and the indices of draft line 716 one by one:

- read and now stated: the obligations O and P with the occasions each covers (5.64); the restatement judgment of the account (5.52); the system boundary, continuity and resource contract under which Build's subhistory is owned and the capability retained (5.64); the map class (draft line 837 declares the unrestricted class for every claim of the episode that ranges over transports); the interpretation of the representation claim (r's own translation on C_q); the participant setting (5.64); the contrasts under which each active route is read (5.64); the use task and the integration judgment (5.52); the judgment of the recognized difficulty (5.52); the input domain of the capability claim (5.52); the scope of the contract (the extended contract with its stated exclusions, draft lines 835 and 841); the grain (the episode's grain).
- not read by (G) or (EK) here: what makes a restriction appropriate; the family of variations of (S), (B), (D); the convention of a declared recoding; the candidate population (read by the selection step, which states its limit, and not by (G) or (EK)); the responder's recodings and resources (reason use is not claimed); the license, scope, premises and liveness of a standing claim; the shared-origin relation and the evaluator provenance of a receipt; the starting configurations of an achievement claim; the contents and challenges of universality; what a carrier was produced to be (its construction fixes it); a probability of truth, a merit function or a ranking of thinkers; a standard (fidelity is exact); the time index (P does not respond to the system's outputs).

What is still left to the reader: the states ξ ≺ ξ' ⪯ e at which the repair and the deployment are read. The final check's sceptic found that the order of states is not part of FC-15, and the paragraph's hypotheses fix it only through the episode's change; I did not add it. With the instance of (G) delimited at e_c and not at e, (EK) no longer needs the deploying state to be e (ruling 6); (New) at e_c is a hypothesis, so c is not deployed before e_c.

### Derivation 11

The sceptic found that the identity law holds on the reading of a transport as its five coordinates and fails, up to exposed ports, on a second reading. Amendment 5.11 states the first reading and gives the reason it does no harm: the maps compute only from ports that every exposure-complete designation contains, so (F1) and (F2) give the same verdict whichever is named. `cb_exposed_ports.py` checks a small case of both points, and the sceptic's search covers condition 3.

### Attack A

A table that encodes every response is an account exactly when the decomposition it encodes is one, its assignment of ports and the restatement judgment included (draft lines 366 and 727), so a table of that kind is no counterexample unless the decomposition is. An answer that moves only when it is overwritten fails non-circular dependence by a computable requirement in every variant of the preset except the chain (below); in the chain the judgment decides, and the account is unsettled until it is stated. The edit to the empty relation, which passed every computable condition as the drafting left them, fails the condition of R5.10 (amendment 5.56).

### Attack B

Non-circular dependence asks more of an account than it did, and the text now says where (amendments 5.62 and 5.63): a genuine account whose only contrast also replaces a component that constrains a read port without assigning it, which passes where its contract also holds a contrast that replaces no such component; one whose query reads a port no component assigns, such as a factor the contract holds fixed (Part III); one with a component that assigns a port it constrains at no pair of the contract; and one whose only contrast leaves no solution. Ruling 12 placed these at Attack B; that is the place where Part XV states what necessity is exposed to, and draft line 461 already sends the eliminative case there, so I found no better place.

Draft line 729: "Non-circular dependence (Part V) exposes three more"

The eliminative schema of draft line 461 survives as the text words it: where the blocker acts on the coupling ports, the switch-on edit is a witness and leaves solutions (the sceptic's `sk_cb_checks.py`); where a blocker held the effect port itself without assigning it, the rule would exclude the edit, but the line does not describe that modelling.

### Attack C

Attack C's case now refutes Derivations 1 and 2 only where it meets their hypotheses, and a case outside them counts only as the mathematical-error clause reads it.

Draft line 731: "Where the case meets the hypotheses of Derivations 1 and 2, it refutes them and reinstates correspondence as primitive"

### Attack E

Its padding case is an inert addition of draft line 572. Inertness is still defined through the candidates; only the sufficient condition is narrowed, so no verdict of Attack E changes.

### The rule of R5.1 under attack

The rule as it now stands (draft lines 121 and 354): a component constrains a port at a pair when its relation there contains a valuation and omits another that differs from it at that port alone; every port of the assembled candidate that the query reads there must be assigned by a component of the assembled candidate; each component must assign only ports it constrains on the translated pairs of C; and a witness must be a pair of C whose unedited pair is in C, whose translated edit replaces no component that assigns a read port and none that constrains one on those pairs, at whose translation the assembled candidate has a solution, and under which the answer differs from its value at the unedited pair or is no longer the single value the claim gives.

Draft line 354: "Every port of the assembled candidate that the query reads there, through \(\pi\) as (A) reads it, is assigned by a component of the assembled candidate"

Draft line 121: "it constrains \(v\) on a set of pairs when it does so at some pair of the set"

Draft line 354: "at whose translation \((\tau(a),\sigma(b))\) the assembled candidate has a solution"

Every attack tried, and what it showed. Items 1 to 12 are the drafter's; 13 to 15 are the sceptic's; 16 to 23 were added in the repair round. All but 14, 15 and 22 are in `cb_nc_rule.py`, which encodes these lines and, for comparison, the witness clause of draft line 354 as it stood before this batch and the clause without the condition of R5.10; 14 and 15 are in the sceptic's `sk_cb_checks.py`.

1. The preset with `Answer` assigning y (cases C09, F01, F02 of the mapping): no witness, as before. Stopped.
2. The preset with y assigned by no component: the draft as it stood had a witness; the rule fails it by the first requirement. Stopped.
3. The preset with the tautological `Bridge` assigning y (F03): the draft as it stood had a witness; the rule fails it by the second requirement, since the full relation constrains nothing. Stopped.
4. A weak assigner of y (y ≠ 2 on three values) beside a component, not an assigner, that fixes y: the draft as it stood had a witness; the rule finds none, because the overwriting edit replaces a component that constrains y. Stopped; this is ruling 1 (a).
5. A chain: the overwritten component fixes a port m, and an unreplaced component assigns y = m. The computable part holds, and the judgment of structural non-restatement decides; the account is unsettled until the judgment is stated. **Not stopped by the rule.** The chain has the same structure as a genuine account (a coin and a bridge y = x), so no rule that reads each component's own relation can tell them apart; this is ruling 1 (c), and the text says so.
6. A boundary switch: the only contrast is at a boundary whose unedited pair is not in C. No witness, by the answer recorded for R5.2; with the unedited pair added, the answer at the contrast equals its value there, and still no witness. Stopped.
7. An edit that replaces a component that neither assigns nor constrains a read port by the empty relation: without the condition of R5.10 the computable part holds; with it (amendment 5.56) the pair leaves no solution and is no witness. Stopped.
8. A replacing relation that has not been supplied: unsettled, by the completion rule. Neither stopped nor admitted.
9. A genuine account (coin and bridge, the edit replacing the coin): a witness. Admitted, as it should be.
10. The same contrast bundled with an idle component that constrains y without assigning it: no witness. Over-strict: a cost, now named at Attack B (5.62).
11. The two balances of draft line 451, encoded with masses in {-1,0,1,2} held nonnegative by components that assign them: every read port is assigned, every assigner constrains its port, and the calibration, which leaves solutions, is a witness. The example stays an account with the declarations the amended line states (ruling 1 (d)).
12. The odd-order skew-symmetric example of draft line 467, encoded for 3 by 3 matrices with entries in {-1,0,1}, with skewness as a component of its own: the determinant is assigned by the sum, every assigner constrains its port, and the removal of skewness, which leaves solutions, is a witness.
13. A component whose relation depends on a read port but removes no solution of the organization: it constrains that port by the definition of draft line 121, so a contrast that replaces it is no witness. Decided by exclusion; this is the reading of ruling 11 (section 6).
14. The eliminative schema of draft line 461: survives as the text words it (Attack B above).
15. An overwrite through the boundary: excluded, since the witness and its comparison pair share the boundary.
16. Ceasing to be determined: the edit replaces the component fixing x by the full relation, so y, claimed single, takes two values while solutions remain. A witness, as the words of 5.56 say.
17. A pair at which no solution remains, though the answer read there differs from the unedited one: no witness. Stopped, by 5.56; this is the cost named at Attack B (5.63).
18. A candidate with renamed ports and an assembly-background component the target does not have (Y ≠ 2 on a three-valued Y), the edit translated as replacing the coin only: (F2) and (A) hold, and the edit is a witness.
19. The same candidate whose translation of the edit also replaces that extra component, which constrains Y: (F2) and (A) still hold, and the edit is no witness, though the target's own edit replaces only the coin. The rule reads the candidate's own translation, so two faithful candidates of one target can differ under it; the honest one passes.
20. A candidate with an intermediate port and two components the target lacks (Copy1 sets M from X, Copy2 sets Y from M), the edit translated as replacing the coin only: a witness.
21. The same candidate whose translation of the edit also overwrites Copy2, which assigns Y: (F2) and (A) hold, and the edit is no witness. An overwrite hidden in the translation is stopped.
22. The words of the rule on translated pairs: cases 18 to 21 showed that "every port the query reads", as drafted, named ports of the target where the assigners are the candidate's, and that the edit whose replacements the witness clause reads is the translated one. Amendment 5.17 was corrected to say so (ruling 17); no case gave a different verdict under the corrected words.
23. The odd-order example with skewness substituted into the products, as the line describes the candidate: the removal of skewness replaces the products, none of which has the determinant in its footprint, and is a witness. The example is an account on either description, and the corrected 5.22 says only what the witness needs.

What is not stopped: the chain (5), which the text leaves to the judgment, and a replacing relation not supplied (8), which is unsettled. What the rule decides by computation (ruling 1 (e)): on a finite organization with stated relations and assignment, each requirement is a finite check of the component relations at the translated pairs of C, and the witness is a finite search over C, with a finite test that the assembled candidate has a solution at the witnessing pair. The rule reads assignment, which the harness's representation does not carry; section 8 records the differences. A search that finds no counterexample is evidence and not a proof; every case above is a stated case, not a search.

## 5. Every finding of the batch and its outcome

| Finding or point | Outcome | By | Reason |
|---|---|---|---|
| FC-01 | amended | 5.10 | The parts of the second downstream condition are the edits the rule for unread edits reads; lines 133 and 150 give one verdict (`cb_downstream_parts.py`). |
| FC-02 | no change needed | | A consequence of the answers recorded for R1.2 and R2.8, recorded without a change (ruling 2); the rule of R5.1 and the condition of R5.10 are confined to non-circular dependence and do not reach roles, so neither changes FC-02. |
| FC-03 | amended | 5.12, 5.38, 5.53 | The retention condition is enacted by the environment or by a learner that represents neither candidates nor condition, in Part IV, Part XII and Part 0's summary. |
| FC-04 | amended | 5.54 | The final check's sceptic found that the definition of a target fixes which organization a transport targets; the Constructed clause now points to it, as W5.4 asks. |
| FC-05 | amended | 5.15 | Tracking points at the fidelity set. |
| FC-06 | amended | 5.18, 5.44 | A table is an account exactly when the decomposition it encodes is one. |
| FC-07 | amended | 5.20 | The never-firing detector meets a whole-contract standard only with a positive tolerance. |
| FC-08 | amended | 5.21, 5.17 | The balances state question, assignment, contract and witness; checked under the rule. |
| FC-09 | amended | 5.23 | The actions S and T are defined and respect composition. |
| FC-10 | amended | 5.24 | "into" for "onto". |
| FC-11 | amended | 5.30, 5.47 | The sufficient condition and Derivation 5's examples require an added edit that composition ties to no other; components outside the declared background replace "active components". |
| FC-12 | amended | 5.31, 5.43, 5.48 | Attempt has a base; the order and the proof place every predicate. |
| FC-13 | amended | 5.46 | Derivation 3's proof rests on the member its claim names. |
| FC-14 | amended | 5.50, 5.51 | P's edits and the sensory readout are stated; the selection limit is stated. |
| FC-15 | amended | 5.52, 5.64, 5.31, 5.32 | Derivation 10 states Attempt, newness up to recoding, the complete episode with the connection, Deploy's inputs and the delimiter of its instance of (G). |
| FC-16 | amended | 5.11 | A transport is its five coordinates. |
| FR-01 | amended | 5.04, 5.39 | Part 0 names the three judgments as stated inputs (R5.8); the conjecture at draft line 37 stays as it is (R5.13, ruling 10). |
| FR-02 | amended | 5.01, 5.13, 5.14, 5.33, 5.46 | "Kind" keeps its edit-signature sense; provenances and clauses are named as such, and Derivation 3's proof says "such as". |
| FR-03 | amended | 5.02 | Part 0 states Derivation 5's limit (R5.9). |
| FR-04 | amended | 5.03, 5.06, 5.35, 5.36, 5.40 | Worth and aesthetics go through the normative relation, a primitive taken as an input; the other three items are declared inputs, named alike in Parts 0 and XIV. |
| FR-05 | amended | 5.04, 5.42 | The resource and time indices are listed; every item listed both as an index and as a declared input (boundary, continuity, participant setting, the responder's resources) has one status, and a contract's scope is part of the contract. |
| FR-06 | amended | 5.05, 5.19 | Both positive verdicts on a proof require the conditions of an account and the judgment. |
| FR-07 | amended | 5.07 | Part 0 names Attack D's fourth case and the mathematical-error clause. |
| FR-08 | amended | 5.25, 5.59, 5.60 | The operational sense of "represented" is stated for Parts IX and X (R5.5), for Part XI's represented criticism (R5.5), and Part XIII's represented target points to its definition. |
| FR-09 | amended | 5.16, 5.33 | "Unknown" and "incomplete" become no verdict and no default. |
| FR-10 | amended | 5.26, 5.43 | A receipt is usable unless an exclusion applies; (K2) is not said of receipts; the usability of a task is named (R5.7). |
| FR-11 | amended | 5.27, 5.29 | A nontrivial use respect is said by what the text requires of a capability claim; newness reads the deployment inputs of prior contents (R5.6). |
| FR-12 | amended | 5.09, 5.28, 5.29, 5.37 | Pointers for C, owned, (G) and Exec. |
| FR-13: a creative critical episode is complete, with its arguments and its place in the order | amended | 5.32, 5.43, 5.52 | The owner's answer to R5.3; the instance of (G) lies anywhere within the episode (ruling 6). |
| FR-13: what "connected to its inquiry" requires | amended | 5.58 | The content of the instance is in Result(Δ), the candidate that adds no condition to (EK) beyond its own conjuncts (R5.11, ruling 8). |
| FR-13: the creative-episode class of draft line 720 | amended | 5.61 | The class reads a creative critical episode (R5.12, ruling 9). |
| FR-14 | amended | 5.33 | Provenance in a mixed lineage is recorded boundary by boundary. |
| FR-15 | amended | 5.34 | Ruling 13 of batch 4: the completion rule's words. |
| FR-16 | amended | 5.40 | The contents and challenges of universality are named and pointed at Part XIII. |
| FR-17 | amended | 5.41 | The completion rule reads every verdict of the semantics. |
| FR-18 | amended | 5.43, 5.48 | The order places the predicates it omitted, or places them by their definitions. |
| FR-19 | amended | 5.45 | Attack C is bound to the derivations' hypotheses. |
| FR-20 | amended | 5.27, 5.32, 5.49 | The two judgments inspect no label, and Derivation 8 carries the stated judgments. |
| FR-21 | amended | 5.52, 5.64 | Derivation 10 states the use task, the retained capability with its input domain, and the boundary, continuity, resource contract and participant setting deployment reads. |
| FR-22 | amended | 5.52 | Ruling 13 of batch 4: C_q. |
| H-01 (R5.1) | amended | 5.08, 5.17, 5.21, 5.22, 5.55, 5.56, 5.57, 5.62, 5.63 | The owner's rule, read by ruling 1, with the condition of R5.10, the restating sentences of Part V and the exposures at Attack B. |
| H-02 (R5.2) | amended | 5.17, 5.22 | The answer recorded for R5.2. |
| The sceptic's correction of Derivation 6 | amended | 5.31, 5.25 | Attempt's base and the sense of "represented" in Build. |
| The sceptic's correction of Derivation 10 | amended | 5.50, 5.51, 5.52, 5.64 | As FC-14, FC-15 and FR-21. |
| The sceptic's correction of Derivation 11 | amended | 5.11 | The first option. |
| Ruling 1 (d): the examples the text calls accounts | amended | 5.18, 5.21, 5.22, 5.44 | Draft lines 366, 451, 467 and 727 are checked against the rule or say what they must declare; line 370 holds by the rule or the judgment; the eliminative schema of line 461 survives as worded; line 845 says that neither candidate is an account, and the rule agrees (the occlusion replaces the readout, which assigns the occupancy); Derivation 10 is checked by hand (section 4). |
| Ruling 3: the owner's qualification to Decision 6 | no change needed | | Newness is already relative to the reasoner's own repertoire; where criticism answers to something outside the reasoner is reported in section 9, point 1. |
| Draft line 467: the second witness, removal of oddness, replaces the determinant's assigner (found by this batch while checking ruling 1 (d)) | amended | 5.22 | Under the answer recorded for R2.9 that edit is no witness; the amended line keeps removal of skewness as the witness and says the other is none. |
| The empty-relation edit as a witness | amended | 5.56, 5.63 | A witness leaves the assembled candidate with a solution (R5.10, ruling 7); the cost is named at Attack B. |
| The empty target set in "sets" (draft line 121) | amended | 5.08 | A wording repair: the setting relation constrains no port other than v, which is true for every target set, the empty one included (ruling 5). |
| Derivation 10's active routes and ownership (the sceptic's sibling of FR-21) | amended | 5.64 | The contrasts of its active routes and the boundary, continuity and resource contract of ownership are stated (ruling 13). |
| Part V's restating sentences (draft lines 330 and 362) | amended | 5.55, 5.57 | They name the exception exactly: non-circular dependence also reads assignment (ruling 14 (i)). |
| Part 0's description of selection (draft line 33) | amended | 5.53 | It names the learner beside the environment (ruling 14 (ii)). |
| The constitutive conjecture (draft line 37) | no change needed | | Read as a claim about transports, which the judgments do not check, it agrees with Part 0's sentence on stated judgments (R5.13, ruling 10). |
| Ruling 11: the placement of the rule and a component that removes no solution | no change needed | | Stated as a reading in section 6 and section 9; the text decides the case by exclusion. |
| Ruling 16: consequences of the answers recorded for R5.4, R5.6 and R5.7 | no change needed | | Recorded for the owner in section 9; no answer changes. |

## 6. Positions, register entries and choices of theory

Positions on the final check's verdicts: FC-04 is taken as the sceptic judged it, that the definition of a target settles the reading, and the determined repair W5.4 adds the pointer (5.54). FC-02 is kept as a recorded consequence (ruling 2). The sceptic's corrections of FC-11 (wider scope), FC-15 (the non-relay conjunct and the order of states are not defects) and Derivations 6, 10 and 11 are followed. FR-13 is treated as serious, as the sceptic rated it.

No entry of the register of gaps (`semantics/audit/10_revision_gap_register.md`) is added or changed by this batch.

Choices of theory, each made by an answer:

- R5.1 (the owner, Decision 5, read by ruling 1): the rule a machine can check. Four choices of reading are stated here for the owner. (i) The rule is placed in non-circular dependence, as conditions on the assembled candidate of an account claim, and not as a condition on every organization, though the owner's offer called it "a well-formedness condition to organizations": on every organization it would make targets and ordinary organizations with unassigned or unconstrained ports ill-formed and would change the roles of FC-02's cases, which ruling 2 keeps (accepted by ruling 11). (ii) The exclusion reaches every component that constrains a read port, not only its assigner, as ruling 1 (a) asks. (iii) A chain is left to the judgment, as ruling 1 (c) asks. (iv) A component whose relation depends on a read port but removes no solution of the organization constrains that port by the definition of draft line 121, so a contrast that replaces it is no witness: the rule decides by exclusion a case that ruling 1 (c) gave as an example of one it might not decide. That is requirement (a) carried through with the definition drafted for requirement (b); the example in requirement (c) assumed another definition of "constrains" and is withdrawn by ruling 11. The rule reads the candidate's own ports and its translation of each edit (ruling 17). If the owner reads the answer otherwise, amendments 5.08, 5.17, 5.21, 5.22, 5.56, 5.62 and 5.63 are redone.
- R5.2 (option 1, recorded): the witness is measured against the unedited pair of its boundary, which must be in C.
- R5.3 (the owner, Decision 6, read by ruling 3): a creative critical episode is a complete critical episode with an instance of (G), delimited anywhere within the episode (ruling 6).
- R5.4 (option A, recorded): Attempt is a fact of the history.
- R5.5 (option A, recorded): the operational sense of "represented" in Parts IX and X, stated once for both, and in Part XI's represented criticism (5.59).
- R5.6 (option A, recorded): the repertoire is what the reasoner could deploy; newness reads the deployment inputs of prior contents.
- R5.7 (option A, recorded): the three uses of "usable" are kept apart.
- R5.8 (option A, recorded): Part 0 names the declared judgments.
- R5.9 (option A, recorded): Part 0 states Derivation 5's limit.
- R5.10 (option 1, recorded by ruling 7): a witness leaves the assembled candidate with a solution at its translated pair.
- R5.11 (candidate (a), recorded by ruling 8): an instance of (G) is connected to the episode's inquiry when its content is in Result(Δ). Ruling 8 asked me to draft (a) unless it adds a condition to (EK). It does not: (EK) already requires, of the content c whose Origin it names at e_c, that c is in Result(Δ), so where that instance lies within the episode, which "contains" already asked before this batch, it meets (a) with no further condition. Candidate (b), that the active route of the instance's Attempt reaches the episode's content-sensitive response, asks something (EK) does not state, and (c) asks both. Derivation 10 states a connection that meets all three.
- R5.12 (yes, recorded by ruling 9): the creative-episode class reads a creative critical episode.
- R5.13 (no, recorded by ruling 10): the constitutive conjecture stays. I checked that it can be read as the sceptic reads it: item (ii) speaks of "transports between organizations checked by change-fidelity alone", and the three judgments are inputs of claims about accounts, deployment and episodes, not checks of a transport, so the two sentences do not contradict each other.

A drafting choice that changes no claim: the narrowed sufficient condition of draft line 572 asks that the added edit be tied by composition to no other edit. It is stronger than needed under the reading where tau is defined only on the contract's edits, and it is chosen because it holds under both readings of the domain of tau.

## 7. New names and new clauses

| Name or clause | Introduced by | Defined at (draft line) | Used by |
|---|---|---|---|
| constrains (a port at a pair; on a set of pairs) | 5.08 | 121 | 121 (the setting relation), 354 (5.17), 451 (5.21), 467 (5.22), 729 (5.62) |
| CreativeCriticalEpisode(s,Δ,h,e), given its arguments (the name stood at draft line 601) | 5.32 | 584 | 601, 718 (5.43), 720 (5.61), 843 (5.52, 5.64) |
| connected to its inquiry: the content of the instance is in Result(Δ) | 5.58 | 584 | 601 through the creative critical episode, 720, 843 |
| nontrivial use respect | 5.27 | 549 | 549 (the repertoire), 561 and 565 through it, 563 (5.29) |
| every port of the assembled candidate that the query reads is assigned; every assignment on a constrained port | 5.17 | 354 | 330 and 362 (5.55, 5.57), 366 and 727 (the table's assignment), 451, 467, 729, Derivation 10's S1 |
| the witness measured against the unedited pair, which is in C | 5.17 | 354 | 451 and 467 (their contracts state the unedited pair) |
| the witness leaves the assembled candidate with a solution | 5.56 | 354 | 729 (5.63), Derivation 10's S1 |
| a chain left to the judgment of structural non-restatement | 5.17 | 354 | 362, 370 |
| exposed ports are no coordinate of a transport | 5.11 | 252 | 878 (Derivation 11) |
| the added edit tied by composition to no other edit | 5.30 | 572 | 803 (5.47), 740 (Attack E) |
| Attempt as an active route of the episode | 5.31 | 574 | 576 (G), 718 (5.43), 843 (5.52, 5.64) |
| the operational sense of "represented" in Parts IX and X | 5.25 | 508 | 516 to 522, 553, 557; 610 (5.59) |
| a receipt is usable unless an exclusion applies | 5.26 | 536 | 718 |
| newness reads the deployment inputs of prior contents | 5.29 | 563 | 561, 565 |
| the integration and difficulty judgments inspect no label | 5.27, 5.32 | 549, 584 | 825 (5.49) |
| the resource and time indices; doubly listed items have one status | 5.42 | 716 | 51 (5.04), 524, 670, 712 |
| placements of Attempt, the creative episode, active routes and ownership; the rest by definition | 5.43 | 718 | 811 (5.48) |
| actions of edits on states that respect composition | 5.23 | 477 | the proof on draft line 477 |
| the retention condition enacted by a learner | 5.12, 5.38, 5.53 | 260, 668, 33 | 266 |

## 8. Harness follow-up

Only `src/fable_harness/kernel/f2_a_nc_nv.py` was read by the drafter (lines 4440 to 4480 and 5375 to 5770); the repair round read no code, and nothing was run.

| Source | What the harness would need | Which mode agrees today | Size |
|---|---|---|---|
| 5.17, first requirement (R5.1) | Assignment of ports to components in the representation, and a failure of non-circular dependence where a port of the candidate that the induced query reads has no assigner. | neither | large |
| 5.17, second requirement (R5.1) | A check that each assigner constrains its port on the translated pairs of C; the kernel drops a component whose relation is full at every pair, which removes the F03 case only as a proxy, and inserts the identity pair even when it is not in C. | neither | medium |
| 5.08 (R5.1, "constrains") | The kernel's effective-port test (`compute_effective_component_ports`) matches the definition at the pairs it reads; it reads the identity pair even when C lacks it, and returns no ports for the empty relation, as the definition does. | strengthened_v1 | small |
| 5.17, the witness (R5.1) | Exclude a witnessing edit whose translation replaces any component of the candidate that constrains a read port on the translated pairs, not only an edit tagged as setting the queried port. | neither | medium |
| 5.17, the chain (R5.1) | Return unsettled, not certified, where the computable part holds and no restatement judgment is declared. | neither | medium |
| 5.17 (R5.2) | Compare the answer with the unedited pair of the same boundary and require that pair in C; the NC++ path already skips pairs whose unedited pair is not in the pair set. The strict path was not read. | strengthened_v1 | small |
| 5.56 (R5.10) | Refuse a witnessing pair at which the assembled candidate has no solution, and treat an answer claimed single that becomes several as a change. Whether the kernel does either was not read. | not checked | small |

## 9. For the owner: the answers taken without the owner, and what each costs

Nothing here is an open question: each point has an answer, recorded in the ledger as left to the recommendation or as a ruling, and the owner can reverse any of them.

1. **Ruling 3: the owner's qualification to Decision 6 (a note, not a question).** The owner wrote that a creative critical episode "should be relative to what the LLM already knows and can verify externally". Newness is already relative to what the reasoner already had: (New) reads the reasoner's own repertoire before the episode (draft lines 559 to 565) at the claim's setting (the answer recorded for R4.6), and the repertoire is what the reasoner could deploy (amendment 5.27). No condition of verification is added. The places where the draft already makes criticism and its response answer to something outside the reasoner are these:

   Draft line 87: "Whether a transport is faithful on a contract is independent of whether anyone accepts it."

   Draft line 99: "no social endorsement is a substitute for fidelity or for an active historical route."

   Draft line 518: "A failure of a checking method is a criticism of the candidate only when the method is faithful to the requirement being checked"

   Draft line 534: "an established \(\neg O\) yields \(\neg(T\land B\land I)\) and nothing narrower (K3)."

   Draft line 538: "is usable only together with a leaf for the source's reliability on claims of that kind, held independently of the received claim."

   Draft line 664: "each completion can be recognized by a recognizer that does not itself presuppose the capability being attributed."

   Draft line 666: "An output accepted by an evaluator whose provenance is unknown is not thereby recognizable as correct."

   The episode's social setting may also supply the objection and the checking practice (draft line 584). None of these is a condition of a complete critical episode. If the owner means that the episode's content-sensitive response must be checked against something outside the reasoner, that is a new condition on created knowledge and needs the owner's answer.

2. **R5.10: must a witnessing pair leave the assembled candidate with solutions?** Evidence: the owner's Decision 5 asks for a rule a machine can check; without the condition, an edit that replaces a component that neither assigns nor constrains a read port by the empty relation passes every checkable condition (section 4, item 7). Options: 1, yes, the solutions at the translated witnessing pair are nonempty, at the cost that a contrast whose point is that no solution remains (a contradiction shown by a proof) is no witness; 2, no, and the judgment decides such cases, at the cost that the trick passes every computable condition. Answer taken: option 1 (ruling 7), drafted in 5.56, with its cost stated at Attack B in 5.63. No example the text calls an account, no derivation and no attack needed a contrast with no solution (section 4).

3. **R5.11: what connects an instance of (G) to the episode's inquiry?** Candidates from the text's own definitions: (a) the content of the instance is in the episode's Result(Δ); (b) the active route of the instance's Attempt reaches the episode's content-sensitive response; (c) both. Answer taken: (a) (ruling 8), drafted in 5.58, because it adds no condition to (EK) beyond the conjuncts (EK) already states (section 6). The drafter had recommended (c), which is what Derivation 10 shows; the owner may prefer (b) or (c), and Derivation 10 meets all three.

4. **R5.12: does the creative-episode class read a creative critical episode?** Options: yes, the class then needs a complete critical episode and the stated judgment of a recognized difficulty; no, the class keeps "an instance of (G) connected to a critical episode" and the name has two senses. Answer taken: yes (ruling 9), drafted in 5.61. Cost: membership of the class needs a complete episode and the stated difficulty judgment.

5. **R5.13: does item (ii) of the constitutive conjecture name the declared judgment?** Options: yes, the conjecture changes; no, it stays, read as a claim about transports, which the judgments do not check. Answer taken: no (ruling 10); no amendment. The reading holds (section 6).

6. **Where the rule sits, and a case it decides by exclusion (ruling 11).** The rule is a condition of non-circular dependence on the assembled candidate, not of well-formedness of every organization (draft line 111); the owner can ask for the other placement, which would make many ordinary organizations ill-formed and change the roles of FC-02. A component whose relation depends on a read port but removes no solution constrains that port, so a contrast that replaces it is no witness.

7. **What the rule costs.** The text now names, at Attack B (draft line 729), four kinds of genuine account the rule refuses: one whose only contrast also replaces a component that constrains a read port without assigning it (it passes if its contract also holds a contrast that replaces no such component); one whose query reads a port no component assigns, such as a factor the contract holds fixed; one with a component that assigns a port it constrains at no pair of the contract; and one whose only contrast leaves no solution (R5.10). The repair round found one more consequence: the rule reads the candidate's own translation of each edit, so a faithful candidate that translates the target's honest edit as also replacing a component that constrains or assigns a read port fails, while another faithful candidate of the same target passes (section 4, items 19 and 21). That is the first kind of exposed account seen from the side of the translation.

8. **Consequences of three answers taken earlier in this batch (ruling 16).** No answer changes; each consequence can be reversed with its answer. Under R5.4, Attempt reads an active route, an active route is read under declared contrasts, and so every verdict of (G) depends on stated contrasts and is unsettled without them; Derivation 10 now states them (5.64). Under R5.6, a content the reasoner held but could not deploy, for want of a faithful directed transport, an integration judgment or a nontrivial use task, does not block newness, so something the reasoner "already knew" in the ordinary sense can count as new; option B of R5.6 (every content the reasoner held before the episode) is the other reading of the owner's words "relative to what the LLM already knows". Under R5.7, no verdict of usability reads a receipt's evaluator provenance, though it is a declared input (draft line 712).

## 10. What was not checked

- The final check's own scripts and the batch scripts of batches 1 to 4 were not re-run; Derivations 1, 2, 4, 7 and 9, which no amendment touches, carry the final check's verdicts.
- The rule of R5.1 was checked on the stated cases of `cb_nc_rule.py`, four of them with a nontrivial transport (renamed ports, a translated edit and boundary, and components the target lacks), and on the sceptic's cases. No search over candidates was run, and no case with a transport that is many-to-one on ports or edits was modelled. Derivation 10's S1 and Q were checked against the rule by hand only.
- (F1) was not checked for the translated candidates; (F2) and (A) were.
- The random family of `cb_inert_isolated.py` draws compositions that need not be associative; the argument for the narrowed condition uses no associativity, but the family is wider than the text allows and smaller than all models.
- Whether the extended contract of Derivation 10 contains the unedited pair of each boundary was taken from the text, not checked; the states ξ and ξ' of (EK) in Derivation 10 are not stated by the paragraph (section 4).
- Whether Part 0's opening sentence, that a transport is checked only by what changes when things are changed (draft line 31), should also mention that non-circular dependence reads assignment was not raised by the sceptic and was not changed; it speaks of transports, and assignment is read by a condition of an account.
- The harness was read only where section 8 says; nothing was run, and the strict mode's comparison pair was not read.
- No literature was consulted, and no outside service was used.

## 11. Repair round

| Amendment | What the sceptic faulted | What was done | Why |
|---|---|---|---|
| 5.08 | With an empty target set the setting relation constrains no port, so "which constrains v alone" was false. | corrected | The words are now "which constrains no port other than v", true for every target set, and which edits set a port is unchanged (ruling 5; `cb_nc_rule.py`, last claim). |
| 5.22 | It named a skewness component in a candidate described with skewness substituted, and its findings field named a question. | corrected | The line now says only that removal of skewness replaces no component that assigns or constrains the determinant, true on both descriptions (`cb_nc_rule.py`, item 23), and the findings field names H-01. |
| 5.32 | It pinned the instance of (G) to the episode's end e, narrowing (EK) with no recorded answer. | corrected | The instance is delimited at some e' ⪯ e within the episode, so the instance (EK) names at e_c can be it (ruling 6). |
| 5.40 | It pointed universality at Part XII. | corrected | The pointer is "(Parts XII, XIII)". |
| 5.42 | The responder's resources, listed in both classes, were left out of the sentence that gives such items one status. | corrected | The sentence now says that the responder's resources the declared inputs name are the resource index of a reason-use claim. |
| 5.46 | "Of the kind the claim names" used kind outside its edit-signature sense. | corrected | It now reads "such as the claim names". |
| 5.17 | Not faulted; ruling 17's cases showed that "every port the query reads" named the target's ports where the assigners are the candidate's. | corrected | The rule now reads the ports of the assembled candidate that the query reads there and the translated edit (ruling 17). |
| 5.56 | The empty-relation edit passed the rule (drafter's section 9). | new amendment | A witness leaves the assembled candidate with a solution, and "ceases to be determined" says what it covers (R5.10, ruling 7). |
| 5.58 | FR-13's connection to the inquiry was left open. | new amendment | Drafted on candidate (a), which adds no condition to (EK) (R5.11, ruling 8). |
| 5.61 | The creative-episode class was left open. | new amendment | The class reads a creative critical episode (R5.12, ruling 9). |
| 5.62, 5.63 | The costs of the rule were stated only in this file. | new amendment | Attack B names the genuine accounts the rule refuses (rulings 12 and 7). |
| 5.64 | Derivation 10 could not be decided: its active routes and ownership read declared inputs it did not state. | new amendment | The paragraph states the contrasts, boundary, continuity, resource contract, participant setting, occasions and delimiter its conclusions read (ruling 13). |
| 5.55, 5.57 | Part V's restating sentences were inexact after the rule. | new amendment | They name non-circular dependence's reading of assignment (ruling 14 (i)). |
| 5.53 | Part 0's description of selection was narrower than the Selected clause. | new amendment | It names the learner (ruling 14 (ii)). |
| 5.59, 5.60 | "Represented" in Parts XI and XIII lay outside 5.25's sentence. | new amendment | Part XI's represented criticism gets the sense of a represented target (R5.5), and Part XIII's represented target points to its definition (ruling 14 (iii)). |
| 5.54 | FC-04's determined repair was not drafted. | new amendment | The Constructed clause points to the definition of a target (ruling 14 (iv)). |
| Table of outcomes and section 9 | Four rows read "open: needs the owner"; FR-05's reason was not true of the responder's resources; ruling 1 (d)'s row missed draft lines 461 and 845. | table corrected | No row is open; section 9 lists what the owner can reverse (ruling 15). |

What could not be repaired: nothing the sceptic faulted was left unrepaired, and no amendment was withdrawn. What stays outside the text's rule is stated in it: the chain is left to the restatement judgment, and an unsupplied relation leaves the verdict unsettled. Two things in Derivation 10 remain implicit and are reported, not repaired: the states at which the repair and the deployment are read, which the final check's sceptic did not count as part of FC-15, and the unedited pair of each boundary of the extended contract, which draft line 191 does not settle beyond the baseline.
