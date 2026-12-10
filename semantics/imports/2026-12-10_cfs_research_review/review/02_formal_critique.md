---
title: "Formal critique and independent checks"
status: imported
source: "owner-supplied package \"CFS attachment and repository research review\" (archive dated 2026-12-10)"
imported: 2026-12-10
provenance: >-
  Supplied by the repository owner. Produced by another LLM-assisted system outside this
  repository's pipeline. Everything after this front matter is the supplied file,
  unchanged. What was checked, and what was found, is recorded in
  semantics/audit/08_imported_packages_verification.md. Labels such as "verified" inside
  this file are the package's own and are not this repository's verification.
layer: semantics (imported package; see semantics/imports/README.md)
---

# Formal critique and independent checks

## Method

The attachment was compared with the semantics research, specifications, audits, and committed harness tests. I then wrote a separate finite check suite using only Python’s standard library. It does not import the repository’s kernel. The script and full JSON output are in `verification/`.

The checks are deliberately small enough to rerun by hand. They test the wording identified below, not every charitable interpretation of it. A successful repair needs a proof under the repaired definitions; passing these examples is not such a proof.

## 1. Kinds: a literal symmetry counterexample

### Attachment claim

Part II calls kind an equivalence class under relation `(K)`. Derivation 1’s corollary says that, with a single-component anchor, port-bijective `phi`, and a one-to-one structure-respecting translation of the contract, `(F1)` makes a component and its anchor one kind.

### Counterexample on the literal wording

Let the source component have one port with domain `{0,1}` and full relation `{(0),(1)}`. Let the target component have one port with domain `{a}` and relation `{(a)}`. Use the identity contract and the value translation

```text
g(0) = g(1) = a.
```

Then `g[L] = L′`, so the relevant relation-image equality holds. But no total reverse map `h: {a} → {0,1}` satisfies `h[L′] = L`: the singleton image can produce only `{(0)}` or `{(1)}`. If value translations need not be bijective, the relation is not symmetric.

This does not show that the intended theory cannot be repaired. It shows that the intended bijectivity is doing work and must be stated. `CFS-S02` adds full-domain value bijections and replacement/port-setting alignment. Audit 05 regards the replacement-alignment issue as a genuine gap even where the earlier evidence scripts were not all committed.

**Independent output:** `literal_kind_nonbijective.forward_f1_holds = true`; `literal_equivalence_claim_survives = false`.

### Revision required

State explicitly:

- a footprint bijection;
- a value bijection for every corresponding full port domain;
- identity, composition, replacement, and port-setting preservation;
- the exposure condition `∂λ(k) = V_j` used by the corollary;
- the onto contract translation required for an isomorphism claim.

Then prove both the equivalence properties and the corollary under exactly those hypotheses.

## 2. Composition: a finite background-compatibility failure

### Attachment claim

Part IV and Derivation 11 say that faithful transports compose and that organizations with their contracts and faithful transports form a category.

### Finite construction

Use binary pairs. Let

```text
FULL = {(0,0), (0,1), (1,0), (1,1)}
DIAG = {(0,0), (1,1)}.
```

Three organizations have two corresponding active components:

- `D` and `E` have a **diagonal assembly background** visible at the whole organization but omitted from active anchor subnetworks.
- `F` has a **diagonal subnetwork background** included in its pair-level checks.

For `t: D → E`, active-component checks compare `FULL` with `FULL`; the global check compares `DIAG` with `DIAG`. For `t′: E|Γ → F`, the second transport sees the diagonal source background and passes its checks against diagonal `F`. Under the composite’s anchor rule, however, the pair-level source is the active anchor subnetwork of `D`, which is `FULL`, while the target pair is `DIAG`. Composite `(F1)` fails.

This is the exact structural role of `CFS-S03`: background visible to the second transport need not be reproduced by the composite’s anchors. Empty anchors and a translated contract outside the second transport’s declared scope create related problems.

**Independent output:** both factor checks pass under the stated background reading; `composite_F1_pair_holds = false`.

### Revision required

A corrected composition theorem should make at least the following explicit:

1. active anchors are nonempty and exposure-complete;
2. the second transport’s contract includes the translated first contract;
3. subnetwork and assembly background are distinguished;
4. background compatibility holds on every exposed anchor boundary used in the proof;
5. active-component restriction in each transport means the same operation that composition uses.

The current proof should not be described as unconditional until those clauses are proved, not merely implemented as harness guards.

## 3. `(I2)`: the attainable-reading domain

The attachment says that a feature identified on every attainable reading factors as `f = bar f ∘ g`. On the literal reading where `bar f` is total on `Y`, take:

```text
Z = ∅,  Y = {0},  Y′ = ∅.
```

There are no attainable readings, so the identification condition is vacuous. No total function from nonempty `Y` to empty `Y′` exists. Restricting `bar f` to `g[Z]` removes the problem. This is a narrow domain correction, not a threat to the central identification idea.

**Independent output:** `unqualified_total_Y_reading_survives = false`.

## 4. Question-finding: the proposed padding repair fails

`CFS-S07` responds to a real Attack E concern: a syntactically new contract might add an inert or relabelling-only edit and be presented as originative question-finding. The proposal gates `(G)` on non-vacuity and substantive contrast sensitivity of the resulting question.

Audit 05 `L4-08` supplies the decisive objection: those properties are monotone under padding. If the original question is non-vacuous and sensitive, adding an inert edit leaves it non-vacuous and sensitive. The proposed gate passes the case it was meant to reject.

The independent control uses a genuine answer-changing edit followed by an inert relabel. Both the base and padded contracts pass the `S07`-style gate.

This does **not** prove that the attachment’s `(G)` accepts the episode. `Build` already requires a nontrivial binding construction and excludes content-preserving transfers. The open work is to show whether that clause rejects padding or, if not, to define the added edit’s explanatory work directly. Non-vacuity of the whole question is the wrong test.

## 5. Graded fidelity: uncovered regions

`(FS)` evaluates errors on each declared contrast class. A candidate can pass every listed class while failing outside their union. The independent example has three contract pairs, one contrast class covering two, and a failure at the uncovered third. It passes the listed class at tolerance zero while one third of the contract is unreported.

`CFS-S08`’s uncovered-measure report is useful. This is a scope-reporting improvement, not a counterexample to the formula.

## 6. Non-circularity: what the attachment actually says

A block-removal-only reading can accept “p because p”: deleting the law changes a singleton answer into an unconstrained answer, satisfying the existential variation clause. The full attachment also says that the target’s answer may not appear as an unanalysed boundary input or component. That structural sentence rejects the example.

The independent control therefore records both facts:

- existential block removal alone passes;
- the full non-circular clause rejects.

Audit 05 `L4-01` and `L4-13` show why this matters. The harness’s `strict_baseline` is not the full baseline, and `NC++` should be presented as an attempted operationalization of the structural clause, not as a demonstrated fix for a baseline counterexample.

Audit 06 adds two further cautions:

- `FullRel` currently conflates a deleted component, which CFS treats as unconstrained, with behaviour never stated.
- the strengthened clamp rule can reject cases where an admitted block replacement changes the answer and strict block-removal certifies.

Those are encoding and proposed-rule problems. They do not supply an Attack A witness against the attachment.

## 7. Controls that prevent overclaiming

### Empty tasks do not refute `(CT2)`

With no legitimate inputs, retained realization is vacuously true and the fixed-point inclusion also holds. The independent control therefore preserves the stated equivalence. Excluding empty tasks requires a separate nontriviality condition. Audit 05 `L4-09` makes the related point that some of `CFS-S09` restates assumptions already present in “metric” and “Lipschitz.”

### Unseen cases alone do not refute Derivation 3

The theorem needs a population member retained on the same history and differing at the unseen pair. The independent control constructs exactly such a survivor, then shows that an aspect-restricted alternative can disagree on that unseen pair only by disagreeing on history. This supports the attachment’s qualification: population structure may settle unseen values.

### Finite support checks are not new proofs

The script enumerates every upward-closed support family containing `Gamma` for cardinalities one through four. The tested critical-singleton, indispensability, and critical-block identities pass. This agrees with the attachment’s finite theorems. It is evidence about the implementation of the definitions, not a substitute for their general proofs.

## 8. Other unresolved formal issues from Audit 06

Audit 06 identifies six baseline loose spots not covered by `CFS-S01`–`S12`:

| Spot | Problem | Assessment here |
|---|---|---|
| `L1` | `(R)` refers to fidelity on the content’s contract without saying how that contract pulls back to the carrier. | Genuine typing/scope clarification needed. |
| `L2` | Lineage history is described as comparisons among variants, while selection history is typed as edit–boundary pairs. | Partly wording, partly a genuine representation question. |
| `L3` | Population membership is not explicitly required to be fixed before applying Derivation 3. | Add a timing rule to prevent post hoc population selection. |
| `L4` | Surprise does not name the transport and contract on which fidelity fails. | Clarify; also align “world admits” with declared contract scope. |
| `L5` | Reason-use invariance under recoding ignores the tractability differences that Part VIII allows. | Add a resource index or restrict to responder-accessible recodings. |
| `L6` | Indices are called non-truth-apt declarations but their absence also makes verdicts unsettled. | State that an undeclared index is a missing input; do not conflate the index with a truth claim. |

The same audit shows that the code’s query AST is a deliberately closed five-variant restriction of the attachment’s broader set-theoretic query notion, and that the Part VI support tool is routed but not implemented. Those are implementation coverage limits, not baseline refutations.

## 9. Claims in the research that still need proof

1. **Causal-abstraction separation.** Audit 05 `L3-06` finds that the `CA-2` witness mechanically checks CFS predicates but not the causal-abstraction side on a common formal object. Treat the claimed strict separation as an informal plausible argument until that encoding is supplied.
2. **Complexity envelope.** The repository itself flags unsupported rows and an overreaching “exact FPT” attribution. Do not cite the full envelope as established. Individual proved statements need to be separated from conjectures and citations.
3. **Timing figures and missing scripts.** Many original scratch scripts and timing artefacts were not committed. Some witnesses were later ported into tests, but the original performance claims remain less reproducible than the “verified” labels suggest.
4. **Proposed role and query repairs.** `CFS-S04` misses a genuine dependence on its collider case; `CFS-S05` over-rejects scoped accounts. These are defects in proposed amendments, not reasons to discard the attachment’s underlying role and query ideas.

## Reproducibility note

The first version of the independent support enumerator implemented upward closure as an existential rather than a universal condition and failed its acceptance assertion. The rig was corrected, all cases were rerun, and the final script passes. This is recorded here because a test’s first failure belonged to the test rig, not to the theorem. The final source and output are the authoritative record.
