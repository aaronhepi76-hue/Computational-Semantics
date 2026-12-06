---
title: "Audit 01: does the harness document represent the Claude Fable Semantics faithfully?"
created: 2026-12-05
method: LLM-assisted audit (close reading of both inputs, section by section; no external sources consulted)
sources:
  - semantics/claude_fable_semantics.md (user-supplied revision; original at /home/antigravity/revisionTF.md)
  - semantics/research/symbolic_languages_for_fable_harness.md (Google Doc "Symbolic Languages for Fable Harness", Drive ID 1jP7d7n9f3r33lufkXTYuchChX1rXrqt8UCGQaDlKu9g)
scope: fidelity of the document's statements about the semantics only; citation existence and tool-capability claims are covered by audit 02
status: verified
---

# Audit 01: fidelity of the harness document to the semantics

## Scope and method

The harness document ("the doc") states what the Claude Fable Semantics ("the semantics",
"CFS") requires of a harness. It does this in "Formal Computational Requirements of the
Semantics" (§§1–5), in the comparative and neural-interfacing sections where it maps
tools onto CFS constructs, in "Reference Harness Stacks and Execution Blueprint", and in
the "End-to-End Execution Trace on the Two-Layer Occlusion Episode". Each statement was
checked against the text of the semantics, cited by Part and section heading. Citation
existence, version numbers, benchmark figures and claims about what a tool can do are
**not** assessed here; they belong to audit 02. Where the doc derives a lemma of its own
(for example the singleton and selector reductions in §3), the derivation was checked
against the definitions it relies on.

Grades:

- **critical**: the doc misstates or omits something the semantics makes load-bearing (an
  Account condition, provenance, a creativity attribution), so a harness built from the doc
  would return verdicts the semantics forbids;
- **major**: a misstatement, misattribution or omission that would make a component of the
  harness compute the wrong relation, or would credit the harness with something the
  semantics says it cannot establish;
- **minor**: imprecision, invented labels, unstated assumptions, or local errors with
  limited effect.

## Verdict in brief

The doc reproduces the **organization layer** (Part II) and **component fidelity** (F1,
Part V) accurately, including the reason fidelity must range over every grouping. Its
reading of support and interference (Part VI) is correct, and its numbers for
Derivations 9 and 10 match the semantics. It does not represent the semantics as a whole.
It treats CFS as a fidelity-checking problem and leaves out what the semantics calls its
centre: the **provenance** of transports and contracts (selected, constructed, induced,
declared, accidental), with ownership and construction witnesses, on which every
creativity attribution rests. It omits three of the five conditions of Account, it never
states the two primitives Θ and 𝒩, and it never mentions Part XV. Its showcase trace
ends by "certifying" (EK). Derivation 10 makes (EK) conditional on facts about physical
history that no solver run over the model can supply. Several tool-to-construct mappings
also compute a different relation from the one the semantics defines. Kinds are mapped
to wiring-diagram automorphisms, admitted edits to graph rewrites, and Derivation 11 to
operadic gluing.

Totals: 3 critical, 12 major, 15 minor.

## What the doc gets right

These statements were checked and found faithful. They need no change, apart from the
qualifications given in the findings below.

| Doc location | Statement | Semantics |
|---|---|---|
| §1 | `D = (V, (X_v), J, B, A, L)`, nonempty domains, relations `L_j(a,b)` on footprints, no input/output assignment; (O) as the limit of the component relations; solution presheaf over subnetworks; cyclic constraints, several solutions, and empty solution sets under an edit all admitted | Part II, "Organizations" |
| §1 | Direction is not intrinsic: `s = h cot θ` example; roles derived from admitted edits | Part II, "Roles are derived"; Part VII, "Production and direction" |
| §2 | Partial associative composition with identity; `Repl(a)`; unreplaced components keep `L_j(1,b)`; setting a port replaces the assigning component rather than adding an equation | Part II, "Organizations" |
| §2 | Declared kinds are eliminated in favour of edit-signatures (K) | Part II, "Kinds are edit-signatures"; Derivation 1 |
| §3 | (F1) stated exactly, over every nonempty `U ⊆ Γ` and every `(a,b) ∈ C`; singletons plus the whole are insufficient, by the three-component example; the failure breaks composition | Part V, "Component fidelity", "Why fidelity ranges over every grouping"; Derivation 11, Consequence |
| §3 | Forward inclusion follows from singleton (F1) because each `π_w` reads only ports exposed by every anchor whose component has `w`. Our check: valid, under the qualification in finding m10 | Part IV, "Transports"; Part V |
| §4 | (S) assumes no upward closure; interference example; `∅ ∉ S` follows from non-circular dependence (correct: no nonempty block of `∅` can be removed) | Part VI |
| §4 | (K3) "nothing narrower"; receipts over evidence leaves; independent source-reliability leaves for received claims | Part IX, "What a test refutes", "Receipts" |
| §5 | Grain, boundary, continuity and contract are declared indices, not predicates; `(C, 𝒬)` frozen within an assessment, a new contract constructed with provenance across an episode | Part 0; Part III; Part XIV, "Indices, not primitives"; Derivation 7 |
| Neural section | Derivation 9: parallel and priority OR-wiring agree on every input and are separated by holding `u_1 = 0` | Derivation 9 |
| Trace intro | Derivation 10 is a "relative-consistency witness" | Derivation 10, last paragraph |
| Trace, steps 3–4, 6 | Occupancy sequences `{1,5},{5},{3,5}` and `{1,5},{5},{5}`; sensory contract (baseline, occlusion, swap) leaves the rival unseparated and non-circular dependence failing; displacing thing 1 separates the rival; the rival keeps `τ` unchanged (otherwise it is a recoding) | Derivation 10 |

The doc does **not** introduce a "really explains" or "is a cause" predicate, and it adds
no anchoring condition. On those two prohibitions (Part 0; Part V, "Why there is no
anchoring condition"; Derivation 6) it is clean. Words such as "genuine explanatory
deployment" and "genuinely New" are rhetorical and are not used as predicates.

## Findings

### Critical

**C1. Provenance is absent from the formal requirements and the blueprint, so the
harness cannot make the distinction the semantics is built on.**
*Doc:* §§1–5; "Reference Harness Stacks" table; Stack A and archetype 3 named
"(CreateEK)"; trace steps 3 and 5. *Semantics:* Part 0, "What this document claims"
("Creativity lives in construction … a claim about creativity cannot rest on [declaration]");
Part I, "Two provenances, not one"; Part III, "Contracts have provenance"; Part IV,
"Provenance" (clauses read in order: Selected, Constructed, Induced, Declared,
Accidental), "Targets and directed provenance"; Part X, "Construction", "Ownership";
Part XV, Attack D.
None of the doc's formal requirements or stack rows represents `Sel / Con / Ind / Dec /
Acc`, the population `𝒯`, variation `μ`, history `H`, retention condition `ρ`, the
construction witness, `Dir(t,c,D)`, the provenance `ρ_p` of a contract, or ownership under
a declared boundary. `Sel(t_0; …)` appears once in the trace as a label. Three
consequences follow.
(i) Organizations and transports written into the harness by a person, or by an LLM
outside the declared boundary, are *declared* or are outside contributions (Part IV,
"Declared"; Part X, "Ownership": "work supplied from outside that boundary … remains an
outside contribution"). No creativity claim may rest on them.
(ii) A generate-and-filter loop that keeps the candidates that pass a solver can meet the
**Selected** clause, which is read first ("a learner that retains among candidate
transports by a condition is a selection process, and what it retains is selected";
"a hill-climber … is a population present one member at a time"), unless the history
holds the candidate as a represented target available to a critic. Calling the loop
"conjecture–criticism–repair" does not settle which clause applies.
(iii) Output that an LLM reproduces from its training material may be *relay*, not
reconstruction (Part X, "Construction": relay "when everything the acquired organization
answers factors through the content received"). Relay does not satisfy Build.
*Fix:* add a provenance requirement and a stack row. Represent the five provenance
clauses, applied in order, with their data. Represent construction witnesses (controlled
processes, incoming carriers, bindings constructed, resulting representation), the
declared boundary and resource contract, and the relay-versus-reconstruction test.
Withdraw the label "(CreateEK)" from Stack A and archetype 3.

**C2. Account is reduced to fidelity: (A), non-circular dependence and non-vacuity are
missing from the requirements and from every stack.**
*Doc:* §§1–5 and the stack table (rows: organizations/kinds, F1/F2, support, index
safety). *Semantics:* Part III, "Contracts", "The respect is the query", "Scope, and a
question that can be wrong"; Part V, "Question fidelity", "Non-circular dependence",
"Non-vacuity", (E), "What (E) excludes"; Part XV, Attack A.
Account is the conjunction of five conditions (E). Attack A, sufficiency of all five, is
the semantics' most load-bearing claim. The doc names non-circular dependence only once,
in trace step 6, and defines none of the following:
the question tuple `p = (D, C, b_0, 𝒬, O_p, ρ_p)`; the query `𝒬` with codomain `Y_p`,
which settles what is asked (production, identification, obstruction, rule-status,
purpose-achievement) together with the shape of `C`; (A), which requires
`Ans_{E|Γ}(τ(a),σ(b)) = Ans_p(a,b)` with `𝒬` held fixed; the non-circularity witness (an
edit in `C` that removes or replaces a nonempty block of `Γ`, preserves the other
boundary conditions and does not set the queried port, and changes the answer); and
non-vacuity (`Sol_D(1,b_0) ≠ ∅`, every admitted edit outside `C` excluded by a stated
scope, and a contract of relabelings only failing). Without these, a harness would accept
"p because p" and silently narrowed contracts. Those are the failures Part V lists.
*Fix:* add a §1a "Questions and the five conditions of Account". Add a stack row for
query evaluation, the (A) check, the non-circularity witness search, and the non-vacuity
scope record (the full admitted set `A`, the contract `C`, and a stated reason for each
exclusion).

**C3. Trace step 6 "certifies CreateEK (EK) for S₁". Derivation 10 makes (G), (P) and
(EK) conditional on history facts that the harness cannot establish from the model.**
*Doc:* trace step 6 ("Clingo verifies obligation repair (P) … and certifies CreateEK").
*Semantics:* Derivation 10 ("**If** S₁ was built by an owned subhistory containing a
nontrivial binding construction … and S₁ is not in the prior repertoire, then (G) holds.
**If** it repairs the obligation … then (P) holds"); Part X, "Construction", "Newness",
"Origin", "Ownership"; Part XI, (P) with `ProducedBy` along an active route, (EK);
Part XII, (CT1) for Deploy; Derivation 9.
(EK) needs a creative critical episode, Origin (Attempt ∧ New ∧ Build), an owned
subhistory with a construction witness, Deploy (a representation retained under (CT1)),
`ProducesVia`, Repair with `ProducedBy` along an active route, and the ordering
`ξ ≺ ξ' ⪯ e`, `e_c ⪯ e`. Each of these is a claim about physical history, supplied by Θ
(Part XIV). A logic program over the stipulated model can check the conditional ("given
these history facts, (EK) holds"). It cannot discharge the antecedents. The doc does not
state the declared obligations either (`O`: "possess a deployable account of re-emergence
after occlusion"; `P`: "predict displacements correctly"). Derivation 10 adds that the
episode "is not a claim that any actual infant, animal, or program has been shown to
instantiate it". Unconditional certification contradicts this.
*Fix:* restate step 6 as a conditional check. Supply the obligations as declared inputs,
take the history facts (owned subhistory, binding construction, prior repertoire, active
route, retention) as stipulated inputs that are marked as such, and output "(EK) holds
given these stipulations".

### Major

**M1. The two primitives, and the split between primitives, indices, declared inputs and
derived predicates, are not stated, and 𝒩 is listed as a declared input.**
*Doc:* para. 11 ("definitions … flow strictly upward from the physical module Θ and base
organizations (O)"); §5 ("declared inputs (O, P, 𝒩, …)"). *Semantics:* Part 0, "What is
primitive, what is an index, and what is derived"; Part XIV, "Primitives", "Declared
inputs", "Indices, not primitives", "Dependence order"; Derivation 6.
The semantics has exactly two primitives: Θ (including `Org_ℓ`) and 𝒩. Part XIV lists
declared inputs as "besides the two primitives". The base of the dependence order is (O)
and (Q), both depending on nothing. The doc omits (Q) and never says that the harness's
only external source for `Org_ℓ(o)`, provenance, ownership, active routes and retention is
Θ. As a result, the doc lets tools compute what Θ must supply (see M2), and it lets
stipulated history facts pass as verified ones (see C3).
*Fix:* open the requirements with the primitive/index/input/derived table of Part XIV.
Design the harness so that it has one Θ interface and one 𝒩 interface, and so that every
verdict records which declared inputs it is "given".

**M2. Neural audit: a learned alignment is not `Org_ℓ(o)`, it is not the production
transport, and an aggregate IIA score is the scoring the standard forbids.**
*Doc:* "Auditing Physical Realization and Active Routes in Neural Substrates" (DAS
rotations as "CFS anchors λ(k)" to "CFS ports V_k"; IIA as "contrast classes 𝒦 under
graded standard (FS)"); archetype 3. *Semantics:* Part IV, "Representation is derived"
((R) needs `Prod(o,t)` and `Dir(t,c,D)`; "a declared transport does not make an occurrence
represent anything"; "where the history cannot be recovered, whether o represents is
unknown"; value domains as classes of physical states); Part XII, "System boundary and
continuity" (declared "before the attribution, not chosen after it"); Part XIV, "Declared
inputs" ("rather than choosing the input from the verdict wanted"); Part V, "Fidelity at a
standard".
An alignment optimised after the fact to fit interchange data is at best the auditor's
declared transport, fitted to the verdict. It is not the transport by which `o` was
produced to bear `c`, and it carries no directed provenance. It therefore cannot ground
Rep, Deploy or (EK). (FS) scores **each contrast class separately**, "which is what stops a
rare contrast from being bought with a common one". A single IIA over all swaps is the
aggregate that Part V warns against.
*Fix:* present intervention tools as tests of fidelity at stated pairs, run under a grain
and boundary declared in advance. Report errors per contrast class against a declared
`(w, 𝒦, ε)`. State that representation claims additionally need production and
directed-provenance facts from Θ.

**M3. Kinds are not wiring-diagram automorphism classes.**
*Doc:* §2 ("reduces to colored hypergraph and relational isomorphism"); comparative
section (CSetAutomorphisms "directly computing Kind isomorphism classes (K)"); trace
step 6. *Semantics:* Part II, "Kinds are edit-signatures"; Derivation 1.
Two components are of one kind across a **correspondence** `α : C → C'`. The
correspondence must be one-to-one, act separately on edits and boundaries, preserve the
identity edit, respect composition and send port-setting edits to port-setting edits.
There must also be a footprint bijection `f` with value translations such that
replacement matches, port-setting matches, and `f[L_j(a,b)] = L_{j'}(α(a,b))` for every
`(a,b) ∈ C`. The relation therefore depends on the relation **contents** at every
contract pair and on the composition structure of `C`, not on the shape of the wiring.
Canonical labelling of the wiring diagram finds symmetries of the wiring. Components in
symmetric positions can differ in signature, and if components carry name attributes
(for example "thing1"), the labels would block or create symmetries. That would give
labels exactly the discriminating role Part 0, grievance 1, and Attack C deny them.
*Fix:* define the kind check over signatures. Search for `α` over the contract's
edit/boundary structure and for `f` over footprints, and check equality of relations
pairwise. Strip names before any symmetry computation. Graph canonical labelling may
serve only as a pre-filter.

**M4. Admitted edits are not graph rewrites. The UWD mapping drops `B`, `A`, `L(a,b)` and
composition.**
*Doc:* §2 ("rewritable graphs … Double-Pushout (DPO) rewriting"); comparative section
(SchUWD "matching CFS Part II verbatim"; AlgebraicRewriting "an exact categorical engine
for surgical component replacement"); trace step 2. *Semantics:* Part II,
"Organizations" ("a deleted component imposes the full relation on its ports"; `L_j(a,b)`
supplied for each `j`, edit and boundary); Part II, "Kinds are edit-signatures"
(`sig_C(j)` presupposes that `j` persists across the contract); Part VI (organization
edits `υ ∈ 𝒱` yield new candidates); Part VII, "Explanations that remove structure"
(the rival is anchored to zeroed couplings, "not to a deleted subnetwork").
In the semantics, `V`, `J` and the footprints stay fixed across admitted edits. An edit
replaces relations, and deletion is the full relation. A rewrite that removes a box or a
port changes the organization. That is an organization edit, or a new candidate, not an
admitted edit, and it leaves `sig_C(j)` undefined. A wiring diagram, moreover, carries
only `V`, `J` and the footprints. It does not carry the edit- and boundary-indexed
relation family, `Repl`, or partial composition of edits.
*Fix:* encode an organization as fixed wiring plus a table from `(j, a, b)` to a relation,
with `Repl(a)` and partial composition of edits. Use structural rewriting only for
organization edits `υ` and for constructing new candidates.

**M5. (New) is reduced to an isomorphism check. `RepSet_{<e}` is derived from Deploy, and
`≡_ℓ` is narrower than equational saturation or univalence.**
*Doc:* §2; comparative section (egglog "ideal engine for … Recoding Equivalence (≡_ℓ) to
check whether a candidate organization is genuinely New"; Cubical Agda); trace step 5
("confirm S₁ ≢ S₀ against RepSet_{<e}"). *Semantics:* Part X, "Deployment", "Newness"
(New "is assessed at the grain of the content … at the grain of the carrier it is a new
organization"); Part VIII, "Recoding" ("Preserving content is not preserving
tractability"); Derivation 8 ("does not apply to coarsenings, changed boundaries, or lost
event identities"); Part XIV, "Dependence order" ((New) depends on Deploy and `≡_ℓ`).
`RepSet_{<e}` is the union of the deployable contents at every state before `e`. It
follows from (R) and (CT1) over the system's history, so it is not a given list. Testing
`S₁` against `S₀` alone does not establish (New). `≡_ℓ` is a structure-preserving,
invertible recoding at grain `ℓ`. Saturation under rewrite rules identifies whatever the
rules equate, and that can include coarsenings. Univalence identifies all equivalent
presentations, which erases the carrier-grain distinctions under which a new notation can
satisfy (G).
*Fix:* compute `RepSet_{<e}` from Deploy facts (stipulated or supplied by Θ). Restrict
the equivalence engine to invertible, structure-preserving recodings at a stated grain.
Keep carrier-grain organizations distinct from content-grain equivalence.

**M6. (RC) is treated as an architectural requirement on the harness, and reflective
rewriting as its realization. Part XIII says such rewriting supplies depth and "nothing
about criticism".**
*Doc:* para. 3 and para. 11 ("Part XIII's operative return requires Plane 4's
meta-scrutiny to rewrite contracts …"); §5; "Reflective Rewriting and Homoiconic
Meta-Languages" (Maude META-LEVEL and Racket give "the cleanest native semantics" for
RC); Stack C. *Semantics:* Part I, "Recursive scrutiny with operative return"; Part XIII,
"Scrutinizability", "Recursive capacity" ("a processor that can read and rewrite its own
stored programs supplies the depth, given memory, and nothing about criticism"),
"Universality" ("a finite performance record does not establish it"); Part XIV,
"Membership" (RC defines the recursive class).
(RC) is a membership condition on a *modelled system*. It quantifies over every finite
chain length, needs an **owned** enabling continuation, and needs criticism together with
operative return. A harness that evaluates whether a system meets (RC) does not need (RC)
itself. A harness that claims (RC) for itself needs ownership under a declared boundary
and criticism that bears (K1), not just module reflection. No finite run establishes the
universal quantifier.
*Fix:* separate "the harness can represent and check (RC) claims" from "the harness is a
system in the recursive class". Drop the claim that reflection realizes (RC). Present
RC verdicts as conditional on owned continuations, not as certified by finite tests.

**M7. Trace step 4 turns the selection-response failure into a "Bearing-valid criticism
(K1)", and it drops the caveat that selection could repair a richer population.**
*Doc:* trace step 4. *Semantics:* Derivation 10, "Selection" paragraph ("this is
Derivation 3's qualification seen from the other side … A population whose variation
could add a component carrying a thing through occlusion could be repaired by selection;
what the construction response below adds is not structure as such but a represented
target open to criticism"); Part IV, "Provenance" ("a selected transport has no
represented target and no criticism in its history"); Part IV, "Expectation, surprise,
violation" (selection versus construction responses); Part IX, (K1).
In Derivation 10 the structural failure belongs to the **selection** response. It is a
fact about a population restricted to occupancy-only predictors, and Derivation 10
attaches no criticism to it. (K1) needs a criticism with target, defect, grounds and
connection, and an account of the defect that meets all five conditions of Account. An
UNSAT core over predictors is neither. Leaving out the caveat suggests that construction
is needed because selection cannot add structure. The semantics says the opposite.
*Fix:* label step 4 as the selection response and add the caveat. If a criticism is to
be modelled, give `κ`, `p_δ` and `𝓔_κ`, and check Account for it.

**M8. Trace step 5: the selector query certifies (F1) only, not (F2). The step also adds
a component and skips the construction witness.**
*Doc:* trace step 5 ("returning UNSAT to certify exact (F1) and (F2) fidelity";
`Γ = {k₁, k₂, k_sens}`). *Semantics:* Part V, "Global fidelity" ("(F2) checks the whole
target, including any part of it that no component is anchored to"; it also requires
`τ(1) = 1` and `τ(a₂a₁) = τ(a₂)τ(a₁)`); Derivation 10 (S₁ has one persistence component
per thing, each anchored to that thing's continuity subnetwork); Part IV, "Constructed";
Part X, "Construction".
(F2) is a separate check, `π[Sol_D] = Sol_{E|Γ}`, together with the homomorphism
conditions on `τ`. The doc never states those conditions anywhere. Derivation 10 does
not mention `k_sens`. If a sensory component is needed for the occupancy query, it is an
addition, and its anchor must be stated. The "3 + 1 invocations" count holds per contract
pair, not for the whole contract. The step checks no construction witness, although (G)
and (EK) depend on one.
*Fix:* add a separate (F2) check and checks on `τ`. Mark `k_sens` as an addition with
`λ(k_sens)` stated. Give counts per pair. Add the witness check, or mark it as
stipulated.

**M9. Index discipline: type indexing records a change of contract, but it does not
enforce non-vacuity or the timing of normal conditions.**
*Doc:* archetype 1 ("turn silent contract narrowing … into a compile-time type error");
§5 (Account indexed over `(D, C, Q, ℓ, β)`); stack row "Index Safety", where Stack A
lists only neural tracing tools. *Semantics:* Part III, "Scope, and a question that can be
wrong" ("a narrowing adopted after a failure is a new claim at a new index"; normal
conditions "fixed before any failure"); Part V, "Non-vacuity"; Derivation 7
("goalpost-moving is … changing the index without recording the change"); Part V and
Part XI (the (EK) scope is "the contract fixed at e_c").
A narrowed contract is not a type error. It is a legitimate new claim at a new index.
What the semantics forbids is unrecorded conflation. Indexing types by `C` captures that.
Two further requirements need records that types do not provide: the stated scope for
every admitted edit outside `C` (non-vacuity, evaluated even when nothing has failed),
and *when* a scope or normal condition was fixed relative to failures. The doc's index
also omits `b_0`, `O_p`, `ρ_p`, continuity `Ω` and any declared standard. Stack A has no
index-safety mechanism at all.
*Fix:* index Account by `(E, p, t, Γ)` with the full `p`, plus `ℓ, β, Ω` and the standard.
Keep a time-stamped scope ledger. Give Stack A an index-safety component.

**M10. Part XV is missing: the semantics is presented as "axioms" to be implemented, not
as a conjecture with stated defeaters.**
*Doc:* para. 10 ("exact mathematical reductions of the CFS axioms"); §4 ("CFS's Finite
Monotone Theorem and Block Theorem establish …"); no mention of Part XV anywhere.
*Semantics:* Part 0, "What this document claims" (the "constitutive conjecture") and
"Where to attack this"; Part XV, Attacks A–E and "A mathematical error".
The semantics calls itself a conjecture and names what would refute it: candidates that
meet (E) and explain nothing, explanations no transport preserves, labels that do
explanatory work, the collapse of construction into selection, and the trivialisation of
question-finding. It lists its theorems as open to counterexample. A faithful harness
should help stage these tests. It should search for Attack A candidates, test whether a
label separates candidates that no admitted change separates (Attack C), and model-check
the finite monotone theorem, the block theorem, (I2), (I3), (O1), (T2), (CT2), (FC) and
Derivations 1–3 and 11 on small instances. It should not treat them as trusted
primitives.
*Fix:* replace "axioms" with "definitions and conjectured characterization". Add a
"refutation workbench" requirement mapped to Attacks A–E.

**M11. Derivation 11 is misattributed to operadic composition, and anchors are conflated
with system interfaces.**
*Doc:* comparative section ("operadic composition (oapply …) hierarchically plugs
subnetworks via cospan pushouts (Derivation 11)"; DOTS "closely mirroring CFS anchors
λ(k) and exposed ports ∂λ(k)"). *Semantics:* Part IV, "Transports", "Composition";
Derivation 11.
Derivation 11 composes **transports** along a chain of models, `t : D → E` followed by
`t' : E|Γ → F`. Its anchors are `λ(λ'(m))`, and it concludes that faithful transports
form a category. It is not about gluing subsystems into a larger organization. An anchor
`λ(k)` is part of a transport, mapping a model component to a subnetwork of the target.
Its exposed ports must include **every** port it shares with the rest of `D` ("so no tie
to the rest of D bypasses them"). A system interface in a composition formalism is a
different object, and the doc never states the exposure-completeness requirement.
Derivation 11 also adds that "being an account does not follow automatically" from
composed fidelity. The doc omits that point.
*Fix:* map Derivation 11 onto composition of transport records (`π'π`, `τ'τ`, `σ'σ`,
`λ∘λ'`). Enforce exposure completeness. Keep gluing of organizations as a separate
modelling convenience.

**M12. Trace step 2 claims role facts that do not follow on the stipulated contract.**
*Doc:* trace step 2 ("Comparing projected solutions confirms occ[2] is downstream of
p1[0] and v1[1]"). *Semantics:* Part II, "Roles are derived" (downstream needs **both**
an edit setting `u` that moves `w`, **and** an edit in `C` that sets `w` without setting
`u` and leaves `u`'s values unchanged); Derivation 10 (the edits are displacement,
velocity setting, occlusion, swap and their compositions).
The stipulated contract contains no edit that sets an occupancy port alone. Occlusion
changes the reporting relation and does not set `occ[2]`. The second clause of
"downstream" therefore fails, and the claim does not follow without an added
occupancy-setting edit. Derivation 10 makes no role claims. The doc's measurement-signature
reading of the sensory component under occlusion is consistent with Part II.
*Fix:* drop the downstream claim, or add an occupancy-setting edit to the contract and
say that it has been added.

### Minor

**m1. The roles summary is imprecise.** *Doc* §1 derives all four roles "by checking
whether port-setting edits in C move projected solutions asymmetrically". *Semantics*
(Part II, "Roles are derived"): **input** is defined under `A` by the existence of an
edit that sets the port alone, with no comparison of solutions. **Observation** needs an
edit that alters the reporting relation, which is not a port-setting edit. The masking
rule carries a proviso: the compared edits must leave the masking port's values
unchanged. *Fix:* state each role's definition separately.

**m2. Finiteness is assumed without being flagged.** §1 calls (O) a "finite categorical
limit", and §§3–5 enumerate pairs. The semantics allows infinite `J` (Part VI,
"Infinitary support"), port values that are "paths, functions, fields, proofs or
histories" (Part II), and countable contracts (Part V, "Fidelity at a standard"). *Fix:*
state the fragment the harness covers (finite `J`, finite `C`, decidable domains), and
treat other cases as out of scope or as handled by declared standards.

**m3. The theorem hypotheses are incomplete.** §4 invokes the finite monotone theorem and
the block theorem "when S is upward-closed". Both also need `Γ` finite and `Γ ∈ S`
(Part VI). Upward closure must itself be checked before monotone dualization is used.

**m4. RetReal and (CT2) are misstated.** §5: retention is characterized "via the greatest
post-fixed point of Φ". The semantics (Part XII, "Retention fixed point") says that
`RetReal(Π,T,𝒞;χ)` holds exactly when `𝒞 ⊆ Φ(𝒞)`, so `𝒞` is post-fixed, and that the
union of post-fixed sets is the greatest fixed point. For finite state spaces this is a
direct check. Coinductive machinery is an option, not a requirement.

**m5. Some constructs and labels are invented and attributed to CFS.** "Four planes",
"CFS Plane 2", "Plane 4", "seven formal axes", "CFS axioms", "CFS-IR", "Duhem–Quine
Conjunctive Refutation" for (K3), "Organizations (O)" (the tag (O) names the set of
compatible valuations), "(K2)–(K3) receipts" (receipts are a separate construct in
Part IX). *Fix:* mark the harness's own architecture as such, and use the semantics' own
tags and headings.

**m6. Trace step 1 uses "modulo-6 trajectories".** Derivation 10 stipulates "a line of six
cells", not a ring. Wraparound is an addition and can change outcomes under displacement
or velocity edits. *Fix:* model a bounded line, and state what happens at the ends, or
flag the ring as a choice.

**m7. Trace step 3 conflates violation with a mismatched expectation, and treats a
stipulated provenance as checked.** A violation is a fidelity failure at the pair
(Part IV, "Expectation, surprise, violation"). Surprise needs that failure at a pair
outside `H` *and* a selected or selected-induced transport. Clingo can check that
`(a,b) ∈ C \ H₀`. That the transport is selected is stipulated by Derivation 10, and the
trace should say so.

**m8. Trace step 6 has two smaller issues.** (i) It cites Derivation 7 for the
two-contract comparison, whereas the semantics uses Derivation 2 there. Derivation 7 is
compatible, but it concerns a contract replaced inside an episode. (ii) It reads "k₁ and
k₂ share one derived 'object' kind" off their mutual kind identity. In the semantics,
being objects comes from Derivation 1, since each persistence component has its anchor's
(a thing's continuity) signature, while k₁ ~ k₂ is a separate fact. The doc's claim that
(F1) fails for the rival, as well as (F2), is a valid extra inference (the rival's k₁ is
anchored to thing 2's continuity, which displacing thing 1 does not move). The semantics
states only (F2). The doc omits the moral: "identity, at that grain, is exhausted by
trajectory".

**m9. The ATMS correspondence is overstated.** §4 says Part IX "corresponds directly" to
an ATMS. Receipts carry constraints an ATMS does not impose by default (Part IX,
"Receipts"). For and against receipts are held separately, and "missing evidence stays
missing". Records reconstructed from the claim, and supports generated from the
conclusion, are not receipts. Test receipts and derivation receipts cover different
scopes and "neither stands in for the other". `Lic`, `Scope` and `Live` in (K2) are not
defined in the semantics, and the harness must take them as supplied.

**m10. The §3 reductions carry unstated assumptions and one unproved claim.** The
singleton-to-subset lemma is valid when `E|U` is the join of `L_k` for `k ∈ U`. The
semantics allows "any declared background held fixed" in `E|Γ` and `E|W` (Parts V and
VI). If background constraints apply, forward inclusion does not follow from singletons
alone. The selector-folded query is a correct refutation of backward inclusion, one
query per contract pair. The tree-decomposition claim ("whenever π_w is injective on
separator ports, local bag fidelity implies global subset fidelity") is asserted without
proof and is not in the semantics. *Fix:* state the background assumption, label the
reductions as harness lemmas with proofs, and mark the treewidth claim as a conjecture.

**m11. Part VII is scarcely represented.** Identification (I1)–(I4), obstruction (O1)
and eliminative explanation (zeroed couplings, not deletion) each shape the query
language and the encoding of edits. Omissions need a declared restriction to expected
actions (Part VII, "Omissions"; Part XIV). The doc cites Part VII only for the shadow
example and for "formal mathematical explanations".

**m12. Part VI is incomplete.** `Boundary` (D), hard-to-vary `Pres(F)`, and the rule that
"the supports assessed are the ones actually written" are not mentioned. The doc maps
Soufflé's single proof tree onto Part VI's "redundant routes", but redundant routes are
supports, not derivation trees.

**m13. Reason use is under-specified.** The neural section keeps the "holding grounds
fixed, edit the represented bearing" test. It omits the structural-map conditions
(preserving role bindings, recodings sent to the same transition, content changes sent to
the changes the operative rule specifies) and the requirement that a reason produced
after a response "reports on" it and is not used by it (Part IX, "Reason use").

**m14. Part IV beyond provenance is absent.** Targets, couplings `κ`, tracking, accuracy,
designed error, malfunction, limit and normal conditions (Part IV, "Targets and directed
provenance", "Representation is derived") have no place in the requirements, although
(R), Deploy and Surprise depend on them. This is partly covered by C1 and M1.

**m15. Time-indexed fidelity under feedback is missing.** Part XII, "Selection in the
physical module", says that when the target responds to the system's outputs (an
adversary, a market, a corpus containing the system's outputs), fidelity claims carry a
time index. This bears directly on an LLM-in-the-loop harness, and the doc does not
mention it.

## Trace against Derivation 10, step by step

| Doc step | Matches Derivation 10 | Departs from it | Findings |
|---|---|---|---|
| 1 Encode P | Six cells, two things, three observations, continuity components, occupancy readout, no role tags | "Modulo-6" ring; DPO/graph encoding of edits | m6, M4 |
| 2 Edits and roles | Edit list (displace, set velocity, occlude, swap, compositions); measurement signature of the sensory component | "Downstream" claim not derivable; edits as graph rewrites | M12, M4 |
| 3 Surprise | S₀ predicts occupancy from occupancy; `H₀` without occlusions; `{1,5},{5},{3,5}`; violation at re-emergence; Derivation 4 | Violation read as a mismatched expectation; selected provenance stipulated, not checked | m7, C1 |
| 4 Structural failure | Both extended changes and sequences; no occupancy-only rule fits both; Derivation 3 qualification | Recast as (K1) criticism; caveat about repair by a richer population omitted | M7 |
| 5 Construct S₁ | Persistence components anchored to the continuity subnetworks | `k_sens` added; (F2) not separately checked; (New) only against S₀; no construction witness | M8, M5, C1 |
| 6 Kinds and rival | k₁ ~ k₂ via the edit-exchanging correspondence; rival with unchanged `τ`; sensory contract: agreement, non-circularity fails; extended contract: displacement separates | Kinds via graph automorphism; "object" kind conflated; Derivation 7 for Derivation 2; (EK) certified unconditionally | M3, m8, C3 |

## Prioritized fixes for the doc

1. **Add provenance as a first-class requirement** (C1): the five clauses in order with
   their data, construction witnesses, ownership under a declared boundary, the
   relay/reconstruction test, and contract provenance `ρ_p`. Remove "(CreateEK)" as a
   label for any stack or archetype.
2. **Restore all five conditions of Account** (C2): the question tuple and query
   language, (A), the non-circularity witness search, and non-vacuity with a stated-scope
   ledger, each with a row in the stack table.
3. **Rewrite trace step 6 as a conditional (EK) check** (C3). Supply the declared
   obligations `O` and `P`, mark history facts as stipulated, and keep the doc's own
   "relative-consistency witness" framing.
4. **State the two primitives and the dependence order** (M1). Route `Org_ℓ`, provenance,
   ownership, active routes and retention through one Θ interface, and 𝒩 through a
   separate input.
5. **Correct the computed relations**: kinds as signature correspondences (M3); admitted
   edits as relation replacement over fixed wiring (M4); (New) against a derived
   `RepSet_{<e}` with invertible, grain-bound recoding (M5); Derivation 11 as composition
   of transports with exposure completeness (M11).
6. **Fix the trace's local errors**: steps 4 and 5 (M7, M8), step 2's role claim (M12),
   and step 1's ring (m6). Separate the (F2) and `τ` homomorphism checks everywhere.
7. **Reframe the neural audit** (M2): grain and boundary declared in advance,
   per-contrast-class error against a declared standard, and no Rep or Deploy claim
   without production and directedness facts.
8. **Separate checking (RC) from having (RC)** (M6). Drop the claim that reflection
   realizes RC.
9. **Specify the full index and scope record** (M9), including timing relative to
   failures, and give Stack A an index-safety component.
10. **Add Part XV**: a refutation workbench for Attacks A–E and small-instance checks of
    the listed theorems. Stop calling the definitions "axioms" (M10).
11. Clean up the minor items m1–m15: the roles definitions, finiteness scope, theorem
    hypotheses, (CT2) wording, invented labels, the receipts constraints, the §3
    assumptions and the treewidth conjecture, Part VI and VII coverage, reason use,
    Part IV tracking concepts, and time-indexed fidelity.
