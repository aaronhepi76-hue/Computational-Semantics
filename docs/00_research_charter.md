---
title: Research charter
project: Symbolic cognition across minds and machines
version: 1.1
date: 2026-12-05
status: active
---

# Research charter

This charter fixes the questions, scope, theoretical frame, exclusions and evidence
standards for the repository. Every agent and human contributor reads it before doing any
work in this repository. Changes to it are made only through a decision record in
`docs/decisions/` (see in particular [ADR-0005](decisions/ADR-0005-semantics-and-harness-mission.md)).

## 1. Purpose

Per [ADR-0005](decisions/ADR-0005-semantics-and-harness-mission.md), this repository
pursues two linked overarching objectives grounded in the symbolic-cognition and
neurosymbolic literature corpus:

1. **Strengthen, stress-test, and refine the Claude Fable Semantics**
   (`semantics/claude_fable_semantics.md`): formalize prose clauses, test theorem
   hypotheses and Part XV defeat conditions, map exact formal relations and separations
   against neighbouring frameworks (such as structural causal models and causal
   abstraction), and surface explicit strengthening proposals for author approval while
   preserving the baseline intact; and
2. **Design and build a symbolic harness for LLMs to drive**: specify, formally verify,
   and (following human audit of formal specifications) implement an auditable symbolic
   harness grounded in the semantics and informed by cognitive-science and neurosymbolic
   evidence.

To support both objectives with rigorous foundations, the repository conducts an
exhaustive academic literature review and theoretical synthesis of **symbolic structures
and symbolic representations** across three kinds of system:

1. human reasoning;
2. non-human biological cognition (animals, and pre-linguistic human infants);
3. non-reasoning artificial systems (large language models and other subsymbolic
   networks), together with the neurosymbolic architectures that pair them with
   symbolic components.

**Evidential hygiene (`ADR-0005`, clarifying `docs/04_original_brief.md`):** The project
lead's instruction (*"This is for my semantics project. But do not use that to bias your
focus"*) mandates methodological non-cherry-picking during the cognitive-science
literature review (`research_notes/`, `bibliography/`): do not suppress counter-evidence
(§4.2) or distort empirical coverage to flatter a downstream design. It does **not**
exclude or firewall semantics. Synthesis and agenda documents (`review/`, `reports/`,
`agenda/`) and `semantics/` may freely cross-reference cognitive-science findings,
candidate formal strengthenings to CFS, and harness engineering, provided empirical and
academic citations in `review/`, `reports/`, and `agenda/` use verified
`bibliography/references.bib` keys (`ADR-0002`).

## 2. Theoretical frame

The review is grounded in classical computational cognitive science, biolinguistics and
the Language of Thought (LoT) tradition. Its working assumptions are those of that
tradition, stated so that they can be examined rather than smuggled in:

- **Discrete, substrate-independent symbols.** Mental representations are tokens of
  discrete types whose causal role in computation depends on their form, independent of
  the physical medium.
- **Algebraic rule governance.** Cognition includes operations over variables that apply
  uniformly to every instance of a type, including instances never encountered.
- **Role–filler independence.** Representations bind fillers to roles (agent, patient,
  argument places) such that the same filler can occupy different roles and the same
  role different fillers, without loss of identity.
- **Hierarchical compositionality.** Complex representations are built from parts by
  recursive operations, and the meaning or content of the whole is a function of the
  parts and their mode of combination.

Intellectual lineage anchored in (non-exhaustive): Noam Chomsky (generative syntax,
recursive Merge, biolinguistics); Steven Pinker (modular computational theory of mind,
words and rules); Jerry Fodor and Zenon Pylyshyn (LoT, systematicity); Jake Quilty-Dunn,
Nicolas Porot and Eric Mandelbaum (the LoT revival); Gary Marcus (the algebraic mind);
C. R. Gallistel (computational brain, addressable read/write memory); Elizabeth Spelke
and Susan Carey (core knowledge, conceptual bootstrapping); Stanislas Dehaene (discrete
mental programs, languages of thought); David Marr (levels of analysis).

## 3. Research questions

| ID | Question |
|----|----------|
| RQ1 | **Foundations.** What properties define discrete symbolic representation (discreteness, substrate independence, operations over variables, role–filler independence, hierarchical compositionality, systematicity, productivity), and how is each characterised at Marr's computational, algorithmic and implementational levels? |
| RQ2 | **Non-human and pre-linguistic symbols.** What is the strongest evidence that animals and pre-linguistic infants compute over symbolic primitives with specialised mechanisms (path integration, geometric reorientation, core number, core objects, timing, rule learning) rather than by associative learning? |
| RQ3 | **Human singularity.** How do recursive syntax (Merge) and conceptual bootstrapping combine isolated core systems into an open-ended, cross-domain system capable of unbounded abstraction, counterfactual inference and recursive mentalising? What is the role of natural language as opposed to a language-independent LoT? |
| RQ4 | **The reasoning boundary.** Which architectural properties are necessary for genuine reasoning (discrete variable binding, truth-preserving inference over structured world models, systematic generalisation outside the training distribution), and how do LLMs and subsymbolic networks fare against them (formal vs functional competence, impossible languages, planning verification, LLM-Modulo)? |
| RQ5 | **Mechanistic tests.** Under what conditions does mechanistic evidence (causal abstraction, compiled or discovered circuits) show that continuous hardware implements a discrete symbolic algorithm, and what are the limits of such evidence? |
| RQ6 | **Internal debates.** What remains unresolved inside the symbolic camp (massive modularity vs domain-general algebraic workspace; molecular addressable memory vs neural-circuit abstraction; recursion and the faculty of language; concept nativism vs bootstrapping; analog vs discrete formats; one LoT vs many; the language–thought relation)? |

## 4. Scope and exclusions

### 4.1 Framing exclusions (binding)

The review must **not** frame human, animal or machine intelligence as:

- Bayesian probabilistic inference;
- predictive processing or free-energy minimisation;
- connectionist pattern matching;
- statistical next-token prediction.

It excludes popular machine-learning narratives that scaling statistical correlation
produces general reasoning, and deflationary accounts that reduce human thought to
advanced autocomplete.

Statistical or associationist models are engaged **only where symbolic cognitive
scientists provide empirical or formal refutations**, for example catastrophic failures
of out-of-distribution compositionality, role–filler independence, hierarchical syntax
or formal planning verification. In that case the model is described in one or two
sentences as the target, and the weight of the discussion is the refutation.

Clarifications:

- **Symbolic–connectionist hybrids** that implement symbols and variable binding in
  neural hardware (tensor-product representations, LISA/DORA, vector-symbolic
  architectures, the assembly calculus, indirection models) are in scope as
  *implementational* theories of symbolic computation, in the sense Fodor and Pylyshyn
  (1988) allowed for connectionism.
- **Mixed sources.** If a source pairs an LoT-style representational claim with a
  Bayesian inference account (for example "probabilistic language of thought" work), report
  only the representational and structural evidence, say that the inference framing is
  out of scope, and do not present Bayesian inference as the explanation.
- **Information theory** used as a measure (for example Gallistel's informativeness
  arguments, minimum description length in Dehaene's mental-program work) is not
  Bayesian framing and is in scope.

### 4.2 Honesty clause (binding)

The exclusions govern **explanatory framing, not factual accuracy.** Where a landmark
claim of the symbolic camp has met a notable empirical or replication challenge (for
example replication problems in infant paradigms, or results that complicate the
impossible-languages argument for LLMs), the review says so briefly, cites the challenge,
and gives the symbolic camp's response where one exists. A synthesis that hid such
challenges would be misleading and would fail the evidence standards below.

### 4.3 Out of scope

- Consciousness, qualia and the hard problem, except where a symbolic architecture
  (for example the global neuronal workspace as a domain-general broadcast medium) bears
  on RQ6.
- Applied NLP engineering, benchmarks or leaderboards that do not bear on RQ4–RQ5.
- Ethics and policy of AI.

## 5. Evidence standards

### 5.1 Source hierarchy

1. Peer-reviewed reviews and target articles (for example *Behavioral and Brain
   Sciences*, *Trends in Cognitive Sciences*, *Annual Review* series, *Psychological
   Review*).
2. Peer-reviewed behavioural, comparative, neurobiological and lesion experiments.
3. Formal monographs in linguistics, philosophy of mind and cognitive architecture
   (for example Fodor 1975; Marr 1982; Marcus 2001; Gallistel & King 2009; Carey 2009).
4. Peer-reviewed machine-learning and computational-linguistics papers (NeurIPS, ICML,
   ICLR, ACL, EMNLP, NAACL, TACL, JMLR) for RQ4–RQ5.
5. Preprints: allowed only when landmark or recent and clearly marked `preprint`.
6. Non-peer-reviewed material (op-eds, blogs, talks): only when historically important,
   always marked `non-peer-reviewed`, never used as sole support for an empirical claim.

### 5.2 Marr levels

Every substantive claim is tagged with the level it concerns (see `docs/01_protocol.md`):
`[Marr:C]` computational (what is computed and why), `[Marr:A]` algorithmic or
representational (which representations and procedures), `[Marr:I]` implementational
(physical realisation). Claims that cross levels say which inference links them.

### 5.3 Citation integrity

No citation enters a review chapter or report unless its bibliographic record has been
verified against an authoritative source (publisher, Crossref, OpenAlex, PubMed, arXiv,
library catalogue) and the claim it supports has been checked against the source's
abstract or text. Unverifiable sources are marked and kept out of the synthesis. See the
protocol. Under [ADR-0005](decisions/ADR-0005-semantics-and-harness-mission.md),
unverified sources inside `semantics/` are not merged into `bibliography/references.bib`;
semantics-area research verification records are stored separately in
`semantics/research/verification/`.

## 6. Deliverables

| Deliverable | Location |
|-------------|----------|
| Per-subtopic research notes | `research_notes/Symbolic cognition across minds and machines/` |
| Citation verification records | `bibliography/verification/` |
| Verified bibliography (BibTeX) | `bibliography/references.bib` |
| Evidence matrix of landmark paradigms | `bibliography/evidence_matrix.md` |
| Literature-review chapters | `review/` |
| Integrated theoretical synthesis | `reports/Symbolic cognition across minds and machines.md` |
| Research agenda (open questions) | `agenda/research_agenda.md` |
| Glossary | `docs/02_glossary.md` |
| Versioned Claude Fable Semantics (CFS) baseline | `semantics/claude_fable_semantics.md` |
| Harness & CFS-strengthening research (+ verification records) | `semantics/research/`, `semantics/research/verification/` |
| Audits of semantics fidelity, citations/tools & repo crosswalk | `semantics/audit/` |
| Audited build proposals & formal specifications | `semantics/spec/` |
