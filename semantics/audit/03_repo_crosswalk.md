---
title: "Repository crosswalk: what the literature review offers the harness research and the semantics"
created: 2026-12-05
status: verified
method: LLM-assisted reading of the repository's verified research notes, citation verification records and tooling. No new literature searches; no repository file outside this one was edited.
tools: [rg, python3 (local index of bibliography/verification/*.json, not committed)]
sources:
  - docs/00_research_charter.md
  - docs/01_protocol.md
  - docs/03_search_plan.md
  - research_notes/Symbolic cognition across minds and machines/05_infant_core_knowledge.md
  - research_notes/Symbolic cognition across minds and machines/09_reasoning_boundary_ood.md
  - research_notes/Symbolic cognition across minds and machines/10_formal_functional_impossible.md
  - research_notes/Symbolic cognition across minds and machines/11_neurosymbolic_planning.md
  - research_notes/Symbolic cognition across minds and machines/12_mechanistic_causal_abstraction.md
  - research_notes/Symbolic cognition across minds and machines/13_internal_debates.md
  - research_notes/Symbolic cognition across minds and machines/16_object_files_discrete_indexes.md
  - research_notes/Symbolic cognition across minds and machines/18_modularity_tests_dissociation_complexity.md
  - research_notes/Symbolic cognition across minds and machines/19_causal_counterfactual_mentalising.md
  - research_notes/Symbolic cognition across minds and machines/20_llm_counterevidence_compositional_syntax.md
  - bibliography/verification/*.json
  - scripts/verify_bib.py
  - scripts/validate_repo.py
  - workflows/research.js
  - Makefile
  - semantics/claude_fable_semantics.md
  - semantics/research/symbolic_languages_for_fable_harness.md
---

# Repository crosswalk

This file asks one question: does anything already in this repository help the research
document "Symbolic Languages and Harness Architectures for Claude Fable Semantics"
([the doc](../research/symbolic_languages_for_fable_harness.md)) or the Claude Fable
Semantics itself ([the semantics](../claude_fable_semantics.md))? For each item it gives
the doc section or semantics Part it bears on, how it helps, and the citation keys with
their verification status as recorded in the repository.

## How to read this file

- **Reading goes one way.** This file reads the literature review for the semantics
  project. It proposes no change to the review's topics, briefs, emphasis or conclusions
  (charter §1, downstream-bias rule; [semantics/README.md](../README.md)). Where it notes
  that the review does not cover something the harness needs, that is a statement about
  the harness, not a gap in the review. The review's scope is set by the charter.
- **Status of the repository at the time of reading.** All 21 notes in `research_notes/`
  have `status: verified`. There are no review chapters, no `bibliography/references.bib`
  and no evidence matrix yet. The only verification layer is
  `bibliography/verification/*.json`: 2,578 records (2,521 verified, 53 corrected,
  3 unverifiable, 1 not_found; claim fidelity 2,136 supported, 385 partially,
  49 not_checked, 8 misrepresented).
- **How statuses are given.** `status/fidelity (record file)`, copied from the JSON
  record. A key verified in more than one note has one record per note, and fidelity is
  claim-specific: a source can be `supported` for one note's claim and `partially` for
  another's. Where records differ, all are listed. `partially` means that the note's
  original wording overstated the source and the verifier rewrote it; the current note
  text is the corrected version. None of the keys cited here is `unverifiable` or
  `not_found`.
- **What "verified" covers.** It covers the bibliographic record and the claim *as used
  in the review note*. It does not cover any new use made of a source here. The semantics
  README says that sources cited in `semantics/` are not verified under ADR-0002 unless an
  audit says so. This file only points to the review's records and checks no new claim
  against the sources. Each "how it helps" sentence below is a reading of a note's
  finding, and the finding number is given so that it can be checked.
- Note paths are abbreviated as `NN` + finding number, e.g. **11 f38** = note
  [11_neurosymbolic_planning.md](../../research_notes/Symbolic%20cognition%20across%20minds%20and%20machines/11_neurosymbolic_planning.md),
  finding 38.

## Bottom line

1. **Most of the doc's core technical content has no support in the repository.** The
   doc's sections on undirected presheaves, DPO surgery, automorphism kinds, power-set
   quantifier alternation, truth maintenance, dependent and coinductive types, and
   reflective rewriting (its "Formal computational requirements" items 1–5 and the
   language comparison) are not covered by any note or verification record. None of the
   tools the doc evaluates appears anywhere in the review: Catlab/AlgebraicJulia, catlog,
   cvc5, Clingo/ASP, egglog, Soufflé, MiniZinc, miniKanren, Maude, Rosette/Racket,
   propagators, MeTTa, Idris 2, Cubical Agda, llguidance or XGrammar. Z3 and Lean 4 appear
   only as background citations for other systems (`demoura2008z3` verified/not_checked;
   `demoura2021lean` verified/supported, both 11_p2). Only **2 of the doc's 126 Works cited**
   are in the repository: Distributed Alignment Search (doc #24, arXiv 2303.02536 =
   `geiger2024finding`) and Logic-LM (doc #111 = `pan2023logiclm`). This is expected: the
   review was scoped by the charter for cognitive science, not for harness engineering.
2. **The repository helps in six specific places.**
   - **A.** The neurosymbolic-interface section and Stack A (note 11): verified evidence on
     where guarantees live and on the formalisation gap. This includes a challenge to the
     doc's constrained-decoding fix.
   - **B.** Physical-module auditing (note 12): the formal theory behind DAS and
     interchange interventions, its documented limits, and a nine-criterion checklist.
   - **C.** Prior art for the semantics' transports, graded fidelity and composition
     (note 12 §A): the causal-abstraction literature, which the semantics does not cite.
   - **D.** The occlusion episode (notes 05, 16): empirical paradigms that parallel
     Derivation 10. They are useful for designing test episodes, not as evidence for the
     semantics, which makes no empirical claim.
   - **E.** Complexity (note 18): verified Σ₂ᴾ/Π₂ᴾ results for abduction and belief
     revision, and the parameterised-tractability framing.
   - **F.** Diagnostics (notes 09, 19): invariance and relabelling tests, which give the
     harness metamorphic tests for its LLM components, together with empirical instances
     of Derivation 9.
3. **The tooling can be reused only in part** (section G). The Crossref checker is wired to
   a `references.bib` that does not yet exist, and it writes into the review's
   bibliography layer. The workflow scripts run only inside the agent-orchestration
   runtime. Their verifier prompt and status schema can be reused as a protocol.

## Crosswalk table

| # | Repo item | Bears on (doc / semantics) | How it helps | Keys (status/fidelity, record) |
|---|---|---|---|---|
| A1 | 11 f38, KQ5 f53, f56; Challenges §6 | Doc: "Eliminating the autoformalization bottleneck"; intro caveat 2 | **Evidence and verified source.** The repository's record confirms the doc's Logic-LM figures for initial executability (GPT-4: 79.9% FOLIO, 32.6% AR-LSAT), and adds that self-refinement raised executability while accuracy plateaued, because solver errors expose syntactic, not semantic, mistranslation. The repo does not record the doc's post-refinement 85.8%/39.8%. | `pan2023logiclm` verified/supported (11_p2); `olausson2023linc` verified/supported (11_p2); `ye2023satlm` verified/supported (11_p2) |
| A2 | 11 f25, f56; landmark row `zuo2025planetarium` | Doc: CFS-IR + grammar-constrained decoding | **Challenge.** Planetarium: for GPT-4o, 96.1% of generated PDDL problem files were parseable, 94.4% solvable and only 24.8% semantically correct. A grammar mask secures the first figure, not the third. The doc acknowledges that "syntactically valid outputs can still be semantically miscast" but proposes no semantic check. | `zuo2025planetarium` verified/supported (11_p2) |
| A3 | 11 f17–f19, f54; Challenges §8 | Doc: archetype 3 and Stack A (conjecture–criticism–repair) | **Design precedent.** LLM-Modulo is a generate-test-critique loop. By its authors' account it is sound only relative to its hard critics' models and incomplete, because success depends on the generator. With a sound verifier, Mystery Blocksworld rose only to 10%: "a sound verifier cannot create success, only prevent error". | `kambhampati2024position` verified/supported (11_p1); `valmeekam2023planning` verified/partially (11_p1), verified/supported (09_p5); `howey2004val` verified/supported (11_p1) |
| A4 | 11 f27, f29, KQ5 table | Doc: trace step 4 (unsat cores); Stack A Z3 oracle | **Design precedent.** Formalise-and-solve with sound and complete SMT reached 93.9% on TravelPlanner and returned unsatisfiable cores with suggested repairs. Thought of Search has the LLM write the successor function and goal test once, and symbolic search carries the guarantee. Both put the LLM upstream of a complete solver, which is the doc's arrangement. | `hao2025large` verified/supported (11_p1); `katz2024thought` verified/supported (11_p1); `cao2026automating` verified/supported (11_p1, peer-reviewed ICAPS) |
| A5 | 11 f35, f55; 20 KQ5 f64, f68, f70 | Doc: Lean 4 as "proof-carrying index gatekeeper"; MiniF2F figures | **Verified source and challenge.** A kernel check certifies the *formal statement*. AlphaProof's IMO targets were formalised by experts. The same holds for any contract-indexed Account type: the index is only as faithful as its encoding. The doc says "specialized 2025–2026 Lean 4 provers have pushed MiniF2F pass rates to 88.1–88.9%", but the repo records Seed-Prover as saturating MiniF2F (99.6% on the test split, preprint). `claims` should reconcile the two. | `hubert2025olympiad` verified/supported (11_p2, 20_p3); `chen2025seedprover` verified/partially (20_p4, preprint); `dekoninck2025open` corrected/supported (20_p4) |
| A6 | 11 KQ4 f46–f47, f18 | Semantics Part X (Ownership), Part XII (System boundary) | **Design precedent for declaring β.** Kautz's six-way taxonomy classifies hybrids by where the symbolic component sits. LLM-Modulo deliberately keeps humans out of the inner loop to avoid "Clever Hans" effects. Both give vocabulary for declaring the boundary before any CreateEK attribution to a hybrid harness. Under Part X, LLM- or human-supplied diagnoses outside β stay outside contributions. This bears on fidelity audit finding C1 (provenance missing). | `kautz2022third` verified/supported (11_p3); `kambhampati2024position` (as A3) |
| B1 | 12 f9–f14 | Doc: "Auditing physical realization" (pyvene/DAS, NNsight); semantics Part IX (Reason use), Derivation 9 | **Verified sources.** Interchange interventions test whether an internal representation mediates behaviour as a high-level model predicts. DAS learns rotations, so that variables align with subspaces. Boundless DAS scaled this to a 7B model. Benchmarks (RAVEL, CausalGym, MIB) compare methods. | `geiger2024finding` verified/supported (12_p2) (= doc #24); `geiger2020neural` verified/partially (12_p2); `geiger2021causal` verified/supported (12_p2); `wu2023interpretability` verified/supported (12_p4); `huang2024ravel` (12_p2), `arora2024causalgym` (12_p1), `mueller2025mib` (12_p3) verified/supported |
| B2 | 12 f43–f52 | Same; semantics Part XII ($\operatorname{Org}_{\ell,\beta}$ supplied by Θ) | **Challenge.** The doc mentions only DAS's linear-subspace assumption, quadratic counterfactual pairing cost, and "illusions". The repo records further limits: (i) dormant-pathway illusions, with the DAS authors' reply; (ii) the non-linear representation dilemma: with unconstrained maps any network aligns with any algorithm at perfect IIA, including randomly initialised models; (iii) "parasite features" found even with linear maps; (iv) non-identifiability: many circuits, many algorithms; (v) metric fragility; (vi) NP-hardness of many circuit-discovery queries; (vii) non-linear "onion" formats that linear DAS misses. DAS output is therefore at most a *candidate* $\operatorname{Org}_\ell$, valid only for a declared and justified alignment class. This agrees with fidelity audit's major finding that DAS/IIA is treated as $\operatorname{Org}_\ell$/(FS). | `makelov2024subspace` corrected/supported (12_p2); `wu2024reply` verified/supported (12_p4, preprint); `sutter2025nonlinear` verified/partially (12_p4); `sutter2026parasite` corrected/supported (12_p4); `meloux2025everything` verified/supported (12_p3); `adolfi2025computational` verified/supported (12_p1); `csordas2024recurrent` verified/partially (12_p1); `zhang2026emergent` verified/supported (12_p4, preprint) |
| B3 | 12 KQ5 criteria 1–9 | Doc: physical-module audit protocol | **Design precedent (a ready checklist).** Note 12's synthesised criteria for licensing "network N implements algorithm H": a prior discrete model; a constrained, reported alignment class with random-init and control baselines; high IIA under multi-variable interventions; generalisation to disjoint fillers; on-manifold checks; ruling out mixtures; convergence of methods; robustness across seeds; validation on compiled ground truth (Tracr). Criterion 2 corresponds to the semantics' requirement that grain and boundary be declared indices: "the index cannot be dropped" (note 12's words). The list is the note's own synthesis, not a source's claim. | `geiger2025causala` verified/supported (12_p2); `geiger2025causalb` corrected/partially (12_p2); `lindner2023tracr` verified/supported (12_p2); `shi2024hypothesis` verified/supported (12_p4); `hewitt2019designing` verified/supported (12_p2, 20_p3); `pislar2025combining` verified/supported (12_p3) |
| C1 | 12 f1–f5 | Semantics Part IV (Transports: π, τ), Part V (contract-relative fidelity, (FS)), Derivation 11 and (FC); Part 0 Grievance 5 ("whether the combination is new is a question about the literature") | **Prior art the semantics should compare itself against.** As note 12 summarises them: Rubenstein et al.'s exact transformations relate two causal models by a variable map plus an order-preserving map between *specified sets of interventions*, and exactness depends on which interventions are modelled. This is close to the semantics' contract-relativity and edit translation τ. Beckers and Halpern give a hierarchy of abstraction notions, including constructive abstraction, and approximate abstraction with an error bound, which parallels (FS). Rischel and Weichwald define a compositional abstraction error in a category of causal models, which parallels Derivation 11 and (FC). Geiger et al. treat IIA as a special case of approximate abstraction. **Caveat:** these frameworks are stated for structural causal models, which presuppose directed mechanisms. The semantics' organizations are undirected, roles are derived from edits (Part II), and (F1) ranges over every grouping of components. Whether (F1) is stronger than, or orthogonal to, these notions has not been checked. The repository records only the summaries. | `rubenstein2017causal` verified/partially (12_p4); `beckers2019abstracting` verified/partially (12_p1); `beckers2019approximate` verified/supported (12_p1); `rischel2021compositional` verified/supported (12_p3); `massidda2023causal` verified/supported (12_p3); `geiger2025causala` verified/supported (12_p2) |
| C2 | 12 f6–f7 | Semantics Part IV (representation derived; value domains), Part XII (Θ) | **Prior art and challenge.** Geiger, Harding and Icard analyse computational implementation as causal abstraction. They read the non-linear representation dilemma as a triviality argument that survives the causal and counterfactual requirements, the descendant of Putnam's argument. Any harness step that computes $\operatorname{Org}_\ell(o)$ from a network inherits this problem. The semantics' answer, a declared grain and value domains read through admitted responses, should be set beside theirs: maps that support prediction on unobserved inputs. | `geiger2025causalb` corrected/partially (12_p2) |
| D1 | 05 B f7–f16; 16 A f15, D f32–f39 | Semantics Part IV (primitive layer: persistent things, occlusion, re-identification; "persistence and re-identification may be carried by separate components that fail separately"); Derivation 10; doc's end-to-end trace | **Empirical parallels for test design (not evidence for the semantics).** (i) Object indexes separate *individuation* from *identification*. (ii) Six-month-olds keep an occluded object without its features. (iii) Four-month-olds keep identity or location across occlusion, but not their binding. (iv) A two-system model, object files plus physical reasoning, predicts "catastrophic individuation failures" when the systems disagree. (v) Rhesus "tunnel effect": spatiotemporal continuity overrides feature change. Derivation 10 draws the same conclusion: "identity, at that grain, is exhausted by trajectory". (vi) Capacity is about 3 hidden objects in infants and 4–5 tracked targets in adults; above it, failure is catastrophic, and chunking into sets is possible. Derivation 10 itself says that it "is not a claim that any actual infant, animal, or program has been shown to instantiate it". These items bear on it only if someone moves from that relative-consistency witness to an empirical claim. | `leslie1998indexing` verified/supported (05_p4, 16_p4); `kibbe2011infants` verified/supported (16_p3); `kibbe2013object` verified/supported (16_p3); `mareschal2003what` verified/supported (16_p4); `stavans2019catastrophic` verified/supported (05_p6, 16_p5); `flombaum2004dynamic` verified/supported (16_p2); `scholl1999tracking` verified/supported (16_p5); `pylyshyn1988tracking` verified/supported (16_p5); `feigenson2003tracking` verified/partially (05_p2), verified/supported (16_p2); `feigenson2005limits` verified/supported (05_p2, 16_p2); `feigenson2004infants` verified/supported (05_p2) |
| D2 | 16 A f9; 16 H f60 | Semantics Part IV (selection at the bottom; "selected transports at the primitive layer"), Derivation 3, Derivation 10 (occupancy-only $S_0$ fails structurally) | **Empirical parallels and a design precedent.** (i) Newborn chicks developed object permanence without ever seeing occlusion, but not when objects moved on discontinuous paths. A preprint reports that permanence held despite thousands of "teleport" violations. (ii) PLATO, a video model, showed violation-of-expectation effects only with object-level representations; object-agnostic "flat" baselines showed diminished or absent effects. This parallels Derivation 10's occupancy-only $S_0$ against persistence components. PLATO was given ground-truth segmentation masks and object correspondences, so it did not *construct* object components. Under Part IV that matters: its object structure was supplied, not built. | `prasad2019using` verified/partially (16_p5); `wood2024object` verified/supported (16_p6, preprint, not peer-reviewed); `piloto2022intuitive` verified/partially (16_p5) |
| D3 | 05 A f6, I f70–f73 | Semantics Part IV ("Expectation, surprise, violation"), Derivation 4 | **Caution.** Infant "surprise" is measured by violation-of-expectation looking time, whose rationale and required controls are reviewed in note 05. Multi-lab work found a smaller effect than the prior literature for one phenomenon (ManyBabies 1), and failed to replicate helper preference (ManyBabies 4) and anticipatory-looking false-belief tasks. None of these is an object-permanence paradigm. The semantics' surprise is a formal predicate: a violation at a pair outside the history H. It should not be equated with VOE looking time. | `margoni2024violation` verified/partially (05_p4); `frank2020quantifying` corrected/partially (05_p2); `lucca2025infants` corrected/supported (05_p4); `kulke2018implicit` verified/partially (05_p4), verified/supported (06_p3, 19_p2) |
| E1 | 18 KQ4 f35–f43; 11 KQ1 Inferences | Doc: "Formal computational requirements" §3 (Σ₂ᴾ backward liftability) and §4 (non-monotonic support, ATMS); semantics Part VI (support, interference), Part IX (K2 standing, K3) | **Verified sources (complexity of neighbouring problems).** The repo records that logic-based abduction is Σ₂ᴾ-complete under basic minimality criteria, that inference from a revised propositional knowledge base is Π₂ᴾ-complete for most operators, and that propositional STRIPS plan existence is PSPACE-complete while checking a given plan requires only simulation (11 KQ1). It also records a tractability classification for abduction: knowledge bases that cannot express both causal links and conflicts between hypotheses. Conflict between hypotheses is close to the semantics' interference case. Finally, it records the FPT-cognition thesis, which locates tractability in small parameters. These results support the doc's general claim that the needed checks lie above NP. They do **not** verify the doc's specific reductions, which no note addresses. The FPT literature supports the doc's treewidth-localisation strategy only in spirit: the doc should name its parameters and state the bounds. | `eiter1995complexity` verified/supported (18_p2); `eiter1992complexity` verified/partially (18_p2); `bylander1991computational` verified/supported (18_p1); `nordh2008what` verified/supported (18_p4); `fellows2012parameterized` verified/supported (18_p2); `vanrooij2008tractable` verified/supported (18_p6); `vanrooij2019cognition` verified/supported (18_p6); `frixione2001tractable` verified/supported (18_p3); `bylander1994computational` verified/supported (11_p3) |
| F1 | 09 KQ5 f63; 11 landmark row `valmeekam2023planning` | Semantics Derivation 8 (equivariance under recoding); Part V ("None inspects a label"); doc: LLM conjecturer and critic roles | **Design precedent (metamorphic tests).** Obfuscated-vocabulary tests show that LLM planning collapses when names are changed and structure is held fixed: Mystery Blocksworld 0.16% zero-shot against 34.6% on Blocksworld. Derivation 8 says that harness verdicts must be invariant under structure-preserving relabelling. The solver side is invariant by construction; the LLM side is not. The harness should therefore re-run every LLM-proposed organization, contract and criticism under random relabellings of ports, components and edits, and require identical verdicts. | `valmeekam2023planning` (as A3); `valmeekam2023planbench` verified/supported (09_p5, 11_p1); `saparov2023language` verified/supported (09_p4) |
| F2 | 19 KQ2 f17–f20; KQ6 f53–f54 | Semantics Part II (roles derived by edits; seeing vs setting), Part IX (Reason use: recodings → same transition; content changes → specified change) | **Evidence and design precedent.** On formally specified causal queries with nonsense variables, LLMs transcribe the graph almost perfectly but fail to derive the estimand. Accuracy rises when a formal procedure is imposed. This supports the doc's choice to derive roles by solver queries rather than by LLM judgement. Note 19's profile (P1 invariance to premise-preserving change, P2 sensitivity to small premise-changing change, P3 structure sensitivity, P4 coherence) is close to the two tests in Part IX's Reason use, and could serve as its behavioural test battery. Human "seeing vs doing" data show that people distinguish observation from intervention. | `jin2023cladder` verified/supported (19_p2); `bareinboim2022pearls` verified/supported (19_p2); `waldmann2005seeing` verified/supported (19_p2); `sloman2005do` verified/partially (19_p2) |
| F3 | 09 KQ5 f64; 12 f23, f46 | Semantics Derivation 9 (output descriptions do not determine accounts); Part IV (two states are one value when no admitted response tells them apart) | **Empirical instances and a test design.** (i) Transformers with about 100% valid next tokens still implied incoherent world models under Myhill–Nerode compression and distinction metrics. Myhill–Nerode tests whether states reached by different paths are treated as one, which is the semantics' value-domain criterion. An Othello model trained on synthetic games did recover the true model. (ii) One input–output function admits "shortcut" algorithms. (iii) Several circuits and algorithms fit one behaviour. (iv) Pearl's causal hierarchy theorem: higher-rung queries are generically not fixed by lower-rung information, which is analogous in spirit to Derivation 9. Harness use: the occupancy-only $S_0$ of Derivation 10 conflates histories that differ in hidden position. A Myhill–Nerode-style distinction test detects this without any label. | `vafa2024evaluating` verified/supported (09_p4), verified/partially (12_p4); `liu2023transformers` verified/supported (09_p3, 12_p2); `meloux2025everything` (as B2); `bareinboim2022pearls` (as F2) |
| F4 | 13 D10 f82–f84 | Semantics Part IX (Reason use: "the dependence must run through the represented connection"; active route) | **Background.** Fodor and McLaughlin's objection to tensor-product representations: constituents that are not tokened cannot be causally efficacious. This is an older form of the requirement that a represented reason lie on an active route. It gives the semantics a lineage to cite. It does not help the harness. | `fodor1990connectionism` verified/supported (01_p1, 09_p1, 12_p1, 13_p2), verified/partially (20_p2); `fodor1988connectionism` verified/supported (01_p1, 08_p5, 09_p1, 11_p3, 13_p2, 20_p2), verified/partially (12_p1) |

## Challenges the doc should address

These items come from the repository's verified notes. Each points to a passage of the
doc that the evidence complicates.

1. **Grammar masks do not close the semantic gap (A1, A2).** CFS-IR plus llguidance or
   XGrammar guarantees parseable output. The verified records show that semantic
   mistranslation is the remaining and dominant error, both for Logic-LM's solver feedback
   and for Planetarium's 24.8% semantically correct PDDL. For CFS this matters most at the
   contract C, because the semantics requires every exclusion from C to be stated
   (non-vacuity, Part V). The harness needs a semantic check for LLM-written organizations
   and contracts, for example equivalence checking against hand-formalised references, as
   AlphaProof does by formalising its targets by hand (A5).
2. **Solver certificates are relative to the encoding (A3, A5).** Expressions such as
   "certify exact (F1)" and "returning UNSAT to certify" should be read as "relative to the
   encoded D, E, C and t". LLM-Modulo's soundness is soundness relative to its critics'
   models. A Lean proof certifies the formal statement. This is the semantics' own rule for
   receipts in Part IX: "a receipt from a derivation over an organization covers the
   contract within the derivation's stated scope".
3. **DAS cannot supply $\operatorname{Org}_\ell$ unconditionally (B2, B3, C2).** Without
   a declared and justified alignment class, high IIA is not evidence. Unconstrained maps
   align random networks, and even linear maps can find parasite features. The doc's
   physical-module audit should adopt something like note 12's criteria list, and should
   report IIA per contrast class, as (FS) requires, rather than in aggregate.
4. **State the complexity parameters (E1).** The repository supports the claim that
   closely related problems lie at Σ₂ᴾ/Π₂ᴾ, and that tractability is found by naming small
   parameters. The doc's selector folding and treewidth localisation should state which
   parameter they bound and what the worst case remains.
5. **Test LLM components for invariance (F1, F2).** LLM outputs change under relabelling.
   The semantics says labels must do no work. The harness should treat a verdict that
   changes under a structure-preserving recoding as a defect of the LLM component.
6. **Episodes beyond Derivation 10 (D1).** If the harness is to be exercised on
   cognitively realistic episodes, the empirical literature suggests what to include:
   more than two objects (capacity limits), feature change with continuous trajectories
   (tunnel effect), and conflicts between persistence and re-identification components
   (two-system failures). These are suggestions for test design. They do not test the
   semantics, which makes no empirical claim.

## G. Reusable tooling

| Tool | What it does | Reuse for the doc audit | Caveats |
|---|---|---|---|
| [`scripts/verify_bib.py`](../../scripts/verify_bib.py) (`make verify-bib`) | For each entry in `bibliography/references.bib`, fetches the Crossref record by DOI and compares title (similarity > 0.8) and year (±1); without a DOI, searches Crossref by title and first author. | Its `get`, `norm` and `sim` functions could check the DOI-bearing minority of the doc's Works cited, mostly the peer-reviewed papers. | Paths are hard-wired. It reads `bibliography/references.bib`, which does not exist yet, so `make verify-bib` currently checks nothing. It writes `bibliography/verify_bib_report.md`, a review-layer file. **Do not run it on doc citations.** Reuse would need a separate script under `semantics/`, which is the integrator's decision. Most doc citations are software documentation, GitHub pages, blogs or vendor pages, which have no Crossref record and would come out as `no-record`. |
| [`scripts/validate_repo.py`](../../scripts/validate_repo.py) (`make validate`) | Offline checks. Already extended with `check_semantics()`: front matter (`title`, `imported`/`created`) in `semantics/`, and a firewall error if `review/`, `reports/` or `agenda/` refer to `semantics/`. | Already covers this file. | It does not check citation keys inside `semantics/`. Keys cited here are checked only by hand against the verification JSON. |
| [`workflows/research.js`](../../workflows/research.js) `verifyPrompt` + `VERDICT` schema | The adversarial citation-verifier protocol: default stance "not verified until an authoritative record is found", a Crossref/OpenAlex `curl` fast path, the status enum `verified/corrected/unverifiable/not_found` and the fidelity enum `supported/partially/misrepresented/not_checked`. | The same protocol could be used to audit the doc's 126 Works cited, so that the semantics area records citation status in the same vocabulary as the review. | It runs only inside the agent-orchestration runtime that provides `agent()`, `pipeline()` and `log()`; it is not a standalone Node script. It writes to `bibliography/verification/`, which must not be used for semantics-area citations (firewall; README: "not merged into references.bib"). Reusable as text, not as an executable. |
| `bibliography/verification/*.json` | 2,578 per-citation records with DOI, venue, peer-review flag, status, fidelity and verifier note. | Lets any semantics-area document cite a review source together with its recorded status. This file did so through a small local index script, which is not committed. | One record per (note, key). Fidelity is claim-specific, so report the record that matches the claim being reused. |

## What does not help, or should not be used

- **The doc's categorical, type-theoretic and reflective components** (doc §§1, 2, 5;
  Parts VIII T1, XII CT2, XIII RC): nothing in the repository bears on them.
- **Note 13 D6 (one LoT versus many)** concerns how many representational formats *minds*
  contain (Dehaene's multiple languages of thought). Citing it in support of the doc's
  polyglot tool stack would be a category error.
- **Note 10 (formal versus functional competence; impossible languages)** has little to
  offer. Its KQ6 criterion C3, a competence–performance separation, loosely parallels
  Part XII's distinction between possibility, grades and usability, but nothing more.
  `mahowald2024dissociating` (verified/supported) is cited in 11 f52 as a rationale for
  "LLMs as interfaces, solvers for reasoning". That is the doc's architecture, but it is a
  cognitive-science argument, not engineering evidence.
- **Note 08 (neural implementation of variable binding)** and **note 01 (Marr's levels)**
  were not used. One caution from 01 and 12: Marr's computational, algorithmic and
  implementational levels are not the semantics' grain ℓ. Grain indexes part–whole level
  (Part XIV), and the two should not be conflated in harness documentation.
- **Replication caveats for infant paradigms (D3)** do not bear on Derivation 10, which
  is a formal witness.

## Key index

The same keys as the table, with the single-word reason each is cited. Statuses are
copied from `bibliography/verification/`. "pr" means the record's `peer_reviewed` flag is
false.

| Key | Status/fidelity (record) | Used for |
|---|---|---|
| pan2023logiclm | verified/supported (11_p2) | A1 |
| olausson2023linc | verified/supported (11_p2) | A1 |
| ye2023satlm | verified/supported (11_p2) | A1 |
| zuo2025planetarium | verified/supported (11_p2) | A2 |
| kambhampati2024position | verified/supported (11_p1) | A3, A6 |
| valmeekam2023planning | verified/partially (11_p1); verified/supported (09_p5) | A3, F1 |
| howey2004val | verified/supported (11_p1) | A3 |
| hao2025large | verified/supported (11_p1) | A4 |
| katz2024thought | verified/supported (11_p1) | A4 |
| cao2026automating | verified/supported (11_p1) | A4 |
| hubert2025olympiad | verified/supported (11_p2, 20_p3) | A5 |
| chen2025seedprover | verified/partially (20_p4); pr false | A5 |
| dekoninck2025open | corrected/supported (20_p4) | A5 |
| demoura2008z3 | verified/not_checked (11_p2) | bottom line |
| demoura2021lean | verified/supported (11_p2) | bottom line |
| kautz2022third | verified/supported (11_p3) | A6 |
| geiger2024finding | verified/supported (12_p2) | B1 |
| geiger2020neural | verified/partially (12_p2) | B1 |
| geiger2021causal | verified/supported (12_p2) | B1 |
| wu2023interpretability | verified/supported (12_p4) | B1 |
| huang2024ravel | verified/supported (12_p2) | B1 |
| arora2024causalgym | verified/supported (12_p1) | B1 |
| mueller2025mib | verified/supported (12_p3) | B1 |
| makelov2024subspace | corrected/supported (12_p2) | B2 |
| wu2024reply | verified/supported (12_p4); pr false | B2 |
| sutter2025nonlinear | verified/partially (12_p4) | B2 |
| sutter2026parasite | corrected/supported (12_p4) | B2 |
| meloux2025everything | verified/supported (12_p3) | B2, F3 |
| adolfi2025computational | verified/supported (12_p1) | B2 |
| csordas2024recurrent | verified/partially (12_p1) | B2 |
| zhang2026emergent | verified/supported (12_p4); pr false | B2 |
| geiger2025causala | verified/supported (12_p2) | B3, C1 |
| geiger2025causalb | corrected/partially (12_p2) | B3, C2 |
| lindner2023tracr | verified/supported (12_p2) | B3 |
| shi2024hypothesis | verified/supported (12_p4) | B3 |
| hewitt2019designing | verified/supported (12_p2, 20_p3) | B3 |
| pislar2025combining | verified/supported (12_p3) | B3 |
| rubenstein2017causal | verified/partially (12_p4) | C1 |
| beckers2019abstracting | verified/partially (12_p1) | C1 |
| beckers2019approximate | verified/supported (12_p1) | C1 |
| rischel2021compositional | verified/supported (12_p3) | C1 |
| massidda2023causal | verified/supported (12_p3) | C1 |
| leslie1998indexing | verified/supported (05_p4, 16_p4) | D1 |
| kibbe2011infants | verified/supported (16_p3) | D1 |
| kibbe2013object | verified/supported (16_p3) | D1 |
| mareschal2003what | verified/supported (16_p4) | D1 |
| stavans2019catastrophic | verified/supported (05_p6, 16_p5) | D1 |
| flombaum2004dynamic | verified/supported (16_p2) | D1 |
| scholl1999tracking | verified/supported (16_p5) | D1 |
| pylyshyn1988tracking | verified/supported (16_p5) | D1 |
| feigenson2003tracking | verified/partially (05_p2); verified/supported (16_p2) | D1 |
| feigenson2005limits | verified/supported (05_p2, 16_p2) | D1 |
| feigenson2004infants | verified/supported (05_p2) | D1 |
| prasad2019using | verified/partially (16_p5) | D2 |
| wood2024object | verified/supported (16_p6); pr false | D2 |
| piloto2022intuitive | verified/partially (16_p5) | D2 |
| margoni2024violation | verified/partially (05_p4) | D3 |
| frank2020quantifying | corrected/partially (05_p2) | D3 |
| lucca2025infants | corrected/supported (05_p4) | D3 |
| kulke2018implicit | verified/partially (05_p4); verified/supported (06_p3, 19_p2) | D3 |
| eiter1995complexity | verified/supported (18_p2) | E1 |
| eiter1992complexity | verified/partially (18_p2) | E1 |
| bylander1991computational | verified/supported (18_p1) | E1 |
| nordh2008what | verified/supported (18_p4) | E1 |
| fellows2012parameterized | verified/supported (18_p2) | E1 |
| vanrooij2008tractable | verified/supported (18_p6) | E1 |
| vanrooij2019cognition | verified/supported (18_p6) | E1 |
| frixione2001tractable | verified/supported (18_p3) | E1 |
| bylander1994computational | verified/supported (11_p3) | E1 |
| valmeekam2023planbench | verified/supported (09_p5, 11_p1) | F1 |
| saparov2023language | verified/supported (09_p4) | F1 |
| jin2023cladder | verified/supported (19_p2) | F2 |
| bareinboim2022pearls | verified/supported (19_p2) | F2, F3 |
| waldmann2005seeing | verified/supported (19_p2) | F2 |
| sloman2005do | verified/partially (19_p2) | F2 |
| vafa2024evaluating | verified/supported (09_p4); verified/partially (12_p4) | F3 |
| liu2023transformers | verified/supported (09_p3, 12_p2) | F3 |
| fodor1990connectionism | verified/supported (01_p1, 09_p1, 12_p1, 13_p2); verified/partially (20_p2) | F4 |
| fodor1988connectionism | verified/supported (01_p1, 08_p5, 09_p1, 11_p3, 13_p2, 20_p2); verified/partially (12_p1) | F4 |
| mahowald2024dissociating | verified/supported (10_p3, 11_p3) | not-helpful list |

Record files abbreviated `NN_pK` are `bibliography/verification/NN_<slug>_pK.json`.
Statuses are as of 2026-12-05.
