---
title: "CFS revision, batch 4 (the reasoner): amendments"
created: 2026-12-11
status: draft
method: "LLM-assisted. One research agent wrote the amendments from the analysis of the batch and the answers recorded in the ledger, checked by script that each applies to the draft as it stood, and re-checked the derivations and attacks the batch touches against the amended text. It did not run the kernel, the harness or the test suite, did not re-run batch 3's episode scripts, and its finite-case scripts search small universes only, so they are evidence and not proofs. A sceptic then judged every amendment; the verdicts are in 04_verdicts.md. If the sceptic faulted an amendment, one repair round followed, and the last section of this file records it. The repository owner has not approved any amendment."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
analysis: "semantics/spec/05_revision/batch_4/01_analysis.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 4 (the reasoner): amendments

Nothing in this file edits the later text or the baseline, and no amendment is approved until the owner says so.

## 1. What this file is

This file holds the amendments of batch 4 of the repair of the later text, the batch on the reasoner: the setting and the target, provenance of a chosen or retained item, the restatement judgment, the names of standing and of created knowledge, shared origin, deployment and newness at a setting, the substantive test of a constructed question, knowledge attributed to an institution, Derivation 5, enabling and execution, and Part 0's claim about question-finding. Each amendment carries out an answer recorded in section 8 of the ledger for questions R4.1 to R4.13 (each left to the recommendation, so none is the owner's own choice), drafted as the recorded option states it and, for R4.3, with its reach stated as ruling 2 of batch 4 directs, or one of the determined repairs W4.1 to W4.14 of the analysis. Section 4 re-checks the derivations and attacks the amended paragraphs touch, with two scripts written for the amended words, and sections 5 to 10 account for every finding, position, new name, harness item and open point; section 9 reports what the reading that ruling 1 asks for shows for and against each answer taken. The candidate draft that the quotations marked "Draft line" refer to is built with `python3 scripts/build_revision_draft.py --later semantics/claude_fable_semantics_later_text.md --amendments semantics/spec/05_revision/batch_1/03_amendments.md semantics/spec/05_revision/batch_2/03_amendments.md semantics/spec/05_revision/batch_3/03_amendments.md semantics/spec/05_revision/batch_4/03_amendments.md --out .superpowers/audit/2026-12-10-revision/revision/batch_4/candidate --date 2026-12-11`; a draft line is two less than its later-text line up to later line 150, equal to it from later line 151 to 764, and one more from later line 765 on, and since every amendment of this batch replaces a paragraph, the candidate draft's line numbers are those of the draft before this batch.

## 2. Summary

| Amendment | Kind | Later lines | Findings | Decision | What changes |
|---|---|---|---|---|---|
| 4.01 | replace | 37 | C-14 | wording | Part 0 names the class it differs from as any class that takes questions only as inputs. |
| 4.02 | replace | amendment 4.01 | C-14 | R4.13 | Part 0 says finding a question is a creative act on the same footing as answering one, in place of a share of creativity. |
| 4.03 | replace | amendment 1.09 (draft line 150) | N4-03 | wording | A role holds where every way of fixing the unknown parts makes it hold, fails where every such way makes it fail, and is unknown otherwise, so "settled" keeps one sense. |
| 4.04 | replace | 197 | A-12 | R4.1 | A setting factor that a claim says matters is a component or port of the target, a change to it is an edit the contract can admit, a factor held fixed is declared background, and a setting outside a target is a declared index. |
| 4.05 | replace | 203 | C-12 | wording | The collective knower that the text denies is a group to which knowledge is attributed as a system under a group boundary. |
| 4.06 | replace | 209 | N4-04 | R4.3 | A participant who only chooses among contracts others wrote gives the chosen contract no provenance of its own; it keeps its writing's provenance. |
| 4.07 | replace | 266 | N4-04 | R4.3 | A learner that retains by a condition is a selection process when it represents neither the candidates nor the condition. |
| 4.08 | replace | 270 | N4-04 | R4.3 | A choice or retention by a participant that represents the transport, among candidates it did not prepare, prepares nothing and gives no provenance; what nothing prepared is accidental and makes nothing represent. |
| 4.09 | replace | 278 | C-12 | wording | A reason with a social history is not presumed to lie on an active route to the answer or to be used in producing it. |
| 4.10 | replace | amendment 2.20 (draft line 362) | N4-01 | R4.2 | The restatement judgment is a declared input of an account claim; unstated, the account is unsettled where its verdict depends on it, and a positive verdict states it. |
| 4.11 | replace | 467 | N4-01 | R4.2 | The odd-order example states the judgment that no component of the Leibniz expansion merely restates the answer, with its ground. |
| 4.12 | replace | 518 | C-12 | wording | A method's consistency with a possibly informal requirement is a further claim that needs its own leaves. |
| 4.13 | replace | 522 | N4-07 | wording | "Role bindings" and "the operative deliberative rule" are pointed at the roles of a criticism and the rule component of the response suborganization. |
| 4.14 | replace | 526 | C-12 | wording | An outside reason remains an external contribution however it is used; the response uses it once it is retained and applied. |
| 4.15 | replace | 532 | C-02 | R4.4 | License, scope, essential premises and liveness are declared inputs of a standing claim. |
| 4.16 | replace | amendment 4.15 | C-11 | wording | A license may be granted by the system's own practice or by a practice of the declared setting. |
| 4.17 | replace | 540 | C-10 | wording | Independent production requires causal histories distinct at the grain of the declared shared-origin relation. |
| 4.18 | replace | amendment 4.17 | C-10 | R4.5 | No verdict counts receipts; shared origin is recorded for criticism of a claim that receipts are independent. |
| 4.19 | replace | 544 | C-12 | wording | A social commitment is an event the history records, and an evidential organization belongs to the declared setting or to the system under an institutional boundary. |
| 4.20 | replace | 549 | C-02 | R4.11 | Problem-directed activity and recognized difficulty are read in their ordinary sense, and neither phrase is a predicate of the semantics. |
| 4.21 | replace | 551 | C-05 | R4.6 | Deployment, the repertoire and (New) are read at the claim's declared participant setting, and the record shows any outside help. |
| 4.22 | replace | 565 | C-04 | R4.8 | A constructed contract is tested against each prior contract in the repertoire before the episode, and is substantive only when the difference is substantive against every one. |
| 4.23 | replace | 572 | A-04, C-01 | R4.7 | Removing a difference meets a clause only when it changes which candidates satisfy (F1), (F2) and (A); inert additions are defined, and an invariance contrast is not inert. |
| 4.24 | replace | 578 | C-12 | wording | "Does work" is read as substantive in the sense stated above. |
| 4.25 | replace | 580 | C-05 | wording | The boundary decides ownership; the setting records the conditions of a claim and makes none of them the system's own. |
| 4.26 | replace | 582 | C-12 | wording | "Owning the understanding" is read as deploying the content. |
| 4.27 | replace | 608 | C-02 | R4.4 | Result is the set of contents represented by carriers the change's history produced; ProducesVia is production through an active route that passes through the carrier deploying the content. |
| 4.28 | replace | amendment 3.11 (draft line 610) | N4-04 | wording | In a mixed lineage the practice and a variant are transports of two systems, each with one provenance; a designed variant is constructed only through a preparing episode; a designer outside the comparisons is not in the selection history. |
| 4.29 | replace | amendment 4.28 | N4-04 | R4.3 | Where no episode prepares the retained variant, retention gives the practice no provenance; the variant keeps its preparation's, and a practice of unprepared variants is accidental at the lineage. |
| 4.30 | replace | 612 | C-12 | wording | The collective subject the text denies is a system under an institutional boundary to which (EK) is attributed. |
| 4.31 | replace | amendment 4.30 | C-06 | R4.9 | Knowledge is attributed to an institution only by (EK) with the institution as the system; the record shows five organizations, and one missing leaves the verdict unsettled where it depends on it. |
| 4.32 | replace | 652 | C-13 | wording | The routes a group capability needs are those its boundary declaration identifies, the sentence states a necessary condition, and group capability needs an owned retained realization. |
| 4.33 | replace | 666 | C-05 | wording | A recognizer outside the declared boundary is not the system's own. |
| 4.34 | replace | 699 | C-02 | R4.12 | Enable holds when the condition is one under which the task is usable by the system. |
| 4.35 | replace | 707 | C-02 | R4.12 | The physical module's admitted processes include the executions of a protocol. |
| 4.36 | replace | amendment 3.15 (draft line 712) | N4-01 | R4.2 | The declared inputs list the restatement judgment. |
| 4.37 | replace | amendment 4.36 | C-02 | R4.4 | The declared inputs list license, scope, essential premises and liveness. |
| 4.38 | replace | amendment 4.37 | C-06 | R4.9 | The declared inputs list the record of an institutional attribution. |
| 4.39 | replace | amendment 4.38 | C-02, C-10 | wording | The declared inputs list the shared-origin relation with its grain, and the list is said to be complete. |
| 4.40 | replace | 716 | N4-05, C-05 | wording | The setting records conditions and the boundary decides ownership; the sketch sentence concludes fidelity only under Derivation 11's conditions. |
| 4.41 | replace | amendment 1.21 (draft line 718) | N4-01 | R4.2 | (E) depends also on the declared restatement judgment. |
| 4.42 | replace | amendment 4.41 | C-02 | R4.4 | (K2) depends on its declared inputs; (EK) on Result and ProducesVia, which depend on histories, (R), active routes and Deploy. |
| 4.43 | replace | amendment 4.42 | C-05 | R4.6 | Deploy depends on the declared participant setting. |
| 4.44 | replace | amendment 4.43 | C-04 | R4.8 | The local difference witness is against each prior contract in the repertoire before the episode, and so on Deploy. |
| 4.45 | replace | amendment 4.44 | A-04 | R4.7 | Substantive question construction depends on (F1), (F2) and (A) for the candidates it compares. |
| 4.46 | replace | amendment 4.45 | C-02 | R4.12 | (RC) and (U1) to (U3) depend on usability and Enable. |
| 4.47 | replace | 720 | C-12 | wording | "Any candidate" is an individual or a group under a group boundary. |
| 4.48 | replace | 740 | A-04, C-01 | R4.7 | Attack E's padding case is an inert addition or relabelling in Part X's sense. |
| 4.49 | replace | 742 | C-07 | wording | Attack F names the attributions the text forces as examples, and its last disjunct is a decomposition or class that cannot in principle be stated independently of the verdict. |
| 4.50 | replace | 800 | N4-02 | R4.10 | Derivation 5's claim concerns questions with a fixed contract and query; finding a question with open constraints is not claimed. |
| 4.51 | replace | 802 | N4-02 | wording | Derivation 5's contract-content has a port whose values are pairs read with the target, and its representation declares class and interpretation; a bare membership encoding fails. |
| 4.52 | replace | amendment 4.51 | C-04 | R4.8 | Derivation 5's witness is against each prior contract available to the episode. |
| 4.53 | replace | amendment 4.52 | A-04, C-01 | R4.7 | Derivation 5 reads the excluded additions as inert in Part X's sense, with examples. |
| 4.54 | replace | amendment 3.21 (draft line 843) | N4-06 | wording | Derivation 10 states the restatement judgment for the simulation's candidate, with its ground. |
| 4.55 | replace | amendment 4.54 | C-02 | R4.4 | Derivation 10's step to (EK) states the hypotheses Result and ProducesVia need. |
| 4.56 | replace | 366 | N4-01 | R4.2 | The verdict that a table encoding every response is an account states the restatement judgment. |
| 4.57 | replace | 451 | N4-01 | R4.2 | The verdict on the two balances states the restatement judgment. |
| 4.58 | replace | 727 | N4-01 | R4.2 | Attack A's table encoding every response is an account with the restatement judgment stated. |

## 3. The amendments

### Amendment 4.01

- kind: replace
- later lines: 37
- findings: C-14
- decision: wording
- derivations: 5
- reason: Part 0 names the class it differs from as semantics that take questions only as inputs, as Derivation 5 (later line 804) does, since the semantics itself takes questions as inputs to Account.

OLD
~~~text
Questions have provenance too. A question, meaning its target, its scope of admitted changes and what it asks, can be found as well as answered, and the semantics represents both (Part III, Derivation 5). This is what separates it from any class in which questions are inputs: such a class cannot represent question-finding, and question-finding is at least half of creativity.
~~~

NEW
~~~text
Questions have provenance too. A question, meaning its target, its scope of admitted changes and what it asks, can be found as well as answered, and the semantics represents both (Part III, Derivation 5). This is what separates it from any class that takes questions only as inputs: such a class cannot represent question-finding, and question-finding is at least half of creativity.
~~~

### Amendment 4.02

- kind: replace
- later lines: amendment 4.01
- findings: C-14
- decision: R4.13
- derivations: 5
- reason: The quantity "at least half of creativity", which the body never states and Part 0's refusal of measures excludes, is replaced by the body's structural claim (Derivation 5, later line 804).

OLD
~~~text
Questions have provenance too. A question, meaning its target, its scope of admitted changes and what it asks, can be found as well as answered, and the semantics represents both (Part III, Derivation 5). This is what separates it from any class that takes questions only as inputs: such a class cannot represent question-finding, and question-finding is at least half of creativity.
~~~

NEW
~~~text
Questions have provenance too. A question, meaning its target, its scope of admitted changes and what it asks, can be found as well as answered, and the semantics represents both (Part III, Derivation 5). This is what separates it from any class that takes questions only as inputs: such a class cannot represent question-finding, and finding a question is a creative act on the same footing as answering one.
~~~

### Amendment 4.03

- kind: replace
- later lines: amendment 1.09 (draft line 150)
- findings: N4-03
- decision: wording
- reason: The role paragraph says that a role holds, fails or is unknown without using the word settled, so that settled keeps the single sense the completion rule gives it (draft line 714); no verdict changes.

OLD
~~~text
A role built from parts, some of them unknown, is settled wherever every way of settling the unknown parts gives the same verdict, and is unknown otherwise. A part of a role whose comparison \(C\) does not supply is unknown. In the second condition of downstream, each pair \((a,b)\) of \(C\) whose edit sets \(w\) alone, replacing only the components that assign the ports it sets, is a part, which holds where \(\operatorname{proj}_u\operatorname{Sol}_D(a,b)=\operatorname{proj}_u\operatorname{Sol}_D(1,b)\), fails where they differ, and is unknown where \(C\) lacks \((1,b)\); the condition fails where \(C\) has no such pair or one of its parts fails, holds where it has one and all of them hold, and is unknown otherwise. Downstream is the conjunction of the dependence and its second condition, and output and observation are conjunctions that include the downstream roles they need, so each of them fails where one of its parts fails, holds where all its parts hold, and is unknown otherwise.
~~~

NEW
~~~text
A role built from parts, some of them unknown, holds wherever every way of fixing the unknown parts makes it hold, fails wherever every such way makes it fail, and is unknown otherwise. A part of a role whose comparison \(C\) does not supply is unknown. In the second condition of downstream, each pair \((a,b)\) of \(C\) whose edit sets \(w\) alone, replacing only the components that assign the ports it sets, is a part, which holds where \(\operatorname{proj}_u\operatorname{Sol}_D(a,b)=\operatorname{proj}_u\operatorname{Sol}_D(1,b)\), fails where they differ, and is unknown where \(C\) lacks \((1,b)\); the condition fails where \(C\) has no such pair or one of its parts fails, holds where it has one and all of them hold, and is unknown otherwise. Downstream is the conjunction of the dependence and its second condition, and output and observation are conjunctions that include the downstream roles they need, so each of them fails where one of its parts fails, holds where all its parts hold, and is unknown otherwise.
~~~

### Amendment 4.04

- kind: replace
- later lines: 197
- findings: A-12
- decision: R4.1
- derivations: Attack F
- reason: A setting factor that a claim says matters is a component or port of the target, so that a change to it is an edit the contract can admit and a factor held fixed is declared background; where a claim depends on a setting outside a question's target, as deployment and capability do, the setting stays a declared index.

OLD
~~~text
The optional setting index \(\zeta_p\) records an organization of participants, roles, languages, artifacts, norms, access conditions, and institutional procedures when these bear on the question. It is an organization in the sense of Part II, not an unanalysed bin called "social context." Each included factor has ports and admitted changes. A purely formal or asocial question may leave it null. A claim that a social factor matters must admit a change to it or mark the factor as fixed background.
~~~

NEW
~~~text
The optional setting index \(\zeta_p\) records an organization of participants, roles, languages, artifacts, norms, access conditions, and institutional procedures when these bear on the question. It is an organization in the sense of Part II, not an unanalysed bin called "social context." Each included factor has ports and admitted changes. A purely formal or asocial question may leave it null. A factor of the setting that a claim says matters to the question is a component or port of the target \(D\), and \(\zeta_p\) records which components of \(D\) are setting factors: a change to the factor is an edit of \(D\), admitted in \(C\) when the claim admits it, and a factor held fixed is declared background of \(D\) (Part II). A claim that a social factor matters must admit a change to it or mark the factor as fixed background. Where a claim depends on a setting that is not part of a question's target, as a deployment or a capability does (Parts X, XII), the setting is a declared index (Part XIV).
~~~

### Amendment 4.05

- kind: replace
- later lines: 203
- findings: C-12
- decision: wording
- reason: The collective knower that the sentence denies is pointed at the one notion of a group the text defines, a system under a group boundary (later line 652).

OLD
~~~text
A question about public agreement is not thereby a question about each participant's understanding. A question about a group's output is not thereby a question about a collective knower. The query and its target make the difference.
~~~

NEW
~~~text
A question about public agreement is not thereby a question about each participant's understanding. A question about a group's output is not thereby a question about a collective knower, a group to which knowledge is attributed as a system under a group boundary (Part XII). The query and its target make the difference.
~~~

### Amendment 4.06

- kind: replace
- later lines: 209
- findings: N4-04
- decision: R4.3
- derivations: 5
- reason: A participant who only chooses among contracts others wrote gives the chosen contract no provenance of its own, so the contract keeps the provenance its writing gave it (register entry G-02); this states for contracts what amendment 4.08 states for every transport.

OLD
~~~text
Where several participants supply the contract, its provenance records their contributions and the setting in which the contributions became operative. The person who states the final formulation is not presumed to have constructed it.
~~~

NEW
~~~text
Where several participants supply the contract, its provenance records their contributions and the setting in which the contributions became operative. The person who states the final formulation is not presumed to have constructed it, and a participant who only chooses among contracts that others wrote gives the chosen contract no provenance of its own: it keeps the provenance its writing gave it (Part IV).
~~~

### Amendment 4.07

- kind: replace
- later lines: 266
- findings: N4-04
- decision: R4.3
- derivations: 3
- reason: The learner that the Induced clause counts as a selection process is one that represents neither the candidates nor the condition, as the Selected clause requires of its history (draft line 260), so a participant who retains candidates by criticism that represents them is not thereby a selector.

OLD
~~~text
**Induced.** There is a **builder** \(N\), a process of the system that takes the carrier's own history \(e_o\) of inputs and outcomes and returns a transport, with \(t=N(e_o)\), and \(N\) is selected or constructed. Write \(\operatorname{Ind}(t;N,e_o)\). An induced transport takes its builder's kind: it is selected-induced or constructed-induced, and wherever a clause asks for a selected or a constructed transport, an induced one of that kind qualifies, with the carrier's own history added to its builder's. A learner that retains among candidate transports by a condition is a selection process, and what it retains is selected. A builder that computes a transport from the history without retaining among candidates makes induced transports, as a rule does that takes for its reference point whatever point the night sky is seen to turn around.
~~~

NEW
~~~text
**Induced.** There is a **builder** \(N\), a process of the system that takes the carrier's own history \(e_o\) of inputs and outcomes and returns a transport, with \(t=N(e_o)\), and \(N\) is selected or constructed. Write \(\operatorname{Ind}(t;N,e_o)\). An induced transport takes its builder's kind: it is selected-induced or constructed-induced, and wherever a clause asks for a selected or a constructed transport, an induced one of that kind qualifies, with the carrier's own history added to its builder's. A learner that retains among candidate transports by a condition, representing neither the candidates nor the condition, is a selection process, and what it retains is selected. A builder that computes a transport from the history without retaining among candidates makes induced transports, as a rule does that takes for its reference point whatever point the night sky is seen to turn around.
~~~

### Amendment 4.08

- kind: replace
- later lines: 270
- findings: N4-04
- decision: R4.3
- derivations: 3; Attack D
- reason: A choice or retention by a participant who represents the transport, among candidates it did not prepare, gives that transport no provenance of its own; it keeps what its preparation gave it and is accidental, so represents nothing, where nothing of these kinds prepared it.

OLD
~~~text
**Accidental.** None of the above: a physical transport with no producing history of these kinds, such as a chance match or a duplicate assembled without one. Write \(\operatorname{Acc}(t)\).
~~~

NEW
~~~text
**Accidental.** None of the above: a physical transport with no producing history of these kinds, such as a chance match or a duplicate assembled without one. Write \(\operatorname{Acc}(t)\). A choice or retention of a transport by a participant or process that represents it, among candidates that the chooser did not prepare, prepares nothing, however critical the choice, and gives that transport no provenance of its own: the transport keeps the provenance its preparation gave it under these clauses, the choice is recorded as an evaluation (Social and distributed production, below), and a transport that no process of these kinds prepared is accidental, and so makes nothing represent (Representation is derived, below).
~~~

### Amendment 4.09

- kind: replace
- later lines: 278
- findings: C-12
- decision: wording
- reason: The sentence speaks of an active route and of use (Part IX) where it spoke of a cause, a predicate Part 0 says the semantics does not have.

OLD
~~~text
A public reason or evaluation is not presumed to be the cause of the answer it accompanies. The history distinguishes production of a reason, its communication, its evaluation by another participant, and its active use in changing an answer.
~~~

NEW
~~~text
A public reason or evaluation is not presumed to lie on an active route to the answer it accompanies or to be used in producing it (Part IX). The history distinguishes production of a reason, its communication, its evaluation by another participant, and its active use in changing an answer.
~~~

### Amendment 4.10

- kind: replace
- later lines: amendment 2.20 (draft line 362)
- findings: N4-01
- decision: R4.2
- derivations: 6; 8; 10; Attack A
- reason: The restatement judgment is a declared input of an account claim, so that where it has not been stated the account is unsettled exactly when its verdict depends on it, and a positive account verdict states it.

OLD
~~~text
Every conjunct is a condition on how supplied relations behave under the changes in \(C\), except structural non-restatement within non-circular dependence. Whether a component merely restates the target's answer is a criticizable judgment, read through the cases this Part decides ("\(p\) because \(p\)" and the bell beside the tide), and the semantics supplies no rule that certifies it, as it supplies none for the appropriateness of a scope (Part III). None inspects a label: candidates that differ only by a structure-preserving recoding receive the same verdict on each condition (Derivation 8), and a judgment that tells such candidates apart inspects a label and is not this judgment.
~~~

NEW
~~~text
Every conjunct is a condition on how supplied relations behave under the changes in \(C\), except structural non-restatement within non-circular dependence. Whether a component merely restates the target's answer is a criticizable judgment, read through the cases this Part decides ("\(p\) because \(p\)" and the bell beside the tide), and the semantics supplies no rule that certifies it, as it supplies none for the appropriateness of a scope (Part III). The judgment is a declared input of an account claim (Part XIV): where it has not been stated, the account is unsettled wherever its verdict depends on it, and a positive verdict on an account states it. None inspects a label: candidates that differ only by a structure-preserving recoding receive the same verdict on each condition (Derivation 8), and a judgment that tells such candidates apart inspects a label and is not this judgment.
~~~

### Amendment 4.11

- kind: replace
- later lines: 467
- findings: N4-01
- decision: R4.2
- reason: The positive verdict on the Leibniz expansion states the restatement judgment with its ground, as amendment 4.10 requires of every positive account verdict.

OLD
~~~text
Question: why is every odd-order real skew-symmetric matrix singular? Contract, a formal one: remove skewness; remove oddness; remove both; field arithmetic and determinant–invertibility held fixed. The full Leibniz expansion with skewness substituted satisfies (F1) and (F2): every intermediate product is a determinant suborganization whose hidden ports project away. It satisfies (A): the answer is the absence of invertible matrices in the family, and under each contrast the family contains one. Non-circular dependence is witnessed by \(I_3\) under removal of skewness and by \(\begin{pmatrix}0&1\\-1&0\end{pmatrix}\) under removal of oddness. Non-vacuity is witnessed by any nonzero odd skew matrix. The expansion is an account. That a three-line proof is shorter is not a sixth condition.
~~~

NEW
~~~text
Question: why is every odd-order real skew-symmetric matrix singular? Contract, a formal one: remove skewness; remove oddness; remove both; field arithmetic and determinant–invertibility held fixed. The full Leibniz expansion with skewness substituted satisfies (F1) and (F2): every intermediate product is a determinant suborganization whose hidden ports project away. It satisfies (A): the answer is the absence of invertible matrices in the family, and under each contrast the family contains one. Non-circular dependence is witnessed by \(I_3\) under removal of skewness and by \(\begin{pmatrix}0&1\\-1&0\end{pmatrix}\) under removal of oddness. Non-vacuity is witnessed by any nonzero odd skew matrix. No component merely restates the answer: each is an entry, a product of entries or a sum of such products, and none is the singularity asked about. The expansion is an account. That a three-line proof is shorter is not a sixth condition.
~~~

### Amendment 4.12

- kind: replace
- later lines: 518
- findings: C-12
- decision: wording
- reason: Where the requirement a checking method is faithful to is informal, the text points at its own rule that capturing an informal target is a further claim with its own leaves (later line 542).

OLD
~~~text
A failure of a checking method is a criticism of the candidate only when the method is faithful to the requirement being checked. A formally valid objection to an encoding may bear on the encoding rather than on the informal target. The target and contract of the criticism say which.
~~~

NEW
~~~text
A failure of a checking method is a criticism of the candidate only when the method is faithful to the requirement being checked; where the requirement is informal, that the method captures it is a further claim that needs its own leaves (Receipts, below). A formally valid objection to an encoding may bear on the encoding rather than on the informal target. The target and contract of the criticism say which.
~~~

### Amendment 4.13

- kind: replace
- later lines: 522
- findings: N4-07
- decision: wording
- derivations: 8
- reason: Role bindings are the roles of a criticism (later line 512) and the operative deliberative rule is the rule component of the response suborganization (Part II), so reason use rests on no undefined name.

OLD
~~~text
A response **uses** a reason when a structural map from the represented objection into the response suborganization preserves role bindings, sends content-preserving recodings that are available to the responder to the same transition, sends content changes to the changes specified by the operative deliberative rule, and lands on an active route. The dependence must run through the represented connection: holding the grounds fixed and editing how they are represented as bearing on the target must change the response as the operative rule specifies. A response that varies with the grounds alone, or stays as it was when the represented connection is reversed, has not used the reason, whatever reasons are reported for it. Using an invalid objection does not make it valid.
~~~

NEW
~~~text
A response **uses** a reason when a structural map from the represented objection into the response suborganization preserves role bindings, sending the objection's target, alleged defect, grounds and connection (Bearing, above) to the parts of the response that take those roles, sends content-preserving recodings that are available to the responder to the same transition, sends content changes to the changes specified by the operative deliberative rule, the rule component by which the response suborganization operates (a changed rule is a changed component, Part II), and lands on an active route. The dependence must run through the represented connection: holding the grounds fixed and editing how they are represented as bearing on the target must change the response as the operative rule specifies. A response that varies with the grounds alone, or stays as it was when the represented connection is reversed, has not used the reason, whatever reasons are reported for it. Using an invalid objection does not make it valid.
~~~

### Amendment 4.14

- kind: replace
- later lines: 526
- findings: C-12
- decision: wording
- reason: A reason another participant supplies stays an outside contribution however it is used, as Part X's ownership rule says (later line 580); what its representation and active route establish is use, not ownership.

OLD
~~~text
Use is assessed response by response: a reason produced after a response, with no active route into it, reports on that response, and the same reason can be used by a later one. A reason supplied by another participant is an external contribution until its representation and active route into the response are established.
~~~

NEW
~~~text
Use is assessed response by response: a reason produced after a response, with no active route into it, reports on that response, and the same reason can be used by a later one. A reason supplied by another participant remains an external contribution however it is used (Part X, Ownership); the response uses it once its representation and active route into the response are established.
~~~

### Amendment 4.15

- kind: replace
- later lines: 532
- findings: C-02
- decision: R4.4
- derivations: 6
- reason: The license, the scope, the essential premises and their liveness in (K2) are declared inputs of a standing claim, which the semantics records and does not supply.

OLD
~~~text
Withdrawing a premise removes a license; it does not make the conclusion false. Social authorization may affect the license a practice grants an argument, but the truth or falsity of its conclusion is assessed under the content's contract, not by the authorization alone.
~~~

NEW
~~~text
Withdrawing a premise removes a license; it does not make the conclusion false. The license \(\operatorname{Lic}_s\), the scope \(\operatorname{Scope}_s\), the essential premises \(\operatorname{Prem}\) and their liveness \(\operatorname{Live}_s\) are declared inputs of a standing claim (Part XIV): the semantics records them and does not supply them. Social authorization may affect the license a practice grants an argument, but the truth or falsity of its conclusion is assessed under the content's contract, not by the authorization alone.
~~~

### Amendment 4.16

- kind: replace
- later lines: amendment 4.15
- findings: C-11
- decision: wording
- reason: The text says that a license may be granted by the system's own practice or by a practice of the declared setting, so a lone system can hold one, as the owner's first decision requires.

OLD
~~~text
Withdrawing a premise removes a license; it does not make the conclusion false. The license \(\operatorname{Lic}_s\), the scope \(\operatorname{Scope}_s\), the essential premises \(\operatorname{Prem}\) and their liveness \(\operatorname{Live}_s\) are declared inputs of a standing claim (Part XIV): the semantics records them and does not supply them. Social authorization may affect the license a practice grants an argument, but the truth or falsity of its conclusion is assessed under the content's contract, not by the authorization alone.
~~~

NEW
~~~text
Withdrawing a premise removes a license; it does not make the conclusion false. The license \(\operatorname{Lic}_s\), the scope \(\operatorname{Scope}_s\), the essential premises \(\operatorname{Prem}\) and their liveness \(\operatorname{Live}_s\) are declared inputs of a standing claim (Part XIV): the semantics records them and does not supply them. A license may be granted by the system's own practice or by a practice of the declared setting. Social authorization may affect the license a practice grants an argument, but the truth or falsity of its conclusion is assessed under the content's contract, not by the authorization alone.
~~~

### Amendment 4.17

- kind: replace
- later lines: 540
- findings: C-10
- decision: wording
- reason: Distinct causal histories are read at the grain of the declared shared-origin relation, the only reading on which the sentence can be met.

OLD
~~~text
Receipts carry a **shared-origin relation**. Two leaves derived from one event, one dataset, one instrument calibration, one generated specification, or one institutional report are dependent for the claims they share. A quotation, summary, translation, and copied database record derived from the same event do not supply independent confirmation. Independent production requires distinct causal histories, not merely distinct carriers or agents.
~~~

NEW
~~~text
Receipts carry a **shared-origin relation**. Two leaves derived from one event, one dataset, one instrument calibration, one generated specification, or one institutional report are dependent for the claims they share. A quotation, summary, translation, and copied database record derived from the same event do not supply independent confirmation. Independent production requires causal histories that are distinct at the grain of the declared shared-origin relation (Part XIV), not merely distinct carriers or agents.
~~~

### Amendment 4.18

- kind: replace
- later lines: amendment 4.17
- findings: C-10
- decision: R4.5
- reason: The text says that no verdict counts receipts, so shared origin changes no verdict and is recorded for criticism.

OLD
~~~text
Receipts carry a **shared-origin relation**. Two leaves derived from one event, one dataset, one instrument calibration, one generated specification, or one institutional report are dependent for the claims they share. A quotation, summary, translation, and copied database record derived from the same event do not supply independent confirmation. Independent production requires causal histories that are distinct at the grain of the declared shared-origin relation (Part XIV), not merely distinct carriers or agents.
~~~

NEW
~~~text
Receipts carry a **shared-origin relation**. Two leaves derived from one event, one dataset, one instrument calibration, one generated specification, or one institutional report are dependent for the claims they share. A quotation, summary, translation, and copied database record derived from the same event do not supply independent confirmation. Independent production requires causal histories that are distinct at the grain of the declared shared-origin relation (Part XIV), not merely distinct carriers or agents. No verdict of the semantics counts receipts, so shared origin changes no verdict; it is recorded for criticism of a claim that its receipts are independent.
~~~

### Amendment 4.19

- kind: replace
- later lines: 544
- findings: C-12
- decision: wording
- reason: A social commitment is named as an event the history records, and the institution's evidential organization as an organization of the setting or, under an institutional boundary, of the system.

OLD
~~~text
**Social distribution of receipts.** A receipt may be stored, retrieved, checked, or endorsed by different participants. These processes are recorded separately. Public endorsement establishes a social commitment to the claim, not the truth of the claim. The ability of participants to enter objections, obtain the relevant leaves, and change the standing of a claim is part of the institution's evidential organization.
~~~

NEW
~~~text
**Social distribution of receipts.** A receipt may be stored, retrieved, checked, or endorsed by different participants. These processes are recorded separately. Public endorsement establishes a social commitment to the claim, an event the history records, not the truth of the claim. The ability of participants to enter objections, obtain the relevant leaves, and change the standing of a claim is part of the institution's evidential organization, an organization in the sense of Part II that belongs to the declared setting, or to the system where the institution is the system under its boundary (Part XII).
~~~

### Amendment 4.20

- kind: replace
- later lines: 549
- findings: C-02
- decision: R4.11
- derivations: 6; 10
- reason: Problem-directed activity in deployment, and a recognized difficulty in an episode, are said to be read in their ordinary sense; the semantics defines no notion of a problem, and neither phrase is a predicate of the semantics.

OLD
~~~text
**Deployment.** \(\operatorname{Deploy}_{\beta,\ell}(s,c,\xi;U)\) holds when \(s\) at \(\xi\) holds a representation of \(c\), by (R) a faithful transport with provenance directed at a target, integrated into problem-directed activity and supporting the declared use task \(U\) as a retained capability (Part XII). The repertoire \(\operatorname{RepSet}_{\beta,\ell}(s,\xi)\) is the set of contents deployable in some nontrivial use respect. A system may understand a false theory. A narrow retained use is what it is: it establishes neither the wider understanding it falls short of nor a permanent inability to reach it.
~~~

NEW
~~~text
**Deployment.** \(\operatorname{Deploy}_{\beta,\ell}(s,c,\xi;U)\) holds when \(s\) at \(\xi\) holds a representation of \(c\), by (R) a faithful transport with provenance directed at a target, integrated into problem-directed activity and supporting the declared use task \(U\) as a retained capability (Part XII). The repertoire \(\operatorname{RepSet}_{\beta,\ell}(s,\xi)\) is the set of contents deployable in some nontrivial use respect. A system may understand a false theory. A narrow retained use is what it is: it establishes neither the wider understanding it falls short of nor a permanent inability to reach it. Problem-directed activity here, and a recognized difficulty in an episode (below), are read in their ordinary sense: the semantics defines no notion of a problem, and neither phrase is a predicate of the semantics (Derivation 6).
~~~

### Amendment 4.21

- kind: replace
- later lines: 551
- findings: C-05
- decision: R4.6
- derivations: 5; 10
- reason: Deployment, the repertoire and newness are read at the participant setting declared for the claim, so a content used before only with outside help is not thereby in the repertoire in a setting without that help.

OLD
~~~text
Deployment is indexed by the participant setting when the use depends on other people, public notations, records, or institutional permissions. A capability demonstrated only with an external prompt, tool, or critic is a capability of the system under that setting, not automatically of the system without them.
~~~

NEW
~~~text
Deployment is indexed by the participant setting when the use depends on other people, public notations, records, or institutional permissions. A capability demonstrated only with an external prompt, tool, or critic is a capability of the system under that setting, not automatically of the system without them. Deployment, the repertoire and (New) are read at the participant setting declared for the claim: \(\operatorname{RepSet}_{\beta,\ell}(s,\xi)\) holds the contents deployable at \(\xi\) in that setting, so a content that \(s\) deployed before only with outside help is not thereby in its repertoire in a setting without that help, and the record shows the help (Episodes, below).
~~~

### Amendment 4.22

- kind: replace
- later lines: 565
- findings: C-04
- decision: R4.8
- derivations: 5; Attack E
- reason: The constructed contract is tested against each prior contract in the repertoire before the episode that (New) reads, not against one chosen as closest, and the construction is substantive only when the difference is substantive against every one.

OLD
~~~text
**Substantive question construction.** When the content is a contract or query, a new syntactic object is not enough. Let \(c_1\) be the constructed contract-content and \(c_0\) the closest prior contract available to the episode. The construction witness identifies the local difference \(\delta\) prepared between them and an edit that removes exactly that difference while preserving the remainder. The difference is substantive only when at least one of the following holds:
~~~

NEW
~~~text
**Substantive question construction.** When the content is a contract or query, a new syntactic object is not enough. Let \(c_1\) be the constructed contract-content, and let a prior contract \(c_0\) available to the episode be any contract-content in \(\operatorname{RepSet}_{<e}(s,h)\), the repertoire before the episode that (New) reads. For each such \(c_0\), the construction witness identifies the local difference \(\delta\) prepared between \(c_1\) and \(c_0\) and an edit that removes exactly that difference while preserving the remainder, and the construction is substantive only when that difference is substantive for every such \(c_0\). A difference is substantive only when at least one of the following holds:
~~~

### Amendment 4.23

- kind: replace
- later lines: 572
- findings: A-04, C-01
- decision: R4.7
- derivations: 5; Attack E
- reason: Each clause is read through the candidates: removing a difference meets a clause only when it changes which candidates satisfy (F1), (F2) and (A); a pair under which every solution set those conditions read on the target is its set under one pair already in the contract, or under the unedited pair, is inert, and any other pair, an invariance contrast included, is not.

OLD
~~~text
An inert addition or relabelling fails every clause because removing it leaves the inquiry unchanged. The test applies to the added difference, not to whether the whole padded contract remains non-vacuous or sensitive because of content already present. A contract constructed from an available problem is assessed against the prior organization actually available, not against an arbitrarily weaker empty contract invented to make the addition look substantive.
~~~

NEW
~~~text
Removing a difference meets a clause only when it changes which candidates satisfy (F1), (F2) and (A) for the question, a candidate on the larger contract being compared with its restriction to the smaller. An addition is **inert** when removing it changes no such candidate. A pair under which the target's solutions, of each set of its active components with the subnetwork background and of the whole, are its solutions under one pair already in the contract at the same boundary, as a renamed duplicate's are, or under the unedited pair of that boundary, is inert: every such candidate can translate it as it translates that pair, or as the identity edit. Any other added pair is not inert, an invariance contrast included, a pair under which the target's solutions change and the queried answer does not: a candidate that satisfies those conditions without it, and admits no edit to which it can be translated, fails at it. An inert addition or relabelling fails every clause because removing it leaves the inquiry unchanged. The test applies to the added difference, not to whether the whole padded contract remains non-vacuous or sensitive because of content already present. A contract constructed from an available problem is assessed against the prior organization actually available, not against an arbitrarily weaker empty contract invented to make the addition look substantive.
~~~

### Amendment 4.24

- kind: replace
- later lines: 578
- findings: C-12
- decision: wording
- reason: Doing work is pointed at the substantive test just stated.

OLD
~~~text
The content \(c\) may be an organization, a transport, or a contract. When it is a contract, the originative act is the finding of a question and the witness includes substantive question construction. A dimension of variation mentioned in passing is not thereby a port of the account; it becomes one when the account admits changes to it, and adding it is construction only when the local addition does work.
~~~

NEW
~~~text
The content \(c\) may be an organization, a transport, or a contract. When it is a contract, the originative act is the finding of a question and the witness includes substantive question construction. A dimension of variation mentioned in passing is not thereby a port of the account; it becomes one when the account admits changes to it, and adding it is construction only when the local addition is substantive in the sense stated above.
~~~

### Amendment 4.25

- kind: replace
- later lines: 580
- findings: C-05
- decision: wording
- reason: The text says that the boundary decides ownership and the setting records the conditions under which a claim is made, outside help included, which later lines 580 and 666 already use.

OLD
~~~text
**Ownership.** The subhistory in Build is owned by \(s\) when its processes run inside the system boundary and resource contract declared for \(s\) (Part XII). Work supplied from outside that boundary, a diagnosis, a decisive question, an instruction about what to read, remains an outside contribution however it is executed inside; a process that runs inside the boundary is the system's own today whoever wrote it; and where the boundary is drawn decides, not where the process sits in the casing. A critic the system anticipates or imagines is a process inside its boundary, so construction by anticipating criticism is owned.
~~~

NEW
~~~text
**Ownership.** The subhistory in Build is owned by \(s\) when its processes run inside the system boundary and resource contract declared for \(s\) (Part XII). Work supplied from outside that boundary, a diagnosis, a decisive question, an instruction about what to read, remains an outside contribution however it is executed inside; a process that runs inside the boundary is the system's own today whoever wrote it; and where the boundary is drawn decides, not where the process sits in the casing. A critic the system anticipates or imagines is a process inside its boundary, so construction by anticipating criticism is owned. The boundary decides ownership; the participant setting records the conditions under which a claim is made, outside participants, prompts, tools and records included, and makes none of them the system's own (Part III).
~~~

### Amendment 4.26

- kind: replace
- later lines: 582
- findings: C-12
- decision: wording
- reason: Owning an understanding is pointed at deployment, which is what understanding is in this Part.

OLD
~~~text
A distributed episode may have several owners under several boundaries. The witness does not force a single author. It records which subhistory is owned by each participant, which contributions are shared, and which are external to the claimed system. A final presenter does not inherit ownership of every contribution it reports. An institution can own a procedure under an institutional boundary without every member owning the understanding that the procedure produces.
~~~

NEW
~~~text
A distributed episode may have several owners under several boundaries. The witness does not force a single author. It records which subhistory is owned by each participant, which contributions are shared, and which are external to the claimed system. A final presenter does not inherit ownership of every contribution it reports. An institution can own a procedure under an institutional boundary without every member understanding, in the sense of deploying (Deployment, above), the content that the procedure produces.
~~~

### Amendment 4.27

- kind: replace
- later lines: 608
- findings: C-02
- decision: R4.4
- derivations: 6; 10
- reason: Result is defined as the contents represented by carriers that the change's history produced, and production via an account as production whose active route passes through the carrier by which the system deploys it.

OLD
~~~text
where \((E_c,p_c,t_c,\Gamma_c)\) is the candidate whose organization and commitments make up the content \(c\). The scope of \(\operatorname{Account}(E_c,p_c,t_c,\Gamma_c)\) is the contract fixed at \(e_c\). A later narrowing of that contract to rescue adequacy is a new claim at a new index, and does not retroactively satisfy (EK).
~~~

NEW
~~~text
where \((E_c,p_c,t_c,\Gamma_c)\) is the candidate whose organization and commitments make up the content \(c\); \(\operatorname{Result}(\Delta)\) is the set of contents represented by carriers that the history of \(\Delta\) produced; and \(\operatorname{ProducesVia}(\Delta,c,o;\xi,\xi')\) holds when \(\operatorname{ProducedBy}(\Delta,\xi,\xi';O)\) holds through an active route from \(\Delta\) to the repair of \(o\) that passes through the carrier by which \(s\) deploys \(c\) (Part X). The scope of \(\operatorname{Account}(E_c,p_c,t_c,\Gamma_c)\) is the contract fixed at \(e_c\). A later narrowing of that contract to rescue adequacy is a new claim at a new index, and does not retroactively satisfy (EK).
~~~

### Amendment 4.28

- kind: replace
- later lines: amendment 3.11 (draft line 610)
- findings: N4-04
- decision: wording
- derivations: 3
- reason: The lineage paragraph says that practice and variant are transports of two systems under two boundaries, each with one provenance, that a variant is constructed by design only under Part IV's constructed clause, and that a designer outside the comparisons is not a member of the selection history.

OLD
~~~text
**Lineages.** A practice retained in a lineage by selection among variants of its carriers, which no member holds as a represented target, has selected provenance at the lineage and no owner. The history of that selection is the record of comparisons among the variants, not of changes applied to one transport. When such a history is used with the selection definitions of Part IV, the record identifies the edit–boundary pairs under which each variant was retained; a narrative about comparisons without those pairs leaves the selection claim incomplete. For Derivation 3, the history \(H\) of the retained practice is the set of pairs under which the retained variant was retained, as the record identifies them. A member who holds the practice by relay holds a dependence with a rule's signature, not an account of why it works, and (EK) holds for no one. Where a member reconstructs the practice and its account, (G) and (EK) are assessed for that member. Where members design some variants, or retain variants by criticism that holds the practice as a represented target, provenance is recorded layer by layer (Part IV): a designed variant has constructed provenance, owned by its designer; where the variants are retained by comparisons that no member represents, the retained practice has, at the lineage, selected provenance; retention by represented criticism is not selection at the lineage, since a member of its history represents the practice; where an episode's construction witness prepares the retained variant and the practice is available in that episode as a represented target, the variant has constructed provenance, and (G) and (EK) are assessed for the member concerned; and where there is no such episode, no provenance is assigned beyond what the clauses of Part IV give.
~~~

NEW
~~~text
**Lineages.** A practice retained in a lineage by selection among variants of its carriers, which no member holds as a represented target, has selected provenance at the lineage and no owner. The history of that selection is the record of comparisons among the variants, not of changes applied to one transport. When such a history is used with the selection definitions of Part IV, the record identifies the edit–boundary pairs under which each variant was retained; a narrative about comparisons without those pairs leaves the selection claim incomplete. For Derivation 3, the history \(H\) of the retained practice is the set of pairs under which the retained variant was retained, as the record identifies them. A member who holds the practice by relay holds a dependence with a rule's signature, not an account of why it works, and (EK) holds for no one. Where a member reconstructs the practice and its account, (G) and (EK) are assessed for that member. Where members design some variants, or retain variants by criticism that holds the practice as a represented target, provenance is recorded layer by layer (Part IV): read under the lineage's boundary the practice is a transport of the lineage, and read under a member's boundary a variant is a transport of that member (Part XII), and each has exactly one provenance; a variant designed in an episode whose construction witness prepares it, with the practice available in that episode as a represented target, has constructed provenance, owned by its designer, and a variant said to be designed without such an episode is not thereby constructed; a designer whose design comes before the comparisons and who takes no part in them is not a member of the lineage's selection history; where the variants are retained by comparisons that no member represents, the retained practice has, at the lineage, selected provenance; retention by represented criticism is not selection at the lineage, since a member of its history represents the practice; where an episode's construction witness prepares the retained variant and the practice is available in that episode as a represented target, the variant has constructed provenance, and (G) and (EK) are assessed for the member concerned; and where there is no such episode, no provenance is assigned beyond what the clauses of Part IV give.
~~~

### Amendment 4.29

- kind: replace
- later lines: amendment 4.28
- findings: N4-04
- decision: R4.3
- derivations: 3; Attack D; Attack F
- reason: Where no episode prepares the retained variant, retention by represented criticism gives the practice no provenance of its own: the variant keeps what its preparation gave it, and a practice whose retained variants nothing of Part IV's kinds prepared is accidental at the lineage and represents nothing there.

OLD
~~~text
**Lineages.** A practice retained in a lineage by selection among variants of its carriers, which no member holds as a represented target, has selected provenance at the lineage and no owner. The history of that selection is the record of comparisons among the variants, not of changes applied to one transport. When such a history is used with the selection definitions of Part IV, the record identifies the edit–boundary pairs under which each variant was retained; a narrative about comparisons without those pairs leaves the selection claim incomplete. For Derivation 3, the history \(H\) of the retained practice is the set of pairs under which the retained variant was retained, as the record identifies them. A member who holds the practice by relay holds a dependence with a rule's signature, not an account of why it works, and (EK) holds for no one. Where a member reconstructs the practice and its account, (G) and (EK) are assessed for that member. Where members design some variants, or retain variants by criticism that holds the practice as a represented target, provenance is recorded layer by layer (Part IV): read under the lineage's boundary the practice is a transport of the lineage, and read under a member's boundary a variant is a transport of that member (Part XII), and each has exactly one provenance; a variant designed in an episode whose construction witness prepares it, with the practice available in that episode as a represented target, has constructed provenance, owned by its designer, and a variant said to be designed without such an episode is not thereby constructed; a designer whose design comes before the comparisons and who takes no part in them is not a member of the lineage's selection history; where the variants are retained by comparisons that no member represents, the retained practice has, at the lineage, selected provenance; retention by represented criticism is not selection at the lineage, since a member of its history represents the practice; where an episode's construction witness prepares the retained variant and the practice is available in that episode as a represented target, the variant has constructed provenance, and (G) and (EK) are assessed for the member concerned; and where there is no such episode, no provenance is assigned beyond what the clauses of Part IV give.
~~~

NEW
~~~text
**Lineages.** A practice retained in a lineage by selection among variants of its carriers, which no member holds as a represented target, has selected provenance at the lineage and no owner. The history of that selection is the record of comparisons among the variants, not of changes applied to one transport. When such a history is used with the selection definitions of Part IV, the record identifies the edit–boundary pairs under which each variant was retained; a narrative about comparisons without those pairs leaves the selection claim incomplete. For Derivation 3, the history \(H\) of the retained practice is the set of pairs under which the retained variant was retained, as the record identifies them. A member who holds the practice by relay holds a dependence with a rule's signature, not an account of why it works, and (EK) holds for no one. Where a member reconstructs the practice and its account, (G) and (EK) are assessed for that member. Where members design some variants, or retain variants by criticism that holds the practice as a represented target, provenance is recorded layer by layer (Part IV): read under the lineage's boundary the practice is a transport of the lineage, and read under a member's boundary a variant is a transport of that member (Part XII), and each has exactly one provenance; a variant designed in an episode whose construction witness prepares it, with the practice available in that episode as a represented target, has constructed provenance, owned by its designer, and a variant said to be designed without such an episode is not thereby constructed; a designer whose design comes before the comparisons and who takes no part in them is not a member of the lineage's selection history; where the variants are retained by comparisons that no member represents, the retained practice has, at the lineage, selected provenance; retention by represented criticism is not selection at the lineage, since a member of its history represents the practice; where an episode's construction witness prepares the retained variant and the practice is available in that episode as a represented target, the variant has constructed provenance, and (G) and (EK) are assessed for the member concerned; and where there is no such episode, the retention prepares nothing and gives the practice no provenance of its own (Part IV): the retained variant keeps the provenance its preparation gave it, and a practice whose retained variants no process of Part IV's kinds prepared, as when they arose by unintended variation, is accidental at the lineage and makes nothing represent there.
~~~

### Amendment 4.30

- kind: replace
- later lines: 612
- findings: C-12
- decision: wording
- reason: The collective subject that the sentence denies is pointed at a system under an institutional boundary to which (EK) is attributed.

OLD
~~~text
**Institutional production.** A claim can be produced, authorized, criticized, and retained by different participants. Institutional standing records that history. It does not identify an individual who understands the claim, and it does not by itself create a collective subject that knows it. Where knowledge is attributed to an institution, the attribution specifies access to evidence, competent interpretation, responsibility for the claim, retrieval, and mechanisms of correction. Public acceptance without those organizations is social endorsement, not an instance of (EK).
~~~

NEW
~~~text
**Institutional production.** A claim can be produced, authorized, criticized, and retained by different participants. Institutional standing records that history. It does not identify an individual who understands the claim, and it does not by itself create a collective subject that knows it, a system under an institutional boundary to which (EK) is attributed. Where knowledge is attributed to an institution, the attribution specifies access to evidence, competent interpretation, responsibility for the claim, retrieval, and mechanisms of correction. Public acceptance without those organizations is social endorsement, not an instance of (EK).
~~~

### Amendment 4.31

- kind: replace
- later lines: amendment 4.30
- findings: C-06
- decision: R4.9
- derivations: 6
- reason: Knowledge is attributed to an institution by (EK) with the institution as the system under its boundary, and the five named organizations are what the record of that attribution must show; a record missing one leaves the attribution unsettled where its verdict depends on it.

OLD
~~~text
**Institutional production.** A claim can be produced, authorized, criticized, and retained by different participants. Institutional standing records that history. It does not identify an individual who understands the claim, and it does not by itself create a collective subject that knows it, a system under an institutional boundary to which (EK) is attributed. Where knowledge is attributed to an institution, the attribution specifies access to evidence, competent interpretation, responsibility for the claim, retrieval, and mechanisms of correction. Public acceptance without those organizations is social endorsement, not an instance of (EK).
~~~

NEW
~~~text
**Institutional production.** A claim can be produced, authorized, criticized, and retained by different participants. Institutional standing records that history. It does not identify an individual who understands the claim, and it does not by itself create a collective subject that knows it, a system under an institutional boundary to which (EK) is attributed. Knowledge is attributed to an institution only by an instance of (EK) with the institution as \(s\) under its declared boundary (Part XII), and the record of the attribution shows the organizations by which the institution gives access to evidence, interprets it competently, takes responsibility for the claim, retrieves it and corrects it; a record that does not show one of them leaves the attribution unsettled wherever its verdict depends on it (Part XIV). Public acceptance is social endorsement, not by itself an instance of (EK).
~~~

### Amendment 4.32

- kind: replace
- later lines: 652
- findings: C-13
- decision: wording
- derivations: Attack F
- reason: The routes the exception requires are those of the group's boundary declaration that carry the member's account where the capability needs it, and the sentence is said to state a necessary condition only.

OLD
~~~text
The boundary may include an individual, a dyad, a crew, a laboratory, or another organized system. Its declaration identifies participants, artifacts, records, communication routes, and resource access. An individual's capability is not inferred from the capability of a group to which the individual belongs. A group's retained capability is not inferred from one member's private account unless the required distribution and retrieval routes are present.
~~~

NEW
~~~text
The boundary may include an individual, a dyad, a crew, a laboratory, or another organized system. Its declaration identifies participants, artifacts, records, communication routes, and resource access. An individual's capability is not inferred from the capability of a group to which the individual belongs. A group's retained capability is not inferred from one member's private account unless distribution and retrieval routes, among the communication routes, records and resource access that the group's boundary declaration identifies, carry that account to the members and processes whose executions the capability needs; their presence is a necessary condition only, and the capability is attributed to the group only by an owned retained realization under its boundary (Owned capability, below).
~~~

### Amendment 4.33

- kind: replace
- later lines: 666
- findings: C-05
- decision: wording
- reason: A socially supplied recognizer belongs to the setting and is the system's own only where the declared boundary includes it, as the ownership rule says.

OLD
~~~text
Resources include time, memory, energy, notation, communication bandwidth, access to records, and permitted participation. A recognizer may be socially or institutionally supplied, but then it belongs to the declared setting and its own reliability is a further requirement. An output accepted by an evaluator whose provenance is unknown is not thereby recognizable as correct.
~~~

NEW
~~~text
Resources include time, memory, energy, notation, communication bandwidth, access to records, and permitted participation. A recognizer may be socially or institutionally supplied, but then it belongs to the declared setting, it is not the system's own unless the declared boundary includes it (Part X, Ownership), and its own reliability is a further requirement. An output accepted by an evaluator whose provenance is unknown is not thereby recognizable as correct.
~~~

### Amendment 4.34

- kind: replace
- later lines: 699
- findings: C-02
- decision: R4.12
- derivations: 6
- reason: Enable is defined as the text's own reading of enabling conditions gives it: the task is usable by the system under the enabling condition.

OLD
~~~text
In (U1) and (U2), \(\chi\) ranges over enabling conditions under which the enabled task is usable by the system (Part XII): resources within its reach under its declared contract, and completions recognizable without presupposing the capability. With \(\chi\) unrestricted, the universal classes would reduce to what the laws allow. Recursion does not entail universality; a historical extension does not certify it; a finite performance record does not establish it.
~~~

NEW
~~~text
In (U1) and (U2), \(\operatorname{Enable}(s,T,\chi)\) holds when \(\chi\) is an enabling condition under which task \(T\) is usable by the system \(s\), whose state is \(\xi_0\) (usability, Part XII), so \(\chi\) ranges over enabling conditions under which the enabled task is usable by the system: resources within its reach under its declared contract, and completions recognizable without presupposing the capability. With \(\chi\) unrestricted, the universal classes would reduce to what the laws allow. Recursion does not entail universality; a historical extension does not certify it; a finite performance record does not establish it.
~~~

### Amendment 4.35

- kind: replace
- later lines: 707
- findings: C-02
- decision: R4.12
- derivations: 6
- reason: The executions that (CT1) reads are named among the physical module's admitted processes.

OLD
~~~text
1. The **physical module** \(\Theta\): substrate state spaces, attributes, admitted processes, controlled-action interpretation, resources, accuracy grades, mechanistic organization, and \(\operatorname{Org}_\ell\), the organization a physical occurrence instantiates at a grain, with value domains read as in Part IV.
~~~

NEW
~~~text
1. The **physical module** \(\Theta\): substrate state spaces, attributes, admitted processes, the executions \(\operatorname{Exec}\) of a protocol among them (Part XII), controlled-action interpretation, resources, accuracy grades, mechanistic organization, and \(\operatorname{Org}_\ell\), the organization a physical occurrence instantiates at a grain, with value domains read as in Part IV.
~~~

### Amendment 4.36

- kind: replace
- later lines: amendment 3.15 (draft line 712)
- findings: N4-01
- decision: R4.2
- derivations: 6
- reason: The restatement judgment of an account claim is listed among the declared inputs, so the completion rule of draft line 714 reaches it.

OLD
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract (Part III), and, for the separate claim that a restriction is appropriate, what makes it appropriate, which no condition of an account reads (Part III); the family of variations in an assessment of support or boundary (Part VI); the system boundary, continuity and resource contract of an attribution (Part XII); a mechanistic claim's restriction of the admissible map class that the physical module supplies, where it declares one (Part XII), and the map class of any other claim that ranges over transports (Part IV); the interpretation of a representation claim (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the shared-origin and evaluator provenance of a receipt; and what a carrier was produced to be, where no population or construction fixes it (Part IV).
~~~

NEW
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract (Part III), and, for the separate claim that a restriction is appropriate, what makes it appropriate, which no condition of an account reads (Part III); the judgment of an account claim that no component merely restates the target's answer (Part V); the family of variations in an assessment of support or boundary (Part VI); the system boundary, continuity and resource contract of an attribution (Part XII); a mechanistic claim's restriction of the admissible map class that the physical module supplies, where it declares one (Part XII), and the map class of any other claim that ranges over transports (Part IV); the interpretation of a representation claim (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the shared-origin and evaluator provenance of a receipt; and what a carrier was produced to be, where no population or construction fixes it (Part IV).
~~~

### Amendment 4.37

- kind: replace
- later lines: amendment 4.36
- findings: C-02
- decision: R4.4
- derivations: 6
- reason: The license, scope, essential premises and their liveness of a standing claim are listed among the declared inputs.

OLD
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract (Part III), and, for the separate claim that a restriction is appropriate, what makes it appropriate, which no condition of an account reads (Part III); the judgment of an account claim that no component merely restates the target's answer (Part V); the family of variations in an assessment of support or boundary (Part VI); the system boundary, continuity and resource contract of an attribution (Part XII); a mechanistic claim's restriction of the admissible map class that the physical module supplies, where it declares one (Part XII), and the map class of any other claim that ranges over transports (Part IV); the interpretation of a representation claim (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the shared-origin and evaluator provenance of a receipt; and what a carrier was produced to be, where no population or construction fixes it (Part IV).
~~~

NEW
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract (Part III), and, for the separate claim that a restriction is appropriate, what makes it appropriate, which no condition of an account reads (Part III); the judgment of an account claim that no component merely restates the target's answer (Part V); the family of variations in an assessment of support or boundary (Part VI); the system boundary, continuity and resource contract of an attribution (Part XII); a mechanistic claim's restriction of the admissible map class that the physical module supplies, where it declares one (Part XII), and the map class of any other claim that ranges over transports (Part IV); the interpretation of a representation claim (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the license, scope, essential premises and their liveness in a standing claim (Part IX); the shared-origin and evaluator provenance of a receipt; and what a carrier was produced to be, where no population or construction fixes it (Part IV).
~~~

### Amendment 4.38

- kind: replace
- later lines: amendment 4.37
- findings: C-06
- decision: R4.9
- derivations: 6
- reason: The record of an institutional attribution of knowledge is listed, so that a record missing one of the organizations it must show is a missing input that the completion rule reaches.

OLD
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract (Part III), and, for the separate claim that a restriction is appropriate, what makes it appropriate, which no condition of an account reads (Part III); the judgment of an account claim that no component merely restates the target's answer (Part V); the family of variations in an assessment of support or boundary (Part VI); the system boundary, continuity and resource contract of an attribution (Part XII); a mechanistic claim's restriction of the admissible map class that the physical module supplies, where it declares one (Part XII), and the map class of any other claim that ranges over transports (Part IV); the interpretation of a representation claim (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the license, scope, essential premises and their liveness in a standing claim (Part IX); the shared-origin and evaluator provenance of a receipt; and what a carrier was produced to be, where no population or construction fixes it (Part IV).
~~~

NEW
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract (Part III), and, for the separate claim that a restriction is appropriate, what makes it appropriate, which no condition of an account reads (Part III); the judgment of an account claim that no component merely restates the target's answer (Part V); the family of variations in an assessment of support or boundary (Part VI); the system boundary, continuity and resource contract of an attribution (Part XII); a mechanistic claim's restriction of the admissible map class that the physical module supplies, where it declares one (Part XII), and the map class of any other claim that ranges over transports (Part IV); the interpretation of a representation claim (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the license, scope, essential premises and their liveness in a standing claim (Part IX); the shared-origin and evaluator provenance of a receipt; the record of the organizations that an attribution of knowledge to an institution shows (Part XI); and what a carrier was produced to be, where no population or construction fixes it (Part IV).
~~~

### Amendment 4.39

- kind: replace
- later lines: amendment 4.38
- findings: C-02, C-10
- decision: wording
- derivations: 6
- reason: The shared-origin relation is listed with the grain at which it compares causal histories, and the list, with the next paragraph's, is said to be the complete list of declared inputs.

OLD
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract (Part III), and, for the separate claim that a restriction is appropriate, what makes it appropriate, which no condition of an account reads (Part III); the judgment of an account claim that no component merely restates the target's answer (Part V); the family of variations in an assessment of support or boundary (Part VI); the system boundary, continuity and resource contract of an attribution (Part XII); a mechanistic claim's restriction of the admissible map class that the physical module supplies, where it declares one (Part XII), and the map class of any other claim that ranges over transports (Part IV); the interpretation of a representation claim (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the license, scope, essential premises and their liveness in a standing claim (Part IX); the shared-origin and evaluator provenance of a receipt; the record of the organizations that an attribution of knowledge to an institution shows (Part XI); and what a carrier was produced to be, where no population or construction fixes it (Part IV).
~~~

NEW
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract (Part III), and, for the separate claim that a restriction is appropriate, what makes it appropriate, which no condition of an account reads (Part III); the judgment of an account claim that no component merely restates the target's answer (Part V); the family of variations in an assessment of support or boundary (Part VI); the system boundary, continuity and resource contract of an attribution (Part XII); a mechanistic claim's restriction of the admissible map class that the physical module supplies, where it declares one (Part XII), and the map class of any other claim that ranges over transports (Part IV); the interpretation of a representation claim (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the license, scope, essential premises and their liveness in a standing claim (Part IX); the shared-origin relation of a receipt, with the grain at which it compares causal histories (Part IX), and the evaluator provenance of a receipt; the record of the organizations that an attribution of knowledge to an institution shows (Part XI); and what a carrier was produced to be, where no population or construction fixes it (Part IV). These, with the inputs of graded and scoped claims in the next paragraph, are the complete list of declared inputs (Derivation 6).
~~~

### Amendment 4.40

- kind: replace
- later lines: 716
- findings: N4-05, C-05
- decision: wording
- derivations: 11
- reason: The sketch sentence claims fidelity for a sketch's transport only where it is the composite and Derivation 11's conditions hold; and the setting is said to record the conditions under which a claim is made while the boundary decides what is the system's own.

OLD
~~~text
**Indices, not primitives.** Grain \(\ell\), boundary \(\beta\), continuity \(\Omega\), contract \(C\), and, where invoked, participant setting \(\zeta\) are declared indices. Every claim is relative to them; none is a predicate that could be true or false. An index that has not been declared is a missing input when the claim needs it. Grain indexes the part–whole level at which an organization is read. A sketch and its completion at one level are not related by a change of level but by a transport from the completion to the sketch, through which the sketch's transport from the target factors under the composition conditions (Derivation 11). Refining a model at a level and changing level are two operations, and a claim says which it makes.
~~~

NEW
~~~text
**Indices, not primitives.** Grain \(\ell\), boundary \(\beta\), continuity \(\Omega\), contract \(C\), and, where invoked, participant setting \(\zeta\) are declared indices. Every claim is relative to them; none is a predicate that could be true or false. An index that has not been declared is a missing input when the claim needs it. The participant setting records the conditions under which a claim is made; what is the system's own is decided by the boundary (Part X, Ownership). Grain indexes the part–whole level at which an organization is read. A sketch and its completion at one level are not related by a change of level but by a transport from the completion to the sketch; where the sketch's transport from the target is the composite of the completion's transport from the target with that transport, and the conditions of Derivation 11 hold for the two, the sketch's transport is faithful because they are, and where they fail, background compatibility among them, no such conclusion is drawn. Refining a model at a level and changing level are two operations, and a claim says which it makes.
~~~

### Amendment 4.41

- kind: replace
- later lines: amendment 1.21 (draft line 718)
- findings: N4-01
- decision: R4.2
- derivations: 6
- reason: The dependence order places the restatement judgment under (E).

OLD
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit of a carrier's tracking depend on (R) and normal conditions, and the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII). (K1) depends on (E). Deploy depends on (R) and (CT1). Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build. (P) depends on histories and active routes. (EK) depends on (G), (P), (E) and Deploy. (RC), (U1)–(U3) depend on all of the above, usability included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

NEW
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those and on the declared judgment that no component merely restates the target's answer. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit of a carrier's tracking depend on (R) and normal conditions, and the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII). (K1) depends on (E). Deploy depends on (R) and (CT1). Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build. (P) depends on histories and active routes. (EK) depends on (G), (P), (E) and Deploy. (RC), (U1)–(U3) depend on all of the above, usability included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

### Amendment 4.42

- kind: replace
- later lines: amendment 4.41
- findings: C-02
- decision: R4.4
- derivations: 6
- reason: The dependence order places (K2) on its declared inputs, and Result and ProducesVia under (EK).

OLD
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those and on the declared judgment that no component merely restates the target's answer. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit of a carrier's tracking depend on (R) and normal conditions, and the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII). (K1) depends on (E). Deploy depends on (R) and (CT1). Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build. (P) depends on histories and active routes. (EK) depends on (G), (P), (E) and Deploy. (RC), (U1)–(U3) depend on all of the above, usability included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

NEW
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those and on the declared judgment that no component merely restates the target's answer. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit of a carrier's tracking depend on (R) and normal conditions, and the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII). (K1) depends on (E); (K2) depends on its declared license, scope, essential premises and their liveness. Deploy depends on (R) and (CT1). Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build. (P) depends on histories and active routes. (EK) depends on (G), (P), (E), Deploy, \(\operatorname{Result}\) and \(\operatorname{ProducesVia}\), which depend on histories, (R), active routes and Deploy. (RC), (U1)–(U3) depend on all of the above, usability included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

### Amendment 4.43

- kind: replace
- later lines: amendment 4.42
- findings: C-05
- decision: R4.6
- derivations: 6
- reason: Deploy depends on the declared participant setting.

OLD
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those and on the declared judgment that no component merely restates the target's answer. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit of a carrier's tracking depend on (R) and normal conditions, and the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII). (K1) depends on (E); (K2) depends on its declared license, scope, essential premises and their liveness. Deploy depends on (R) and (CT1). Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build. (P) depends on histories and active routes. (EK) depends on (G), (P), (E), Deploy, \(\operatorname{Result}\) and \(\operatorname{ProducesVia}\), which depend on histories, (R), active routes and Deploy. (RC), (U1)–(U3) depend on all of the above, usability included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

NEW
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those and on the declared judgment that no component merely restates the target's answer. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit of a carrier's tracking depend on (R) and normal conditions, and the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII). (K1) depends on (E); (K2) depends on its declared license, scope, essential premises and their liveness. Deploy depends on (R), (CT1) and the declared participant setting. Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build. (P) depends on histories and active routes. (EK) depends on (G), (P), (E), Deploy, \(\operatorname{Result}\) and \(\operatorname{ProducesVia}\), which depend on histories, (R), active routes and Deploy. (RC), (U1)–(U3) depend on all of the above, usability included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

### Amendment 4.44

- kind: replace
- later lines: amendment 4.43
- findings: C-04
- decision: R4.8
- derivations: 6
- reason: Substantive question construction depends on a local difference witness against each prior contract in the repertoire before the episode.

OLD
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those and on the declared judgment that no component merely restates the target's answer. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit of a carrier's tracking depend on (R) and normal conditions, and the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII). (K1) depends on (E); (K2) depends on its declared license, scope, essential premises and their liveness. Deploy depends on (R), (CT1) and the declared participant setting. Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build. (P) depends on histories and active routes. (EK) depends on (G), (P), (E), Deploy, \(\operatorname{Result}\) and \(\operatorname{ProducesVia}\), which depend on histories, (R), active routes and Deploy. (RC), (U1)–(U3) depend on all of the above, usability included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

NEW
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those and on the declared judgment that no component merely restates the target's answer. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit of a carrier's tracking depend on (R) and normal conditions, and the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII). (K1) depends on (E); (K2) depends on its declared license, scope, essential premises and their liveness. Deploy depends on (R), (CT1) and the declared participant setting. Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness against each prior contract in \(\operatorname{RepSet}_{<e}(s,h)\), and so on Deploy. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build. (P) depends on histories and active routes. (EK) depends on (G), (P), (E), Deploy, \(\operatorname{Result}\) and \(\operatorname{ProducesVia}\), which depend on histories, (R), active routes and Deploy. (RC), (U1)–(U3) depend on all of the above, usability included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

### Amendment 4.45

- kind: replace
- later lines: amendment 4.44
- findings: A-04
- decision: R4.7
- derivations: 6
- reason: Substantive question construction depends on (F1), (F2) and (A) for the candidates it compares.

OLD
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those and on the declared judgment that no component merely restates the target's answer. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit of a carrier's tracking depend on (R) and normal conditions, and the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII). (K1) depends on (E); (K2) depends on its declared license, scope, essential premises and their liveness. Deploy depends on (R), (CT1) and the declared participant setting. Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness against each prior contract in \(\operatorname{RepSet}_{<e}(s,h)\), and so on Deploy. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build. (P) depends on histories and active routes. (EK) depends on (G), (P), (E), Deploy, \(\operatorname{Result}\) and \(\operatorname{ProducesVia}\), which depend on histories, (R), active routes and Deploy. (RC), (U1)–(U3) depend on all of the above, usability included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

NEW
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those and on the declared judgment that no component merely restates the target's answer. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit of a carrier's tracking depend on (R) and normal conditions, and the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII). (K1) depends on (E); (K2) depends on its declared license, scope, essential premises and their liveness. Deploy depends on (R), (CT1) and the declared participant setting. Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness against each prior contract in \(\operatorname{RepSet}_{<e}(s,h)\), and so on Deploy, and on (F1), (F2) and (A) for the candidates it compares. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build. (P) depends on histories and active routes. (EK) depends on (G), (P), (E), Deploy, \(\operatorname{Result}\) and \(\operatorname{ProducesVia}\), which depend on histories, (R), active routes and Deploy. (RC), (U1)–(U3) depend on all of the above, usability included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

### Amendment 4.46

- kind: replace
- later lines: amendment 4.45
- findings: C-02
- decision: R4.12
- derivations: 6
- reason: The dependence order names Enable among what (U1) to (U3) depend on.

OLD
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those and on the declared judgment that no component merely restates the target's answer. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit of a carrier's tracking depend on (R) and normal conditions, and the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII). (K1) depends on (E); (K2) depends on its declared license, scope, essential premises and their liveness. Deploy depends on (R), (CT1) and the declared participant setting. Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness against each prior contract in \(\operatorname{RepSet}_{<e}(s,h)\), and so on Deploy, and on (F1), (F2) and (A) for the candidates it compares. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build. (P) depends on histories and active routes. (EK) depends on (G), (P), (E), Deploy, \(\operatorname{Result}\) and \(\operatorname{ProducesVia}\), which depend on histories, (R), active routes and Deploy. (RC), (U1)–(U3) depend on all of the above, usability included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

NEW
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those and on the declared judgment that no component merely restates the target's answer. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit of a carrier's tracking depend on (R) and normal conditions, and the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII). (K1) depends on (E); (K2) depends on its declared license, scope, essential premises and their liveness. Deploy depends on (R), (CT1) and the declared participant setting. Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness against each prior contract in \(\operatorname{RepSet}_{<e}(s,h)\), and so on Deploy, and on (F1), (F2) and (A) for the candidates it compares. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build. (P) depends on histories and active routes. (EK) depends on (G), (P), (E), Deploy, \(\operatorname{Result}\) and \(\operatorname{ProducesVia}\), which depend on histories, (R), active routes and Deploy. (RC), (U1)–(U3) depend on all of the above, usability and \(\operatorname{Enable}\) included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

### Amendment 4.47

- kind: replace
- later lines: 720
- findings: C-12
- decision: wording
- reason: The collective candidate is pointed at a group under a group boundary.

OLD
~~~text
**Membership.** The base class: interpretations supplying these data with correct typing, satisfying physical realization wherever a physical attribution is made. The creative-episode class: base interpretations with an instance of (G) connected to a critical episode. The knowledge-creation class: an instance of (EK). The recursive class: (RC). The universal class: (U3). A single originative act does not place its author in the universal class. A group output, an institutional endorsement, or a shared linguistic form does not by itself supply membership for any individual or collective candidate.
~~~

NEW
~~~text
**Membership.** The base class: interpretations supplying these data with correct typing, satisfying physical realization wherever a physical attribution is made. The creative-episode class: base interpretations with an instance of (G) connected to a critical episode. The knowledge-creation class: an instance of (EK). The recursive class: (RC). The universal class: (U3). A single originative act does not place its author in the universal class. A group output, an institutional endorsement, or a shared linguistic form does not by itself supply membership for any candidate, an individual or a group under a group boundary (Part XII).
~~~

### Amendment 4.48

- kind: replace
- later lines: 740
- findings: A-04, C-01
- decision: R4.7
- derivations: Attack E; 5
- reason: A padding case is named as the inert addition or relabelling that Part X defines.

OLD
~~~text
**Attack E — Question-finding.** A showing that treating a contract as a content, something that can be constructed, be new, and be the originative contribution of an episode, either trivializes creativity or fails to capture some genuine case of finding the right question (against Derivation 5). A syntactic padding case that has no local substantive-construction witness does not answer this attack; it is excluded by the definition. A genuine case that possesses the local witness and plainly is not question-finding would count.
~~~

NEW
~~~text
**Attack E — Question-finding.** A showing that treating a contract as a content, something that can be constructed, be new, and be the originative contribution of an episode, either trivializes creativity or fails to capture some genuine case of finding the right question (against Derivation 5). A syntactic padding case, an inert addition or relabelling (Part X), has no local substantive-construction witness and does not answer this attack; it is excluded by the definition. A genuine case that possesses the local witness and plainly is not question-finding would count.
~~~

### Amendment 4.49

- kind: replace
- later lines: 742
- findings: C-07
- decision: wording
- derivations: Attack F
- reason: Attack F names, as examples, the attributions the records force, and reads its last disjunct as a decomposition or class that cannot in principle be stated independently of the verdict.

OLD
~~~text
**Attack F — Social and physical realization.** A genuine explanatory or creative achievement whose distributed production, participant structure, or institutional history cannot be represented by the organizations and histories supplied here; or a case in which those records force an attribution that plainly misunderstands who produced, evaluated, or used the result. Equally exposed is a physical attribution whose mechanistic decomposition or map class cannot be stated independently of the desired verdict.
~~~

NEW
~~~text
**Attack F — Social and physical realization.** A genuine explanatory or creative achievement whose distributed production, participant structure, or institutional history cannot be represented by the organizations and histories supplied here; or a case in which those records force an attribution that plainly misunderstands who produced, evaluated, or used the result, the attributions they force including that construction by an anticipated or imagined critic is owned (Part X), that relay gives (EK) to no one (Part XI), that a final presenter inherits no contribution it reports (Part X), that an outside diagnosis or decisive question stays an outside contribution however it is executed (Parts IV, X), and that no individual's capability is inferred from a group's (Part XII). Equally exposed is a physical attribution whose mechanistic decomposition or map class cannot in principle be stated independently of the desired verdict; one that the physical module has not yet supplied leaves the verdict unsettled (Part XII) and does not by itself expose the attribution.
~~~

### Amendment 4.50

- kind: replace
- later lines: 800
- findings: N4-02
- decision: R4.10
- derivations: 5; Attack E
- reason: Derivation 5's claim is limited to questions whose contract and query are fixed; a question whose constraints are still open is not represented as a content, and its finding is not claimed (register entry G-03).

OLD
~~~text
**Claim.** A contract \(C\), together with its query, target coupling, and inquiry obligations, is an organization and can be the content \(c\) in (G). An episode whose originative contribution is a new contract can therefore satisfy (G), provided that the construction is substantively question-changing under Part X and the other conjuncts hold.
~~~

NEW
~~~text
**Claim.** A contract \(C\), together with its query, target coupling, and inquiry obligations, is an organization and can be the content \(c\) in (G). An episode whose originative contribution is a new contract can therefore satisfy (G), provided that the construction is substantively question-changing under Part X and the other conjuncts hold. The claim concerns a question whose contract and query are fixed; a question whose constraints are still open is not represented as a content, and its finding is not claimed.
~~~

### Amendment 4.51

- kind: replace
- later lines: 802
- findings: N4-02
- decision: wording
- derivations: 5
- reason: The proof gives the contract-content value domains of pairs read with the target, components that are relations on them, and a representation claim with a declared class and interpretation, and says why a bare membership encoding would not let (New) tell contracts apart.

OLD
~~~text
*Proof.* Give the contract-content ports for its edits, boundaries, query distinctions, target couplings, and obligations; components for its closure, coherence, and dependency conditions; and admitted edits that add, remove, or alter those structures. It is then a \(D\) in the sense of (O). Deploy, Build, and New apply. The local witness required for substantive question construction identifies what the new contract can answer, distinguish, test, or couple that the closest prior contract could not. Removing the added difference must change one of those organizations. An inert relabelling or an unexercised addition supplies no such change and therefore does not supply originative question-finding. ∎
~~~

NEW
~~~text
*Proof.* Give the contract-content ports for its edits, boundaries, query distinctions, target couplings, and obligations, the port for its pairs taking as values the pairs of the contract themselves, each read with the target's organization, so that a value carries the edit and boundary it admits and the target's relations under them; components for its closure, coherence, and dependency conditions, each a relation on those values; and admitted edits that add, remove, or alter those structures. It is then a \(D\) in the sense of (O). An encoding that recorded only whether each of a fixed list of pairs is in the contract would admit a recoding of values carrying one contract onto another that differs from it by a pair, and (New) could not tell them apart; with pairs as values, a recoding must carry each pair onto a pair with corresponding relations, and none carries a contract onto one that adds a pair of a new kind. A representation of the contract-content declares its map class and its interpretation (Part IV), as every representation claim does. Deploy, Build, and New apply. The local witness required for substantive question construction identifies what the new contract can answer, distinguish, test, or couple that the closest prior contract could not. Removing the added difference must change one of those organizations. An inert relabelling or an unexercised addition supplies no such change and therefore does not supply originative question-finding. ∎
~~~

### Amendment 4.52

- kind: replace
- later lines: amendment 4.51
- findings: C-04
- decision: R4.8
- derivations: 5
- reason: The proof's witness is read against each prior contract available to the episode, not the closest.

OLD
~~~text
*Proof.* Give the contract-content ports for its edits, boundaries, query distinctions, target couplings, and obligations, the port for its pairs taking as values the pairs of the contract themselves, each read with the target's organization, so that a value carries the edit and boundary it admits and the target's relations under them; components for its closure, coherence, and dependency conditions, each a relation on those values; and admitted edits that add, remove, or alter those structures. It is then a \(D\) in the sense of (O). An encoding that recorded only whether each of a fixed list of pairs is in the contract would admit a recoding of values carrying one contract onto another that differs from it by a pair, and (New) could not tell them apart; with pairs as values, a recoding must carry each pair onto a pair with corresponding relations, and none carries a contract onto one that adds a pair of a new kind. A representation of the contract-content declares its map class and its interpretation (Part IV), as every representation claim does. Deploy, Build, and New apply. The local witness required for substantive question construction identifies what the new contract can answer, distinguish, test, or couple that the closest prior contract could not. Removing the added difference must change one of those organizations. An inert relabelling or an unexercised addition supplies no such change and therefore does not supply originative question-finding. ∎
~~~

NEW
~~~text
*Proof.* Give the contract-content ports for its edits, boundaries, query distinctions, target couplings, and obligations, the port for its pairs taking as values the pairs of the contract themselves, each read with the target's organization, so that a value carries the edit and boundary it admits and the target's relations under them; components for its closure, coherence, and dependency conditions, each a relation on those values; and admitted edits that add, remove, or alter those structures. It is then a \(D\) in the sense of (O). An encoding that recorded only whether each of a fixed list of pairs is in the contract would admit a recoding of values carrying one contract onto another that differs from it by a pair, and (New) could not tell them apart; with pairs as values, a recoding must carry each pair onto a pair with corresponding relations, and none carries a contract onto one that adds a pair of a new kind. A representation of the contract-content declares its map class and its interpretation (Part IV), as every representation claim does. Deploy, Build, and New apply. The local witness required for substantive question construction identifies what the new contract can answer, distinguish, test, or couple that a prior contract available to the episode could not, against each such prior contract. Removing the added difference must change one of those organizations. An inert relabelling or an unexercised addition supplies no such change and therefore does not supply originative question-finding. ∎
~~~

### Amendment 4.53

- kind: replace
- later lines: amendment 4.52
- findings: A-04, C-01
- decision: R4.7
- derivations: 5; Attack E
- reason: The proof reads the excluded additions as inert in Part X's sense.

OLD
~~~text
*Proof.* Give the contract-content ports for its edits, boundaries, query distinctions, target couplings, and obligations, the port for its pairs taking as values the pairs of the contract themselves, each read with the target's organization, so that a value carries the edit and boundary it admits and the target's relations under them; components for its closure, coherence, and dependency conditions, each a relation on those values; and admitted edits that add, remove, or alter those structures. It is then a \(D\) in the sense of (O). An encoding that recorded only whether each of a fixed list of pairs is in the contract would admit a recoding of values carrying one contract onto another that differs from it by a pair, and (New) could not tell them apart; with pairs as values, a recoding must carry each pair onto a pair with corresponding relations, and none carries a contract onto one that adds a pair of a new kind. A representation of the contract-content declares its map class and its interpretation (Part IV), as every representation claim does. Deploy, Build, and New apply. The local witness required for substantive question construction identifies what the new contract can answer, distinguish, test, or couple that a prior contract available to the episode could not, against each such prior contract. Removing the added difference must change one of those organizations. An inert relabelling or an unexercised addition supplies no such change and therefore does not supply originative question-finding. ∎
~~~

NEW
~~~text
*Proof.* Give the contract-content ports for its edits, boundaries, query distinctions, target couplings, and obligations, the port for its pairs taking as values the pairs of the contract themselves, each read with the target's organization, so that a value carries the edit and boundary it admits and the target's relations under them; components for its closure, coherence, and dependency conditions, each a relation on those values; and admitted edits that add, remove, or alter those structures. It is then a \(D\) in the sense of (O). An encoding that recorded only whether each of a fixed list of pairs is in the contract would admit a recoding of values carrying one contract onto another that differs from it by a pair, and (New) could not tell them apart; with pairs as values, a recoding must carry each pair onto a pair with corresponding relations, and none carries a contract onto one that adds a pair of a new kind. A representation of the contract-content declares its map class and its interpretation (Part IV), as every representation claim does. Deploy, Build, and New apply. The local witness required for substantive question construction identifies what the new contract can answer, distinguish, test, or couple that a prior contract available to the episode could not, against each such prior contract. Removing the added difference must change one of those organizations, and so which candidates satisfy (F1), (F2) and (A) (Part X). An inert relabelling or an inert addition, such as a renamed duplicate of a pair or a pair under which the target's relations are those of the unedited pair, supplies no such change and therefore does not supply originative question-finding. ∎
~~~

### Amendment 4.54

- kind: replace
- later lines: amendment 3.21 (draft line 843)
- findings: N4-06
- decision: wording
- derivations: 10
- reason: Derivation 10 states the judgment that no component of the simulation's candidate restates the answer, with its ground, which (E) needs and amendment 4.10 requires a positive account verdict to state.

OLD
~~~text
The representation the episode deploys is held by the carrier \(o\) whose organization at the episode's grain is \(S_1\). It names a transport \(r\) from \(S_1\) to a content organization \(Q\) of the two things: a continuity component per thing, which \(r\) anchors in that thing's persistence component with all its ports exposed, and, as assembly background, components for the things' initial states and a readout of the occupancy of the cells. \(r\) sends each port, edit and boundary of \(S_1\) to its counterpart in \(Q\); its contract \(C_o\) is the set of pairs to which \(t_1\) translates the extended contract, and the interpretation of the representation claim is \(r\)'s own translation on \(C_o\). \(r\) is faithful on \(C_o\), since at every pair the two sides of (F1) and of (F2) are counterpart relations. The content \(c\) is made up of \(Q\) and the candidate that has the question \(S_1\) answers, the transport \(t_Q\) that anchors and translates as \(t_1\) does with each part of \(S_1\) replaced by its counterpart in \(Q\), and the continuity components of \(Q\) as its active set; that candidate is an account because the candidate of \(S_1\) is one and \(r\) carries the one onto the other (Derivation 8). If \(S_1\) and \(r\) were built by an owned subhistory containing a nontrivial binding construction, the binding of a persistence component to a continuity subnetwork, which held \(P\) as a represented target and prepared \(r\) for use on \(P\), and \(c\) is not in the prior repertoire, then \(o\) represents \(c\) directed at \(P\) by (R), and (G) holds. If it repairs the obligation "possess a deployable account of re-emergence after occlusion" while protecting "predict displacements correctly," then (P) holds; and since the account is adequate on its contract and deployable, (EK) holds.
~~~

NEW
~~~text
The representation the episode deploys is held by the carrier \(o\) whose organization at the episode's grain is \(S_1\). It names a transport \(r\) from \(S_1\) to a content organization \(Q\) of the two things: a continuity component per thing, which \(r\) anchors in that thing's persistence component with all its ports exposed, and, as assembly background, components for the things' initial states and a readout of the occupancy of the cells. \(r\) sends each port, edit and boundary of \(S_1\) to its counterpart in \(Q\); its contract \(C_o\) is the set of pairs to which \(t_1\) translates the extended contract, and the interpretation of the representation claim is \(r\)'s own translation on \(C_o\). \(r\) is faithful on \(C_o\), since at every pair the two sides of (F1) and of (F2) are counterpart relations. The content \(c\) is made up of \(Q\) and the candidate that has the question \(S_1\) answers, the transport \(t_Q\) that anchors and translates as \(t_1\) does with each part of \(S_1\) replaced by its counterpart in \(Q\), and the continuity components of \(Q\) as its active set; that candidate is an account because the candidate of \(S_1\) is one, the judgment that no component of it merely restates the answer included, since its persistence components carry positions forward from velocities and initial states and none of them holds the occupancy asked about, which the readout computes from the positions, and \(r\) carries the one onto the other (Derivation 8). If \(S_1\) and \(r\) were built by an owned subhistory containing a nontrivial binding construction, the binding of a persistence component to a continuity subnetwork, which held \(P\) as a represented target and prepared \(r\) for use on \(P\), and \(c\) is not in the prior repertoire, then \(o\) represents \(c\) directed at \(P\) by (R), and (G) holds. If it repairs the obligation "possess a deployable account of re-emergence after occlusion" while protecting "predict displacements correctly," then (P) holds; and since the account is adequate on its contract and deployable, (EK) holds.
~~~

### Amendment 4.55

- kind: replace
- later lines: amendment 4.54
- findings: C-02
- decision: R4.4
- derivations: 10
- reason: The closing step to (EK) states the hypotheses that Result and ProducesVia, as defined by amendment 4.27, need: the repair's active route passes through the carrier that deploys the content, which the change's history produced.

OLD
~~~text
The representation the episode deploys is held by the carrier \(o\) whose organization at the episode's grain is \(S_1\). It names a transport \(r\) from \(S_1\) to a content organization \(Q\) of the two things: a continuity component per thing, which \(r\) anchors in that thing's persistence component with all its ports exposed, and, as assembly background, components for the things' initial states and a readout of the occupancy of the cells. \(r\) sends each port, edit and boundary of \(S_1\) to its counterpart in \(Q\); its contract \(C_o\) is the set of pairs to which \(t_1\) translates the extended contract, and the interpretation of the representation claim is \(r\)'s own translation on \(C_o\). \(r\) is faithful on \(C_o\), since at every pair the two sides of (F1) and of (F2) are counterpart relations. The content \(c\) is made up of \(Q\) and the candidate that has the question \(S_1\) answers, the transport \(t_Q\) that anchors and translates as \(t_1\) does with each part of \(S_1\) replaced by its counterpart in \(Q\), and the continuity components of \(Q\) as its active set; that candidate is an account because the candidate of \(S_1\) is one, the judgment that no component of it merely restates the answer included, since its persistence components carry positions forward from velocities and initial states and none of them holds the occupancy asked about, which the readout computes from the positions, and \(r\) carries the one onto the other (Derivation 8). If \(S_1\) and \(r\) were built by an owned subhistory containing a nontrivial binding construction, the binding of a persistence component to a continuity subnetwork, which held \(P\) as a represented target and prepared \(r\) for use on \(P\), and \(c\) is not in the prior repertoire, then \(o\) represents \(c\) directed at \(P\) by (R), and (G) holds. If it repairs the obligation "possess a deployable account of re-emergence after occlusion" while protecting "predict displacements correctly," then (P) holds; and since the account is adequate on its contract and deployable, (EK) holds.
~~~

NEW
~~~text
The representation the episode deploys is held by the carrier \(o\) whose organization at the episode's grain is \(S_1\). It names a transport \(r\) from \(S_1\) to a content organization \(Q\) of the two things: a continuity component per thing, which \(r\) anchors in that thing's persistence component with all its ports exposed, and, as assembly background, components for the things' initial states and a readout of the occupancy of the cells. \(r\) sends each port, edit and boundary of \(S_1\) to its counterpart in \(Q\); its contract \(C_o\) is the set of pairs to which \(t_1\) translates the extended contract, and the interpretation of the representation claim is \(r\)'s own translation on \(C_o\). \(r\) is faithful on \(C_o\), since at every pair the two sides of (F1) and of (F2) are counterpart relations. The content \(c\) is made up of \(Q\) and the candidate that has the question \(S_1\) answers, the transport \(t_Q\) that anchors and translates as \(t_1\) does with each part of \(S_1\) replaced by its counterpart in \(Q\), and the continuity components of \(Q\) as its active set; that candidate is an account because the candidate of \(S_1\) is one, the judgment that no component of it merely restates the answer included, since its persistence components carry positions forward from velocities and initial states and none of them holds the occupancy asked about, which the readout computes from the positions, and \(r\) carries the one onto the other (Derivation 8). If \(S_1\) and \(r\) were built by an owned subhistory containing a nontrivial binding construction, the binding of a persistence component to a continuity subnetwork, which held \(P\) as a represented target and prepared \(r\) for use on \(P\), and \(c\) is not in the prior repertoire, then \(o\) represents \(c\) directed at \(P\) by (R), and (G) holds. If that subhistory's change \(\Delta\) repairs the obligation "possess a deployable account of re-emergence after occlusion" while protecting "predict displacements correctly," through an active route that passes through \(o\), then (P) holds, \(c\) is in \(\operatorname{Result}(\Delta)\), since \(o\) represents it and the history of \(\Delta\) produced \(o\), and \(\operatorname{ProducesVia}\) holds; and since the account is adequate on its contract and deployable, (EK) holds.
~~~

### Amendment 4.56

- kind: replace
- later lines: 366
- findings: N4-01
- decision: R4.2
- reason: The positive verdict on a table that encodes every response states the restatement judgment, as amendment 4.10 requires of every positive account verdict.

OLD
~~~text
A **table of observed answers** has no component whose relation is replaced by an intervention; it fails (F1) under any contract containing one. A table that genuinely encodes an organization's response to every admitted change is not a table in that sense: it satisfies (F1) as a decomposition does, and it is an account. The word "table" settles nothing; the response under the admitted changes does.
~~~

NEW
~~~text
A **table of observed answers** has no component whose relation is replaced by an intervention; it fails (F1) under any contract containing one. A table that genuinely encodes an organization's response to every admitted change is not a table in that sense: it satisfies (F1) as a decomposition does, and, with the judgment stated that none of its components merely restates the answer (Part V), it is an account. The word "table" settles nothing; the response under the admitted changes does.
~~~

### Amendment 4.57

- kind: replace
- later lines: 451
- findings: N4-01
- decision: R4.2
- reason: The positive verdict on the two balances states the restatement judgment, as amendment 4.10 requires of every positive account verdict.

OLD
~~~text
For the two balances \(M=\begin{pmatrix}1&1&0\\1&0&1\end{pmatrix}\) on nonnegative masses \((x,b_A,b_B)\), the kernel is spanned by \((1,-1,-1)\); the readings identify \(b_B-b_A\) and not \(x\). This is an account of a limitation. "Set \(b_B=0\) because it gives the mass I favour" is not an inference from the readings; its support is circular though its content might be true.
~~~

NEW
~~~text
For the two balances \(M=\begin{pmatrix}1&1&0\\1&0&1\end{pmatrix}\) on nonnegative masses \((x,b_A,b_B)\), the kernel is spanned by \((1,-1,-1)\); the readings identify \(b_B-b_A\) and not \(x\). With the judgment stated that no component, each a balance's linear relation, merely restates the answer, this is an account of a limitation. "Set \(b_B=0\) because it gives the mass I favour" is not an inference from the readings; its support is circular though its content might be true.
~~~

### Amendment 4.58

- kind: replace
- later lines: 727
- findings: N4-01
- decision: R4.2
- derivations: Attack A
- reason: Attack A's table that encodes every response is an account only with the restatement judgment stated, as amendment 4.10 requires of every positive account verdict.

OLD
~~~text
**Attack A — Sufficiency.** A candidate meeting all five conditions of (E) on an admitted contract, with a non-declared transport, that plainly provides no account. Part V says which of the five each classic attempt fails: a table of observed answers fails (F1); a reversed calculation fails (F2) under the production contract; conclusion-as-premise, and an answer that moves only when it is overwritten, fail non-circular dependence. A table that encodes the response to every admitted change fails none and is an account, so it is not a counterexample; a new attempt must fail none and still explain nothing.
~~~

NEW
~~~text
**Attack A — Sufficiency.** A candidate meeting all five conditions of (E) on an admitted contract, with a non-declared transport, that plainly provides no account. Part V says which of the five each classic attempt fails: a table of observed answers fails (F1); a reversed calculation fails (F2) under the production contract; conclusion-as-premise, and an answer that moves only when it is overwritten, fail non-circular dependence. A table that encodes the response to every admitted change, with the judgment stated that no entry merely restates the answer, fails none and is an account, so it is not a counterexample; a new attempt must fail none and still explain nothing.
~~~

## 4. Derivations and attacks after the amendments

| Derivation or attack | Status | Reason | Script |
|---|---|---|---|
| Derivation 5 (question-finding is representable, draft lines 799 to 805) | holds with a hypothesis the amended text states | The claim is limited to a question whose contract and query are fixed (draft line 801); the proof gives the contract-content a port whose values are pairs read with the target, so that no recoding carries a contract onto one that adds a pair of a new kind, the witness is read against each prior contract, and the excluded additions are inert in the sense of draft line 572. | `b4d_inert_prior_amended.py` |
| Substantive question construction (draft lines 565 to 572) | holds as stated | Under amendment 4.23 a pair is inert exactly when the solution sets the conditions read are those under one pair already in the contract or under the unedited pair; the argument for each half is given below, and the search finds both halves on two small universes, one with subnetwork background. | `b4d_inert_prior_amended.py` |
| Attack E (draft line 740) | holds as stated | The padding case is an inert addition or relabelling, which draft line 572 defines and which fails every clause; an invariance contrast is not inert, so the attack's genuine cases still count against Derivation 5. | `b4d_inert_prior_amended.py` |
| Derivation 6 (two primitives, draft lines 807 to 813) | holds with a hypothesis the amended text states | The names of standing are declared inputs and Result and ProducesVia are defined (draft lines 532, 608, 712), Enable is defined from usability and executions are in \(\Theta\) (draft lines 699, 707), the restatement judgment and the institutional record are declared inputs (draft lines 362, 612, 712); the phrases "problem-directed activity" and "recognized difficulty" in Deploy are said to be ordinary words and no predicate (draft line 549), which is the hypothesis under which Deploy counts as defined. | none |
| The completion rule (draft line 714) over the inputs this batch declares | holds as stated | Draft line 714 makes missing any input of draft line 712 that has not been stated; the judgment, the four standing inputs, the shared-origin relation and the institutional record are listed there, and the finite cases give unsettled exactly where the verdict depends on them. | `b4d_reasoner_amended.py` |
| Part IV's provenance clauses and Attack D (draft lines 258 to 270, 733 to 738) | holds as stated | Each transport still has exactly one provenance: a represented choice is no clause and leaves the provenance its preparation gave; amendment 4.07 makes the Induced clause's learner meet the Selected clause's condition that no member represents the candidates. Attack D's second item reads construction witnesses, which a bare choice does not supply. | `b4d_reasoner_amended.py` |
| (R) and its directed histories (draft lines 286 to 311), and lineages (draft line 610) | holds as stated | The lineage cases are read clause by clause; the consequence ruling 2 asks for is real and is reported in section 9, item 1. | `b4d_reasoner_amended.py` |
| Derivation 3 and its corollary (draft lines 781 to 789) | holds as stated | The amendments change no population, history or retention condition; a learner that represents the candidates or the condition is not a selection process, so it falls outside the theorem rather than against it. | none |
| Derivation 8 (equivariance, draft line 825) | holds as stated | The inputs this batch declares are among "the declared inputs and indices a claim carries", and the restatement judgment is label-blind by draft line 362's last sentence. | none |
| Derivation 7 (draft lines 815 to 821) | holds as stated | The prior contracts are those of \(\operatorname{RepSet}_{<e}(s,h)\), fixed by the episode's index, so the assessment and the episode stay at different indices. | none |
| Derivation 10, closing paragraph (draft line 843) | holds with a hypothesis the amended text states | The restatement judgment is stated with its ground, and the step to (EK) states that the change's active route passes through the carrier, which with Result and ProducesVia as defined (draft line 608) gives what (EK) reads. | none |
| Attack A (draft line 727) | holds as stated | The table that encodes every response is an account only with the restatement judgment stated, as draft line 362 requires; it remains no counterexample. | none |
| Attack F (draft line 742) | holds as stated | The forced attributions are listed as examples the body decides, and an unsupplied decomposition leaves the verdict unsettled rather than exposing it, which agrees with draft lines 638 and 714. | none |
| The sketch sentence (draft line 716) | holds with a hypothesis the amended text states | The sentence concludes fidelity of the sketch's transport only where the composite and Derivation 11's conditions hold, and draws no conclusion where background compatibility fails. | none |
| Derivation 11 | not claimed | No amendment of this batch touches it; draft line 716 only refers to it. | none |

### Derivation 5

The claim is existential and conditional: it says a contract can be the content in (G), given a fixed contract and query.

Draft line 801: "The claim concerns a question whose contract and query are fixed; a question whose constraints are still open is not represented as a content, and its finding is not claimed."

Proof sketch. The contract-content is an organization in the sense of (O) once its pair port takes the pairs as values, each read with the target's relations under it, and its components are relations on those values. A recoding (Derivation 8) is a bijection that carries components onto components, so it carries a pair onto a pair under which the target's relations correspond; hence no recoding carries a contract onto one that adds a pair whose relations correspond to none already present, and (New) can tell the two apart. On the bare membership encoding a value recoding of one port carries \(\{1,ax\}\) onto \(\{1,ax,az\}\), so the encoding the proof gives is needed. The local witness is required against each prior contract in the repertoire before the episode, and the excluded additions are inert in draft line 572's sense. Finite cases: `b4d_inert_prior_amended.py` shows the membership recoding, shows that the pair-valued encoding keeps \(\{1,ax\}\) apart from \(\{1,ax,az\}\) and from \(\{1,az\}\), and identifies \(\{1,ax\}\) with its renaming \(\{1,ax2\}\). It also shows that with \(P_b=\{1,ax,az,ax2\}\) in the repertoire the constructed \(\{1,ax,az\}\) is not substantive, since against \(P_b\) the difference is an inert duplicate, though it is substantive against \(\{1,ax\}\) alone; a rule of the closest prior by pair count would tie the two.

### Substantive question construction and Attack E

Draft line 572: "Any other added pair is not inert, an invariance contrast included, a pair under which the target's solutions change and the queried answer does not"

Proof sketch, first half. Suppose that under the added pair \(a\) every solution set that (F1), (F2) and (A) read on the target, that of each set of active components with the subnetwork background and that of the whole, equals its set under one pair \(a'\) already in the contract at the same boundary, or under the unedited pair. Each side of each condition at \(a\) is then the side at \(a'\) once \(\tau(a)=\tau(a')\) (or \(\tau(a)=1\)); the composition condition is met because \(a\) composes as \(a'\) does. So every candidate on the smaller contract extends, every candidate on the larger restricts to one, and removing \(a\) changes no candidate. Second half. Otherwise take the candidate that copies the target, anchors each component to itself with every port exposed, keeps the target's background, and admits only the images of the smaller contract's edits. It satisfies the conditions on the smaller contract, and at \(a\) every admitted edit reproduces the read sets of some pair already present, which by hypothesis differ from those under \(a\) at some set; so it fails at \(a\), and \(a\) is not inert. An invariance contrast changes the target's solutions, so it is not inert, and Attack E's genuine cases keep their force; a renamed duplicate and a pair whose relations are the unedited ones are inert, so the padding case is excluded by definition. Finite cases: on the first universe of `b4d_inert_prior_amended.py`, \(az\) is not inert, \(az0\) and \(ax2\) are, and inertness coincides with equality of read sets; on the second universe, with subnetwork background, a pair that changes an active relation only where the background already excludes is inert, and one that changes the solutions read with the background is not. The searched candidates are restricted (section 10).

### Derivation 6

Draft line 809: "Every predicate in Parts II–XIII is defined from \(\Theta\) (including \(\operatorname{Org}_\ell\)) and, where invoked, \(\mathcal N\), together with declared indices and declared inputs."

Following the dependence order (draft line 718), the names this batch takes up now reach the base: \(\operatorname{Lic}_s\), \(\operatorname{Scope}_s\), \(\operatorname{Prem}\) and \(\operatorname{Live}_s\) are declared inputs; \(\operatorname{Result}\) and \(\operatorname{ProducesVia}\) are defined from histories, (R), active routes and Deploy; \(\operatorname{Enable}\) is defined from usability, and \(\operatorname{Exec}\) is among \(\Theta\)'s admitted processes; the restatement judgment, the shared-origin relation with its grain and the institutional record are declared inputs. Deploy keeps one conjunct in ordinary words:

Draft line 549: "Problem-directed activity here, and a recognized difficulty in an episode (below), are read in their ordinary sense"

Draft line 549: "neither phrase is a predicate of the semantics (Derivation 6)."

So Derivation 6 holds for Deploy on the hypothesis the text states, that the ordinary-sense conjunct is a description of the system's activity and not a predicate of the semantics; section 9, item 4, says what this costs.

### The completion rule, provenance and lineages

`b4d_reasoner_amended.py` encodes the provenance clauses in order, the represented-choice sentence of the Accidental clause, the lineage cases of draft line 610, the completion rule of draft line 714 over the restatement judgment and the institutional record, and the repertoire at a setting. Each represented choice leaves the provenance its preparation alone gives; a practice kept by comparisons nobody represents is selected at the lineage, and one whose unintended variants were kept by represented criticism is accidental there. An account whose other conditions hold and whose judgment is unstated is unsettled, and one with another condition failing is settled negative. An institutional record lacking one organization leaves (EK) unsettled when the rest holds. A content deployed before only with a tutor is not in the repertoire at a setting without the tutor.

### Derivation 10 and Attack A

The closing paragraph's account verdict now states its judgment: the persistence components carry positions from velocities and initial states, and none holds the occupancy, which the readout computes from positions. The step to (EK) states its hypothesis: the subhistory's change repairs the obligation through an active route that passes through \(o\); then \(c\in\operatorname{Result}(\Delta)\), because \(o\) represents \(c\) and the history of \(\Delta\) produced \(o\), and ProducesVia holds by its definition. Batch 3's episode scripts were not re-run (section 10): the fidelity of \(t_1\) and \(r\) is unchanged by this batch. Attack A's table and the table of draft line 366 receive the account verdict with the judgment stated; the judgment is criticizable, and whether a table's entries restate the answer is not decided by the text.

## 5. Every finding of the batch and its outcome

| Finding | Outcome | By | Reason |
|---|---|---|---|
| A-04 | amended | 4.23, 4.45, 4.48, 4.53 | "Inert" is defined through the candidates that satisfy (F1), (F2) and (A), with the pairs that are inert and those that are not said exactly (answer recorded for R4.7, option A). |
| C-01 | amended | 4.23, 4.48, 4.53 | An invariance contrast is not inert, and the padding that Attack E excludes is the inert addition or relabelling of draft line 572 (R4.7, option A). |
| C-04 | amended | 4.22, 4.44, 4.52 | The witness is read against each prior contract in the repertoire before the episode, and the construction is substantive only against every one (R4.8, option A). |
| C-14 | amended | 4.01, 4.02 | Part 0 names its contrast class as semantics that take questions only as inputs (W4.1) and replaces the share of creativity by the body's claim that finding and answering a question are on one footing (R4.13, option A). |
| D-13 | harness follow-up | none | The harness's construction witness records no prior contract, local difference or removing edit, and its tool has no handler; section 8 says what a test would need under the answers recorded for R4.7 and R4.8. |
| C-02 | amended | 4.15, 4.20, 4.27, 4.34, 4.35, 4.37, 4.39, 4.42, 4.46, 4.55 | License, scope, premises and liveness are declared inputs, Result and ProducesVia are defined (R4.4, option A), Enable and Exec are defined from the text's own reading (R4.12, option A), and the problem words of Deploy are said to be ordinary words (R4.11, option B). |
| C-06 | amended | 4.31, 4.38 | The five institutional organizations are what the record of the attribution must show, and a record lacking one leaves the verdict unsettled where it depends on it (R4.9, option A). |
| C-10 | amended | 4.17, 4.18, 4.39 | Independence is read at the grain of the declared shared-origin relation (W4.6), and the text says no verdict counts receipts (R4.5, option B). |
| C-11 | amended | 4.16 | A license may be granted by the system's own practice or by a practice of the declared setting (W4.5). |
| C-12 | amended | 4.05, 4.09, 4.12, 4.14, 4.19, 4.24, 4.26, 4.30, 4.47 | Each slip is pointed at the defined notion it means (W4.7). |
| A-12 | amended | 4.04 | A setting factor a claim says matters is part of the target, a change to it an edit the contract can admit, a factor held fixed declared background, and a setting outside a target a declared index (R4.1, option A). |
| C-05 | amended | 4.21, 4.25, 4.33, 4.40, 4.43 | The boundary decides ownership and the setting records conditions (W4.8), and deployment, the repertoire and (New) are read at the declared setting (R4.6, option A). |
| C-07 | amended | 4.49 | Attack F names the forced attributions as examples, and its last disjunct reads "cannot in principle", with an unsupplied decomposition left unsettled (W4.11). |
| C-13 | amended | 4.32 | The routes are those the group's boundary declaration identifies, and the sentence states a necessary condition (W4.12). |
| D-10 | harness follow-up | none | The question record and the declared indices have no setting field and a port map has no declared class; section 8 says what the harness would need. |
| N4-01 | amended | 4.10, 4.11, 4.36, 4.41, 4.56, 4.57, 4.58 | The restatement judgment is a declared input, placed in the dependence order, and every positive account verdict of the text states it (R4.2, option A). |
| N4-02 | amended | 4.50, 4.51, 4.52, 4.53 | Derivation 5's claim is limited to a fixed contract and query (R4.10, option B), and its proof gives pair-valued domains, a declared class and interpretation, and the witness and inertness as amended (W4.4). |
| N4-03 | amended | 4.03 | The role paragraph says hold, fail or unknown without the word "settled", which keeps the completion rule's one sense (W4.2). |
| N4-04 | amended | 4.06, 4.07, 4.08, 4.28, 4.29 | The lineage paragraph reads the practice and a variant as transports of two systems, each with one provenance, and a designed variant as constructed only through a preparing episode (W4.9); a bare choice or retention gives no provenance, with the reach ruling 2 requires (R4.3, option A). |
| N4-05 | amended | 4.40 | The sketch sentence is a conditional on the composite and Derivation 11's conditions (W4.10). |
| N4-06 | amended | 4.54 | Derivation 10 states the restatement judgment for the simulation's candidate, with its ground (W4.13). |
| N4-07 | amended | 4.13 | "Role bindings" and "the operative deliberative rule" are pointed at notions already defined (W4.14). |
| carried item 1 | does not stand | none | Batch 2 defined assignment and the composites; this batch's parts use them only in agreement with the definitions (analysis, section 3). |
| carried item 3 | does not stand | none | Apart from Derivation 5, which is N4-02, the representation claims of this batch's parts are bound to a class and an interpretation by draft lines 248 and 299, and draft line 248 decides that a representation claim is not a mechanistic claim. |
| carried item 5 | does not stand | none | No claim in Parts IX to XV or Derivations 5 and 6 reads a role of Part II. |

## 6. Positions, register entries and choices of theory

| Ledger item | Verdict | By | Note |
|---|---|---|---|
| X4 (Build check and padding) | corrected | 4.22, 4.23, 4.44, 4.45, 4.48, 4.51 to 4.53 | Padding is excluded by the substantive test read through the candidates, against every prior contract; Build does not carry the exclusion (analysis, section 10). |
| X7 (question-finding as an act) | kept | 4.02 | Part 0 restates the body's claim; the act is unchanged. |
| X9 (faithful to an informal requirement) | kept | 4.12 | Draft line 518 points at the leaves draft line 542 requires. |
| X11 (defined names of standing) | corrected | 4.15, 4.27, 4.37, 4.42 | Two names defined, four declared (R4.4, option A). |
| X12 (who can license) | corrected | 4.15, 4.16 | The license is a declared input, and may come from the system's own practice or from the declared setting. |
| X13 (collective subjects) | kept | 4.05, 4.30, 4.32, 4.47 | No collective subject is posited; the collective words point at a system under a group or institutional boundary. |
| X14 (shared origin) | left open | 4.17, 4.18 | The text says no verdict counts receipts and shared origin is recorded for criticism (R4.5, option B); whether some verdict should count them stays with the owner. |
| B10 (single reasoner) | kept | none | Decision 1. |
| B1, S07 (padding) | corrected | 4.23, 4.48, 4.53 | As X4. |
| B1, S10 (production and use) | kept | none | |
| B1, S11 and S12 (harness items) | kept | none | Section 8 lists the code. |

| Register entry | Verdict | By | Note |
|---|---|---|---|
| G-02 (a contract chosen by one party and written by another) | corrected | 4.06, 4.08 | A bare choice gives no provenance; the writing's provenance stands (R4.3, option A). |
| G-03 (a question whose constraints are still open) | left open | 4.50 | The text says such a question is not represented and its finding is not claimed (R4.10, option B). |
| G-04 (undefined names of (K2) and (EK)) | corrected | 4.15, 4.27, 4.37, 4.42 | R4.4, option A. |
| G-06 ("problem" in Deploy) | left open | 4.20 | The text says the words are ordinary and no predicate (R4.11, option B). |
| G-07 (Enable and Exec) | corrected | 4.34, 4.35, 4.46 | R4.12, option A. |
| G-08 ("at least half") | corrected | 4.02 | R4.13, option A. |

| Choice of theory | Verdict | By | Note |
|---|---|---|---|
| T-01 (two primitives, everything else derived) | kept | 4.10, 4.15, 4.20, 4.27, 4.34, 4.35, 4.36 to 4.39 | Kept by declaring inputs and defining names; the ordinary-sense conjunct of Deploy narrows Derivation 6's reach (section 9, item 4). |
| T-04 (creativity as construction under criticism) | kept | 4.07, 4.08, 4.29 | Bare critical choice is not construction; section 9, item 1, reports the cost at the lineage. |
| T-05 (question-finding as a creative act) | kept | 4.02, 4.23, 4.50 | Invariance contrasts count; open-constraint questions are not claimed. |
| T-06 (knowledge creation by owned episodes) | kept | 4.21, 4.27 | Newness is read at the declared setting. |
| T-07 (no collective subject) | kept | 4.30, 4.31 | Knowledge is attributed to an institution only by (EK) under its boundary. |
| T-09 (settings as indices) | kept | 4.04, 4.21 | A setting factor said to matter sits in the target; the setting stays an index elsewhere. |
| T-12 (no measure of worth) | kept | 4.02 | Part 0's one quantity goes. |
| T-02, T-08 | kept | none | Decided: stay. |

## 7. New names and new clauses

| Name or clause | Introduced by | Defined at (draft line) | Used by |
|---|---|---|---|
| inert addition | 4.23 | 572 | 572 (the clauses), 718, 740 (Attack E), 803 (Derivation 5) |
| prior contract available to the episode (each contract-content of \(\operatorname{RepSet}_{<e}(s,h)\)) | 4.22 | 565 | 718, 803 |
| \(\operatorname{Result}(\Delta)\) | 4.27 | 608 | (EK), draft lines 599 to 606, 718, 843 |
| \(\operatorname{ProducesVia}(\Delta,c,o;\xi,\xi')\) | 4.27 | 608 | (EK), draft lines 599 to 606, 718, 843 |
| \(\operatorname{Enable}(s,T,\chi)\), defined from usability | 4.34 | 699 | (U1), (U2), 718 |
| executions \(\operatorname{Exec}\) of a protocol among \(\Theta\)'s admitted processes | 4.35 | 707 | \(\operatorname{RetReal}\) at 642 |
| the restatement judgment as a declared input of an account claim | 4.10 | 362 | 366, 451, 467, 712, 714, 718, 727, 843 |
| \(\operatorname{Lic}_s\), \(\operatorname{Scope}_s\), \(\operatorname{Prem}\), \(\operatorname{Live}_s\) as declared inputs | 4.15 | 532 | (K2), 712, 718 |
| the grain of the declared shared-origin relation | 4.17 | 540 | 712 |
| the record of an institutional attribution | 4.31 | 612 | 712, 714 |
| setting factor of the target, recorded by \(\zeta_p\) | 4.04 | 197 | Part III's contracts, 742 (Attack F) |
| the represented-choice clause (a choice or retention prepares nothing) | 4.08 | 270 | 209, 610 |
| the learner clause read with "representing neither the candidates nor the condition" | 4.07 | 266 | 260 (Selected), 610 |
| the two-system reading of a mixed lineage (practice at the lineage, variant at a member) | 4.28 | 610 | 610, Derivation 3 at 781 |

## 8. Harness follow-up

| Source | What the harness would need | Which mode agrees today | Size |
|---|---|---|---|
| D-10 | A setting field on the question record and on the declared indices, so that an undeclared setting can be represented as missing, and a declared map class on a port map. | neither | medium |
| D-13 | A construction witness that records, for each prior contract in the repertoire before the episode, the local difference and the edit that removes it, a handler for its tool, and tests for a renamed duplicate (inert), a pair whose relations are the unedited ones (inert) and an invariance contrast (not inert), as `b4d_inert_prior_amended.py` encodes them. | neither | large |
| R4.2, amendments 4.10, 4.36, 4.41 | An input for the restatement judgment on an account claim, with an account verdict unsettled where the judgment is missing and the verdict depends on it. | no code | small |
| R4.4, amendments 4.15, 4.27, 4.37, 4.42 | Fields for license, scope, essential premises and liveness on a standing claim, and a check of ProducesVia that follows an active route through the deploying carrier. | no code | medium |
| R4.6, amendments 4.21, 4.43 | A participant setting on Deploy and on the repertoire, so that newness is read at the claim's setting and the record shows outside help. | no code | medium |
| R4.3 and W4.9, amendments 4.07, 4.08, 4.28, 4.29 | Provenance indexed by boundary for a lineage, the represented-choice clause (a choice keeps the preparation's provenance), and an accidental verdict where nothing prepared the variant. | no code | medium |
| R4.9, amendments 4.31, 4.38 | A record of the five organizations of an institutional attribution, with a missing one leaving (EK) unsettled where it depends on it. | no code | small |
| R4.5 and W4.6, amendments 4.17, 4.18, 4.39 | A shared-origin relation with its declared grain on receipts, recorded for criticism and read by no verdict. | no code | small |

## 9. Sent back to the owner

1. **R4.3, option A: what the clauses give a practice kept by criticism (ruling 2).** Under the answer recorded for R4.3 a choice or retention by a participant that represents the transport prepares nothing (draft line 270), and the lineage paragraph applies this to retained variants (draft line 610). The consequence, as the clauses give it: a practice whose variants arose by unintended variation and were kept by members who criticized them with the practice as a represented target is accidental at the lineage, and an accidental transport makes nothing represent; a practice whose variants were kept by comparisons that nobody represents is selected at the lineage and, if its retention depended on tracking, can be directed at a target and represent.

   Draft line 311: "An accidental one makes nothing represent"

   Draft line 292: "\(t\) is selected or selected-induced, and its retention depended on tracking"

   So a practice kept by the more critical process gets less at the lineage than one kept by unrepresented comparisons: it can represent nothing there, while the other can. Each member who reconstructs the practice in an episode that prepares a variant still gets constructed provenance and its (G) and (EK) assessed (draft line 610); the loss is at the lineage only. `b4d_reasoner_amended.py` shows the two cases. The book counts against reading a holder's critical choice as giving nothing: it calls such a choice selection and credits critical retention with creativity.

   Deutsch p. 379: "It still has to survive a further selection process, namely the holder’s choice of whether to enact it or not."

   Deutsch p. 373: "although the joke was indeed created by variation and selection, its funniness was the result of human creativity."

   The book also supports the option: experiment chooses but does not create, deciding is mostly the creation of options, and evolution within one mind is not meme evolution.

   Deutsch p. 32: "The role of experiment and observation is to choose between existing theories, not to be the source of new ones."

   Deutsch p. 341: "At the heart of decision-making is the creation of new options and the abandonment or modification of existing ones."

   Deutsch p. 394: "But when evolution takes place largely within an individual mind, it is not meme evolution."

   The stock-take's F2-12 and F2-15 (`semantics/audit/09_revision_stocktake/08_cluster_F_social_origin_fallibility_creativity.md`) bear on amendment 4.07: whether blind or sighted variation drives discovery is unresolved, and a proposer paired with a separately written checker [Marr:A] retains among candidates by a condition that its authors represent, which under amendment 4.07 is not selection. Option B would give the critic constructed provenance and remove the loss; option C would leave such practices unclassed.

2. **R4.7, option A, as drafted: inertness reads solution sets.** The analysis described option A as making duplicates and no-op pairs inert. A pair that changes an active component's relation only where the subnetwork background already excludes changes no solution set that (F1), (F2) or (A) reads, so every candidate translates it as the identity; a test on component relations would call it substantive. Amendment 4.23 therefore states inertness through the solutions the conditions read, of each set of active components with the subnetwork background and of the whole, compared with one pair already in the contract or the unedited pair, and `b4d_inert_prior_amended.py` shows the background case. Under this answer every other added pair is substantive, including one that adds a contrast nobody would call a new question so long as it changes some solution set: the padding Attack E excludes is narrow, the duplicate and the no-op, and a trivial but genuine contrast is not excluded by the substantive test. The argument for "any other added pair is not inert" uses a candidate that copies the target and admits only the images of the smaller contract's edits (section 4); if the owner holds that such a candidate should not count, the second half of the definition fails and option B or a narrower class of candidates would be needed.

3. **R4.8, option A: two consequences.** A constructed contract is substantive only against every prior contract in the repertoire before the episode. (a) If the repertoire holds a contract that already contains the constructed one plus an inert duplicate, the construction is not substantive, as `b4d_inert_prior_amended.py` shows; this is intended, since the system could already deploy the question. (b) If the repertoire holds no contract-content at all, the test is met vacuously, and only the last sentence of draft line 572, that a contract is assessed against the prior organization actually available, guards it; the amendments do not add a rule for this case.

4. **R4.11, option B: Derivation 6's reach.** Deploy keeps the conjunct "integrated into problem-directed activity", and amendment 4.20 says the phrase is read in its ordinary sense and is no predicate. Derivation 6 then holds for Deploy only with that conjunct read as an ordinary description of the system's activity that the semantics does not define; option A, tying the phrase to a question's obligations, would have closed the gap with a definition the owner did not write. The book defines a problem, and its definition was not offered as an option:

   Deutsch p. 191: "Problems are conflicts between ideas."

5. **R4.2, option A: positive verdicts that state the judgment.** Under the answer recorded for R4.2 every positive account verdict states the restatement judgment. Amendments 4.11, 4.54, 4.56, 4.57 and 4.58 add it at draft lines 467, 843, 366, 451 and 727. At draft lines 366 and 727 the verdict is on a table that encodes every response: the text states the verdict given the judgment and does not decide whether a table's entries restate the answer, which stays a criticizable judgment. Amendments 4.56 to 4.58 were placed after amendment 4.55 and are numbered out of line order.

6. **R4.5, option B, and the research.** The text says no verdict counts receipts and shared origin is recorded for criticism (amendment 4.18). The stock-take counts against leaving counting out: combining sources helps only when they are independent, and copying adds nothing (F1-7 [Marr:C]); people take others' accessible knowledge for their own (F2-6 [Marr:A]). Under the answer recorded, these bear only on criticism of a claim of independence; option A would have made shared origin count once wherever a claim counts receipts. X14 stays open.

7. **R4.9, option A, and correction.** The five organizations are what the record of an institutional attribution must show, not conjuncts of (EK). The book judges institutions by how well they correct mistakes, which the answer recorded treats as a matter of record, not of grading:

   Deutsch p. 211: "the institutions of science are structured so as to avoid entrenching theories, but instead to expose them to criticism and testing"

   The stock-take's D4-28 says the baseline has no grading of error-correcting capacity; T-08 is decided to stay, so no grading is added.

8. **R4.4, option A: the license.** The four standing relations are declared inputs and a license may come from the system's own practice or the declared setting (amendment 4.16). Whether a license is social in constitution is contested in the material (F2-2); the answer recorded leaves either source open and decides nothing between them.

9. **R4.6, option A: newness at a setting.** Deployment, the repertoire and (New) are read at the claim's declared setting. The stock-take supports reading a solitary rebuild as the system's own: a single reasoner can correct itself (F1-5 [Marr:A]), though an assigned or imagined critic is weaker than an independent one (F1-4 [Marr:A]); neither finding decides the option.

10. **R4.13, option A.** Part 0's share of creativity is replaced by the claim that finding a question is a creative act on the same footing as answering one. The stock-take's E2-3 reports that problem finding predicts creativity reliably but weakly in a meta-analysis [Marr:C]; no study measures a share, which agrees with removing the quantity.

11. **R4.1, R4.10 and R4.12.** The reading found nothing for or against these answers beyond what the analysis gives. Ruling 1's report: none of the recommended options of this batch proved impossible to draft soundly; R4.7's needed the exact form of item 2, R4.11's needs the narrowing of item 4, and R4.3's has the cost of item 1.

12. **Paragraphs of earlier batches that this batch extends.** Amendments 4.03 (on 1.09, draft line 150), 4.10 (on 2.20, draft line 362), 4.28 and 4.29 (on 3.11, draft line 610), 4.36 to 4.39 (on 3.15, draft line 712), 4.41 to 4.46 (on 1.21, draft line 718) and 4.54 and 4.55 (on 3.21, draft line 843) change paragraphs that earlier batches wrote, each only by the words its decision needs; the owner reviewing those batches should read the paragraphs in their batch 4 form.

## 10. What was not checked

- No machine proof of the inertness definition was made. The argument in section 4 is by hand; the composition condition at an added pair is argued only for a pair that composes as the pair it repeats. The search covers two small universes: binary ports, the identity port map, anchors that expose all their ports, candidates with at most three components, and, in the second universe, one background component and two families of admitted edits. A counterexample with partly exposed anchors, other port maps, assembly background or larger domains is not excluded.
- The pair-valued encoding of Derivation 5 was checked for three contracts of one target, with recodings searched among the 48 bijections of ports and values of that target; the claim that no recoding carries a contract onto one that adds a pair of a new kind is argued, not searched, in general.
- The case of an empty repertoire under R4.8 (section 9, item 3) is not settled by any amendment and was not tested.
- `b4d_reasoner_amended.py` encodes hand-built records, not a search over histories: it reads the provenance clauses in order with the represented-choice sentence and the lineage cases, but does not model populations, retention conditions, tracking or (R)'s other conditions.
- Draft line 45 says the semantics takes a probability of truth or a measure of worth as a declared input where a claim needs one; such inputs are not in the list draft line 712 calls complete. No claim of the text takes one, so no amendment was made; the final check should read the two lines together.
- Draft line 825 (Derivation 8) lists the declared inputs it transports with "among them"; the inputs this batch declares are carried by that phrase and are not named there.
- Batch 3's episode scripts were not re-run; this batch changes only the judgment and the step to (EK) in Derivation 10, not its transports or contracts.
- Parts that batches 1 to 3 repaired were not re-checked except where an amended paragraph of this batch reads them (draft lines 150, 248, 334 to 350, 362, 610, 712, 714, 718 and 843).
- The kernel, the harness and the test suite were not run, batch 1's long script `b1r2_roles_pure_edits.py` was not run, and no web or literature service was used. The analysis scripts of this batch (`b4_padding_inert.py`, `b4_reasoner_cases.py`) were run and their claims hold; their counterparts for the amended words are the two `b4d_` scripts.
