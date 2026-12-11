---
title: "CFS revision, batch 2 (the account): amendments"
created: 2026-12-11
status: draft
method: "x"
---

# CFS revision, batch 2 (the account): amendments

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

