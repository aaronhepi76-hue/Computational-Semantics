---
title: "CFS revision, batch 2 (the account): amendments"
created: 2026-12-11
status: draft
method: "LLM-assisted. One research agent wrote the amendments from the analysis of the batch and the answers recorded in the ledger, checked by script that each applies to the draft as it stood, and re-checked the derivations and attacks the batch touches against the amended text. It did not run the kernel, the harness or the test suite, and its finite-case scripts search small universes only, so they are evidence and not proofs. A sceptic then judged every amendment; the verdicts are in 04_verdicts.md. If the sceptic faulted an amendment, one repair round followed, and the last section of this file records it. The repository owner has not approved any amendment."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
analysis: "semantics/spec/05_revision/batch_2/01_analysis.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 2 (the account): amendments

Nothing in this file edits the later text or the baseline, and no amendment is approved until the owner says so.

## 1. What this file is

An amendment replaces whole lines of the draft as batch 1 left it (`semantics/spec/05_revision/draft/cfs_revision_draft.md`); it gives the exact old and new text, the findings it answers, and either the question whose recorded answer it carries out or the word "wording" where it carries out a determined repair or changes no claim of the theory. Every amendment of this batch is a replacement, so the line numbers of the candidate draft are those of the draft batch 1 left, and where several amendments change one paragraph each starts from the text the one before it left, which its field of later lines names. The candidate draft is built with `python3 scripts/build_revision_draft.py --later semantics/claude_fable_semantics_later_text.md --amendments semantics/spec/05_revision/batch_1/03_amendments.md semantics/spec/05_revision/batch_2/03_amendments.md --out .superpowers/audit/2026-12-10-revision/revision/batch_2/candidate --date 2026-12-11`, and "Draft line N" in this file is line N of `.superpowers/audit/2026-12-10-revision/revision/batch_2/candidate/cfs_revision_draft.md`. Every answer carried out here is the answer recorded for its question, left to the recommendation; none is the owner's answer.

## 2. Summary

| Amendment | Kind | Later lines | Findings | Decision | What changes, in one sentence |
|---|---|---|---|---|---|
| 2.01 | replace | 113 | N2-03 | R2.8 | Makes which component assigns which port part of the organization's data, with at most one assigning component for each port and possibly several ports for one component. |
| 2.02 | replace | 135 | N2-04 | wording | The edit that makes a port an input replaces only the component that assigns it. |
| 2.03 | replace | 135 (after 2.02) | N2-03 | R2.8 | A role reads an edit that sets a port only when it sets every port assigned by each component it replaces. |
| 2.04 | replace | 142 | N2-02 | wording | The masking composite sets exactly the ports its two edits set, to the same target sets, and replaces exactly the components they replace. |
| 2.05 | replace | 146 | N2-02 | wording | The same requirement holds for the composites of the condition for an absent dependence. |
| 2.06 | replace | 150 | N2-04 | wording | The observation edit is an edit of C that replaces only the component reporting the port. |
| 2.07 | replace | 219 | A-08 | R2.1 | A missing input leaves an assessment unsettled exactly when its verdict depends on that input. |
| 2.08 | replace | 219 (after 2.07) | A-03 | R2.5 | Defines a missing scope as unsupplied admitted changes and makes a silent exclusion, found once they are supplied, a failure of non-vacuity. |
| 2.09 | replace | 219 (after 2.08) | A-05 | R2.6 | An exclusion stated without a reason leaves the account assessed at its stated scope, while the separate claim that the restriction is appropriate is unsettled and never certified. |
| 2.10 | replace | 246 | A-06 | wording | Removes the restriction to the stated scope from the definition of the translation, so that the in-scope restriction governs the induced query only. |
| 2.11 | replace | 248 | B-12 | wording | A claim that ranges over transports declares its map class, which may be unrestricted, and an undeclared class is a missing input where the verdict depends on it. |
| 2.12 | replace | 299 | B-06 | R2.4 | The declared interpretation must agree with the transport's translation on the carrier's contract. |
| 2.13 | replace | 301 | B-06 | R2.4 | (R) carries that agreement as a conjunct. |
| 2.14 | replace | 320 | B-07 | R2.3 | A violation is a wrong expectation at a pair: the expectation differs from the answer of the query of which the system's query is the induced one. |
| 2.15 | replace | 323 | B-14 | R2.3 | The pairs of the history lie in the declared contract and are coupled pairs, so a violation inside the history is a failure of tracking. |
| 2.16 | replace | 348 | A-06 | wording | The in-scope restriction is said to govern the induced query, not (F1), and the query is induced through the map projected onto the ports of the assembled organization. |
| 2.17 | replace | 348 (after 2.16) | A-06 | R2.2 | Defines a query read through the map as a reading of each solution combined by an operation carried over unchanged, with the per-valuation condition applied to the reading, pair by pair. |
| 2.18 | replace | 352 | A-06 | wording | The held-fixed query is read on the assembled candidate through the projected map. |
| 2.19 | replace | 354 | N2-01 | R2.9 | The block witness replaces no component assigning a port the query reads. |
| 2.20 | replace | 362 | D-04 | R2.10 | Structural non-restatement is a criticizable judgment read through the cases Part V decides, the claim that every condition is relational is narrowed, and recoding invariance covers the judgment. |
| 2.21 | replace | 396 | D-11 | R2.7 | A standard is decided by (FS) class by class, and a failing pair of the uncovered region is reported and never counted as a pass. |
| 2.22 | replace | 413 | A-08 | R2.1 | Supports, critical blocks and boundaries are found under each joint way of supplying the missing inputs, and the theorems apply under each such way in which their assumptions hold. |
| 2.23 | replace | 712 | B-12 | wording | Lists the map class of any claim that ranges over transports among the declared inputs. |
| 2.24 | replace | 712 (after 2.23) | B-06 | R2.4 | Lists the interpretation of a representation claim among the declared inputs. |
| 2.25 | replace | 712 (after 2.24) | A-05 | R2.6 | Lists what makes a restriction appropriate as an input of that separate claim, read by no condition of an account. |
| 2.26 | replace | 714 | A-08 | R2.1 | Defines a missing input and dependence on it by two joint completions that give different verdicts, and makes a verdict settled where every completion agrees. |
| 2.27 | replace | 792 | B-08 | wording | Derivation 4's claim speaks of the transport's declared contract. |
| 2.28 | replace | 794 | B-08 | wording | Derivation 4's proof reads surprise on the declared contract, of which the history is a part. |
| 2.29 | replace | 796 | B-08 | wording | Derivation 4's consequence speaks of a change of the declared contract outside the history. |
| 2.30 | replace | 836 | B-08 | wording | Derivation 10 declares the contract of its selected transport, which contains the occlusions, and reads its query through that transport. |

## 3. The amendments

### Amendment 2.01

- kind: replace
- later lines: 113
- findings: N2-03
- decision: R2.8
- reason: Makes which component assigns which port part of an organization's data, with at most one assigning component for each port and possibly several ports for one component, so that the component assigning a port, which setting a port, input, output and the role comparisons read, is defined.

OLD
~~~text
\(V\) is a set of ports, each with a nonempty value domain \(X_v\). A valuation is an element of \(X_D=\prod_v X_v\). \(J\) indexes components; each component \(j\) has a footprint \(V_j\subseteq V\). \(B\) is a set of boundary conditions. \(A\) is a set of admitted edits, closed under a partial associative composition with identity \(1\). For each \(j\), edit \(a\), and boundary \(b\), the interpretation supplies
~~~

NEW
~~~text
\(V\) is a set of ports, each with a nonempty value domain \(X_v\). A valuation is an element of \(X_D=\prod_v X_v\). \(J\) indexes components; each component \(j\) has a footprint \(V_j\subseteq V\). Each port is **assigned** by at most one component, which has it in its footprint; a component may assign several ports, and which component assigns which port is part of the organization's data. \(B\) is a set of boundary conditions. \(A\) is a set of admitted edits, closed under a partial associative composition with identity \(1\). For each \(j\), edit \(a\), and boundary \(b\), the interpretation supplies
~~~

### Amendment 2.02

- kind: replace
- later lines: 135
- findings: N2-04
- decision: wording
- reason: The input edit must replace only the component that assigns the port, as the word alone already says, so that an edit that also deletes or changes another component does not make the port an input.

OLD
~~~text
No role assignment is supplied. A port \(v\) is an **input** under \(A\) when \(A\) contains an edit that sets \(v\) alone, replacing the component that assigns it.
~~~

NEW
~~~text
No role assignment is supplied. A port \(v\) is an **input** under \(A\) when \(A\) contains an edit that sets \(v\) alone, replacing only the component that assigns it.
~~~

### Amendment 2.03

- kind: replace
- later lines: amendment 2.02
- findings: N2-03
- decision: R2.8
- reason: Role comparisons, and by the same rule the input role (a sibling clause reading the same kind of edit), read only edits that set every port assigned by each component they replace, so that setting one port of a component that assigns two does not free the other and report a false dependence.

OLD
~~~text
No role assignment is supplied. A port \(v\) is an **input** under \(A\) when \(A\) contains an edit that sets \(v\) alone, replacing only the component that assigns it.
~~~

NEW
~~~text
No role assignment is supplied. A port \(v\) is an **input** under \(A\) when \(A\) contains an edit that sets \(v\) alone, replacing only the component that assigns it. An edit that sets a port is read by a role, in this definition or in a comparison below, only when it sets every port assigned by each component it replaces.
~~~

### Amendment 2.04

- kind: replace
- later lines: 142
- findings: N2-02
- decision: wording
- reason: The composite read by the masking comparison sets exactly the ports its two edits set, to the same target sets, and replaces exactly the components they replace, so that a composite that also sets the tested port, or drops the setting of u, cannot decide a direction.

OLD
~~~text
Where another port masks the dependence, as when \(w\) is the exclusive-or of \(u\) and \(u'\), compare a composite edit \(a_u\circ a_m\) with \(a_m\), where \(a_u\) sets \(u\) alone, as in the first condition, \(a_m\) sets the masking port \(u'\) and may set other ports but sets neither \(u\) nor \(w\), each of \(a_u\), \(a_m\) and the composite replaces only the components that assign the ports it sets, and the composite is admitted by \(C\). The comparison is
~~~

NEW
~~~text
Where another port masks the dependence, as when \(w\) is the exclusive-or of \(u\) and \(u'\), compare a composite edit \(a_u\circ a_m\) with \(a_m\), where \(a_u\) sets \(u\) alone, as in the first condition, \(a_m\) sets the masking port \(u'\) and may set other ports but sets neither \(u\) nor \(w\), each of \(a_u\), \(a_m\) and the composite replaces only the components that assign the ports it sets, the composite sets exactly the ports that \(a_u\) and \(a_m\) set, each to the target set that edit gives it, and replaces exactly the components they replace, and the composite is admitted by \(C\). The comparison is
~~~

### Amendment 2.05

- kind: replace
- later lines: 146
- findings: N2-02
- decision: wording
- reason: The same requirement on the composites read by the condition for an absent dependence, the sibling clause that also compares a composite with one of its edits.

OLD
~~~text
A boundary condition that fixes the masker may play the role of \(a_m\) when the contract admits both comparisons and the boundary itself is not chosen after seeing the answer. Masking requires a genuine port-setting intervention or a declared fixed boundary, not observational selection on a downstream collider. Since \(a_m\) may set any ports other than \(u\) and \(w\), no port need be known in advance to mask. Where no comparison \(C\) supplies shows that the values \(w\) takes depend on \(u\), the dependence is absent if those comparisons exhaust the ways of holding the other ports: for every set of ports other than \(u\) and \(w\), the empty set included, every choice of a single value for each of them and every value \(x\) of \(u\), \(C\) contains, at one boundary, both an edit that sets exactly those ports to those values (the identity, for the empty set) and its composite with an edit that sets \(u\) alone to \(\{x\}\), each of these edits replacing only the components that assign the ports it sets. Otherwise the dependence is unknown rather than absent.
~~~

NEW
~~~text
A boundary condition that fixes the masker may play the role of \(a_m\) when the contract admits both comparisons and the boundary itself is not chosen after seeing the answer. Masking requires a genuine port-setting intervention or a declared fixed boundary, not observational selection on a downstream collider. Since \(a_m\) may set any ports other than \(u\) and \(w\), no port need be known in advance to mask. Where no comparison \(C\) supplies shows that the values \(w\) takes depend on \(u\), the dependence is absent if those comparisons exhaust the ways of holding the other ports: for every set of ports other than \(u\) and \(w\), the empty set included, every choice of a single value for each of them and every value \(x\) of \(u\), \(C\) contains, at one boundary, both an edit that sets exactly those ports to those values (the identity, for the empty set) and its composite with an edit that sets \(u\) alone to \(\{x\}\), each of these edits replacing only the components that assign the ports it sets, and the composite setting exactly the ports its two edits set, each to the target set that edit gives it, and replacing exactly the components they replace. Otherwise the dependence is unknown rather than absent.
~~~

### Amendment 2.06

- kind: replace
- later lines: 150
- findings: N2-04
- decision: wording
- reason: The observation edit is read in the contract, as every other role comparison is, and replaces only the component reporting v, as the gloss that only the reading changes already says.

OLD
~~~text
A port \(v\) is an **observation** of \(u\) when it is downstream of \(u\) and \(A\) contains an edit that alters the relation reporting \(v\) without altering \(u\): change only the reading, and the reported part stays as it was. The direction of an organization is a consequence of which edits it admits and how its solutions move under them, not a stipulation about which way an equation is read.
~~~

NEW
~~~text
A port \(v\) is an **observation** of \(u\) when it is downstream of \(u\) and \(C\) contains an edit that replaces only the component reporting \(v\), altering its relation without altering the values \(u\) takes: change only the reading, and the reported part stays as it was. The direction of an organization is a consequence of which edits it admits and how its solutions move under them, not a stipulation about which way an equation is read.
~~~

### Amendment 2.07

- kind: replace
- later lines: 219
- findings: A-08
- decision: R2.1
- derivations: Part VI (S), (B), (D)
- reason: A missing scope, setting or relation is a missing input, and it leaves an assessment unsettled exactly when the verdict depends on it in the sense of Part XIV, so that a verdict every completion gives is not reported as unsettled.

OLD
~~~text
A missing scope, an undeclared setting on which the question depends, or an unstated component relation leaves the corresponding assessment unsettled. If a supplied claim expressly excludes a region without supplying a reason, the defect is a stated but unjustified exclusion; if the exclusion is discovered only by comparing the claim with the target's admitted changes, it is a silent exclusion. Neither is converted into a successful account by choosing the missing input from the desired answer.
~~~

NEW
~~~text
A missing scope, an undeclared setting on which the question depends, or an unstated component relation is a missing input, and leaves the corresponding assessment unsettled exactly when its verdict depends on that input (Part XIV). If a supplied claim expressly excludes a region without supplying a reason, the defect is a stated but unjustified exclusion; if the exclusion is discovered only by comparing the claim with the target's admitted changes, it is a silent exclusion. Neither is converted into a successful account by choosing the missing input from the desired answer.
~~~

### Amendment 2.08

- kind: replace
- later lines: amendment 2.07
- findings: A-03
- decision: R2.5
- reason: A missing scope is the case where the target's admitted changes have not been supplied; where they have been, an exclusion found only by comparison is silent and the account fails non-vacuity, so the two cases no longer overlap.

OLD
~~~text
A missing scope, an undeclared setting on which the question depends, or an unstated component relation is a missing input, and leaves the corresponding assessment unsettled exactly when its verdict depends on that input (Part XIV). If a supplied claim expressly excludes a region without supplying a reason, the defect is a stated but unjustified exclusion; if the exclusion is discovered only by comparing the claim with the target's admitted changes, it is a silent exclusion. Neither is converted into a successful account by choosing the missing input from the desired answer.
~~~

NEW
~~~text
A scope is missing when the target's admitted changes have not been supplied, so that the contract cannot be compared with them. A missing scope, an undeclared setting on which the question depends, or an unstated component relation is a missing input, and leaves the corresponding assessment unsettled exactly when its verdict depends on that input (Part XIV). If a supplied claim expressly excludes a region without supplying a reason, the defect is a stated but unjustified exclusion; if the exclusion is discovered only by comparing the claim with the target's admitted changes, it is a silent exclusion, and the account fails non-vacuity (Part V). Neither is converted into a successful account by choosing the missing input from the desired answer.
~~~

### Amendment 2.09

- kind: replace
- later lines: amendment 2.08
- findings: A-05
- decision: R2.6
- reason: An exclusion stated without a reason leaves the account to be assessed at its stated scope, and the separate claim that the restriction is appropriate is unsettled until a reason is given and never certified; the last sentence says that neither kind of exclusion yields an account of a broader question.

OLD
~~~text
A scope is missing when the target's admitted changes have not been supplied, so that the contract cannot be compared with them. A missing scope, an undeclared setting on which the question depends, or an unstated component relation is a missing input, and leaves the corresponding assessment unsettled exactly when its verdict depends on that input (Part XIV). If a supplied claim expressly excludes a region without supplying a reason, the defect is a stated but unjustified exclusion; if the exclusion is discovered only by comparing the claim with the target's admitted changes, it is a silent exclusion, and the account fails non-vacuity (Part V). Neither is converted into a successful account by choosing the missing input from the desired answer.
~~~

NEW
~~~text
A scope is missing when the target's admitted changes have not been supplied, so that the contract cannot be compared with them. A missing scope, an undeclared setting on which the question depends, or an unstated component relation is a missing input, and leaves the corresponding assessment unsettled exactly when its verdict depends on that input (Part XIV). If a supplied claim expressly excludes a region without supplying a reason, the defect is a stated but unjustified exclusion: the missing reason neither fails nor unsettles the account, which is assessed at its stated scope, and the separate claim that the restriction is appropriate is unsettled until a reason is supplied and is never certified by the semantics; if the exclusion is discovered only by comparing the claim with the target's admitted changes, it is a silent exclusion, and the account fails non-vacuity (Part V). Neither is converted into a successful account of a broader question, and no missing input is chosen from the desired answer.
~~~

### Amendment 2.10

- kind: replace
- later lines: 246
- findings: A-06
- decision: wording
- derivations: Derivation 11
- reason: The maps are not confined to the stated scope, since (F1) translates values of anchor solutions that lie outside it, as the example at later line 382 does; the in-scope restriction governs the induced query alone (sibling of amendment 2.16).

OLD
~~~text
where \(\pi:X_D\to X_E\) on the stated scope, \(\tau\) translates edits, \(\sigma\) translates boundaries, \(\lambda\) assigns each active component \(k\) of \(E\) a nonempty anchor subnetwork \(\lambda(k)\subseteq J_D\), and \(\phi_k\) translates values on the anchor's exposed ports \(\partial\lambda(k)\) onto the ports \(V_k\) of \(k\). The exposed ports include every port the anchor shares with the rest of \(D\), so no tie to the rest of \(D\) bypasses them. The translations are assembled port by port: each port \(w\) of \(E\) is computed by one map \(\pi_w\) from a fixed set of ports of \(D\), exposed by the anchor of every active component that has \(w\); \(\pi\) is \((\pi_w)_w\), and \(\phi_k\) is \((\pi_w)_{w\in V_k}\). For a set \(U\) of active components, \(\lambda(U)\) is the union of their anchors, \(\partial\lambda(U)\) the union of their exposed ports, and \(\phi_U=(\pi_w)_{w\in V_U}\).
~~~

NEW
~~~text
where \(\pi:X_D\to X_E\), \(\tau\) translates edits, \(\sigma\) translates boundaries, \(\lambda\) assigns each active component \(k\) of \(E\) a nonempty anchor subnetwork \(\lambda(k)\subseteq J_D\), and \(\phi_k\) translates values on the anchor's exposed ports \(\partial\lambda(k)\) onto the ports \(V_k\) of \(k\). The exposed ports include every port the anchor shares with the rest of \(D\), so no tie to the rest of \(D\) bypasses them. The translations are assembled port by port: each port \(w\) of \(E\) is computed by one map \(\pi_w\) from a fixed set of ports of \(D\), exposed by the anchor of every active component that has \(w\); \(\pi\) is \((\pi_w)_w\), and \(\phi_k\) is \((\pi_w)_{w\in V_k}\). For a set \(U\) of active components, \(\lambda(U)\) is the union of their anchors, \(\partial\lambda(U)\) the union of their exposed ports, and \(\phi_U=(\pi_w)_{w\in V_U}\).
~~~

### Amendment 2.11

- kind: replace
- later lines: 248
- findings: B-12
- decision: wording
- derivations: Derivation 3
- reason: A claim that ranges over transports declares its map class, which may be the unrestricted class, and an undeclared class is a missing input wherever the verdict depends on it.

OLD
~~~text
The admissible forms of the maps \(\pi_w\) are part of the claim. A map class may be restricted by physical, computational, descriptive, or resource constraints, but the restriction is declared before fidelity is assessed and is not selected because it produces the desired alignment. An unrestricted map class can make a fidelity result uninformative even when every equation is satisfied.
~~~

NEW
~~~text
The admissible forms of the maps \(\pi_w\) are part of the claim. A claim that ranges over transports, such as a representation claim (R), an underdetermination claim (Derivation 3) or a mechanistic claim (Part XII), declares the class of maps it ranges over, which may be the unrestricted class; an undeclared class is a missing input wherever the verdict depends on it (Part XIV). A map class may be restricted by physical, computational, descriptive, or resource constraints, but the restriction is declared before fidelity is assessed and is not selected because it produces the desired alignment. An unrestricted map class can make a fidelity result uninformative even when every equation is satisfied.
~~~

### Amendment 2.12

- kind: replace
- later lines: 299
- findings: B-06
- decision: R2.4
- reason: The declared interpretation must agree with the transport's own translation on the carrier contract, so that the content's answers are read at the pairs at which fidelity is checked.

OLD
~~~text
Let \(C_o\) be a contract on the carrier's organization and \(C_c\) a contract on the content. A declared interpretation \(\iota_{o,c}\) maps each pair of \(C_o\) to the corresponding pair of \(C_c\), preserving identity and the composition needed by the claim. Fidelity of \(t:\operatorname{Org}_\ell(o)\to c\) is evaluated on \(C_o\); the content's answers are read at the translated pairs \(\iota_{o,c}(a,b)\). Then
~~~

NEW
~~~text
Let \(C_o\) be a contract on the carrier's organization and \(C_c\) a contract on the content. A declared interpretation \(\iota_{o,c}\) maps each pair of \(C_o\) to the corresponding pair of \(C_c\), preserving identity and the composition needed by the claim, and (R) requires it to agree with the translation of the transport it names, \(\iota_{o,c}(a,b)=(\tau(a),\sigma(b))\) for every \((a,b)\in C_o\), so that a claim whose transport translates a pair of \(C_o\) elsewhere fails for that transport. Fidelity of \(t:\operatorname{Org}_\ell(o)\to c\) is evaluated on \(C_o\); the content's answers are read at the translated pairs \(\iota_{o,c}(a,b)\), which are the pairs at which fidelity is checked. Then
~~~

### Amendment 2.13

- kind: replace
- later lines: 301
- findings: B-06
- decision: R2.4
- reason: Writes the agreement of the transport's translation with the declared interpretation into (R) as a conjunct.

OLD
~~~text
\operatorname{Rep}_\ell(o,c;D)\iff\exists t\,[\operatorname{Prod}(o,t)\land\operatorname{Faithful}_{C_o}(t:\operatorname{Org}_\ell(o)\to c)\land\operatorname{Dir}(t,c,D)],\qquad \operatorname{Rep}_\ell(o,c)\iff\exists D\,\operatorname{Rep}_\ell(o,c;D). \tag{R}
~~~

NEW
~~~text
\operatorname{Rep}_\ell(o,c;D)\iff\exists t\,[\operatorname{Prod}(o,t)\land\operatorname{Faithful}_{C_o}(t:\operatorname{Org}_\ell(o)\to c)\land(\tau\times\sigma)|_{C_o}=\iota_{o,c}\land\operatorname{Dir}(t,c,D)],\qquad \operatorname{Rep}_\ell(o,c)\iff\exists D\,\operatorname{Rep}_\ell(o,c;D). \tag{R}
~~~

### Amendment 2.14

- kind: replace
- later lines: 320
- findings: B-07
- decision: R2.3
- derivations: Derivation 4, Derivation 10
- reason: A violation is a wrong expectation at a pair of the declared contract, read with the query of S induced from the query on the organization t maps from, so that a failure of fidelity the query does not read is not a violation.

OLD
~~~text
- a **violation** occurs when the claimed fidelity of \(t\) fails at \((a,b)\) on \(C_t\), relative to the same query and target;
~~~

NEW
~~~text
- a **violation** occurs when the expectation is wrong at \((a,b)\): it differs from the answer at \((a,b)\) of the same query on the organization \(t\) maps from, of which the query of \(S\) is the query induced through \(t\) (Part V);
~~~

### Amendment 2.15

- kind: replace
- later lines: 323
- findings: B-14
- decision: R2.3
- derivations: Derivation 4
- reason: States that the pairs of the history lie in the declared contract and are coupled pairs, and why a violation there is a failure of tracking, so that the sentence calling it designed error or malfunction follows.

OLD
~~~text
A violation inside \(H\) is designed error or malfunction, not surprise. A system with no transport cannot be surprised. A system whose history exhausts its contract cannot be surprised. Surprise requires an incomplete selection history: the declared contract contains changes the system's correspondence was never shaped against (Derivation 4). Whether the correspondence could have been otherwise at such a change is a fact about its population (Derivation 3).
~~~

NEW
~~~text
The pairs of \(H\) lie in \(C_t\), each the image under the coupling of a pair of the target (Part IV), and they are the normal conditions of \(t\). A transport faithful at a pair, with its query induced through it, has the right expectation there (Part V), so a violation inside \(H\) is a failure of tracking within the normal conditions: designed error or malfunction, not surprise. A system with no transport cannot be surprised. A system whose history exhausts its contract cannot be surprised. Surprise requires an incomplete selection history: the declared contract contains changes the system's correspondence was never shaped against (Derivation 4). Whether the correspondence could have been otherwise at such a change is a fact about its population (Derivation 3).
~~~

### Amendment 2.16

- kind: replace
- later lines: 348
- findings: A-06
- decision: wording
- reason: The induced query reads through the map projected onto the assembled organization's ports, as (F2) does, and the in-scope restriction governs the induced query alone, not the grouping check of (F1).

OLD
~~~text
be the solutions actually in scope. The map \(\pi\) is assessed on \(\mathcal S_C(D)\), not on unrelated valuations in \(X_D\). The query on \(E|\langle\Gamma\rangle\) is induced through \(\pi\): if two in-scope target valuations have the same image, they must have the same query answer for the induced query to be well-defined. For every \((a,b)\in C\),
~~~

NEW
~~~text
be the solutions actually in scope. For the induced query, the map \(\pi\) is assessed on \(\mathcal S_C(D)\), not on unrelated valuations in \(X_D\); (F1) translates every value of the anchor relations it compares, in scope or not. The query on \(E|\langle\Gamma\rangle\) is induced through \(\pi\) projected onto \(V_{\langle\Gamma\rangle}\), as (F2) reads it: if two in-scope target valuations have the same projected image, they must have the same query answer for the induced query to be well-defined. For every \((a,b)\in C\),
~~~

### Amendment 2.17

- kind: replace
- later lines: amendment 2.16
- findings: A-06
- decision: R2.2
- derivations: Part VII examples
- reason: A query read through the map is a reading of each solution combined by an operation on sets of readings that is carried unchanged to the candidate; the per-valuation condition applies to the reading, pair by pair where the reading reads the pair, and a query not of this form has no induced query.

OLD
~~~text
be the solutions actually in scope. For the induced query, the map \(\pi\) is assessed on \(\mathcal S_C(D)\), not on unrelated valuations in \(X_D\); (F1) translates every value of the anchor relations it compares, in scope or not. The query on \(E|\langle\Gamma\rangle\) is induced through \(\pi\) projected onto \(V_{\langle\Gamma\rangle}\), as (F2) reads it: if two in-scope target valuations have the same projected image, they must have the same query answer for the induced query to be well-defined. For every \((a,b)\in C\),
~~~

NEW
~~~text
be the solutions actually in scope. For the induced query, the map \(\pi\) is assessed on \(\mathcal S_C(D)\), not on unrelated valuations in \(X_D\); (F1) translates every value of the anchor relations it compares, in scope or not. A query is read through the map as a **reading** \(\nu_p\) of each solution together with an operation \(\gamma_p\) on sets of readings, \(\operatorname{Ans}_p(a,b)=\gamma_p(\nu_p[\operatorname{Sol}_D(a,b)])\), where \(\nu_p\) may also read the pair and \(\gamma_p\) does not; a set-level answer, such as the absence of a kind of solution or the values of a feature on a fibre, is of this form. The query on \(E|\langle\Gamma\rangle\) is induced through \(\pi\) projected onto \(V_{\langle\Gamma\rangle}\), as (F2) reads it: if two in-scope target valuations have the same projected image, they must have the same reading for the induced reading to be well-defined; where the reading also reads the pair, this is required of two solutions at one pair, or at two pairs of \(C\) with one translation, and not across other pairs. The induced query applies \(\gamma_p\) unchanged to the induced readings of the candidate's solutions. A query that is not of this form, such as one that reads component structure beyond the solutions, has no induced query: (A) is not defined for it, and no account of it is claimed. For every \((a,b)\in C\),
~~~

### Amendment 2.18

- kind: replace
- later lines: 352
- findings: A-06
- decision: wording
- reason: The query is read on the assembled candidate through the projected map, as amendment 2.16 defines the induced query.

OLD
~~~text
The query \(\mathcal Q\) is held fixed and read on the assembled candidate through \(\pi\); an account of a different query is not an account of this one. The requirement of equality on in-scope solutions is not replaced by a stronger requirement over every physically or formally impossible valuation.
~~~

NEW
~~~text
The query \(\mathcal Q\) is held fixed and read on the assembled candidate through \(\pi\) projected onto \(V_{\langle\Gamma\rangle}\); an account of a different query is not an account of this one. The requirement of equality on in-scope solutions is not replaced by a stronger requirement over every physically or formally impossible valuation.
~~~

### Amendment 2.19

- kind: replace
- later lines: 354
- findings: N2-01
- decision: R2.9
- derivations: Attack A
- reason: The block witness replaces no component that assigns a port the query reads, so that deleting or rewriting the component that states the answer, which sets no port, is no witness.

OLD
~~~text
**Non-circular dependence.** The answer follows by evaluating the assembled candidate under its independent boundary conditions. The target's answer does not appear, at the declared grain, as an unanalysed boundary input or as a component; moving an assertion from an input slot into a component named "law" does not discharge this. A component whose role is merely to restate the target's answer is a restatement even if the candidate also contains a genuine account of a different question. There exists \((a,b)\in C\) that removes or replaces a nonempty block of \(\Gamma\) while preserving the other boundary conditions, and that does not itself set the queried port, under which the answer profile changes or ceases to be determined in the claimed way. The two requirements are separate: structural non-restatement blocks the answer being hidden in the starting organization, and the block witness shows that active organization does work under change.
~~~

NEW
~~~text
**Non-circular dependence.** The answer follows by evaluating the assembled candidate under its independent boundary conditions. The target's answer does not appear, at the declared grain, as an unanalysed boundary input or as a component; moving an assertion from an input slot into a component named "law" does not discharge this. A component whose role is merely to restate the target's answer is a restatement even if the candidate also contains a genuine account of a different question. There exists \((a,b)\in C\) that removes or replaces a nonempty block of \(\Gamma\) while preserving the other boundary conditions, and that replaces no component assigning a port the query reads, under which the answer profile changes or ceases to be determined in the claimed way. The two requirements are separate: structural non-restatement blocks the answer being hidden in the starting organization, and the block witness shows that active organization does work under change.
~~~

### Amendment 2.20

- kind: replace
- later lines: 362
- findings: D-04
- decision: R2.10
- derivations: Attack A, Derivation 8
- reason: Structural non-restatement is a criticizable judgment read through the cases Part V decides, not a condition on relations, and the claim that every conjunct is relational is narrowed to the others; the judgment inspects no label, so recodings receive the same judgment.

OLD
~~~text
Every conjunct is a condition on how supplied relations behave under the changes in \(C\). None inspects a label.
~~~

NEW
~~~text
Every conjunct is a condition on how supplied relations behave under the changes in \(C\), except structural non-restatement within non-circular dependence. Whether a component merely restates the target's answer is a criticizable judgment, read through the cases this Part decides ("\(p\) because \(p\)" and the bell beside the tide), and the semantics supplies no rule that certifies it, as it supplies none for the appropriateness of a scope (Part III). None inspects a label: candidates that differ only by a structure-preserving recoding receive the same verdict on each condition and the same judgment (Derivation 8).
~~~

### Amendment 2.21

- kind: replace
- later lines: 396
- findings: D-11
- decision: R2.7
- derivations: (FS)
- reason: Whether a standard is met is decided by (FS), class by class; a failure in the uncovered region does not change that verdict, is reported, and may never be cited as covered.

OLD
~~~text
or states that the contrast classes cover \(C\). An uncovered failure is not counted as a pass merely because no listed contrast class contains it. A value tolerance, which replaces the equalities of (F1) and (F2) by closeness under a declared metric on port values, is a further option; like (T2), it bounds accumulated error only with a declared modulus. An account or a representation may be claimed at a declared standard. A claim at a standard is a claim at a new index, and an exact question is not silently replaced by a graded one (Part VIII).
~~~

NEW
~~~text
or states that the contrast classes cover \(C\). Whether the transport meets the standard is decided by (FS), class by class; a pair of the uncovered region at which the transport fails does not change that verdict and is not counted as a pass: the graded claim reports each such pair and is never cited as covering it. A value tolerance, which replaces the equalities of (F1) and (F2) by closeness under a declared metric on port values, is a further option; like (T2), it bounds accumulated error only with a declared modulus. An account or a representation may be claimed at a declared standard. A claim at a standard is a claim at a new index, and an exact question is not silently replaced by a graded one (Part VIII).
~~~

### Amendment 2.22

- kind: replace
- later lines: 413
- findings: A-08
- decision: R2.1
- derivations: Finite monotone theorem, block theorem
- reason: Supports, critical blocks and boundaries are found under each joint way of supplying the missing inputs, one way for all candidates at once, and a verdict about them is settled where every such way agrees.

OLD
~~~text
No upward closure and no minimal member are assumed. For nonempty \(K\subseteq W\),
~~~

NEW
~~~text
No upward closure and no minimal member are assumed. Where (E) depends on a missing input for some candidate, (S), (B) and (D) are found under each joint way of supplying the missing inputs, one way for all the candidates at once, and a verdict about them is settled where every such way gives the same verdict and unsettled otherwise (Part XIV); the theorems below apply under each such way in which their assumptions hold. For nonempty \(K\subseteq W\),
~~~

### Amendment 2.23

- kind: replace
- later lines: 712 (Draft line 712)
- findings: B-12
- decision: wording
- reason: Lists the map class of every claim that ranges over transports among the declared inputs, beside that of a mechanistic claim.

OLD
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract and what makes a restriction appropriate (Part III); the family of variations in an assessment of support or boundary (Part VI); the system boundary, continuity and resource contract of an attribution (Part XII); the physical decomposition and admissible map class of a mechanistic claim; the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the shared-origin and evaluator provenance of a receipt; and what a carrier was produced to be, where no population or construction fixes it (Part IV).
~~~

NEW
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract and what makes a restriction appropriate (Part III); the family of variations in an assessment of support or boundary (Part VI); the system boundary, continuity and resource contract of an attribution (Part XII); the physical decomposition and admissible map class of a mechanistic claim, and the map class of any other claim that ranges over transports (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the shared-origin and evaluator provenance of a receipt; and what a carrier was produced to be, where no population or construction fixes it (Part IV).
~~~

### Amendment 2.24

- kind: replace
- later lines: amendment 2.23
- findings: B-06
- decision: R2.4
- reason: Lists the declared interpretation of a representation claim among the declared inputs.

OLD
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract and what makes a restriction appropriate (Part III); the family of variations in an assessment of support or boundary (Part VI); the system boundary, continuity and resource contract of an attribution (Part XII); the physical decomposition and admissible map class of a mechanistic claim, and the map class of any other claim that ranges over transports (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the shared-origin and evaluator provenance of a receipt; and what a carrier was produced to be, where no population or construction fixes it (Part IV).
~~~

NEW
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract and what makes a restriction appropriate (Part III); the family of variations in an assessment of support or boundary (Part VI); the system boundary, continuity and resource contract of an attribution (Part XII); the physical decomposition and admissible map class of a mechanistic claim, and the map class of any other claim that ranges over transports (Part IV); the interpretation of a representation claim (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the shared-origin and evaluator provenance of a receipt; and what a carrier was produced to be, where no population or construction fixes it (Part IV).
~~~

### Amendment 2.25

- kind: replace
- later lines: amendment 2.24
- findings: A-05
- decision: R2.6
- reason: The reason that makes a restriction appropriate is an input of the separate claim of appropriateness, which no condition of an account reads, and not an input of the account.

OLD
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract and what makes a restriction appropriate (Part III); the family of variations in an assessment of support or boundary (Part VI); the system boundary, continuity and resource contract of an attribution (Part XII); the physical decomposition and admissible map class of a mechanistic claim, and the map class of any other claim that ranges over transports (Part IV); the interpretation of a representation claim (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the shared-origin and evaluator provenance of a receipt; and what a carrier was produced to be, where no population or construction fixes it (Part IV).
~~~

NEW
~~~text
**Declared inputs.** Besides the two primitives, some claims take stated inputs that the semantics records and does not supply: the obligations \(O\) and \(P\) of a repair, with the occasions each covers (Part XI); the scope of a contract (Part III), and, for the separate claim that a restriction is appropriate, what makes it appropriate, which no condition of an account reads (Part III); the family of variations in an assessment of support or boundary (Part VI); the system boundary, continuity and resource contract of an attribution (Part XII); the physical decomposition and admissible map class of a mechanistic claim, and the map class of any other claim that ranges over transports (Part IV); the interpretation of a representation claim (Part IV); the candidate population and its fixing before an underdetermination claim; the participant setting where the claim depends on one; the responder's accessible recodings and resources; the shared-origin and evaluator provenance of a receipt; and what a carrier was produced to be, where no population or construction fixes it (Part IV).
~~~

### Amendment 2.26

- kind: replace
- later lines: 714
- findings: A-08
- decision: R2.1
- derivations: Part VI, Derivation 6
- reason: States the completion rule for every verdict: a verdict depends on its missing inputs when two joint ways of supplying them give different verdicts; it is settled where every such way agrees, and unsettled otherwise.

OLD
~~~text
Graded and scoped claims add their own: the standard of a graded claim (Part V), including its uncovered contrast region; the restriction of an omission claim to expected actions (Part VII); a measure over admitted states for a graded claim about information (Part VII). A verdict that depends on one of these is a verdict given the input; where the input is missing, the verdict is unsettled and the semantics says so rather than choosing the input from the verdict wanted.
~~~

NEW
~~~text
Graded and scoped claims add their own: the standard of a graded claim (Part V), including its uncovered contrast region; the restriction of an omission claim to expected actions (Part VII); a measure over admitted states for a graded claim about information (Part VII). A verdict that depends on one of these is a verdict given the input. An input is missing when it is one of these or of the inputs above and has not been stated, an index the claim needs that has not been declared, a component relation that has not been supplied (Part II), or the target's admitted changes where they have not been supplied (Part III). A verdict, whether of an account or of one of its conditions, of a role (Part II), of a standard (Part V), or of a support, critical block or boundary (Part VI), depends on its missing inputs when two joint ways of supplying them, each consistent with what has been supplied, give different verdicts. Where every such way gives the same verdict, that verdict is settled; otherwise the verdict is unsettled, and the semantics says so rather than choosing the input from the verdict wanted.
~~~

### Amendment 2.27

- kind: replace
- later lines: 792
- findings: B-08
- decision: wording
- derivations: Derivation 4
- reason: Derivation 4's claim speaks of the declared contract of the selected transport, which is where surprise is defined, and keeps the comparison with the admitted changes as a consequence.

OLD
~~~text
**Claim.** A system can be surprised only if it holds a transport selected, directly or by induction, on a history \(H\) strictly smaller than the contract \(C\) of changes the world admits.
~~~

NEW
~~~text
**Claim.** A system can be surprised only if it holds a transport selected, directly or by induction, on a history \(H\) that leaves out some pair of the declared contract \(C_t\) of that transport; where \(H\subseteq C_t\), \(H\) is then strictly smaller than \(C_t\), and so than the changes the world admits.
~~~

### Amendment 2.28

- kind: replace
- later lines: 794
- findings: B-08
- decision: wording
- derivations: Derivation 4
- reason: The proof reads surprise on the declared contract and derives the comparison with the admitted changes from the contract being a declared subset of them.

OLD
~~~text
*Proof.* Surprise is defined as a violation at \((a,b)\notin H\). If there is no transport there is no expectation and hence no violation. If \(H=C\), every occurring \((a,b)\) is in \(H\), so no violation at \((a,b)\notin H\) exists. ∎
~~~

NEW
~~~text
*Proof.* Surprise is defined as a violation at a pair \((a,b)\) of \(C_t\) with \((a,b)\notin H\). If there is no transport there is no expectation and hence no violation. If \(H\) contains \(C_t\), every occurring \((a,b)\) of \(C_t\) is in \(H\), so no violation at \((a,b)\notin H\) exists. Where \(H\subseteq C_t\), a pair of \(C_t\) outside \(H\) makes \(H\) strictly smaller than \(C_t\), and \(C_t\) is a declared subset of the admitted changes (Part III). ∎
~~~

### Amendment 2.29

- kind: replace
- later lines: 796
- findings: B-08
- decision: wording
- derivations: Derivation 4
- reason: The consequence speaks of a change of the declared contract outside the history, since a change outside that contract cannot surprise.

OLD
~~~text
**Consequence.** Surprise is not a feeling added to the semantics; it is the signature of a selected transport meeting a change outside its history. The two responses, extend \(H\) and let variation act, or construct a new transport, are the difference between learning and creating, and the semantics distinguishes them by their witnesses, not by their outcomes.
~~~

NEW
~~~text
**Consequence.** Surprise is not a feeling added to the semantics; it is the signature of a selected transport meeting a change of its declared contract outside its history. The two responses, extend \(H\) and let variation act, or construct a new transport, are the difference between learning and creating, and the semantics distinguishes them by their witnesses, not by their outcomes.
~~~

### Amendment 2.30

- kind: replace
- later lines: 836
- findings: B-08
- decision: wording
- derivations: Derivation 10
- reason: Derivation 10 declares the contract of the transport selected on H_0, containing the occlusions, and its query, so that the re-emergence is a violation at a pair of that contract outside the history.

OLD
~~~text
A simulation layer \(S_0\) with a transport \(t_0\) selected on a history \(H_0\) containing displacements and velocity changes but no occlusions, under a retention condition that requires fidelity on the history. \(S_0\) predicts occupancy from recent occupancy. It is faithful on \(H_0\).
~~~

NEW
~~~text
A simulation layer \(S_0\) with a transport \(t_0\) from \(P\), whose declared contract \(C_{t_0}\) is made of the displacements, velocity changes and occlusions of \(P\) and their compositions, under the exclusions stated for \(P\), selected on a history \(H_0\subseteq C_{t_0}\) containing displacements and velocity changes but no occlusions, under a retention condition that requires fidelity on the history. \(S_0\) predicts occupancy from recent occupancy; its query is the occupancy of the cells at each step, read through \(t_0\). It is faithful on \(H_0\).
~~~


## 4. Derivations and attacks after the amendments

Every status below is read off the candidate draft. The drafter's scripts are in `semantics/spec/05_revision/batch_2/scripts/`: `b2d_roles_amended.py` (10 claims), `b2d_block_witness_amended.py` (4 claims), `b2d_query_violation_amended.py` (7 claims) and `b2d_completion_amended.py` (6 claims). Each encodes the amended definitions in the words of the candidate draft, prints one line per claim and exits 0 with every claim holding, in under two seconds. The analysis's scripts in the same folder (`b2_*.py`) still pass and encode the earlier words. The scripts search small universes, so they are evidence and not proofs, except where a claim says that it is exhaustive over a stated universe.

| Derivation or attack | Status | Reason in one sentence | Script |
|---|---|---|---|
| Derivation 4 | holds as stated | With the history inside the declared contract, a pair of the contract outside the history exists exactly when the history is strictly smaller than the contract, and the contract is a declared part of the admitted changes. | `b2d_query_violation_amended.py` (D4, V1) |
| Derivation 10 (declared contract, roles, surprise) | holds as stated | The occlusion of cell 2 is a pair of the declared contract of the selected transport outside its history, at which the expectation {5} differs from the target's {3,5}; no role verdict of the derivation reads an amended clause. | `b2d_query_violation_amended.py` (D10) |
| Attack A | holds as stated | An answer that moves only when it is overwritten has no block witness under the amended clause, and conclusion-as-premise is one of the cases the restatement judgment is read through. | `b2d_block_witness_amended.py` |
| Part VII examples read through the map | holds as stated | Each query the examples read through a map is a reading of each solution with an operation on the set of readings, so (A) is defined for it. | `b2d_query_violation_amended.py` (Q1, Q2) |
| Derivation 2 (agreement part) | holds as stated | It assumes (A), which is defined only for a query of the reading-and-operation form, and its proof uses (A) and (F2) pair by pair as before. | `b2d_query_violation_amended.py` (Q1) |
| Derivation 3 | holds as stated | It ranges over a declared population, which fixes the transports it ranges over, and the amended map-class clause asks no more. | none |
| Derivation 6 | could not be made to hold | The judgment of structural non-restatement is neither a predicate defined from the primitives nor a declared input, so the claim that every predicate is so defined fails for it until the owner chooses (section 9, point 2). | none |
| Derivation 8 | holds with a hypothesis the amended text states | Its proof covers conjunctions of equalities and existence claims, and the judgment, which is neither, is carried by the statement at draft line 362 that recoded candidates receive the same judgment. | none |
| Derivation 11 | holds as stated | It uses the induced query only through (F2), whose projection the amended (A) now shares, and the removal of the scope from the definition of the translation leaves its (F1) displays as they were. | none |
| Part VI: finite monotone theorem and block theorem | holds with a hypothesis the amended text states | Under each joint completion of the missing inputs in which (E) is upward closed and finite the proofs go through unchanged, and draft line 413 applies them only there. | `b2d_completion_amended.py` (C2, C6) |
| (FS) and (FC) | holds as stated | Whether the standard is met is decided class by class, and the uncovered region is reported, never counted; (FC) is unchanged. | `b2d_completion_amended.py` (C5) |
| Roles of Part II | holds as stated | Every settled verdict on dependence under the amended words agrees with the verdict on the full contract of well-formed edits in the search. | `b2d_roles_amended.py` |
| Non-vacuity, the missing scope and the stated exclusion (Part III and later line 356) | holds as stated | The missing scope, the silent exclusion and the unreasoned stated exclusion each receive one verdict, as the completion rule gives. | `b2d_completion_amended.py` (C1, C3, C4) |
| Derivation 1 | holds as stated | It reads no amended clause beyond the port-setting edits of a correspondence, which the assignment of draft line 111 leaves as they were. | none |

### Derivation 4: surprise requires an incomplete history

Claim and scope. The claim speaks of the declared contract of the selected transport, and the history lies inside it.
Draft line 793: "and so than the changes the world admits."
Draft line 323: "is a failure of tracking within the normal conditions: designed error or malfunction, not surprise."

Proof sketch. Surprise is a violation at a pair of the declared contract outside the history (later text lines 317 to 322, with draft line 320). With no transport there is no expectation and no violation. If the history contains the contract, no pair of the contract lies outside it. Draft line 323 puts the pairs of the history in the contract, so a pair of the contract outside the history makes the history strictly smaller than the contract, and the contract is a declared part of the admitted changes, so the history is strictly smaller than them too. The proof reads only the definition of surprise; it does not need the world's admitted changes to be the contract.
Draft line 795: "Surprise is defined as a violation at a pair"

Why a violation inside the history is not surprise. Let the query of the system be induced through its transport, with a well-defined reading (draft line 348). At a pair where (F2) holds, the system's solutions are the projected images of the target's, so applying the operation to the induced readings of the system's solutions gives the operation applied to the target's readings: the expectation is right. A violation at a pair therefore implies that (F2) fails there, and inside the history, whose pairs are coupled pairs and the normal conditions of the transport, that is a failure of tracking.

Finite cases. `b2d_query_violation_amended.py`, claim D4: over every declared contract of up to four pairs and every history inside it, a pair of the contract outside the history exists exactly when the history is strictly smaller. Claim V1: over 598,496 expectation checks (exhaustive on a universe of two pairs, three target values, two model values, readings into {0,1} that read the pair or not, and four operations), a wrong expectation occurs only where (F2) fails at the pair.

### Derivation 10: a two-layer episode

Claim and scope. The selected transport has a declared contract, made of the displacements, velocity changes and occlusions and their compositions, and the history is inside it and has no occlusion. The system's query is read through the transport.
Draft line 837: "its query is the occupancy of the cells at each step, read through"
Later text line 838: "and is violated when the thing re-emerges at cell 3, a cell consistent with its velocity."

Proof sketch. The occlusion of cell 2 is a pair of the declared contract outside the history. The target's occupancy at the last step is {3,5}; the system, which carries nothing forward from a hidden cell, expects {5}. Under draft line 320 that is a wrong expectation at a pair of the contract, a violation, and outside the history, a surprise. The responses and the twin-kind claims are unchanged by this batch. The derivation uses no role verdict: its initial states are declared assembly background "as inputs are", which places them and does not assert the input role. Whether one initial-state component assigns both position and velocity is the organization's data under draft line 111, and the derivation does not state it; no claim of the derivation turns on it.
Draft line 835: "assigning their contingent initial positions and velocities"

Finite cases. `b2d_query_violation_amended.py`, claim D10: the three occupancy runs come out as the derivation states them, the occlusion is in the declared contract and not in the history, the expectation {5} differs from {3,5} at the last step, and no rule from earlier occupancy is right under both the occlusion and the occlusion with velocity zero.

### Attack A: sufficiency

Claim and scope. Attack A names the classic failures. Batch 2 changes two of the clauses they rest on.
Later text line 727: "and an answer that moves only when it is overwritten, fail non-circular dependence."
Draft line 354: "and that replaces no component assigning a port the query reads"
Draft line 362: "is a criticizable judgment, read through the cases this Part decides"

Proof sketch. An answer that moves only when it is overwritten moves only under edits that replace the component assigning the queried port, and the block witness of draft line 354 excludes every such edit, so it has no witness and fails non-circular dependence. Conclusion-as-premise ("p because p") is the first of the cases the restatement judgment is read through, so it fails structural non-restatement. A component that genuinely does work under change keeps a witness. The attack still asks for a candidate that meets every condition and explains nothing, and the only clause that is not relational is a judgment bounded by the cases it is read through; section 9, point 3, records what that costs.

Finite cases. `b2d_block_witness_amended.py`, exhaustive over 225 organizations: in all 27 organizations whose answer moves only when the component assigning the queried port is replaced, no amended witness exists (BW1), while the earlier words accept all 27 (BW2); all 180 genuine dependences keep a witness (BW3); "p because p" passes the earlier clause by deleting its own component and fails the amended one (BW4).

### The Part VII examples read through the map

Claim and scope. Draft line 348 requires a query read through a map to be a reading of each solution combined by an operation, and says that a query not of that form has no induced query.
Draft line 348: "a set-level answer, such as the absence of a kind of solution or the values of a feature on a fibre, is of this form."

Proof sketch. The skew-symmetric matrices: the reading is whether the matrix is invertible and the operation is "none is". Identification: the reading is the feature, and the operation collects the values on the fibre. Obstruction and rule status read a property of each solution and collect it, which is the same form. Where (F2) holds at a pair and the induced reading is well defined, the expectation computed on the candidate equals the target's answer (the proof under Derivation 4). The example of later line 382 shows why the in-scope restriction governs the induced query only: (F1) translates values outside the solutions there.
Draft line 348: "(F1) translates every value of the anchor relations it compares, in scope or not."

Finite cases. `b2d_query_violation_amended.py`: Q1, exhaustive over 245,152 pair checks, (F2) with a well-defined induced reading gives (A); Q2, a reading that reads the pair can be well defined pair by pair where the condition taken across all pairs would reject it; Q3, a read port translated outside the assembled organization is read through the projected map and fails there; Q4, in the example of later line 382, (F1) fails, (F2) holds and the expectation is right.

### Derivation 2: indistinguishable candidates

Its agreement part assumes (A) for both candidates. Under draft line 348 (A) is defined only for a query of the reading-and-operation form, so the assumption includes that, and the proof is unchanged.
Later text line 774: "The answer profiles coincide by (A), and the matches hold by (F2)."

### Derivation 3: selected transports are underdetermined

Draft line 248 asks an underdetermination claim to declare the class of maps it ranges over. Derivation 3 ranges over a declared population, and the population is already among the declared inputs, so the transports it ranges over are fixed by it, and the claim holds as stated.
Draft line 712: "the candidate population and its fixing before an underdetermination claim"

### Derivation 6: there are two primitives

The claim is that every predicate is defined from the primitives, declared indices and declared inputs. Under R2.10 option B the judgment of structural non-restatement is neither defined from the primitives nor listed as a declared input, so the claim fails for the conjunct of non-circular dependence that uses it. Batch 2 does not amend Derivation 6, which belongs to batch 4, and the choice is sent back (section 9, point 2).
Later text line 808: "Every predicate in Parts II–XIII is defined from"
Draft line 362: "the semantics supplies no rule that certifies it"

The completion rule of draft line 714 is defined from declared inputs and their joint completions, so it does not touch the claim.

### Derivation 8: equivariance under recoding

Its proof covers conjunctions of equalities and existence claims, which the judgment is not. Draft line 362 states that candidates that differ only by a structure-preserving recoding receive the same judgment, which carries the claim over the judged clause; with that statement the derivation holds.
Later text line 824: "Each is a conjunction of equalities and existence claims"
Draft line 362: "receive the same verdict on each condition and the same judgment (Derivation 8)."

### Derivation 11: faithful transports compose

It uses the induced query only through (F2), and (F2) was already projected onto the ports of the assembled organization (batch 1). The amended (A) reads the query through the same projection, and the definition of the translation does not carry the scope, which only the induced query needs (draft line 348); the (F1) displays of the derivation are unchanged. As far as this batch touches it, it holds as stated; the rest is left to batch 3.
Draft line 246: "where \(\pi:X_D\to X_E\), \(\tau\) translates edits"

### Part VI: finite monotone theorem and block theorem

Supports, critical blocks and boundaries are found under one joint completion at a time, the same for every candidate, and the theorems are applied under each completion in which their assumptions hold.
Draft line 413: "one way for all the candidates at once"
Draft line 413: "the theorems below apply under each such way in which their assumptions hold."

Proof sketch. Fix a completion. (E) is then a definite predicate on subsets of W, and the theorems' proofs use only upward closure, finiteness and the full set's being a support, so under each completion that meets them they go through. A verdict across completions is settled where every completion agrees (draft line 714). Completing each candidate apart would be wrong: where E of {k1,k2} and E of {k1} read one missing input and E of {k2} is false, "k2 is critical" is false under every joint completion but would be unsettled if each candidate were completed on its own.

Finite cases. `b2d_completion_amended.py`: C2 is that case; C6 checks, over 4,864 completions in which (E) is upward closed on three commitments, that every superset of a support supports.

### (FS) and (FC)

Draft line 396: "is not counted as a pass"

The standard is decided by (FS) class by class; a failing pair of the uncovered region changes no class's verdict and is reported. `b2d_completion_amended.py`, C5, checks over every set of failing pairs on four pairs with one uncovered that the verdict never changes with the uncovered pair and that the uncovered pair is never counted as a pass. (FC) is unchanged.

### Roles of Part II

Draft line 111: "a component may assign several ports, and which component assigns which port is part of the organization's data."
Draft line 133: "only when it sets every port assigned by each component it replaces."

`b2d_roles_amended.py` encodes draft lines 111, 121, 133 and 135 to 148, with the ports an edit sets computed from what it does to the components. Over 8,320 random contracts (seed 20261211) on 208 organizations, every settled verdict on the dependence of w on u under the amended words agrees with the full contract of well-formed edits (S1); the words before this batch give 2,074 contradicted settled verdicts (S2); on one-port components the two agree (S3). K1 and K2 are the composite faults that amendments 2.04 and 2.05 remove; A1 is the two-port component case that 2.03 removes; I1, O1 and O2 are the input and observation cases of 2.02 and 2.06. A2 shows the cost recorded in section 9, point 1: on draft line 121 no edit sets two ports of one component, so no role reads an edit that replaces a component assigning two ports.

### Non-vacuity, the missing scope and the stated exclusion

Draft line 219: "the account fails non-vacuity (Part V)."
Later text line 356: "An undeclared setting or map class on which the verdict depends leaves the assessment unsettled."

Later line 356 is unchanged and reads as draft line 714 defines "depends". Where the admitted changes are not supplied, an account otherwise passing is unsettled and one failing another condition is settled as failing (`b2d_completion_amended.py`, C1 and C3); with them supplied an unstated omission fails non-vacuity, and the same omission stated passes at its stated scope (C3); an exclusion stated without a reason leaves the account's verdict to fidelity at the stated scope and the appropriateness claim unsettled (C4). Grievance 4 (later line 65), which says the exclusion must be stated, agrees.
Later text line 65: "it is caught by the requirement that the exclusion be stated (non-vacuity, Part V)"

### Derivation 1: kind preservation

It reads the port-setting clause of correspondences, which batch 1 fixed; draft line 111 makes which component assigns which port part of the data and leaves which edits are port-setting where draft line 121 puts them. It holds as stated.

### Other clauses that use an amended clause

- Later lines 201, 236, 325, 370, 372, 374, 451, 453, 467, 716 and 718 were read against the amended clauses and need no change. Line 718 orders (A) after the in-scope query induction, which draft line 348 defines.
- Later line 356 (non-vacuity) speaks of a relabelling-only contract failing non-circular dependence; that is unchanged (D-15 is code only).

## 5. Every finding of the batch and its outcome

| Finding | Outcome | By which amendments | Reason |
|---|---|---|---|
| A-03 | amended | 2.08 | R2.5 option A: a missing scope is unsupplied admitted changes and leaves the account unsettled where its verdict depends on them; once they are supplied, an unstated omission is a silent exclusion and fails non-vacuity. |
| A-05 | amended | 2.09, 2.25 | R2.6 option A: the account is assessed at its stated scope, and the separate claim that the restriction is appropriate is unsettled until a reason is given and is never certified. |
| A-06 | amended | 2.10, 2.16, 2.17, 2.18 | R2.2 option B defines a query read through the map as a reading with an operation, with the condition on the reading pair by pair; W2.1 reads it through the projected map and confines the in-scope restriction to the induced query; 2.10 removes the sibling restriction from the definition of the translation. |
| A-08 | amended | 2.07, 2.22, 2.26 | R2.1 option A: a verdict is settled where every joint way of supplying the missing inputs gives it, and unsettled otherwise, for accounts and their conditions, roles, standards and Part VI. |
| B-06 | amended | 2.12, 2.13, 2.24 | R2.4 option B: the interpretation must agree with the transport's translation on the carrier's contract, (R) carries the agreement, and the interpretation is a declared input. |
| B-07 | amended | 2.14 | R2.3 option A: a violation is a wrong expectation at a pair of the declared contract, relative to the query of which the system's is the induced one. |
| B-08 | amended | 2.27, 2.28, 2.29, 2.30 | W2.2: Derivation 4 speaks of the declared contract, and Derivation 10 declares the contract of its selected transport. |
| B-12 | amended | 2.11, 2.23 | W2.3: a claim that ranges over transports declares its map class, which may be unrestricted; an undeclared class is a missing input where the verdict depends on it, and it is listed among the declared inputs. |
| B-14 | amended | 2.15 | R2.3 option A: once the pairs of the history are coupled pairs of the declared contract, a violation inside it is a failure of tracking, so the sentence on designed error and malfunction follows. |
| D-01 | does not stand | none | The coarse transport of the witness is not faithful, so it says nothing against the breadth claim (sceptic's verdict); re-encoding the witness is in section 8. |
| D-02 | does not stand | none | The full-relation default and the missing unsettled path are code (section 8); the text residue is A-08, amended by 2.07, 2.22 and 2.26. |
| D-04 | amended | 2.20 | R2.10 option B: structural non-restatement is a criticizable judgment read through the cases Part V decides, and the claim that every condition is relational is narrowed. |
| D-09 | harness follow-up | none | The IR cannot write an absent scope or an exclusion without a reason; the text part is answered by 2.08 and 2.09. |
| D-11 | amended | 2.21 | R2.7 option A: the standard is met class by class, and a failing pair of the uncovered region is reported and never cited as covered. |
| D-15 | harness follow-up | none | Text and kernel name different conjuncts for a relabelling-only contract and reach the same verdict. |
| N2-01 | amended | 2.19 | R2.9 option A: the block witness replaces no component assigning a port the query reads, so deleting the answer's own component is no witness. |
| N2-02 | amended | 2.04, 2.05 | W2.4: a composite read by a role sets exactly the ports its two edits set, to the same target sets, and replaces exactly the components they replace. |
| N2-03 | amended | 2.01, 2.03 | R2.8 option A: assignment is the organization's data, each port has at most one assigning component, and a role reads only edits that set every port assigned by each component they replace. |
| N2-04 | amended | 2.02, 2.06 | W2.5: the input edit replaces only the assigning component, and the observation edit is in C and replaces only the reporting component. |

## 6. Positions, register entries and choices of theory

| Ledger item | Verdict | By |
|---|---|---|
| A3 (unsettled for a missing input, refuted for a silent exclusion) | kept, with correction | R2.5, R2.6 (2.08, 2.09) |
| A4 (an unsupplied relation is unstated, not full) | kept, with the combination rule | R2.1 (2.07, 2.26) |
| A12 (question fidelity on the in-scope solutions) | kept, with correction | R2.2, W2.1 (2.16, 2.17, 2.18) |
| B3 (full coverage off by default; uncovered region reported) | kept | R2.7 (2.21) |
| B6 ((R) with a declared interpretation) | corrected | R2.4 (2.12, 2.13, 2.24) |
| B9 (surprise on the selected transport's declared contract) | kept, with correction | R2.3, W2.2 (2.14, 2.15, 2.27 to 2.30) |
| X8 (a map class may be restricted, declared first) | corrected | W2.3 (2.11, 2.23) |
| A2 (the block witness alone is not enough) | kept | R2.9, R2.10 (2.19, 2.20) |
| A5, A6 (no criterion for restatement) | corrected | R2.10 (2.20) |
| B1, CFS-S05 | corrected | R2.2, W2.1 |
| B1, CFS-S08 | kept | R2.7 |
| B1, CFS-S01 (not carried) | kept | R2.10 option B |

Register entries: none. D-04's gap is audit 10's register entry A-03, and no amendment opens a new one.

Choices of theory. T-10 (fidelity relative to a declared contract) stays, and amendments 2.27 to 2.30 apply it to Derivations 4 and 10. T-11 (scope is a criticizable choice the semantics records and does not certify) stays under the answer recorded for R2.6, which 2.09 carries out. T-16 (a graded claim about information needs a declared measure) stays; under 2.26 a missing measure leaves such a claim unsettled where its verdict depends on it.

## 7. New names and new clauses

| Name or clause | Introduced by | Defined at (draft line) | Used by |
|---|---|---|---|
| a port **assigned** by at most one component; assignment as the organization's data | 2.01 | 111 | draft lines 121, 133, 137, 138, 140, 144 and 148; draft line 354 (block witness) |
| a role reads an edit only when it sets every port assigned by each component it replaces | 2.03 | 133 | the role comparisons of draft lines 135 to 150 |
| composites that set exactly the ports of their two edits and replace exactly the components they replace | 2.04, 2.05 | 140, 144 | the masking comparison and the condition for an absent dependence |
| missing scope (unsupplied admitted changes); silent exclusion failing non-vacuity | 2.08 | 219 | draft line 714; later line 356 |
| the separate claim that a restriction is appropriate, unsettled until a reason is supplied and never certified | 2.09, 2.25 | 219, 712 | draft line 362 |
| declared map class of a claim that ranges over transports | 2.11, 2.23 | 248, 712 | later line 356; Derivation 3; Part XII |
| agreement of the interpretation with the translation, as a conjunct of (R) | 2.12, 2.13, 2.24 | 299, 301, 712 | later lines 303 to 313 (uses of (R)) |
| violation as a wrong expectation relative to the query the system's query is induced from | 2.14 | 320 | draft lines 323, 795 and 837 to 839 |
| the pairs of the history as coupled pairs inside the declared contract | 2.15 | 323 | draft lines 793 and 795 |
| **reading** of a query and the operation on sets of readings; the query induced through the projected map | 2.16, 2.17 | 348 | (A) at later line 350; draft lines 320, 323, 352 and 837 |
| the block witness that replaces no component assigning a port the query reads | 2.19 | 354 | Attack A (later line 727) |
| structural non-restatement as a judgment read through the decided cases; recoding invariance of the judgment | 2.20 | 362 | Derivation 8 (later line 824); Attack A |
| missing input; dependence on it by joint completions; settled and unsettled | 2.26 | 714 | draft lines 219, 248 and 413; later line 356 |

## 8. Harness follow-up

| Source | What the harness would need | Which mode agrees today | Size |
|---|---|---|---|
| A-08, D-02, R2.1 (runs K2.2, K2.4) | An unsettled verdict computed by joint completion of missing inputs, for accounts, conditions, roles, standards and Part VI; a replacing edit without a relation entry treated as a missing input, not as the full relation; a refutation that a later timeout does not hide. | neither | large |
| A-06, D-01, R2.2, W2.1 (run K2.1) | `_check_query_factorization` over the in-scope solutions only, through π projected onto the assembled ports, for queries given as a reading and an operation, with the condition pair by pair where the reading reads the pair; re-encode witness W2-04. | neither | medium |
| D-09, A-03, A-05, R2.5, R2.6 (run K2.8) | `QuestionIR` fields for an absent scope (admitted changes not supplied) and for a stated exclusion with or without a reason; a report that the appropriateness of a restriction is unsettled and never certified. Both modes refute the silent narrowing of K2.8, as draft line 219 asks. | no code | medium |
| D-11, R2.7 (run K2.3) | `evaluate_fs_standard` called by the account check, deciding class by class, reporting each failing uncovered pair and never counting it as a pass, and refusing a zero measure. | both | small |
| D-15 (run K2.7) | Report a relabelling-only contract under non-circular dependence, as later line 356 places it; strengthened mode also fails it there, strict mode only under non-vacuity. | strengthened_v1 | small |
| N2-01, R2.9 (run K2.5) | A block witness that refuses every edit replacing a component that assigns a queried port; strict mode certifies "p because p" through a deletion witness. | strengthened_v1 | small |
| D-04, R2.10 (runs K2.5, K2.6) | A place to record the restatement judgment as an input the harness does not decide; strengthened mode decides it by a rule (NC-F), which the text does not supply, and strict mode accepts the bell beside the tide. | neither | medium |
| N2-03, N2-04, R2.8, W2.5 (run K2.10) | Assignment per port with at most one assigning component; an unknown list in the roles result; role comparisons that skip an edit not setting every port assigned by each component it replaces; input and observation edits confined to the one component. On K2.10 the draft makes the dependence unknown where both modes report w downstream. | neither | medium |
| N2-02, W2.4 (run K2.9) | Composites read as the union of their two edits, setting exactly their ports and replacing exactly their components. | strict_baseline | small |
| B-12, B-06, W2.3, R2.4 | Fields for the declared map class of a claim that ranges over transports and for the interpretation of (R), with a check that the interpretation agrees with the translation on the carrier's contract. | no code | small |

## 9. Sent back to the owner

No new question of the batch was answered here: every amendment carries out the answer recorded for R2.1 to R2.10, each left to the recommendation, or a determined repair W2.1 to W2.5. Three points reach further than those answers say.

1. **Draft line 121 cannot set two ports of one component (an amendment of batch 1).** Under amendment 1.04 an edit sets a port when it replaces the assigning component by the cylinder on that one port, so no edit sets two ports of one component. Under R2.8 option A (amendment 2.03) a role reads an edit only when it sets every port assigned by each component it replaces, so every role that needs an edit replacing a component that assigns two ports is unknown, whatever the contract holds. The analysis assumed the contract could hold edits that set all of them. Evidence: `b2d_roles_amended.py`, claim A2. Options: **A**, extend draft line 121 so that an edit may set several ports of one component, replacing it by the product of the cylinders on those ports (recommended: it is the reading the analysis assumed and it changes no one-port verdict); **B**, leave it, and accept that such roles are unknown. Not drafted, since it would amend batch 1; the draft stands as batch 1 left it.
Draft line 121: "Deleting a component therefore sets no port."
2. **Derivation 6 and the judged clause (R2.10 option B).** Amendment 2.20 makes structural non-restatement a criticizable judgment, so Derivation 6's claim that every predicate is defined from the primitives, declared indices and declared inputs fails for it (section 4). Options: **A**, list the restatement judgment among an account's declared inputs, so that where it is missing the account is unsettled exactly when its verdict depends on it (recommended: it uses the rule of draft line 714 and keeps Derivation 6 whole); **B**, narrow Derivation 6 to every predicate except that judgment; **C**, reverse R2.10. Not drafted, since Derivation 6 belongs to batch 4.
3. **A judged clause in the account.** Under R2.10 option B one conjunct of (E) is not a relational condition. It is bounded by the cases Part V decides and is criticizable, but a defender of a candidate can contest a restatement verdict that no rule settles, so Attack A is harder to bring to a decision on a new case than it would be under a relational criterion (option C of R2.10, NC-F, which over-rejects the case recorded in ledger A5). The owner should see this when confirming R2.10.

## 10. What was not checked

- No proof was checked mechanically. The scripts search small universes; `b2d_block_witness_amended.py` and claims Q1, V1, D4 and C1 to C6 are exhaustive over the universes they state, and `b2d_roles_amended.py` draws random contracts with a fixed seed.
- The kernel, the harness and the test suite were not run. Section 8 rests on the code runs of `02_code_runs.md`.
- Parts IX to XIII were not re-read for every use of violation, surprise, declared inputs or the map class; later line 356 and the uses named in section 4 were.
- What a relabelling is (D-15) and any relational criterion for restatement were not examined.
- Whether every query in Parts VIII to XIII is of the reading-and-operation form was not checked; a query that is not has no induced query under draft line 348, and no account of it is claimed.
- Derivation 10's sense of "the target" and "the coupling" against draft line 323 was not settled; the derivation uses only surprise outside its history, which does not need it.
- The deletion of "on the stated scope" from later line 246 touches Part IV, which batch 3 re-checks as a whole.
