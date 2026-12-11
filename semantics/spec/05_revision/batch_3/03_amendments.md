---
title: "CFS revision, batch 3 (transports): amendments"
created: 2026-12-11
status: draft
method: "LLM-assisted. One research agent wrote the amendments from the analysis of the batch and the answers recorded in the ledger, checked by script that each applies to the draft as it stood, and re-checked the derivations and attacks the batch touches against the amended text. It did not run the kernel, the harness or the test suite, and its finite-case scripts search small universes only, so they are evidence and not proofs. A sceptic then judged every amendment; the verdicts are in 04_verdicts.md. If the sceptic faulted an amendment, one repair round followed, and the last section of this file records it. The repository owner has not approved any amendment."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
analysis: "semantics/spec/05_revision/batch_3/01_analysis.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 3 (transports): amendments

Nothing in this file edits the later text or the baseline, and no amendment is approved until the owner says so.

## 1. What this file is

This file holds the amendments of batch 3 of the repair of the later text, the batch on transports: composition and the category, populations and their bounds, lineages, the physical module's decomposition and map class, the classification of failures, equivariance, and the two-layer episode. Each amendment carries out an answer recorded in section 8 of the ledger for questions R3.1 to R3.7 (each left to the recommendation, so none is the owner's own choice) or one of the determined repairs W3.1 to W3.10 of the analysis, and the move of the normal-conditions paragraph that W3.8 proposed is not made, by ruling 4. Section 4 re-checks the derivations the amended paragraphs use, with four scripts written for the amended words and the sceptic's script, sections 5 to 10 account for every finding, position, new name, harness item and open point, and section 11 records the repair round that followed the sceptic's verdicts. The candidate draft that the quotations marked "Draft line" refer to is built with `python3 scripts/build_revision_draft.py --later semantics/claude_fable_semantics_later_text.md --amendments semantics/spec/05_revision/batch_1/03_amendments.md semantics/spec/05_revision/batch_2/03_amendments.md semantics/spec/05_revision/batch_3/03_amendments.md --out .superpowers/audit/2026-12-10-revision/revision/batch_3/candidate --date 2026-12-11`; a draft line is two less than its later-text line up to later line 150, equal to it from later line 151 to 764, and one more from later line 765 on.

## 2. Summary

| Amendment | Kind | Later lines | Findings | Decision | What changes |
|---|---|---|---|---|---|
| 3.01 | replace | 33 | B-04, B-03 | R3.2 | Part 0 says faithful transports compose under Derivation 11's conditions, and claims a category only for the objects and arrows Derivation 11 types. |
| 3.02 | replace | 246 | B-02, N3-02, B-15 | wording | Anchors lie among components outside the declared background, and an anchor whose exposed ports include every shared port is named exposure-complete. |
| 3.03 | replace | 248 | C-09, N3-05 | R3.1 | A claim that ranges over transports declares its class unless it is mechanistic; a mechanistic claim ranges over the map class the physical module supplies, narrowed by any restriction it declares; an unsupplied class is a missing input. |
| 3.04 | replace | 252 | N3-03, B-03, B-02, N3-02 | R3.2 | The composite translation projects onto the ports of the assembled source, \(V_{\langle U\rangle}\) being defined for any organization and set \(U\) of its active components; the assembled source keeps both background sets in every check; the identity transport is defined. |
| 3.05 | replace | 254 | B-15, B-03 | wording | Background compatibility ranges over every nonempty set of the last organization's active components and is read on the exposed ports of the second transport's anchors. |
| 3.06 | replace | 262 | B-11 | R3.3 | A population stated, enlarged or restricted after the unseen result makes a new claim at a new index; the clause about motive goes. |
| 3.07 | replace | 305 | B-09, C-08 | R3.4 | The verdicts of designed error, malfunction and limit classify a carrier's tracking; a physical organization's failure is classified by its operating conditions, and each verdict names its subject. |
| 3.08 | replace | 356 | C-09, N3-05 | R3.1 | Non-vacuity's last sentence speaks of a map class that is missing, not undeclared. |
| 3.09 | replace | 396 | G-01 | R3.5 | The metric, the measure between relations and the rule across groupings of a value tolerance are declared with the standard, and no composite bound is claimed beyond a declared modulus. |
| 3.10 | replace | 496 | B-13 | wording | The convention zero to the zero equals one holds at every zero exponent, and the bound for a step-indexed target is stated. |
| 3.11 | replace | 610 | C-15, G-05 | R3.6 | Derivation 3's history for a retained practice is the pairs under which the retained variant was retained; mixed lineages are recorded layer by layer, with the practice's selected provenance indexed at the lineage and represented retention given only what Part IV's clauses give. |
| 3.12 | replace | 634 | C-09 | wording | The objectivity of the physical organization is required in the stated negative sense, and no further test is stated. |
| 3.13 | replace | 636 | B-09, C-08 | R3.4 | The operating-conditions verdicts classify the physical organization, and neither they nor the tracking verdicts replace the other. |
| 3.14 | replace | 638 | C-09, N3-05 | R3.1 | The physical module supplies the decomposition and the map class; the claim may declare only a further restriction, controls are the comparison systems the claim names, and a useful contrast lies outside the class the claim ranges over. |
| 3.15 | replace | 712 | C-09, N3-05 | R3.1 | The declared inputs list a mechanistic claim's restriction of the supplied class, not its class. |
| 3.16 | replace | amendment 2.34 (draft line 714) | C-09, N3-05 | R3.1 | The missing inputs include a mechanistic claim's decomposition or map class where the physical module has not supplied it. |
| 3.17 | replace | 786 | B-05 | wording | The corollary of Derivation 3 requires one combining rule common to every member, as the aspect is. |
| 3.18 | replace | 824 | B-10 | wording | Derivation 8 transports the declared inputs and indices a claim carries along with its other data, named by examples that include the obligations of a repair. |
| 3.19 | replace | 834 | N3-04 | wording | An occluded cell shows as empty at every step. |
| 3.20 | replace | 840 | N3-04 | wording | The episode's transport \(t_1\) translates a first-step displacement or velocity edit into the same change of that thing's initial-state component, and an occlusion into the edit of the readout that shows that cell as empty at every step. |
| 3.21 | replace | 842 | N3-04 | R3.7 | The episode names the transport its representation claim applies to, from \(S_1\) to a content organization of the two things, with its contract, anchors, translation, interpretation and directed provenance. |
| 3.22 | replace | 854 | B-15 | wording | Derivation 11's condition 3 names its port set as the exposed ports of the second transport's anchors. |
| 3.23 | replace | 860 | B-03 | R3.2 | Condition 3 says that the second transport's assembled source retains both of the middle organization's background sets. |
| 3.24 | replace | 862 | B-04, B-03 | R3.2 | Derivation 11 states closure and associativity and types the objects and arrows of the category; no identity is claimed where the assembly background constrains. |
| 3.25 | replace | 866 | N3-01, N3-03 | wording | The (F2) display of Derivation 11's proof carries the projection onto the assembled source's ports. |
| 3.26 | replace | 877 | N3-01, B-15, B-04, B-02 | R3.2 | The proof of Derivation 11 uses the projected relations and adds the arguments for closure, associativity, an arrow's fidelity from its assembled source, condition 3 between objects, arrows composing to an arrow, and the identity laws. |
| 3.27 | replace | 710 | B-09, C-08 | R3.4 | The derivation order derives the malfunction and limit of a carrier's tracking from tracking and normal conditions, and those of a physical organization from its operating conditions, production and history. |
| 3.28 | replace | 718 | B-09, C-08 | R3.4 | The dependence order says the same of the two subjects. |

## 3. The amendments

### Amendment 3.01

- kind: replace
- later lines: 33
- findings: B-04, B-03
- decision: R3.2
- derivations: the category sentence; 11
- reason: The category sentence is brought into agreement with Derivation 11 as amended: faithful transports compose under its conditions, and the category is claimed only for the objects and arrows Derivation 11 types, to which Part 0 refers rather than restating them.

OLD
~~~text
An explanation is a **question-relevant organization of dependencies**, held to a target by a **transport** that is checked only by **what changes when things are changed**. The definition never asks whether a piece of the explanation "is the same kind of thing" as a piece of the world. That question has no independent content: at any level of detail, a *kind* is nothing over and above how a component responds to the changes that level admits, which of them replace it, and which set its ports to what values. Two components no admitted change can separate in these respects, under one correspondence of the changes and of the components' ports and values, are one kind at that level, whatever labels anyone attaches to them (Part II, Derivation 1). Under the exposure, background, and scope conditions of Derivation 11, organizations and the faithful transports between them form a category: a faithful model of a faithful model is a faithful model.
~~~

NEW
~~~text
An explanation is a **question-relevant organization of dependencies**, held to a target by a **transport** that is checked only by **what changes when things are changed**. The definition never asks whether a piece of the explanation "is the same kind of thing" as a piece of the world. That question has no independent content: at any level of detail, a *kind* is nothing over and above how a component responds to the changes that level admits, which of them replace it, and which set its ports to what values. Two components no admitted change can separate in these respects, under one correspondence of the changes and of the components' ports and values, are one kind at that level, whatever labels anyone attaches to them (Part II, Derivation 1). Under the exposure, background, and scope conditions of Derivation 11, faithful transports compose, so a faithful model of a faithful model is a faithful model; the organizations and faithful transports that Derivation 11 takes as objects and arrows form a category.
~~~

### Amendment 3.02

- kind: replace
- later lines: 246 (Draft line 246)
- findings: B-02, N3-02, B-15
- decision: wording
- derivations: 11; the category sentence
- reason: States that anchors lie among the source's components outside its declared background, which the disjointness of the background sets already presupposes for (F1), and ties the name exposure-complete to the property this sentence defines.

OLD
~~~text
where \(\pi:X_D\to X_E\), \(\tau\) translates edits, \(\sigma\) translates boundaries, \(\lambda\) assigns each active component \(k\) of \(E\) a nonempty anchor subnetwork \(\lambda(k)\subseteq J_D\), and \(\phi_k\) translates values on the anchor's exposed ports \(\partial\lambda(k)\) onto the ports \(V_k\) of \(k\). The exposed ports include every port the anchor shares with the rest of \(D\), so no tie to the rest of \(D\) bypasses them. The translations are assembled port by port: each port \(w\) of \(E\) is computed by one map \(\pi_w\) from a fixed set of ports of \(D\), exposed by the anchor of every active component that has \(w\); \(\pi\) is \((\pi_w)_w\), and \(\phi_k\) is \((\pi_w)_{w\in V_k}\). For a set \(U\) of active components, \(\lambda(U)\) is the union of their anchors, \(\partial\lambda(U)\) the union of their exposed ports, and \(\phi_U=(\pi_w)_{w\in V_U}\).
~~~

NEW
~~~text
where \(\pi:X_D\to X_E\), \(\tau\) translates edits, \(\sigma\) translates boundaries, \(\lambda\) assigns each active component \(k\) of \(E\) a nonempty anchor subnetwork \(\lambda(k)\subseteq J_D\) of components of \(D\) outside its declared background, and \(\phi_k\) translates values on the anchor's exposed ports \(\partial\lambda(k)\) onto the ports \(V_k\) of \(k\). The exposed ports include every port the anchor shares with the rest of \(D\), so no tie to the rest of \(D\) bypasses them; an anchor so exposed is **exposure-complete**. The translations are assembled port by port: each port \(w\) of \(E\) is computed by one map \(\pi_w\) from a fixed set of ports of \(D\), exposed by the anchor of every active component that has \(w\); \(\pi\) is \((\pi_w)_w\), and \(\phi_k\) is \((\pi_w)_{w\in V_k}\). For a set \(U\) of active components, \(\lambda(U)\) is the union of their anchors, \(\partial\lambda(U)\) the union of their exposed ports, and \(\phi_U=(\pi_w)_{w\in V_U}\).
~~~

### Amendment 3.03

- kind: replace
- later lines: 248 (Draft line 248)
- findings: C-09, N3-05
- decision: R3.1
- derivations: 8; Attack F
- reason: A claim that ranges over transports declares its class unless it is mechanistic; a mechanistic claim ranges over the map class the physical module supplies, narrowed by any restriction it declares, and a class the physical module has not supplied is a missing input for it, as an undeclared class is for any other claim that ranges over transports.

OLD
~~~text
The admissible forms of the maps \(\pi_w\) are part of the claim. A claim that ranges over transports, such as a representation claim (R), an underdetermination claim (Derivation 3) or a mechanistic claim (Part XII), declares the class of maps it ranges over, which may be the unrestricted class; an undeclared class is a missing input wherever the verdict depends on it (Part XIV). A map class may be restricted by physical, computational, descriptive, or resource constraints, but the restriction is declared before fidelity is assessed and is not selected because it produces the desired alignment. An unrestricted map class can make a fidelity result uninformative even when every equation is satisfied.
~~~

NEW
~~~text
The admissible forms of the maps \(\pi_w\) are part of the claim. A claim that ranges over transports, other than a mechanistic claim, such as a representation claim (R) or an underdetermination claim (Derivation 3), declares the class of maps it ranges over, which may be the unrestricted class; a mechanistic claim (Part XII) ranges over the admissible map class the physical module supplies, narrowed by any restriction the claim declares. For a claim that is not mechanistic, an undeclared class is a missing input wherever the verdict depends on it; for a mechanistic claim, so is a class the physical module has not supplied (Part XIV). A map class may be restricted by physical, computational, descriptive, or resource constraints, but the restriction is declared before fidelity is assessed and is not selected because it produces the desired alignment. An unrestricted map class can make a fidelity result uninformative even when every equation is satisfied.
~~~

### Amendment 3.04

- kind: replace
- later lines: 252
- findings: N3-03, B-03, B-02, N3-02
- decision: R3.2
- derivations: 11; the category sentence; graded composition
- reason: Inserts the projection onto the ports of the assembled organization in the composite translation, defining that port set for any organization and active set, states that as a source the assembled organization counts both background sets in every check (the answer recorded for R3.2, option A), so that the second transport's anchors lie in the first's active set, and gives the identity transport the non-background components as its active set.

OLD
~~~text
**Composition.** For \(t:D\to E\) with active components \(\Gamma\), and a transport \(t'=(\pi',\tau',\sigma',\lambda',(\phi'_m)_m)\) from \(E|\langle\Gamma\rangle\) to \(F\), the composite \(t'\circ t\) translates by \(\pi'\pi\), \(\tau'\tau\) and \(\sigma'\sigma\); it anchors each active component \(m\) of \(F\) to \(\lambda(\lambda'(m))\), with exposed ports \(\partial\lambda(\lambda'(m))\), and computes each port of \(F\) by composing the maps that compute it. The identity transport anchors each component to itself, with all its ports exposed.
~~~

NEW
~~~text
**Composition.** For \(t:D\to E\) with active components \(\Gamma\), and a transport \(t'=(\pi',\tau',\sigma',\lambda',(\phi'_m)_m)\) from \(E|\langle\Gamma\rangle\) to \(F\), the composite \(t'\circ t\) translates by \(\pi'\operatorname{proj}_{V_{\langle\Gamma\rangle}}\pi\), \(\tau'\tau\) and \(\sigma'\sigma\), where, for any organization and set \(U\) of its active components, \(V_{\langle U\rangle}\) is the set of ports of \(U\) and of both background sets; it anchors each active component \(m\) of \(F\) to \(\lambda(\lambda'(m))\), with exposed ports \(\partial\lambda(\lambda'(m))\), and computes each port of \(F\) by composing the maps that compute it. As the source of \(t'\), \(E|\langle\Gamma\rangle\) has both of \(E\)'s background sets as its subnetwork background and no assembly background, so every check of \(t'\) includes all of \(E\)'s declared background, and the anchors of \(t'\) lie in \(\Gamma\). The identity transport on an organization has as its active components those outside its declared background, and anchors each of them to itself, with all its ports exposed.
~~~

### Amendment 3.05

- kind: replace
- later lines: 254
- findings: B-15, B-03
- decision: wording
- derivations: 11
- reason: Names the ports on which background compatibility is required by the one set that Derivation 11's condition 3 uses, the exposed ports of the second transport's anchors, and ranges it over the same sets of active components.

OLD
~~~text
Faithful composition requires the conditions of Derivation 11. In particular, the second transport is faithful on the translated contract, and background compatibility holds: for every active \(U\) of \(F\), the source relations used by the second transport agree, on the exposed anchor boundary, with the relations used by the first transport at the corresponding subnetwork. An assembly constraint that appears in one but not the other is not silently discarded.
~~~

NEW
~~~text
Faithful composition requires the conditions of Derivation 11. In particular, the second transport is faithful on the translated contract, and background compatibility holds: for every nonempty set \(U\) of active components of \(F\), the source relations used by the second transport agree, on the exposed ports \(\partial\lambda'(U)\) of its anchors, with the relations used by the first transport at the corresponding subnetwork. An assembly constraint that appears in one but not the other is not silently discarded.
~~~

### Amendment 3.06

- kind: replace
- later lines: 262
- findings: B-11
- decision: R3.3
- derivations: 3; Attack D
- reason: Replaces the ban on changing the population after an unseen result merely to obtain a verdict, which turns on a motive, by a rule of record: a population stated or changed after the unseen result makes a new claim at a new index.

OLD
~~~text
The population \(\mathcal T\) is part of the claim and is fixed before Derivation 3 is applied: what \(H\) leaves open about \(t\) is what \(\mathcal T\) leaves open. A population may be specified by physical architecture, by a stated construction, or by an independently documented learning arrangement. It may not be enlarged or restricted after an unseen result merely to make the result appear determined or surprising. The restriction that defines \(\mathcal T\) has a provenance of its own; a population restricted by a constructed design has a constructed restriction, whatever then selects within it.
~~~

NEW
~~~text
The population \(\mathcal T\) is part of the claim and is fixed before Derivation 3 is applied: what \(H\) leaves open about \(t\) is what \(\mathcal T\) leaves open. A population may be specified by physical architecture, by a stated construction, or by an independently documented learning arrangement. A population stated, enlarged or restricted after the unseen result makes a new claim at a new index, as a narrowing adopted after a failure does (Part III): the record shows when the population was fixed, and the new claim is not the claim made before the result. The restriction that defines \(\mathcal T\) has a provenance of its own; a population restricted by a constructed design has a constructed restriction, whatever then selects within it.
~~~

### Amendment 3.07

- kind: replace
- later lines: 305
- findings: B-09, C-08
- decision: R3.4
- derivations: 4
- reason: Indexes the classification of a failure of tracking by its subject, the transport and its normal conditions, and says that a failure of the containing physical organization is classified by that organization's operating conditions, neither verdict replacing the other.

OLD
~~~text
The carrier–content relation is thus a fidelity fact with a directed history and an explicit contract interpretation. Content is fixed by production; accuracy is a matter of tracking. \(o\) is **accurate** about \(D\) at a pair when it tracks \(D\) there. A failure of tracking at a pair within the normal conditions is **designed error** when \(o\) as produced would have failed there too, as a biased detector's false alarm does, and **malfunction** when \(o\) as produced would have tracked there and \(o\) as it now is does not. A failure outside the normal conditions is a **limit**, not a malfunction. Malfunction is relative to production and history, never to a contract declared afterwards; where no population or construction fixes what a carrier was produced to be, as with some artefacts, that is a declared input (Part XIV).
~~~

NEW
~~~text
The carrier–content relation is thus a fidelity fact with a directed history and an explicit contract interpretation. Content is fixed by production; accuracy is a matter of tracking. \(o\) is **accurate** about \(D\) at a pair when it tracks \(D\) there. A failure of tracking at a pair within the normal conditions is **designed error** when \(o\) as produced would have failed there too, as a biased detector's false alarm does, and **malfunction** when \(o\) as produced would have tracked there and \(o\) as it now is does not. A failure of tracking outside the normal conditions is a **limit**, not a malfunction. These verdicts classify the carrier's tracking by its transport's normal conditions; a failure of the containing physical organization is classified by that organization's operating conditions (Part XII), and where one event receives a verdict of each kind, each names its subject and neither replaces the other. Malfunction is relative to production and history, never to a contract declared afterwards; where no population or construction fixes what a carrier was produced to be, as with some artefacts, that is a declared input (Part XIV).
~~~

### Amendment 3.08

- kind: replace
- later lines: 356
- findings: C-09, N3-05
- decision: R3.1
- reason: Brings the closing sentence of non-vacuity into agreement with the map-class clause: a mechanistic claim's class is supplied, not declared, so what leaves the assessment unsettled is a missing class, not an undeclared one.

OLD
~~~text
**Non-vacuity.** \(\operatorname{Sol}_D(1,b_0)\neq\varnothing\). The contract \(C\) is a declared subset of the admitted edits, physically admitted for an empirical question and admitted by the target structure for a formal one, and every admitted edit excluded from \(C\) is excluded by a stated scope, not silently. A contract consisting only of relabelings, or excluding every change under which the active commitments could matter to \(\mathcal Q\), does not satisfy non-circular dependence and is therefore not a contract on which an account can be claimed. An undeclared setting or map class on which the verdict depends leaves the assessment unsettled.
~~~

NEW
~~~text
**Non-vacuity.** \(\operatorname{Sol}_D(1,b_0)\neq\varnothing\). The contract \(C\) is a declared subset of the admitted edits, physically admitted for an empirical question and admitted by the target structure for a formal one, and every admitted edit excluded from \(C\) is excluded by a stated scope, not silently. A contract consisting only of relabelings, or excluding every change under which the active commitments could matter to \(\mathcal Q\), does not satisfy non-circular dependence and is therefore not a contract on which an account can be claimed. An undeclared setting, or a map class that is missing (Part IV), on which the verdict depends leaves the assessment unsettled.
~~~

### Amendment 3.09

- kind: replace
- later lines: 396 (Draft line 396)
- findings: G-01
- decision: R3.5
- derivations: graded composition
- reason: States that the metric, the measure of closeness between relations and the rule across the groupings of (F1) belong to what the claim declares with its standard, and that no bound for composites of tolerant transports is claimed beyond what a declared modulus gives.

OLD
~~~text
or states that the contrast classes cover \(C\). Whether the transport meets the standard is decided by (FS), class by class; a pair of the uncovered region at which the transport fails does not change that verdict and is not counted as a pass: the graded claim reports each such pair and is never cited as covering it. A value tolerance, which replaces the equalities of (F1) and (F2) by closeness under a declared metric on port values, is a further option; like (T2), it bounds accumulated error only with a declared modulus. An account or a representation may be claimed at a declared standard. A claim at a standard is a claim at a new index, and an exact question is not silently replaced by a graded one (Part VIII).
~~~

NEW
~~~text
or states that the contrast classes cover \(C\). Whether the transport meets the standard is decided by (FS), class by class; a pair of the uncovered region at which the transport fails does not change that verdict and is not counted as a pass: the graded claim reports each such pair and is never cited as covering it. A value tolerance, which replaces the equalities of (F1) and (F2) by closeness under a declared metric on port values, is a further option; the metric, the measure of closeness between relations that it uses and the rule by which closeness is required across the groupings of (F1) are declared with the standard, and, like (T2), it bounds accumulated error only with a declared modulus: no bound for a composite of tolerant transports is claimed beyond what such a modulus gives. An account or a representation may be claimed at a declared standard. A claim at a standard is a claim at a new index, and an exact question is not silently replaced by a graded one (Part VIII).
~~~

### Amendment 3.10

- kind: replace
- later lines: 496
- findings: B-13
- decision: wording
- derivations: (T2)
- reason: Places the convention zero to the zero equals one at every zero exponent of (T2), and states the bound that the step-by-step argument gives for a step-indexed target, with the hypotheses it needs.

OLD
~~~text
The metric supplies the triangle inequality; the Lipschitz constant is nonnegative, with \(0^0=1\) at the initial step. Where a target reacts to the system's outputs, the target, maps, and errors are indexed by the step, \(D^{(n)},S_n,\pi_n,T_n,\Lambda_n,\varepsilon_n\), and the bound is applied to that history rather than to a static target substituted for it. Without a modulus, no accumulated bound follows. An exact question is not silently replaced by an approximate one. (T2) grades the error of values along a trajectory; a standard (Part V) grades failures over the pairs of a contract. A claim declares which it uses.
~~~

NEW
~~~text
The metric supplies the triangle inequality; the Lipschitz constant is nonnegative, with \(0^0=1\) wherever an exponent is zero. Where a target reacts to the system's outputs, the target, maps, and errors are indexed by the step, \(D^{(n)},S_n,\pi_n,T_n,\Lambda_n,\varepsilon_n\), with \(T_n\) \(\Lambda_n\)-Lipschitz and \(d(\pi_{n+1}(S_nz),T_n(\pi_nz))\le\varepsilon_n\) for every \(z\), and the bound is applied to that history rather than to a static target substituted for it: \(e_n\le\bigl(\prod_{i<n}\Lambda_i\bigr)e_0+\sum_{k<n}\varepsilon_k\prod_{k<i<n}\Lambda_i\), an empty product being \(1\). Without a modulus, no accumulated bound follows. An exact question is not silently replaced by an approximate one. (T2) grades the error of values along a trajectory; a standard (Part V) grades failures over the pairs of a contract. A claim declares which it uses.
~~~

### Amendment 3.11

- kind: replace
- later lines: 610
- findings: C-15, G-05
- decision: R3.6
- derivations: 3
- reason: Names the history that Derivation 3 uses for a practice retained in a lineage, and records the provenance of a lineage whose members design variants or retain them by represented criticism layer by layer (the answer recorded for R3.6, option A, as ruling 8 of batch 3 limits it), with the retained practice's selected provenance indexed at the lineage and represented retention given only what the clauses of Part IV give.

OLD
~~~text
**Lineages.** A practice retained in a lineage by selection among variants of its carriers, which no member holds as a represented target, has selected provenance at the lineage and no owner. The history of that selection is the record of comparisons among the variants, not of changes applied to one transport. When such a history is used with the selection definitions of Part IV, the record identifies the edit–boundary pairs under which each variant was retained; a narrative about comparisons without those pairs leaves the selection claim incomplete. A member who holds the practice by relay holds a dependence with a rule's signature, not an account of why it works, and (EK) holds for no one. Where a member reconstructs the practice and its account, (G) and (EK) are assessed for that member.
~~~

NEW
~~~text
**Lineages.** A practice retained in a lineage by selection among variants of its carriers, which no member holds as a represented target, has selected provenance at the lineage and no owner. The history of that selection is the record of comparisons among the variants, not of changes applied to one transport. When such a history is used with the selection definitions of Part IV, the record identifies the edit–boundary pairs under which each variant was retained; a narrative about comparisons without those pairs leaves the selection claim incomplete. For Derivation 3, the history \(H\) of the retained practice is the set of pairs under which the retained variant was retained, as the record identifies them. A member who holds the practice by relay holds a dependence with a rule's signature, not an account of why it works, and (EK) holds for no one. Where a member reconstructs the practice and its account, (G) and (EK) are assessed for that member. Where members design some variants, or retain variants by criticism that holds the practice as a represented target, provenance is recorded layer by layer (Part IV): a designed variant has constructed provenance, owned by its designer; where the variants are retained by comparisons that no member represents, the retained practice has, at the lineage, selected provenance; retention by represented criticism is not selection at the lineage, since a member of its history represents the practice; where an episode's construction witness prepares the retained variant and the practice is available in that episode as a represented target, the variant has constructed provenance, and (G) and (EK) are assessed for the member concerned; and where there is no such episode, no provenance is assigned beyond what the clauses of Part IV give.
~~~

### Amendment 3.12

- kind: replace
- later lines: 634
- findings: C-09
- decision: wording
- reason: Says that the requirement that the physical organization come from an objective account is the stated negative test, and that the semantics states no further test of objectivity.

OLD
~~~text
**Physical organization.** \(\operatorname{Org}_{\ell,\beta}(o)\) is supplied through an objective account of the substrate's components, activities, capacities, and organization at the declared grain and boundary. It is not a free mapping chosen because it makes a target computation or explanation pass. The physical record identifies which states are distinguishable by the containing organization, which processes are available to it, and which normal operating conditions apply. A physical component may be multiply realizable while still having to supply the degrees of freedom and causal capacities that its role requires.
~~~

NEW
~~~text
**Physical organization.** \(\operatorname{Org}_{\ell,\beta}(o)\) is supplied through an objective account of the substrate's components, activities, capacities, and organization at the declared grain and boundary. Its objectivity is required in this negative sense: it is not a free mapping chosen because it makes a target computation or explanation pass, and the semantics states no further test of it. The physical record identifies which states are distinguishable by the containing organization, which processes are available to it, and which normal operating conditions apply. A physical component may be multiply realizable while still having to supply the degrees of freedom and causal capacities that its role requires.
~~~

### Amendment 3.13

- kind: replace
- later lines: 636
- findings: B-09, C-08
- decision: R3.4
- reason: Indexes the classification by operating conditions by its subject, the physical organization, and says that a failure of a carrier's tracking is classified by its transport's normal conditions, neither verdict replacing the other.

OLD
~~~text
Normal operating conditions are fixed by the physical, developmental, evolutionary, or engineered history of the containing organization. They may overlap with the normal conditions of a transport, but they are not the same field and neither may be filled in from the desired verdict. A failure under conditions the physical organization was not organized to meet is a limit; a failure under its normal operating conditions can be a malfunction when production and history support that attribution.
~~~

NEW
~~~text
Normal operating conditions are fixed by the physical, developmental, evolutionary, or engineered history of the containing organization. They may overlap with the normal conditions of a transport, but they are not the same field and neither may be filled in from the desired verdict. A failure of the physical organization under conditions it was not organized to meet is a limit of that organization; a failure under its normal operating conditions can be a malfunction of it when production and history support that attribution. These verdicts classify the physical organization; a failure of a carrier's tracking is classified by its transport's normal conditions (Part IV), and neither verdict replaces the other.
~~~

### Amendment 3.14

- kind: replace
- later lines: 638
- findings: C-09, N3-05
- decision: R3.1
- derivations: Attack F
- reason: The physical module supplies the decomposition and map class of a mechanistic claim, which declares neither and may declare only a further restriction; one the physical module has not supplied is a missing input (ruling 1 of batch 3); controls are the comparison systems the claim names; and a useful contrast is one aligned only by maps outside the class the claim ranges over.

OLD
~~~text
**Mechanistic decomposition and maps.** Where an account attributes an algorithm or organization to a physical system, the physical module supplies the decomposition and the admissible map class. The class may be constrained by causal accessibility, computational complexity, descriptive resources, or measurement practice. Any such restriction is declared before the verdict and must apply equally to the system of interest and to controls. A random or unstructured control that can be aligned only by maps outside the declared class is a useful contrast; a control aligned by an unrestricted map chosen after the fact is not.
~~~

NEW
~~~text
**Mechanistic decomposition and maps.** Where an account attributes an algorithm or organization to a physical system, the physical module supplies the decomposition and the admissible map class, and the claim declares neither; one that the physical module has not supplied is a missing input, and the verdict is unsettled where it depends on it (Part XIV). The claim may declare only a further restriction of the supplied class, such as one by causal accessibility, computational complexity, descriptive resources, or measurement practice, and a claim that declares none ranges over the whole supplied class. Any such restriction is declared before the verdict and must apply equally to the system of interest and to controls, the comparison systems the claim names. A random or unstructured control that can be aligned only by maps outside the class the claim ranges over is a useful contrast; a control aligned by an unrestricted map chosen after the fact is not.
~~~

### Amendment 3.15

- kind: replace
- later lines: 712 (Draft line 712)
- findings: C-09, N3-05
- decision: R3.1
- derivations: 6
- reason: Lists, among the declared inputs, only the restriction a mechanistic claim declares of the map class the physical module supplies, where it declares one.

OLD
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract (Part III), and, for the separate claim that a restriction is appropriate, what makes it appropriate, which no condition of an account reads (Part III); the family of variations in an assessment of support or boundary (Part VI); the system boundary, continuity and resource contract of an attribution (Part XII); the physical decomposition and admissible map class of a mechanistic claim, and the map class of any other claim that ranges over transports (Part IV); the interpretation of a representation claim (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the shared-origin and evaluator provenance of a receipt; and what a carrier was produced to be, where no population or construction fixes it (Part IV).
~~~

NEW
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract (Part III), and, for the separate claim that a restriction is appropriate, what makes it appropriate, which no condition of an account reads (Part III); the family of variations in an assessment of support or boundary (Part VI); the system boundary, continuity and resource contract of an attribution (Part XII); a mechanistic claim's restriction of the admissible map class that the physical module supplies, where it declares one (Part XII), and the map class of any other claim that ranges over transports (Part IV); the interpretation of a representation claim (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the shared-origin and evaluator provenance of a receipt; and what a carrier was produced to be, where no population or construction fixes it (Part IV).
~~~

### Amendment 3.16

- kind: replace
- later lines: amendment 2.34 (Draft line 714)
- findings: C-09, N3-05
- decision: R3.1
- reason: Adds to the missing inputs the decomposition or map class of a mechanistic claim where the physical module has not supplied it, so that the verdict is unsettled where it depends on it (ruling 1 of batch 3).

OLD
~~~text
Graded and scoped claims add their own: the standard of a graded claim (Part V), including its uncovered contrast region; the restriction of an omission claim to expected actions (Part VII); a measure over admitted states for a graded claim about information (Part VII). A verdict that depends on one of these is a verdict given the input. An input is missing when it is one of these or of the inputs above and has not been stated (the scope of a contract is missing only when the target's admitted changes have not been supplied, Part III), an index the claim needs that has not been declared, a component relation that has not been supplied (Part II), or the target's admitted changes where they have not been supplied (Part III). A verdict, whether of an account or of one of its conditions, of a role (Part II), of a standard (Part V), or of a support, critical block or boundary (Part VI), depends on its missing inputs when two joint ways of supplying them, each consistent with what has been supplied, give different verdicts; for a role, unknown is one of the verdicts compared. Where every such way gives the same verdict, that verdict is settled; otherwise the verdict is unsettled, and the semantics says so rather than choosing the input from the verdict wanted.
~~~

NEW
~~~text
Graded and scoped claims add their own: the standard of a graded claim (Part V), including its uncovered contrast region; the restriction of an omission claim to expected actions (Part VII); a measure over admitted states for a graded claim about information (Part VII). A verdict that depends on one of these is a verdict given the input. An input is missing when it is one of these or of the inputs above and has not been stated (the scope of a contract is missing only when the target's admitted changes have not been supplied, Part III), an index the claim needs that has not been declared, a component relation that has not been supplied (Part II), the decomposition or admissible map class of a mechanistic claim where the physical module has not supplied it (Part XII), or the target's admitted changes where they have not been supplied (Part III). A verdict, whether of an account or of one of its conditions, of a role (Part II), of a standard (Part V), or of a support, critical block or boundary (Part VI), depends on its missing inputs when two joint ways of supplying them, each consistent with what has been supplied, give different verdicts; for a role, unknown is one of the verdicts compared. Where every such way gives the same verdict, that verdict is settled; otherwise the verdict is unsettled, and the semantics says so rather than choosing the input from the verdict wanted.
~~~

### Amendment 3.17

- kind: replace
- later lines: 786
- findings: B-05
- decision: wording
- derivations: 3
- reason: States that the rule fixing a member's value at a composite edit from its values at the factors is common to the population, as the aspect is, which the corollary's conclusion and its proof by induction need.

OLD
~~~text
**Corollary (what the history reaches).** Suppose every member of \(\mathcal T\) depends on the pairs of \(C\) only through an **aspect** \(r:C\to R\), so that \(r(a,b)=r(a',b')\) gives every member the same value at both pairs. Then a member's values on \(H\) fix its values at every pair whose aspect occurs in \(H\), \(r^{-1}[r[H]]\), and a member that differs from \(t\) at such a pair differs from it on \(H\) too. Likewise, if every member's value at a composite edit, under a fixed boundary, is fixed by its values at the factors, then a member's values on \(H\) fix its values at every composite of edits that occur in \(H\) under that boundary. For such a population, the differing survivors the claim requires can exist only at pairs whose aspect, or whose decomposition into edits, is new to \(H\). *Proof.* Values that depend only on a quantity are equal wherever the quantity is; the second case follows by induction on the number of factors. ∎
~~~

NEW
~~~text
**Corollary (what the history reaches).** Suppose every member of \(\mathcal T\) depends on the pairs of \(C\) only through an **aspect** \(r:C\to R\), so that \(r(a,b)=r(a',b')\) gives every member the same value at both pairs. Then a member's values on \(H\) fix its values at every pair whose aspect occurs in \(H\), \(r^{-1}[r[H]]\), and a member that differs from \(t\) at such a pair differs from it on \(H\) too. Likewise, if every member's value at a composite edit, under a fixed boundary, is fixed by its values at the factors through one combining rule common to every member, as the aspect is, then a member's values on \(H\) fix its values at every composite of edits that occur in \(H\) under that boundary. For such a population, the differing survivors the claim requires can exist only at pairs whose aspect, or whose decomposition into edits, is new to \(H\). *Proof.* Values that depend only on a quantity are equal wherever the quantity is; the second case follows by induction on the number of factors. ∎
~~~

### Amendment 3.18

- kind: replace
- later lines: 824
- findings: B-10
- decision: wording
- derivations: 8
- reason: Lists the declared inputs and indices a claim carries among the data that Derivation 8 transports, naming some of them as examples, the obligations of a repair that (P) and (EK) read among them, so that a map class restricted by description is carried with the maps it admits.

OLD
~~~text
**Claim.** Transporting all carriers, relations, transports, histories, and contracts along structure-preserving bijections preserves (E), (G), (P), (EK). *Proof.* Each is a conjunction of equalities and existence claims over the transported data; bijections preserve them. ∎ Put categorically, each is stated without reference to how its objects are labelled, and such statements are carried along isomorphisms. The result does not apply to coarsenings, changed boundaries, or lost event identities.
~~~

NEW
~~~text
**Claim.** Transporting all carriers, relations, transports, histories, and contracts, with the declared inputs and indices a claim carries (among them its map class, background partition, standard, interpretation, setting, boundary, resource contract and population, and the obligations of a repair with the occasions each covers), along structure-preserving bijections preserves (E), (G), (P), (EK). *Proof.* Each is a conjunction of equalities and existence claims over the transported data; bijections preserve them. ∎ Put categorically, each is stated without reference to how its objects are labelled, and such statements are carried along isomorphisms. The result does not apply to coarsenings, changed boundaries, or lost event identities.
~~~

### Amendment 3.19

- kind: replace
- later lines: 834 (Draft line 835)
- findings: N3-04
- decision: wording
- derivations: 10
- reason: States that an occlusion hides its cell at every step, which the second run the derivation states requires.

OLD
~~~text
Stipulate a primitive layer \(P\): a bounded line of six cells, numbered 0 to 5 with neither modulo wraparound nor hard-wall clamping, watched over three steps; two things, each with a position and a velocity, the first starting at cell 1 and moving one cell a step, the second resting at cell 5; shared-form continuity components that carry each thing's position forward by its velocity, with separate components, which \(P\) does not declare as background, assigning their contingent initial positions and velocities; admitted edits: displace a thing, set a thing's velocity at a step, occlude a cell, swap the two identities, and their compositions. Transitions that would leave the bounded line are outside the contract and are listed as explicit exclusions rather than silently mapped to another cell. The sensory field is the occupancy of cells, which cells are filled, without which thing fills them; an occluded cell shows as empty. Unedited, the occupancy runs \(\{1,5\},\{2,5\},\{3,5\}\).
~~~

NEW
~~~text
Stipulate a primitive layer \(P\): a bounded line of six cells, numbered 0 to 5 with neither modulo wraparound nor hard-wall clamping, watched over three steps; two things, each with a position and a velocity, the first starting at cell 1 and moving one cell a step, the second resting at cell 5; shared-form continuity components that carry each thing's position forward by its velocity, with separate components, which \(P\) does not declare as background, assigning their contingent initial positions and velocities; admitted edits: displace a thing, set a thing's velocity at a step, occlude a cell, swap the two identities, and their compositions. Transitions that would leave the bounded line are outside the contract and are listed as explicit exclusions rather than silently mapped to another cell. The sensory field is the occupancy of cells, which cells are filled, without which thing fills them; an occluded cell shows as empty at every step. Unedited, the occupancy runs \(\{1,5\},\{2,5\},\{3,5\}\).
~~~

### Amendment 3.20

- kind: replace
- later lines: 840 (Draft line 841)
- findings: N3-04
- decision: wording
- derivations: 10
- reason: States that the transport into the simulation translates a displacement or velocity edit at the first step into the same change of that thing's initial-state component, and an occlusion of a cell into the edit of the readout that shows that cell as empty at every step, which its fidelity at the first-step and occlusion pairs requires once the readout assigns the occupancy.

OLD
~~~text
Two responses. **Selection:** \(H_0\) is extended to include occlusions; \(\mu\) re-tunes \(t_0\) within its population. Two changes in the extended history show what re-tuning faces. Under the occlusion alone, the occupancy runs \(\{1,5\},\{5\},\{3,5\}\). Under the occlusion composed with setting the first thing's velocity to zero while it is hidden, it runs \(\{1,5\},\{5\},\{5\}\). The two agree up to the last step and differ at it, so no rule that predicts occupancy from earlier occupancy fits both. If the population's transports can only predict from occupancy, no member survives the extended history: the fidelity failure is structural, not parametric, and this is Derivation 3's qualification seen from the other side, a population that admits no survivor at the new change. A population whose variation could add a component carrying a thing through occlusion could be repaired by selection; what the construction response below adds is not structure as such but a represented target open to criticism. **Construction:** a new organization \(S_1\) is built with a persistence component per thing that carries its position and velocity through occlusion, separate components for their contingent initial states and a readout component that assigns the occupancy of the cells from the things' positions, which \(S_1\) declares as assembly background, as inputs and readouts are (Part II), so that declared background makes no difference to the persistence components (Part V), and a transport \(t_1\) from \(P\) whose \(\lambda\) sends each persistence component to that thing's continuity subnetwork and whose \(\tau\) translates a displacement or velocity edit at any step after the first into a change of that component's rule from that step on, since setting the edited port would replace the whole component. The query of \(S_1\) is the occupancy of the cells at each step, read through \(t_1\). The two persistence components share the same form of law; the asymmetric initial-state assignments do not break their kind correspondence because they are not fused into those laws. Under (F1) and (F2), \(t_1\) is faithful on the extended contract, whose stated exclusions also list the edits that stay on the line but whose counterparts, with the two things exchanged, would leave it. By Derivation 1, the persistence components have the signature of things on that contract: they respond to displacement and velocity edits as things do, and are invariant under occlusion as things are. No one declared them to be "objects." They are objects because they respond as objects do to what the contract admits.
~~~

NEW
~~~text
Two responses. **Selection:** \(H_0\) is extended to include occlusions; \(\mu\) re-tunes \(t_0\) within its population. Two changes in the extended history show what re-tuning faces. Under the occlusion alone, the occupancy runs \(\{1,5\},\{5\},\{3,5\}\). Under the occlusion composed with setting the first thing's velocity to zero while it is hidden, it runs \(\{1,5\},\{5\},\{5\}\). The two agree up to the last step and differ at it, so no rule that predicts occupancy from earlier occupancy fits both. If the population's transports can only predict from occupancy, no member survives the extended history: the fidelity failure is structural, not parametric, and this is Derivation 3's qualification seen from the other side, a population that admits no survivor at the new change. A population whose variation could add a component carrying a thing through occlusion could be repaired by selection; what the construction response below adds is not structure as such but a represented target open to criticism. **Construction:** a new organization \(S_1\) is built with a persistence component per thing that carries its position and velocity through occlusion, separate components for their contingent initial states and a readout component that assigns the occupancy of the cells from the things' positions, which \(S_1\) declares as assembly background, as inputs and readouts are (Part II), so that declared background makes no difference to the persistence components (Part V), and a transport \(t_1\) from \(P\) whose \(\lambda\) sends each persistence component to that thing's continuity subnetwork and whose \(\tau\) translates a displacement or velocity edit at any step after the first into a change of that component's rule from that step on, since setting the edited port would replace the whole component, translates one at the first step into the same change of the component for that thing's initial state, and translates an occlusion of a cell into the edit of the readout component that shows that cell as empty at every step. The query of \(S_1\) is the occupancy of the cells at each step, read through \(t_1\). The two persistence components share the same form of law; the asymmetric initial-state assignments do not break their kind correspondence because they are not fused into those laws. Under (F1) and (F2), \(t_1\) is faithful on the extended contract, whose stated exclusions also list the edits that stay on the line but whose counterparts, with the two things exchanged, would leave it. By Derivation 1, the persistence components have the signature of things on that contract: they respond to displacement and velocity edits as things do, and are invariant under occlusion as things are. No one declared them to be "objects." They are objects because they respond as objects do to what the contract admits.
~~~

### Amendment 3.21

- kind: replace
- later lines: 842
- findings: N3-04
- decision: R3.7
- derivations: 10
- reason: Names the transport that the episode's representation claim applies to, from the simulation to a content organization of the two things, with its contract, anchors, translation, interpretation and directed provenance, and the account that makes up the content (the answer recorded for R3.7, option A, with ruling 2 of batch 3).

OLD
~~~text
If \(S_1\) was built by an owned subhistory containing a nontrivial binding construction, the binding of a persistence component to a continuity subnetwork, and \(S_1\) is not in the prior repertoire, then (G) holds. If it repairs the obligation "possess a deployable account of re-emergence after occlusion" while protecting "predict displacements correctly," then (P) holds; and since the account is adequate on its contract and deployable, (EK) holds.
~~~

NEW
~~~text
The representation the episode deploys is held by the carrier \(o\) whose organization at the episode's grain is \(S_1\). It names a transport \(r\) from \(S_1\) to a content organization \(Q\) of the two things: a continuity component per thing, which \(r\) anchors in that thing's persistence component with all its ports exposed, and, as assembly background, components for the things' initial states and a readout of the occupancy of the cells. \(r\) sends each port, edit and boundary of \(S_1\) to its counterpart in \(Q\); its contract \(C_o\) is the set of pairs to which \(t_1\) translates the extended contract, and the interpretation of the representation claim is \(r\)'s own translation on \(C_o\). \(r\) is faithful on \(C_o\), since at every pair the two sides of (F1) and of (F2) are counterpart relations. The content \(c\) is made up of \(Q\) and the candidate that has the question \(S_1\) answers, the transport \(t_Q\) that anchors and translates as \(t_1\) does with each part of \(S_1\) replaced by its counterpart in \(Q\), and the continuity components of \(Q\) as its active set; that candidate is an account because the candidate of \(S_1\) is one and \(r\) carries the one onto the other (Derivation 8). If \(S_1\) and \(r\) were built by an owned subhistory containing a nontrivial binding construction, the binding of a persistence component to a continuity subnetwork, which held \(P\) as a represented target and prepared \(r\) for use on \(P\), and \(c\) is not in the prior repertoire, then \(o\) represents \(c\) directed at \(P\) by (R), and (G) holds. If it repairs the obligation "possess a deployable account of re-emergence after occlusion" while protecting "predict displacements correctly," then (P) holds; and since the account is adequate on its contract and deployable, (EK) holds.
~~~

### Amendment 3.22

- kind: replace
- later lines: 854
- findings: B-15
- decision: wording
- derivations: 11
- reason: Gives the ports on which condition 3 compares relations one name, the exposed ports of the second transport's anchors, which are the intermediate ports it reads in its checks.

OLD
~~~text
3. for every nonempty \(U\subseteq\Gamma'\), let \(\mathcal P(U)\) be every intermediate port of \(E\) read by the second transport in its checks for \(U\). The source relations agree on those ports:
~~~

NEW
~~~text
3. for every nonempty \(U\subseteq\Gamma'\), let \(\mathcal P(U)=\partial\lambda'(U)\), the exposed ports of the second transport's anchors for \(U\), which are the intermediate ports of \(E\) it reads in its checks for \(U\). The source relations agree on those ports:
~~~

### Amendment 3.23

- kind: replace
- later lines: 860
- findings: B-03
- decision: R3.2
- derivations: 11
- reason: Says that the second transport's assembled source, on the left of condition 3, keeps both of the first target's background sets in its restrictions, as the composition paragraph of Part IV now defines it.

OLD
~~~text
for every \((a,b)\in C\). The left side uses the second transport's assembled source and the right side uses the subnetwork relations used by the first transport. No assembly background may introduce a constraint on \(\mathcal P(U)\) that is absent from the corresponding subnetwork relation.
~~~

NEW
~~~text
for every \((a,b)\in C\). The left side uses the second transport's assembled source, whose restrictions retain both of \(E\)'s background sets (Part IV), and the right side uses the subnetwork relations used by the first transport. No assembly background may introduce a constraint on \(\mathcal P(U)\) that is absent from the corresponding subnetwork relation.
~~~

### Amendment 3.24

- kind: replace
- later lines: 862
- findings: B-04, B-03
- decision: R3.2
- derivations: 11; the category sentence
- reason: States that the conditions are closed under composition and types the category: its objects are organizations whose assembly background constrains none of their other components and every port of which lies in a footprint, its arrows are faithful transports onto all non-background components, and no identity is claimed elsewhere (W3.3, with the answer recorded for R3.2).

OLD
~~~text
Then \(t'\circ t\) is faithful on \(C\). Organizations with their contracts, and faithful transports satisfying these conditions between them, form a category with identity transports.
~~~

NEW
~~~text
Then \(t'\circ t\) is faithful on \(C\). These conditions are closed under composition: where \(t'\) may follow \(t\) under them and \(t''\) may follow \(t'\), \(t''\) may follow \(t'\circ t\) and \(t''\circ t'\) may follow \(t\), and the two bracketings are one transport. Organizations with their contracts, and faithful transports between them, form a category with identity transports when the objects and arrows are these: an object is an organization every port of which lies in some component's footprint and whose assembly background constrains no set of its other components, that is, at every pair of its contract, joining the assembly background to any nonempty set \(U\) of the components outside its declared background, taken with the subnetwork background, leaves their joint solutions unchanged once projected onto \(V_U\); an arrow from \(D\) to \(E\) is a transport faithful on \(D\)'s contract that translates it into \(E\)'s contract, whose active components are the components of \(E\) outside its declared background and whose anchors are exposure-complete. Where the assembly background of \(E\) does constrain such a set, a transport from \(E|\langle\Gamma\rangle\) reads that constraint in its own checks, condition 3 can fail, and no identity transport at \(E\) is claimed.
~~~

### Amendment 3.25

- kind: replace
- later lines: 866 (Draft line 867)
- findings: N3-01, N3-03
- decision: wording
- derivations: 11
- reason: Inserts the projection onto the ports of the intermediate assembled organization before the second map in the chain for (F2), as the composite translation now has it.

OLD
~~~text
\operatorname{proj}_{V_{\langle\Gamma'\rangle}}\pi'\pi[\operatorname{Sol}_D(a,b)]=\operatorname{proj}_{V_{\langle\Gamma'\rangle}}\pi'[\operatorname{Sol}_{E|\langle\Gamma\rangle}(\tau(a),\sigma(b))]=\operatorname{Sol}_{F|\langle\Gamma'\rangle}(\tau'\tau(a),\sigma'\sigma(b)).
~~~

NEW
~~~text
\operatorname{proj}_{V_{\langle\Gamma'\rangle}}\pi'\operatorname{proj}_{V_{\langle\Gamma\rangle}}\pi[\operatorname{Sol}_D(a,b)]=\operatorname{proj}_{V_{\langle\Gamma'\rangle}}\pi'[\operatorname{Sol}_{E|\langle\Gamma\rangle}(\tau(a),\sigma(b))]=\operatorname{Sol}_{F|\langle\Gamma'\rangle}(\tau'\tau(a),\sigma'\sigma(b)).
~~~

### Amendment 3.26

- kind: replace
- later lines: 877
- findings: N3-01, B-15, B-04, B-02
- decision: R3.2
- derivations: 11; the category sentence
- reason: Brings the prose after the displays into line with the projected (F1), names the ports background compatibility identifies, and replaces the asserted identity and associativity by the closure argument, associativity, the two steps that let Derivation 11 apply to arrows between objects (an arrow from an object is faithful from its assembled source, and arrows compose to an arrow) and the identity law on the category's objects.

OLD
~~~text
Background compatibility identifies the intermediate relations on every port the second transport reads. Projecting the first equation onto those ports and applying \(\phi'_U\) therefore turns the right-hand side into \(\operatorname{Sol}_{F|U}\). The left-hand side is the composite's translation of its anchors' joint solutions, since images under composed maps compose. Exposure completeness ensures that every tie from an anchor to the rest of its organization that is read by a later transport belongs to the exposed boundary. The identity transport satisfies (F1) and (F2) at once, and composition is associative because map composition, edit translation, and union of anchors are associative. ∎
~~~

NEW
~~~text
Background compatibility identifies the intermediate relations on \(\mathcal P(U)\), the ports the second transport reads. Projecting the first equation onto those ports and applying \(\phi'_U\) therefore turns the right-hand side into \(\operatorname{proj}_{V_U}\operatorname{Sol}_{F|U}(\tau'\tau(a),\sigma'\sigma(b))\). The left-hand side is the composite's translation of its anchors' joint solutions, since images under composed maps compose. Exposure completeness ensures that every tie from an anchor to the rest of its organization that is read by a later transport belongs to the exposed boundary. The conditions are closed under composition: condition 3 for \(t'\circ t\) followed by \(t''\) compares the same two relations of \(F\) as condition 3 for \(t'\) followed by \(t''\), at pairs that condition covers; condition 3 for \(t\) followed by \(t''\circ t'\), at a set \(U\), is condition 3 for \(t\) followed by \(t'\) at \(\lambda''(U)\), a nonempty set of active components of \(F\); a union of exposure-complete anchors is exposure-complete; and inclusions of contracts compose. Composition is associative because map composition, edit translation, and union of anchors are associative. Between the objects of the category, an arrow from an object \(E\) is faithful from \(E|\langle\Gamma\rangle\), \(\Gamma\) the components of \(E\) outside its declared background, since \(E|\langle\Gamma\rangle\) as a whole is \(E\), on any nonempty set of those components joining the assembly background leaves their joint solutions unchanged on their ports, and the arrow reads a set of its anchors only on their exposed ports, which are among those ports; condition 3 holds for every pair of arrows, since it compares, on ports of the components compared, their joint solutions with and without the middle object's assembly background, which there constrains no such set; and the composite of two arrows is an arrow, since its active components are those of the last object outside its declared background, its anchors are unions of exposure-complete anchors, and it translates the first object's contract into the second's and that into the last's. The identity transport on an object satisfies (F1) and (F2) at once, since each side reads the same relations, and composing it before or after an arrow leaves the arrow's anchors and maps unchanged, since every port of the object lies in a component's footprint. ∎
~~~

### Amendment 3.27

- kind: replace
- later lines: 710
- findings: B-09, C-08
- decision: R3.4
- reason: The restating sentence of the derivation order names both subjects of the verdicts of malfunction and limit, a carrier's tracking and a physical organization, as amendments 3.07 and 3.13 classify them (ruling 13 of batch 3); no verdict changes.

OLD
~~~text
Everything else is derived. Roles, from admitted edits and how solutions move under them (Part II). Kinds, from signatures (K), as isomorphism classes. The respect of a question, from its query (Part III). Provenance, from physical history (Parts IV, XII). Targets and directedness, from couplings and the dependence of retention or construction on tracking (Part IV). Representation, from fidelity and directed provenance (R). Accuracy, designed error, malfunction and limit, from tracking and normal conditions (Part IV). Account, from fidelity under change (E). Fidelity at a standard, from fidelity set by set (Part V). Understanding, construction, newness, origin, repair, knowledge, capability, usability, recursion, universality, from those. Participant and institutional settings are organizations under Part II, not further primitives.
~~~

NEW
~~~text
Everything else is derived. Roles, from admitted edits and how solutions move under them (Part II). Kinds, from signatures (K), as isomorphism classes. The respect of a question, from its query (Part III). Provenance, from physical history (Parts IV, XII). Targets and directedness, from couplings and the dependence of retention or construction on tracking (Part IV). Representation, from fidelity and directed provenance (R). Accuracy, designed error, malfunction and limit of a carrier's tracking, from tracking and normal conditions (Part IV); the malfunction and limit of a physical organization, from its operating conditions, production and history (Part XII). Account, from fidelity under change (E). Fidelity at a standard, from fidelity set by set (Part V). Understanding, construction, newness, origin, repair, knowledge, capability, usability, recursion, universality, from those. Participant and institutional settings are organizations under Part II, not further primitives.
~~~

### Amendment 3.28

- kind: replace
- later lines: 718 (Draft line 718)
- findings: B-09, C-08
- decision: R3.4
- reason: The dependence order names both subjects of the verdicts of malfunction and limit, a carrier's tracking and a physical organization, as amendments 3.07 and 3.13 classify them (ruling 13 of batch 3); no verdict changes.

OLD
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit depend on (R) and normal conditions. (K1) depends on (E). Deploy depends on (R) and (CT1). Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build. (P) depends on histories and active routes. (EK) depends on (G), (P), (E) and Deploy. (RC), (U1)–(U3) depend on all of the above, usability included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

NEW
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit of a carrier's tracking depend on (R) and normal conditions, and the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII). (K1) depends on (E). Deploy depends on (R) and (CT1). Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build. (P) depends on histories and active routes. (EK) depends on (G), (P), (E) and Deploy. (RC), (U1)–(U3) depend on all of the above, usability included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~


## 4. Derivations and attacks after the amendments

| Derivation or attack | Status | Reason | Script |
|---|---|---|---|
| Derivation 11 (faithful transports compose) | holds as stated | With anchors outside the declared background, the assembled source keeping both background sets, and condition 3 read on the exposed ports of the second transport's anchors, the proof goes through and the search finds no counterexample; condition 3 rejects every searched pair whose composite fails. | `b3d_composition_amended.py` |
| The category sentence (draft lines 31 and 863) | holds with a hypothesis the amended text states | Closure and associativity hold under Derivation 11's conditions; the identity laws hold for the objects and arrows draft line 863 states, the proof now shows that Derivation 11 applies to every pair of arrows between objects and that arrows compose to an arrow, the text claims no identity where the assembly background constrains, and Part 0 (draft line 31) claims the category only for the objects and arrows Derivation 11 types. | `b3d_composition_amended.py`; `sceptic/sk_b3_compose_edits.py` (C3, C4) |
| Graded composition (Part V, draft line 398) | holds as stated | Derivation 11's argument uses only the two conditions at a pair and its translation, so it gives fidelity pair by pair; nothing in the amendments touches the measures. | none (the composition script's contracts have one pair) |
| Value tolerance under composition (draft line 396) | not claimed | Amendment 3.09 claims no bound for a composite of tolerant transports beyond what a declared modulus gives. | none |
| (T2) (draft lines 490 to 496) | holds as stated | The step-indexed bound follows from the triangle inequality step by step and reduces to (T2) when the constants do not vary; the convention for zero to the zero is placed at every zero exponent. | `b3d_bounds_relabel_amended.py` |
| Derivation 3 and its corollary (draft lines 781 to 789) | holds with a hypothesis the amended text states | The corollary's second case states that the combining rule is common to every member; the population is fixed before the claim, and a population fixed after the result makes a new claim (draft line 262); for a lineage, the history is named (draft line 610). | `b3d_bounds_relabel_amended.py` |
| Derivation 8 (equivariance under recoding) | holds as stated | The declared inputs and indices are among the transported data, named by examples that include the obligations of a repair which (P) and (EK) read, so a class restricted by description, or an obligation stated over occasions, moves with the bijection. | `b3d_bounds_relabel_amended.py` |
| Derivation 10 (the two-layer episode) | holds with a hypothesis the amended text states | The interpretation, the translation of first-step edits and of occlusions, and the steps an occlusion covers are stated, and the fidelity claim fixes both translations; the transport \(r\) the representation claim names is faithful on its contract, and (R), (G) and (EK) follow under the stated hypothesis of an owned subhistory that prepared \(r\) for use on \(P\). | `b3d_episode_transports.py`; `b3r_first_step_translation.py` |
| Derivation 1 within the episode (draft line 841) | holds as stated | \(S_1\) declares its initial states and readout as assembly background and has no subnetwork background, so subnetwork background makes no difference to the persistence components in the sense of draft line 342. | `b3d_episode_transports.py` (fidelity of \(t_1\)) |
| Derivation 4 (surprise) | holds as stated | Its statement and proof read only the history and the contract; amendments 3.06 and 3.11 change neither. | none |
| Derivation 6 (two primitives) | holds as stated | The mechanistic decomposition and map class are supplied by the physical module, which is \(\Theta\), and a further restriction is a declared input (draft line 712). | none |
| Attack D (genesis, first item) | holds as stated | The attack names a population that admits a differing survivor; amendment 3.06 makes the population a dated part of the claim, and the corollary's common rule is the qualification the attack already excludes. | none |
| Attack F (social and physical realization, last sentence) | holds as stated | The decomposition and map class come from the physical module before the verdict, a restriction chosen after it is not admitted, and a useful contrast is read against the class the claim ranges over (draft line 638), which is what the attack would have to defeat. | none |

### Derivation 11 (faithful transports compose)

Proof sketch. Let \(t:D\to E\) have active set \(\Gamma\) and let \(t'\) go from the assembled source \(E|\langle\Gamma\rangle\) to \(F\), with active set \(\Gamma'\). By draft line 252, that source has both of \(E\)'s background sets as its subnetwork background, so the anchors of \(t'\) lie in \(\Gamma\) (draft line 246) and every restriction of it includes all of \(E\)'s declared background. Draft line 252 defines \(V_{\langle\Gamma\rangle}\) for any organization and active set, so the composite map \(\pi'\operatorname{proj}_{V_{\langle\Gamma\rangle}}\pi\) is well typed. (F2) for the composite is the chain at draft line 867. For (F1) at a nonempty \(U\subseteq\Gamma'\), (F1) for \(t\) at \(\lambda'(U)\) equates the translated joint solutions of \(\lambda(\lambda'(U))\) with \(E\)'s subnetwork relation at \(\lambda'(U)\), projected; condition 3 says that relation agrees, on \(\mathcal P(U)=\partial\lambda'(U)\), with the relation the second transport reads, and (F1) for \(t'\) then gives the relation of \(F\) at \(U\).

Draft line 855: "let \(\mathcal P(U)=\partial\lambda'(U)\), the exposed ports of the second transport's anchors for \(U\)"

Finite cases. The script encodes binary ports, the single unedited pair as the contract, one-port maps through four functions, and anchors with all their ports exposed. Over 72 middle organizations (with and without subnetwork and assembly background) and 9 last ones, it finds 3,059 faithful first transports and 117,432 faithful second transports from assembled sources; 113,664 pairs meet conditions 1 to 3, and every composite of those is faithful. Condition 3 rejects 1,684 pairs whose composite is not faithful, so the condition does work under the recorded answer to R3.2. A second transport anchored in background is not a transport from the assembled source.

### The category sentence

Proof sketch. Closure: for \(t'\circ t\) followed by \(t''\), condition 3 compares the same two relations of \(F\) as for \(t'\) followed by \(t''\), at pairs that condition already covers; for \(t\) followed by \(t''\circ t'\), condition 3 at \(U\) is condition 3 for \(t\) followed by \(t'\) at \(\lambda''(U)\). Associativity follows because map composition, edit translation and union of anchors are associative. Derivation 11 takes \(t'\) from the assembled source \(E|\langle\Gamma\rangle\), while an arrow from an object \(E\) is faithful from \(E\) with its own partition; at an object the two agree, since \(E|\langle\Gamma\rangle\) as a whole is \(E\), which settles (F2), and joining the assembly background changes no set of non-background components on its ports, which contain the exposed ports the arrow reads, which settles (F1). Between objects, for the same reason, the two sides of condition 3 coincide on the ports of the components compared. The composite of two arrows is an arrow: its active set is the last object's non-background components, its anchors are unions of exposure-complete anchors, and the contract inclusions compose. The identity transport of draft line 252 is faithful because each side reads the same relations, and composing it leaves anchors and maps unchanged because every port lies in a footprint.

Draft line 31: "the organizations and faithful transports that Derivation 11 takes as objects and arrows form a category."

Draft line 863: "condition 3 can fail, and no identity transport at \(E\) is claimed."

Finite cases. On 127,992 triples whose two pairs meet the conditions, both bracketings are admitted and are one transport, and the composite is faithful. 28 of the 72 middle organizations and 5 of the 9 last ones are objects; on 109,712 pairs of arrows between objects condition 3 holds and the composite is an arrow; the identity is an arrow at every object and is a unit on both sides; and between objects an arrow read from the organization with its own partition is faithful exactly when it is faithful from its assembled source. At an organization whose assembly background fixes a port its active component leaves free, the identity as a second transport is not faithful and condition 3 fails, which is why the category is typed. The sceptic's script adds contracts with an edit, first transports with a proper active set and two-port maps: on 74,972 pairs meeting the conditions every composite is faithful (C1); an organization with no assembly background but a port in no footprint has no identity (C3), which is why Part 0 refers to Derivation 11's typing instead of naming a larger class; and between objects, on 5,544 transports, an arrow is faithful from the object exactly when it is faithful from its assembled source (C4), which is the first step amendment 3.26 adds.

### Graded composition

Proof sketch. Derivation 11's argument at one pair \((a,b)\) uses (F1) and (F2) for \(t\) at \((a,b)\), for \(t'\) at \((\tau(a),\sigma(b))\), and condition 3 at \((a,b)\). Draft line 880 already says so, and the amended proof adds nothing that reads other pairs, so the inclusion of draft line 398 holds as stated. Measurability of the fidelity sets for an uncountable contract is presupposed by (FS) and is not taken up (section 10).

### (T2)

Proof sketch. With \(e_{n+1}=d(\pi_{n+1}(S_n z),T_n(y_n))\le d(\pi_{n+1}(S_n z),T_n(\pi_n z))+d(T_n(\pi_n z),T_n(y_n))\le\varepsilon_n+\Lambda_n e_n\), induction gives the product-and-sum bound; with constant \(\Lambda\) and \(\varepsilon\) it is (T2)'s bound, where the zero exponents of the sum and of \(e_0\) need the convention.

Draft line 496: "\(e_n\le\bigl(\prod_{i<n}\Lambda_i\bigr)e_0+\sum_{k<n}\varepsilon_k\prod_{k<i<n}\Lambda_i\), an empty product being \(1\)."

Finite cases. With \(\Lambda=0\), one-step defect 1 and \(e_0=0\), \(e_1=1\) meets the bound only with the convention in the sum, and at \(n=0\) the bound is \(e_0\). In 5,000 random cases the step-indexed bound with constant constants equals (T2)'s. On 20,000 random histories whose projections change from step to step the bound holds, and one exact history (\(\Lambda=2\), defect 1, \(e_0=1\), \(e_2=7\)) meets it with equality.

### Derivation 3 and its corollary

Proof sketch. The theorem is unchanged. The corollary's second case is an induction on the number of factors, which needs the value at a composite to be computed from the factors by one rule for every member; amendment 3.17 states it. Amendment 3.06 makes a population fixed after the result a new claim, so the theorem is applied to the population as recorded, and amendment 3.11 names, for a lineage, which pairs are the history \(H\) the proof reads.

Draft line 787: "through one combining rule common to every member, as the aspect is"

Finite cases. Over all 19,683 combining rules on values 0 to 2, members that agree on two edits of \(H\) agree at every composite of them up to three factors. The analysis script `b3_population_bounds.py` shows that with a rule per member two members agreeing on \(H\) differ at the composite, which the amended wording excludes.

### Derivation 8 (equivariance under recoding)

Proof sketch. Each predicate is a conjunction of equalities and existence claims over the transported data. Once the declared inputs and indices are among those data (the map class, the background partition, the standard, the interpretation, the setting, the boundary, the resource contract, the population and the obligations of a repair among them), a restriction stated by description, or an obligation stated over occasions, is carried with the rest.

Draft line 825: "with the declared inputs and indices a claim carries (among them its map class, background partition, standard, interpretation, setting, boundary, resource contract and population,"

Finite cases. For every one of the 24 bijections of the values 0 to 3, every transported member of the monotone class lies in the transported class; for 23 of them some transported member lies outside the untransported class.

### Derivation 10 (the two-layer episode)

Proof sketch. Amendments 3.19 and 3.20 state that an occlusion hides its cell at every step and that \(t_1\) translates it into the readout edit showing that cell as empty at every step, and amendment 3.20 also states that \(t_1\) translates a displacement or velocity edit at the first step into the same change of that thing's initial-state component; the stated runs then follow, and \(t_1\) is faithful on the extended contract. The first-step translation is fixed by the fidelity claim and not chosen: at such an edit, (F2) requires solutions of \(S_1\) none of which keeps that thing's unedited initial state, so any translated edit that leaves the initial-state component unreplaced fails, and the stated one meets it. Amendment 3.21 states the transport \(r\) the representation claim names: from \(S_1\) to \(Q\), each port, edit and boundary sent to its counterpart, contract \(C_o\), interpretation \(r\)'s own translation on \(C_o\). Because \(Q\) has a counterpart of every part of \(S_1\) that a check reads, the two sides of (F1) and (F2) at every pair are counterpart relations, so \(r\) is faithful. The content is made up of \(Q\) and the candidate with \(t_Q\), which is an account because \(S_1\)'s candidate is one and \(r\) is a structure-preserving bijection (Derivation 8). Under the hypothesis that an owned subhistory with the binding construction prepared \(r\) for use on \(P\), (R) gives directed representation, and (EK) reads an account candidate as the content requires (draft line 608).

Draft line 843: "\(r\) is faithful on \(C_o\), since at every pair the two sides of (F1) and of (F2) are counterpart relations."

Finite cases. The script encodes \(P\), \(S_1\), \(Q\), \(t_1\), \(r\) and \(t_Q\) with velocities from \(-1\) to \(1\); the extended contract is the baseline, every single admitted edit other than the swap and every composite of two, which gives 1,464 pairs on the line and 259 excluded. The stated runs reproduce; \(t_1\) is well formed, faithful at every pair, with the occlusion translated as stated, and its \(\tau\) preserves composition; without the occlusion's translation (F2) fails. (A) and a non-circular block witness hold for \(S_1\). \(r\) is well formed and faithful on all 1,464 pairs of \(C_o\), its \(\tau\) preserves composition, and \(t_Q\) is faithful with (A) for \(Q\). All 17 claims hold. The repair round's script `b3r_first_step_translation.py` reuses that encoding: under the stated first-step translation \(t_1\) satisfies (F1) and (F2) at all 691 pairs with a first-step factor; at all 10 on-line first-step edits that change an initial position or velocity, every solution (F2) requires of \(S_1\) differs from that thing's unedited initial state, so the translation is fixed up to edits with the same solutions; and leaving such edits untranslated, or translating them as the same edit at the second step, fails (F2). All 4 claims hold.

### Derivation 1 within the episode

Proof sketch. Draft line 342 defines when background makes no difference using subnetwork background only. \(S_1\)'s initial states and readout are assembly background, so the persistence components have the signature of their anchors under (F1). The script's fidelity check of \(t_1\) on all pairs is the finite case.

### Derivations 4 and 6, Attack D and Attack F

These read the amended paragraphs only through what they leave unchanged: Derivation 4 through the history and the contract; Derivation 6 through the list of declared inputs, which amendments 3.15 and 3.16 keep within \(\Theta\) and the declared inputs; Attack D's first item through the population, which amendment 3.06 dates; and Attack F's last sentence through the requirement that the decomposition and map class be stated before the verdict, which amendment 3.14 keeps.

## 5. Every finding of the batch and its outcome

| Finding | Outcome | By | Reason |
|---|---|---|---|
| B-02 | amended | 3.02, 3.04, 3.26 | Anchors lie outside the declared background (W3.1, the sceptic's correction), and the identity transport is defined with the non-background components as its active set. |
| B-03 | amended | 3.04, 3.05, 3.23, 3.24, 3.26 | The assembled source keeps both of the middle organization's background sets in every check (R3.2, option A), so condition 3 compares two different relations and does work. |
| B-04 | amended | 3.01, 3.24, 3.26 | Closure and associativity are stated and proved, the category's objects and arrows are typed, with the identity claimed only where the assembly background constrains nothing, the proof shows that Derivation 11 applies to arrows between objects, and Part 0 claims the category only for the objects and arrows Derivation 11 types (W3.3 with R3.2). |
| B-05 | amended | 3.17 | The corollary's combining rule is common to every member, as its aspect is (W3.4). |
| B-09 | amended | 3.07, 3.13, 3.27, 3.28 | The two classifications name their subjects, a carrier's tracking and the physical organization, and neither replaces the other, and the derivation order and dependence order restate both (R3.4, option A; ruling 13). |
| B-10 | amended | 3.18 | Derivation 8 transports the declared inputs and indices a claim carries, named by examples that include the obligations of a repair (W3.5; ruling 10). |
| B-11 | amended | 3.06 | A population fixed after the unseen result makes a new claim at a new index; the motive clause goes (R3.3, option B). |
| B-13 | amended | 3.10 | The convention holds at every zero exponent and the step-indexed bound is stated (W3.6). |
| B-15 | amended | 3.02, 3.05, 3.22, 3.26 | "Exposure-complete" is defined by name and the two port sets are named as one; the normal-conditions paragraph is not moved, by ruling 4. |
| C-08 | amended | 3.07, 3.13, 3.27, 3.28 | The same conflict as B-09, settled the same way (R3.4). |
| C-09 | amended | 3.03, 3.08, 3.12, 3.14, 3.15, 3.16 | The physical module supplies the decomposition and map class and the claim declares only a further restriction, the map-class clause excludes the mechanistic claim in its own words, and a useful contrast is read against the class the claim ranges over (R3.1, option B, with rulings 1, 6 and 9); the negative test of objectivity and the meaning of controls are stated (W3.10). |
| C-15 | amended | 3.11 | Derivation 3's history for a retained practice is the pairs under which the retained variant was retained (W3.9). |
| D-14 | harness follow-up | none | No executable test covers Derivation 11's conditions; the finite cases of `b3d_composition_amended.py` are what such a test would encode under the recorded answer to R3.2 (section 8). |
| N3-01 | amended | 3.25, 3.26 | Derivation 11's (F2) display and proof use the projected relations (W3.2). |
| N3-02 | amended | 3.02, 3.04 | Anchors lie among components outside the declared background, and the second transport's anchors lie in the active set (W3.1). |
| N3-03 | amended | 3.04, 3.25 | The composite translation projects onto the ports of the assembled source, defined for any organization (W3.2). |
| N3-04 | amended | 3.19, 3.20, 3.21 | The occlusion, its translation, the translation of first-step edits (ruling 12) and the interpretation are stated (W3.7), and the transport the representation claim names is stated and checked faithful (R3.7, option A, with ruling 2). |
| N3-05 | amended | 3.03, 3.08, 3.14, 3.15, 3.16 | The map-class clause, non-vacuity, the physical module and the lists of declared and missing inputs agree that a mechanistic claim's class is supplied and that every other claim that ranges over transports declares its class (R3.1). |
| carried item 5 | does not stand | none | Within this batch's parts every use of a composite edit is a hypothesis or a stated effect; by ruling 3 it gets no amendment, and its Part II part goes to the final check's watch list. |
| carried item 7 | does not stand | none | With the scope words removed, the translation is total on the source's values, as (F1) already assumes; by ruling 3 it gets no amendment. |
| G-01 (register entry) | amended | 3.09 | The metric, the measure between relations and the rule across groupings are declared with the standard, and no composite bound is claimed beyond a declared modulus (R3.5, option B). |
| G-05 (register entry) | amended | 3.11 | Mixed lineages are recorded layer by layer: a designed variant is constructed for its designer, unrepresented retention gives the practice selected provenance at the lineage, and represented retention is not selection at the lineage and is constructed only where an episode's construction witness prepares the variant (R3.6, option A, as ruling 8 limits it). |

## 6. Positions, register entries and choices of theory

| Ledger item | Verdict | By | Note |
|---|---|---|---|
| X2 | corrected | 3.01, 3.02, 3.04, 3.05, 3.22 to 3.26 | The category is claimed with typed objects and arrows; anchors avoid background; no identity is claimed where the assembly background constrains. |
| X8 | corrected | 3.03, 3.08, 3.14, 3.15, 3.16, 3.18 | A map class is fixed before fidelity is assessed: declared by a claim that ranges over transports, supplied by the physical module for a mechanistic claim, and carried by Derivation 8. |
| X16 | kept | 3.12, 3.14 | The test of an objective account is the stated negative test; no positive test is added, and the item stays open for the owner. |
| B7 | kept | 3.11 | The record of pairs per variant stays; amendment 3.11 names the history Derivation 3 uses and records mixed lineages layer by layer. |
| B8 | corrected | 3.06 | The population is fixed before Derivation 3 is applied, and the motive clause gives way to a rule of record. |
| B1 (the part on CFS-S09) | corrected | 3.10 | The step-indexed bound and the convention are stated; the time index in graded composition that CFS-S09 also proposed is not carried, and stays with B1. |

Register entries. G-01 is corrected by amendment 3.09 (R3.5, option B): what a value tolerance declares is stated, and no composite bound is claimed beyond a declared modulus. G-05 is corrected by amendment 3.11 (R3.6, option A, as ruling 8 limits it): a designed variant has constructed provenance owned by its designer; where the variants are retained by comparisons no member represents, the retained practice has selected provenance at the lineage; retention by represented criticism is not selection at the lineage; the retained variant has constructed provenance where an episode's construction witness prepares it and the practice is available there as a represented target; and otherwise no provenance is assigned beyond Part IV's clauses.

Draft line 610: "provenance is recorded layer by layer (Part IV)"

Choices of theory. T-13 (whether trained learners are selected or induced) stays with application: amendment 3.06 dates a population but classes no learner. T-14 (what evidence establishes a construction witness) stays with the physical module: no amendment touches the witness. T-15 (representation needs a directed history as well as correspondence) stays: amendment 3.21 keeps directed provenance in (R) and states it for the episode as a hypothesis.

Problems of audit 11. Problem 7 is settled by amendments 3.07 and 3.13. Problem 10 is settled by amendments 3.02, 3.04, 3.05, 3.22 and 3.25. Problem 11 is settled by amendments 3.24 and 3.26 for closure, associativity and the identity; graded composition is sound pair by pair, and its measurability is left as stated in section 10.

## 7. New names and new clauses

| Name or clause | Introduced by | Defined at (draft line) | Used by |
|---|---|---|---|
| exposure-complete | 3.02 | 246 | draft lines 250, 853, 863, 878 |
| \(V_{\langle U\rangle}\) for any organization and set \(U\) of its active components | 3.04 | 252 | draft lines 252, 338, 340, 867 |
| the assembled source's partition (both background sets as subnetwork background, no assembly background) | 3.04 | 252 | draft lines 861, 863, 878 |
| the identity transport | 3.04 | 252 | draft lines 863, 878 |
| \(\mathcal P(U)=\partial\lambda'(U)\) | 3.22 | 855 | draft lines 857, 859, 861, 878 |
| an assembly background that constrains no set of the other components | 3.24 | 863 | draft line 878, and draft line 31 through its reference to Derivation 11 |
| the objects and arrows of the category | 3.24 | 863 | draft lines 31, 878 |
| a population fixed after the result makes a new claim at a new index | 3.06 | 262 | draft lines 668, 787 to 789 |
| verdicts that name their subject (tracking or physical organization) | 3.07, 3.13 | 305, 636 | draft lines 282, 313 |
| a value tolerance's declared metric, measure between relations and rule across groupings | 3.09 | 396 | draft line 398 |
| the step-indexed bound \(e_n\le(\prod_{i<n}\Lambda_i)e_0+\sum_{k<n}\varepsilon_k\prod_{k<i<n}\Lambda_i\) | 3.10 | 496 | draft line 498 |
| the history \(H\) of a retained practice for Derivation 3, and layer-by-layer provenance with the practice's provenance indexed at the lineage | 3.11 | 610 | draft lines 781 to 789 |
| controls: the comparison systems the claim names | 3.14 | 638 | draft line 742 |
| the decomposition or map class unsupplied by the physical module as a missing input | 3.14, 3.16 | 638, 714 | draft lines 248, 356 |
| the combining rule common to every member | 3.17 | 787 | draft line 789 |
| the transport \(r\), the content organization \(Q\), the contract \(C_o\), the transport \(t_Q\) and the content \(c\) of the episode | 3.21 | 843 | draft line 843 |

## 8. Harness follow-up

| Source | What the harness would need | Which mode agrees today | Size |
|---|---|---|---|
| D-14; amendments 3.04, 3.22 to 3.26 | A handler for `compose_transports`, which has a schema and no handler, and an executable test of Derivation 11's conditions under the recorded answer to R3.2: the assembled source with both background sets as subnetwork background, anchors outside background, condition 3 on \(\partial\lambda'(U)\), and the identity refused where the assembly background constrains. `b3d_composition_amended.py` gives the cases. | no code | large |
| Amendment 3.10 (first part) | Nothing: `TrajectoryBoundT2.compute_bound()` takes zero to the zero as one at every zero exponent (run K3.1 returned 1.0). | both | small |
| Amendment 3.10 (second part) | A record for a step-indexed reactive target with a Lipschitz constant and a defect per step, and the product-and-sum bound; `TrajectoryBoundT2` holds one constant and one defect. | neither | medium |
| Amendments 3.03, 3.14, 3.15, 3.16 | A field saying whether a mechanistic claim's map class and decomposition were supplied by the physical module, the claim's further restriction if any, and an unsettled verdict where they are missing. | no code | small |
| Amendment 3.06 | A population record carrying when it was fixed relative to the result, with a population fixed after the result filed as a new claim at a new index. | no code | small |
| Amendments 3.07, 3.13, 3.27, 3.28 | The subject of a verdict of designed error, malfunction or limit (a carrier's tracking or a physical organization), so that both verdicts can be held for one event. | no code | small |
| Amendment 3.18 | A relabelling check that transports the declared inputs and indices with the rest; `RelabellingInvarianceError` exists as a type and no function raises it for this. | no code | medium |

## 9. Sent back to the owner

1. **R3.7, option A, as drafted.** The analysis described option A as a transport to an organization of the things' positions, velocities and continuity. Such an organization without an occupancy readout cannot carry the account (EK) requires, since (EK) reads the content as made up of an account candidate (draft line 608) and an account needs the query and a non-circular block witness, which here read occupancy. So \(Q\) in amendment 3.21 includes, as assembly background, the initial states and the occupancy readout, and is a copy of \(S_1\) part by part. The script finds \(r\) faithful, as ruling 2 asked, but the check is close to trivial, and option A then differs from option C (the identity on \(S_1\)) mainly in naming a target organization of the things. The closing claim is derived, under its stated hypothesis; the owner may wish to know how little the second transport adds. By ruling 15 of batch 3 option A stays as drafted: that \(r\) is close to an isomorphism is a fact about this episode, in which the simulation was built to have the content's organization, the fidelity condition of (R) is not empty in general, and the link between the simulation and the primitive layer is carried by directedness and by accuracy through the transport from the primitive layer.
2. **R3.2, option A: what the category is.** Under the recorded answer, and with Part 0 now referring to Derivation 11's typing (amendment 3.01 as corrected, by ruling 5), the following hold, and by ruling 14 no amendment changes them. (a) The category has as objects only organizations whose assembly background constrains none of their other components and whose every port lies in some component's footprint; an organization with a port in no footprint has no identity (the sceptic's claim C3). (b) Its arrows are transports onto all of the target's non-background components, so a sketch transport with a proper active set is not an arrow, although Derivation 11 still applies to it. (c) Draft line 127 names inputs and readouts as typical assembly background, so an organization with a constraining input or readout is not an object. The episode's \(S_1\) is such an organization: the episode script finds its assembly background constraining a persistence component, \(r\) failing (F1) as a second transport from \(S_1\)'s assembled source while faithful from \(S_1\), and condition 3 failing for \(t_1\) followed by \(r\). Nothing in the episode composes \(t_1\) with \(r\), so the episode is unaffected, but a faithful model of a faithful model is not claimed for the episode's own two transports. (d) The sketch factoring of Part XIV (later line 716) holds only where background compatibility does. The category is therefore smaller than the later text's sentence (later line 33) claimed. The sceptic counted (c) the strongest sign that the owner, who built \(S_1\) with an assembly-background readout and states the category without condition at later line 862, may have meant option B; ruling 14 keeps option A because later lines 254, 860 and 879 give assembly background a part in composition that only option A lets it play.
3. **Amendment 3.16 extends a list set by batch 2.** It adds one kind of missing input to the paragraph amendment 2.34 wrote, as ruling 1 directs, and changes nothing else in it. It does not reopen amendment 2.34, but the owner reviewing batch 2's paragraph should read it in its batch 3 form.
4. **R3.1, option B, and the representation claim.** The map-class clause (draft line 248, amendment 3.03 as corrected by ruling 6) now excludes the mechanistic claim in its own words and names the representation claim (R) among the claims that declare their class, as amendment 2.11 put it. A representation claim reads \(\operatorname{Org}_\ell(o)\), which the physical module supplies (later line 313), and still declares the class of its own transports; draft line 248 makes that plain, since it gives (R) as an example of a claim other than a mechanistic one. Part XII (draft line 638) does not say whether a representation claim is a claim that attributes an algorithm or organization to a physical system, and by ruling 6 no sentence was added there, so a reader of Part XII alone could still ask which kind (R) is. The sceptic's conflict between the first clause of draft line 248 and draft line 638, and the stale words about a declared class in draft line 638, are corrected (rulings 6 and 9).
5. **R3.6, option A, and one provenance per transport.** By ruling 8 the retained practice's selected provenance is indexed at the lineage (draft line 610), so the lineage's provenance of the practice and a designer's constructed provenance of a variant are recorded for different subjects, and a designed variant retained by comparisons no member represents is no longer given two provenances in one sentence. Whether Part IV's rule that a transport has exactly one provenance (later line 258) is meant layer by layer, so that the variant and the practice at the lineage may differ in provenance though they are one carrier's transport, stays a point for the owner. The selected clause (later line 260) also says that no member of the history represents the transport; the text does not say whether a designer whose design episode precedes the comparisons is a member of the lineage's selection history. By ruling 8 the corrected text does not say that retention by represented criticism is a construction owned by the critic: it says that such retention is not selection at the lineage, gives the retained variant constructed provenance only where an episode's construction witness prepares it and the practice is available there as a represented target, and otherwise assigns no provenance beyond Part IV's clauses. Where no such episode exists, Part IV's clauses are then read in order, and the text does not say which of them applies to a practice retained by a critic who did not prepare it.
6. **R3.3, option B: what the rule of record does.** A lineage's population (draft line 610) is almost always stated after the results it explains. Under the rule of record (draft line 262) almost every underdetermination claim about a lineage is therefore a claim made after the result, at a new index: the rule bars none of them and dates all of them (ruling 16; no amendment changes this).
7. **Derivation 10: the translation of first-step edits.** The sceptic found that draft line 841 stated \(t_1\)'s translation for displacement and velocity edits only after the first step, though the extended contract contains such edits at the first step. By ruling 12 amendment 3.20 now states it: such an edit goes to the same change of the component for that thing's initial state. This is not a choice: `b3r_first_step_translation.py` shows that (F2) at a first-step edit that changes an initial value requires solutions of \(S_1\) none of which keeps the unedited initial state, so any translation that leaves that component unreplaced fails, and that leaving the edit untranslated or moving it to the second step fails (F2). The translation is fixed up to edits of \(S_1\) with the same solutions.
8. **R3.4, option A: the restating sentences.** Draft lines 710 and 718 restated only the tracking verdicts of malfunction and limit. By ruling 13 the new amendments 3.27 and 3.28 name the second subject, the malfunction and limit of a physical organization, which follow from its operating conditions, production and history (Part XII); no verdict changes.
9. **What stays open.** A positive test of objectivity (X16); the time index in graded composition (the rest of B1); measurability of fidelity sets for an uncountable contract under (FS); and the move of the normal-conditions paragraph, which ruling 4 declined. Carried item 5's Part II part goes to the final check's watch list by ruling 3.

## 10. What was not checked

- No machine proof of Derivation 11 or of the category was made. The composition script searches binary ports, a contract of one unedited pair, one-port maps through four functions, at most two active components in the middle and one at the end, and anchors with all their ports exposed. A counterexample with edits, larger domains or partly exposed anchors is not excluded; closure was searched on one meeting pair in seven.
- The episode script makes modelling choices stated in its top comment: velocities from \(-1\) to \(1\), edits represented by their effects, the swap left out, and composites of at most two edits. It is a finite case of the derivation as worded, not a check of every admitted change.
- Graded composition was re-read, not searched, and its measure-theoretic hypotheses were not checked.
- Parts that batches 1 and 2 repaired were not re-checked except where an amended paragraph of this batch reads them (draft lines 127, 129, 334 to 342, 608 and 714).
- The repair round's script `b3r_first_step_translation.py` reuses the episode script's encoding and universe; it shows the first-step translation fixed only for the single first-step edits of that universe that change an initial value, up to edits with the same solutions, and checks fidelity under it at the 691 pairs with a first-step factor.
- The two steps amendment 3.26 adds to the proof (an arrow from an object is faithful from its assembled source; arrows compose to an arrow) are argued by hand; the sceptic's claim C4 checks the first on 5,544 transports between objects with anchors that expose all their ports.
- The kernel, the harness and the test suite were not run, and batch 1's long script `b1r2_roles_pure_edits.py` was not run. The analysis scripts of this batch were not re-run; their counterparts for the amended words were.

## 11. Repair round

The sceptic's verdicts are in `04_verdicts.md`, and the rulings that settled the choices it left open are rulings 5 to 16 of batch 3 in section 8 of the ledger. Each objection was redone before it was acted on: the sceptic's script `sceptic/sk_b3_compose_edits.py` was run again (its claims C1 to C4 hold, so the counterexample to Part 0's class and the unstated step of the proof are real), and the textual objections were checked against the candidate draft built before the repair and against later lines 258, 557 and 595. No objection was found mistaken.

| Amendment | What the sceptic faulted | What was done | Why, in one sentence |
|---|---|---|---|
| 3.01 | Part 0 claimed a category for organizations whose assembly background constrains nothing, with all faithful transports, a larger class than Derivation 11 types and one with an object that has no identity. | corrected | By ruling 5, Part 0 now claims the category for the organizations and faithful transports that Derivation 11 takes as objects and arrows, so the summary cannot say more than the body; the first half of the sentence stays. |
| 3.03 | Its first clause still made every claim that ranges over transports declare its class, the mechanistic claim included. | corrected | By ruling 6, the clause now excludes a mechanistic claim in its own words and keeps (R) among the claims that declare their class. |
| 3.04 | The port set was defined inside the list of the composite's three translations and reused the letter of the first transport's active set. | corrected | By ruling 7, the list of translations is finished first and the port set is defined as \(V_{\langle U\rangle}\) for any set \(U\) of active components. |
| 3.11 | A designed variant retained by unrepresented comparisons received both constructed and selected provenance, and represented retention was called a construction owned by the critic without a construction witness. | corrected | By ruling 8, the practice's selected provenance is indexed at the lineage, and represented retention is said only to be not selection at the lineage, with constructed provenance only where an episode's construction witness prepares the variant. |
| 3.14 | Its last sentence spoke of a declared class, which a mechanistic claim no longer has. | corrected | By ruling 9, the sentence speaks of the class the claim ranges over, the supplied class narrowed by any declared restriction. |
| 3.18 | Its parenthetical list read as complete and left out the obligations of a repair, which (P) and (EK) read. | corrected | By ruling 10, the list is marked as examples and names the obligations of a repair with the occasions each covers. |
| 3.26 | The proof did not say that an arrow from an object is faithful from its assembled source, or that two arrows compose to an arrow. | corrected | By ruling 11, both steps are written into the category part of the proof, with their reasons. |
| 3.20 (sibling at draft line 841) | The translation of a displacement or velocity edit at the first step was not stated, though the fidelity claim covers such edits. | corrected | By ruling 12, the translation into the same change of that thing's initial-state component is stated, and `b3r_first_step_translation.py` shows that the fidelity claim fixes it. |
| 3.27 | Draft line 710 restated only the tracking verdicts of malfunction and limit. | new amendment | By ruling 13, the sentence also derives the malfunction and limit of a physical organization from its operating conditions, production and history. |
| 3.28 | Draft line 718 restated only the tracking verdicts of malfunction and limit. | new amendment | By ruling 13, the dependence order says the same of the two subjects. |
| Section 5 (table of outcomes) | B-04, C-09, B-10 and G-05 were marked closed while their amendments needed correction. | corrected | The rows now cite the corrected amendments and the rulings, and B-09 and C-08 cite amendments 3.27 and 3.28. |
| Section 9 | It did not send back the Part 0 overclaim, the conflict between the map-class clause and Part XII, the double provenance in a mixed lineage, the first-step translation, or the restriction of arrows to transports onto all non-background components. | corrected | Items 2, 4, 5 and 7 of section 9 now report them with the consequences rulings 14 and 16 name, and items 6 and 8 add the rule of record's effect on lineages and the restating sentences. |

What could not be repaired, and goes to the owner as open:

- Whether Part IV's rule that a transport has exactly one provenance (later line 258) is meant layer by layer, so that a designer's constructed provenance of a variant and the lineage's selected provenance of the practice may both stand (section 9, item 5).
- Which clause of Part IV gives the provenance of a practice retained by represented criticism where no episode's construction witness prepares the retained variant; the corrected text assigns none beyond what Part IV's clauses give (section 9, item 5).
- Whether a representation claim is, for Part XII, a claim that attributes an organization to a physical system; draft line 248 treats (R) as a claim that declares its class, and by ruling 6 Part XII says nothing about it (section 9, item 4).
- The consequences of the answer recorded for R3.2 that ruling 14 keeps: the category is smaller than the later text's sentence claimed, the episode's simulation is not one of its objects, and the sketch factoring holds only where background compatibility does (section 9, item 2).
- The points already open before the repair round: a positive test of objectivity (X16), the time index in graded composition (the rest of B1), measurability of fidelity sets for an uncountable contract, and the Part II part of carried item 5, which is on the final check's watch list (section 9, item 9).
