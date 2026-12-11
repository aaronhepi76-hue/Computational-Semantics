---
title: "CFS revision, batch 1 (the base): amendments"
created: 2026-12-11
status: draft
method: "LLM-assisted. One research agent wrote the amendments from the analysis of the batch and the answers recorded in the ledger, checked by script that each applies to the draft as it stood, and re-checked the derivations and attacks the batch touches against the amended text. It did not run the kernel or the test suite, and its finite-case scripts search small organizations only, so they are evidence and not proofs. A sceptic then judged every amendment; the verdicts are in 04_verdicts.md. If the sceptic faulted an amendment, one repair round followed, and the last section of this file records it. A second, narrow correction of the role definitions followed the re-check of that round and is recorded at the end of the last section. The repository owner has not approved any amendment."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
analysis: "semantics/spec/05_revision/batch_1/01_analysis.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 1 (the base): amendments

Nothing in this file edits the later text or the baseline, and no amendment is approved until the owner says so.

## 1. What this file is

An amendment replaces whole lines of the draft (here the later text from its line 13 to its line 882, since no batch has run before this one), inserts lines after a named line, or deletes lines; it gives the exact old and new text, the findings it answers, and either the question whose recorded answer it carries out or the word "wording" where it does not change what the theory claims. The script `scripts/build_revision_draft.py` builds the draft by applying the amendments of section 3, in order, to the draft as it then stands, and it refuses any amendment whose old text does not occur exactly once. The candidate draft of this batch is built with `python3 scripts/build_revision_draft.py --later semantics/claude_fable_semantics_later_text.md --amendments semantics/spec/05_revision/batch_1/03_amendments.md --out .superpowers/audit/2026-12-10-revision/revision/batch_1/candidate --date 2026-12-11`, and "Draft line N" in this file is line N of `.superpowers/audit/2026-12-10-revision/revision/batch_1/candidate/cfs_revision_draft.md`.

## 2. Summary

| Amendment | Kind | Later lines | Findings | Decision | What changes, in one sentence |
|---|---|---|---|---|---|
| 1.01 | replace | 33 | C-03 | wording | Part 0 states the kind criterion as the body's five clauses (response, replacement and port-setting under one correspondence of changes, ports and values) instead of response alone. |
| 1.02 | replace | 59 | A-01 | R1.4 | Grievance 1 claims that fidelity finds every separating change; under the recorded answer that holds only where declared background makes no difference to the components compared, so the claim is scoped. |
| 1.03 | replace | 61 | C-03 | wording | Grievance 2 restates the kind criterion; it now names what the body's five clauses read, so that separate means failing one of them. |
| 1.04 | replace | 123 | A-13 | wording | Defines setting a port to a target set, a proper subset of the port's domain (the replaced component's relation becomes the cylinder on that port), so that deleting a component sets no port, and the word port-setting, which clause 4 of the kind relation and the correspondences use undefined. |
| 1.05 | replace | 129 | A-14 | wording | States that both background sets are disjoint from the active components, so that removing an active component in Part VI always removes it. |
| 1.06 | replace | 137 | D-12 | R1.1 | Every pair a role comparison reads, the unedited pair at its boundary included, must be in the contract; a comparison with a missing pair establishes nothing. |
| 1.07 | replace | 139 | A-09 | wording | The edit the first downstream test uses must set u alone and replace only the components that assign the ports it sets, as the definition of input already requires; an edit that also sets w, or also changes another rule, does not make an independent w downstream. |
| 1.08 | replace | 146 | A-09 | R1.2 | The masker may set any ports other than u and w, so no port need be known in advance to mask, and a dependence no supplied comparison shows is absent only when the contract holds every set of the other ports at every combination of single values, for every value of u, by edits that replace only the components that assign the ports they set; otherwise it is unknown. |
| 1.09 | insert_after | 150 | A-09 | R1.3 | Adds one rule for a role built from parts some of which are unknown (settled where every way of settling them agrees, unknown otherwise), says that a part whose comparison the contract does not supply is unknown and which parts the second downstream condition has (the pairs whose edit sets w alone, replacing only the components that assign the ports it sets), and applies the rule to downstream, output and observation. |
| 1.10 | replace | 158 | A-13 | wording | A correspondence acts on edits and on boundaries by one-to-one maps and preserves port-setting edits in both directions, so that its inverse is again a correspondence, as later lines 158 and 170 require. |
| 1.11 | replace | 330 | A-11 | wording | Restores a ground for the sentence on parts that do no work: the conditions read the model only through the two restrictions, so a part outside the active set and both background sets is evaluated by no check. |
| 1.12 | replace | 332 | A-10, D-06 | wording | Says in the statement of component fidelity that the anchor side includes the target's subnetwork background and that the model side is projected onto the ports of U. |
| 1.13 | replace | 334 | A-10 | wording | Projects the right side of (F1) onto the ports of U, so that the two sides lie in one space when subnetwork background reaches further ports. |
| 1.14 | replace | 336 | A-10, D-06 | wording | States the single-component case as the one join rule of Part II with its projection. |
| 1.15 | replace | 338 | N1-01 | wording | Names the ports of the assembled organization, on which global fidelity compares the two sides. |
| 1.16 | replace | 340 | N1-01 | wording | Projects the target side of (F2) onto the ports of the assembled organization, so that a model port outside every active and background component does not put the two sides in different spaces. |
| 1.17 | replace | 342 | A-01 | R1.4 | Limits the claim that (F1) gives each component its anchor's signature to components on which declared background makes no difference, and defines that phrase and its model-side half. |
| 1.18 | replace | 378 | A-01 | R1.4 | Limits the argument that a same-kind anchoring condition is redundant or unevaluable to components on which declared background makes no difference, and says it is not claimed elsewhere. |
| 1.19 | replace | 407 | A-07 | wording | Part VI's restriction keeps both background sets in the roles Part II gives them, so that the support verdict at the full active set is the account verdict; it does not borrow Part II's subnetwork notation, and the paragraph, which fixes the restriction, does not call it declared. |
| 1.20 | replace | 410 | A-07 | wording | Writes the support condition (S) as Account evaluated on E with W as the active set, in place of Part II's subnetwork restriction E\|W. |
| 1.21 | replace | 718 | D-12 | R1.1 | The dependence order says that roles depend on the contract whose pairs their comparisons read. |
| 1.22 | replace | 731 | A-01, A-02 | R1.4 | Attack C refutes Derivations 1 and 2 only with a case inside their claim, so the case must concern components on which declared background makes no difference. |
| 1.23 | replace | 754 | A-10 | wording | Derivation 1's display restates (F1), so its model side takes the same projection onto the ports of U. |
| 1.24 | replace | 756 | A-01 | R1.4 | The left-hand side is a component's signature only where declared background makes no difference to it, so the singleton sentence says so. |
| 1.25 | replace | 758 | A-01 | R1.4 | Scopes the short statement of the corollary to components on which declared background makes no difference. |
| 1.26 | replace | 764 | A-13 | wording | Hypothesis 3 asks the translation to be one-to-one on the edits and boundaries of C and to preserve replacement and port-setting edits in both directions, as the kind relation's clauses 3 and 4 and the correspondences of Part II require. |
| 1.27 | replace | amendment 1.26 | A-01 | R1.4 | Adds a fourth hypothesis to the corollary: declared background makes no difference to k. |
| 1.28 | replace | 766 | A-01 | R1.4 | Gives the reason for the fourth hypothesis beside the reasons for the other three. |
| 1.29 | replace | 768 | A-01 | R1.4 | Scopes the claim that eliminating the word kind loses no case to components on which declared background makes no difference. |
| 1.30 | replace | 772 | A-02 | wording | Adds to Derivation 2's kind conclusion the hypotheses Derivation 1 needs and Derivation 2 omitted: value bijections, replacement alignment and port-setting alignment. |
| 1.31 | replace | amendment 1.30 | A-02 | R1.4 | Adds to Derivation 2's kind conclusion the hypothesis that declared background makes no difference to the corresponding components on the model side; the anchor side needs none, since both candidates read one anchor. |
| 1.32 | replace | 774 | A-02 | R1.4 | The proof reads each component's signature off Derivation 1's display under the model-side hypothesis and says that the added alignment and value conditions supply the remaining clauses of the kind relation. |
| 1.33 | replace | 834 | D-07 | wording | Says that the target layer declares none of the initial-state components as background, so they do not enter the anchors' checks. |
| 1.34 | replace | 840 | B-01 | R1.5 | The extended contract is the exchange-closed part of the in-line edits: its stated exclusions also list the in-line edits whose counterparts, with the two things exchanged, would leave the line, and they bind that contract only. |
| 1.35 | replace | amendment 1.34 | D-07 | wording | Says that the model's initial-state components are assembly background, as inputs are, so that declared background makes no difference to the persistence components and Derivation 1 applies to them. |
| 1.36 | replace | 712 | A-07 | wording | The list of declared inputs does not name a restriction operation for Part VI, which its own paragraph fixes; the family of variations stays. |
| 1.37 | replace | 866 | N1-01 | wording | The composite's (F2) in Derivation 11 takes the projection onto the ports of the assembled organization, as (F2) does. |
| 1.38 | replace | 871 | A-10 | wording | The display of (F1) for the first transport in Derivation 11 takes the projection onto the ports of V, as (F1) does. |
| 1.39 | replace | 875 | A-10 | wording | The display of (F1) for the second transport in Derivation 11 takes the projection onto the ports of U, as (F1) does. |
| 1.40 | replace | amendment 1.35 | A-13 | wording | Derivation 10's transport translates a displacement or velocity edit after the first step into a change of the persistence component's rule, since setting the port would replace the whole component. |
| 1.41 | replace | 140 | A-09 | R1.6 | The edit the second downstream condition reads must set w alone and replace only the components that assign the ports it sets, as the edit of the first test must for u; an edit that sets w and also changes another rule, or also sets a port upstream of u, does not make a genuinely downstream w not downstream. |
| 1.42 | replace | 142 | A-09 | R1.2 | In the masking comparison the edit on u is the edit of the first test, and the masker, the edit on u and their composite each replace only the components that assign the ports they set, the masker setting neither u nor w; a masker that also changes a rule no longer makes an independent w downstream. |

## 3. The amendments

### Amendment 1.01

- kind: replace
- later lines: 33
- findings: C-03
- decision: wording
- reason: Part 0 states the kind criterion as the body's five clauses (response, replacement and port-setting under one correspondence of changes, ports and values) instead of response alone.

OLD
~~~text
An explanation is a **question-relevant organization of dependencies**, held to a target by a **transport** that is checked only by **what changes when things are changed**. The definition never asks whether a piece of the explanation "is the same kind of thing" as a piece of the world. That question has no independent content: at any level of detail, a *kind* is nothing over and above how a component responds to the changes that level admits. Two components no admitted change can separate are one kind at that level, whatever labels anyone attaches to them (Part II, Derivation 1). Under the exposure, background, and scope conditions of Derivation 11, organizations and the faithful transports between them form a category: a faithful model of a faithful model is a faithful model.
~~~

NEW
~~~text
An explanation is a **question-relevant organization of dependencies**, held to a target by a **transport** that is checked only by **what changes when things are changed**. The definition never asks whether a piece of the explanation "is the same kind of thing" as a piece of the world. That question has no independent content: at any level of detail, a *kind* is nothing over and above how a component responds to the changes that level admits, which of them replace it, and which set its ports to what values. Two components no admitted change can separate in these respects, under one correspondence of the changes and of the components' ports and values, are one kind at that level, whatever labels anyone attaches to them (Part II, Derivation 1). Under the exposure, background, and scope conditions of Derivation 11, organizations and the faithful transports between them form a category: a faithful model of a faithful model is a faithful model.
~~~

### Amendment 1.02

- kind: replace
- later lines: 59
- findings: A-01
- decision: R1.4
- derivations: 1, Attack C
- reason: Grievance 1 claims that fidelity finds every separating change; under the recorded answer that holds only where declared background makes no difference to the components compared, so the claim is scoped.

OLD
~~~text
**1. "Without declared kinds you cannot tell a cause from a correlation."** You can, and only this way. A correlation has no component that responds to an intervention on its supposed input; a cause does. That is a difference in edit-response, which is what the semantics checks (Part II, "Kinds are edit-signatures"). A declared label adds no discriminating power: where a separating change exists, fidelity finds it; where none exists, the label asserts a distinction the level does not contain.
~~~

NEW
~~~text
**1. "Without declared kinds you cannot tell a cause from a correlation."** You can, and only this way. A correlation has no component that responds to an intervention on its supposed input; a cause does. That is a difference in edit-response, which is what the semantics checks (Part II, "Kinds are edit-signatures"). A declared label adds no discriminating power: where a separating change exists, fidelity finds it wherever declared background makes no difference to the components compared (Part V, Derivation 1); where none exists, the label asserts a distinction the level does not contain.
~~~

### Amendment 1.03

- kind: replace
- later lines: 61
- findings: C-03
- decision: wording
- reason: Grievance 2 restates the kind criterion; it now names what the body's five clauses read, so that separate means failing one of them.

OLD
~~~text
**2. "So this is operationalism: a thing is what you can do to it."** A *kind* is what a level's admitted changes can distinguish. A *content* is a whole organization, which can contain components that no change at that level separates, and then they are one kind *at that level*, which is correct rather than a loss. At a finer level with more admitted changes they may separate. Every kind-claim is indexed to its level. That is scoping, not operationalism.
~~~

NEW
~~~text
**2. "So this is operationalism: a thing is what you can do to it."** A *kind* is what a level's admitted changes can distinguish: how a component responds to them, which of them replace it, and which set its ports to what values (Part II). A *content* is a whole organization, which can contain components that no change at that level separates, and then they are one kind *at that level*, which is correct rather than a loss. At a finer level with more admitted changes they may separate. Every kind-claim is indexed to its level. That is scoping, not operationalism.
~~~

### Amendment 1.04

- kind: replace
- later lines: 123
- findings: A-13
- decision: wording
- derivations: 1, 2, 10
- reason: Defines setting a port to a target set, a proper subset of the port's domain (the replaced component's relation becomes the cylinder on that port), so that a deletion sets no port, and the word port-setting, which clause 4 of the kind relation and the correspondences use undefined.

OLD
~~~text
For a subnetwork \(K\subseteq J\), \(\operatorname{Sol}_K(a,b)\) is defined in the same way on the ports of \(K\) alone. Taken over all subnetworks, these sets form the organization's **solution presheaf**: each \(K\) is assigned \(\operatorname{Sol}_K(a,b)\), and when \(K\subseteq K'\), projecting a solution of \(K'\) onto the ports of \(K\) gives a solution of \(K\). (O) is its value on the whole, the limit of the component relations: the valuations that every component accepts at once. A deleted component imposes the full relation on its ports. An edit that sets a port replaces the component assigning that port; it does not add an equation beside an incompatible one. A changed rule is a changed component.
~~~

NEW
~~~text
For a subnetwork \(K\subseteq J\), \(\operatorname{Sol}_K(a,b)\) is defined in the same way on the ports of \(K\) alone. Taken over all subnetworks, these sets form the organization's **solution presheaf**: each \(K\) is assigned \(\operatorname{Sol}_K(a,b)\), and when \(K\subseteq K'\), projecting a solution of \(K'\) onto the ports of \(K\) gives a solution of \(K\). (O) is its value on the whole, the limit of the component relations: the valuations that every component accepts at once. A deleted component imposes the full relation on its ports. An edit **sets** a port \(v\) to a **target set**, a proper subset \(S_v\) of \(X_v\), when it replaces the component assigning \(v\) by the relation \(\{z:z_v\in S_v\}\) on that component's footprint, which constrains \(v\) alone; it does not add an equation beside an incompatible one. Deleting a component therefore sets no port. An edit that sets some port is **port-setting**. A changed rule is a changed component.
~~~

### Amendment 1.05

- kind: replace
- later lines: 129
- findings: A-14
- decision: wording
- reason: States that both background sets are disjoint from the active components, so that removing an active component in Part VI always removes it.

OLD
~~~text
\(\mathcal G_D=(G_D^{\mathrm{sub}},G_D^{\mathrm{asm}})\) partitions a declared set of background components. **Subnetwork background** consists of constraints included whenever a subnetwork is evaluated. **Assembly background** consists of context, input, readout, or institutional components included only when an assembled candidate is evaluated. The two sets are disjoint and fixed before assessment.
~~~

NEW
~~~text
\(\mathcal G_D=(G_D^{\mathrm{sub}},G_D^{\mathrm{asm}})\) partitions a declared set of background components. **Subnetwork background** consists of constraints included whenever a subnetwork is evaluated. **Assembly background** consists of context, input, readout, or institutional components included only when an assembled candidate is evaluated. The two sets are disjoint from each other and from the active components, and fixed before assessment.
~~~

### Amendment 1.06

- kind: replace
- later lines: 137
- findings: D-12
- decision: R1.1
- derivations: Part VII production and direction
- reason: Every pair a role comparison reads, the unedited pair at its boundary included, must be in the contract; a comparison with a missing pair establishes nothing.

OLD
~~~text
Direction is read from what moves under intervention. Port \(w\) is **downstream** of port \(u\) on a contract \(C\) when two things hold:
~~~

NEW
~~~text
Direction is read from what moves under intervention. Each comparison below sets an edited pair beside another pair at the same boundary, the unedited pair \((1,b)\) or the pair of a masking edit; both pairs must be in \(C\), and a comparison one of whose pairs \(C\) lacks is not supplied and establishes nothing. Port \(w\) is **downstream** of port \(u\) on a contract \(C\) when two things hold:
~~~

### Amendment 1.07

- kind: replace
- later lines: 139
- findings: A-09
- decision: wording
- derivations: Part VII production and direction
- reason: The edit the first downstream test uses must set u alone and replace only the component that assigns it, as the definition of input already requires; an edit that also sets w, or also changes another component's rule, does not make an independent w downstream.

OLD
~~~text
- some edit \(a_u\) in \(C\) that sets \(u\) changes the values \(w\) takes, \(\operatorname{proj}_w\operatorname{Sol}_D(a_u,b)\neq\operatorname{proj}_w\operatorname{Sol}_D(1,b)\); and
~~~

NEW
~~~text
- some edit \(a_u\) in \(C\) that sets \(u\) alone, replacing only the components that assign the ports it sets, changes the values \(w\) takes, \(\operatorname{proj}_w\operatorname{Sol}_D(a_u,b)\neq\operatorname{proj}_w\operatorname{Sol}_D(1,b)\); and
~~~

### Amendment 1.08

- kind: replace
- later lines: 146
- findings: A-09
- decision: R1.2
- derivations: Part VII production and direction
- reason: The masker may set any ports other than u and w, so no port need be known in advance to mask (amendment 1.42 requires it to replace only the components that assign the ports it sets), and a dependence no supplied comparison shows is absent only when the contract holds every set of the other ports at every combination of single values, for every value of u, by edits that replace only the components that assign the ports they set; otherwise it is unknown.

OLD
~~~text
A boundary condition that fixes the masker may play the role of \(a_m\) when the contract admits both comparisons and the boundary itself is not chosen after seeing the answer. Masking requires a genuine port-setting intervention or a declared fixed boundary, not observational selection on a downstream collider. Where the contract supplies no such comparison, the masked role is unknown rather than absent.
~~~

NEW
~~~text
A boundary condition that fixes the masker may play the role of \(a_m\) when the contract admits both comparisons and the boundary itself is not chosen after seeing the answer. Masking requires a genuine port-setting intervention or a declared fixed boundary, not observational selection on a downstream collider. Since \(a_m\) may set any ports other than \(u\) and \(w\), no port need be known in advance to mask. Where no comparison \(C\) supplies shows that the values \(w\) takes depend on \(u\), the dependence is absent if those comparisons exhaust the ways of holding the other ports: for every set of ports other than \(u\) and \(w\), the empty set included, every choice of a single value for each of them and every value \(x\) of \(u\), \(C\) contains, at one boundary, both an edit that sets exactly those ports to those values (the identity, for the empty set) and its composite with an edit that sets \(u\) alone to \(\{x\}\), each of these edits replacing only the components that assign the ports it sets. Otherwise the dependence is unknown rather than absent.
~~~

### Amendment 1.09

- kind: insert_after
- later lines: 150
- findings: A-09
- decision: R1.3
- derivations: Part VII production and direction
- reason: Adds one rule for a role built from parts some of which are unknown (settled where every way of settling them agrees, unknown otherwise), says which pairs are the parts of the second downstream condition, in the words amendment 1.41 gives that condition, and which of them are unknown, and applies the rule to downstream, output and observation; it answers the analysis's unchecked item (a).

ANCHOR
~~~text
A port \(v\) is an **observation** of \(u\) when it is downstream of \(u\) and \(A\) contains an edit that alters the relation reporting \(v\) without altering \(u\): change only the reading, and the reported part stays as it was. The direction of an organization is a consequence of which edits it admits and how its solutions move under them, not a stipulation about which way an equation is read.
~~~

NEW
~~~text
A role built from parts, some of them unknown, is settled wherever every way of settling the unknown parts gives the same verdict, and is unknown otherwise. A part of a role whose comparison \(C\) does not supply is unknown. In the second condition of downstream, each pair \((a,b)\) of \(C\) whose edit sets \(w\) alone, replacing only the components that assign the ports it sets, is a part, which holds where \(\operatorname{proj}_u\operatorname{Sol}_D(a,b)=\operatorname{proj}_u\operatorname{Sol}_D(1,b)\), fails where they differ, and is unknown where \(C\) lacks \((1,b)\); the condition fails where \(C\) has no such pair or one of its parts fails, holds where it has one and all of them hold, and is unknown otherwise. Downstream is the conjunction of the dependence and its second condition, and output and observation are conjunctions that include the downstream roles they need, so each of them fails where one of its parts fails, holds where all its parts hold, and is unknown otherwise.
~~~

### Amendment 1.10

- kind: replace
- later lines: 158
- findings: A-13
- decision: wording
- derivations: 1, 2, 10
- reason: A correspondence acts on edits and on boundaries by one-to-one maps and preserves port-setting edits in both directions, so that its inverse is again a correspondence, as the inverses of later line 158 and the symmetry of kinds at later line 170 require.

OLD
~~~text
Signatures are compared through a relabelling that disturbs nothing else the contracts record. A **correspondence** between contracts \(C\) and \(C'\), of the same or different organizations, is a one-to-one map \(\alpha\) from \(C\) onto \(C'\), acting on edits and boundaries separately, that sends the identity edit to the identity edit, respects composition (two edits compose exactly when their images do, and the composite goes to the composite of the images), and sends port-setting edits to port-setting edits. Correspondences used as isomorphisms have inverses; their composition is the correspondence composed in the obvious order.
~~~

NEW
~~~text
Signatures are compared through a relabelling that disturbs nothing else the contracts record. A **correspondence** between contracts \(C\) and \(C'\), of the same or different organizations, is a one-to-one map \(\alpha\) from \(C\) onto \(C'\), acting on edits and boundaries separately by one-to-one maps, that sends the identity edit to the identity edit, respects composition (two edits compose exactly when their images do, and the composite goes to the composite of the images), and sends an edit to a port-setting edit exactly when the edit is itself port-setting. Correspondences used as isomorphisms have inverses; their composition is the correspondence composed in the obvious order.
~~~

### Amendment 1.11

- kind: replace
- later lines: 330
- findings: A-11
- decision: wording
- reason: Restores a ground for the sentence on parts that do no work: the conditions read the model only through the two restrictions, so a part outside the active set and both background sets is evaluated by no check.

OLD
~~~text
An explanatory candidate for question \(p\) is an organization \(E\), a transport \(t=(\pi,\tau,\sigma,\lambda,(\phi_k)_k)\) from \(D\) to \(E\), and an identified set \(\Gamma\) of active commitments in \(E\). Subnetwork evaluation \(E|U\) includes subnetwork background; assembled evaluation \(E|\langle\Gamma\rangle\) includes subnetwork and assembly background (Part II). Write \(\mathcal E=(E,p,t,\Gamma)\). It satisfies \(\operatorname{Account}(\mathcal E)\), also written \(\operatorname{Account}(E,p,t,\Gamma)\), exactly when the following five conditions hold, each a condition on supplied relations under the changes in \(C\). An error in a part that does no work does not count against the account (Part I).
~~~

NEW
~~~text
An explanatory candidate for question \(p\) is an organization \(E\), a transport \(t=(\pi,\tau,\sigma,\lambda,(\phi_k)_k)\) from \(D\) to \(E\), and an identified set \(\Gamma\) of active commitments in \(E\). Subnetwork evaluation \(E|U\) includes subnetwork background; assembled evaluation \(E|\langle\Gamma\rangle\) includes subnetwork and assembly background (Part II). Write \(\mathcal E=(E,p,t,\Gamma)\). It satisfies \(\operatorname{Account}(\mathcal E)\), also written \(\operatorname{Account}(E,p,t,\Gamma)\), exactly when the following five conditions hold, each a condition on supplied relations under the changes in \(C\). The conditions evaluate \(E\) only through \(E|U\) and \(E|\langle\Gamma\rangle\), so an error in a part that does no work, outside \(\Gamma\) and both background sets, does not count against the account (Part I).
~~~

### Amendment 1.12

- kind: replace
- later lines: 332
- findings: A-10, D-06
- decision: wording
- derivations: 1, 2, 11
- reason: Says in the statement of component fidelity that the anchor side includes the target's subnetwork background and that the model side is projected onto the ports of U.

OLD
~~~text
**Component fidelity.** For every nonempty set \(U\) of active components and every \((a,b)\in C\), the relation obtained by imposing the constraints of their anchors together, projecting onto the anchors' exposed ports and translating by \(\phi_U\) equals the joint relation of \(U\) under the translated edit:
~~~

NEW
~~~text
**Component fidelity.** For every nonempty set \(U\) of active components and every \((a,b)\in C\), the relation obtained by imposing the constraints of their anchors together with the target's subnetwork background, projecting onto the anchors' exposed ports and translating by \(\phi_U\) equals the joint relation of \(U\) under the translated edit, taken with the model's subnetwork background and projected onto the ports \(V_U\) of \(U\):
~~~

### Amendment 1.13

- kind: replace
- later lines: 334
- findings: A-10
- decision: wording
- derivations: 1, 2, 11
- reason: Projects the right side of (F1) onto the ports of U, so that the two sides lie in one space when subnetwork background reaches further ports.

OLD
~~~text
\phi_U\bigl[\operatorname{proj}_{\partial\lambda(U)}\operatorname{Sol}_{\lambda(U)}(a,b)\bigr]=\operatorname{Sol}_{E|U}(\tau(a),\sigma(b)). \tag{F1}
~~~

NEW
~~~text
\phi_U\bigl[\operatorname{proj}_{\partial\lambda(U)}\operatorname{Sol}_{\lambda(U)}(a,b)\bigr]=\operatorname{proj}_{V_U}\operatorname{Sol}_{E|U}(\tau(a),\sigma(b)). \tag{F1}
~~~

### Amendment 1.14

- kind: replace
- later lines: 336
- findings: A-10, D-06
- decision: wording
- derivations: 1
- reason: States the single-component case as the one join rule of Part II with its projection.

OLD
~~~text
For a single component \(k\), the right-hand side is its own relation together with any declared subnetwork background that constrains it. Background cannot be used selectively to make singleton and group checks agree.
~~~

NEW
~~~text
For a single component \(k\), the right-hand side is its own relation together with the declared subnetwork background, projected onto \(V_k\). Background cannot be used selectively to make singleton and group checks agree.
~~~

### Amendment 1.15

- kind: replace
- later lines: 338
- findings: N1-01
- decision: wording
- derivations: 2, 11
- reason: Names the ports of the assembled organization, on which global fidelity compares the two sides.

OLD
~~~text
**Global fidelity.** The assembled active organization agrees:
~~~

NEW
~~~text
**Global fidelity.** The assembled active organization agrees on its own ports, written \(V_{\langle\Gamma\rangle}\), those of \(\Gamma\) and of both background sets:
~~~

### Amendment 1.16

- kind: replace
- later lines: 340
- findings: N1-01
- decision: wording
- derivations: 2, 11
- reason: Projects the target side of (F2) onto the ports of the assembled organization, so that a model port outside every active and background component does not put the two sides in different spaces.

OLD
~~~text
\pi[\operatorname{Sol}_D(a,b)]=\operatorname{Sol}_{E|\langle\Gamma\rangle}(\tau(a),\sigma(b)),\qquad \tau(1)=1,\quad \tau(a_2a_1)=\tau(a_2)\tau(a_1). \tag{F2}
~~~

NEW
~~~text
\operatorname{proj}_{V_{\langle\Gamma\rangle}}\pi[\operatorname{Sol}_D(a,b)]=\operatorname{Sol}_{E|\langle\Gamma\rangle}(\tau(a),\sigma(b)),\qquad \tau(1)=1,\quad \tau(a_2a_1)=\tau(a_2)\tau(a_1). \tag{F2}
~~~

### Amendment 1.17

- kind: replace
- later lines: 342
- findings: A-01
- decision: R1.4
- derivations: 1, 2, 10, Attack C
- reason: Limits the claim that (F1) gives each component its anchor's signature to components on which declared background makes no difference, and defines that phrase and its model-side half, which Derivation 2 uses.

OLD
~~~text
(F1) prevents an assembled match from hiding a wrong decomposition and, because it ranges over every grouping of the active components, it prevents a group of locally correct pieces from hiding a constraint they share. (F2) checks the whole target, including any part of it that no component is anchored to. Together they are fidelity at every level the contract reaches. In the terms of Part II, (F1) says that the translations carry the target's solution presheaf, read through the anchors, onto the model's. By (K), (F1) entails that every active component has the signature of its anchor, translated by \(\phi_k\); the further conditions under which this is kind correspondence are stated in Derivation 1.
~~~

NEW
~~~text
(F1) prevents an assembled match from hiding a wrong decomposition and, because it ranges over every grouping of the active components, it prevents a group of locally correct pieces from hiding a constraint they share. (F2) checks the whole target, including any part of it that no component is anchored to. Together they are fidelity at every level the contract reaches. In the terms of Part II, (F1) says that the translations carry the target's solution presheaf, read through the anchors, onto the model's. By (K), (F1) entails that every active component \(k\) on which declared background **makes no difference** has the signature of its anchor, translated by \(\phi_k\). Background makes no difference to \(k\) **on the model side** when, at every pair of \(C\), joining the declared subnetwork background of \(E\) leaves \(k\)'s relation at the translated pair unchanged once projected onto \(V_k\); it makes no difference to \(k\) when, in addition, joining that of \(D\) leaves the joint solutions of \(k\)'s anchors unchanged once projected onto their exposed ports; where it makes a difference, (F1) equates relations joined with background, not signatures. The further conditions under which this is kind correspondence are stated in Derivation 1.
~~~

### Amendment 1.18

- kind: replace
- later lines: 378
- findings: A-01
- decision: R1.4
- derivations: 1, Attack C
- reason: Limits the argument that a same-kind anchoring condition is redundant or unevaluable to components on which declared background makes no difference, and says it is not claimed elsewhere.

OLD
~~~text
A separate condition, "each component of \(E\) must be tied to a component of \(D\) *of the same kind*", would be either redundant or unevaluable. Where \(C\) contains a change separating two kinds, (F1) already fails for a component anchored to the wrong one. Where it does not, the two are one kind on \(C\) by (K), and the condition would be asserting a distinction that \(C\) does not contain. There is no third case. Derivation 1 states the bijectivity and alignment conditions under which this inference is exact.
~~~

NEW
~~~text
A separate condition, "each component of \(E\) must be tied to a component of \(D\) *of the same kind*", would be either redundant or unevaluable wherever declared background makes no difference to the components it concerns (see (F1)). Where \(C\) contains a change separating two kinds, (F1) already fails for a component anchored to the wrong one. Where it does not, the two are one kind on \(C\) by (K), and the condition would be asserting a distinction that \(C\) does not contain. There is no third case. Derivation 1 states the bijectivity and alignment conditions under which this inference is exact; where background makes a difference, (F1) compares relations joined with it, and the inference is not claimed.
~~~

Amendments 1.19 and 1.20 must be read together: the first states the restriction, the second writes it into (S).

### Amendment 1.19

- kind: replace
- later lines: 407
- findings: A-07
- decision: wording
- derivations: the finite monotone theorem and the block theorem (their subject)
- reason: Part VI's restriction keeps both background sets in the roles Part II gives them, so that the support verdict at the full active set is the account verdict; it does not borrow Part II's subnetwork notation, and, being fixed by the paragraph, the restriction is not called a declared operation.

OLD
~~~text
Fix \(\mathcal E=(E,p,t,\Gamma)\) and a declared restriction operation. For \(W\subseteq\Gamma\), let \(E|W\) retain the commitments in \(W\) with the named background fixed, and let \(t|_W\) be the transport restricted to them. Define
~~~

NEW
~~~text
Fix \(\mathcal E=(E,p,t,\Gamma)\). For \(W\subseteq\Gamma\), let \(t|_W\) be the transport restricted to the commitments in \(W\), and evaluate (E) with \(W\) as the active set and both background sets in the roles Part II gives them, so that the commitments of \(\Gamma\) outside \(W\) enter no check and the evaluation at \(W=\Gamma\) is \(\operatorname{Account}(\mathcal E)\). Define
~~~

### Amendment 1.20

- kind: replace
- later lines: 410
- findings: A-07
- decision: wording
- derivations: the finite monotone theorem and the block theorem (their subject)
- reason: Writes the support condition (S) as Account evaluated on E with W as the active set, in place of Part II's subnetwork restriction E|W.

OLD
~~~text
\mathsf S_{E,p}=\{W\subseteq\Gamma:\operatorname{Account}(E|W,p,t|_W,W)\}. \tag{S}
~~~

NEW
~~~text
\mathsf S_{E,p}=\{W\subseteq\Gamma:\operatorname{Account}(E,p,t|_W,W)\}. \tag{S}
~~~

### Amendment 1.21

- kind: replace
- later lines: 718
- findings: D-12
- decision: R1.1
- reason: The dependence order says that roles depend on the contract whose pairs their comparisons read.

OLD
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O) and the admitted edits. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, provenance and directedness; accuracy, designed error, malfunction and limit depend on (R) and normal conditions. (K1) depends on (E). Deploy depends on (R) and (CT1). Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build. (P) depends on histories and active routes. (EK) depends on (G), (P), (E) and Deploy. (RC), (U1)–(U3) depend on all of the above, usability included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

NEW
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, provenance and directedness; accuracy, designed error, malfunction and limit depend on (R) and normal conditions. (K1) depends on (E). Deploy depends on (R) and (CT1). Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build. (P) depends on histories and active routes. (EK) depends on (G), (P), (E) and Deploy. (RC), (U1)–(U3) depend on all of the above, usability included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

### Amendment 1.22

- kind: replace
- later lines: 731
- findings: A-01, A-02
- decision: R1.4
- derivations: Attack C, 1, 2
- reason: Attack C refutes Derivations 1 and 2 only with a case inside their claim, so the case must concern components on which declared background makes no difference.

OLD
~~~text
**Attack C — Reinstatement of kinds.** A case where a kind-label distinguishes two accounts that share their anchors and that no admitted change distinguishes, and the distinction does explanatory work. This refutes Derivations 1 and 2 and reinstates correspondence as primitive.
~~~

NEW
~~~text
**Attack C — Reinstatement of kinds.** A case where a kind-label distinguishes two accounts that share their anchors, on whose components declared background makes no difference, and that no admitted change distinguishes, and the distinction does explanatory work. This refutes Derivations 1 and 2 and reinstates correspondence as primitive.
~~~

### Amendment 1.23

- kind: replace
- later lines: 754
- findings: A-10
- decision: wording
- derivations: 1
- reason: Derivation 1's display restates (F1), so its model side takes the same projection onto the ports of U.

OLD
~~~text
\{(a,b,\operatorname{Sol}_{E|U}(\tau(a),\sigma(b))):(a,b)\in C\}=\{(a,b,\phi_U[\operatorname{proj}_{\partial\lambda(U)}\operatorname{Sol}_{\lambda(U)}(a,b)]):(a,b)\in C\}.
~~~

NEW
~~~text
\{(a,b,\operatorname{proj}_{V_U}\operatorname{Sol}_{E|U}(\tau(a),\sigma(b))):(a,b)\in C\}=\{(a,b,\phi_U[\operatorname{proj}_{\partial\lambda(U)}\operatorname{Sol}_{\lambda(U)}(a,b)]):(a,b)\in C\}.
~~~

### Amendment 1.24

- kind: replace
- later lines: 756
- findings: A-01
- decision: R1.4
- derivations: 1
- reason: The left-hand side is a component's signature only where declared background makes no difference to it, so the singleton sentence says so.

OLD
~~~text
For a single component \(k\), the left-hand side is its signature, read at the translated pairs. *Proof.* (F1) equates the third coordinates pointwise. The background discipline is the same on both sides by Part II. ∎
~~~

NEW
~~~text
For a single component \(k\) on which declared background makes no difference (Part V), the left-hand side is its signature, read at the translated pairs. *Proof.* (F1) equates the third coordinates pointwise. The background discipline is the same on both sides by Part II. ∎
~~~

### Amendment 1.25

- kind: replace
- later lines: 758
- findings: A-01
- decision: R1.4
- derivations: 1, Attack C
- reason: Scopes the short statement of the corollary to components on which declared background makes no difference.

OLD
~~~text
**Corollary.** A condition "each component must anchor to a component of the same kind" adds nothing to (F1) on any contract. Where the contract separates two kinds, (F1) already distinguishes them; where it does not, they are one kind on that contract.
~~~

NEW
~~~text
**Corollary.** A condition "each component must anchor to a component of the same kind" adds nothing to (F1) on any contract, for components on which declared background makes no difference. Where the contract separates two kinds, (F1) already distinguishes them; where it does not, they are one kind on that contract.
~~~

### Amendment 1.26

- kind: replace
- later lines: 764
- findings: A-13
- decision: wording
- derivations: 1
- reason: Hypothesis 3 asks the translation to act by one-to-one maps on the edits and boundaries of C and to preserve replacement and port-setting edits in both directions, as the kind relation's clauses 3 and 4 and the correspondences of Part II require.

OLD
~~~text
3. the translation of \(C\) is one-to-one onto its image contract and preserves identity, composition, component replacement, and port-setting edits with their corresponding target sets.
~~~

NEW
~~~text
3. the translation of \(C\) is one-to-one onto its image contract, with \(\tau\) and \(\sigma\) one-to-one on the edits and boundaries of \(C\), and preserves, in both directions, identity, composition, component replacement, and port-setting edits with their corresponding target sets.
~~~

### Amendment 1.27

- kind: replace
- later lines: amendment 1.26
- findings: A-01
- decision: R1.4
- derivations: 1, 10, Attack C
- reason: Adds a fourth hypothesis to the corollary: declared background makes no difference to k.

OLD
~~~text
3. the translation of \(C\) is one-to-one onto its image contract, with \(\tau\) and \(\sigma\) one-to-one on the edits and boundaries of \(C\), and preserves, in both directions, identity, composition, component replacement, and port-setting edits with their corresponding target sets.
~~~

NEW
~~~text
3. the translation of \(C\) is one-to-one onto its image contract, with \(\tau\) and \(\sigma\) one-to-one on the edits and boundaries of \(C\), and preserves, in both directions, identity, composition, component replacement, and port-setting edits with their corresponding target sets;
4. declared background makes no difference to \(k\) (Part V).
~~~

### Amendment 1.28

- kind: replace
- later lines: 766
- findings: A-01
- decision: R1.4
- derivations: 1
- reason: Gives the reason for the fourth hypothesis beside the reasons for the other three.

OLD
~~~text
Then (F1) supplies the signature equality and these conditions supply the remaining clauses of (K), so \(k\) and \(j\) are of one kind across that translation. If any of these conditions is absent, the corollary is not claimed: a many-to-one map can preserve an image while lacking the inverse required for kind isomorphism, and a replacement or port-setting mismatch can survive output equality.
~~~

NEW
~~~text
Then (F1) supplies the signature equality and these conditions supply the remaining clauses of (K), so \(k\) and \(j\) are of one kind across that translation. If any of these conditions is absent, the corollary is not claimed: a many-to-one map can preserve an image while lacking the inverse required for kind isomorphism, a replacement or port-setting mismatch can survive output equality, and background that makes a difference can make relations joined with it agree where the components' own relations differ.
~~~

### Amendment 1.29

- kind: replace
- later lines: 768
- findings: A-01
- decision: R1.4
- derivations: 1, Attack C
- reason: Scopes the claim that eliminating the word kind loses no case to components on which declared background makes no difference.

OLD
~~~text
The word "kind" is therefore eliminable from the definition of an account, and its elimination loses no case. Its theoretical use is as an exact isomorphism class under the stated correspondences, not as a further label supplied by the modeller.
~~~

NEW
~~~text
The word "kind" is therefore eliminable from the definition of an account, and, for components on which declared background makes no difference, its elimination loses no case. Its theoretical use is as an exact isomorphism class under the stated correspondences, not as a further label supplied by the modeller.
~~~

### Amendment 1.30

- kind: replace
- later lines: 772
- findings: A-02
- decision: wording
- derivations: 2, Attack C, T-03
- reason: Adds to Derivation 2's kind conclusion the hypotheses Derivation 1 needs and Derivation 2 omitted: value bijections, replacement alignment and port-setting alignment.

OLD
~~~text
**Claim.** Two candidates \(\mathcal E=(E,p,t,\Gamma)\) and \(\mathcal E'=(E',p,t',\Gamma')\) for the same \(p\) that both satisfy (F1), (F2) and (A) on \(C\) agree on the contract: their answer profiles coincide, and each matches the target under every change in \(C\). If, in addition, their active components correspond one-to-one with the same anchors, by port bijections that carry each \(\phi_k\) onto its counterpart, and the two translations of \(C\) correspond one-to-one in a way that respects its structure, then corresponding components are of one kind across that correspondence.
~~~

NEW
~~~text
**Claim.** Two candidates \(\mathcal E=(E,p,t,\Gamma)\) and \(\mathcal E'=(E',p,t',\Gamma')\) for the same \(p\) that both satisfy (F1), (F2) and (A) on \(C\) agree on the contract: their answer profiles coincide, and each matches the target under every change in \(C\). If, in addition, their active components correspond one-to-one with the same anchors, by port bijections and full value-domain bijections that carry each \(\phi_k\) onto its counterpart, the two translations of \(C\) correspond one-to-one in a way that respects its structure, and corresponding edits replace corresponding components together and set corresponding ports to corresponding target sets, then corresponding components are of one kind across that correspondence.
~~~

### Amendment 1.31

- kind: replace
- later lines: amendment 1.30
- findings: A-02
- decision: R1.4
- derivations: 2, Attack C
- reason: Adds to Derivation 2's kind conclusion the hypothesis that declared background makes no difference to the corresponding components on the model side; the anchor side needs no hypothesis, since both candidates read the same anchor.

OLD
~~~text
**Claim.** Two candidates \(\mathcal E=(E,p,t,\Gamma)\) and \(\mathcal E'=(E',p,t',\Gamma')\) for the same \(p\) that both satisfy (F1), (F2) and (A) on \(C\) agree on the contract: their answer profiles coincide, and each matches the target under every change in \(C\). If, in addition, their active components correspond one-to-one with the same anchors, by port bijections and full value-domain bijections that carry each \(\phi_k\) onto its counterpart, the two translations of \(C\) correspond one-to-one in a way that respects its structure, and corresponding edits replace corresponding components together and set corresponding ports to corresponding target sets, then corresponding components are of one kind across that correspondence.
~~~

NEW
~~~text
**Claim.** Two candidates \(\mathcal E=(E,p,t,\Gamma)\) and \(\mathcal E'=(E',p,t',\Gamma')\) for the same \(p\) that both satisfy (F1), (F2) and (A) on \(C\) agree on the contract: their answer profiles coincide, and each matches the target under every change in \(C\). If, in addition, their active components correspond one-to-one with the same anchors, by port bijections and full value-domain bijections that carry each \(\phi_k\) onto its counterpart, the two translations of \(C\) correspond one-to-one in a way that respects its structure, corresponding edits replace corresponding components together and set corresponding ports to corresponding target sets, and declared background makes no difference to corresponding components on the model side (Part V), then corresponding components are of one kind across that correspondence.
~~~

### Amendment 1.32

- kind: replace
- later lines: 774
- findings: A-02
- decision: R1.4
- derivations: 2
- reason: The proof reads each component's signature off the display of Derivation 1 under the model-side hypothesis, and says that the added alignment and value conditions supply the clauses of the kind relation that the signature does not.

OLD
~~~text
*Proof.* The answer profiles coincide by (A), and the matches hold by (F2). Under the added conditions, Derivation 1 gives each pair of corresponding components the signature of the same anchor, translated by \(\phi_k\) and by its counterpart, and the port bijection carries one translation onto the other. ∎
~~~

NEW
~~~text
*Proof.* The answer profiles coincide by (A), and the matches hold by (F2). Under the added conditions, the display of Derivation 1 gives each of two corresponding components, as its signature, the joint solutions of their common anchor projected onto its exposed ports, translated by \(\phi_k\) and by its counterpart, since background makes no difference to them on the model side, and the port bijection carries one translation onto the other; the added alignment and value conditions supply the remaining clauses of the kind relation. ∎
~~~

### Amendment 1.33

- kind: replace
- later lines: 834
- findings: D-07
- decision: wording
- derivations: 10
- reason: Says that the target layer declares none of the initial-state components as background, so they do not enter the anchors' checks.

OLD
~~~text
Stipulate a primitive layer \(P\): a bounded line of six cells, numbered 0 to 5 with neither modulo wraparound nor hard-wall clamping, watched over three steps; two things, each with a position and a velocity, the first starting at cell 1 and moving one cell a step, the second resting at cell 5; shared-form continuity components that carry each thing's position forward by its velocity, with separate components assigning their contingent initial positions and velocities; admitted edits: displace a thing, set a thing's velocity at a step, occlude a cell, swap the two identities, and their compositions. Transitions that would leave the bounded line are outside the contract and are listed as explicit exclusions rather than silently mapped to another cell. The sensory field is the occupancy of cells, which cells are filled, without which thing fills them; an occluded cell shows as empty. Unedited, the occupancy runs \(\{1,5\},\{2,5\},\{3,5\}\).
~~~

NEW
~~~text
Stipulate a primitive layer \(P\): a bounded line of six cells, numbered 0 to 5 with neither modulo wraparound nor hard-wall clamping, watched over three steps; two things, each with a position and a velocity, the first starting at cell 1 and moving one cell a step, the second resting at cell 5; shared-form continuity components that carry each thing's position forward by its velocity, with separate components, which \(P\) does not declare as background, assigning their contingent initial positions and velocities; admitted edits: displace a thing, set a thing's velocity at a step, occlude a cell, swap the two identities, and their compositions. Transitions that would leave the bounded line are outside the contract and are listed as explicit exclusions rather than silently mapped to another cell. The sensory field is the occupancy of cells, which cells are filled, without which thing fills them; an occluded cell shows as empty. Unedited, the occupancy runs \(\{1,5\},\{2,5\},\{3,5\}\).
~~~

### Amendment 1.34

- kind: replace
- later lines: 840
- findings: B-01
- decision: R1.5
- derivations: 10
- reason: The extended contract is the exchange-closed part of the in-line edits: the edits that stay on the line but whose counterpart for the other thing would leave it are listed among its stated exclusions, which bind that contract and no other contract of the derivation.

OLD
~~~text
Two responses. **Selection:** \(H_0\) is extended to include occlusions; \(\mu\) re-tunes \(t_0\) within its population. Two changes in the extended history show what re-tuning faces. Under the occlusion alone, the occupancy runs \(\{1,5\},\{5\},\{3,5\}\). Under the occlusion composed with setting the first thing's velocity to zero while it is hidden, it runs \(\{1,5\},\{5\},\{5\}\). The two agree up to the last step and differ at it, so no rule that predicts occupancy from earlier occupancy fits both. If the population's transports can only predict from occupancy, no member survives the extended history: the fidelity failure is structural, not parametric, and this is Derivation 3's qualification seen from the other side, a population that admits no survivor at the new change. A population whose variation could add a component carrying a thing through occlusion could be repaired by selection; what the construction response below adds is not structure as such but a represented target open to criticism. **Construction:** a new organization \(S_1\) is built with a persistence component per thing that carries its position and velocity through occlusion, separate components for their contingent initial states, and a transport \(t_1\) from \(P\) whose \(\lambda\) sends each persistence component to that thing's continuity subnetwork. The two persistence components share the same form of law; the asymmetric initial-state assignments do not break their kind correspondence because they are not fused into those laws. Under (F1) and (F2), \(t_1\) is faithful on the extended contract. By Derivation 1, the persistence components have the signature of things on that contract: they respond to displacement and velocity edits as things do, and are invariant under occlusion as things are. No one declared them to be "objects." They are objects because they respond as objects do to what the contract admits.
~~~

NEW
~~~text
Two responses. **Selection:** \(H_0\) is extended to include occlusions; \(\mu\) re-tunes \(t_0\) within its population. Two changes in the extended history show what re-tuning faces. Under the occlusion alone, the occupancy runs \(\{1,5\},\{5\},\{3,5\}\). Under the occlusion composed with setting the first thing's velocity to zero while it is hidden, it runs \(\{1,5\},\{5\},\{5\}\). The two agree up to the last step and differ at it, so no rule that predicts occupancy from earlier occupancy fits both. If the population's transports can only predict from occupancy, no member survives the extended history: the fidelity failure is structural, not parametric, and this is Derivation 3's qualification seen from the other side, a population that admits no survivor at the new change. A population whose variation could add a component carrying a thing through occlusion could be repaired by selection; what the construction response below adds is not structure as such but a represented target open to criticism. **Construction:** a new organization \(S_1\) is built with a persistence component per thing that carries its position and velocity through occlusion, separate components for their contingent initial states, and a transport \(t_1\) from \(P\) whose \(\lambda\) sends each persistence component to that thing's continuity subnetwork. The two persistence components share the same form of law; the asymmetric initial-state assignments do not break their kind correspondence because they are not fused into those laws. Under (F1) and (F2), \(t_1\) is faithful on the extended contract, whose stated exclusions also list the edits that stay on the line but whose counterparts, with the two things exchanged, would leave it. By Derivation 1, the persistence components have the signature of things on that contract: they respond to displacement and velocity edits as things do, and are invariant under occlusion as things are. No one declared them to be "objects." They are objects because they respond as objects do to what the contract admits.
~~~

### Amendment 1.35

- kind: replace
- later lines: amendment 1.34
- findings: D-07
- decision: wording
- derivations: 10, 1
- reason: Says that the model's initial-state components are assembly background, as inputs are, so that declared background makes no difference to the persistence components and Derivation 1 applies to them.

OLD
~~~text
Two responses. **Selection:** \(H_0\) is extended to include occlusions; \(\mu\) re-tunes \(t_0\) within its population. Two changes in the extended history show what re-tuning faces. Under the occlusion alone, the occupancy runs \(\{1,5\},\{5\},\{3,5\}\). Under the occlusion composed with setting the first thing's velocity to zero while it is hidden, it runs \(\{1,5\},\{5\},\{5\}\). The two agree up to the last step and differ at it, so no rule that predicts occupancy from earlier occupancy fits both. If the population's transports can only predict from occupancy, no member survives the extended history: the fidelity failure is structural, not parametric, and this is Derivation 3's qualification seen from the other side, a population that admits no survivor at the new change. A population whose variation could add a component carrying a thing through occlusion could be repaired by selection; what the construction response below adds is not structure as such but a represented target open to criticism. **Construction:** a new organization \(S_1\) is built with a persistence component per thing that carries its position and velocity through occlusion, separate components for their contingent initial states, and a transport \(t_1\) from \(P\) whose \(\lambda\) sends each persistence component to that thing's continuity subnetwork. The two persistence components share the same form of law; the asymmetric initial-state assignments do not break their kind correspondence because they are not fused into those laws. Under (F1) and (F2), \(t_1\) is faithful on the extended contract, whose stated exclusions also list the edits that stay on the line but whose counterparts, with the two things exchanged, would leave it. By Derivation 1, the persistence components have the signature of things on that contract: they respond to displacement and velocity edits as things do, and are invariant under occlusion as things are. No one declared them to be "objects." They are objects because they respond as objects do to what the contract admits.
~~~

NEW
~~~text
Two responses. **Selection:** \(H_0\) is extended to include occlusions; \(\mu\) re-tunes \(t_0\) within its population. Two changes in the extended history show what re-tuning faces. Under the occlusion alone, the occupancy runs \(\{1,5\},\{5\},\{3,5\}\). Under the occlusion composed with setting the first thing's velocity to zero while it is hidden, it runs \(\{1,5\},\{5\},\{5\}\). The two agree up to the last step and differ at it, so no rule that predicts occupancy from earlier occupancy fits both. If the population's transports can only predict from occupancy, no member survives the extended history: the fidelity failure is structural, not parametric, and this is Derivation 3's qualification seen from the other side, a population that admits no survivor at the new change. A population whose variation could add a component carrying a thing through occlusion could be repaired by selection; what the construction response below adds is not structure as such but a represented target open to criticism. **Construction:** a new organization \(S_1\) is built with a persistence component per thing that carries its position and velocity through occlusion, separate components for their contingent initial states, which \(S_1\) declares as assembly background, as inputs are (Part II), so that declared background makes no difference to the persistence components (Part V), and a transport \(t_1\) from \(P\) whose \(\lambda\) sends each persistence component to that thing's continuity subnetwork. The two persistence components share the same form of law; the asymmetric initial-state assignments do not break their kind correspondence because they are not fused into those laws. Under (F1) and (F2), \(t_1\) is faithful on the extended contract, whose stated exclusions also list the edits that stay on the line but whose counterparts, with the two things exchanged, would leave it. By Derivation 1, the persistence components have the signature of things on that contract: they respond to displacement and velocity edits as things do, and are invariant under occlusion as things are. No one declared them to be "objects." They are objects because they respond as objects do to what the contract admits.
~~~

### Amendment 1.36

- kind: replace
- later lines: 712
- findings: A-07
- decision: wording
- derivations: the finite monotone theorem and the block theorem (their subject)
- reason: Part VI's restriction is fixed by its own paragraph (amendment 1.19), so the list of declared inputs does not name a restriction operation; the family of variations stays.

OLD
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract and what makes a restriction appropriate (Part III); the restriction operation and the family of variations in an assessment of support or boundary (Part VI); the system boundary, continuity and resource contract of an attribution (Part XII); the physical decomposition and admissible map class of a mechanistic claim; the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the shared-origin and evaluator provenance of a receipt; and what a carrier was produced to be, where no population or construction fixes it (Part IV).
~~~

NEW
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract and what makes a restriction appropriate (Part III); the family of variations in an assessment of support or boundary (Part VI); the system boundary, continuity and resource contract of an attribution (Part XII); the physical decomposition and admissible map class of a mechanistic claim; the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the shared-origin and evaluator provenance of a receipt; and what a carrier was produced to be, where no population or construction fixes it (Part IV).
~~~

### Amendment 1.37

- kind: replace
- later lines: 866
- findings: N1-01
- decision: wording
- derivations: 11
- reason: The composite's (F2) in Derivation 11 restates (F2), so its target side takes the same projection onto the ports of the assembled organization as at draft line 340.

OLD
~~~text
\pi'\pi[\operatorname{Sol}_D(a,b)]=\pi'[\operatorname{Sol}_{E|\langle\Gamma\rangle}(\tau(a),\sigma(b))]=\operatorname{Sol}_{F|\langle\Gamma'\rangle}(\tau'\tau(a),\sigma'\sigma(b)).
~~~

NEW
~~~text
\operatorname{proj}_{V_{\langle\Gamma'\rangle}}\pi'\pi[\operatorname{Sol}_D(a,b)]=\operatorname{proj}_{V_{\langle\Gamma'\rangle}}\pi'[\operatorname{Sol}_{E|\langle\Gamma\rangle}(\tau(a),\sigma(b))]=\operatorname{Sol}_{F|\langle\Gamma'\rangle}(\tau'\tau(a),\sigma'\sigma(b)).
~~~

### Amendment 1.38

- kind: replace
- later lines: 871
- findings: A-10
- decision: wording
- derivations: 11
- reason: The display of (F1) for the first transport in Derivation 11 restates (F1), so its model side takes the same projection onto the ports of V as at draft line 334.

OLD
~~~text
\phi_V\bigl[\operatorname{proj}_{\partial\lambda(V)}\operatorname{Sol}_{\lambda(V)}(a,b)\bigr]=\operatorname{Sol}_{E|V}(\tau(a),\sigma(b)).
~~~

NEW
~~~text
\phi_V\bigl[\operatorname{proj}_{\partial\lambda(V)}\operatorname{Sol}_{\lambda(V)}(a,b)\bigr]=\operatorname{proj}_{V_V}\operatorname{Sol}_{E|V}(\tau(a),\sigma(b)).
~~~

### Amendment 1.39

- kind: replace
- later lines: 875
- findings: A-10
- decision: wording
- derivations: 11
- reason: The display of (F1) for the second transport in Derivation 11 restates (F1), so its model side takes the same projection onto the ports of U as at draft line 334.

OLD
~~~text
\phi'_U\bigl[\operatorname{proj}_{\partial\lambda'(U)}\operatorname{Sol}_{(E|\langle\Gamma\rangle)|V}(\tau(a),\sigma(b))\bigr]=\operatorname{Sol}_{F|U}(\tau'\tau(a),\sigma'\sigma(b)).
~~~

NEW
~~~text
\phi'_U\bigl[\operatorname{proj}_{\partial\lambda'(U)}\operatorname{Sol}_{(E|\langle\Gamma\rangle)|V}(\tau(a),\sigma(b))\bigr]=\operatorname{proj}_{V_U}\operatorname{Sol}_{F|U}(\tau'\tau(a),\sigma'\sigma(b)).
~~~

### Amendment 1.40

- kind: replace
- later lines: amendment 1.35
- findings: A-13
- decision: wording
- derivations: 10
- reason: Under the definition of setting a port, setting a position or velocity in S1 would replace the whole persistence component, so the derivation says that the transport translates displacement and velocity edits into changes of that component's rule.

OLD
~~~text
Two responses. **Selection:** \(H_0\) is extended to include occlusions; \(\mu\) re-tunes \(t_0\) within its population. Two changes in the extended history show what re-tuning faces. Under the occlusion alone, the occupancy runs \(\{1,5\},\{5\},\{3,5\}\). Under the occlusion composed with setting the first thing's velocity to zero while it is hidden, it runs \(\{1,5\},\{5\},\{5\}\). The two agree up to the last step and differ at it, so no rule that predicts occupancy from earlier occupancy fits both. If the population's transports can only predict from occupancy, no member survives the extended history: the fidelity failure is structural, not parametric, and this is Derivation 3's qualification seen from the other side, a population that admits no survivor at the new change. A population whose variation could add a component carrying a thing through occlusion could be repaired by selection; what the construction response below adds is not structure as such but a represented target open to criticism. **Construction:** a new organization \(S_1\) is built with a persistence component per thing that carries its position and velocity through occlusion, separate components for their contingent initial states, which \(S_1\) declares as assembly background, as inputs are (Part II), so that declared background makes no difference to the persistence components (Part V), and a transport \(t_1\) from \(P\) whose \(\lambda\) sends each persistence component to that thing's continuity subnetwork. The two persistence components share the same form of law; the asymmetric initial-state assignments do not break their kind correspondence because they are not fused into those laws. Under (F1) and (F2), \(t_1\) is faithful on the extended contract, whose stated exclusions also list the edits that stay on the line but whose counterparts, with the two things exchanged, would leave it. By Derivation 1, the persistence components have the signature of things on that contract: they respond to displacement and velocity edits as things do, and are invariant under occlusion as things are. No one declared them to be "objects." They are objects because they respond as objects do to what the contract admits.
~~~

NEW
~~~text
Two responses. **Selection:** \(H_0\) is extended to include occlusions; \(\mu\) re-tunes \(t_0\) within its population. Two changes in the extended history show what re-tuning faces. Under the occlusion alone, the occupancy runs \(\{1,5\},\{5\},\{3,5\}\). Under the occlusion composed with setting the first thing's velocity to zero while it is hidden, it runs \(\{1,5\},\{5\},\{5\}\). The two agree up to the last step and differ at it, so no rule that predicts occupancy from earlier occupancy fits both. If the population's transports can only predict from occupancy, no member survives the extended history: the fidelity failure is structural, not parametric, and this is Derivation 3's qualification seen from the other side, a population that admits no survivor at the new change. A population whose variation could add a component carrying a thing through occlusion could be repaired by selection; what the construction response below adds is not structure as such but a represented target open to criticism. **Construction:** a new organization \(S_1\) is built with a persistence component per thing that carries its position and velocity through occlusion, separate components for their contingent initial states, which \(S_1\) declares as assembly background, as inputs are (Part II), so that declared background makes no difference to the persistence components (Part V), and a transport \(t_1\) from \(P\) whose \(\lambda\) sends each persistence component to that thing's continuity subnetwork and whose \(\tau\) translates a displacement or velocity edit at any step after the first into a change of that component's rule from that step on, since setting the edited port would replace the whole component. The two persistence components share the same form of law; the asymmetric initial-state assignments do not break their kind correspondence because they are not fused into those laws. Under (F1) and (F2), \(t_1\) is faithful on the extended contract, whose stated exclusions also list the edits that stay on the line but whose counterparts, with the two things exchanged, would leave it. By Derivation 1, the persistence components have the signature of things on that contract: they respond to displacement and velocity edits as things do, and are invariant under occlusion as things are. No one declared them to be "objects." They are objects because they respond as objects do to what the contract admits.
~~~

### Amendment 1.41

- kind: replace
- later lines: 140
- findings: A-09
- decision: R1.6
- derivations: Part VII production and direction
- reason: The edit the second downstream condition reads must set w alone and replace only the components that assign the ports it sets, as amendment 1.07 requires of the first test; an edit that sets w and also changes another rule, or also sets a port upstream of u, does not make a genuinely downstream w not downstream.

OLD
~~~text
- \(C\) contains an edit that sets \(w\) without setting \(u\), and no such edit changes the values \(u\) takes.
~~~

NEW
~~~text
- \(C\) contains an edit that sets \(w\) alone, replacing only the components that assign the ports it sets, and no such edit changes the values \(u\) takes.
~~~

### Amendment 1.42

- kind: replace
- later lines: 142
- findings: A-09
- decision: R1.2
- derivations: Part VII production and direction
- reason: The masker that is an edit must replace only the components that assign the ports it sets and set neither u nor w, and the edit on u in the composite is the edit of the first test, so a masker that also changes a rule does not make an independent w downstream; the masking paragraph says this once.

OLD
~~~text
Where another port masks the dependence, as when \(w\) is the exclusive-or of \(u\) and \(u'\), compare a composite edit \(a_u\circ a_m\) with \(a_m\), where \(a_m\) sets the masking port \(u'\) without setting \(u\) and the composite is admitted by \(C\). The comparison is
~~~

NEW
~~~text
Where another port masks the dependence, as when \(w\) is the exclusive-or of \(u\) and \(u'\), compare a composite edit \(a_u\circ a_m\) with \(a_m\), where \(a_u\) sets \(u\) alone, as in the first condition, \(a_m\) sets the masking port \(u'\) and may set other ports but sets neither \(u\) nor \(w\), each of \(a_u\), \(a_m\) and the composite replaces only the components that assign the ports it sets, and the composite is admitted by \(C\). The comparison is
~~~

## 4. Derivations and attacks after the amendments

Every status below is read off the candidate draft as the repair round and its second correction left it. The drafter's scripts are `semantics/spec/05_revision/batch_1/scripts/b1d_roles_amended.py`, `b1d_background_kinds_amended.py` and `b1d_deriv10_amended.py`; the repair round's scripts are `b1r_roles_setting.py`, `b1r_correspondence.py`, `b1r_deriv2_model_side.py` and `b1r_deriv10_displacement.py` in the same folder; the second correction's script is `b1r2_roles_pure_edits.py`, also there; the sceptic's are in its `sceptic/` subfolder. Each exits 0 and prints one line per claim. The drafter's scripts encode edits as pure settings to single values on domains of at least two values, so they encode the repaired definitions as well as the earlier ones. They search small organizations, so they are evidence, not proofs, except where a script says that it is exhaustive over a stated universe.

| Derivation or attack | Status | Hypothesis or scope | Script |
|---|---|---|---|
| Derivation 1, claim and corollary | holds with a hypothesis the amended text states | hypotheses 3 and 4 at draft lines 764 and 765, with the term defined at draft line 342 | `b1d_background_kinds_amended.py`, `sceptic/sk_b1_kinds_search.py`, `b1r_correspondence.py` |
| Derivation 2 | holds with a hypothesis the amended text states | the added conditions at draft line 773, with background making no difference on the model side; the agreement part holds as stated | `b1r_deriv2_model_side.py`, `b1d_background_kinds_amended.py` |
| Derivation 10 | holds with a hypothesis the amended text states | the initial states at draft lines 835 and 841, the translation of displacement and velocity edits and the exchange-closed extended contract at draft line 841 | `b1d_deriv10_amended.py`, `b1r_deriv10_displacement.py`, `b1r_correspondence.py`, `b1d_background_kinds_amended.py` |
| Attack C | holds with a hypothesis the amended text states | the scope at draft line 731, narrower than Derivation 2's claim (see below) | none beyond those of Derivations 1 and 2 |
| The inference of Part V that a same-kind condition is idle | holds with a hypothesis the amended text states | draft line 378 | `b1d_background_kinds_amended.py` |
| Derivation 11 | holds as stated, as far as this batch checked it | its own conditions, unchanged; its displays carry the projections (draft lines 867, 872 and 876) | none |
| Part VI: finite monotone theorem and block theorem | holds as stated | the restriction fixed at draft line 407 | `b1d_background_kinds_amended.py` (the support at the full set only) |
| Fidelity at a standard, (FS) and (FC) | holds as stated | unchanged | none |
| Part VII, production and direction | holds as stated | unchanged | `b1d_roles_amended.py` (a finite analogue), whose edits are pure settings of one port each |
| Roles of Part II (input, downstream, absent and unknown, output, observation) | holds as stated | draft lines 121 and 135 to 150 | `b1r2_roles_pure_edits.py`, `b1r_roles_setting.py`, `b1d_roles_amended.py` |
| Non-circular dependence, block witness (later line 354) | holds as stated, with the reach the later text gave it | draft line 121: a deletion sets no port | `b1r_roles_setting.py` |
| Symmetry of "of one kind across", and kinds as isomorphism classes (later line 170) | holds as stated | draft line 158 | `b1r_correspondence.py` |

### Derivation 1: kind preservation

Claim and scope. The display carries the projection onto the ports of U (draft line 754), and the single-component reading and the corollary are made only for components on which declared background makes no difference.
Draft line 756: "the left-hand side is its signature, read at the translated pairs"
Draft line 765: "declared background makes no difference to"
Draft line 342: "where it makes a difference, (F1) equates relations joined with background, not signatures"

Proof sketch. Take U = {k}. (F1) at each pair of C equates the anchor's joint solutions, joined with the target's subnetwork background and projected onto the exposed ports, translated by the value maps, with the relation of k joined with the model's subnetwork background and projected onto the ports of k (draft lines 332 and 334). Hypothesis 4, as draft line 342 defines it, says that both joins leave those projections unchanged at every pair, so the two sides are the bare relations, and (F1) gives the signature equality of clause 5 of the kind relation. Hypotheses 1 and 2 give clauses 1 and 2. Hypothesis 3 makes the translation of C a correspondence in the sense of draft line 158: it is one-to-one on pairs, and τ and σ are one-to-one on the edits and boundaries of C; it preserves identity and composition in both directions; and it preserves replacement and port-setting edits in both directions, which gives clauses 3 and 4.
Draft line 764: "with \(\tau\) and \(\sigma\) one-to-one on the edits and boundaries of \(C\)"
Draft line 767: "Then (F1) supplies the signature equality and these conditions supply the remaining clauses of (K)"

Finite check. The drafter's one-port universe (15606 cases) has 2076 cases with (F1) and hypothesis 4, and none of them lacks one kind; 540 cases with (F1) and hypotheses 1 to 3 in which background makes a difference are not of one kind, so hypothesis 4 does work. The sceptic's random two-port search finds no counterexample in 11220 cases meeting (F1) and all four hypotheses. Their translations act on edits one-to-one, so they meet hypothesis 3 as corrected. The A-01 case is outside the claim: (F1) holds there, background makes a difference, and the components are not of one kind.

### Derivation 2: indistinguishable candidates

The agreement part is unchanged and rests on (A) and (F2); (F2) carries the projection onto the assembled organization's ports (draft line 340), and the matches still follow from it pair by pair. The kind conclusion carries the alignment and value conditions and a background hypothesis on the model side only.
Draft line 773: "and declared background makes no difference to corresponding components on the model side (Part V)"
Draft line 342: "joining the declared subnetwork background of \(E\) leaves \(k\)'s relation at the translated pair unchanged once projected onto \(V_k\)"

Proof sketch. Let k and k′ be corresponding components with the common anchor λ(k), and let A(a,b) be the anchor's joint solutions, with the target's subnetwork background, projected onto its exposed ports. Derivation 1's display (draft line 754), which is (F1), gives the projection of k's joined relation onto V_k as φ_k[A(a,b)] at every pair, and the model-side hypothesis makes that projection k's own relation, so the signature of k at τ(a),σ(b) is φ_k[A(a,b)]; likewise the signature of k′ at τ′(a),σ′(b) is φ′_k′[A(a,b)]. The port and value bijections carry φ_k onto φ′_k′, so they carry the one relation onto the other at every pair, which is clause 5 across the correspondence of the two translated contracts; clauses 1 and 2 are the bijections, and clauses 3 and 4 are the stated replacement and port-setting alignment. The anchor side needs no hypothesis because A(a,b) is the same for both candidates whatever the target's background does to it. The phrase "correspond one-to-one in a way that respects its structure" at draft line 773 names a correspondence of Part II between the two translated contracts; under the corrected definition it therefore acts on edits and on boundaries by one-to-one maps, and nothing in the proof needs more.
Draft line 775: "since background makes no difference to them on the model side"

Finite check. `b1r_deriv2_model_side.py` draws 200000 random cases (a one-port anchor with target background on a second port, one-port model components with three-valued ports, model background on a second model port, three pairs) and keeps 10250 that meet (F1) for both candidates, replacement and port-setting alignment and the model-side hypothesis; all are of one kind. 4809 of them have target background that makes a difference, so the two-sided hypothesis of the drafted amendment left them out although they are true. Without the model-side hypothesis, 1110 cases meeting (F1) and the alignments are not of one kind, so the hypothesis does work. The A-02 replacement case falls outside the hypotheses as before, and the underdetermination the derivation reports is unchanged.
Later text line 776: "the same answers, by different parts."

### Derivation 10: a two-layer episode

Three things are now stated. The target layer's initial states are not background (draft line 835). The model's initial states are assembly background, and the transport translates a displacement or velocity edit after the first step into a change of the persistence component's rule (draft line 841). The extended contract lists among its stated exclusions the in-line edits whose exchanged counterparts leave the line (draft line 841), and the twin-kind claim of draft line 845 reads that contract.
Draft line 841: "whose stated exclusions also list the edits that stay on the line but whose counterparts, with the two things exchanged, would leave it"
Draft line 841: "since setting the edited port would replace the whole component"
Later text line 844: "the correspondence that exchanges each edit addressed to one thing with its counterpart for the other carries each component's signature onto the other's (Part II)"

Proof sketch. The twin-kind claim within the simulation layer uses the exchange as a correspondence of the extended contract with itself. The contract is closed under the exchange, so the exchange is a one-to-one map of it onto itself that acts on edits by an involution and fixes boundaries; it preserves identity and composition, and it sends an edit addressed to one thing to its counterpart for the other, so it sends port-setting edits to port-setting edits and the others to others, whichever of the two a displacement is. With the initial states outside subnetwork background, each persistence component's relation is its bare law, and the two laws have one form, so signature agreement holds under the exchange. The signature claim against the target ("By Derivation 1") needs only the single-component reading of draft line 756, so it needs background that makes no difference and not hypotheses 1 to 3; hypothesis 1 asks for a single anchor, and a continuity subnetwork with several components does not meet it. For (F1) to hold at a displacement, the translated edit must keep the persistence component's law after the displaced step: if it set the position port, it would replace the whole component by the cylinder on that port (draft line 121), and the later positions and the velocities would be unconstrained in the model and not in the target.

Finite check. `b1d_deriv10_amended.py`: with velocities in −1..1, −2..2 and −3..3, single edits and compositions of two, the exchange-closed contract is closed under the exchange and the two things' port profiles agree port by port; at −1..1 the closure drops five single edits; displacing the first thing stays in the contract and separates the transport from the relabelled rival; the three occupancy runs come out as stated; on the sensory contract the last occupancy is {3,5} throughout. `b1r_deriv10_displacement.py`: for one thing with per-step continuity components, (F1) holds for the persistence component at the unedited pair, fails when a displacement or a velocity edit at step 1 is translated as a setting of the port, and holds when it is translated as the changed rule. `b1r_correspondence.py` checks that the exchange is a correspondence of an exchange-closed contract with itself whether displacements are port-setting edits or changed rules.

### Attack C: reinstatement of kinds

Draft line 731: "on whose components declared background makes no difference, and that no admitted change distinguishes"

A case that meets the attack inside that scope refutes Derivations 1 and 2 as stated. The scope is that of Derivation 1 and is narrower than Derivation 2's corrected claim, which needs background to make no difference only on the model side. A case with two accounts that share their anchors, in which background makes a difference on the anchor side only, is outside the attack but inside Derivation 2's claim; a counterexample there would still count against the theory under the mathematical-error clause of later line 744, which names Derivation 2 under its stated assumptions. So nothing is protected by the narrower scope, and amendment 1.22 is left as the sceptic let it stand.
Later text line 744: "or Derivations 1–3 (with the corollary to Derivation 3) and 11 under their stated assumptions."

### Derivation 11: what this batch checked and what it leaves to batch 3

Checked. The three displays now restate (F1) and (F2) as draft lines 334 and 340 state them: the composite's (F2) at draft line 867 projects onto the ports of the assembled organization of F, and the two (F1) displays at draft lines 872 and 876 project their model sides onto the ports of V and of U. The step of the proof that uses them goes through with the projections when the second transport's anchors V are active components of E: the exposed ports of V lie among the ports of V, so projecting the first display onto them factors through the projection onto the ports of V, and background compatibility then equates the intermediate relations on the ports the second transport reads.
Draft line 872: "=\operatorname{proj}_{V_V}\operatorname{Sol}_{E|V}(\tau(a),\sigma(b))."

Left to batch 3, which re-checks the derivation as a whole: whether the second transport's anchors must be active components of E (finding B-02); the typing of the composite translation π′π, which reads only the ports of the assembled intermediate organization (later line 252); the sentence at draft line 878, which still says that the step turns the right-hand side into the model's solution set rather than its projection onto the ports of U; and the use, at draft line 867, of the notation of draft line 338 for the assembled organization of F.
Draft line 878: "therefore turns the right-hand side into \(\operatorname{Sol}_{F|U}\)"

### Other derivations and clauses that use an amended clause

- **The inference of Part V (draft line 378).** It is scoped like the corollary of Derivation 1 and holds on the same grounds.
- **Part VI.** The finite monotone theorem and the block theorem reason only from upward closure, finiteness and the full set being a support, so the change to (S) at draft line 410 changes which sets are supports, not the proofs. At the full set, (S) is Account; the drafter's script checks this on the A-07 case. The restriction is fixed by the paragraph: the transport restricted to W keeps the anchors and value maps of the members of W, and π, τ and σ are not assigned per component, while (F2) reads π through the projection onto the ports of the assembled organization of W. Nothing is left to declare, so the paragraph does not call the restriction declared and the list of declared inputs at draft line 712 no longer names it.
Draft line 407: "as the active set and both background sets in the roles Part II gives them"
- **Fidelity at a standard.** The fidelity set is the set of pairs at which the equalities of (F1) and (F2) hold, so it takes the projections with them. (FS) and (FC) are unchanged in form and in proof.
- **Part VII, production and direction.** The paragraph uses downstream and output. In a finite analogue (s the product of h and t on small domains), the drafter's script finds s downstream of h and t, h and t not downstream of s, and s the output; its edits are pure settings to single values, so the corrected roles give the same verdicts. In the paragraph itself, setting s replaces only the shadow relation and sets s alone, so it is an edit the second condition reads, and it leaves h and θ as they were; setting h or θ sets that port alone, as the first condition asks. The verdicts stand under the second correction.
Later text line 445: "The admitted edits give it one."
- **Roles.** `b1r_roles_setting.py` runs the sceptic's two cases under the corrected wording. In case 1 the edit that sets u also replaces the component of x, so it is not an edit that replaces only the components assigning the ports it sets; on the sceptic's contract the dependence of w on u is unknown and so is downstream, and with the pure holdings of x added it is absent and w is not downstream. In case 2 the holding edits change the rule of w, so they do not count towards absence, and the dependence is unknown; with holdings that replace only the component of v, the masking comparison shows it. A random search over 1500 organizations whose contracts mix pure settings with settings that carry a changed rule finds no dependence shown where none exists and none reported absent where one exists (799 shown, 297 absent); before the repair the same search finds 61 dependences shown where none exists. The second condition now has three values, and the consequence of R1.1 with R1.3 comes out as the sceptic described it: adding one pair that sets w at a boundary whose unedited pair the contract lacks turns a settled downstream into unknown. After the re-check, the second correction (amendments 1.41 and 1.42, with 1.08 and 1.09 corrected) makes every edit the role comparisons read replace only the components that assign the ports it sets: the edit on u, the masker, which sets neither u nor w, their composite, the holding edits, and the edit of the second condition, which sets w alone. `b1r2_roles_pure_edits.py` encodes those words. The sceptic's masker, which sets u′ and changes the rule of w, supplies no comparison, so on its contract the dependence and downstream are unknown, and with pure holdings of u′ added the dependence is absent and w is not downstream. In the case of claim G with a pure edit setting w alone added, w is downstream of u, settled, since the edit that changes a rule is no part of the second condition. Exhaustively over 19683 organizations on three two-valued ports, three base contracts of pure settings and every addition of one impure edit of the kinds the script lists, no verdict on dependence or downstream changes (122940018 checks); under the words before the correction the same additions change 6821040 verdicts.
Draft line 137: "that sets \(u\) alone, replacing only the components that assign the ports it sets"
Draft line 138: "sets \(w\) alone, replacing only the components that assign the ports it sets, and no such edit changes the values \(u\) takes"
Draft line 140: "sets the masking port \(u'\) and may set other ports but sets neither \(u\) nor \(w\)"
Draft line 144: "each of these edits replacing only the components that assign the ports it sets"
Draft line 150: "A part of a role whose comparison \(C\) does not supply is unknown."
Draft line 150: "and is unknown where \(C\) lacks \((1,b)\)"
- **Non-circular dependence.** Deleting the component that assigns the queried port sets no port, since its target set would be the whole domain, so it can again be the block witness, as on the later text's reading that deletion and setting are two operations (later line 123). On the sceptic's case `b1r_roles_setting.py` finds the witness. The same definition keeps the input role and the port-setting clauses of correspondences and of the kind relation where they were: a deletion makes no port an input and is not port-setting.
Draft line 121: "Deleting a component therefore sets no port."
Later text line 354: "and that does not itself set the queried port"
- **Correspondences and kinds.** Every use of the defined word in the draft (draft lines 31, 158, 170, 342, 718, 769, 773, 841 and 845, with the translation of hypothesis 3 at draft line 764) is of a correspondence that has an inverse (draft lines 23, 33, 61, 65, 97, 323, 731 and 789 use the word in the other sense, of the correspondence between a representation and what it represents), so the definition is made to run both ways rather than the kind relation being restricted. The edit and boundary maps are one-to-one; with the identity going to the identity, only the identity goes there, so the identity clause runs both ways; the composition and port-setting clauses are stated both ways. `b1r_correspondence.py` shows that the sceptic's map is not a correspondence, that no correspondence runs either way between its two contracts, so it no longer breaks symmetry, and, exhaustively over 1086 small abstract contracts, that the inverse of each of 1451 correspondences is one and that composites of self-correspondences are; under the definition before the repair 1000 maps have an inverse that is not one. The correspondences of Derivations 1, 2 and 10 qualify: Derivation 1's translation by hypothesis 3, Derivation 2's by its hypothesis that the two translations correspond, and Derivation 10's exchange as shown above.

## 5. Every finding of the batch and its outcome

| Finding | Outcome | By | Reason |
|---|---|---|---|
| A-01 | amended | 1.02, 1.17, 1.18, 1.22, 1.24, 1.25, 1.27, 1.28, 1.29 | R1.4 option C: (K) stays bare, (F1) keeps the subnetwork background, and every claim that fidelity yields kinds is made only where declared background makes no difference, a phrase defined at draft line 342. |
| A-02 | amended | 1.22, 1.30, 1.31, 1.32 | W1.7 puts the value, replacement and port-setting conditions into Derivation 2's kind conclusion; R1.4 adds the background hypothesis, on the model side only, which is all the proof needs. |
| A-07 | amended | 1.19, 1.20, 1.36 | W1.6: a support is evaluated with W as the active set and both background sets in their roles, so the verdict at the full set is Account; the restriction is fixed, so it is no longer a declared input. |
| A-09 | amended | 1.07, 1.08, 1.09, 1.41, 1.42 | W1.2 makes the first downstream test use an edit that sets u alone and replaces only the component assigning it; R1.2 option A says when a dependence is absent (holdings by such edits only) and when unknown, and, with ruling 2, that the masker replaces only the components assigning the ports it sets and sets neither u nor w (1.42); R1.3 option A says how unknown parts of a role combine; R1.6 option A makes the second condition read only edits that set w alone and replace only the components assigning the ports they set (1.41, with 1.09). |
| A-10 | amended | 1.12, 1.13, 1.14, 1.23, 1.38, 1.39 | W1.5 projects the model side of (F1) onto the ports of U and names the target's subnetwork background on the anchor side; Derivations 1 and 11 restate it with the projection. |
| A-11 | amended | 1.11 | W1.4 gives the idle-part sentence its ground: the conditions evaluate E only through its two restrictions. |
| A-13 | amended | 1.04, 1.10, 1.26, 1.40 | W1.3 defines setting a port to a target set, a proper subset of the domain, so that a deletion sets no port; correspondences act on edits and boundaries one-to-one and preserve port-setting edits both ways; Derivation 10 says how its transport translates displacements under that definition. |
| A-14 | amended | 1.05 | W1.1 makes the background sets disjoint from each other and from the active components. |
| B-01 | amended | 1.34 | R1.5 option A: the extended contract is closed under the exchange of the two things, and the in-line edits whose counterparts leave the line are among its stated exclusions. |
| C-03 | amended | 1.01, 1.03 | W1.9 states the kind criterion of Part 0 as the body's clauses. |
| D-03 | does not stand | none | The text already says that a masked role can be unknown (verdicts_04.md). Amendment 1.09 does not answer D-03; it answers finding A-09 and the analysis's unchecked item (a), which the D-03 sceptic raised (outputs and observations under an unknown role). The kernel's want of an unknown list is in section 8. |
| D-05 | harness follow-up | none | The IR has no background partition for a target; the text gives every organization one. |
| D-06 | amended | 1.12, 1.14 | W1.5 reduces the three statements of the join to one; the chained join of the code goes to section 8. |
| D-07 | amended | 1.33, 1.35 | W1.8: the initial states are not background in the primitive layer and are assembly background in the simulation layer. |
| D-08 | harness follow-up | none | The kernel's masking proviso has no counterpart in the text, whose verdict on the hand case is correct. |
| D-12 | amended | 1.06, 1.21 | R1.1 option A: both pairs of a comparison must be in C, and a comparison with a missing pair establishes nothing. |
| N1-01 | amended | 1.15, 1.16, 1.37 | W1.10 projects the target side of (F2) onto the assembled organization's ports, written with a symbol defined at draft line 338; Derivation 11's composite (F2) is restated with it. |

## 6. Positions, register entries and choices of theory

| Ledger item | Verdict | By |
|---|---|---|
| A7 (subnetwork background joins every (F1) check) | kept | R1.4 option C |
| A11 (an untested dependence is unknown) | corrected | R1.1, R1.2, R1.3, W1.2 |
| X1 (kind relation and Derivation 1's corollary) | corrected | R1.4, W1.3, W1.7 |
| B1, CFS-S02 (kinds) | corrected | W1.3, R1.4 |
| B1, CFS-S03 (background) | kept, with corrections | W1.1, W1.4, W1.5, W1.6, W1.10 |
| B1, CFS-S04 (roles) | corrected | R1.1, R1.2, R1.3, W1.2, W1.3 |
| B1, CFS-S06 (Derivation 10 twins) | corrected | R1.5, W1.8, W1.3 |
| A8 (what may be subnetwork background) | left open | none; W1.8 places the initial states of Derivation 10 only |
| C7 (chained against full join) | left open | none; code only, section 8 |
| B4 (Derivation 10's role witnesses) | left open | none |

Register entries: none. No finding of the batch is a gap of the register, and no amendment opens one.

Choice of theory T-03 (rivals that agree on a contract stay underdetermined, and the semantics reports this rather than ranking them) stays. The amendments to Derivation 2 bear only on its kind conclusion, and its agreement part and the closing sentence stand.

Problems of the comparison of the two texts: problem 1 (background enters (F1) but not (K)) is answered by R1.4 through 1.02, 1.17 and the amendments that follow it; problem 2 (Part VI's restriction) by W1.6 through 1.19, 1.20 and 1.36; the first point of problem 13 (Part 0 against (K)) by W1.9 through 1.01 and 1.03. Its other two points belong to the fourth batch.

## 7. New names and new clauses

| Name or clause | Introduced by | Used by |
|---|---|---|
| setting a port to a target set, a proper subset of its domain; port-setting edit (draft line 121) | 1.04 | later text line 135 (input, draft line 133); draft lines 137, 138, 144, 150, 158; later text line 165 (clause 4 of the kind relation); later text line 354 (block witness); draft lines 764, 773 and 841 |
| an edit that replaces only the components that assign the ports it sets (draft lines 137, 138, 140 and 144) | 1.07, 1.08, 1.41, 1.42 | the first downstream test, the second condition, the edit on u, the masker and their composite, the holding edits of draft line 144, and the parts of the second condition at draft line 150 (1.09) |
| background sets disjoint from the active components (draft line 127) | 1.05 | Part VI, draft line 407 (removing a commitment from W removes it from the check) |
| the rule that a comparison with a pair outside C establishes nothing (draft line 135) | 1.06 | draft lines 144 and 150 (which comparisons C supplies); draft line 718 |
| the masker that sets neither u nor w (draft line 140) | 1.42 | the masking comparison, and through it the dependence and the absent dependence of draft line 144 |
| the exhaustive-holding condition for an absent dependence (draft line 144) | 1.08 | the input, downstream, output and observation roles through draft line 150 |
| the rule for roles built from unknown parts, and the parts of the second downstream condition (draft line 150) | 1.09 | downstream, output and observation (draft lines 146, 148 and 150) |
| correspondences that act on edits and boundaries by one-to-one maps (draft line 158) | 1.10 | later text line 170 (symmetry, isomorphism classes); draft line 764 (hypothesis 3); draft lines 773 and 845 |
| the ports of U, written V_U, on the model side of (F1) (draft line 332) | 1.12 | draft lines 334, 754, 872 and 876 |
| the ports of the assembled organization, written with angle brackets around Γ (draft line 338) | 1.15 | draft lines 340 and 867 |
| background **makes no difference** to a component, and its half **on the model side** (draft line 342) | 1.17 | draft lines 378, 731, 756, 758, 765, 769, 841 (no difference); draft lines 773 and 775 (on the model side); Part 0 (draft line 57) uses the first in plain words with a pointer to Part V |
| the restricted transport t restricted to W, with W as active set (draft line 407) | 1.19 | draft line 410 |
| hypothesis 4 of Derivation 1 (draft line 765) | 1.27 | draft lines 767 and 769 |
| the stated exclusion of edits whose exchanged counterparts leave the line, for the extended contract (draft line 841) | 1.34 | draft line 845 (the twin-kind claim) |
| the initial states as assembly background in the simulation layer (draft line 841) | 1.35 | draft line 841 itself (Derivation 1's use) and draft line 845 |
| the translation of displacement and velocity edits into changes of the persistence component's rule (draft line 841) | 1.40 | draft line 841 (the faithfulness of the transport, and the signature claim) |

The clause of the drafted amendment 1.14 that defined the word constrains is gone, since no clause used it.

## 8. Harness follow-up

| Source | Needs | Agrees today | Size |
|---|---|---|---|
| D-03, ledger A11, R1.2, R1.3 (runs K1.3, K1.7, K1.9) | A place for unknown roles in the roles result; the exhaustive-holding test of draft line 144, counting only edits that replace the components assigning the ports they set; the rule of draft line 150 for downstream, output and observation, with the three-valued second condition. On the Collider Trap the draft makes up on u and w on u unknown, where one mode reports neither and the other both. | neither | medium |
| W1.2, W1.3, R1.6 (amendments 1.04, 1.07, 1.08, 1.41, 1.42) | A test that an edit sets a port only with a proper target set, and that the edit a role comparison reads (the edit on u, the masker, which sets neither u nor w, their composite, the holdings, and the edit of the second condition, which sets w alone) replaces only the components assigning the ports it sets; the kernel builds only pure settings today, so it does not meet the rule-change cases. | not checked | small |
| R1.1 (run K1.3b) | A comparison with a pair outside C is not supplied and leaves the dependence unknown; one mode raises an error, the other reads the pair with a warning. | neither | small |
| D-08 (run K1.4) | Drop the proviso that skips a masker the edit on u moves; the draft makes w downstream of u in the hand case, and both modes report it not downstream. | neither | small |
| D-05 | A background partition on the target's organization, and the target's subnetwork background on the anchor side of (F1). | neither | medium |
| D-06, ledger C7 (run K1.6) | Join the full subnetwork background and project onto the ports of U, as draft lines 332 to 336 say. The two joins differ only when a disconnected background component is empty at a pair, and no suite case has one. | both | small |
| R1.4, ledger A7 (runs K1.1, K1.2) | Keep the subnetwork background in the singleton (F1) check; the strict mode refutes the A-01 singleton. | strengthened_v1 | small |
| R1.4, W1.3, W1.7, ledger X1 | A checker for the five-clause kind relation over correspondences whose edit and boundary maps are one-to-one, tests of whether background makes no difference (both sides, and the model side alone), and hypothesis-drop controls for Derivations 1 and 2. | no code | large |
| W1.6 (run K1.10) | Supports and critical blocks computed with W as the active set and both background sets in their roles. Account with the assembly background listed is certified in both modes; no code computes supports. | no code | medium |
| W1.10, N1-01 (run K1.11) | Report the projection the global check makes; both modes certify every variant. | both | small |
| W1.8, R1.5, W1.3 (run K1.5) | Keep the initial states of the Derivation 10 suite as assembly background, where both modes pass every pair; build its extended contract closed under the exchange of the two things, with the stated exclusions; translate displacement and velocity edits into the model as changed rules. Whether the suite's contract is closed, and how the suite translates displacements, was not checked. | both, for the initial states | medium |

## 9. Sent back to the owner

One new question was needed, R1.6, set out next. Every other correction carries out a recorded answer (R1.1 A, R1.2 A, R1.3 A, R1.4 C, R1.5 A), a determined repair (W1.1 to W1.10) or a ruling on the sceptic's points. The rulings, like the recorded answers, can be reversed by the owner.

**R1.6: the edit of the second downstream condition (ruling 13).** Later line 140 let the edit that sets w carry a changed rule or set further ports, so a change riding on it could move u and make a genuinely downstream w come out not downstream (`b1r_roles_setting.py`, claim G). Three options. **A**: the edit sets w alone and replaces only the components that assign the ports it sets, as amendment 1.07 words the edit of the first test. It costs the verdict of point 11 below: where every edit of C that sets w also sets another port or changes a rule, w is not downstream. **B**: the edit replaces only the components that assign the ports it sets and sets w without setting u, other ports allowed. It keeps those contracts, but a pure edit that sets w together with a port upstream of u moves u, so a genuinely downstream w comes out not downstream again, now through pure edits (`b1r2_roles_pure_edits.py`, claims U; on the full pure contract of its search, A and B differ in 11484 (organization, pair) cases, and in each B denies a downstream verdict that A gives). **C**: later line 140 stays and the wrong verdict of claim G is reported as open; it changes nothing in what the theory claims and leaves the fault. The answer taken is A, left to the recommendation. The tests found no verdict of A that the decided content does not allow: the verdict of point 11 follows from R1.3's rule that the second condition fails where C has no part, as the later text already made it fail where C had no edit setting w without setting u, while B brings the fault back. Amendment 1.41 carries it out, and 1.09 states the parts of the condition in the same words.

The following consequences reach further than the recorded answers say, and the owner should see them.

1. **The reach of option C of R1.4 after the repair.** The claims that fidelity yields kinds are not made where declared background makes a difference. Derivation 1's singleton reading and corollary, the entailment at draft line 342, the inference at draft line 378, the eliminability sentence at draft line 769 and Attack C need it to make no difference on both sides; true cases outside that scope exist (the analysis's one-port universe has 26 faithful cases outside the corollary). Derivation 2's kind conclusion needs it only on the model side, so it covers the cases the sceptic named, with background only on the target side (`b1r_deriv2_model_side.py`: 4809 such cases); it still does not cover true cases in which model-side background makes a difference (67 of the search's cases are of one kind and not covered). Attack C keeps the two-sided scope, so it is narrower than Derivation 2's claim; the mathematical-error clause covers the rest (section 4).
2. **What counts towards an absent dependence (R1.2 option A, ruling 3).** Only edits count as holdings towards absence, although a declared fixed boundary may show a dependence (later line 146). Absence cannot be reached where some other port has an infinite domain or no assigning component, and, with the definition of setting, where some other port has a one-valued domain, since such a port cannot be set (`b1r_roles_setting.py`, claim F). In Part VII's real-valued shadow example every dependence that no comparison shows is unknown. With one boundary per comparison, the condition does not ask that the holdings sit at the boundary where a dependence would show; the scripts use one boundary and did not test this.
3. **Adding pairs can unsettle a role (R1.1 with R1.3, ruling 4).** Adding to a contract one pair that sets w at a boundary whose unedited pair the contract lacks turns a settled downstream into unknown; draft line 150 now says so without ambiguity (`b1r_roles_setting.py`, claim D).
4. **The rule for unknown parts is stated for roles only (ruling 4).** Draft line 150 speaks of a role built from parts. Later line 219, which leaves an assessment unsettled where a component relation is unstated, is unchanged; batch 2 decides how an unsettled part of the account's verdict combines with a failed one, and R1.3 is reopened if that answer differs.
5. **Deletion and setting stay two operations (ruling 1).** A target set is a proper subset of the port's domain, so deleting a component sets no port. The block witness of non-circular dependence, the input role and the port-setting clauses of correspondences and kinds give what they gave on the later text's reading.
6. **Edits that also change a rule (rulings 2 and 13).** Every edit a role comparison reads replaces only the components that assign the ports it sets: the edit that sets u alone, in the first test and in the masking composite; the masker, which sets neither u nor w; their composite; every holding edit; and the edit of the second condition, which sets w alone (R1.6). The text says so at draft lines 137, 138, 140 and 144, and at draft line 150 for the parts of the second condition. No role comparison reads an edit that does more, so adding to a contract a pair whose edit is not pure changes no verdict on dependence, absence or downstream (`b1r2_roles_pure_edits.py`, exhaustively over the universe it states). Such an edit may still make a port an input, since the input role (later line 135, unchanged) asks only that the edit set the port alone and replace its assigning component; no direction verdict reads the input role.
7. **Correspondences are invertible by definition (ruling 5).** A correspondence now acts on edits and on boundaries by one-to-one maps, so Derivation 1's hypothesis 3 asks the same of the translation. A translation that is one-to-one on pairs but sends two edits to one edit is no longer a correspondence, and kind claims across it are not made.
8. **The list of declared inputs is shorter by one item (ruling 8).** Part VI's restriction operation is fixed by its paragraph, and draft line 712 no longer lists it.
9. **Where the exclusions of Derivation 10 bind (ruling 10).** The in-line edits whose exchanged counterparts leave the line are stated exclusions of the extended contract only (draft line 841). The sensory contract and the history are not bound by them; the transitions that leave the line remain outside every contract of the derivation, as later line 834 says.
10. **How Derivation 10 translates displacements (ruling 11).** With the definition of setting, the derivation's transport must translate a displacement or velocity edit after the first step into a change of the persistence component's rule, and the derivation now says so (draft line 841). Its translation therefore does not send port-setting edits to port-setting edits, which nothing in the derivation needs.
11. **A contract whose only edits that set w do more (R1.6 option A).** Where every edit of C that sets w also sets another port, or also changes a rule, the second condition has no part and fails, so w is not downstream of u, settled, even where w is genuinely downstream (`b1r2_roles_pure_edits.py`, claims G and O). The later text made downstream fail in the same way where C had no edit setting w without setting u; option A extends that to contracts that set w only together with other ports. Under option B the contract of claim O gives downstream.

## 10. What was not checked

- No proof was checked mechanically. The scripts search small organizations (one to four ports, two or three values, a few edits); `b1r_correspondence.py` and `b1r2_roles_pure_edits.py` are exhaustive over the small universes they state, and the others are random or hand-built.
- Derivation 11 was checked only as section 4 says; the rest of it is left to batch 3.
- Question fidelity (A) induces the query on the assembled organization through π (later text line 348); with (F2) projected it should be read through the projection after π. The second batch holds the finding on (A).
Later text line 348: "if two in-scope target valuations have the same image, they must have the same query answer"
- "Assigns" stays undefined. The definition of setting a port at draft line 121 speaks of the component assigning the port. In Derivation 10 both an initial-state component and a persistence component constrain a thing's first position, and whether an initial-state component assigns position and velocity together, so that setting one would drop the other, is not stated. `b1r_deriv10_displacement.py` reads the target's continuity components as one per step, with velocity carried forward step by step; the later text does not say how velocity is carried.
- Derivation 10 does not say whether an occlusion hides its cell at every step. The two runs of draft line 841 come out as stated only if it does, and the script reads it that way.
- Under R1.2 option A more roles come out unknown. A contract that holds the other ports only through boundaries, never by edits, is never exhaustive, so it leaves every absent dependence unknown.
- Part VI's examples of redundant routes and interference stipulate their supports, and no organization realizing them under the amended (S) was built.
- Ruling 11 asked whether Derivation 10's claims need the translation of displacements stated. They do: the derivation asserts that its transport is faithful under (F1), and with the definition of setting the only port-setting translation of a displacement fails (F1) (`b1r_deriv10_displacement.py`), so the faithfulness claim rests on a translation the text did not name. Amendment 1.40 names it.
- The kernel and the test suite were not run, and the harness was not imported. Section 8 rests on the analysis's code runs.

## 11. Repair round

One fresh research agent made this round, LLM-assisted, on the sceptic's verdicts in `04_verdicts.md` and the rulings recorded with the batch. It re-ran the sceptic's three scripts, which pass, and confirmed each objection on its case before correcting anything.

| Amendment | What the sceptic faulted | What was done | Why, in one sentence |
|---|---|---|---|
| 1.04 | A target set could be the whole domain, so deleting a port's assigning component set that port. | corrected | A target set is a proper subset of the domain, so a deletion sets no port and the block witness, the input role and the port-setting clauses give what they gave before (`b1r_roles_setting.py`, claims A). |
| 1.07 | An edit could set u alone and still change another component's rule, making an independent port downstream. | corrected | The edit must replace only the components that assign the ports it sets, so the sceptic's case 1 no longer gives downstream (claims B). |
| 1.08 | Holding edits that also change a rule met the exhaustive condition and made a real dependence absent. | corrected | The masker and every holding edit must replace only the components that assign the ports they set, in the same phrase as 1.07, so case 2 gives unknown and pure holdings show the dependence (claims C). |
| 1.09 | Its first sentence covered every verdict built from parts, against later line 219, and it leaned on an undefined unknown value for the second condition. | corrected | The rule speaks of a role built from parts, a part whose comparison is not supplied is unknown, and the second condition's parts and their three values are stated; D-03 is removed from its findings. |
| 1.10 | The added reason that inverses are correspondences was false, since the identity clause and the action on edits ran one way. | corrected | The edit and boundary maps are one-to-one, which makes every clause run both ways, and the false reason is replaced by the later text's own sentence (`b1r_correspondence.py`). |
| 1.13 | Derivation 11's (F1) displays still lacked the projection. | new amendment | Amendments 1.38 and 1.39 put the projection into the displays at later lines 871 and 875; 1.13 itself is unchanged. |
| 1.14 | The new definition of constrains was used by nothing. | corrected | The defining clause is dropped, since defining the phrase of 1.17 through it would not be shorter. |
| 1.16 | Derivation 11's composite (F2) still lacked the projection. | new amendment | Amendment 1.37 puts the projection into the display at later line 866; 1.16 itself is unchanged. |
| 1.19 | It left the restriction operation declared, here and at later line 712, though the paragraph fixes it. | corrected | Nothing about the restriction is left to declare, so the words are removed here and, by the new amendment 1.36, from the list of declared inputs. |
| 1.36 | Later line 712 still listed the restriction operation (a restating sentence the drafter missed). | new amendment | It removes the item from the list of declared inputs. |
| 1.31 | Its background hypothesis was stronger than the proof needs (section 5 of the verdicts; ruling 9). | corrected | The hypothesis asks only that background make no difference on the model side, which the argument and `b1r_deriv2_model_side.py` show is enough. |
| 1.17 | (matching change for 1.31) | corrected | It defines the model-side half of "makes no difference" that 1.31 and 1.32 use; the definition of the whole phrase is unchanged in content. |
| 1.32 | (matching change for 1.31) | corrected | The proof reads the signatures off Derivation 1's display under the model-side hypothesis, since Derivation 1's singleton sentence needs both sides; its decision line now names R1.4. |
| 1.26, 1.27 | (matching change for 1.10) | corrected | Hypothesis 3 asks τ and σ to be one-to-one on the edits and boundaries of C, so that the translation is a correspondence under the corrected definition. |
| 1.34 | The exclusions bound every contract of Derivation 10, not only the extended one (ruling 10). | corrected | The exclusions are stated where the extended contract is named (later line 840) and bind it alone, in fewer words than before; 1.33 is unchanged and 1.35 now replaces the line 1.34 produces. |
| 1.35 | (matching change for 1.34) | corrected | Its old text is the line 1.34 now produces; its new words are unchanged. |
| 1.40 | Under the definition of setting, a displacement translated as a setting of a port fails (F1) (sceptic's section 8; ruling 11). | new amendment | Derivation 10 says that its transport translates displacement and velocity edits after the first step into changes of the persistence component's rule (`b1r_deriv10_displacement.py`). |
| table of outcomes | D-03 recorded "By: none" while 1.09 listed it; A-09 and A-13 amended only once the corrections are made. | table corrected | D-03 does not stand and 1.09 now answers A-09 and the unchecked item (a); A-09 and A-13 are amended by the corrected amendments, and A-13 also by 1.40. |
| section 9 | It sent nothing to the owner. | table corrected | Section 9 now lists the consequences named in the rulings and found in this round. |

What could not be repaired in this round, and is open:

- Closed by the second correction below: the edit of the second downstream condition (later line 140), which sets w, may carry a changed rule, and then a genuine downstream port can come out not downstream (`b1r_roles_setting.py`, claim G).
- The prose of Derivation 11 at draft line 878 still says the step yields the model's solution set rather than its projection; the ruling confined this batch to the displays, and batch 3 re-checks the derivation as a whole.

### Second correction

The re-check in section 9 of `04_verdicts.md` passed the repair round except the role definitions of Part II, where an edit that does more than set its port still decided a direction verdict in two places. One research agent, LLM-assisted, made this correction under ruling 2 and the new ruling 13 (question R1.6, section 9). It re-ran `sceptic/sk_b1r_masker_recheck.py` and `b1r_roles_setting.py`, which pass, surveyed every edit the role paragraphs mention, and checked the corrected words with `b1r2_roles_pure_edits.py`.

| Amendment | What was faulted | What was done | Why, in one sentence |
|---|---|---|---|
| 1.08 | Its sentence that pure edits may serve as the masker permitted without requiring, so the unchanged masking paragraph still admitted a masker that sets u′ and changes a rule, and an independent port came out downstream (`sk_b1r_masker_recheck.py`, claims M1 to M4). | corrected | The sentence now only draws the consequence that no port need be known in advance to mask, and the requirement moves to the masking paragraph, so the text has one definition of the masker. |
| 1.42 | (the same fault, in the masking paragraph at later line 142) | new amendment | The edit on u is the edit of the first test, and the masker, which sets neither u nor w, the edit on u and their composite each replace only the components that assign the ports they set, so the sceptic's masker supplies no comparison (`b1r2_roles_pure_edits.py`, claims M). |
| 1.41 | The edit of the second condition (later line 140) could carry a changed rule, so a genuinely downstream port came out not downstream (claim G of `b1r_roles_setting.py`). | new amendment | Under R1.6 option A the edit sets w alone and replaces only the components that assign the ports it sets, so a rule change riding on it no longer decides the verdict (claims G), and a pure edit that sets w with a port upstream of u is not read either (claims U). |
| 1.09 | (matching change for 1.41) | corrected | The parts of the second condition are the pairs whose edit sets w alone, replacing only the components that assign the ports it sets, in the words of 1.41. |
| sections 2, 4, 5, 7, 8, 9 and 10 | (restating the corrected conditions) | corrected | They name the new amendments, R1.6 and its consequence, and the new script; point 6 of section 9 no longer lists the second condition's edit as open. |

Every place in the draft that uses the two corrected conditions was re-read. Draft lines 146, 148 and 150 build output, observation and the rule for parts on them and still hold; Part VII's production and direction (draft line 445) uses only edits that set one port alone, so its verdicts stand; draft line 368 uses "downstream" of values in the target, not the role. No derivation or worked example restates either condition.

Still open after the second correction:

- The text does not say what a composite of two edits sets or replaces, since composition in \(A\) is abstract. The masking paragraph and the holding condition require the composite itself to replace only the components that assign the ports it sets, but not that it set exactly the ports its two edits set; the scripts read a composite as replacing what its two edits replace.
- The input role (later line 135, unchanged) admits an edit that sets the port alone and also replaces other components. No direction verdict reads the input role, so this is outside the fault corrected here.
- Under R1.6 option A, a contract whose only edits that set w also set other ports, or also change a rule, leaves w not downstream, settled (section 9, point 11).
- The items above that remain open: the prose of Derivation 11 at draft line 878.
