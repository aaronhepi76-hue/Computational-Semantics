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
| 2.03 | replace | 135 (after 2.02) | N2-03 | R2.8 | A role comparison reads an edit that sets a port only when it sets every port assigned by each component it replaces, and a condition whose only edits are left unread is unknown. |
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
| 2.15 | replace | 323 | B-14 | R2.11 | The pairs of the history lie in the declared contract and are coupled pairs; where the simulation organization has no component outside its active set and its background, a violation inside the history is a failure of tracking; it is never surprise. |
| 2.16 | replace | 348 | A-06 | wording | The in-scope restriction is said to govern the induced query, not (F1), and the query is induced through the map projected onto the ports of the assembled organization. |
| 2.17 | replace | 348 (after 2.16) | A-06 | R2.2 | Defines a query read through the map as a reading of each solution combined by an operation carried over unchanged, with the per-valuation condition applied to the reading, pair by pair. |
| 2.18 | replace | 352 | A-06 | wording | The held-fixed query is read on the assembled candidate through the projected map. |
| 2.19 | replace | 354 | N2-01 | R2.9 | The block witness replaces no component assigning a port the query reads. |
| 2.20 | replace | 362 | D-04 | R2.10 | Structural non-restatement is a criticizable judgment read through the cases Part V decides, the claim that every condition is relational is narrowed, and a judgment that tells recoded candidates apart is not this judgment. |
| 2.21 | replace | 396 | D-11 | R2.7 | A standard is decided by (FS) class by class, and a failing pair of the uncovered region is reported and never counted as a pass. |
| 2.22 | replace | 413 | A-08 | R2.1 | Supports, critical blocks and boundaries are found under each joint way of supplying the missing inputs, and the theorems apply under each such way in which their assumptions hold. |
| 2.23 | replace | 712 | B-12 | wording | Lists the map class of any claim that ranges over transports among the declared inputs. |
| 2.24 | replace | 712 (after 2.23) | B-06 | R2.4 | Lists the interpretation of a representation claim among the declared inputs. |
| 2.25 | replace | 712 (after 2.24) | A-05 | R2.6 | Lists what makes a restriction appropriate as an input of that separate claim, read by no condition of an account. |
| 2.26 | replace | 714 | A-08 | R2.1 | Defines a missing input, with the scope of a contract missing only as Part III says, and dependence on it by two joint completions that give different verdicts, and makes a verdict settled where every completion agrees. |
| 2.27 | replace | 792 | B-08 | wording | Derivation 4's claim speaks of the transport's declared contract. |
| 2.28 | replace | 794 | B-08 | wording | Derivation 4's proof reads surprise on the declared contract, of which the history is a part. |
| 2.29 | replace | 796 | B-08 | wording | Derivation 4's consequence speaks of a change of the declared contract outside the history. |
| 2.30 | replace | 836 | B-08, B-12 | wording | Derivation 10 declares the contract of its selected transport, which contains the occlusions, reads its query through that transport, and declares the unrestricted map class for its claims that range over transports. |
| 2.31 | replace | 330 | D-04 | R2.10 | The sentence introducing the five conditions excepts structural non-restatement from the claim that each is a condition on supplied relations. |
| 2.32 | replace | 718 | B-12 | wording | The dependence order lists the declared map class among what (R) depends on. |
| 2.33 | replace | 840 | N2-01, B-12 | wording | Derivation 10 gives S_1 a readout component of assembly background that assigns the occupancy, and says that S_1's query is that occupancy, read through t_1. |
| 2.34 | replace | 714 (after 2.26) | A-08 | wording | Says that, for a role, unknown is one of the verdicts the completion rule compares. |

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
- reason: Role comparisons read only edits that set every port assigned by each component they replace, so that setting one port of a component that assigns two does not free the other and report a false dependence; a condition whose only edits are left unread is unknown, not failed.

OLD
~~~text
No role assignment is supplied. A port \(v\) is an **input** under \(A\) when \(A\) contains an edit that sets \(v\) alone, replacing only the component that assigns it.
~~~

NEW
~~~text
No role assignment is supplied. A port \(v\) is an **input** under \(A\) when \(A\) contains an edit that sets \(v\) alone, replacing only the component that assigns it. An edit that sets a port is read by a role comparison below only when it sets every port assigned by each component it replaces; where the only edits of \(C\) that a condition below would read are left unread by this rule, the condition is unknown.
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
- decision: R2.11
- derivations: Derivation 4
- reason: States that the pairs of the history lie in the declared contract and are coupled pairs (R2.3), and claims that a violation there is designed error or malfunction only where S has no component outside its active set and its background, the case in which the expectation read on S is right wherever the transport is faithful (R2.11, option A); that it is not surprise stays unconditional.

OLD
~~~text
A violation inside \(H\) is designed error or malfunction, not surprise. A system with no transport cannot be surprised. A system whose history exhausts its contract cannot be surprised. Surprise requires an incomplete selection history: the declared contract contains changes the system's correspondence was never shaped against (Derivation 4). Whether the correspondence could have been otherwise at such a change is a fact about its population (Derivation 3).
~~~

NEW
~~~text
The pairs of \(H\) lie in \(C_t\), each the image under the coupling of a pair of the target (Part IV), and they are the normal conditions of \(t\). When \(S\) has no component outside its active set and its background (Part V), a transport faithful at a pair, with its query induced through it, has the right expectation there, so a violation inside \(H\) is a failure of tracking within the normal conditions: designed error or malfunction. A violation inside \(H\) is not surprise. A system with no transport cannot be surprised. A system whose history exhausts its contract cannot be surprised. Surprise requires an incomplete selection history: the declared contract contains changes the system's correspondence was never shaped against (Derivation 4). Whether the correspondence could have been otherwise at such a change is a fact about its population (Derivation 3).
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
- reason: Structural non-restatement is a criticizable judgment read through the cases Part V decides, not a condition on relations, and the claim that every conjunct is relational is narrowed to the others; a judgment that tells recoded candidates apart inspects a label and is not this judgment.

OLD
~~~text
Every conjunct is a condition on how supplied relations behave under the changes in \(C\). None inspects a label.
~~~

NEW
~~~text
Every conjunct is a condition on how supplied relations behave under the changes in \(C\), except structural non-restatement within non-circular dependence. Whether a component merely restates the target's answer is a criticizable judgment, read through the cases this Part decides ("\(p\) because \(p\)" and the bell beside the tide), and the semantics supplies no rule that certifies it, as it supplies none for the appropriateness of a scope (Part III). None inspects a label: candidates that differ only by a structure-preserving recoding receive the same verdict on each condition (Derivation 8), and a judgment that tells such candidates apart inspects a label and is not this judgment.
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
- reason: States the completion rule for every verdict: a verdict depends on its missing inputs when two joint ways of supplying them give different verdicts; it is settled where every such way agrees, and unsettled otherwise; the scope of a contract is missing only as Part III says, so that the case of a silent exclusion has the one verdict R2.5 gives.

OLD
~~~text
Graded and scoped claims add their own: the standard of a graded claim (Part V), including its uncovered contrast region; the restriction of an omission claim to expected actions (Part VII); a measure over admitted states for a graded claim about information (Part VII). A verdict that depends on one of these is a verdict given the input; where the input is missing, the verdict is unsettled and the semantics says so rather than choosing the input from the verdict wanted.
~~~

NEW
~~~text
Graded and scoped claims add their own: the standard of a graded claim (Part V), including its uncovered contrast region; the restriction of an omission claim to expected actions (Part VII); a measure over admitted states for a graded claim about information (Part VII). A verdict that depends on one of these is a verdict given the input. An input is missing when it is one of these or of the inputs above and has not been stated (the scope of a contract is missing only when the target's admitted changes have not been supplied, Part III), an index the claim needs that has not been declared, a component relation that has not been supplied (Part II), or the target's admitted changes where they have not been supplied (Part III). A verdict, whether of an account or of one of its conditions, of a role (Part II), of a standard (Part V), or of a support, critical block or boundary (Part VI), depends on its missing inputs when two joint ways of supplying them, each consistent with what has been supplied, give different verdicts. Where every such way gives the same verdict, that verdict is settled; otherwise the verdict is unsettled, and the semantics says so rather than choosing the input from the verdict wanted.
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
- findings: B-08, B-12
- decision: wording
- derivations: Derivation 10
- reason: Derivation 10 declares the contract of the transport selected on H_0, containing the occlusions, and its query, so that the re-emergence is a violation at a pair of that contract outside the history, and declares the unrestricted map class for its claims that range over transports, so that its closing claim does not rest on a missing input.

OLD
~~~text
A simulation layer \(S_0\) with a transport \(t_0\) selected on a history \(H_0\) containing displacements and velocity changes but no occlusions, under a retention condition that requires fidelity on the history. \(S_0\) predicts occupancy from recent occupancy. It is faithful on \(H_0\).
~~~

NEW
~~~text
A simulation layer \(S_0\) with a transport \(t_0\) from \(P\), whose declared contract \(C_{t_0}\) is made of the displacements, velocity changes and occlusions of \(P\) and their compositions, under the exclusions stated for \(P\), selected on a history \(H_0\subseteq C_{t_0}\) containing displacements and velocity changes but no occlusions, under a retention condition that requires fidelity on the history. \(S_0\) predicts occupancy from recent occupancy; its query is the occupancy of the cells at each step, read through \(t_0\). It is faithful on \(H_0\). The claims of this episode that range over transports declare the unrestricted class of maps (Part IV).
~~~

### Amendment 2.31

- kind: replace
- later lines: 330 (Draft line 330)
- findings: D-04
- decision: R2.10
- derivations: Attack A, Derivation 8
- reason: The sentence that introduces the five conditions says each is a condition on supplied relations; it is narrowed as the sentence after the conditions is, so that the two agree that structural non-restatement is a judgment.

OLD
~~~text
An explanatory candidate for question \(p\) is an organization \(E\), a transport \(t=(\pi,\tau,\sigma,\lambda,(\phi_k)_k)\) from \(D\) to \(E\), and an identified set \(\Gamma\) of active commitments in \(E\). Subnetwork evaluation \(E|U\) includes subnetwork background; assembled evaluation \(E|\langle\Gamma\rangle\) includes subnetwork and assembly background (Part II). Write \(\mathcal E=(E,p,t,\Gamma)\). It satisfies \(\operatorname{Account}(\mathcal E)\), also written \(\operatorname{Account}(E,p,t,\Gamma)\), exactly when the following five conditions hold, each a condition on supplied relations under the changes in \(C\). The conditions evaluate \(E\) only through \(E|U\) and \(E|\langle\Gamma\rangle\), so an error in a part that does no work, outside \(\Gamma\) and both background sets, does not count against the account (Part I).
~~~

NEW
~~~text
An explanatory candidate for question \(p\) is an organization \(E\), a transport \(t=(\pi,\tau,\sigma,\lambda,(\phi_k)_k)\) from \(D\) to \(E\), and an identified set \(\Gamma\) of active commitments in \(E\). Subnetwork evaluation \(E|U\) includes subnetwork background; assembled evaluation \(E|\langle\Gamma\rangle\) includes subnetwork and assembly background (Part II). Write \(\mathcal E=(E,p,t,\Gamma)\). It satisfies \(\operatorname{Account}(\mathcal E)\), also written \(\operatorname{Account}(E,p,t,\Gamma)\), exactly when the following five conditions hold, each, except structural non-restatement within non-circular dependence, a condition on supplied relations under the changes in \(C\). The conditions evaluate \(E\) only through \(E|U\) and \(E|\langle\Gamma\rangle\), so an error in a part that does no work, outside \(\Gamma\) and both background sets, does not count against the account (Part I).
~~~

### Amendment 2.32

- kind: replace
- later lines: 718 (Draft line 718)
- findings: B-12
- decision: wording
- reason: The dependence order lists the declared map class among what (R) depends on, since a representation claim declares the class of maps it ranges over (Draft line 248).

OLD
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, provenance and directedness; accuracy, designed error, malfunction and limit depend on (R) and normal conditions. (K1) depends on (E). Deploy depends on (R) and (CT1). Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build. (P) depends on histories and active routes. (EK) depends on (G), (P), (E) and Deploy. (RC), (U1)–(U3) depend on all of the above, usability included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

NEW
~~~text
**Dependence order.** (O) and (Q) depend on nothing. Background restriction depends on the declared background partition. Roles depend on (O), the admitted edits and the contract whose pairs their comparisons read. (K) depends on (O), a contract, and full footprint/value correspondences. (F1) and (F2) depend on (O), the background discipline, the contract and the transport; (A) depends on those, (Q), and the in-scope query induction. (E) depends on those. Composition of transports (Derivation 11) depends on (F1), (F2), exposure, background compatibility, and translated-contract inclusion. (FS) and (FC) depend on those and a declared standard. (S), (B), (D) depend on (E). Provenance depends on physical history; directedness on provenance, couplings and fidelity at pairs. (R) depends on (F1)–(F2), the carrier/content contract interpretation, the declared map class, provenance and directedness; accuracy, designed error, malfunction and limit depend on (R) and normal conditions. (K1) depends on (E). Deploy depends on (R) and (CT1). Usability depends on (CT1) and the resource contract. Build depends on histories and (E); substantive question construction additionally depends on a local difference witness. \(\equiv_\ell\) depends on (O) and recoding (Derivation 8). (New) depends on Deploy and \(\equiv_\ell\); (G) on Attempt, (New) and Build. (P) depends on histories and active routes. (EK) depends on (G), (P), (E) and Deploy. (RC), (U1)–(U3) depend on all of the above, usability included. Nothing depends on a predicate meaning "really explains," "is a cause," or "is knowledge." The order is well founded: a representation justified only by its own construction, or an ownership and a capability justified only by each other, has not supplied its place in it, and a separate proof that would supply it counts only when the account uses it.
~~~

### Amendment 2.33

- kind: replace
- later lines: 840 (Draft line 841)
- findings: N2-01, B-12
- decision: wording
- derivations: Derivation 10
- reason: Derivation 10 says what the query of S_1 reads and which component assigns it, a readout component of assembly background, so that the block witness of non-circular dependence, which may not replace a component assigning a read port, is the changed rule of a persistence component and the closing claim can be derived.

OLD
~~~text
Two responses. **Selection:** \(H_0\) is extended to include occlusions; \(\mu\) re-tunes \(t_0\) within its population. Two changes in the extended history show what re-tuning faces. Under the occlusion alone, the occupancy runs \(\{1,5\},\{5\},\{3,5\}\). Under the occlusion composed with setting the first thing's velocity to zero while it is hidden, it runs \(\{1,5\},\{5\},\{5\}\). The two agree up to the last step and differ at it, so no rule that predicts occupancy from earlier occupancy fits both. If the population's transports can only predict from occupancy, no member survives the extended history: the fidelity failure is structural, not parametric, and this is Derivation 3's qualification seen from the other side, a population that admits no survivor at the new change. A population whose variation could add a component carrying a thing through occlusion could be repaired by selection; what the construction response below adds is not structure as such but a represented target open to criticism. **Construction:** a new organization \(S_1\) is built with a persistence component per thing that carries its position and velocity through occlusion, separate components for their contingent initial states, which \(S_1\) declares as assembly background, as inputs are (Part II), so that declared background makes no difference to the persistence components (Part V), and a transport \(t_1\) from \(P\) whose \(\lambda\) sends each persistence component to that thing's continuity subnetwork and whose \(\tau\) translates a displacement or velocity edit at any step after the first into a change of that component's rule from that step on, since setting the edited port would replace the whole component. The two persistence components share the same form of law; the asymmetric initial-state assignments do not break their kind correspondence because they are not fused into those laws. Under (F1) and (F2), \(t_1\) is faithful on the extended contract, whose stated exclusions also list the edits that stay on the line but whose counterparts, with the two things exchanged, would leave it. By Derivation 1, the persistence components have the signature of things on that contract: they respond to displacement and velocity edits as things do, and are invariant under occlusion as things are. No one declared them to be "objects." They are objects because they respond as objects do to what the contract admits.
~~~

NEW
~~~text
Two responses. **Selection:** \(H_0\) is extended to include occlusions; \(\mu\) re-tunes \(t_0\) within its population. Two changes in the extended history show what re-tuning faces. Under the occlusion alone, the occupancy runs \(\{1,5\},\{5\},\{3,5\}\). Under the occlusion composed with setting the first thing's velocity to zero while it is hidden, it runs \(\{1,5\},\{5\},\{5\}\). The two agree up to the last step and differ at it, so no rule that predicts occupancy from earlier occupancy fits both. If the population's transports can only predict from occupancy, no member survives the extended history: the fidelity failure is structural, not parametric, and this is Derivation 3's qualification seen from the other side, a population that admits no survivor at the new change. A population whose variation could add a component carrying a thing through occlusion could be repaired by selection; what the construction response below adds is not structure as such but a represented target open to criticism. **Construction:** a new organization \(S_1\) is built with a persistence component per thing that carries its position and velocity through occlusion, separate components for their contingent initial states and a readout component that assigns the occupancy of the cells from the things' positions, which \(S_1\) declares as assembly background, as inputs and readouts are (Part II), so that declared background makes no difference to the persistence components (Part V), and a transport \(t_1\) from \(P\) whose \(\lambda\) sends each persistence component to that thing's continuity subnetwork and whose \(\tau\) translates a displacement or velocity edit at any step after the first into a change of that component's rule from that step on, since setting the edited port would replace the whole component. The query of \(S_1\) is the occupancy of the cells at each step, read through \(t_1\). The two persistence components share the same form of law; the asymmetric initial-state assignments do not break their kind correspondence because they are not fused into those laws. Under (F1) and (F2), \(t_1\) is faithful on the extended contract, whose stated exclusions also list the edits that stay on the line but whose counterparts, with the two things exchanged, would leave it. By Derivation 1, the persistence components have the signature of things on that contract: they respond to displacement and velocity edits as things do, and are invariant under occlusion as things are. No one declared them to be "objects." They are objects because they respond as objects do to what the contract admits.
~~~

### Amendment 2.34

- kind: replace
- later lines: amendment 2.26
- findings: A-08
- decision: wording
- reason: Says what the completion rule already gives for roles: unknown is one of a role's verdicts, so a role unknown under one way of supplying a missing input and settled under another is unsettled.

OLD
~~~text
Graded and scoped claims add their own: the standard of a graded claim (Part V), including its uncovered contrast region; the restriction of an omission claim to expected actions (Part VII); a measure over admitted states for a graded claim about information (Part VII). A verdict that depends on one of these is a verdict given the input. An input is missing when it is one of these or of the inputs above and has not been stated (the scope of a contract is missing only when the target's admitted changes have not been supplied, Part III), an index the claim needs that has not been declared, a component relation that has not been supplied (Part II), or the target's admitted changes where they have not been supplied (Part III). A verdict, whether of an account or of one of its conditions, of a role (Part II), of a standard (Part V), or of a support, critical block or boundary (Part VI), depends on its missing inputs when two joint ways of supplying them, each consistent with what has been supplied, give different verdicts. Where every such way gives the same verdict, that verdict is settled; otherwise the verdict is unsettled, and the semantics says so rather than choosing the input from the verdict wanted.
~~~

NEW
~~~text
Graded and scoped claims add their own: the standard of a graded claim (Part V), including its uncovered contrast region; the restriction of an omission claim to expected actions (Part VII); a measure over admitted states for a graded claim about information (Part VII). A verdict that depends on one of these is a verdict given the input. An input is missing when it is one of these or of the inputs above and has not been stated (the scope of a contract is missing only when the target's admitted changes have not been supplied, Part III), an index the claim needs that has not been declared, a component relation that has not been supplied (Part II), or the target's admitted changes where they have not been supplied (Part III). A verdict, whether of an account or of one of its conditions, of a role (Part II), of a standard (Part V), or of a support, critical block or boundary (Part VI), depends on its missing inputs when two joint ways of supplying them, each consistent with what has been supplied, give different verdicts; for a role, unknown is one of the verdicts compared. Where every such way gives the same verdict, that verdict is settled; otherwise the verdict is unsettled, and the semantics says so rather than choosing the input from the verdict wanted.
~~~


## 4. Derivations and attacks after the amendments

Every status below is read off the candidate draft as the repair round leaves it. The scripts are in `semantics/spec/05_revision/batch_2/scripts/`. Each prints one line per claim and exits 0 only if every claim holds; each finishes in under two minutes. The scripts search small universes or check hand-sized cases, so they are evidence and not proofs, except where a claim says it is exhaustive over a stated universe.

What each script cited for a status encodes:

- `b2r_roles_repaired.py` (10 claims, about seventy seconds; with the switch `--full` about two and a quarter minutes, run once in the repair round with every claim holding). It encodes draft lines 111, 121, 133 (amendments 2.02 and 2.03 as corrected), 137, 138, 140 and 144 (with amendments 2.04 and 2.05), 146 and 150, and reads which ports an edit sets from what it does to the components. It compares three readings: the words without the rule of R2.8, the rule as amendment 2.03 was drafted (an unread edit not counted), and the rule with the clause the repair round added. Its reference is the verdict, on the same contract, of an organization with the same ports and relations in which each port has its own component, that is, of interventions on one port that keep the other ports' relations. Universe: ports u, m, w in {0, 1}; 1,344 organizations in four groupings into components; 6 contracts per organization drawn with a fixed seed; every ordered pair of ports judged on dependence, the second condition and downstream, and output judged as their conjunction.
- `b2r_block_witness_wordings.py` (8 claims, under a second). It encodes draft line 121, draft line 127 (active components, assembly background, and the assembled candidate as Gamma with both background sets), and the block witness of draft line 354 under three wordings: option A of R2.9 as drafted; the narrower exception that the witnessing edit neither sets a port the query reads nor deletes the component that assigns it; and the words of later line 354 read with draft line 121. It checks the six cases of section 9, an answer that moves only when it is overwritten, and a one-step model of Derivation 10 with the readout amendment 2.33 states. Components need not all be active: inputs and readouts may be assembly background, which is what the sceptic found the drafter's script left out.
- `b2r_expectation_repaired.py` (4 claims, about a second). It reads the expectation on the simulation organization as a whole, as later line 319 does, with (F2) on the assembled organization (draft line 340), the induced reading of draft line 348, the violation of draft line 320 and the limited sentence of draft line 323. It is exhaustive over a universe of 13,824 cases stated at its top, and it checks the sceptic's case E2.
- `b2r_completion_repaired.py` (6 claims, under a second). It encodes draft line 219 and draft line 714 together, with the scope of a contract missing only when the target's admitted changes have not been supplied, draft line 248 for the map class, and later line 356 for non-vacuity; it enumerates the completions of hand-sized cases.

The drafter's scripts (`b2d_*.py`) still pass, but they encode the words before the repair round, with the departures the sceptic named: `b2d_block_witness_amended.py` makes every component active; `b2d_roles_amended.py` judges only the dependence, not the second condition or output, and applies the rule of 2.03 to the input role as drafted; `b2d_query_violation_amended.py` reads the expectation on the assembled organization (its claim V1) and stipulates the expectation of Derivation 10 (its claim D10); `b2d_completion_amended.py` reads a missing scope by draft line 219 alone (its claim C3). Below they are cited only for claims those departures do not touch: K1, K2, O1 and O2 of the roles script (composites and the observation edit), D4, Q1 to Q4 and D10 of the query script (D10 with the step the sceptic added, section 2.30 of `04_verdicts.md`), and C2, C5 and C6 of the completion script. The analysis's scripts (`b2_*.py`) encode the words before this batch.

| Derivation or attack | Status | Reason in one sentence | Script |
|---|---|---|---|
| Derivation 4 | holds as stated | With the history inside the declared contract, a pair of the contract outside the history exists exactly when the history is strictly smaller than the contract, and the contract is a declared part of the admitted changes. | `b2d_query_violation_amended.py` (D4) |
| Part IV: a violation inside the history (draft line 323) | holds as the amended text limits it | Where the simulation organization has no component outside its active set and its background, a faithful transport with an induced query has the right expectation, so a violation inside the history is a failure of tracking; that it is not surprise holds for every simulation organization. | `b2r_expectation_repaired.py` (X1 to X4) |
| Derivation 10 (declared contract, roles, surprise) | holds as stated | The occlusion of cell 2 is a pair of the declared contract of the selected transport outside its history, at which the expectation {5} differs from the target's {3,5}; no claim of the derivation reads a role. | `b2d_query_violation_amended.py` (D10), with the sceptic's step |
| Derivation 10 (closing claim that (G), (P) and (EK) hold) | holds with the data the amended text states | The query of S_1 reads the occupancy, which a readout component of assembly background assigns, so the changed rule of a persistence component is a block witness under amendment 2.19; and the episode declares the unrestricted map class, so the representation that Deploy needs does not rest on a missing input. | `b2r_block_witness_wordings.py` (B8); `b2r_completion_repaired.py` (M4) |
| Attack A | holds as stated | "p because p", an answer that moves only when it is overwritten and an answer that moves only when its own component is deleted have no block witness under amendment 2.19, and the bell beside the tide is one of the cases the restatement judgment is read through. | `b2r_block_witness_wordings.py` (B1, B3, B6, B7) |
| Part VII examples read through the map | holds as stated | Each query the examples read through a map is a reading of each solution with an operation on the set of readings, so (A) is defined for it. | `b2d_query_violation_amended.py` (Q1, Q2) |
| Part VII examples presented as accounts, under amendment 2.19 | holds on readings the text's words support but do not state | The skew-symmetric matrices keep their witnesses if the query reads invertibility, which the relation the contract holds fixed assigns; the two balances keep a witness only if a tare mass is active and the contract sets it (section 9, under R2.9). | none |
| Derivation 2 (agreement part) | holds as stated | It assumes (A), which is defined only for a query of the reading-and-operation form, and its proof uses (A) and (F2) pair by pair as before. | `b2d_query_violation_amended.py` (Q1) |
| Derivation 3 | holds as stated | It ranges over a declared population whose members are given, so its verdict does not depend on a map class, although it declares none. | none |
| Derivation 6 | could not be made to hold | The judgment of structural non-restatement is neither a predicate defined from the primitives nor a declared input; the choice is carried to batch 4 (section 9, point 4). | none |
| Derivation 8 | holds with a hypothesis the amended text states | Its proof covers conjunctions of equalities and existence claims; the judgment is covered by the requirement of draft line 362 that a judgment telling recoded candidates apart is not this judgment. | none |
| Derivation 11 | holds as stated | It uses the induced query only through (F2), whose projection the amended (A) now shares, and the removal of the scope from the definition of the translation leaves its (F1) displays as they were. | none |
| Part VI: finite monotone theorem and block theorem | holds with a hypothesis the amended text states | Under each joint completion of the missing inputs in which (E) is upward closed and finite the proofs go through unchanged, and draft line 413 applies them only there. | `b2d_completion_amended.py` (C2, C6) |
| (FS) and (FC) | holds as stated | Whether the standard is met is decided class by class, and the uncovered region is reported, never counted; (FC) is unchanged. | `b2d_completion_amended.py` (C5) |
| Roles of Part II | holds as stated | Every settled verdict on dependence, the second condition, downstream and output under the corrected words agrees with interventions on one port alone; a condition whose only edits the rule leaves unread is unknown, and ports of one-port components are judged as before. | `b2r_roles_repaired.py`; `b2d_roles_amended.py` (K1, K2, O1, O2) |
| Non-vacuity, the missing scope and the stated exclusion (Part III and later line 356) | holds as stated | The case of finding A-03 has one verdict, failure of non-vacuity; a missing scope (admitted changes not supplied) leaves an otherwise passing account unsettled; a stated exclusion leaves it assessed at its stated scope. | `b2r_completion_repaired.py` (M1 to M3b) |
| Representation and other claims over transports that declare no map class (Parts IX to XIII, Derivation 5) | unsettled where the verdict depends on the class | Under draft lines 248 and 714 such a claim is unsettled wherever a class excluding its transport's maps is a consistent completion; the places are listed in section 9, point 3. | `b2r_completion_repaired.py` (M4) |
| Derivation 1 | holds as stated | It reads the port-setting clause of correspondences, which assignment leaves where draft line 121 puts it. | none |

### Derivation 4: surprise requires an incomplete history

Claim and scope. The claim speaks of the declared contract of the selected transport, and the history lies inside it.
Draft line 793: "and so than the changes the world admits."
Draft line 323: "A violation inside \(H\) is not surprise."

Proof sketch. Surprise is a violation at a pair of the declared contract outside the history (later text lines 317 to 322, with draft line 320). With no transport there is no expectation and no violation. If the history contains the contract, no pair of the contract lies outside it. Draft line 323 puts the pairs of the history in the contract, so a pair of the contract outside the history makes the history strictly smaller than the contract, and the contract is a declared part of the admitted changes, so the history is strictly smaller than them too. The proof reads only the definition of surprise.

A violation inside the history. The expectation is read on the simulation organization S as a whole (later line 319), while (F2) and the induced query are read on its assembled active organization. Where S has no component outside its active set and its background, the two are one organization, and at a pair where (F2) holds the system's solutions are the projected images of the target's, so the operation applied to the induced readings gives the target's answer: the expectation is right, and a violation inside the history is a failure of fidelity at a coupled pair, a failure of tracking. Where S has such a component, the expectation can be wrong at a pair where the transport is faithful (the sceptic's case E2), and the text claims nothing new about that case. In every case a violation inside the history is not surprise.
Draft line 323: "When \(S\) has no component outside its active set and its background (Part V), a transport faithful at a pair,"

Finite cases. `b2d_query_violation_amended.py`, claim D4: over every declared contract of up to four pairs and every history inside it, a pair of the contract outside the history exists exactly when the history is strictly smaller. `b2r_expectation_repaired.py`: X1, over the 640 faithful cases of its universe in which S has no component outside its active set and its background, the expectation read on S as a whole equals the target's answer; X2, in 1,108 of 3,200 faithful cases with such a component it does not; X3, the sceptic's case E2; X4, a violation at a pair of the history is never surprise.

### Derivation 10: a two-layer episode

Claim and scope. The selected transport has a declared contract, made of the displacements, velocity changes and occlusions and their compositions, and the history is inside it and has no occlusion. The system's query is read through the transport. The episode declares the class of maps its claims range over, and says what the query of S_1 reads.
Draft line 837: "The claims of this episode that range over transports declare the unrestricted class of maps (Part IV)."
Draft line 841: "The query of \(S_1\) is the occupancy of the cells at each step, read through \(t_1\)."
Later text line 842: "since the account is adequate on its contract and deployable, (EK) holds."

Proof sketch, surprise. The occlusion of cell 2 is a pair of the declared contract outside the history. The target's occupancy at the last step is {3,5}; the system, which carries nothing forward from a hidden cell, expects {5}. Under draft line 320 that is a wrong expectation at a pair of the contract, a violation, and outside the history, a surprise.

Proof sketch, closing claim. (EK) needs (E) for S_1 and Deploy, which needs a representation by (R). Non-circular dependence: the active commitments of S_1 are its persistence components, which assign the positions; the query reads the occupancy, which the readout component assigns, and the readout is assembly background (draft line 127 lists readout components there). The translation of a velocity edit after the first step is a change of a persistence component's rule; it replaces a block of the active set, replaces no component assigning a port the query reads, and changes the occupancy, so it is a block witness under amendment 2.19. Were the query to read the positions, no block of the active set would be a witness (the sceptic's W5); amendment 2.33 states the reading the derivation's own words support: the sensory field is the occupancy (draft line 835), and the query of S_0 is the occupancy (draft line 837). Representation: the unrestricted class is declared, so the verdict of (R) does not depend on a missing class (claim M4); the unrestricted class leaves every equation of the derivation as it was. Roles: no claim of the derivation reads a role. Its initial states are declared assembly background "as inputs are", which places them and does not assert the input role, and Derivation 1 reads port-setting edits, not roles. Under the answer recorded for R2.8, the components this reaches are P's initial-state components, if one of them assigns a thing's position and velocity together (draft line 835 does not say), S_1's persistence components, which carry position and velocity, S_1's initial-state components, and the readout, if the occupancy of each cell is a port of its own: no role of a port these assign can be established (section 9, point 1).

Finite cases. `b2d_query_violation_amended.py`, claim D10: the three occupancy runs come out as the derivation states them, the occlusion is in the declared contract and not in the history, the expectation {5} differs from {3,5} at the last step, and no rule from earlier occupancy is right under both the occlusion and the occlusion with velocity zero. `b2r_block_witness_wordings.py`, claim B8, on a one-step model of a thing, its persistence component and a readout. `b2r_completion_repaired.py`, claim M4.

### Attack A: sufficiency

Claim and scope. Attack A names the classic failures. Batch 2 changes two of the clauses they rest on.
Later text line 727: "and an answer that moves only when it is overwritten, fail non-circular dependence."
Draft line 354: "and that replaces no component assigning a port the query reads"
Draft line 362: "is a criticizable judgment, read through the cases this Part decides"

Proof sketch. An answer that moves only when it is overwritten or deleted moves only under edits that replace the component assigning the queried port, and the block witness of draft line 354 excludes every such edit, so it has no witness and fails non-circular dependence. Conclusion-as-premise ("p because p") has no witness for the same reason. It does not follow that every genuine account keeps a witness: a genuine account whose only active commitment is the law that assigns the answer, with its input declared as assembly background, has no block witness under amendment 2.19 and fails non-circular dependence, while the same account with its input declared active passes (cases 4 and 5 of the table in section 9, under R2.9). That bears on the necessity of the conditions, which Attack B addresses, not on Attack A. The attack still asks for a candidate that meets every condition and explains nothing, and the only clause that is not relational is a judgment bounded by the cases it is read through; section 9, point 4, records what that costs.

Finite cases. `b2r_block_witness_wordings.py`: B1, B3, B6 and B7 give the verdicts above under option A; B4 and B5 give the one-law cases.

### The Part VII examples read through the map

Claim and scope. Draft line 348 requires a query read through a map to be a reading of each solution combined by an operation, and says that a query not of that form has no induced query.
Draft line 348: "a set-level answer, such as the absence of a kind of solution or the values of a feature on a fibre, is of this form."

Proof sketch. The skew-symmetric matrices: the reading is whether the matrix is invertible and the operation is "none is". Identification: the reading is the feature, and the operation collects the values on the fibre. Obstruction and rule status read a property of each solution and collect it, which is the same form. Where (F2) holds at a pair and the induced reading is well defined, the expectation computed on the candidate equals the target's answer when the candidate has no component outside its active set and its background. The example of later line 382 shows why the in-scope restriction governs the induced query only: (F1) translates values outside the solutions there.
Draft line 348: "(F1) translates every value of the anchor relations it compares, in scope or not."

Under amendment 2.19, the two Part VII examples presented as accounts keep a block witness only on data the text does not state. The skew-symmetric matrices: the contract holds field arithmetic and the determinant–invertibility relation fixed, so if the query reads invertibility, which that relation assigns, the removals of skewness and of oddness replace no component assigning a read port, and the stated witnesses stand.
Later text line 467: "Non-circular dependence is witnessed by \(I_3\) under removal of skewness"
The two balances: the text states no contract and no active set for this account, so its verdict already rests on missing inputs; under amendment 2.19 a witness that rewrites the measurement replaces the component assigning the readings the query reads, and a witness remains only if a tare mass is active and the contract sets it (section 9, under R2.9).
Later text line 451: "This is an account of a limitation."

Finite cases. `b2d_query_violation_amended.py`: Q1, exhaustive over 245,152 pair checks, (F2) with a well-defined induced reading gives (A); Q2, a reading that reads the pair can be well defined pair by pair where the condition taken across all pairs would reject it; Q3, a read port translated outside the assembled organization is read through the projected map and fails there; Q4, in the example of later line 382, (F1) fails, (F2) holds and the induced answer is right.

### Derivation 2: indistinguishable candidates

Its agreement part assumes (A) for both candidates. Under draft line 348 (A) is defined only for a query of the reading-and-operation form, so the assumption includes that, and the proof is unchanged.
Later text line 774: "The answer profiles coincide by (A), and the matches hold by (F2)."

### Derivation 3: selected transports are underdetermined

Draft line 248 names an underdetermination claim among the claims that declare the class of maps they range over. Derivation 3 declares none; it ranges over a declared population whose members are given, and the population is among the declared inputs, so no completion of the class changes its verdict and the claim holds as stated.
Draft line 712: "the candidate population and its fixing before an underdetermination claim"

### Derivation 6: there are two primitives

The claim is that every predicate is defined from the primitives, declared indices and declared inputs. Under R2.10 option B the judgment of structural non-restatement is neither defined from the primitives nor listed as a declared input, so the claim fails for the conjunct of non-circular dependence that uses it. Batch 2 does not amend Derivation 6, which belongs to batch 4 (section 9, point 4).
Later text line 808: "Every predicate in Parts II–XIII is defined from"
Draft line 362: "the semantics supplies no rule that certifies it"

The completion rule of draft line 714 is defined from declared inputs and their joint completions, so it does not touch the claim.

### Derivation 8: equivariance under recoding

Its proof covers conjunctions of equalities and existence claims, which the judgment is not. Draft line 362 requires of the judgment that it not tell recoded candidates apart, which carries the claim over the judged clause; with that requirement the derivation holds.
Later text line 824: "Each is a conjunction of equalities and existence claims"
Draft line 362: "a judgment that tells such candidates apart inspects a label and is not this judgment."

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
Draft line 133: "where the only edits of \(C\) that a condition below would read are left unread by this rule, the condition is unknown."

Every role condition the rule reaches, as corrected:

- The first condition of downstream (the dependence). An edit that sets u alone replaces u's assigning component; if that component assigns another port, every such edit is unread, and the dependence cannot be shown by it; it is never absent through an unread edit, since absence needs the comparisons to be read. It is unknown, not settled.
- The masking comparison. It can only show a dependence; an unread masker or composite shows nothing, so it settles nothing.
- The condition for an absent dependence (draft line 144). It requires the holding edits and composites to be read; where one is unread the dependence is unknown, as the paragraph's last sentence already says. Draft line 121 lets no edit set two ports of one component, so where the other ports include two ports of one component, absence was not established before the rule either.
- The second condition of downstream. Every edit of C that sets w alone and replaces only w's assigning component replaces the same component, so either all are read or none is; where none is, the clause makes the condition unknown, not failed. Where C holds no edit setting w alone the condition fails, as before.
- Output and observation. Both are conjunctions with downstream parts (draft line 150), so they fail only where a part fails; the observation's own edit (draft line 148) changes a reporting relation and sets no port, so the rule does not reach it.
- Input (draft line 133). The rule speaks of role comparisons only, so a port that an edit of A sets alone, replacing only its assigning component, is an input even when that component assigns another port.

`b2r_roles_repaired.py`: R1, over 8,064 contracts and 48,384 judged pairs, every settled verdict on dependence, the second condition and downstream under the corrected words agrees with the reference of one-port interventions; R2, amendment 2.03 as drafted gives 17,988 judged pairs with a settled verdict the reference contradicts (the sceptic's T1, found by the search); R2b, the words without the rule give 13,406 (a freed port makes a false dependence, the fault R2.8 removes); R3, in organizations whose components each assign one port the corrected words give exactly the verdicts of the words without the rule; R4, the second condition for a port whose assigning component assigns no other port is judged exactly as before in every grouping; R5, each verdict the rule changes goes from settled to unknown, and none the other way; R6, settled output verdicts agree with the reference; T1, the sceptic's case is unknown; T1b, with no edit setting w alone the second condition fails as before; I1, the input case of ruling 1. `b2d_roles_amended.py` K1 and K2 (composites, amendments 2.04 and 2.05) and O1 and O2 (the observation edit, amendment 2.06) still hold and are untouched by the correction.

### Non-vacuity, the missing scope and the stated exclusion

Draft line 219: "the account fails non-vacuity (Part V)."
Draft line 714: "the scope of a contract is missing only when the target's admitted changes have not been supplied, Part III"
Later text line 356: "An undeclared setting or map class on which the verdict depends leaves the assessment unsettled."

Later line 356 is unchanged and reads as draft line 714 defines "depends". With the admitted changes supplied and a change left out of the contract with no scope stated, the scope is not missing, the exclusion is silent, and the account fails non-vacuity: one verdict on both lines (`b2r_completion_repaired.py`, M1, the sceptic's case of finding A-03). Where the admitted changes are not supplied, the scope is missing, and an account otherwise passing is unsettled (M2) while one failing another condition is settled as failing (M3). The same omission stated as an exclusion passes at its stated scope (M3b), and the reason for it is read by no condition of an account. Grievance 4 (later line 65), which says the exclusion must be stated, agrees.
Later text line 65: "it is caught by the requirement that the exclusion be stated (non-vacuity, Part V)"

### Derivation 1: kind preservation

It reads the port-setting clause of correspondences, which batch 1 fixed; draft line 111 makes which component assigns which port part of the data and leaves which edits are port-setting where draft line 121 puts them. It holds as stated.

### Other clauses that use an amended clause

- Later lines 201, 236, 325, 370, 372, 374, 451, 453, 467, 716 and 718 were read against the amended clauses. Line 718 (draft line 718) is amended by 2.32 for the map class; it orders (A) after the in-scope query induction, which draft line 348 defines. Lines 451 and 467 are discussed under the Part VII examples above.
- Later line 356 (non-vacuity) speaks of a relabelling-only contract failing non-circular dependence; that is unchanged (D-15 is code only).
- Draft line 330 is amended by 2.31 so that it agrees with draft line 362.

## 5. Every finding of the batch and its outcome

| Finding | Outcome | By which amendments | Reason |
|---|---|---|---|
| A-03 | amended | 2.08, 2.26 | R2.5 option A: a missing scope is unsupplied admitted changes and leaves the account unsettled where its verdict depends on them; once they are supplied, the scope is not missing (draft line 714), and an unstated omission is a silent exclusion that fails non-vacuity, one verdict on both lines. |
| A-05 | amended | 2.09, 2.25 | R2.6 option A: the account is assessed at its stated scope, and the separate claim that the restriction is appropriate is unsettled until a reason is given and is never certified. |
| A-06 | amended | 2.10, 2.16, 2.17, 2.18 | R2.2 option B defines a query read through the map as a reading with an operation, with the condition on the reading pair by pair; W2.1 reads it through the projected map and confines the in-scope restriction to the induced query; 2.10 removes the sibling restriction from the definition of the translation. |
| A-08 | amended | 2.07, 2.22, 2.26, 2.34 | R2.1 option A: a verdict is settled where every joint way of supplying the missing inputs gives it, and unsettled otherwise, for accounts and their conditions, roles (unknown being one of a role's verdicts), standards and Part VI. |
| B-06 | amended | 2.12, 2.13, 2.24 | R2.4 option B: the interpretation must agree with the transport's translation on the carrier's contract, (R) carries the agreement, and the interpretation is a declared input. |
| B-07 | amended | 2.14 | R2.3 option A: a violation is a wrong expectation at a pair of the declared contract, relative to the query of which the system's is the induced one. |
| B-08 | amended | 2.27, 2.28, 2.29, 2.30 | W2.2: Derivation 4 speaks of the declared contract, and Derivation 10 declares the contract of its selected transport. |
| B-12 | amended | 2.11, 2.23, 2.30, 2.32 | W2.3: a claim that ranges over transports declares its map class, which may be unrestricted; an undeclared class is a missing input where the verdict depends on it; it is a declared input and in the dependence order of (R); Derivation 10 declares the unrestricted class. The other claims of the text that declare no class are listed in section 9, point 3, and are unsettled where their verdict depends on the class. |
| B-14 | amended | 2.15 | R2.3 option A with R2.11 option A: the pairs of the history are coupled pairs of the declared contract; a violation inside the history is a failure of tracking where the simulation organization has no component outside its active set and its background, and is never surprise; whether the claim should hold without that limit is the question R2.11. |
| D-01 | does not stand | none | The coarse transport of the witness is not faithful, so it says nothing against the breadth claim (sceptic's verdict); re-encoding the witness is in section 8. |
| D-02 | does not stand | none | The full-relation default and the missing unsettled path are code (section 8); the text residue is A-08, amended by 2.07, 2.22, 2.26 and 2.34. |
| D-04 | amended | 2.20, 2.31 | In part. R2.10 option B: structural non-restatement is a criticizable judgment read through the cases Part V decides, and the claim that every condition is relational is narrowed in draft lines 330 and 362. Whether the judgment is a declared input, and what becomes of Derivation 6, of draft lines 51 and 710 and of the entry for (E) in the dependence order, is carried to batch 4 (section 9, point 4). |
| D-09 | harness follow-up | none | The IR cannot write an absent scope or an exclusion without a reason; the text part is answered by 2.08, 2.09 and 2.26. |
| D-11 | amended | 2.21 | R2.7 option A: the standard is met class by class, and a failing pair of the uncovered region is reported and never cited as covered. |
| D-15 | harness follow-up | none | Text and kernel name different conjuncts for a relabelling-only contract and reach the same verdict. |
| N2-01 | amended | 2.19, 2.33 | R2.9 option A: the block witness replaces no component assigning a port the query reads, so deleting the answer's own component is no witness; Derivation 10 states what its query reads, so its closing claim keeps a witness. The consequence for a one-law account with background input is in section 9, point 5. |
| N2-02 | amended | 2.04, 2.05 | W2.4: a composite read by a role comparison sets exactly the ports its two edits set, to the same target sets, and replaces exactly the components they replace; composites elsewhere are an open point carried to batch 3 (section 9, point 9). |
| N2-03 | amended | 2.01, 2.03 | R2.8 option A: assignment is the organization's data, each port has at most one assigning component, a role comparison reads only edits that set every port assigned by each component they replace, and a condition whose only edits are left unread is unknown; the cost is in section 9, point 1. |
| N2-04 | amended | 2.02, 2.06 | W2.5: the input edit replaces only the assigning component, and the observation edit is in C and replaces only the reporting component; the input role still reads A (section 9, point 9). |

## 6. Positions, register entries and choices of theory

| Ledger item | Verdict | By |
|---|---|---|
| A3 (unsettled for a missing input, refuted for a silent exclusion) | kept, with correction | R2.5, R2.6 (2.08, 2.09, 2.26) |
| A4 (an unsupplied relation is unstated, not full) | kept, with the combination rule | R2.1 (2.07, 2.26, 2.34) |
| A12 (question fidelity on the in-scope solutions) | kept, with correction | R2.2, W2.1 (2.16, 2.17, 2.18) |
| B3 (full coverage off by default; uncovered region reported) | kept | R2.7 (2.21) |
| B6 ((R) with a declared interpretation) | corrected | R2.4 (2.12, 2.13, 2.24) |
| B9 (surprise on the selected transport's declared contract) | kept, with correction | R2.3, R2.11, W2.2 (2.14, 2.15, 2.27 to 2.30) |
| X8 (a map class may be restricted, declared first) | corrected | W2.3 (2.11, 2.23, 2.30, 2.32) |
| A2 (the block witness alone is not enough) | kept | R2.9, R2.10 (2.19, 2.20, 2.31, 2.33) |
| A5, A6 (no criterion for restatement) | corrected, in part | R2.10 (2.20, 2.31); the rest carried to batch 4 |
| B1, CFS-S05 | corrected | R2.2, W2.1 |
| B1, CFS-S08 | kept | R2.7 |
| B1, CFS-S01 (not carried) | kept | R2.10 option B |

Register entries: none. D-04's gap is audit 10's register entry A-03, and no amendment opens a new one.

Choices of theory. T-10 (fidelity relative to a declared contract) stays, and amendments 2.27 to 2.30 apply it to Derivations 4 and 10. T-11 (scope is a criticizable choice the semantics records and does not certify) stays under the answer recorded for R2.6, which 2.09 carries out. T-16 (a graded claim about information needs a declared measure) stays; under 2.26 a missing measure leaves such a claim unsettled where its verdict depends on it.

## 7. New names and new clauses

| Name or clause | Introduced by | Defined at (draft line) | Used by |
|---|---|---|---|
| a port **assigned** by at most one component; assignment as the organization's data | 2.01 | 111 | draft lines 121, 133, 137, 138, 140, 144 and 148; draft line 354 (block witness); draft line 841 (the readout) |
| a role comparison reads an edit only when it sets every port assigned by each component it replaces; a condition whose only edits are unread is unknown | 2.03 | 133 | the role comparisons of draft lines 135 to 150 |
| composites that set exactly the ports of their two edits and replace exactly the components they replace | 2.04, 2.05 | 140, 144 | the masking comparison and the condition for an absent dependence |
| missing scope (unsupplied admitted changes); silent exclusion failing non-vacuity | 2.08, 2.26 | 219, 714 | later line 356 |
| the separate claim that a restriction is appropriate, unsettled until a reason is supplied and never certified | 2.09, 2.25 | 219, 712 | draft line 362 |
| declared map class of a claim that ranges over transports | 2.11, 2.23, 2.32 | 248, 712, 718 | later line 356; Derivation 3; Part XII; draft line 837 |
| agreement of the interpretation with the translation, as a conjunct of (R) | 2.12, 2.13, 2.24 | 299, 301, 712 | later lines 303 to 313 (uses of (R)) |
| violation as a wrong expectation relative to the query the system's query is induced from | 2.14 | 320 | draft lines 323, 795 and 837 to 839 |
| the pairs of the history as coupled pairs inside the declared contract; the limited claim on violations inside the history | 2.15 | 323 | draft lines 793 and 795 |
| **reading** of a query and the operation on sets of readings; the query induced through the projected map | 2.16, 2.17 | 348 | (A) at later line 350; draft lines 320, 323, 352, 837 and 841 |
| the block witness that replaces no component assigning a port the query reads | 2.19 | 354 | Attack A (later line 727); Derivation 10 (draft line 841) |
| structural non-restatement as a judgment read through the decided cases; the requirement that it not tell recoded candidates apart | 2.20, 2.31 | 330, 362 | Derivation 8 (later line 824); Attack A |
| missing input; dependence on it by joint completions; settled and unsettled; unknown among a role's verdicts | 2.26, 2.34 | 714 | draft lines 219, 248 and 413; later line 356 |
| the readout component of S_1 and the query of S_1 | 2.33 | 841 | later line 842 (the closing claim) |

## 8. Harness follow-up

| Source | What the harness would need | Which mode agrees today | Size |
|---|---|---|---|
| A-08, D-02, R2.1 (runs K2.2, K2.4) | An unsettled verdict computed by joint completion of missing inputs, for accounts, conditions, roles (with unknown among a role's verdicts), standards and Part VI; a replacing edit without a relation entry treated as a missing input, not as the full relation; a refutation that a later timeout does not hide. | neither | large |
| A-06, D-01, R2.2, W2.1 (run K2.1) | `_check_query_factorization` over the in-scope solutions only, through π projected onto the assembled ports, for queries given as a reading and an operation, with the condition pair by pair where the reading reads the pair; re-encode witness W2-04. | neither | medium |
| D-09, A-03, A-05, R2.5, R2.6 (run K2.8) | `QuestionIR` fields for an absent scope (admitted changes not supplied) and for a stated exclusion with or without a reason; a report that the appropriateness of a restriction is unsettled and never certified. Both modes refute the silent narrowing of K2.8, as draft line 219 asks. | no code | medium |
| D-11, R2.7 (run K2.3) | `evaluate_fs_standard` called by the account check, deciding class by class, reporting each failing uncovered pair and never counting it as a pass, and refusing a zero measure. | both | small |
| D-15 (run K2.7) | Report a relabelling-only contract under non-circular dependence, as later line 356 places it; strengthened mode also fails it there, strict mode only under non-vacuity. | strengthened_v1 | small |
| N2-01, R2.9 (run K2.5) | A block witness that refuses every edit replacing a component that assigns a queried port; strict mode certifies "p because p" through a deletion witness. | strengthened_v1 | small |
| D-04, R2.10 (runs K2.5, K2.6) | A place to record the restatement judgment as an input the harness does not decide; strengthened mode decides it by a rule (NC-F), which the text does not supply, and strict mode accepts the bell beside the tide. | neither | medium |
| N2-03, N2-04, R2.8, W2.5 (run K2.10) | Assignment per port with at most one assigning component; role comparisons that skip an edit not setting every port assigned by each component it replaces, with the condition unknown, not failed, where every edit it would read is skipped; the input role not subject to that rule; input and observation edits confined to the one component. On K2.10 the draft makes the dependence unknown where both modes report w downstream. | neither | medium |
| N2-02, W2.4 (run K2.9) | Composites read as the union of their two edits, setting exactly their ports and replacing exactly their components. | strict_baseline | small |
| B-12, B-06, W2.3, R2.4 | Fields for the declared map class of a claim that ranges over transports and for the interpretation of (R), with a check that the interpretation agrees with the translation on the carrier's contract; an undeclared class treated as a missing input. | no code | small |

## 9. Sent back to the owner

Every amendment carries out the answer recorded for one of R2.1 to R2.10, each left to the recommendation, a determined repair W2.1 to W2.5, or the new question R2.11, whose recommended option is drafted; the repair round changed no recorded answer. The points below are what the owner should see when reading the answers.

1. **R2.8: roles of a port whose component assigns another port.** Under option A, as amendment 2.03 is corrected, no role of a port whose assigning component assigns another port can be established, whatever the contract holds. Draft line 121 lets an edit set only one port of a component, and the role conditions ask for an edit that sets one port alone, so every such edit replaces a component that assigns a port it does not set and is left unread. The corrected clause makes every such condition unknown, not failed (`b2r_roles_repaired.py`, T1, R5); letting an edit set two ports of one component would not restore these roles, since the conditions ask for an edit that sets one port alone (the sceptic's T4), so it is not proposed. Ports whose assigning component assigns no other port are judged exactly as before (R3, R4). An edit that sets one port of a component that assigns another port is still enough to make that port an input (draft line 133), although no role comparison reads such an edit (I1). In Derivation 10 this reaches P's initial-state components, if one of them assigns a thing's position and velocity together (draft line 835 does not say), S_1's persistence components and initial-state components, and S_1's readout, if the occupancy of each cell is a port of its own; no claim of the derivation reads a role of a port they assign. The analysis said such roles are unknown unless the contract holds edits that set all of a component's ports; that is not so, for the reason given. The sceptic's doubt about the answer recorded: the analysis understated this cost (`04_verdicts.md`, section 5, under R2.8). Option B of R2.8 (one port to a component) would avoid it, at the cost the analysis gives.

2. **R2.11 (new): is the expectation read on the simulation organization as a whole or on its assembled active organization?**
   - Question. When the simulation organization has a component outside its active set and its background, does a faithful transport with an induced query still give the right expectation, so that every violation inside the history is designed error or malfunction?
   - Settles. B-14, with R2.3; amendment 2.15 names it.
   - Evidence of the owner's intent. The owner's own words read the expectation on S. The draft's account condition, in a sentence batch 1 wrote (so not evidence of the owner's intent), lets a part outside the active set and both background sets be wrong without counting against an account.
Later text line 319: "the **expectation** is \(\operatorname{Ans}_S(\tau(a),\sigma(b))\);"
Draft line 330: "so an error in a part that does no work, outside \(\Gamma\) and both background sets, does not count against the account (Part I)."
   Against this, the later text's own sentence at later line 323 says without a limit that a violation inside the history is designed error or malfunction, which option B would keep.
   - Option A (drafted). Keep the expectation on S as a whole, as later line 319 reads it, and claim that a violation inside the history is a failure of tracking, designed error or malfunction, only when S has no component outside its active set and its background; a violation inside the history is never surprise. Cost: for a simulation organization with an idle wrong part, a violation inside the history is left without a classification; the sceptic's case E2 shows such a violation at a pair where the transport is faithful.
   - Option B. Read the expectation on the assembled active organization of S (change later line 319), so that the claim holds without the limit. Cost: it changes what expectation, violation and surprise are wherever they are used (Parts IV, X and XI, Derivations 4 and 10), and a system's idle parts would no longer bear on what it expects.
   - Option C. Keep later line 319 and require of the selected transport's simulation organization that it have no component outside its active set and its background. Cost: it narrows which systems can be surprised at all, a new condition on selection.
   - Recommended: option A. Basis: evidence of the owner's intent, the owner's words at later line 319; where those words and the unlimited sentence of later line 323 conflict, option A changes least in what the theory claims, keeping every definition and dropping only the inference that does not follow.

3. **R2.1 with W2.3: claims over transports that declare no class.** Under draft lines 248 and 714, a representation claim, or any other claim that ranges over transports, that declares no class is unsettled wherever its verdict depends on the class, since a class that excludes its transport's maps is a consistent completion (`b2r_completion_repaired.py`, M4; the sceptic's M4). The answer recorded for R2.1 did not state this breadth. I searched the later text from line 506 to the end (Parts IX to XIII and Part XVI) for represent, Rep, Deploy, the existential over transports and map class. The text makes or uses such a claim without a declared class at: later line 508 (an active route joins a represented input to an operative result), later lines 516 to 522 (criticism and using a reason through a represented objection or account), later line 549 (Deploy, which requires a representation by (R)), later line 553 (Build, the resulting representation), later line 610 (a represented target in a lineage), later line 675 (a description that becomes a represented target), later line 802 (Derivation 5: Deploy, Build and New apply), and later line 842 (Derivation 10, now covered by the declaration of draft line 837). Most are definitions, which are relative to the class a claim declares; the specific claims are those of Derivation 5 and Derivation 10. Part XII is the exception: there the physical module supplies the class.
Later text line 638: "the physical module supplies the decomposition and the admissible map class."
   That differs from draft line 248, where the claim declares it; the difference was already in the later text (its lines 638 and 712), and it is carried to batch 3, whose group 11 covers the physical module.

4. **R2.10: the judged clause, Derivation 6 and the sentences that everything else is derived.** Amendments 2.20 and 2.31 make structural non-restatement a criticizable judgment, so Derivation 6's claim that every predicate is defined from the primitives, declared indices and declared inputs fails for it (section 4), and so do the sentences that everything else is derived (draft line 51, later line 53, and draft line 710, which derives Account from fidelity under change) and the entry for (E) in the dependence order (draft line 718), which does not list the judgment. Where no judgment has been made, (E) has no verdict, since the judgment is not a declared input and the completion rule does not reach it. Options: **A**, list the restatement judgment among an account's declared inputs, so that where it is missing the account is unsettled exactly when its verdict depends on it (recommended by the drafter: it uses the rule of draft line 714 and keeps Derivation 6 whole); **B**, narrow Derivation 6 and those sentences to every predicate except that judgment; **C**, reverse R2.10. Not drafted: carried to batch 4, whose group 9 covers the declared inputs and Derivation 6. A judged clause also costs decidability: a defender of a candidate can contest a restatement verdict that no rule settles, so Attack A is harder to bring to a decision on a new case than it would be under a relational criterion (option C of R2.10, NC-F, which over-rejects the case recorded in ledger A5). Under option A of R2.9 the judgment decides none of the text's own cases that the block witness leaves open: "p because p", an answer that moves only when overwritten or deleted, and the bell beside the tide all fail the witness (`b2r_block_witness_wordings.py`), while the case of later line 370 with a changed rule fails it too. The sceptic's doubt about the answer recorded: the owner's own sentence at later line 362 claimed every conjunct relational, which leans against option B.

5. **R2.9: what option A costs, and the search of ruling 5.**
   - The consequence. A genuine account whose only active commitment is the law that assigns the answer, with its input component declared as assembly background (draft line 127 allows it), has no block witness and fails non-circular dependence; the same account with its input declared active passes. The verdict turns on that declaration (the sceptic's W1 and W4).
   - The table. `b2r_block_witness_wordings.py` encodes the words of each wording and nothing stricter (claims B1 to B6). "Option A" is amendment 2.19; "narrower" is the exception that the witnessing edit neither sets a port the query reads nor deletes the component that assigns it; "later line 354" is the owner's words, that the edit does not itself set the queried port, read with draft line 121, under which deleting a component sets no port.

| Case | Option A | Narrower | Later line 354 |
|---|---|---|---|
| "p because p" (the answer's own component, overwritten or deleted) | fails | fails | passes |
| later line 370 (the restating component overwritten by a changed rule) | fails | passes | passes |
| an answer that moves only when its own component is deleted | fails | fails | passes |
| one law, input in assembly background, the law's rule changed | fails | passes | passes |
| one law, input active | passes | passes | passes |
| the bell beside the tide | fails | fails | passes |

   The table shows the block witness alone and draws no conclusion; structural non-restatement is a further condition in every row.
   - The search. I searched the later text for a candidate that it presents as an account, or that must be one for a derivation's claim, and whose only block witnesses on its stated contract replace a component assigning a port its query reads: the examples of Part V (later lines 364 to 382), Part VII (later lines 441 to 471), Part VIII (later lines 475 to 505), Part X (later lines 547 to 586), and Derivations 1 to 11, by reading and by a search for "account", "non-circular" and "witness". I found three candidates. Derivation 10's S_1 keeps a witness once the derivation says that its query reads the occupancy, assigned by a readout component of assembly background, which its own words support (amendment 2.33). The skew-symmetric matrices of later line 467 keep their witnesses if the query reads invertibility, assigned by the relation the contract holds fixed, which its words support. The two balances of later line 451 state no contract and no active set; a witness that rewrites the measurement replaces the component assigning the readings, and a witness remains only if a tare mass is active and the contract sets it, data the text supports (it names the tare masses and the stipulation that sets one) but does not state. I found no case that cannot be kept by stating data the text's own words support, so the answer recorded for R2.9 was kept.
   - The sceptic's doubt about the answer recorded: the analysis named as the test of its recommendation "a case the owner regards as an account whose only witnessing change deletes or rewrites the component that assigns the answer"; the one-law account with background input is such a case in form, though no example of the text has that form.

6. **R2.5: the scope as a declared input.** Amendment 2.26 says that the scope of a contract is missing only when the target's admitted changes have not been supplied, so the case of finding A-03 has the one verdict the answer recorded for R2.5 gives. The sceptic's doubt: the analysis said the recommendation would be shown wrong by an owner's statement that a scope is a declared input in its own right, and the owner's own words list it among the declared inputs; the analysis did not weigh this.
Later text line 712: "the scope of a contract and what makes a restriction appropriate (Part III);"

7. **The other doubts the sceptic raised about the answers recorded.**
   - R2.1: the completion rule reaches every claim over transports that declares no class (point 3) and the scope of a contract (point 6), which is broader than the analysis states.
   - R2.2: later line 191 makes a query an operation on the target, its solutions and its component structure; option B leaves every query on component structure without an account, and the owner's own definition is evidence that such queries were meant to be asked.
   - R2.3: a violation, and so surprise, is undefined wherever the system's query is not the query induced through its transport, so a selected transport whose map merges states the query distinguishes can never be surprised; and the claim about violations inside the history needs the limit that R2.11 records.
   - R2.4: with the conjunct of 2.13 the interpretation carries no information beyond the transport's translation; option B differs from option A only by listing it as an input and by failing a mismatched claim.
   - R2.6: once a reason is supplied, the claim that the restriction is appropriate still gets no verdict from the semantics, so "unsettled until a reason is supplied" names no state that follows.
   - R2.7: a standard may be met while every pair of the uncovered region fails; the analysis states this.
   - R2.8, R2.9 and R2.10: points 1, 5 and 4.

8. **Ruling on the two indeterminate verdicts of a role.** The words of draft line 714 decide it: a role is one of the verdicts the completion rule names, and unknown is one of a role's verdicts (draft line 150), so a role that is unknown under one way of supplying a missing input and settled under another is unsettled, and one that is unknown under every way is unknown. Amendment 2.34 says so in one clause (`b2r_completion_repaired.py`, M5).

9. **Points recorded and not repaired in this batch.**
   - The input role reads the admitted edits A, as the owner's words define it (an input under A), while every role comparison, and the observation, reads the contract C. Left as it is.
   - What a composite edit sets and replaces is fixed only for the composites read by role comparisons (draft lines 140 and 144). Correspondences (draft line 158), the port-setting clause of the kind relation (later line 165), the corollary of Derivation 3 and the compositions in Derivation 10 (draft line 837) read composites with nothing said of them. Open; carried to batch 3 for the corollary of Derivation 3.
   - Part XII has the physical module supply the map class, draft line 248 has the claim declare it (point 3). Carried to batch 3.

## 10. What was not checked

- No proof was checked mechanically. The scripts search small universes; `b2r_expectation_repaired.py`, `b2d_block_witness_amended.py` and claims Q1, D4 and C1 to C6 are exhaustive over the universes they state; `b2r_roles_repaired.py` and `b2d_roles_amended.py` draw random contracts with a fixed seed; `b2r_block_witness_wordings.py` and `b2r_completion_repaired.py` check hand-sized cases.
- The kernel, the harness and the test suite were not run. Section 8 rests on the code runs of `02_code_runs.md`.
- Parts IX to XIII were searched, not read clause by clause, for every use of violation, surprise, declared inputs or the map class; later line 356 and the uses named in section 4 and section 9, point 3, were read.
- What a relabelling is (D-15) and any relational criterion for restatement were not examined.
- Whether every query in Parts VIII to XIII is of the reading-and-operation form was not checked; a query that is not has no induced query under draft line 348, and no account of it is claimed.
- Derivation 10's sense of "the target" and "the coupling" against draft line 323 was not settled. Whether S_0 and S_1 have a component outside their active sets and background was not settled either; the derivation's surprise does not need it, since it uses only a violation outside the history. That the readout of S_1 as assembly background leaves batch 1's statement that declared background makes no difference to the persistence components true was argued, not checked by script.
- The deletion of "on the stated scope" from later line 246 touches Part IV, which batch 3 re-checks as a whole.

## 11. Repair round

One repair round followed the sceptic's verdicts (`04_verdicts.md`), carrying out the rulings recorded with the batch. The sceptic's scripts were re-run, and each of its objections was redone; every one listed below was found right.

| Amendment | What the sceptic faulted | What was done | Why, in one sentence |
|---|---|---|---|
| 2.03 | It applied the rule of R2.8 to the input role, and with draft line 150 it settled a port of a two-port component as not downstream where an intervention shows it is. | corrected | The words "in this definition or" are dropped and a condition whose only edits the rule leaves unread is now unknown, not failed, so the sceptic's case T1 is unknown and one-port ports are judged as before (`b2r_roles_repaired.py`). |
| 2.11 | Every true representation claim without a declared class becomes unsettled, so Derivation 10's closing claim does not follow. | corrected (in 2.30; the text of 2.11 is unchanged) | The sceptic is right; 2.11 is kept as ruling 3 says, amendment 2.30 now declares the unrestricted class for Derivation 10, and section 9, point 3, lists the other claims that declare no class. |
| 2.15 | Its new inference that a faithful transport with an induced query has the right expectation is false when the simulation organization has a component outside its active set and background. | corrected | The inference, and the claim that a violation inside the history is designed error or malfunction, are limited to a simulation organization with no such component, the claim that it is not surprise stays unconditional, and the choice is set out as the new question R2.11. |
| 2.19 | Derivation 10's closing claim turns on what the query of S_1 reads, which the derivation does not state. | corrected (in 2.33; the text of 2.19 is unchanged) | The sceptic is right; 2.19 is kept as ruling 5 says, new amendment 2.33 states what the query reads, and the search of section 9, point 5, found no case of the text that option A cannot keep. |
| 2.20 | Draft line 330 still says each condition is relational, and the invariance clause states a fact where it should state a requirement. | corrected | The last clause now requires that a judgment telling recoded candidates apart is not this judgment, and new amendment 2.31 narrows draft line 330. |
| 2.26 | It makes an unstated scope a missing input even when the admitted changes are supplied, against draft line 219, reopening finding A-03. | corrected | Draft line 714 now says that the scope of a contract is missing only when the target's admitted changes have not been supplied, so the case of A-03 fails non-vacuity on both lines (`b2r_completion_repaired.py`, M1). |
| 2.30 | (Ruling 3) Derivation 10 must declare its map class. | corrected | The paragraph now declares the unrestricted class for the episode's claims over transports. |
| 2.31 | Draft line 330 conflicts with draft line 362. | new amendment | It narrows draft line 330 as R2.10 option B narrows draft line 362. |
| 2.32 | The dependence order omits the map class of (R). | new amendment | It adds the declared map class to what (R) depends on. |
| 2.33 | Derivation 10 does not say what the query of S_1 reads or which component assigns it. | new amendment | It gives S_1 a readout of assembly background that assigns the occupancy and makes the occupancy its query, so the block witness of 2.19 exists. |
| 2.34 | (Ruling 8) Roles have two indeterminate verdicts. | new amendment | The words of draft line 714 decide that unknown is one of the verdicts compared, and one clause says so. |
| Section 5 | A-03, B-14, N2-03, D-04 and B-12 had outcomes the amendments did not give. | table corrected | Each now has the outcome the repair round leaves. |
| Section 4 | Four scripts encoded something stricter than the words. | table corrected | Each status is now carried by a script that encodes the words as amended, and section 4 says what each encodes. |

The amendments the sceptic let stand were not touched, except that 2.30 was changed under ruling 3 and the table of outcomes and sections 2 and 4 to 10 were brought into agreement. The drafter's four scripts were not changed; their departures are stated in section 4, and the repair round's four scripts carry the statuses they were cited for.

What could not be repaired in this round:

- Roles of a port whose assigning component assigns another port cannot be established under the answer recorded for R2.8 (section 9, point 1); this is that answer's cost, not a fault the repair round could remove without reversing it.
- The judged clause leaves Derivation 6, the sentences that everything else is derived and the entry for (E) in the dependence order unrepaired; carried to batch 4 (section 9, point 4).
- Claims over transports that declare no class, other than Derivation 10's, are unsettled where the class matters (section 9, point 3); the difference with Part XII is carried to batch 3.
- Composites outside the role comparisons are open, carried to batch 3 (section 9, point 9).
- A violation inside the history of a simulation organization with an idle wrong part is left unclassified until the owner answers R2.11.
- The two balances of later line 451 keep a block witness under option A of R2.9 only on data the text does not state (section 9, point 5).
