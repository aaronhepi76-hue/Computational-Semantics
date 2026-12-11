---
title: "CFS revision, batch 1 (the base): amendments"
created: 2026-12-11
status: draft
method: "LLM-assisted. One research agent wrote the amendments from the analysis of the batch and the answers recorded in the ledger, checked by script that each applies to the draft as it stood, and re-checked the derivations and attacks the batch touches against the amended text. It did not run the kernel or the test suite, and its finite-case scripts search small organizations only, so they are evidence and not proofs. A sceptic then judged every amendment; the verdicts are in 04_verdicts.md. If the sceptic faulted an amendment, one repair round followed, and the last section of this file records it. The repository owner has not approved any amendment."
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
| 1.04 | replace | 123 | A-13 | wording | Defines setting a port to a target set (the replaced component's relation becomes the cylinder on that port) and the word port-setting, which clause 4 of the kind relation and the correspondences use undefined. |
| 1.05 | replace | 129 | A-14 | wording | States that both background sets are disjoint from the active components, so that removing an active component in Part VI always removes it. |
| 1.06 | replace | 137 | D-12 | R1.1 | Every pair a role comparison reads, the unedited pair at its boundary included, must be in the contract; a comparison with a missing pair establishes nothing. |
| 1.07 | replace | 139 | A-09 | wording | The edit the first downstream test uses must set u alone, as the definition of input already requires; an edit that also sets w does not make an independent w downstream. |
| 1.08 | replace | 146 | A-09 | R1.2 | Any edit that sets other ports may serve as the masker, and a dependence no supplied comparison shows is absent only when the contract holds every set of the other ports at every combination of single values, for every value of u; otherwise it is unknown. |
| 1.09 | insert_after | 150 | A-09, D-03 | R1.3 | Adds one rule for a verdict built from parts some of which are unknown (settled where every way of settling them agrees, unknown otherwise) and applies it to downstream, output and observation. |
| 1.10 | replace | 158 | A-13 | wording | A correspondence preserves port-setting edits in both directions, so that its inverse is again a correspondence, as the symmetry of kinds at later line 170 requires. |
| 1.11 | replace | 330 | A-11 | wording | Restores a ground for the sentence on parts that do no work: the conditions read the model only through the two restrictions, so a part outside the active set and both background sets is evaluated by no check. |
| 1.12 | replace | 332 | A-10, D-06 | wording | Says in the statement of component fidelity that the anchor side includes the target's subnetwork background and that the model side is projected onto the ports of U. |
| 1.13 | replace | 334 | A-10 | wording | Projects the right side of (F1) onto the ports of U, so that the two sides lie in one space when subnetwork background reaches further ports. |
| 1.14 | replace | 336 | A-10, D-06 | wording | States the single-component case as the one join rule of Part II with its projection, and reads constrains as changing that projection. |
| 1.15 | replace | 338 | N1-01 | wording | Names the ports of the assembled organization, on which global fidelity compares the two sides. |
| 1.16 | replace | 340 | N1-01 | wording | Projects the target side of (F2) onto the ports of the assembled organization, so that a model port outside every active and background component does not put the two sides in different spaces. |
| 1.17 | replace | 342 | A-01 | R1.4 | Limits the claim that (F1) gives each component its anchor's signature to components on which declared background makes no difference, and defines that phrase. |
| 1.18 | replace | 378 | A-01 | R1.4 | Limits the argument that a same-kind anchoring condition is redundant or unevaluable to components on which declared background makes no difference, and says it is not claimed elsewhere. |
| 1.19 | replace | 407 | A-07 | wording | Part VI's restriction keeps both background sets in the roles Part II gives them, so that the support verdict at the full active set is the account verdict; it does not borrow Part II's subnetwork notation. |
| 1.20 | replace | 410 | A-07 | wording | Writes the support condition (S) as Account evaluated on E with W as the active set, in place of Part II's subnetwork restriction E\|W. |
| 1.21 | replace | 718 | D-12 | R1.1 | The dependence order says that roles depend on the contract whose pairs their comparisons read. |
| 1.22 | replace | 731 | A-01, A-02 | R1.4 | Attack C refutes Derivations 1 and 2 only with a case inside their claim, so the case must concern components on which declared background makes no difference. |
| 1.23 | replace | 754 | A-10 | wording | Derivation 1's display restates (F1), so its model side takes the same projection onto the ports of U. |
| 1.24 | replace | 756 | A-01 | R1.4 | The left-hand side is a component's signature only where declared background makes no difference to it, so the singleton sentence says so. |
| 1.25 | replace | 758 | A-01 | R1.4 | Scopes the short statement of the corollary to components on which declared background makes no difference. |
| 1.26 | replace | 764 | A-13 | wording | Hypothesis 3 asks the translation to preserve replacement and port-setting edits in both directions, as the kind relation's clauses 3 and 4 and the two-way correspondences require. |
| 1.27 | replace | amendment 1.26 | A-01 | R1.4 | Adds a fourth hypothesis to the corollary: declared background makes no difference to k. |
| 1.28 | replace | 766 | A-01 | R1.4 | Gives the reason for the fourth hypothesis beside the reasons for the other three. |
| 1.29 | replace | 768 | A-01 | R1.4 | Scopes the claim that eliminating the word kind loses no case to components on which declared background makes no difference. |
| 1.30 | replace | 772 | A-02 | wording | Adds to Derivation 2's kind conclusion the hypotheses Derivation 1 needs and Derivation 2 omitted: value bijections, replacement alignment and port-setting alignment. |
| 1.31 | replace | amendment 1.30 | A-02 | R1.4 | Adds to Derivation 2's kind conclusion the hypothesis that declared background makes no difference to the corresponding components. |
| 1.32 | replace | 774 | A-02 | wording | The proof says that the added alignment and value conditions supply the clauses of the kind relation that the signature does not. |
| 1.33 | replace | 834 | D-07 | wording | Says that the target layer declares none of the initial-state components as background, so they do not enter the anchors' checks. |
| 1.34 | replace | amendment 1.33 | B-01 | R1.5 | The contract is the exchange-closed part of the in-line edits: edits that stay on the line but whose counterpart for the other thing would leave it are listed as exclusions too. |
| 1.35 | replace | 840 | D-07 | wording | Says that the model's initial-state components are assembly background, as inputs are, so that declared background makes no difference to the persistence components and Derivation 1 applies to them. |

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
- reason: Defines setting a port to a target set (the replaced component's relation becomes the cylinder on that port) and the word port-setting, which clause 4 of the kind relation and the correspondences use undefined.

OLD
~~~text
For a subnetwork \(K\subseteq J\), \(\operatorname{Sol}_K(a,b)\) is defined in the same way on the ports of \(K\) alone. Taken over all subnetworks, these sets form the organization's **solution presheaf**: each \(K\) is assigned \(\operatorname{Sol}_K(a,b)\), and when \(K\subseteq K'\), projecting a solution of \(K'\) onto the ports of \(K\) gives a solution of \(K\). (O) is its value on the whole, the limit of the component relations: the valuations that every component accepts at once. A deleted component imposes the full relation on its ports. An edit that sets a port replaces the component assigning that port; it does not add an equation beside an incompatible one. A changed rule is a changed component.
~~~

NEW
~~~text
For a subnetwork \(K\subseteq J\), \(\operatorname{Sol}_K(a,b)\) is defined in the same way on the ports of \(K\) alone. Taken over all subnetworks, these sets form the organization's **solution presheaf**: each \(K\) is assigned \(\operatorname{Sol}_K(a,b)\), and when \(K\subseteq K'\), projecting a solution of \(K'\) onto the ports of \(K\) gives a solution of \(K\). (O) is its value on the whole, the limit of the component relations: the valuations that every component accepts at once. A deleted component imposes the full relation on its ports. An edit **sets** a port \(v\) to a **target set** \(S_v\subseteq X_v\) when it replaces the component assigning \(v\) by the relation \(\{z:z_v\in S_v\}\) on that component's footprint, which constrains \(v\) alone; it does not add an equation beside an incompatible one. An edit that sets some port is **port-setting**. A changed rule is a changed component.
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
- reason: The edit the first downstream test uses must set u alone, as the definition of input already requires; an edit that also sets w does not make an independent w downstream.

OLD
~~~text
- some edit \(a_u\) in \(C\) that sets \(u\) changes the values \(w\) takes, \(\operatorname{proj}_w\operatorname{Sol}_D(a_u,b)\neq\operatorname{proj}_w\operatorname{Sol}_D(1,b)\); and
~~~

NEW
~~~text
- some edit \(a_u\) in \(C\) that sets \(u\) alone changes the values \(w\) takes, \(\operatorname{proj}_w\operatorname{Sol}_D(a_u,b)\neq\operatorname{proj}_w\operatorname{Sol}_D(1,b)\); and
~~~

### Amendment 1.08

- kind: replace
- later lines: 146
- findings: A-09
- decision: R1.2
- derivations: Part VII production and direction
- reason: Any edit that sets other ports may serve as the masker, and a dependence no supplied comparison shows is absent only when the contract holds every set of the other ports at every combination of single values, for every value of u; otherwise it is unknown.

OLD
~~~text
A boundary condition that fixes the masker may play the role of \(a_m\) when the contract admits both comparisons and the boundary itself is not chosen after seeing the answer. Masking requires a genuine port-setting intervention or a declared fixed boundary, not observational selection on a downstream collider. Where the contract supplies no such comparison, the masked role is unknown rather than absent.
~~~

NEW
~~~text
A boundary condition that fixes the masker may play the role of \(a_m\) when the contract admits both comparisons and the boundary itself is not chosen after seeing the answer. Masking requires a genuine port-setting intervention or a declared fixed boundary, not observational selection on a downstream collider. Any edit that sets ports other than \(u\) and \(w\) may serve as \(a_m\), so no port need be known in advance to mask. Where no comparison \(C\) supplies shows that the values \(w\) takes depend on \(u\), the dependence is absent if those comparisons exhaust the ways of holding the other ports: for every set of ports other than \(u\) and \(w\), the empty set included, every choice of a single value for each of them and every value \(x\) of \(u\), \(C\) contains, at one boundary, both an edit that sets exactly those ports to those values (the identity, for the empty set) and its composite with an edit that sets \(u\) alone to \(\{x\}\). Otherwise the dependence is unknown rather than absent.
~~~

### Amendment 1.09

- kind: insert_after
- later lines: 150
- findings: A-09, D-03
- decision: R1.3
- derivations: Part VII production and direction
- reason: Adds one rule for a verdict built from parts some of which are unknown (settled where every way of settling them agrees, unknown otherwise) and applies it to downstream, output and observation.

ANCHOR
~~~text
A port \(v\) is an **observation** of \(u\) when it is downstream of \(u\) and \(A\) contains an edit that alters the relation reporting \(v\) without altering \(u\): change only the reading, and the reported part stays as it was. The direction of an organization is a consequence of which edits it admits and how its solutions move under them, not a stipulation about which way an equation is read.
~~~

NEW
~~~text
A verdict built from parts, some of them unknown, is settled wherever every way of settling the unknown parts gives the same verdict, and is unknown otherwise. Downstream is the conjunction of the dependence and its second condition, and output and observation are conjunctions that include the downstream roles they need, so each of them fails where one of its parts fails, holds where all its parts hold, and is unknown otherwise.
~~~

### Amendment 1.10

- kind: replace
- later lines: 158
- findings: A-13
- decision: wording
- derivations: 1, 2, 10
- reason: A correspondence preserves port-setting edits in both directions, so that its inverse is again a correspondence, as the symmetry of kinds at later line 170 requires.

OLD
~~~text
Signatures are compared through a relabelling that disturbs nothing else the contracts record. A **correspondence** between contracts \(C\) and \(C'\), of the same or different organizations, is a one-to-one map \(\alpha\) from \(C\) onto \(C'\), acting on edits and boundaries separately, that sends the identity edit to the identity edit, respects composition (two edits compose exactly when their images do, and the composite goes to the composite of the images), and sends port-setting edits to port-setting edits. Correspondences used as isomorphisms have inverses; their composition is the correspondence composed in the obvious order.
~~~

NEW
~~~text
Signatures are compared through a relabelling that disturbs nothing else the contracts record. A **correspondence** between contracts \(C\) and \(C'\), of the same or different organizations, is a one-to-one map \(\alpha\) from \(C\) onto \(C'\), acting on edits and boundaries separately, that sends the identity edit to the identity edit, respects composition (two edits compose exactly when their images do, and the composite goes to the composite of the images), and sends an edit to a port-setting edit exactly when the edit is itself port-setting. Correspondences used as isomorphisms have inverses, which are again correspondences because each of these conditions runs both ways; their composition is the correspondence composed in the obvious order.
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
- reason: States the single-component case as the one join rule of Part II with its projection, and reads constrains as changing that projection.

OLD
~~~text
For a single component \(k\), the right-hand side is its own relation together with any declared subnetwork background that constrains it. Background cannot be used selectively to make singleton and group checks agree.
~~~

NEW
~~~text
For a single component \(k\), the right-hand side is its own relation together with the declared subnetwork background, projected onto \(V_k\); background constrains \(k\) exactly where it changes this projection. Background cannot be used selectively to make singleton and group checks agree.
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
- reason: Limits the claim that (F1) gives each component its anchor's signature to components on which declared background makes no difference, and defines that phrase.

OLD
~~~text
(F1) prevents an assembled match from hiding a wrong decomposition and, because it ranges over every grouping of the active components, it prevents a group of locally correct pieces from hiding a constraint they share. (F2) checks the whole target, including any part of it that no component is anchored to. Together they are fidelity at every level the contract reaches. In the terms of Part II, (F1) says that the translations carry the target's solution presheaf, read through the anchors, onto the model's. By (K), (F1) entails that every active component has the signature of its anchor, translated by \(\phi_k\); the further conditions under which this is kind correspondence are stated in Derivation 1.
~~~

NEW
~~~text
(F1) prevents an assembled match from hiding a wrong decomposition and, because it ranges over every grouping of the active components, it prevents a group of locally correct pieces from hiding a constraint they share. (F2) checks the whole target, including any part of it that no component is anchored to. Together they are fidelity at every level the contract reaches. In the terms of Part II, (F1) says that the translations carry the target's solution presheaf, read through the anchors, onto the model's. By (K), (F1) entails that every active component \(k\) on which declared background **makes no difference** has the signature of its anchor, translated by \(\phi_k\). Background makes no difference to \(k\) when, at every pair of \(C\), joining the declared subnetwork background of \(E\) leaves \(k\)'s relation at the translated pair unchanged once projected onto \(V_k\), and joining that of \(D\) leaves the joint solutions of \(k\)'s anchors unchanged once projected onto their exposed ports; where it makes a difference, (F1) equates relations joined with background, not signatures. The further conditions under which this is kind correspondence are stated in Derivation 1.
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
- reason: Part VI's restriction keeps both background sets in the roles Part II gives them, so that the support verdict at the full active set is the account verdict; it does not borrow Part II's subnetwork notation.

OLD
~~~text
Fix \(\mathcal E=(E,p,t,\Gamma)\) and a declared restriction operation. For \(W\subseteq\Gamma\), let \(E|W\) retain the commitments in \(W\) with the named background fixed, and let \(t|_W\) be the transport restricted to them. Define
~~~

NEW
~~~text
Fix \(\mathcal E=(E,p,t,\Gamma)\) and a declared restriction operation. For \(W\subseteq\Gamma\), let \(t|_W\) be the transport restricted to the commitments in \(W\), and evaluate (E) with \(W\) as the active set and both background sets in the roles Part II gives them, so that the commitments of \(\Gamma\) outside \(W\) enter no check and the evaluation at \(W=\Gamma\) is \(\operatorname{Account}(\mathcal E)\). Define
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
- reason: Hypothesis 3 asks the translation to preserve replacement and port-setting edits in both directions, as the kind relation's clauses 3 and 4 and the two-way correspondences require.

OLD
~~~text
3. the translation of \(C\) is one-to-one onto its image contract and preserves identity, composition, component replacement, and port-setting edits with their corresponding target sets.
~~~

NEW
~~~text
3. the translation of \(C\) is one-to-one onto its image contract and preserves, in both directions, identity, composition, component replacement, and port-setting edits with their corresponding target sets.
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
3. the translation of \(C\) is one-to-one onto its image contract and preserves, in both directions, identity, composition, component replacement, and port-setting edits with their corresponding target sets.
~~~

NEW
~~~text
3. the translation of \(C\) is one-to-one onto its image contract and preserves, in both directions, identity, composition, component replacement, and port-setting edits with their corresponding target sets;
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
- reason: Adds to Derivation 2's kind conclusion the hypothesis that declared background makes no difference to the corresponding components.

OLD
~~~text
**Claim.** Two candidates \(\mathcal E=(E,p,t,\Gamma)\) and \(\mathcal E'=(E',p,t',\Gamma')\) for the same \(p\) that both satisfy (F1), (F2) and (A) on \(C\) agree on the contract: their answer profiles coincide, and each matches the target under every change in \(C\). If, in addition, their active components correspond one-to-one with the same anchors, by port bijections and full value-domain bijections that carry each \(\phi_k\) onto its counterpart, the two translations of \(C\) correspond one-to-one in a way that respects its structure, and corresponding edits replace corresponding components together and set corresponding ports to corresponding target sets, then corresponding components are of one kind across that correspondence.
~~~

NEW
~~~text
**Claim.** Two candidates \(\mathcal E=(E,p,t,\Gamma)\) and \(\mathcal E'=(E',p,t',\Gamma')\) for the same \(p\) that both satisfy (F1), (F2) and (A) on \(C\) agree on the contract: their answer profiles coincide, and each matches the target under every change in \(C\). If, in addition, their active components correspond one-to-one with the same anchors, by port bijections and full value-domain bijections that carry each \(\phi_k\) onto its counterpart, the two translations of \(C\) correspond one-to-one in a way that respects its structure, corresponding edits replace corresponding components together and set corresponding ports to corresponding target sets, and declared background makes no difference to corresponding components (Part V), then corresponding components are of one kind across that correspondence.
~~~

### Amendment 1.32

- kind: replace
- later lines: 774
- findings: A-02
- decision: wording
- derivations: 2
- reason: The proof says that the added alignment and value conditions supply the clauses of the kind relation that the signature does not.

OLD
~~~text
*Proof.* The answer profiles coincide by (A), and the matches hold by (F2). Under the added conditions, Derivation 1 gives each pair of corresponding components the signature of the same anchor, translated by \(\phi_k\) and by its counterpart, and the port bijection carries one translation onto the other. ∎
~~~

NEW
~~~text
*Proof.* The answer profiles coincide by (A), and the matches hold by (F2). Under the added conditions, Derivation 1 gives each pair of corresponding components the signature of the same anchor, translated by \(\phi_k\) and by its counterpart, and the port bijection carries one translation onto the other; the added alignment and value conditions supply the remaining clauses of the kind relation. ∎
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
- later lines: amendment 1.33
- findings: B-01
- decision: R1.5
- derivations: 10
- reason: The contract is the exchange-closed part of the in-line edits: edits that stay on the line but whose counterpart for the other thing would leave it are listed as exclusions too.

OLD
~~~text
Stipulate a primitive layer \(P\): a bounded line of six cells, numbered 0 to 5 with neither modulo wraparound nor hard-wall clamping, watched over three steps; two things, each with a position and a velocity, the first starting at cell 1 and moving one cell a step, the second resting at cell 5; shared-form continuity components that carry each thing's position forward by its velocity, with separate components, which \(P\) does not declare as background, assigning their contingent initial positions and velocities; admitted edits: displace a thing, set a thing's velocity at a step, occlude a cell, swap the two identities, and their compositions. Transitions that would leave the bounded line are outside the contract and are listed as explicit exclusions rather than silently mapped to another cell. The sensory field is the occupancy of cells, which cells are filled, without which thing fills them; an occluded cell shows as empty. Unedited, the occupancy runs \(\{1,5\},\{2,5\},\{3,5\}\).
~~~

NEW
~~~text
Stipulate a primitive layer \(P\): a bounded line of six cells, numbered 0 to 5 with neither modulo wraparound nor hard-wall clamping, watched over three steps; two things, each with a position and a velocity, the first starting at cell 1 and moving one cell a step, the second resting at cell 5; shared-form continuity components that carry each thing's position forward by its velocity, with separate components, which \(P\) does not declare as background, assigning their contingent initial positions and velocities; admitted edits: displace a thing, set a thing's velocity at a step, occlude a cell, swap the two identities, and their compositions. Transitions that would leave the bounded line are outside the contract and are listed as explicit exclusions rather than silently mapped to another cell, and so are the edits that stay on the line but whose counterparts, with the two things exchanged, would leave it, so that the contract admits each edit addressed to one thing for the other as well. The sensory field is the occupancy of cells, which cells are filled, without which thing fills them; an occluded cell shows as empty. Unedited, the occupancy runs \(\{1,5\},\{2,5\},\{3,5\}\).
~~~

### Amendment 1.35

- kind: replace
- later lines: 840
- findings: D-07
- decision: wording
- derivations: 10, 1
- reason: Says that the model's initial-state components are assembly background, as inputs are, so that declared background makes no difference to the persistence components and Derivation 1 applies to them.

OLD
~~~text
Two responses. **Selection:** \(H_0\) is extended to include occlusions; \(\mu\) re-tunes \(t_0\) within its population. Two changes in the extended history show what re-tuning faces. Under the occlusion alone, the occupancy runs \(\{1,5\},\{5\},\{3,5\}\). Under the occlusion composed with setting the first thing's velocity to zero while it is hidden, it runs \(\{1,5\},\{5\},\{5\}\). The two agree up to the last step and differ at it, so no rule that predicts occupancy from earlier occupancy fits both. If the population's transports can only predict from occupancy, no member survives the extended history: the fidelity failure is structural, not parametric, and this is Derivation 3's qualification seen from the other side, a population that admits no survivor at the new change. A population whose variation could add a component carrying a thing through occlusion could be repaired by selection; what the construction response below adds is not structure as such but a represented target open to criticism. **Construction:** a new organization \(S_1\) is built with a persistence component per thing that carries its position and velocity through occlusion, separate components for their contingent initial states, and a transport \(t_1\) from \(P\) whose \(\lambda\) sends each persistence component to that thing's continuity subnetwork. The two persistence components share the same form of law; the asymmetric initial-state assignments do not break their kind correspondence because they are not fused into those laws. Under (F1) and (F2), \(t_1\) is faithful on the extended contract. By Derivation 1, the persistence components have the signature of things on that contract: they respond to displacement and velocity edits as things do, and are invariant under occlusion as things are. No one declared them to be "objects." They are objects because they respond as objects do to what the contract admits.
~~~

NEW
~~~text
Two responses. **Selection:** \(H_0\) is extended to include occlusions; \(\mu\) re-tunes \(t_0\) within its population. Two changes in the extended history show what re-tuning faces. Under the occlusion alone, the occupancy runs \(\{1,5\},\{5\},\{3,5\}\). Under the occlusion composed with setting the first thing's velocity to zero while it is hidden, it runs \(\{1,5\},\{5\},\{5\}\). The two agree up to the last step and differ at it, so no rule that predicts occupancy from earlier occupancy fits both. If the population's transports can only predict from occupancy, no member survives the extended history: the fidelity failure is structural, not parametric, and this is Derivation 3's qualification seen from the other side, a population that admits no survivor at the new change. A population whose variation could add a component carrying a thing through occlusion could be repaired by selection; what the construction response below adds is not structure as such but a represented target open to criticism. **Construction:** a new organization \(S_1\) is built with a persistence component per thing that carries its position and velocity through occlusion, separate components for their contingent initial states, which \(S_1\) declares as assembly background, as inputs are (Part II), so that declared background makes no difference to the persistence components (Part V), and a transport \(t_1\) from \(P\) whose \(\lambda\) sends each persistence component to that thing's continuity subnetwork. The two persistence components share the same form of law; the asymmetric initial-state assignments do not break their kind correspondence because they are not fused into those laws. Under (F1) and (F2), \(t_1\) is faithful on the extended contract. By Derivation 1, the persistence components have the signature of things on that contract: they respond to displacement and velocity edits as things do, and are invariant under occlusion as things are. No one declared them to be "objects." They are objects because they respond as objects do to what the contract admits.
~~~

## 4. Derivations and attacks after the amendments

Every status below is read off the candidate draft. The scripts are `semantics/spec/05_revision/batch_1/scripts/b1d_roles_amended.py`, `b1d_background_kinds_amended.py` and `b1d_deriv10_amended.py`; each exits 0, and each prints one line per claim. They search small organizations, so they are evidence, not proofs.

| Derivation or attack | Status | Hypothesis or scope | Script |
|---|---|---|---|
| Derivation 1, claim and corollary | holds with a hypothesis the amended text states | hypothesis 4 at draft line 765, with the term defined at draft line 342 | `b1d_background_kinds_amended.py` |
| Derivation 2 | holds with a hypothesis the amended text states | the added conditions at draft line 773; the agreement part holds as stated | `b1d_background_kinds_amended.py` |
| Derivation 10 | holds with a hypothesis the amended text states | the exchange-closed contract at draft line 835 and the placement of the initial states at draft line 841 | `b1d_deriv10_amended.py`, `b1d_background_kinds_amended.py` |
| Attack C | holds with a hypothesis the amended text states | the scope at draft line 731 | none beyond those of Derivations 1 and 2 |
| The inference of Part V that a same-kind condition is idle | holds with a hypothesis the amended text states | draft line 378 | `b1d_background_kinds_amended.py` |
| Derivation 11 | holds as stated | its own conditions, unchanged | none |
| Part VI: finite monotone theorem and block theorem | holds as stated | unchanged | `b1d_background_kinds_amended.py` (the support at the full set only) |
| Fidelity at a standard, (FS) and (FC) | holds as stated | unchanged | none |
| Part VII, production and direction | holds as stated | unchanged | `b1d_roles_amended.py` (a finite analogue) |

### Derivation 1: kind preservation

Claim and scope. The display carries the projection onto the ports of U (draft line 754), and the single-component reading and the corollary are made only for components on which declared background makes no difference.
Draft line 756: "the left-hand side is its signature, read at the translated pairs"
Draft line 765: "declared background makes no difference to"
Draft line 342: "where it makes a difference, (F1) equates relations joined with background, not signatures"

Proof sketch. Take U = {k}. (F1) at each pair of C equates the anchor's joint solutions, joined with the target's subnetwork background and projected onto the exposed ports, translated by the value maps, with the relation of k joined with the model's subnetwork background and projected onto the ports of k (draft lines 332 and 334). Hypothesis 4, as draft line 342 defines it, says that both joins leave those projections unchanged at every pair, so the two sides are the bare relations, and (F1) gives the signature equality of clause 5 of the kind relation. Hypotheses 1 and 2 give clauses 1 and 2, and hypothesis 3, which preserves replacement and port-setting edits in both directions, gives clauses 3 and 4.
Draft line 767: "Then (F1) supplies the signature equality and these conditions supply the remaining clauses of (K)"

Finite check. The one-port universe (15606 cases) has 2076 cases with (F1) and hypothesis 4, and none of them lacks one kind. It also has 540 cases with (F1) and hypotheses 1 to 3 in which background makes a difference and kind fails, so hypothesis 4 does work. A random two-port search (2243 cases with (F1) and all four hypotheses), with a crossed port map and a rule-change edit that is not a cylinder, finds no counterexample. The A-01 case is outside the claim: (F1) holds there, background makes a difference, and the components are not of one kind.

### Derivation 2: indistinguishable candidates

The agreement part is unchanged and rests on (A) and (F2); (F2) carries the projection onto the assembled organization's ports (draft line 340), and the matches still follow from it pair by pair. The kind conclusion carries the alignment and value conditions and the background hypothesis.
Draft line 773: "corresponding edits replace corresponding components together and set corresponding ports to corresponding target sets"
Draft line 775: "the added alignment and value conditions supply the remaining clauses of the kind relation"

Proof sketch. Under the added conditions each pair of corresponding components meets Derivation 1's four hypotheses with the same anchor, so each has the translated signature of that anchor. The port bijections carry one translation onto the other, which gives signature agreement between them. The two value bijections compose to a full value bijection, and the stated replacement and port-setting correspondence gives clauses 3 and 4.

Finite check. In the one-port universe, 244 pairs of candidates meet every added hypothesis and all are of one kind. 1624 pairs meet (F1) with background that makes a difference and are not of one kind, and the claim does not cover them. The A-02 replacement case (a two-port relation that is not a cylinder, which one candidate's translated edit replaces and the other's does not) has equal signatures and fails replacement alignment; it falls outside the hypotheses. The underdetermination the derivation reports is unchanged.
Later text line 776: "the same answers, by different parts."

### Derivation 10: a two-layer episode

The primitive layer's contract is closed under exchanging the two things, and its exclusions name the in-line edits whose counterparts leave the line. The initial states of the simulation layer are assembly background.
Draft line 835: "the edits that stay on the line but whose counterparts, with the two things exchanged, would leave it"
Draft line 841: "declares as assembly background, as inputs are (Part II), so that declared background makes no difference to the persistence components (Part V)"
Later text line 844: "the correspondence that exchanges each edit addressed to one thing with its counterpart for the other carries each component's signature onto the other's (Part II)"

Proof sketch. The twin-kind claim within the simulation layer uses the exchange as a correspondence of the contract with itself. The contract is closed under the exchange, so the exchange is a bijection of it that preserves identity and composition, and it sends an edit setting one thing's port to the edit setting the other's matching port to the same target set. With the initial states outside subnetwork background, each persistence component's relation is its bare law, and the two laws have one form, so signature agreement holds under the exchange. The signature claim against the target ("By Derivation 1") needs only the single-component reading of draft line 756, so it needs background that makes no difference and not hypotheses 1 to 3. Hypothesis 1 asks for a single anchor, and a continuity subnetwork with several components would not meet it.

Finite check. With velocities in −1..1, −2..2 and −3..3, single edits and compositions of two, the contract is closed under the exchange and the two things' port profiles agree port by port. At −1..1 the exclusions drop five single edits. Displacing the first thing stays in the contract and separates the transport from the relabelled rival. The three occupancy runs come out as the text states, and the occlusion composed with the velocity edit stays in the contract. On the sensory contract the last occupancy is {3,5} throughout, so non-circular dependence fails there. Each persistence component's bare law has 14 rows; joined with its initial states it has one row, and the two joined rows differ. So the placement at draft line 841 is the one under which the twin-kind claim holds.

### Attack C: reinstatement of kinds

Draft line 731: "on whose components declared background makes no difference, and that no admitted change distinguishes"

The attack's scope matches the scope of what it attacks. A case that meets the attack inside that scope refutes Derivations 1 and 2 as stated. A case in which background makes a difference is outside both the derivations' claims and the attack, and the text says what (F1) compares there (draft line 378). So the attack stays a fair test.

### Other derivations and clauses that use an amended clause

- **The inference of Part V (draft line 378).** It is scoped like the corollary of Derivation 1 and holds on the same grounds.
- **Derivation 11.** Its claim is unchanged. Its displays at later lines 866, 871 and 875 restate (F1) and (F2) without the projections of draft lines 334 and 340. The proof goes through with them: the second transport is defined on the ports of the assembled intermediate organization, so it reads the projected side of the first (F2), and the projections compose.
Later text line 877: "Projecting the first equation onto those ports and applying"
The displays themselves are not amended here (see section 10).
- **Part VI.** The finite monotone theorem and the block theorem reason only from upward closure, finiteness and the full set being a support, so the change to (S) at draft line 410 changes which sets are supports, not the proofs. At the full set, (S) is Account; the script checks this on the A-07 case.
Draft line 407: "as the active set and both background sets in the roles Part II gives them"
- **Fidelity at a standard.** The fidelity set is the set of pairs at which the equalities of (F1) and (F2) hold, so it takes the projections with them. (FS) and (FC) are unchanged in form and in proof.
- **Part VII, production and direction.** The paragraph uses downstream and output. In a finite analogue (s the product of h and t on small domains), the script finds s downstream of h and t, h and t not downstream of s, and s the output, under the amended roles definitions.
Later text line 445: "The admitted edits give it one."
- **Roles.** Every finite case the analysis used gives under the draft's wording the verdict the analysis recorded for the recorded answers, and 3558 random verdicts agree with the analysis's encoding. On full contracts no dependence comes out unknown.
Draft line 144: "Otherwise the dependence is unknown rather than absent."
Draft line 150: "is settled wherever every way of settling the unknown parts gives the same verdict"
Draft line 135: "is not supplied and establishes nothing."

## 5. Every finding of the batch and its outcome

| Finding | Outcome | By | Reason |
|---|---|---|---|
| A-01 | amended | 1.02, 1.17, 1.18, 1.22, 1.24, 1.25, 1.27, 1.28, 1.29 | R1.4 option C: (K) stays bare, (F1) keeps the subnetwork background, and every claim that fidelity yields kinds is made only where declared background makes no difference, a phrase defined at draft line 342. |
| A-02 | amended | 1.22, 1.30, 1.31, 1.32 | W1.7 puts the value, replacement and port-setting conditions into Derivation 2's kind conclusion; R1.4 adds the background hypothesis. |
| A-07 | amended | 1.19, 1.20 | W1.6: a support is evaluated with W as the active set and both background sets in their roles, so the verdict at the full set is Account. |
| A-09 | amended | 1.07, 1.08, 1.09 | W1.2 makes the first downstream bullet set u alone; R1.2 option A says when a dependence is absent and when unknown; R1.3 option A says how unknown parts combine. |
| A-10 | amended | 1.12, 1.13, 1.14, 1.23 | W1.5 projects the model side of (F1) onto the ports of U and names the target's subnetwork background on the anchor side. |
| A-11 | amended | 1.11 | W1.4 gives the idle-part sentence its ground: the conditions evaluate E only through its two restrictions. |
| A-13 | amended | 1.04, 1.10, 1.26 | W1.3 defines setting a port to a target set and port-setting edits, and makes the preservation of port-setting edits run both ways. |
| A-14 | amended | 1.05 | W1.1 makes the background sets disjoint from each other and from the active components. |
| B-01 | amended | 1.34 | R1.5 option A: the contract is closed under the exchange of the two things, and the in-line edits whose counterparts leave the line are stated exclusions. |
| C-03 | amended | 1.01, 1.03 | W1.9 states the kind criterion of Part 0 as the body's clauses. |
| D-03 | does not stand | none | The text already says that a masked role can be unknown. The unchecked item its sceptic raised (outputs and observations under an unknown role) is taken up by 1.09 under R1.3; the kernel's want of an unknown list is in section 8. |
| D-05 | harness follow-up | none | The IR has no background partition for a target; the text gives every organization one. |
| D-06 | amended | 1.12, 1.14 | W1.5 reduces the three statements of the join to one; the chained join of the code goes to section 8. |
| D-07 | amended | 1.33, 1.35 | W1.8: the initial states are not background in the primitive layer and are assembly background in the simulation layer. |
| D-08 | harness follow-up | none | The kernel's masking proviso has no counterpart in the text, whose verdict on the hand case is correct. |
| D-12 | amended | 1.06, 1.21 | R1.1 option A: both pairs of a comparison must be in C, and a comparison with a missing pair establishes nothing. |
| N1-01 | amended | 1.15, 1.16 | W1.10 projects the target side of (F2) onto the assembled organization's ports, written with a new symbol defined at draft line 338. |

## 6. Positions, register entries and choices of theory

| Ledger item | Verdict | By |
|---|---|---|
| A7 (subnetwork background joins every (F1) check) | kept | R1.4 option C |
| A11 (an untested dependence is unknown) | corrected | R1.1, R1.2, R1.3, W1.2 |
| X1 (kind relation and Derivation 1's corollary) | corrected | R1.4, W1.3, W1.7 |
| B1, CFS-S02 (kinds) | corrected | W1.3, R1.4 |
| B1, CFS-S03 (background) | kept, with corrections | W1.1, W1.4, W1.5, W1.6, W1.10 |
| B1, CFS-S04 (roles) | corrected | R1.1, R1.2, R1.3, W1.2, W1.3 |
| B1, CFS-S06 (Derivation 10 twins) | corrected | R1.5, W1.8 |
| A8 (what may be subnetwork background) | left open | none; W1.8 places the initial states of Derivation 10 only |
| C7 (chained against full join) | left open | none; code only, section 8 |
| B4 (Derivation 10's role witnesses) | left open | none |

Register entries: none. No finding of the batch is a gap of the register, and no amendment opens one.

Choice of theory T-03 (rivals that agree on a contract stay underdetermined, and the semantics reports this rather than ranking them) stays. The amendments to Derivation 2 bear only on its kind conclusion, and its agreement part and the closing sentence stand.

Problems of the comparison of the two texts: problem 1 (background enters (F1) but not (K)) is answered by R1.4 through 1.02, 1.17 and the amendments that follow it; problem 2 (Part VI's restriction) by W1.6 through 1.19 and 1.20; the first point of problem 13 (Part 0 against (K)) by W1.9 through 1.01 and 1.03. Its other two points belong to the fourth batch.

## 7. New names and new clauses

| Name or clause | Introduced by | Used by |
|---|---|---|
| setting a port to a target set; port-setting edit (draft line 121) | 1.04 | draft lines 135, 137, 144, 158; later text line 165 (clause 4 of the kind relation); draft lines 764 and 773 |
| background sets disjoint from the active components (draft line 127) | 1.05 | Part VI, draft line 407 (removing a commitment from W removes it from the check) |
| the rule that a comparison with a pair outside C establishes nothing (draft line 135) | 1.06 | draft line 144 (which comparisons C supplies); draft line 718 |
| the exhaustive-holding condition for an absent dependence (draft line 144) | 1.08 | the input, downstream, output and observation roles through draft line 150 |
| the rule for verdicts built from unknown parts (draft line 150) | 1.09 | downstream, output and observation (draft line 150 itself, later text lines 148 onward) |
| the ports of U, written V_U, on the model side of (F1) (draft line 332) | 1.12 | draft lines 334 and 754 |
| the ports of the assembled organization, written with angle brackets around Γ (draft line 338) | 1.15 | draft line 340 |
| background **makes no difference** to a component (draft line 342) | 1.17 | draft lines 378, 731, 756, 758, 765, 769, 773, 841; Part 0 (draft line 57) uses it in plain words with a pointer to Part V |
| the restricted transport t restricted to W, with W as active set (draft line 407) | 1.19 | draft line 410 |
| hypothesis 4 of Derivation 1 (draft line 765) | 1.27 | draft lines 767 and 769; Derivation 2 at draft line 773 |
| the exclusion of edits whose exchanged counterparts leave the line (draft line 835) | 1.34 | later text line 844 (the twin-kind claim) |
| the initial states as assembly background in the simulation layer (draft line 841) | 1.35 | draft line 841 itself (Derivation 1's use) and later text line 844 |

## 8. Harness follow-up

| Source | Needs | Agrees today | Size |
|---|---|---|---|
| D-03, ledger A11, R1.2, R1.3 (runs K1.3, K1.7, K1.9) | A place for unknown roles in the roles result; the exhaustive-holding test of draft line 144; the rule of draft line 150 for downstream, output and observation. On the Collider Trap the draft makes up on u and w on u unknown, where one mode reports neither and the other both. | neither | medium |
| R1.1 (run K1.3b) | A comparison with a pair outside C is not supplied and leaves the dependence unknown; one mode raises an error, the other reads the pair with a warning. | neither | small |
| D-08 (run K1.4) | Drop the proviso that skips a masker the edit on u moves; the draft makes w downstream of u in the hand case, and both modes report it not downstream. | neither | small |
| D-05 | A background partition on the target's organization, and the target's subnetwork background on the anchor side of (F1). | neither | medium |
| D-06, ledger C7 (run K1.6) | Join the full subnetwork background and project onto the ports of U, as draft lines 332 to 336 say. The two joins differ only when a disconnected background component is empty at a pair, and no suite case has one. | both | small |
| R1.4, ledger A7 (runs K1.1, K1.2) | Keep the subnetwork background in the singleton (F1) check; the strict mode refutes the A-01 singleton. | strengthened_v1 | small |
| R1.4, W1.3, W1.7, ledger X1 | A checker for the five-clause kind relation, a test of whether background makes no difference, and hypothesis-drop controls for Derivations 1 and 2. | no code | large |
| W1.6 (run K1.10) | Supports and critical blocks computed with W as the active set and both background sets in their roles. Account with the assembly background listed is certified in both modes; no code computes supports. | no code | medium |
| W1.10, N1-01 (run K1.11) | Report the projection the global check makes; both modes certify every variant. | both | small |
| W1.8, R1.5 (run K1.5) | Keep the initial states of the Derivation 10 suite as assembly background, where both modes pass every pair; build its contract closed under the exchange of the two things, with the stated exclusions. Whether the suite's contract is closed was not checked. | both | medium |

## 9. Sent back to the owner

Nothing. Every amendment carries out a recorded answer (R1.1 A, R1.2 A, R1.3 A, R1.4 C, R1.5 A) or a determined repair (W1.1 to W1.10), and no finding needs an answer that is not recorded.

## 10. What was not checked

- No proof was checked mechanically. The scripts search small organizations (one or two ports, Boolean values, one or two edits), and the two-port and roles searches are random.
- Derivation 11's displays at later text lines 866, 871 and 875 and the sentence at line 877 restate (F1) and (F2) without the projections. The proof goes through with them (section 4), but the displays are not amended here; the third batch holds the findings on that derivation.
- Question fidelity (A) induces the query on the assembled organization through π (later text line 348); with (F2) projected it should be read through the projection after π. The second batch holds the finding on (A).
Later text line 348: "if two in-scope target valuations have the same image, they must have the same query answer"
- "Assigns" stays undefined. The definition of setting a port at draft line 121 speaks of the component assigning the port, and in Derivation 10 a displacement edit sets a position that both an initial-state component and a persistence component constrain. W1.3 does not cover this part of A-13, and the modelling question predates this batch.
- Derivation 10 does not say whether an occlusion hides its cell at every step. The two runs of draft line 841 come out as stated only if it does, and the script reads it that way.
- Under R1.2 option A more roles come out unknown. A contract that holds the other ports only through boundaries, never by edits, is never exhaustive, so it leaves every absent dependence unknown.
- Part VI's examples of redundant routes and interference stipulate their supports, and no organization realizing them under the amended (S) was built.
- The kernel and the test suite were not run, and the harness was not imported. Section 8 rests on the analysis's code runs.
- The verdicts of a sceptic on these amendments were not available to this file when it was written.
