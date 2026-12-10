---
title: "Executive assessment"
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

# Executive assessment

## Frozen comparison question

What does the repository at commit `d23ea42381f9b915930af9e73844f6108be15762` add to `revisionTF.md`, and what, if anything, does it refute? The comparison covers the attachment’s formal definitions, its constitutive conjecture, its Part XV attack conditions, and its proposed use in a symbolic harness. Empirical findings are treated as bearing on actual-system attributions unless the attachment itself makes a claim that reaches them.

## Identity of the compared texts

`source_snapshot/semantics/claude_fable_semantics.md` consists of the attachment plus repository YAML front matter. Removing that front matter leaves the same body. This matters because the repository’s semantics research, audits, and specifications address the same theory text, not an earlier or different revision.

## What the repository adds

| Area | Addition to the attachment | Principal source |
|---|---|---|
| Formal semantics | Twelve candidate amendments (`CFS-S01`–`CFS-S12`) covering non-circularity, kinds, background, roles, query factorization, question-finding, graded standards, reactive targets, causal abstraction, decidable fragments, and complexity. | `semantics/spec/01_cfs_strengthening_proposals.md` |
| Independent attack work | Finite witnesses and adversarial audits that distinguish sound baseline claims from defective formalizations and code. | `semantics/audit/05_owner_additions_audit.md`; `semantics/audit/06_reader_guide_comparison_and_kernel_check.md` |
| Biological cognition | Evidence about object permanence, navigation, number, relations, rule learning, language, modularity, and conceptual bootstrapping, including failed replications and rival interpretations. | `research_notes/`; `review/`; `bibliography/evidence_matrix.md` |
| Machine cognition | Evidence on out-of-distribution compositionality, formal versus functional competence, planning, verifier-trained models, mechanistic interpretation, and neurosymbolic systems. | Notes 09–12, 19–20; chapters 09–12 |
| Model construction | Measurements of semantic errors in machine-written world models, specifications, simulators, and behavioural descriptions. | Note 22 |
| Criticism and receipts | The test-oracle problem, specification mining, proof-carrying outputs, trusted bases, correlated errors, and the difficulty of constructing a checking method. | Note 23 |
| Structural mathematics | Category-theoretic accounts of learning, analogy, representation, equivariance, and transfer, with measured results separated from position papers. | Note 27 |
| Open problems | Fifty explicit research questions and additional semantics-specific probes. | `agenda/research_agenda.md` |

The corpus is unusually strong on counter-evidence. It records failed infant rule-learning replications, contested modularity and object-file interpretations, successful model performance on some compositional benchmarks, and cases where model-written checkers outperform older tools. These additions prevent the attachment’s examples from becoming a one-sided just-so story.

## What genuinely challenges the attachment

### A. Literal formal defects

1. **Part II and Derivation 1: kind correspondence.** The text requires a footprint bijection but does not clearly require bijections on value domains. A many-to-one translation can preserve the relation image used in `(F1)` while lacking a reverse relation-preserving translation. This undermines the unqualified equivalence-class language and the corollary’s inference from `(F1)` to same-kind status. `CFS-S02` identifies the right kind of repair: full-domain value bijections plus replacement and port-setting alignment.

2. **Part IV and Derivation 11: composition.** The proof assumes that restricting and composing transports preserves all relevant background constraints. A finite diagonal-background example in `verification/independent_checks.py` shows how two local checks can pass while the composite’s pair-level `(F1)` fails. `CFS-S03` correctly identifies background compatibility and scope inclusion as missing hypotheses. The repository’s later audit supports the existence of a real tension, while cautioning that some earlier claimed witnesses were unavailable or mislabelled.

3. **Part VII, `(I2)`: function domain.** If `Z` and `Y′` are empty while `Y` is nonempty, identification over attainable readings is vacuous but no total `bar f: Y → Y′` exists. Restricting `bar f` to `g[Z]`, or stating a total-domain convention explicitly, resolves it. This is a small, real edge-case correction.

### B. Conceptual exposures that remain open

1. **Attack E: trivial question variation.** A new contract can differ by an inert addition without a substantive new inquiry. Candidate `CFS-S07` tries to gate originative question-finding on non-vacuity and contrast sensitivity, but those properties are monotone under padding. Audit 05 finding `L4-08` therefore correctly says that the proposed gate cannot catch its target case. The attachment’s `Build` clause may independently reject the episode; that possibility needs a formal witness, not an assumption.

2. **Cheap fidelity and map freedom.** `(F1)` is stronger than an output-only mapping, but the informativeness of a fidelity verdict still depends on the allowed port maps, anchors, grains, and contract. The causal-abstraction and mechanistic-interpretation literature shows why an unrestricted map class can make alignment weak or trivial. No reviewed result proves that every CFS fidelity claim is trivial. The burden is to declare and justify a nontrivial map class before interpreting a pass as an account of a real mechanism.

3. **The physical primitive carries substantial unexplained work.** CFS deliberately leaves `Org` to the physical module. Piccinini’s objections to unconstrained mapping accounts show that this is not a peripheral implementation detail: physical decomposition, normal operation, miscomputation, and medium-independence determine which organization can be attributed objectively. CFS can accommodate this, but its physical module must supply the account rather than merely name it.

4. **Selection and development may need nested histories.** Barrett’s treatment of development as contingent construction guided by selection does not formally collapse CFS’s selected/constructed distinction, because CFS defines construction by a represented target open to criticism. It does warn against treating biological design as a single retention event or assuming that a developed organization’s present function reveals its history. A CFS application must be able to record selection of a builder, developmental induction, and later criticism as separate but interacting histories.

5. **Reason use is resource- and interaction-sensitive.** Audit 06’s `L5` notes a conflict between invariant response under content-preserving recoding and the theory’s own admission that recodings differ in tractability. Mercier and Sperber add a further empirical constraint: reason production and evaluation often work differently in solitary and interactive settings. Neither point refutes `ReasonUse`; together they call for resource-indexed and boundary-explicit assessments.

## What does not refute the attachment

### Failed or contested cognitive paradigms

The failed infant rule-learning replications and disputes over object files, number, geometry, modularity, and animal composition do not meet Part XV Attack D. CFS fixes neither the inventory of any actual primitive layer nor the membership of any actual infant or animal. Derivation 10 is explicitly a relative-consistency witness. These results constrain applications and make the attachment’s illustrative object story less secure as a psychological example, not as a formal possible case.

### Partial or successful generalisation by selection

SCAN-style successes under symmetry constraints, metalearning, RLVR, and analogical prompting do not show that Derivation 3 is false. The theorem is conditional on a differing survivor admitted by the population. If a population reads shared aspects or composes known factors, history can determine behaviour on some unseen cases. An empirical refutation would need an independently specified population and retention history containing two survivors that agree on the history but diverge on the target change.

### `strict_baseline` acceptance of circular accounts

Audit 05 `L4-01` shows that the harness’s `strict_baseline` accepts “p because p” and bell-beside-tide. It also shows why this is not CFS: the mode drops the structural sentence that prohibits the target’s answer from reappearing as an unanalysed component. This is a serious specification and implementation problem. It is not a valid Attack A witness against the attachment.

### Empty tasks and `(CT2)`

An empty task domain makes retained realization vacuously true, but it also makes the fixed-point side hold. The stated `(CT2)` equivalence survives. Wanting to exclude empty tasks is a reason for a new nontriviality condition, not a counterexample to the existing theorem.

### Graded or analog representations

Evidence of graded binding or analog-valued variables does not by itself defeat exact fidelity. CFS explicitly permits analog-valued ports and allows a declared graded standard. Such evidence can defeat a particular exact, discrete attribution. The standard is then a new index, not a retroactive rescue of the exact claim.

## Practical consequence for the harness

The newest literature gives a sharp separation between three verdicts:

1. **Internal validity:** the candidate is well typed, satisfiable, executable, or consistent.
2. **Formal adequacy:** it satisfies a supplied formal specification under a stated contract.
3. **Target adequacy:** the formal specification and transport actually capture the intended informal target.

The harness can automate much of the first two. Notes 22 and 23 show that the third remains the trusted boundary. A baseline echo, solver certificate, or LLM self-critique does not close it. This supports CFS’s insistence on targets, contracts, provenance, and receipts, while weakening any claim that the present harness operationally verifies those things.

## Overall judgement

The repository materially improves the attachment. It supplies a broad empirical testbed, several precise formal corrections, and a clear route from philosophical commitments to reproducible checks. Its strongest present contribution is not confirmation that CFS is true. It is a more exact map of which clauses need repair, which assumptions need independent evidence, and which implementation claims currently outrun their verification.

The most responsible next revision would correct the kind and composition conditions, repair the attainable-domain clause, replace the failed question-padding gate with a test of substantive construction, and treat map-class/physical-decomposition justification as a first-class explanatory obligation. The empirical literature should then be used to test actual-system attributions one at a time, with the population, contract, and history fixed before outcomes are examined.
