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

This file holds the amendments of batch 4 of the repair of the later text, the batch on the reasoner: the setting and the target, provenance of a chosen or retained item, the restatement judgment, the names of standing and of created knowledge, shared origin, deployment and newness at a setting, the substantive test of a constructed question, knowledge attributed to an institution, Derivation 5, enabling and execution, and Part 0's claim about question-finding. Each amendment carries out an answer recorded in section 8 of the ledger for questions R4.1 to R4.13 (each left to the recommendation, so none is the owner's own choice), drafted as the recorded option states it and, for R4.3, with its reach stated as ruling 2 of batch 4 directs, or one of the determined repairs W4.1 to W4.14 of the analysis. Section 4 re-checks the derivations and attacks the amended paragraphs touch, with the scripts written for the amended words, and sections 5 to 10 account for every finding, position, new name, harness item and open point; section 9 reports what the reading that ruling 1 asks for shows for and against each answer taken. The candidate draft that the quotations marked "Draft line" refer to is built with `python3 scripts/build_revision_draft.py --later semantics/claude_fable_semantics_later_text.md --amendments semantics/spec/05_revision/batch_1/03_amendments.md semantics/spec/05_revision/batch_2/03_amendments.md semantics/spec/05_revision/batch_3/03_amendments.md semantics/spec/05_revision/batch_4/03_amendments.md --out .superpowers/audit/2026-12-10-revision/revision/batch_4/candidate --date 2026-12-11`; a draft line is two less than its later-text line up to later line 150, equal to it from later line 151 to 764, and one more from later line 765 on, and since every amendment of this batch replaces a paragraph, the candidate draft's line numbers are those of the draft before this batch. One repair round followed the sceptic's verdicts (`04_verdicts.md`) under rulings 1 to 11 of batch 4 (ledger, section 8): section 11 records it, amendment 4.38 is withdrawn, and amendments 4.59 to 4.65 are new.

## 2. Summary

| Amendment | Kind | Later lines | Findings | Decision | What changes |
|---|---|---|---|---|---|
| 4.01 | replace | 37 | C-14 | wording | Part 0 names the class it differs from as any class that takes questions only as inputs. |
| 4.02 | replace | amendment 4.01 | C-14 | R4.13 | Part 0 says finding a question is a creative act on the same footing as answering one, in place of a share of creativity. |
| 4.03 | replace | amendment 1.09 (draft line 150) | N4-03 | wording | A role holds where every way of fixing the unknown parts makes it hold, fails where every such way makes it fail, and is unknown otherwise, so "settled" keeps one sense. |
| 4.04 | replace | 197 | A-12 | R4.1 | A setting factor that a claim says matters is a component or port of the target, a change to it is an edit the contract can admit, a factor held fixed is marked by declaring its component, or the component assigning its port, background, or by a contract that admits no change to an unassigned port, and a setting outside a target is a declared index. |
| 4.05 | replace | 203 | C-12 | wording | The collective knower that the text denies is a group to which knowledge is attributed as a system under a group boundary. |
| 4.06 | replace | 209 | N4-04 | R4.3 | A participant who only chooses among contracts others wrote gives the chosen contract no provenance of its own; it keeps its writing's provenance. |
| 4.07 | replace | 266 | N4-04 | R4.3 | A learner that retains by a condition is a selection process when it represents neither the candidates nor the condition. |
| 4.08 | replace | 270 | N4-04 | R4.3 | A choice or retention by a participant that represents the transport, among candidates it did not prepare, prepares nothing and gives no provenance; what nothing prepared is accidental and makes nothing represent. |
| 4.09 | replace | 278 | C-12 | wording | A reason with a social history is not presumed to lie on an active route to the answer or to be used in producing it. |
| 4.10 | replace | amendment 2.20 (draft line 362) | N4-01 | R4.2 | The restatement judgment is a declared input of an account claim; unstated, the account is unsettled where its verdict depends on it, and a positive verdict states it. |
| 4.11 | replace | 467 | N4-01 | R4.2 | The odd-order example states the judgment that no component of the Leibniz expansion merely restates the answer, with its ground. |
| 4.12 | replace | 518 | C-12 | wording | A method's consistency with a possibly informal requirement is a further claim that needs its own leaves. |
| 4.13 | replace | 522 | N4-07 | wording | The map sends the parts of the objection that carry its target, alleged defect, grounds and connection to distinct parts of the response suborganization, the dependence runs from the part that receives the connection, and the operative deliberative rule is the response's rule component. |
| 4.14 | replace | 526 | C-12 | wording | An outside reason remains an external contribution however it is used; the response uses it once it is retained and applied. |
| 4.15 | replace | 532 | C-02 | R4.4 | License, scope, essential premises and liveness are declared inputs of a standing claim. |
| 4.16 | replace | amendment 4.15 | C-11 | wording | A license may be granted by the system's own practice or by a practice of the declared setting. |
| 4.17 | replace | 540 | C-10 | wording | Independent production requires causal histories distinct at the grain of the declared shared-origin relation. |
| 4.18 | replace | amendment 4.17 | C-10 | R4.5 | No verdict counts receipts; shared origin is recorded for criticism, and a verdict reads it only where the text requires independence of origin (receipts, received leaves, records of a carrier's history). |
| 4.19 | replace | 544 | C-12 | wording | A social commitment is an event the history records, and an evidential organization belongs to the declared setting or to the system under an institutional boundary. |
| 4.20 | replace | 549 | C-02 | R4.11 | Problem-directed activity and recognized difficulty are read in their ordinary sense; the judgment that a representation is integrated into problem-directed activity is a declared input of a deployment claim, stated with its ground. |
| 4.21 | replace | 551 | C-05 | R4.6 | Deployment, the repertoire and (New) are read at the claim's declared participant setting, and the record shows any outside help. |
| 4.22 | replace | 565 | C-04 | R4.8 | A constructed contract is tested against each prior contract in the repertoire before the episode, and is substantive only when the difference is substantive against every one. |
| 4.23 | replace | 572 | A-04, C-01 | R4.7 | Removing a difference meets a clause only when it changes which candidates satisfy (F1), (F2) and (A); inert additions are defined; a pair with a matched pair in the contract at its boundary, the same solutions and the same readings is inert; an unchanged answer alone does not make a pair inert. |
| 4.24 | replace | 578 | C-12 | wording | "Does work" is read as substantive in the sense stated above. |
| 4.25 | replace | 580 | C-05 | wording | The boundary decides ownership; the setting records the conditions of a claim and makes none of them the system's own. |
| 4.26 | replace | 582 | C-12 | wording | "Owning the understanding" is read as deploying the content. |
| 4.27 | replace | 608 | C-02 | R4.4 | Result is the set of contents represented by carriers the change's history produced; ProducesVia is production through an active route that runs through the deploying carrier's representation of the content. |
| 4.28 | replace | amendment 3.11 (draft line 610) | N4-04 | wording | In a mixed lineage the practice and a variant are transports of two systems, each with one provenance; a designed variant is constructed only through a preparing episode; a designer outside the comparisons is not in the selection history. |
| 4.29 | replace | amendment 4.28 | N4-04 | R4.3 | Retention by represented criticism gives the practice no provenance of its own: at the lineage it has what Part IV's clauses give from the retained variant's preparation, case by case, and it is accidental, representing nothing there, where nothing of Part IV's kinds prepared the variant or an episode prepared it without a represented target. |
| 4.30 | replace | 612 | C-12 | wording | The collective subject the text denies is a system under an institutional boundary to which (EK) is attributed. |
| 4.31 | replace | amendment 4.30 | C-06 | R4.9 | Knowledge is attributed to an institution only by (EK) with the institution as the system; the five organizations are stated with the boundary declaration and are no further conditions; an unstated one leaves the attribution unsettled exactly where a conjunct of (EK) depends on it, and a stated absence defeats it only where a conjunct fails. |
| 4.32 | replace | 652 | C-13 | wording | The routes a group capability needs are those its boundary declaration identifies, the sentence states a necessary condition, and group capability is attributed only as owned capability. |
| 4.33 | replace | 666 | C-05 | wording | A recognizer outside the declared boundary is not the system's own. |
| 4.34 | replace | 699 | C-02 | R4.12 | Enable holds when the condition is one under which the task is usable by the system, usability under the condition read as (CT1) reads it. |
| 4.35 | replace | 707 | C-02 | R4.12 | The physical module's admitted processes include the executions of a protocol. |
| 4.36 | replace | amendment 3.15 (draft line 712) | N4-01 | R4.2 | The declared inputs list the restatement judgment. |
| 4.37 | replace | amendment 4.36 | C-02 | R4.4 | The declared inputs list license, scope, essential premises and liveness. |
| 4.39 | replace | amendment 4.37 | C-02, C-10 | wording | The declared inputs list the shared-origin relation with its grain and the inputs other Parts call declared, stated or independently specified, and an input another Part names as declared is read by the completion rule as the listed ones are. |
| 4.40 | replace | 716 | N4-05, C-05 | wording | The setting records conditions and the boundary decides ownership; the sketch sentence concludes fidelity only under Derivation 11's conditions, and none where they fail. |
| 4.41 | replace | amendment 1.21 (draft line 718) | N4-01 | R4.2 | (E) depends also on the declared restatement judgment. |
| 4.42 | replace | amendment 4.41 | C-02 | R4.4 | (K2) depends on its declared inputs; (EK) on Result and ProducesVia, which depend on histories, (R), active routes and Deploy. |
| 4.43 | replace | amendment 4.42 | C-05 | R4.6 | Deploy depends on the declared participant setting. |
| 4.44 | replace | amendment 4.43 | C-04 | R4.8 | The local difference witness is against each prior contract in the repertoire before the episode, and so on Deploy. |
| 4.45 | replace | amendment 4.44 | A-04 | R4.7 | Substantive question construction depends on (F1), (F2) and (A) for the candidates it compares. |
| 4.46 | replace | amendment 4.45 | C-02 | R4.12 | (RC) and (U1) to (U3) depend on usability and Enable. |
| 4.47 | replace | 720 | C-12 | wording | "Any candidate" is an individual or a group under a group boundary. |
| 4.48 | replace | 740 | A-04, C-01 | R4.7 | Attack E's padding case is an inert addition or relabelling in Part X's sense. |
| 4.49 | replace | 742 | C-07 | wording | Attack F names the attributions the text forces as examples, the final presenter's in the words of Part X, and its last disjunct is a decomposition or class that cannot in principle be stated independently of the verdict. |
| 4.50 | replace | 800 | N4-02 | R4.10 | Derivation 5's claim concerns questions with a fixed contract and query; finding a question with open constraints is not claimed. |
| 4.51 | replace | 802 | N4-02 | wording | Derivation 5's contract-content has a port whose values are pairs read with the target, and its representation declares class and interpretation; a bare membership encoding fails. |
| 4.52 | replace | amendment 4.51 | C-04 | R4.8 | Derivation 5's witness is against each prior contract available to the episode. |
| 4.53 | replace | amendment 4.52 | A-04, C-01 | R4.7 | Derivation 5 reads the excluded additions as inert in Part X's sense, with examples that meet Part X's condition. |
| 4.54 | replace | amendment 3.21 (draft line 843) | N4-06 | wording | Derivation 10 states the restatement judgment for the simulation's candidate, with its ground, the initial-state components included. |
| 4.55 | replace | amendment 4.54 | C-02 | R4.4 | Derivation 10's step to (EK) states the hypotheses Result and ProducesVia need, the route running through the carrier's representation of the content, and names the carrier \(q\). |
| 4.56 | replace | 366 | N4-01 | R4.2 | The verdict that a table encoding every response is an account states the restatement judgment. |
| 4.57 | replace | 451 | N4-01 | R4.2 | The verdict on the two balances states the restatement judgment. |
| 4.58 | replace | 727 | N4-01 | R4.2 | Attack A's table encoding every response is an account with the restatement judgment stated. |
| 4.59 | replace | 584 | C-02 | R4.11 | The judgment that an episode contains a recognized difficulty is a declared input of a claim that reads a complete critical episode, stated with its ground. |
| 4.60 | replace | 595 | C-02 | wording | The third attribution, a repair produced through use of an account, points at ProducesVia. |
| 4.61 | replace | 280 | C-10 | wording | Agreement among artifacts of one process is pointed at the shared-origin relation of receipts. |
| 4.62 | replace | amendment 4.46 | C-02 | R4.11 | Deploy depends on the declared use task and the judgment of integration; a complete critical episode on the judgment of a recognized difficulty. |
| 4.63 | replace | amendment 4.62 | C-10 | R4.5 | The usability of a receipt and the recovery of a carrier's history from records depend on the declared shared-origin relation. |
| 4.64 | replace | amendment 4.39 | C-02 | R4.11 | The declared inputs list the two judgments of a deployment claim and of a claim that reads a complete critical episode. |
| 4.65 | replace | amendment 4.55 | C-02 | R4.11 | Derivation 10's step to (EK) states the two judgments as hypotheses. |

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
- reason: A setting factor that a claim says matters is a component or port of the target, so that a change to it is an edit the contract can admit; a factor held fixed is marked with what Parts II and III give, its component or the component assigning its port declared background, or, for a port no component assigns, a contract whose stated scope admits no pair that changes it; where a claim depends on a setting outside a question's target, the setting stays a declared index.

OLD
~~~text
The optional setting index \(\zeta_p\) records an organization of participants, roles, languages, artifacts, norms, access conditions, and institutional procedures when these bear on the question. It is an organization in the sense of Part II, not an unanalysed bin called "social context." Each included factor has ports and admitted changes. A purely formal or asocial question may leave it null. A claim that a social factor matters must admit a change to it or mark the factor as fixed background.
~~~

NEW
~~~text
The optional setting index \(\zeta_p\) records an organization of participants, roles, languages, artifacts, norms, access conditions, and institutional procedures when these bear on the question. It is an organization in the sense of Part II, not an unanalysed bin called "social context." Each included factor has ports and admitted changes. A purely formal or asocial question may leave it null. A factor of the setting that a claim says matters to the question is a component or port of the target \(D\), and \(\zeta_p\) records which components and ports of \(D\) are setting factors: a change to the factor is an edit of \(D\), admitted in \(C\) when the claim admits it. A factor held fixed as background is marked as Parts II and III allow: a factor that is a component, or the component that assigns a factor that is a port (Part II), is declared background of \(D\), and a port that no component assigns is held fixed by the contract, whose stated scope admits no pair that changes it (Part III). A claim that a social factor matters must admit a change to it or mark the factor as fixed background. Where a claim depends on a setting that is not part of a question's target, as a deployment or a capability does (Parts X, XII), the setting is a declared index (Part XIV).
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
- reason: The map is said to send the parts of the represented objection that carry its target, alleged defect, grounds and connection (later line 512) to distinct parts of the response suborganization, the dependence running from the part that receives the connection, and the operative deliberative rule is the rule component of the response suborganization (Part II), so reason use rests on no undefined name.

OLD
~~~text
A response **uses** a reason when a structural map from the represented objection into the response suborganization preserves role bindings, sends content-preserving recodings that are available to the responder to the same transition, sends content changes to the changes specified by the operative deliberative rule, and lands on an active route. The dependence must run through the represented connection: holding the grounds fixed and editing how they are represented as bearing on the target must change the response as the operative rule specifies. A response that varies with the grounds alone, or stays as it was when the represented connection is reversed, has not used the reason, whatever reasons are reported for it. Using an invalid objection does not make it valid.
~~~

NEW
~~~text
A response **uses** a reason when a structural map from the represented objection into the response suborganization sends the parts of the represented objection that carry its target, alleged defect, grounds and connection (Bearing, above) to distinct parts of the response suborganization, sends content-preserving recodings that are available to the responder to the same transition, sends content changes to the changes specified by the operative deliberative rule, the rule component by which the response suborganization operates (a changed rule is a changed component, Part II), and lands on an active route. The dependence must run through the represented connection, from the part of the response suborganization that receives it: holding the grounds fixed and editing how they are represented as bearing on the target must change the response as the operative rule specifies. A response that varies with the grounds alone, or stays as it was when the represented connection is reversed, has not used the reason, whatever reasons are reported for it. Using an invalid objection does not make it valid.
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
- reason: The text says that no verdict counts receipts and that shared origin is recorded for criticism of a claim of independence, and names the places where a verdict reads independence of origin (later lines 536 and 538, and later line 311), so that the declared relation has a verdict that reads it.

OLD
~~~text
Receipts carry a **shared-origin relation**. Two leaves derived from one event, one dataset, one instrument calibration, one generated specification, or one institutional report are dependent for the claims they share. A quotation, summary, translation, and copied database record derived from the same event do not supply independent confirmation. Independent production requires causal histories that are distinct at the grain of the declared shared-origin relation (Part XIV), not merely distinct carriers or agents.
~~~

NEW
~~~text
Receipts carry a **shared-origin relation**. Two leaves derived from one event, one dataset, one instrument calibration, one generated specification, or one institutional report are dependent for the claims they share. A quotation, summary, translation, and copied database record derived from the same event do not supply independent confirmation. Independent production requires causal histories that are distinct at the grain of the declared shared-origin relation (Part XIV), not merely distinct carriers or agents. No verdict of the semantics counts receipts, and shared origin is recorded for criticism of a claim that its receipts are independent. A verdict reads the relation only where the text requires independence of origin: a record reconstructed from a claim, or a support generated from it, is not a receipt for it (above); a received leaf is usable only with a reliability leaf held independently of the received claim (above); and a later record derived from a carrier is not a second, independent witness to its history (Part IV).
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
- reason: Problem-directed activity and a recognized difficulty are read in their ordinary sense and the semantics defines no notion of a problem; the judgment that a representation is integrated into problem-directed activity is a declared input of a deployment claim, stated with its ground, so that Deploy is defined from the primitives, indices and declared inputs.

OLD
~~~text
**Deployment.** \(\operatorname{Deploy}_{\beta,\ell}(s,c,\xi;U)\) holds when \(s\) at \(\xi\) holds a representation of \(c\), by (R) a faithful transport with provenance directed at a target, integrated into problem-directed activity and supporting the declared use task \(U\) as a retained capability (Part XII). The repertoire \(\operatorname{RepSet}_{\beta,\ell}(s,\xi)\) is the set of contents deployable in some nontrivial use respect. A system may understand a false theory. A narrow retained use is what it is: it establishes neither the wider understanding it falls short of nor a permanent inability to reach it.
~~~

NEW
~~~text
**Deployment.** \(\operatorname{Deploy}_{\beta,\ell}(s,c,\xi;U)\) holds when \(s\) at \(\xi\) holds a representation of \(c\), by (R) a faithful transport with provenance directed at a target, integrated into problem-directed activity and supporting the declared use task \(U\) as a retained capability (Part XII). The repertoire \(\operatorname{RepSet}_{\beta,\ell}(s,\xi)\) is the set of contents deployable in some nontrivial use respect. A system may understand a false theory. A narrow retained use is what it is: it establishes neither the wider understanding it falls short of nor a permanent inability to reach it. Problem-directed activity here, and a recognized difficulty in an episode (below), are read in their ordinary sense, and the semantics defines no notion of a problem. That a representation is integrated into problem-directed activity is a criticizable judgment, stated with its ground, and a declared input of a deployment claim (Part XIV), as the use task \(U\) is: where it has not been stated, the claim is unsettled wherever its verdict depends on it, and a positive verdict on deployment states it.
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
- reason: Each clause is read through the candidates: removing a difference meets a clause only when it changes which candidates satisfy (F1), (F2) and (A); a pair whose matched pair is in the contract at the same boundary, with the target's solutions and the query's readings there those at the matched pair, is inert, and an unchanged answer alone does not make a pair inert, the candidates deciding each case.

OLD
~~~text
An inert addition or relabelling fails every clause because removing it leaves the inquiry unchanged. The test applies to the added difference, not to whether the whole padded contract remains non-vacuous or sensitive because of content already present. A contract constructed from an available problem is assessed against the prior organization actually available, not against an arbitrarily weaker empty contract invented to make the addition look substantive.
~~~

NEW
~~~text
Removing a difference meets a clause only when it changes which candidates satisfy (F1), (F2) and (A) for the question, a candidate on the larger contract being compared with its restriction to the smaller. An addition is **inert** when removing it changes no such candidate. An added pair is inert when it has a matched pair in the contract at the same boundary, a pair already there or the unedited pair of that boundary where that pair is itself in the contract, such that the target's solutions under the added pair, of each set of its active components with the subnetwork background and of the whole, are its solutions under the matched pair, as a renamed duplicate's are, and the query reads each of those solutions at the added pair as it reads it at the matched pair, a reading that reads the pair included (Part V), so that the answer, read as (A) reads it, is the answer at the matched pair: every such candidate can translate the added pair as it translates the matched pair. An unchanged answer alone does not make a pair inert: an added pair under which the target's solutions change and the queried answer does not, an invariance contrast, is substantive wherever a candidate that satisfies those conditions on the smaller contract has no translation of it that satisfies them, and the candidates decide each case. An inert addition or relabelling fails every clause because removing it leaves the inquiry unchanged. The test applies to the added difference, not to whether the whole padded contract remains non-vacuous or sensitive because of content already present. A contract constructed from an available problem is assessed against the prior organization actually available, not against an arbitrarily weaker empty contract invented to make the addition look substantive.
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
- reason: Result is defined as the contents represented by carriers that the change's history produced, and production via an account as production whose active route runs through the representation of the content by the carrier by which the system deploys it.

OLD
~~~text
where \((E_c,p_c,t_c,\Gamma_c)\) is the candidate whose organization and commitments make up the content \(c\). The scope of \(\operatorname{Account}(E_c,p_c,t_c,\Gamma_c)\) is the contract fixed at \(e_c\). A later narrowing of that contract to rescue adequacy is a new claim at a new index, and does not retroactively satisfy (EK).
~~~

NEW
~~~text
where \((E_c,p_c,t_c,\Gamma_c)\) is the candidate whose organization and commitments make up the content \(c\); \(\operatorname{Result}(\Delta)\) is the set of contents represented by carriers that the history of \(\Delta\) produced; and \(\operatorname{ProducesVia}(\Delta,c,o;\xi,\xi')\) holds when \(\operatorname{ProducedBy}(\Delta,\xi,\xi';O)\) holds through an active route from \(\Delta\) to the repair of \(o\) that runs through the representation of \(c\) by the carrier by which \(s\) deploys \(c\) (Part X): at that carrier the route depends on a distinction that the transport by which the carrier represents \(c\) translates, so that holding that representation fixed while the rest of the carrier changes leaves the repair as it was. The scope of \(\operatorname{Account}(E_c,p_c,t_c,\Gamma_c)\) is the contract fixed at \(e_c\). A later narrowing of that contract to rescue adequacy is a new claim at a new index, and does not retroactively satisfy (EK).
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
- reason: Retention by represented criticism gives the practice no provenance of its own: the practice has at the lineage the provenance Part IV's clauses, read in order under the lineage's boundary, give it from the process that prepared the retained variant (constructed, selected-induced, constructed-induced or accidental, case by case), and a practice whose retained variants nothing of Part IV's kinds prepared is accidental at the lineage and represents nothing there.

OLD
~~~text
**Lineages.** A practice retained in a lineage by selection among variants of its carriers, which no member holds as a represented target, has selected provenance at the lineage and no owner. The history of that selection is the record of comparisons among the variants, not of changes applied to one transport. When such a history is used with the selection definitions of Part IV, the record identifies the edit–boundary pairs under which each variant was retained; a narrative about comparisons without those pairs leaves the selection claim incomplete. For Derivation 3, the history \(H\) of the retained practice is the set of pairs under which the retained variant was retained, as the record identifies them. A member who holds the practice by relay holds a dependence with a rule's signature, not an account of why it works, and (EK) holds for no one. Where a member reconstructs the practice and its account, (G) and (EK) are assessed for that member. Where members design some variants, or retain variants by criticism that holds the practice as a represented target, provenance is recorded layer by layer (Part IV): read under the lineage's boundary the practice is a transport of the lineage, and read under a member's boundary a variant is a transport of that member (Part XII), and each has exactly one provenance; a variant designed in an episode whose construction witness prepares it, with the practice available in that episode as a represented target, has constructed provenance, owned by its designer, and a variant said to be designed without such an episode is not thereby constructed; a designer whose design comes before the comparisons and who takes no part in them is not a member of the lineage's selection history; where the variants are retained by comparisons that no member represents, the retained practice has, at the lineage, selected provenance; retention by represented criticism is not selection at the lineage, since a member of its history represents the practice; where an episode's construction witness prepares the retained variant and the practice is available in that episode as a represented target, the variant has constructed provenance, and (G) and (EK) are assessed for the member concerned; and where there is no such episode, no provenance is assigned beyond what the clauses of Part IV give.
~~~

NEW
~~~text
**Lineages.** A practice retained in a lineage by selection among variants of its carriers, which no member holds as a represented target, has selected provenance at the lineage and no owner. The history of that selection is the record of comparisons among the variants, not of changes applied to one transport. When such a history is used with the selection definitions of Part IV, the record identifies the edit–boundary pairs under which each variant was retained; a narrative about comparisons without those pairs leaves the selection claim incomplete. For Derivation 3, the history \(H\) of the retained practice is the set of pairs under which the retained variant was retained, as the record identifies them. A member who holds the practice by relay holds a dependence with a rule's signature, not an account of why it works, and (EK) holds for no one. Where a member reconstructs the practice and its account, (G) and (EK) are assessed for that member. Where members design some variants, or retain variants by criticism that holds the practice as a represented target, provenance is recorded layer by layer (Part IV): read under the lineage's boundary the practice is a transport of the lineage, and read under a member's boundary a variant is a transport of that member (Part XII), and each has exactly one provenance; a variant designed in an episode whose construction witness prepares it, with the practice available in that episode as a represented target, has constructed provenance, owned by its designer, and a variant said to be designed without such an episode is not thereby constructed; a designer whose design comes before the comparisons and who takes no part in them is not a member of the lineage's selection history; where the variants are retained by comparisons that no member represents, the retained practice has, at the lineage, selected provenance; retention by represented criticism is not selection at the lineage, since a member of its history represents the practice; where an episode's construction witness prepares the retained variant and the practice is available in that episode as a represented target, the variant has constructed provenance, and (G) and (EK) are assessed for the member concerned. Retention by represented criticism prepares nothing and gives the practice no provenance of its own (Part IV): the practice has, at the lineage, the provenance that the clauses of Part IV, read in order under the lineage's boundary, give it from the process that prepared the retained variant, a member's process being a process of the lineage, since the member lies inside its boundary. Where that process is an episode of the kind just named, the practice is constructed at the lineage; where it is a member's selected or constructed builder, the practice is selected-induced or constructed-induced there; where it is an episode in which neither the practice nor its target is available as a represented target, no clause before the accidental one applies, and the practice is accidental at the lineage, as is a practice whose retained variants no process of Part IV's kinds prepared, as when they arose by unintended variation; an accidental practice makes nothing represent there.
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
- reason: Knowledge is attributed to an institution only by (EK) with the institution as the system under its boundary; the five named organizations are stated with the boundary declaration and are no conditions beyond what (EK)'s conjuncts read, so an unstated one leaves the attribution unsettled exactly where a conjunct depends on it, and a stated absence defeats it only where a conjunct fails without it.

OLD
~~~text
**Institutional production.** A claim can be produced, authorized, criticized, and retained by different participants. Institutional standing records that history. It does not identify an individual who understands the claim, and it does not by itself create a collective subject that knows it, a system under an institutional boundary to which (EK) is attributed. Where knowledge is attributed to an institution, the attribution specifies access to evidence, competent interpretation, responsibility for the claim, retrieval, and mechanisms of correction. Public acceptance without those organizations is social endorsement, not an instance of (EK).
~~~

NEW
~~~text
**Institutional production.** A claim can be produced, authorized, criticized, and retained by different participants. Institutional standing records that history. It does not identify an individual who understands the claim, and it does not by itself create a collective subject that knows it, a system under an institutional boundary to which (EK) is attributed. Knowledge is attributed to an institution only by an instance of (EK) with the institution as \(s\) under its declared boundary (Part XII). The attribution states, with that boundary declaration, the organizations by which the institution gives access to evidence, interprets it competently, takes responsibility for the claim, retrieves it and corrects it; they are not conditions of the attribution beyond what the conjuncts of (EK) read, as deployment, where the institution's retained capability rests on a member's account, reads the retrieval routes that carry it (Part XII). An organization that the attribution does not state is an unsupplied part of the institution's organization, and the attribution is unsettled exactly where a conjunct of (EK) depends on it (Part XIV). Where all five are stated, the verdict is that of (EK); where one is stated to be absent, the verdict is also that of (EK), and the absence defeats the attribution only where a conjunct of (EK) fails without it. Public acceptance is social endorsement, not by itself an instance of (EK).
~~~

### Amendment 4.32

- kind: replace
- later lines: 652
- findings: C-13
- decision: wording
- derivations: Attack F
- reason: The routes the exception requires are those of the group's boundary declaration that carry the member's account where the capability needs it, the sentence is said to state a necessary condition only, and the capability is attributed to the group only as owned capability (later line 654).

OLD
~~~text
The boundary may include an individual, a dyad, a crew, a laboratory, or another organized system. Its declaration identifies participants, artifacts, records, communication routes, and resource access. An individual's capability is not inferred from the capability of a group to which the individual belongs. A group's retained capability is not inferred from one member's private account unless the required distribution and retrieval routes are present.
~~~

NEW
~~~text
The boundary may include an individual, a dyad, a crew, a laboratory, or another organized system. Its declaration identifies participants, artifacts, records, communication routes, and resource access. An individual's capability is not inferred from the capability of a group to which the individual belongs. A group's retained capability is not inferred from one member's private account unless distribution and retrieval routes, among the communication routes, records and resource access that the group's boundary declaration identifies, carry that account to the members and processes whose executions the capability needs; their presence is a necessary condition only, and the capability is attributed to the group only as owned capability under its boundary (Owned capability, below).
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
In (U1) and (U2), \(\operatorname{Enable}(s,T,\chi)\) holds when \(\chi\) is an enabling condition under which task \(T\) is usable by the system \(s\), whose state is \(\xi_0\), usability under \(\chi\) being read with the retained realization taken at \(\chi\), as (CT1) takes it (usability, Part XII), so \(\chi\) ranges over enabling conditions under which the enabled task is usable by the system: resources within its reach under its declared contract, and completions recognizable without presupposing the capability. With \(\chi\) unrestricted, the universal classes would reduce to what the laws allow. Recursion does not entail universality; a historical extension does not certify it; a finite performance record does not establish it.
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

### Amendment 4.39

- kind: replace
- later lines: amendment 4.37
- findings: C-02, C-10
- decision: wording
- derivations: 6
- reason: The shared-origin relation is listed with the grain at which it compares causal histories, the inputs that other Parts call declared, stated or independently specified are listed with it, and an input another Part names as declared for a claim is said to be read by the completion rule as the listed ones are.

OLD
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract (Part III), and, for the separate claim that a restriction is appropriate, what makes it appropriate, which no condition of an account reads (Part III); the judgment of an account claim that no component merely restates the target's answer (Part V); the family of variations in an assessment of support or boundary (Part VI); the system boundary, continuity and resource contract of an attribution (Part XII); a mechanistic claim's restriction of the admissible map class that the physical module supplies, where it declares one (Part XII), and the map class of any other claim that ranges over transports (Part IV); the interpretation of a representation claim (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the license, scope, essential premises and their liveness in a standing claim (Part IX); the shared-origin and evaluator provenance of a receipt; and what a carrier was produced to be, where no population or construction fixes it (Part IV).
~~~

NEW
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract (Part III), and, for the separate claim that a restriction is appropriate, what makes it appropriate, which no condition of an account reads (Part III); the judgment of an account claim that no component merely restates the target's answer (Part V); the family of variations in an assessment of support or boundary (Part VI); the convention of a declared recoding of a carrier (Part VIII); the system boundary, continuity and resource contract of an attribution (Part XII); a mechanistic claim's restriction of the admissible map class that the physical module supplies, where it declares one (Part XII), and the map class of any other claim that ranges over transports (Part IV); the interpretation of a representation claim (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the contrasts under which an active route is read (Part IX); the license, scope, essential premises and their liveness in a standing claim (Part IX); the shared-origin relation of a receipt, with the grain at which it compares causal histories (Part IX), and the evaluator provenance of a receipt; the use task of a deployment claim (Part X); the independently specified input domain of a capability claim, and the independently specified starting configurations of an achievement claim (Part XII); what a carrier was produced to be, where no population or construction fixes it (Part IV); and, where a claim needs one, a probability of truth, a merit function or a measure of worth (Part 0), which no definition of the semantics reads. An input that another Part names as declared, stated or independently specified for a claim is an input of that claim as the listed ones are, and the rule of the next paragraph reads it so.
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
**Indices, not primitives.** Grain \(\ell\), boundary \(\beta\), continuity \(\Omega\), contract \(C\), and, where invoked, participant setting \(\zeta\) are declared indices. Every claim is relative to them; none is a predicate that could be true or false. An index that has not been declared is a missing input when the claim needs it. The participant setting records the conditions under which a claim is made; what is the system's own is decided by the boundary (Part X, Ownership). Grain indexes the part–whole level at which an organization is read. A sketch and its completion at one level are not related by a change of level but by a transport from the completion to the sketch; where the sketch's transport from the target is the composite of the completion's transport from the target with that transport, and the conditions of Derivation 11 hold for the two, the sketch's transport is faithful because they are, and where they fail, for instance where background compatibility fails, no such conclusion is drawn. Refining a model at a level and changing level are two operations, and a claim says which it makes.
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
**Attack F — Social and physical realization.** A genuine explanatory or creative achievement whose distributed production, participant structure, or institutional history cannot be represented by the organizations and histories supplied here; or a case in which those records force an attribution that plainly misunderstands who produced, evaluated, or used the result, the attributions they force including that construction by an anticipated or imagined critic is owned (Part X), that relay gives (EK) to no one (Part XI), that a final presenter does not inherit ownership of every contribution it reports (Part X), that an outside diagnosis or decisive question stays an outside contribution however it is executed (Parts IV, X), and that no individual's capability is inferred from a group's (Part XII). Equally exposed is a physical attribution whose mechanistic decomposition or map class cannot in principle be stated independently of the desired verdict; one that the physical module has not yet supplied leaves the verdict unsettled (Part XII) and does not by itself expose the attribution.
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
- reason: The proof gives the contract-content value domains of pairs read with the target, components that are relations on them, and a representation that declares its class and interpretation, and says why a bare membership encoding would not let (New) tell contracts apart.

OLD
~~~text
*Proof.* Give the contract-content ports for its edits, boundaries, query distinctions, target couplings, and obligations; components for its closure, coherence, and dependency conditions; and admitted edits that add, remove, or alter those structures. It is then a \(D\) in the sense of (O). Deploy, Build, and New apply. The local witness required for substantive question construction identifies what the new contract can answer, distinguish, test, or couple that the closest prior contract could not. Removing the added difference must change one of those organizations. An inert relabelling or an unexercised addition supplies no such change and therefore does not supply originative question-finding. ∎
~~~

NEW
~~~text
*Proof.* Give the contract-content ports for its edits, boundaries, query distinctions, target couplings, and obligations, the port for its pairs taking as values the pairs of the contract themselves, each read with the target's organization, so that a value carries the edit and boundary it admits and the target's relations under them; components for its closure, coherence, and dependency conditions, each a relation on those values; and admitted edits that add, remove, or alter those structures. It is then a \(D\) in the sense of (O). An encoding that recorded only whether each of a fixed list of pairs is in the contract would admit a recoding of values carrying one contract onto another that differs from it by a pair, and (New) could not tell them apart; with pairs as values, a recoding must carry each pair onto a pair with corresponding relations, and none carries a contract onto one that adds a pair of a new kind. A representation of the contract-content declares its map class and its interpretation (Part IV). Deploy, Build, and New apply. The local witness required for substantive question construction identifies what the new contract can answer, distinguish, test, or couple that the closest prior contract could not. Removing the added difference must change one of those organizations. An inert relabelling or an unexercised addition supplies no such change and therefore does not supply originative question-finding. ∎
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
*Proof.* Give the contract-content ports for its edits, boundaries, query distinctions, target couplings, and obligations, the port for its pairs taking as values the pairs of the contract themselves, each read with the target's organization, so that a value carries the edit and boundary it admits and the target's relations under them; components for its closure, coherence, and dependency conditions, each a relation on those values; and admitted edits that add, remove, or alter those structures. It is then a \(D\) in the sense of (O). An encoding that recorded only whether each of a fixed list of pairs is in the contract would admit a recoding of values carrying one contract onto another that differs from it by a pair, and (New) could not tell them apart; with pairs as values, a recoding must carry each pair onto a pair with corresponding relations, and none carries a contract onto one that adds a pair of a new kind. A representation of the contract-content declares its map class and its interpretation (Part IV). Deploy, Build, and New apply. The local witness required for substantive question construction identifies what the new contract can answer, distinguish, test, or couple that the closest prior contract could not. Removing the added difference must change one of those organizations. An inert relabelling or an unexercised addition supplies no such change and therefore does not supply originative question-finding. ∎
~~~

NEW
~~~text
*Proof.* Give the contract-content ports for its edits, boundaries, query distinctions, target couplings, and obligations, the port for its pairs taking as values the pairs of the contract themselves, each read with the target's organization, so that a value carries the edit and boundary it admits and the target's relations under them; components for its closure, coherence, and dependency conditions, each a relation on those values; and admitted edits that add, remove, or alter those structures. It is then a \(D\) in the sense of (O). An encoding that recorded only whether each of a fixed list of pairs is in the contract would admit a recoding of values carrying one contract onto another that differs from it by a pair, and (New) could not tell them apart; with pairs as values, a recoding must carry each pair onto a pair with corresponding relations, and none carries a contract onto one that adds a pair of a new kind. A representation of the contract-content declares its map class and its interpretation (Part IV). Deploy, Build, and New apply. The local witness required for substantive question construction identifies what the new contract can answer, distinguish, test, or couple that a prior contract available to the episode could not, against each such prior contract. Removing the added difference must change one of those organizations. An inert relabelling or an unexercised addition supplies no such change and therefore does not supply originative question-finding. ∎
~~~

### Amendment 4.53

- kind: replace
- later lines: amendment 4.52
- findings: A-04, C-01
- decision: R4.7
- derivations: 5; Attack E
- reason: The proof reads the excluded additions as inert in Part X's sense, with examples that meet the condition draft line 572 states.

OLD
~~~text
*Proof.* Give the contract-content ports for its edits, boundaries, query distinctions, target couplings, and obligations, the port for its pairs taking as values the pairs of the contract themselves, each read with the target's organization, so that a value carries the edit and boundary it admits and the target's relations under them; components for its closure, coherence, and dependency conditions, each a relation on those values; and admitted edits that add, remove, or alter those structures. It is then a \(D\) in the sense of (O). An encoding that recorded only whether each of a fixed list of pairs is in the contract would admit a recoding of values carrying one contract onto another that differs from it by a pair, and (New) could not tell them apart; with pairs as values, a recoding must carry each pair onto a pair with corresponding relations, and none carries a contract onto one that adds a pair of a new kind. A representation of the contract-content declares its map class and its interpretation (Part IV). Deploy, Build, and New apply. The local witness required for substantive question construction identifies what the new contract can answer, distinguish, test, or couple that a prior contract available to the episode could not, against each such prior contract. Removing the added difference must change one of those organizations. An inert relabelling or an unexercised addition supplies no such change and therefore does not supply originative question-finding. ∎
~~~

NEW
~~~text
*Proof.* Give the contract-content ports for its edits, boundaries, query distinctions, target couplings, and obligations, the port for its pairs taking as values the pairs of the contract themselves, each read with the target's organization, so that a value carries the edit and boundary it admits and the target's relations under them; components for its closure, coherence, and dependency conditions, each a relation on those values; and admitted edits that add, remove, or alter those structures. It is then a \(D\) in the sense of (O). An encoding that recorded only whether each of a fixed list of pairs is in the contract would admit a recoding of values carrying one contract onto another that differs from it by a pair, and (New) could not tell them apart; with pairs as values, a recoding must carry each pair onto a pair with corresponding relations, and none carries a contract onto one that adds a pair of a new kind. A representation of the contract-content declares its map class and its interpretation (Part IV). Deploy, Build, and New apply. The local witness required for substantive question construction identifies what the new contract can answer, distinguish, test, or couple that a prior contract available to the episode could not, against each such prior contract. Removing the added difference must change one of those organizations, and with it which candidates satisfy (F1), (F2) and (A) (Part X). An inert relabelling or an inert addition, such as a renamed duplicate of a pair of the contract that the query reads as it reads that pair, or a pair whose solutions and readings are those of the unedited pair of a boundary at which that pair is in the contract, supplies no such change and therefore does not supply originative question-finding. ∎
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
The representation the episode deploys is held by the carrier \(o\) whose organization at the episode's grain is \(S_1\). It names a transport \(r\) from \(S_1\) to a content organization \(Q\) of the two things: a continuity component per thing, which \(r\) anchors in that thing's persistence component with all its ports exposed, and, as assembly background, components for the things' initial states and a readout of the occupancy of the cells. \(r\) sends each port, edit and boundary of \(S_1\) to its counterpart in \(Q\); its contract \(C_o\) is the set of pairs to which \(t_1\) translates the extended contract, and the interpretation of the representation claim is \(r\)'s own translation on \(C_o\). \(r\) is faithful on \(C_o\), since at every pair the two sides of (F1) and of (F2) are counterpart relations. The content \(c\) is made up of \(Q\) and the candidate that has the question \(S_1\) answers, the transport \(t_Q\) that anchors and translates as \(t_1\) does with each part of \(S_1\) replaced by its counterpart in \(Q\), and the continuity components of \(Q\) as its active set; that candidate is an account because the candidate of \(S_1\) is one, the judgment that no component of it merely restates the answer included, since its persistence components carry positions forward from velocities and initial states, its initial-state components fix only the things' starting positions and velocities, and none of them holds the occupancy asked about, which the readout computes from the positions, and \(r\) carries the one onto the other (Derivation 8). If \(S_1\) and \(r\) were built by an owned subhistory containing a nontrivial binding construction, the binding of a persistence component to a continuity subnetwork, which held \(P\) as a represented target and prepared \(r\) for use on \(P\), and \(c\) is not in the prior repertoire, then \(o\) represents \(c\) directed at \(P\) by (R), and (G) holds. If it repairs the obligation "possess a deployable account of re-emergence after occlusion" while protecting "predict displacements correctly," then (P) holds; and since the account is adequate on its contract and deployable, (EK) holds.
~~~

### Amendment 4.55

- kind: replace
- later lines: amendment 4.54
- findings: C-02
- decision: R4.4
- derivations: 10
- reason: The closing step to (EK) states the hypotheses that Result and ProducesVia, as defined by amendment 4.27, need: the repair's active route runs through the representation of the content by the carrier the change's history produced; the carrier is named by a letter other than the one that names an obligation in (EK).

OLD
~~~text
The representation the episode deploys is held by the carrier \(o\) whose organization at the episode's grain is \(S_1\). It names a transport \(r\) from \(S_1\) to a content organization \(Q\) of the two things: a continuity component per thing, which \(r\) anchors in that thing's persistence component with all its ports exposed, and, as assembly background, components for the things' initial states and a readout of the occupancy of the cells. \(r\) sends each port, edit and boundary of \(S_1\) to its counterpart in \(Q\); its contract \(C_o\) is the set of pairs to which \(t_1\) translates the extended contract, and the interpretation of the representation claim is \(r\)'s own translation on \(C_o\). \(r\) is faithful on \(C_o\), since at every pair the two sides of (F1) and of (F2) are counterpart relations. The content \(c\) is made up of \(Q\) and the candidate that has the question \(S_1\) answers, the transport \(t_Q\) that anchors and translates as \(t_1\) does with each part of \(S_1\) replaced by its counterpart in \(Q\), and the continuity components of \(Q\) as its active set; that candidate is an account because the candidate of \(S_1\) is one, the judgment that no component of it merely restates the answer included, since its persistence components carry positions forward from velocities and initial states, its initial-state components fix only the things' starting positions and velocities, and none of them holds the occupancy asked about, which the readout computes from the positions, and \(r\) carries the one onto the other (Derivation 8). If \(S_1\) and \(r\) were built by an owned subhistory containing a nontrivial binding construction, the binding of a persistence component to a continuity subnetwork, which held \(P\) as a represented target and prepared \(r\) for use on \(P\), and \(c\) is not in the prior repertoire, then \(o\) represents \(c\) directed at \(P\) by (R), and (G) holds. If it repairs the obligation "possess a deployable account of re-emergence after occlusion" while protecting "predict displacements correctly," then (P) holds; and since the account is adequate on its contract and deployable, (EK) holds.
~~~

NEW
~~~text
The representation the episode deploys is held by the carrier \(q\) whose organization at the episode's grain is \(S_1\). It names a transport \(r\) from \(S_1\) to a content organization \(Q\) of the two things: a continuity component per thing, which \(r\) anchors in that thing's persistence component with all its ports exposed, and, as assembly background, components for the things' initial states and a readout of the occupancy of the cells. \(r\) sends each port, edit and boundary of \(S_1\) to its counterpart in \(Q\); its contract \(C_o\) is the set of pairs to which \(t_1\) translates the extended contract, and the interpretation of the representation claim is \(r\)'s own translation on \(C_o\). \(r\) is faithful on \(C_o\), since at every pair the two sides of (F1) and of (F2) are counterpart relations. The content \(c\) is made up of \(Q\) and the candidate that has the question \(S_1\) answers, the transport \(t_Q\) that anchors and translates as \(t_1\) does with each part of \(S_1\) replaced by its counterpart in \(Q\), and the continuity components of \(Q\) as its active set; that candidate is an account because the candidate of \(S_1\) is one, the judgment that no component of it merely restates the answer included, since its persistence components carry positions forward from velocities and initial states, its initial-state components fix only the things' starting positions and velocities, and none of them holds the occupancy asked about, which the readout computes from the positions, and \(r\) carries the one onto the other (Derivation 8). If \(S_1\) and \(r\) were built by an owned subhistory containing a nontrivial binding construction, the binding of a persistence component to a continuity subnetwork, which held \(P\) as a represented target and prepared \(r\) for use on \(P\), and \(c\) is not in the prior repertoire, then \(q\) represents \(c\) directed at \(P\) by (R), and (G) holds. If that subhistory's change \(\Delta\) repairs the obligation "possess a deployable account of re-emergence after occlusion" while protecting "predict displacements correctly," through an active route that runs through \(q\)'s representation of \(c\), then (P) holds, \(c\) is in \(\operatorname{Result}(\Delta)\), since \(q\) represents it and the history of \(\Delta\) produced \(q\), and \(\operatorname{ProducesVia}\) holds; and since the account is adequate on its contract and deployable, (EK) holds.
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

### Amendment 4.59

- kind: replace
- later lines: 584
- findings: C-02
- decision: R4.11
- derivations: 6; 10
- reason: The judgment that an episode contains a recognized difficulty, which the text reads in its ordinary sense, is a declared input of a claim that reads a complete critical episode, stated with its ground, so that an unstated judgment leaves the claim unsettled where its verdict depends on it.

OLD
~~~text
**Episodes.** A complete critical episode contains a recognized difficulty, a target available before its criticism, a conjectural objection, and a content-sensitive response. A creative critical episode contains an instance of (G) connected to its inquiry. Closing an episode is a decision, not a proof. The episode's social setting may supply the difficulty, the objection, the checking practice, or the standards by which it is closed; each supply is recorded in the history rather than treated as self-generated by the eventual answerer.
~~~

NEW
~~~text
**Episodes.** A complete critical episode contains a recognized difficulty, a target available before its criticism, a conjectural objection, and a content-sensitive response. That an episode contains a recognized difficulty is a criticizable judgment, stated with its ground, and a declared input of a claim that reads a complete critical episode (Part XIV): where it has not been stated, the claim is unsettled wherever its verdict depends on it. A creative critical episode contains an instance of (G) connected to its inquiry. Closing an episode is a decision, not a proof. The episode's social setting may supply the difficulty, the objection, the checking practice, or the standards by which it is closed; each supply is recorded in the history rather than treated as self-generated by the eventual answerer.
~~~

### Amendment 4.60

- kind: replace
- later lines: 595
- findings: C-02
- decision: wording
- reason: The third attribution, a repair produced through use of an account, is pointed at ProducesVia, which (EK) defines from it.

OLD
~~~text
The obligations are declared inputs: \(O\) says what is to be repaired and \(P\) what is to be protected, each as a stated condition over stated occasions, and a protected condition is lost exactly when it fails on an occasion it covers. Their declaration makes no claim that the aims are worth pursuing, and (P) does not rank alternatives. Losses outside \(P\) must be exposed. \(\operatorname{ProducedBy}\) holds when an active route (Part IX) runs from \(\Delta\) to the repair; it credits each contribution the history establishes, and where two sufficient contributions both ran, both are credited and the history supplies no division of credit that it does not contain. A correct account that produced nothing, an act that repaired without an account, and a repair produced through use of an account are three different attributions.
~~~

NEW
~~~text
The obligations are declared inputs: \(O\) says what is to be repaired and \(P\) what is to be protected, each as a stated condition over stated occasions, and a protected condition is lost exactly when it fails on an occasion it covers. Their declaration makes no claim that the aims are worth pursuing, and (P) does not rank alternatives. Losses outside \(P\) must be exposed. \(\operatorname{ProducedBy}\) holds when an active route (Part IX) runs from \(\Delta\) to the repair; it credits each contribution the history establishes, and where two sufficient contributions both ran, both are credited and the history supplies no division of credit that it does not contain. A correct account that produced nothing, an act that repaired without an account, and a repair produced through use of an account (\(\operatorname{ProducesVia}\), below) are three different attributions.
~~~

### Amendment 4.61

- kind: replace
- later lines: 280
- findings: C-10
- decision: wording
- reason: The sentence on agreement among artifacts of one process is pointed at the shared-origin relation of receipts, under which it is recorded for criticism.

OLD
~~~text
Where an evaluator or checker participates, its own provenance and reference are recorded. Agreement among artifacts generated by one process is not independent evidence. A human, institutional, or mechanical reference is fallible and may itself be revised; its authority does not replace the record of how it was produced.
~~~

NEW
~~~text
Where an evaluator or checker participates, its own provenance and reference are recorded. Agreement among artifacts generated by one process is not independent evidence (shared origin, Part IX). A human, institutional, or mechanical reference is fallible and may itself be revised; its authority does not replace the record of how it was produced.
~~~

### Amendment 4.62

- kind: replace
- later lines: amendment 4.46
- findings: C-02
- decision: R4.11
- derivations: 6
- reason: The dependence order places the declared use task and the judgment of integration under Deploy, and the judgment of a recognized difficulty under a complete critical episode.

OLD
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those and on the declared judgment that no component merely restates the target's answer. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit of a carrier's tracking depend on (R) and normal conditions, and the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII). (K1) depends on (E); (K2) depends on its declared license, scope, essential premises and their liveness. Deploy depends on (R), (CT1) and the declared participant setting. Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness against each prior contract in \(\operatorname{RepSet}_{<e}(s,h)\), and so on Deploy, and on (F1), (F2) and (A) for the candidates it compares. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build. (P) depends on histories and active routes. (EK) depends on (G), (P), (E), Deploy, \(\operatorname{Result}\) and \(\operatorname{ProducesVia}\), which depend on histories, (R), active routes and Deploy. (RC), (U1)–(U3) depend on all of the above, usability and \(\operatorname{Enable}\) included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

NEW
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those and on the declared judgment that no component merely restates the target's answer. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit of a carrier's tracking depend on (R) and normal conditions, and the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII). (K1) depends on (E); (K2) depends on its declared license, scope, essential premises and their liveness. Deploy depends on (R), (CT1), the declared participant setting, the declared use task and the declared judgment that the representation is integrated into problem-directed activity. Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness against each prior contract in \(\operatorname{RepSet}_{<e}(s,h)\), and so on Deploy, and on (F1), (F2) and (A) for the candidates it compares. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build; a complete critical episode, besides its other conditions, on the declared judgment that it contains a recognized difficulty. (P) depends on histories and active routes. (EK) depends on (G), (P), (E), Deploy, \(\operatorname{Result}\) and \(\operatorname{ProducesVia}\), which depend on histories, (R), active routes and Deploy. (RC), (U1)–(U3) depend on all of the above, usability and \(\operatorname{Enable}\) included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

### Amendment 4.63

- kind: replace
- later lines: amendment 4.62
- findings: C-10
- decision: R4.5
- derivations: 6
- reason: The dependence order places the declared shared-origin relation under the usability of a receipt and the recovery of a carrier's history from records, the verdicts that read independence of origin.

OLD
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those and on the declared judgment that no component merely restates the target's answer. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit of a carrier's tracking depend on (R) and normal conditions, and the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII). (K1) depends on (E); (K2) depends on its declared license, scope, essential premises and their liveness. Deploy depends on (R), (CT1), the declared participant setting, the declared use task and the declared judgment that the representation is integrated into problem-directed activity. Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness against each prior contract in \(\operatorname{RepSet}_{<e}(s,h)\), and so on Deploy, and on (F1), (F2) and (A) for the candidates it compares. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build; a complete critical episode, besides its other conditions, on the declared judgment that it contains a recognized difficulty. (P) depends on histories and active routes. (EK) depends on (G), (P), (E), Deploy, \(\operatorname{Result}\) and \(\operatorname{ProducesVia}\), which depend on histories, (R), active routes and Deploy. (RC), (U1)–(U3) depend on all of the above, usability and \(\operatorname{Enable}\) included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

NEW
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those and on the declared judgment that no component merely restates the target's answer. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit of a carrier's tracking depend on (R) and normal conditions, and the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII). (K1) depends on (E); (K2) depends on its declared license, scope, essential premises and their liveness. Deploy depends on (R), (CT1), the declared participant setting, the declared use task and the declared judgment that the representation is integrated into problem-directed activity. Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness against each prior contract in \(\operatorname{RepSet}_{<e}(s,h)\), and so on Deploy, and on (F1), (F2) and (A) for the candidates it compares. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build; a complete critical episode, besides its other conditions, on the declared judgment that it contains a recognized difficulty. (P) depends on histories and active routes. The usability of a receipt depends on histories and on the declared shared-origin relation, and so does the recovery of a carrier's history from records. (EK) depends on (G), (P), (E), Deploy, \(\operatorname{Result}\) and \(\operatorname{ProducesVia}\), which depend on histories, (R), active routes and Deploy. (RC), (U1)–(U3) depend on all of the above, usability and \(\operatorname{Enable}\) included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

### Amendment 4.64

- kind: replace
- later lines: amendment 4.39
- findings: C-02
- decision: R4.11
- derivations: 6
- reason: The declared inputs list the judgment of a deployment claim that the representation is integrated into problem-directed activity and the judgment of a claim that reads a complete critical episode that it contains a recognized difficulty.

OLD
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract (Part III), and, for the separate claim that a restriction is appropriate, what makes it appropriate, which no condition of an account reads (Part III); the judgment of an account claim that no component merely restates the target's answer (Part V); the family of variations in an assessment of support or boundary (Part VI); the convention of a declared recoding of a carrier (Part VIII); the system boundary, continuity and resource contract of an attribution (Part XII); a mechanistic claim's restriction of the admissible map class that the physical module supplies, where it declares one (Part XII), and the map class of any other claim that ranges over transports (Part IV); the interpretation of a representation claim (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the contrasts under which an active route is read (Part IX); the license, scope, essential premises and their liveness in a standing claim (Part IX); the shared-origin relation of a receipt, with the grain at which it compares causal histories (Part IX), and the evaluator provenance of a receipt; the use task of a deployment claim (Part X); the independently specified input domain of a capability claim, and the independently specified starting configurations of an achievement claim (Part XII); what a carrier was produced to be, where no population or construction fixes it (Part IV); and, where a claim needs one, a probability of truth, a merit function or a measure of worth (Part 0), which no definition of the semantics reads. An input that another Part names as declared, stated or independently specified for a claim is an input of that claim as the listed ones are, and the rule of the next paragraph reads it so.
~~~

NEW
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract (Part III), and, for the separate claim that a restriction is appropriate, what makes it appropriate, which no condition of an account reads (Part III); the judgment of an account claim that no component merely restates the target's answer (Part V); the family of variations in an assessment of support or boundary (Part VI); the convention of a declared recoding of a carrier (Part VIII); the system boundary, continuity and resource contract of an attribution (Part XII); a mechanistic claim's restriction of the admissible map class that the physical module supplies, where it declares one (Part XII), and the map class of any other claim that ranges over transports (Part IV); the interpretation of a representation claim (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the contrasts under which an active route is read (Part IX); the license, scope, essential premises and their liveness in a standing claim (Part IX); the shared-origin relation of a receipt, with the grain at which it compares causal histories (Part IX), and the evaluator provenance of a receipt; the use task of a deployment claim and its judgment that the representation is integrated into problem-directed activity (Part X); the judgment of a claim that reads a complete critical episode that the episode contains a recognized difficulty (Part X); the independently specified input domain of a capability claim, and the independently specified starting configurations of an achievement claim (Part XII); what a carrier was produced to be, where no population or construction fixes it (Part IV); and, where a claim needs one, a probability of truth, a merit function or a measure of worth (Part 0), which no definition of the semantics reads. An input that another Part names as declared, stated or independently specified for a claim is an input of that claim as the listed ones are, and the rule of the next paragraph reads it so.
~~~

### Amendment 4.65

- kind: replace
- later lines: amendment 4.55
- findings: C-02
- decision: R4.11
- derivations: 10
- reason: The step to (EK) in Derivation 10 states, as hypotheses, the judgment that the episode recognizes a difficulty and the judgment that the representation is integrated into problem-directed activity, which deployment and a complete critical episode read.

OLD
~~~text
The representation the episode deploys is held by the carrier \(q\) whose organization at the episode's grain is \(S_1\). It names a transport \(r\) from \(S_1\) to a content organization \(Q\) of the two things: a continuity component per thing, which \(r\) anchors in that thing's persistence component with all its ports exposed, and, as assembly background, components for the things' initial states and a readout of the occupancy of the cells. \(r\) sends each port, edit and boundary of \(S_1\) to its counterpart in \(Q\); its contract \(C_o\) is the set of pairs to which \(t_1\) translates the extended contract, and the interpretation of the representation claim is \(r\)'s own translation on \(C_o\). \(r\) is faithful on \(C_o\), since at every pair the two sides of (F1) and of (F2) are counterpart relations. The content \(c\) is made up of \(Q\) and the candidate that has the question \(S_1\) answers, the transport \(t_Q\) that anchors and translates as \(t_1\) does with each part of \(S_1\) replaced by its counterpart in \(Q\), and the continuity components of \(Q\) as its active set; that candidate is an account because the candidate of \(S_1\) is one, the judgment that no component of it merely restates the answer included, since its persistence components carry positions forward from velocities and initial states, its initial-state components fix only the things' starting positions and velocities, and none of them holds the occupancy asked about, which the readout computes from the positions, and \(r\) carries the one onto the other (Derivation 8). If \(S_1\) and \(r\) were built by an owned subhistory containing a nontrivial binding construction, the binding of a persistence component to a continuity subnetwork, which held \(P\) as a represented target and prepared \(r\) for use on \(P\), and \(c\) is not in the prior repertoire, then \(q\) represents \(c\) directed at \(P\) by (R), and (G) holds. If that subhistory's change \(\Delta\) repairs the obligation "possess a deployable account of re-emergence after occlusion" while protecting "predict displacements correctly," through an active route that runs through \(q\)'s representation of \(c\), then (P) holds, \(c\) is in \(\operatorname{Result}(\Delta)\), since \(q\) represents it and the history of \(\Delta\) produced \(q\), and \(\operatorname{ProducesVia}\) holds; and since the account is adequate on its contract and deployable, (EK) holds.
~~~

NEW
~~~text
The representation the episode deploys is held by the carrier \(q\) whose organization at the episode's grain is \(S_1\). It names a transport \(r\) from \(S_1\) to a content organization \(Q\) of the two things: a continuity component per thing, which \(r\) anchors in that thing's persistence component with all its ports exposed, and, as assembly background, components for the things' initial states and a readout of the occupancy of the cells. \(r\) sends each port, edit and boundary of \(S_1\) to its counterpart in \(Q\); its contract \(C_o\) is the set of pairs to which \(t_1\) translates the extended contract, and the interpretation of the representation claim is \(r\)'s own translation on \(C_o\). \(r\) is faithful on \(C_o\), since at every pair the two sides of (F1) and of (F2) are counterpart relations. The content \(c\) is made up of \(Q\) and the candidate that has the question \(S_1\) answers, the transport \(t_Q\) that anchors and translates as \(t_1\) does with each part of \(S_1\) replaced by its counterpart in \(Q\), and the continuity components of \(Q\) as its active set; that candidate is an account because the candidate of \(S_1\) is one, the judgment that no component of it merely restates the answer included, since its persistence components carry positions forward from velocities and initial states, its initial-state components fix only the things' starting positions and velocities, and none of them holds the occupancy asked about, which the readout computes from the positions, and \(r\) carries the one onto the other (Derivation 8). If \(S_1\) and \(r\) were built by an owned subhistory containing a nontrivial binding construction, the binding of a persistence component to a continuity subnetwork, which held \(P\) as a represented target and prepared \(r\) for use on \(P\), and \(c\) is not in the prior repertoire, then \(q\) represents \(c\) directed at \(P\) by (R), and (G) holds. If that subhistory's change \(\Delta\) repairs the obligation "possess a deployable account of re-emergence after occlusion" while protecting "predict displacements correctly," through an active route that runs through \(q\)'s representation of \(c\), then (P) holds, \(c\) is in \(\operatorname{Result}(\Delta)\), since \(q\) represents it and the history of \(\Delta\) produced \(q\), and \(\operatorname{ProducesVia}\) holds; and if, besides, the judgments are stated that the surprise at the re-emergence is a difficulty the episode recognizes and that \(q\)'s representation of \(c\) is integrated into the problem-directed activity of predicting where the things re-emerge, then, since the account is adequate on its contract and deployable, (EK) holds.
~~~

## 4. Derivations and attacks after the amendments

The scripts cited here are in `scripts/`. The drafter's two scripts (`b4d_inert_prior_amended.py`, `b4d_reasoner_amended.py`) were written for the amendments before the repair round; two of their claims encode readings that the round withdrew and are superseded, as the rows below say: the claim of `b4d_inert_prior_amended.py` that inertness coincides with equality of read solution sets (a biconditional that held on its universe of one boundary with the unedited pair in the contract and a query that does not read the pair, and that draft line 572 no longer states), and the claim of `b4d_reasoner_amended.py` that an institutional record lacking correction leaves (EK) unsettled (the reading of amendment 4.31 that the sceptic refuted). Both scripts still exit 0, because each encodes its own model. The repair round's scripts are `b4r_inert_sufficient.py`, `b4r_reasoner_repaired.py` and `b4r_text_checks.py`.

| Derivation or attack | Status | Reason | Script |
|---|---|---|---|
| Derivation 5 (question-finding is representable, draft lines 799 to 805) | holds with a hypothesis the amended text states | The claim is limited to a question whose contract and query are fixed (draft line 801); the proof gives the contract-content a port whose values are pairs read with the target, so that no recoding carries a contract onto one that adds a pair of a new kind; the witness is read against each prior contract; and the proof's examples of inert additions meet the condition draft line 572 states. | `b4d_inert_prior_amended.py`, `b4r_inert_sufficient.py` |
| Substantive question construction (draft lines 565 to 572) | holds as stated, on the universes searched | Inertness is defined through the candidates; the sufficient condition (a matched pair in the contract at the same boundary, the same solutions, the same readings) is met by every inert case the sceptic's controls give and by neither of the sceptic's counterexamples, and the search finds no case that meets it and is not inert; no converse is claimed. | `b4r_inert_sufficient.py`; `sk_b4_inert_cases.py` |
| Attack E (draft line 740) | holds as stated | The padding case is an inert addition or relabelling, which draft line 572 defines through the candidates; an invariance contrast that is not inert keeps the attack's genuine cases. | `b4r_inert_sufficient.py` (claim 8) |
| Derivation 6 (two primitives, draft lines 807 to 813) | holds as stated | Every name this batch takes up reaches the base: the standing names and the two judgments of ruling 3 are declared inputs, Result and ProducesVia are defined, Enable is defined from usability and executions are in \(\Theta\); Deploy's conjunct of integration is a declared input of the deployment claim (draft line 549), so no conjunct of Deploy is outside the primitives, indices and declared inputs. | `b4r_text_checks.py` |
| The completion rule (draft line 714) over the inputs this batch declares | holds as stated | Every input this batch declares is listed at draft line 712 or named as declared in its own Part, which draft line 712 makes an input read by the rule; the finite cases give unsettled exactly where the verdict depends on the missing input, and an unstated institutional organization is an unsupplied part of the institution's organization, which draft line 714 makes missing. | `b4r_reasoner_repaired.py`, `b4r_text_checks.py` |
| Part IV's provenance clauses and Attack D (draft lines 258 to 270, 733 to 738) | holds as stated | Each transport has exactly one provenance; a represented choice satisfies no clause and leaves the provenance its preparation gave. | `b4d_reasoner_amended.py`, `b4r_reasoner_repaired.py` |
| (R) and its directed histories (draft lines 286 to 311), and lineages (draft line 610) | holds as stated | The practice's provenance at the lineage is read clause by clause from the process that prepared the retained variant, in each of the five cases; section 9, item 1, reports what this gives. | `b4r_reasoner_repaired.py` |
| Derivation 3 and its corollary (draft lines 781 to 789) | holds as stated | The amendments change no population, history or retention condition; a learner that represents the candidates or the condition is not a selection process. | none |
| Derivation 8 (equivariance, draft line 825) | holds as stated, with a point for the final check | The inputs this batch declares are among "the declared inputs and indices a claim carries", and the restatement judgment is label-blind by draft line 362's last sentence; the text does not say the same of the two judgments of ruling 3, which a recoding carries with the claim (section 10). | none |
| Derivation 7 (draft lines 815 to 821) | holds as stated | The prior contracts are those of \(\operatorname{RepSet}_{<e}(s,h)\), fixed by the episode's index. | none |
| Derivation 10, closing paragraph (draft line 843) | holds with hypotheses the amended text states | The restatement judgment is stated with its ground, the initial-state components included; the step to (EK) states that the change's active route runs through \(q\)'s representation of \(c\), and that the two judgments of ruling 3 are stated, which with Result, ProducesVia, Deploy and the complete episode as defined gives what (EK) reads. | `b4r_text_checks.py` |
| Attack A (draft line 727) | holds as stated | The table that encodes every response is an account only with the restatement judgment stated; it remains no counterexample (section 9, item 5). | none |
| Attack F (draft line 742) | holds as stated | The forced attributions are listed as examples the body decides, the final presenter's in the words of draft line 582. | `b4r_text_checks.py` |
| The sketch sentence (draft line 716) | holds with a hypothesis the amended text states | The sentence concludes fidelity of the sketch's transport only where the composite and Derivation 11's conditions hold, and draws no conclusion where they fail, for instance where background compatibility fails. | none |
| Derivation 11 | not claimed | No amendment of this batch touches it; draft line 716 only refers to it. | none |

### Derivation 5

The claim is existential and conditional: it says a contract can be the content in (G), given a fixed contract and query.

Draft line 801: "The claim concerns a question whose contract and query are fixed; a question whose constraints are still open is not represented as a content, and its finding is not claimed."

Proof sketch. The contract-content is an organization in the sense of (O) once its pair port takes the pairs as values, each read with the target's relations under it, and its components are relations on those values. A recoding (Derivation 8) carries a pair onto a pair under which the target's relations correspond, so no recoding carries a contract onto one that adds a pair whose relations correspond to none already present, and (New) can tell the two apart; on the bare membership encoding a value recoding of one port carries \(\{1,ax\}\) onto \(\{1,ax,az\}\) (`b4d_inert_prior_amended.py`). The representation of the contract-content declares its class and interpretation; the proof no longer says that every representation claim does, since draft line 248 makes an undeclared class a missing input. The local witness is required against each prior contract in the repertoire before the episode. The proof's two examples of inert additions are a renamed duplicate that the query reads as it reads the pair it duplicates, and a pair whose solutions and readings are those of the unedited pair of a boundary at which that pair is in the contract; each meets the condition of draft line 572, and the sceptic's two counterexamples meet neither.

### Substantive question construction and Attack E

Draft line 572: "An unchanged answer alone does not make a pair inert"

The definition of inertness is the first two sentences of draft line 572: an addition is inert when removing it changes no candidate that satisfies (F1), (F2) and (A). The third sentence now gives a sufficient condition only. An added pair is inert when it has a matched pair in the contract at the same boundary (a pair already there, or the unedited pair of that boundary where that pair is itself in the contract), the target's solutions under it, of each set of active components with the subnetwork background and of the whole, are its solutions under the matched pair, and the query reads each of those solutions at the added pair as it reads it at the matched pair.

Proof sketch of the sufficient direction. Translate the added pair as the matched pair is translated. Each side of (F1) and (F2) at the added pair is then the side at the matched pair. For (A), the induced reading must be well defined at two pairs with one translation (draft line 348); since the solutions and their readings at the two pairs are the same, the readings that the model pair receives are those it already receives from the matched pair, and the induced answer is the answer at the matched pair, which is the target's answer at the added pair. So every candidate on the smaller contract extends, and removing the added pair changes no candidate. Where the matched pair is the unedited pair, its translation is the identity edit at the image of the boundary. The argument assumes that the added edit composes as the matched edit does, so that the composition condition on translations is met; composite edits were not searched.

Ruling 5 asked that the answer at the added pair, read as (A) reads it, be the answer at the matched pair. That wording is not sufficient: `b4r_inert_sufficient.py` (claim 5) gives a renamed duplicate whose readings at the two pairs differ while the operation on sets of readings forgets the difference, so that the answers agree; translating it as the matched pair leaves the induced reading ill defined, translating it as the identity fails (F2), and the pair is not inert. The repaired sentence therefore requires the readings to agree, solution by solution, which entails that the answers agree; this is the smallest sound alternative, and it is reported in section 9, item 2.

The finite cases. On the sceptic's universe, case B (a no-op whose unedited pair is not in the contract) and case Q (a renamed duplicate under a query that reads the pair, with different answers) do not meet the repaired condition and are not inert, and the sceptic's two controls meet it and are inert. A complete search over a target of one binary port with the edits \(1\), \(a'\) and \(a\) at one boundary, every target relation, two smaller contracts, the plain reading and every reading that reads a dose of the edit, each with an operation that keeps or forgets the dose, finds 352 cases that meet the condition, all inert; a search over no-op pairs at a second boundary finds 32, all inert. These are evidence on those universes, not a proof. An invariance contrast that is not inert exists on the same universe (claim 8). The sentence "any other added pair is not inert" is withdrawn: no converse is claimed, and the text says instead that an unchanged answer alone does not make a pair inert and that the candidates decide each case.

### Derivation 6

Draft line 809: "Every predicate in Parts II–XIII is defined from \(\Theta\) (including \(\operatorname{Org}_\ell\)) and, where invoked, \(\mathcal N\), together with declared indices and declared inputs."

Following the dependence order (draft line 718), the names this batch takes up reach the base: \(\operatorname{Lic}_s\), \(\operatorname{Scope}_s\), \(\operatorname{Prem}\) and \(\operatorname{Live}_s\) are declared inputs; \(\operatorname{Result}\) and \(\operatorname{ProducesVia}\) are defined from histories, (R), active routes and Deploy; \(\operatorname{Enable}\) is defined from usability, and \(\operatorname{Exec}\) is among \(\Theta\)'s admitted processes; the restatement judgment and the shared-origin relation with its grain are declared inputs. Under ruling 3 the conjunct of Deploy that was left in ordinary words is now a declared input of the deployment claim:

Draft line 549: "and a declared input of a deployment claim (Part XIV), as the use task \(U\) is"

and the judgment that an episode contains a recognized difficulty is a declared input of a claim that reads a complete critical episode (draft line 584). Both are listed at draft line 712 and placed at draft line 718. So Derivation 6's claim holds for Deploy, and with it for (New), (G) and (EK), without narrowing. Part 0's "Everything else is derived, in the order Part XIV states" (draft line 51) and draft line 710 ("Everything else is derived") hold for the same reason: what is not derived is a primitive, an index or a declared input, and draft line 710 lists understanding among what is derived from those. The words "problem-directed activity" and "recognized difficulty" stay in their ordinary sense, as the answer recorded for R4.11 says; what the semantics reads is the stated judgment, not a predicate defined on the words. `b4r_text_checks.py` checks that draft line 809 is unchanged and that both judgments are listed and placed.

### The completion rule, provenance, lineages and institutions

`b4r_reasoner_repaired.py` encodes the completion rule of draft line 714 for the two judgments of ruling 3, the institutional attribution of draft line 612 in the three cases ruling 4 names, and Part IV's clauses read in order for the practice at the lineage in the five cases ruling 6 names. Its results: a deployment claim whose integration judgment is unstated is unsettled where (R) and (CT1) hold and settled negative where one fails; the same holds for a complete critical episode and its judgment of a recognized difficulty. For an institution, all five organizations stated gives (EK)'s verdict; one stated to be absent gives (EK)'s verdict, so an institution meeting (EK) with no organization for correction is attributed knowledge; one not stated gives (EK)'s verdict where no conjunct reads it and leaves the attribution unsettled where one does (the model takes the one reading the text supports, deployment reading the retrieval routes that carry a member's account, draft line 652). At the lineage, retention by represented criticism adds nothing to the provenance the preparation gives: constructed where an episode with the practice or its target represented prepared the variant, selected-induced or constructed-induced where a member's builder did, and accidental where an episode without a represented target prepared it or nothing of Part IV's kinds did. A practice kept by comparisons nobody represents is selected. These are hand-built records, not a search over histories.

### Derivation 10 and Attack A

The closing paragraph's account verdict states its judgment, with its ground now covering the initial-state components, which fix only the things' starting positions and velocities. The step to (EK) states its hypotheses: the subhistory's change repairs the obligation through an active route that runs through \(q\)'s representation of \(c\), and the judgments are stated that the surprise at the re-emergence is a difficulty the episode recognizes and that the representation is integrated into the problem-directed activity of predicting where the things re-emerge. Then \(c\in\operatorname{Result}(\Delta)\), because \(q\) represents \(c\) and the history of \(\Delta\) produced \(q\), ProducesVia holds by its definition, and Deploy and the complete episode have the judgments they read. The carrier is named \(q\) in this paragraph, because (EK) names an obligation \(o\) (draft line 601). Deployability is asserted by the paragraph, as before this batch, and the judgments are hypotheses, not derived. Batch 3's episode scripts were not re-run (section 10): the fidelity of \(t_1\) and \(r\) is unchanged by this batch.

## 5. Every finding of the batch and its outcome

| Finding | Outcome | By | Reason |
|---|---|---|---|
| A-04 | amended | 4.23, 4.45, 4.48, 4.53 | "Inert" is defined through the candidates that satisfy (F1), (F2) and (A), with a sufficient condition for an inert pair that the sceptic's counterexamples do not meet and no converse claimed (answer recorded for R4.7, option A; ruling 5). |
| C-01 | amended | 4.23, 4.48, 4.53 | An unchanged answer alone does not make a pair inert, so an invariance contrast that changes the candidates is substantive, and the padding that Attack E excludes is the inert addition or relabelling of draft line 572 (R4.7, option A; ruling 5). |
| C-04 | amended | 4.22, 4.44, 4.52 | The witness is read against each prior contract in the repertoire before the episode, and the construction is substantive only against every one (R4.8, option A). |
| C-14 | amended | 4.01, 4.02 | Part 0 names its contrast class as semantics that take questions only as inputs (W4.1) and replaces the share of creativity by the body's claim that finding and answering a question are on one footing (R4.13, option A). |
| D-13 | harness follow-up | none | The harness's construction witness records no prior contract, local difference or removing edit, and its tool has no handler; section 8 says what a test would need under the answers recorded for R4.7 and R4.8. |
| C-02 | amended | 4.15, 4.20, 4.27, 4.34, 4.35, 4.37, 4.39, 4.42, 4.46, 4.55, 4.59, 4.60, 4.62, 4.64, 4.65 | License, scope, premises and liveness are declared inputs and Result and ProducesVia are defined (R4.4, option A), Enable and Exec are defined from the text's own reading (R4.12, option A), the problem words are read in their ordinary sense and the two judgments that read them are declared inputs (R4.11, option B; ruling 3), and the list of declared inputs takes in every input the text calls declared (ruling 7), so Derivation 6 holds as stated. |
| C-06 | amended | 4.31 | Knowledge is attributed to an institution only by (EK) under its boundary; the five organizations are stated with the boundary declaration and are no further conditions, so an institution meeting (EK) without an organization for correction knows, and an unstated organization unsettles the attribution exactly where a conjunct of (EK) depends on it (R4.9, option A; ruling 4). |
| C-10 | amended | 4.17, 4.18, 4.39, 4.61, 4.63 | Independence is read at the grain of the declared shared-origin relation (W4.6); no verdict counts receipts, shared origin is recorded for criticism, and the verdicts that read independence of origin are named and placed (R4.5, option B; ruling 8). |
| C-11 | amended | 4.16 | A license may be granted by the system's own practice or by a practice of the declared setting (W4.5). |
| C-12 | amended | 4.05, 4.09, 4.12, 4.14, 4.19, 4.24, 4.26, 4.30, 4.47 | Each slip is pointed at the defined notion it means (W4.7). |
| A-12 | amended | 4.04 | A setting factor a claim says matters is a component or port of the target, a change to it an edit the contract can admit, a factor held fixed marked by declaring its component, or the component assigning its port, background, or, for an unassigned port, by a contract that admits no change to it, and a setting outside a target a declared index (R4.1, option A; ruling 9). |
| C-05 | amended | 4.21, 4.25, 4.33, 4.40, 4.43 | The boundary decides ownership and the setting records conditions (W4.8), and deployment, the repertoire and (New) are read at the declared setting (R4.6, option A). |
| C-07 | amended | 4.49 | Attack F names the forced attributions as examples, the final presenter's in the words of Part X, and its last disjunct reads "cannot in principle", with an unsupplied decomposition left unsettled (W4.11). |
| C-13 | amended | 4.32 | The routes are those the group's boundary declaration identifies, the sentence states a necessary condition, and group capability is attributed only as owned capability (W4.12). |
| D-10 | harness follow-up | none | The question record and the declared indices have no setting field and a port map has no declared class; section 8 says what the harness would need. |
| N4-01 | amended | 4.10, 4.11, 4.36, 4.41, 4.56, 4.57, 4.58 | The restatement judgment is a declared input, placed in the dependence order, and every positive account verdict of the text states it (R4.2, option A). |
| N4-02 | amended | 4.50, 4.51, 4.52, 4.53 | Derivation 5's claim is limited to a fixed contract and query (R4.10, option B), and its proof gives pair-valued domains, a representation that declares its class and interpretation, and the witness and inertness as amended (W4.4). |
| N4-03 | amended | 4.03 | The role paragraph says hold, fail or unknown without the word "settled", which keeps the completion rule's one sense (W4.2). |
| N4-04 | amended | 4.06, 4.07, 4.08, 4.28, 4.29 | The lineage paragraph reads the practice and a variant as transports of two systems, each with one provenance, and a designed variant as constructed only through a preparing episode (W4.9); a bare choice or retention gives no provenance, and the practice's provenance at the lineage is stated case by case from what prepared the retained variant (R4.3, option A; rulings 2 and 6). |
| N4-05 | amended | 4.40 | The sketch sentence is a conditional on the composite and Derivation 11's conditions (W4.10). |
| N4-06 | amended | 4.54 | Derivation 10 states the restatement judgment for the simulation's candidate, with its ground, the initial-state components included (W4.13). |
| N4-07 | amended | 4.13 | The map is said to send the parts of the objection that carry its target, defect, grounds and connection to distinct parts of the response, and "the operative deliberative rule" is the response's rule component, so no undefined name remains (W4.14). |
| carried item 1 | does not stand | none | Batch 2 defined assignment and the composites; this batch's parts use them only in agreement with the definitions (analysis, section 3). |
| carried item 3 | does not stand | none | Apart from Derivation 5, which is N4-02, the representation claims of this batch's parts are bound to a class and an interpretation by draft lines 248 and 299, and draft line 248 decides that a representation claim is not a mechanistic claim. |
| carried item 5 | does not stand | none | No claim in Parts IX to XV or Derivations 5 and 6 reads a role of Part II; "represented input" at draft line 508 and "each input" at draft line 664 are ordinary words. |

## 6. Positions, register entries and choices of theory

| Ledger item | Verdict | By | Note |
|---|---|---|---|
| X4 (Build check and padding) | corrected | 4.22, 4.23, 4.44, 4.45, 4.48, 4.51 to 4.53 | Padding is excluded by the substantive test read through the candidates, against every prior contract; Build does not carry the exclusion (analysis, section 10). |
| X7 (question-finding as an act) | kept | 4.02 | Part 0 restates the body's claim; the act is unchanged. |
| X9 (faithful to an informal requirement) | kept | 4.12 | Draft line 518 points at the leaves draft line 542 requires. |
| X11 (defined names of standing) | corrected | 4.15, 4.27, 4.37, 4.42, 4.60 | Two names defined, four declared (R4.4, option A). |
| X12 (who can license) | corrected | 4.15, 4.16 | The license is a declared input, and may come from the system's own practice or from the declared setting. |
| X13 (collective subjects) | kept | 4.05, 4.30, 4.31, 4.32, 4.47 | No collective subject is posited; the collective words point at a system under a group or institutional boundary. |
| X14 (shared origin) | left open | 4.17, 4.18, 4.61, 4.63 | No verdict counts receipts and shared origin is recorded for criticism; the verdicts that read independence of origin are named (R4.5, option B; ruling 8). Whether some verdict should count receipts stays with the owner. |
| B10 (single reasoner) | kept | none | Decision 1. |
| B1, S07 (padding) | corrected | 4.23, 4.48, 4.53 | As X4. |
| B1, S10 (production and use) | kept | 4.60 | The third attribution of draft line 595 points at ProducesVia. |
| B1, S11 and S12 (harness items) | kept | none | Section 8 lists the code. |

| Register entry | Verdict | By | Note |
|---|---|---|---|
| G-02 (a contract chosen by one party and written by another) | corrected | 4.06, 4.08 | A bare choice gives no provenance; the writing's provenance stands (R4.3, option A). |
| G-03 (a question whose constraints are still open) | left open | 4.50 | The text says such a question is not represented and its finding is not claimed (R4.10, option B). |
| G-04 (undefined names of (K2) and (EK)) | corrected | 4.15, 4.27, 4.37, 4.42 | R4.4, option A. |
| G-06 ("problem" in Deploy) | corrected | 4.20, 4.59, 4.62, 4.64 | The words keep their ordinary sense (R4.11, option B) and the judgments that read them are declared inputs (ruling 3). |
| G-07 (Enable and Exec) | corrected | 4.34, 4.35, 4.46 | R4.12, option A. |
| G-08 ("at least half") | corrected | 4.02 | R4.13, option A. |

| Choice of theory | Verdict | By | Note |
|---|---|---|---|
| T-01 (two primitives, everything else derived) | kept | 4.10, 4.15, 4.20, 4.27, 4.34, 4.35, 4.36, 4.37, 4.39, 4.59, 4.62, 4.64 | Kept by declaring inputs and defining names; Derivation 6 holds as stated (section 4). |
| T-04 (creativity as construction under criticism) | kept | 4.07, 4.08, 4.29 | Bare critical choice is not construction; section 9, item 1, reports the cost at the lineage. |
| T-05 (question-finding as a creative act) | kept | 4.02, 4.23, 4.50 | Invariance contrasts count where the candidates change; open-constraint questions are not claimed. |
| T-06 (knowledge creation by owned episodes) | kept | 4.21, 4.27 | Newness is read at the declared setting. |
| T-07 (no collective subject) | kept | 4.30, 4.31 | Knowledge is attributed to an institution only by (EK) under its boundary. |
| T-09 (settings as indices) | kept | 4.04, 4.21 | A setting factor said to matter sits in the target; the setting stays an index elsewhere. |
| T-12 (no measure of worth) | kept | 4.02, 4.39 | Part 0's one quantity goes; a measure of worth a claim needs is a declared input that no definition reads. |
| T-02, T-08 | kept | none | Decided: stay. Under ruling 4 the five institutional organizations are no further conditions, so no grading of correction is added (T-08). |

## 7. New names and new clauses

| Name or clause | Introduced by | Defined at (draft line) | Used by |
|---|---|---|---|
| inert addition, with a sufficient condition for an inert pair | 4.23 | 572 | 572 (the clauses), 740 (Attack E), 803 (Derivation 5) |
| prior contract available to the episode (each contract-content of \(\operatorname{RepSet}_{<e}(s,h)\)) | 4.22 | 565 | 718, 803 |
| \(\operatorname{Result}(\Delta)\) | 4.27 | 608 | (EK), draft lines 599 to 606, 718, 843 |
| \(\operatorname{ProducesVia}(\Delta,c,o;\xi,\xi')\), through the carrier's representation of the content | 4.27 | 608 | (EK), draft lines 595, 599 to 606, 718, 843 |
| \(\operatorname{Enable}(s,T,\chi)\), defined from usability under \(\chi\) | 4.34 | 699 | (U1), (U2), 718 |
| executions \(\operatorname{Exec}\) of a protocol among \(\Theta\)'s admitted processes | 4.35 | 707 | \(\operatorname{RetReal}\) at 642 |
| the restatement judgment as a declared input of an account claim | 4.10 | 362 | 366, 451, 467, 712, 714, 718, 727, 843 |
| the judgment that a representation is integrated into problem-directed activity, a declared input of a deployment claim | 4.20 | 549 | 712, 718, 843 |
| the judgment that an episode contains a recognized difficulty, a declared input of a claim that reads a complete critical episode | 4.59 | 584 | 712, 718, 843 |
| \(\operatorname{Lic}_s\), \(\operatorname{Scope}_s\), \(\operatorname{Prem}\), \(\operatorname{Live}_s\) as declared inputs | 4.15 | 532 | (K2), 712, 718 |
| the grain of the declared shared-origin relation, and the verdicts that read independence of origin | 4.17, 4.18 | 540 | 280, 712, 718 |
| the five organizations stated with an institution's boundary declaration | 4.31 | 612 | 714 (an unstated one is an unsupplied part of the institution's organization) |
| setting factor of the target, recorded by \(\zeta_p\), and how one held fixed is marked | 4.04 | 197 | Part III's contracts, 742 (Attack F) |
| the represented-choice clause (a choice or retention prepares nothing) | 4.08 | 270 | 209, 610 |
| the learner clause read with "representing neither the candidates nor the condition" | 4.07 | 266 | 260 (Selected), 610 |
| the two-system reading of a mixed lineage, and the practice's provenance at the lineage from what prepared the retained variant | 4.28, 4.29 | 610 | 610, Derivation 3 at 781 |
| the reading of an input another Part names as declared | 4.39 | 712 | 714 |

The carrier of Derivation 10's closing paragraph is named \(q\) (amendment 4.55); the letter is used nowhere else in the draft.

## 8. Harness follow-up

| Source | What the harness would need | Which mode agrees today | Size |
|---|---|---|---|
| D-10 | A setting field on the question record and on the declared indices, so that an undeclared setting can be represented as missing, and a declared map class on a port map. | neither | medium |
| D-13 | A construction witness that records, for each prior contract in the repertoire before the episode, the local difference and the edit that removes it, a handler for its tool, and tests for a renamed duplicate with the same readings (inert), a no-op whose unedited pair is in the contract (inert), the sceptic's cases B and Q and case Q' of `b4r_inert_sufficient.py` (not inert), and an invariance contrast that changes the candidates (not inert). | neither | large |
| R4.2, amendments 4.10, 4.36, 4.41 | An input for the restatement judgment on an account claim, with an account verdict unsettled where the judgment is missing and the verdict depends on it. | no code | small |
| R4.11 and ruling 3, amendments 4.20, 4.59, 4.62, 4.64 | Inputs for the judgment of integration on a deployment claim and for the judgment of a recognized difficulty on an episode claim, each unsettling its verdict where missing. | no code | small |
| R4.4, amendments 4.15, 4.27, 4.37, 4.42 | Fields for license, scope, essential premises and liveness on a standing claim, and a check of ProducesVia that follows an active route through the deploying carrier's representation of the content. | no code | medium |
| R4.6, amendments 4.21, 4.43 | A participant setting on Deploy and on the repertoire, so that newness is read at the claim's setting and the record shows outside help. | no code | medium |
| R4.3 and W4.9, amendments 4.07, 4.08, 4.28, 4.29 | Provenance indexed by boundary for a lineage, the represented-choice clause (a choice keeps the preparation's provenance), and the practice's provenance at the lineage computed from what prepared the retained variant. | no code | medium |
| R4.9 and ruling 4, amendment 4.31 | The five organizations stated with an institution's boundary declaration, an unstated one treated as an unsupplied part of the organization. | no code | small |
| R4.5 and W4.6, amendments 4.17, 4.18, 4.39, 4.63 | A shared-origin relation with its declared grain on receipts, read by the usability of a received leaf and recorded for criticism elsewhere. | no code | small |
| Ruling 7, amendment 4.39 | The declared-input record of a claim should accept the inputs other Parts name as declared (contrasts of an active route, a use task, input domains, starting configurations, a recoding convention). | no code | small |

## 9. Sent back to the owner

1. **R4.3, option A: what the clauses give a practice kept by criticism (rulings 2 and 6).** Under the answer recorded for R4.3 a choice or retention by a participant that represents the transport prepares nothing (draft line 270), and the lineage paragraph applies this to retained variants (draft line 610). The practice then has, at the lineage, the provenance that Part IV's clauses give it from the process that prepared the retained variant: constructed where a member's episode with the practice or its target represented prepared it; selected-induced or constructed-induced where a member's selected or constructed builder did; accidental where an episode without a represented target prepared it, or where nothing of Part IV's kinds did, as with unintended variation.

   Draft line 610: "no clause before the accidental one applies, and the practice is accidental at the lineage"

   Draft line 311: "An accidental one makes nothing represent"

   Draft line 292: "\(t\) is selected or selected-induced, and its retention depended on tracking"

   So a practice kept by represented criticism still gets less at the lineage than one kept by comparisons nobody represents, but only in two cases: where its retained variants arose by unintended variation, and where they were prepared in an episode in which neither the practice nor its target was represented. There it can represent nothing at the lineage, while the comparison-kept practice, being selected, can represent if its retention depended on tracking. In the other cases it is constructed or induced at the lineage and can represent. Each member who reconstructs the practice in an episode that prepares a variant still gets constructed provenance and its (G) and (EK) assessed. `b4r_reasoner_repaired.py` shows the five cases. A further consequence the sceptic reports: under amendment 4.07 a proposer paired with a separately written checker that represents its condition (the stock-take's F2-15 [Marr:A]) is not a selection process, so its retained programs take whatever provenance their generation gave, and accidental if none. The book counts against reading a holder's critical choice as giving nothing: it calls such a choice selection and credits critical retention with creativity.

   Deutsch p. 379: "It still has to survive a further selection process, namely the holder’s choice of whether to enact it or not."

   Deutsch p. 373: "although the joke was indeed created by variation and selection, its funniness was the result of human creativity."

   The book also supports the option: experiment chooses but does not create, deciding is mostly the creation of options, and evolution within one mind is not meme evolution.

   Deutsch p. 32: "The role of experiment and observation is to choose between existing theories, not to be the source of new ones."

   Deutsch p. 341: "At the heart of decision-making is the creation of new options and the abandonment or modification of existing ones."

   Deutsch p. 394: "But when evolution takes place largely within an individual mind, it is not meme evolution."

   The stock-take's F2-12 reports that whether blind or sighted variation drives discovery is unresolved and may not be an empirical dispute, which neither supports nor refutes the option. Option B would give the critic constructed provenance and remove the loss; option C would leave such practices unclassed.

2. **R4.7, option A: inertness, its sufficient condition and two consequences (ruling 5).** Inertness is defined through the candidates (draft line 572, first two sentences). The description by solutions that the drafter wrote was refuted by the sceptic's cases B and Q and is now a sufficient condition only. Ruling 5 asked that the condition require the answer at the added pair to be the answer at the matched pair; that wording is not sufficient, because a renamed duplicate whose readings differ while the answers agree is not inert (`b4r_inert_sufficient.py`, claim 5). The repaired sentence requires the readings to agree solution by solution, which entails equal answers; this is the smallest sound alternative to the ruling's wording, and the owner may reverse it only together with the ruling. No converse is claimed: the sentence that every other added pair is not inert is withdrawn, because its proof failed for composite edits, and the text says that an unchanged answer alone does not make a pair inert and that the candidates decide each case. Two consequences the sceptic names stay as they are, by ruling 5. First, under the gate of draft line 572 a difference meets a clause only by changing which candidates satisfy (F1), (F2) and (A), so a constructed question that differs from every prior contract only in its inquiry obligations, or only in its target coupling, meets no clause, although clause 4 names exactly those:

   Draft line 570: "removing it changes the target coupling or inquiry obligations so that a different class of accounts can count as answers"

   Clause 4 does work only where the changed coupling or obligations change the candidates. Second, the audit sceptic on A-04 had read clause 3 literally as met by any added pair; option A reverses that reading, which is a choice the recorded answer makes and not a repair. Under this answer, too, a trivial but genuine contrast that changes the candidates is substantive: the padding Attack E excludes is narrow.

3. **R4.8, option A: three consequences.** A constructed contract is substantive only against every prior contract in the repertoire before the episode. (a) If the repertoire holds a contract that already contains the constructed one plus an inert duplicate, the construction is not substantive (`b4d_inert_prior_amended.py`); this is intended, since the system could already deploy the question. (b) If the repertoire holds no contract-content at all, the test of draft line 565 is met with nothing to compare, and the last sentence of draft line 572, that a contract constructed from an available problem is assessed against the prior organization actually available, says nothing of a prior that is not in the repertoire; so a system that has never deployed a contract passes the test against nothing, and the owner's sentence names a prior the test does not read. Ruling 5 leaves both sentences as they are. (c) A test against every prior in the repertoire needs the whole repertoire, and a repertoire read at a setting (R4.6) can rarely be certified for a machine: the stock-take's E2-11 reports that novelty can be shown absent but not present [Marr:C]. The same holds for (New) under R4.6.

4. **R4.11, option B, and Derivation 6 (ruling 3).** The sceptic showed that the amendment as drafted left Deploy with a conjunct in ordinary words that was neither defined, an index nor a declared input, so that Derivation 6, unchanged, was false for Deploy, (New), (G) and (EK), and Part 0's "Everything else is derived" said more than held. Under ruling 3 the words keep their ordinary sense, and the two judgments that read them are declared inputs: that a representation is integrated into problem-directed activity, of a deployment claim (draft line 549), and that an episode contains a recognized difficulty, of a claim that reads a complete critical episode (draft line 584). Each is stated with its ground and is criticizable, and where it is not stated the claim is unsettled where its verdict depends on it. Derivation 6, draft line 51 and draft line 710 then hold as stated. Places checked for a positive verdict that reads Deploy or a complete episode: draft lines 549 and 551 (definitions), 565 (the repertoire before the episode, a definition), 582 (understanding as deploying, no verdict), 604 to 608 ((EK) and ProducesVia, definitions), 803 ("Deploy, Build, and New apply", no verdict), 720 (membership classes, definitions), and 843, Derivation 10's step to (EK), which now states both judgments as hypotheses (amendment 4.65). No other positive verdict in the draft reads either. The owner may prefer a definition: the analysis's option A of R4.11 would tie the words to a question's obligations, and the book defines a problem:

   Deutsch p. 191: "Problems are conflicts between ideas."

   A definition would change more of what the theory claims than the judgment does.

5. **R4.2, option A: positive verdicts that state the judgment.** Under the answer recorded for R4.2 every positive account verdict states the restatement judgment. Amendments 4.11, 4.54, 4.56, 4.57 and 4.58 add it at draft lines 467, 843, 366, 451 and 727. A consequence the sceptic reports: Attack A's defence against the table that encodes every response (draft line 727) now rests on a judgment that the claimant states and the semantics never certifies, so sufficiency is safe only relative to a stated judgment, and a critic who holds that a table's entries restate the answer reverses the verdict without any other condition failing. Amendments 4.56 to 4.58 are numbered out of line order, which the build accepts.

6. **R4.5, option B, and the verdicts that read independence (ruling 8).** The amendment as drafted said that shared origin changes no verdict, which draft line 538 contradicts: a received leaf is usable only with a reliability leaf held independently of the received claim. The repaired sentence keeps the option (no verdict counts receipts; shared origin is recorded for criticism of a claim that receipts are independent) and names where a verdict reads independence of origin:

   Draft line 540: "A verdict reads the relation only where the text requires independence of origin"

   namely the receipts of draft line 536, the received leaves of draft line 538 and the records of a carrier's history of draft line 311; draft line 280 points at the relation and is read for criticism only. The dependence order places the relation under the usability of a receipt and the recovery of a carrier's history from records. The stock-take counts against leaving counting out: combining sources helps only when they are independent, and copying adds nothing (F1-7 [Marr:C]); a received leaf needs an independently held reliability leaf, and whether individuals can discharge dependence on testimony is unresolved (F1-8 [Marr:C]); people take others' accessible knowledge for their own (F2-6 [Marr:A]). Option A would have made shared origin count once wherever a claim counts receipts. X14 stays open.

7. **R4.9, option A, could not be drafted as worded (ruling 4).** The analysis worded the option as "a record missing one leaves the verdict unsettled where it depends on it". The sceptic showed that no conjunct of (EK) reads such a record and that a stated record is not a missing input, so the clause could never apply. Under ruling 4 the five organizations are organizations of the institution that the attribution states with its boundary declaration; they are no conditions beyond what (EK)'s conjuncts read; an unstated one is an unsupplied part of the institution's organization, which leaves the attribution unsettled exactly where a conjunct depends on it; and a stated absence defeats the attribution only where a conjunct fails without it.

   Draft line 612: "the absence defeats the attribution only where a conjunct of (EK) fails without it"

   So an institution that meets (EK) and has no organization for correction is attributed knowledge, which is the test the analysis gave for the option. The text names one conjunct that reads one organization, deployment reading the retrieval routes that carry a member's account where the institution's retained capability rests on it (draft line 652); it asserts no other. What counts against the option: the book weighs institutions by how they correct mistakes,

   Deutsch p. 211: "the institutions of science are structured so as to avoid entrenching theories, but instead to expose them to criticism and testing"

   the stock-take's F1-16 reports that whether a group can know apart from its members is contested and that a collective-intelligence factor failed an independent replication [Marr:C], and D4-28 notes that the baseline has no grading of error-correcting capacity. The owner may make the five conditions of the attribution (option B), which moves toward T-08, decided to stay.

8. **R4.1, option A: a consequence (ruling 9).** A setting factor that a claim says matters is a component or port of the target. A factor held fixed is marked with what Parts II and III give: its component, or the component that assigns its port, is declared background (draft line 127), and a port no component assigns is held fixed by the contract, whose stated scope admits no pair that changes it. Declaring an assigning component background holds fixed every port it assigns, not only the factor. The consequence the sceptic names: once a factor said to matter is part of the target, every account of that question must be faithful to the factor's edits, so a claim that a social factor matters can no longer be made of a target whose account models the factor coarsely. The owner's sentence that such a claim must admit a change to the factor or mark it as fixed background is kept; for a port that no component assigns, "fixed background" is read as held fixed by the contract.

9. **The list of declared inputs (ruling 7).** The sentence that called the list complete was false: it omitted the declared use task of Deploy, the declared contrasts of an active route and the inputs of draft line 45, and draft line 714 reads the list as closed, so a claim missing one of them would have escaped the completion rule. The sentence is withdrawn. The list now takes in every input that the text calls declared, stated or independently specified for a claim (the search of `b4r_text_checks.py`, given in section 11), and says that an input another Part names as declared for a claim is read by the completion rule as the listed ones are. Two points for the final check: the explanatory contents and challenges of draft line 687 are "specified independently of the candidate" but are indexed by the physical module, so they are not listed; and draft line 714 lists the kinds of verdict that the completion rule reaches ("of an account or of one of its conditions, of a role, of a standard, or of a support, critical block or boundary"), while draft lines 248, 549, 584 and 612 state the rule directly for (R), deployment, episodes and institutions. Whether that list is meant to be closed is a reading of an earlier batch's paragraph, which this batch does not change.

10. **R4.4, option A: the license and ProducesVia.** The four standing relations are declared inputs and a license may come from the system's own practice or the declared setting (amendment 4.16). Whether a license is social in constitution is contested in the material (F2-2 [Marr:C]); the answer recorded leaves either source open. ProducesVia now requires the route to run through the carrier's representation of the content (ruling 10), which is the recorded option's "through deployment of the account"; the third attribution of draft line 595 points at it.

11. **R4.6, option A: newness at a setting.** Deployment, the repertoire and (New) are read at the claim's declared setting. The stock-take supports reading a solitary rebuild as the system's own: a single reasoner can correct itself (F1-5 [Marr:A]), though an assigned or imagined critic is weaker than an independent one (F1-4 [Marr:A]); F2-14 reports that the field may decide what counts as new [Marr:C], which the text already declines. The consequence of item 3(c) applies: a repertoire read at a setting, and so (New), can rarely be certified for a machine (E2-11 [Marr:C]), and the option makes the setting a further thing the record must show.

12. **R4.10, option B: the research treats open constraints as central.** The text says that a question whose constraints are still open is not represented as a content and its finding is not claimed. The stock-take's E2-2 identifies ill-defined problems with problems whose constraints are open [Marr:C], and E2-3 and E2-4 tie problem finding and the weaknesses of machine discovery to formulation [Marr:C], [Marr:A]; so the case the option leaves unrepresented is the central one in the research on problem finding. Part 0's sentence at draft line 35 ("can be found as well as answered, and the semantics represents both") is left as it is, under ruling 11, since it defines a question as its target, scope and query.

13. **R4.13, option A.** Part 0's share of creativity is replaced by the claim that finding a question is a creative act on the same footing as answering one. The stock-take's E2-3 reports that problem finding predicts creativity reliably but weakly in a meta-analysis [Marr:C]; no study measures a share, which agrees with removing the quantity.

14. **R4.12.** The reading found nothing for or against this answer; amendment 4.34 now says how usability is read under an enabling condition, as (CT1) takes it.

15. **Ruling 1's report.** Two recommended options proved impossible to draft soundly as the analysis worded them: R4.9's (item 7), drafted under ruling 4, and R4.11's as first drafted (item 4), repaired under ruling 3. R4.7's needed the reading-wise condition of item 2; R4.3's has the cost of item 1.

16. **Paragraphs of earlier batches that this batch extends.** Amendments 4.03 (on 1.09, draft line 150), 4.10 (on 2.20, draft line 362), 4.28 and 4.29 (on 3.11, draft line 610), 4.36, 4.37, 4.39 and 4.64 (on 3.15, draft line 712), 4.41 to 4.46, 4.62 and 4.63 (on 1.21, draft line 718) and 4.54, 4.55 and 4.65 (on 3.21, draft line 843) change paragraphs that earlier batches wrote, each only by the words its decision needs; the owner reviewing those batches should read the paragraphs in their batch 4 form. Amendment 4.55 renames the carrier of draft line 843 from \(o\) to \(q\).

## 10. What was not checked

- No machine proof of the sufficient condition for inertness was made. The argument in section 4 is by hand and assumes that the added edit composes as the matched edit does; composite edits were not searched. The search of `b4r_inert_sufficient.py` covers one binary target port and one binary model port, single edits, one or two boundaries, the identity port map and anchors that expose their port; a counterexample with partly exposed anchors, other port maps, assembly background, composite edits or larger domains is not excluded.
- The pair-valued encoding of Derivation 5 was checked for three contracts of one target, with recodings searched among the 48 bijections of ports and values of that target; the claim that no recoding carries a contract onto one that adds a pair of a new kind is argued, not searched, in general.
- The case of an empty repertoire under R4.8 (section 9, item 3) is not settled by any amendment and was not tested.
- `b4r_reasoner_repaired.py` and `b4d_reasoner_amended.py` encode hand-built records, not a search over histories: they read the provenance clauses in order and the completion rule over stated inputs, but do not model populations, retention conditions, tracking or (R)'s other conditions. Which conjunct of (EK) reads which institutional organization is modelled only for the one reading the text supports.
- Draft line 825 (Derivation 8) lists the declared inputs it transports with "among them"; the inputs this batch declares, the two judgments of ruling 3 included, are carried by that phrase and are not named there, and no sentence says of the two judgments, as draft line 362 says of the restatement judgment, that a judgment which tells recoded candidates apart is not the judgment.
- Batch 3's episode scripts were not re-run; this batch changes only the judgments, the route hypothesis, the carrier's letter and the step to (EK) in Derivation 10, not its transports or contracts.
- Parts that batches 1 to 3 repaired were not re-checked except where an amended paragraph of this batch reads them (draft lines 127, 150, 248, 334 to 350, 362, 610, 712, 714, 718 and 843).
- The kernel, the harness and the test suite were not run, batch 1's long script `b1r2_roles_pure_edits.py` was not run, and no web or literature service was used. The analysis scripts of this batch (`b4_padding_inert.py`, `b4_reasoner_cases.py`), the drafter's scripts, the sceptic's scripts and the repair round's scripts were all run at the end of the repair round, and each exits 0; the sceptic's `sk_b4_text_checks.py` reads the sceptic's own candidate draft, so its claims describe the amendments before the repair.

## 11. Repair round

The sceptic's verdicts are in `04_verdicts.md`; the rulings on the choices the sceptic left open are rulings 1 to 11 of batch 4 in the ledger, section 8. Each objection was re-derived and the sceptic's scripts were run before a change was made; every objection was found right. The candidate draft built after the round is `.superpowers/audit/2026-12-10-revision/revision/batch_4/candidate/cfs_revision_draft.md`; no line moved, so every draft line number in this file is unchanged.

| Amendment | What the sceptic faulted | What was done | Why, in one sentence |
|---|---|---|---|
| 4.04 | A port factor held fixed had no way to be marked as background. | corrected | Under ruling 9 a factor held fixed is marked by declaring its component, or the component assigning its port, background, and an unassigned port by a contract that admits no change to it, with no new marking. |
| 4.13 | "The parts of the response that take those roles" was undefined. | corrected | Under ruling 10 the map sends the parts of the objection that carry its four elements to distinct parts of the response, the dependence runs from the part that receives the connection, and the word "roles" is not used for them. |
| 4.18 | "Shared origin changes no verdict" contradicted draft line 538. | corrected | Under ruling 8 the clause is withdrawn and the verdicts that read independence of origin are named (draft lines 536, 538 and 311). |
| 4.20 | Deploy kept a conjunct outside the primitives, indices and declared inputs, so Derivation 6 was false. | corrected | Under ruling 3 the integration judgment is a declared input of a deployment claim, the reference to Derivation 6 is removed, and Derivation 6 holds unnarrowed. |
| 4.23 | Its description of inert pairs called two non-inert pairs inert. | corrected | Under ruling 5 the description is a sufficient condition with the matched pair in the contract at the same boundary and the readings equal (the ruling's "answer equal" was shown insufficient by case Q'), and the converse is withdrawn. |
| 4.27 | ProducesVia asked only that the route pass through the carrier. | corrected | Under ruling 10 the route must run through the carrier's representation of the content. |
| 4.29 | It left open the practice's provenance at the lineage where a process prepared the variant without a witnessed episode. | corrected | Under ruling 6 the practice has at the lineage what Part IV's clauses give from the variant's preparation, stated for each case, with the accidental case and its consequence kept. |
| 4.31 | Its "unsettled" clause could never apply. | corrected | Under ruling 4 the five organizations are stated with the boundary declaration, are no further conditions, and the verdict is stated for each of the three cases. |
| 4.32 | "Only by an owned retained realization" was narrower than owned capability. | corrected | Under ruling 10 the group capability is attributed only as owned capability, which draft line 654 defines. |
| 4.38 | The record it listed was read by no verdict. | withdrawn | Under ruling 4(e) the statement of the five belongs to the boundary declaration, which the list already names, and an unstated organization is already missing by draft line 714. |
| 4.39 | It called the list complete while omitting inputs the text names. | corrected | Under ruling 7 the missing inputs are listed, the completeness sentence is withdrawn, and an input another Part names as declared is read by the completion rule. |
| 4.49 | It misstated draft line 582. | corrected | The final presenter's attribution is in the words of draft line 582. |
| 4.51 | "As every representation claim does" was false where a claim omits its class. | corrected | The clause is removed; the representation declares its class and interpretation. |
| 4.53 | Its example of an inert pair had 4.23's fault, and "and so" should be "and with it". | corrected | The examples meet the repaired condition of draft line 572, and "and with it" is written. |
| 4.34 | Nit: how usability is read under an enabling condition. | corrected | Usability under \(\chi\) is read with the retained realization taken at \(\chi\), as (CT1) takes it. |
| 4.40 | Nit: an awkward apposition. | corrected | "For instance where background compatibility fails" is written. |
| 4.54 | Nit: the ground omitted the initial-state components. | corrected | The ground says the initial-state components fix only the starting positions and velocities. |
| 4.55 | Under 4.27's correction the hypothesis had to name the carrier's representation, and \(o\) named both the carrier and (EK)'s obligation. | corrected | The hypothesis is that the route runs through \(q\)'s representation of \(c\), and the carrier is named \(q\). |
| 4.59 | The judgment of a recognized difficulty was in ordinary words only (ruling 3). | new amendment | The judgment is a declared input of a claim that reads a complete critical episode. |
| 4.60 | Draft line 595's third attribution was not tied to ProducesVia. | new amendment | It points at ProducesVia (ruling 10). |
| 4.61 | Draft line 280 spoke of independence without saying which verdict reads it. | new amendment | It points at the shared-origin relation, under which it is read for criticism (ruling 8). |
| 4.62 | The use task and the two judgments were not placed in the dependence order (ruling 3). | new amendment | Deploy and a complete critical episode depend on them. |
| 4.63 | The shared-origin relation had no place in the dependence order (ruling 8). | new amendment | The usability of a receipt and the recovery of a carrier's history from records depend on it. |
| 4.64 | The two judgments were not in the list of declared inputs (ruling 3). | new amendment | They are listed. |
| 4.65 | Derivation 10's step to (EK) read Deploy and a complete episode without their judgments (ruling 3). | new amendment | Both judgments are stated as hypotheses of the step. |
| table of outcomes | C-02, C-06, C-10, A-04, C-01 and N4-07 were marked as closed by amendments that did not close them. | table corrected | Each is now closed by the corrected and new amendments named in section 5. |
| section 9 | It omitted six items and several consequences. | corrected | Items 2, 3, 4, 6, 7, 8, 9 and 11 report them. |

The inputs the search of ruling 7 found, and where each is listed. `b4r_text_checks.py` finds 122 lines of the theory that use the words declared, declare(s), stated, states, specified, supplied or supplies, and gives each a disposition. The inputs of a claim that they name are listed at draft line 712 as follows: the inputs of Part 0 (draft line 45: a probability of truth, a merit function, a measure of worth), last item; the scope and its appropriateness (draft lines 63, 213, 215, 219, 356); the map class and a mechanistic restriction (draft lines 248, 638, 803); the candidate population (draft lines 262, 668, 789); the boundary (draft lines 276, 313, 580, 612, 634, 650, 666); the interpretation (draft lines 299, 803); what a carrier was produced to be (draft line 305); the restatement judgment (draft lines 362, 366, 451, 727); the family of variations (draft line 419); the convention of a declared recoding (draft line 500), new; the contrasts of an active route (draft line 508), new; the responder's resources (draft lines 524, 827); the standing inputs (draft line 532); the shared-origin relation and its grain (draft line 540); the use task and the integration judgment (draft line 549), new; the resource contract (draft lines 580, 664, 699); the judgment of a recognized difficulty (draft line 584), new; the obligations (draft line 595); the input domain of a capability claim (draft line 648), new; the starting configurations of an achievement claim (draft line 656), new. The standard, its metric and the measure over admitted states (draft lines 303, 386, 396, 453, 463, 496) are listed at draft line 714; the grain, boundary, continuity, contract and setting where they are indices (draft lines 51, 63, 133, 135, 197, 207, 297, 317, 323, 354, 532, 544, 551, 666, 793 to 797, 854) at draft line 716. The normative relation (draft lines 71, 614, 626) is a primitive. Declared background, boundary conditions and supplied component relations (draft lines 57, 111, 115, 125 to 129, 144, 197, 246, 252, 330, 336, 342, 378, 731, 756 to 773, 785, 863, 878) are data of an organization, missing where unsupplied by draft line 714. The explanatory contents and challenges of draft line 687 are not listed (section 9, item 9). The other lines use the words for the text's own statements, for physical states, for the Declared clause of provenance, or for Derivation 10's own declarations.

What could not be repaired, and why. Nothing faulted by the sceptic is left unrepaired. These points remain open and go to the owner with no later batch:

- Under ruling 5, a constructed question that differs from every prior contract only in its inquiry obligations or only in its target coupling meets no clause of the substantive test, although clause 4 names them (section 9, item 2). Repairing it would change the answer recorded for R4.7 or the clauses, which ruling 5 leaves as they are.
- Under ruling 5, where the repertoire holds no contract-content the test of draft line 565 is met with nothing to compare, and the last sentence of draft line 572 names a prior that the test does not read (section 9, item 3). No recorded answer covers a prior outside the repertoire.
- Ruling 5's wording ("the answer equal") was not sufficient; the repaired sentence requires equal readings instead (section 9, item 2). The owner may wish to confirm the stronger condition.
- The sufficient condition for inertness rests on a hand argument and small searches with single edits only (section 10).
- Draft line 687's independently specified classes are not listed among the declared inputs, and draft line 714's list of the kinds of verdict that the completion rule reaches is not changed (section 9, item 9); both are for the final check.
- The consequences of the answers left to the recommendation that section 9 reports (items 1, 3, 5, 6, 7, 8, 11 and 12) are consequences, not faults, and the owner may reverse any of those answers.
