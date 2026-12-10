---
title: "Revision stock-take 03: the notation probe and the interface research"
created: 2026-12-10
status: draft
method: "LLM-assisted. One reader, not independently checked. Read the baseline in full, the probe protocol, the probe report, its encoding notes and generated excerpts, the probe README except sections 10 to 13.5, the generated tables by comparison with the report, the interface design record, audits 01 and 02 of 2026-12-09, the feasibility scoping of 2026-12-10, and ledger items A4, A9 and C8 with the ledger's summary table and section 7; the raw JSON Lines files, the probe scripts and audit 03 of 2026-12-09 were not read."
baseline: "semantics/claude_fable_semantics.md (not edited)"
sources:
  - semantics/claude_fable_semantics.md
  - docs/superpowers/plans/2026-12-09-notation-probe.md
  - docs/superpowers/spikes/2026-12-09-notation-probe/report.md
  - docs/superpowers/spikes/2026-12-09-notation-probe/README.md
  - docs/superpowers/spikes/2026-12-09-notation-probe/data/report_tables.md
  - docs/superpowers/spikes/2026-12-09-notation-probe/data/report_excerpts.md
  - docs/superpowers/spikes/2026-12-09-notation-probe/data/encoding_notes.md
  - .superpowers/audit/2026-12-09-interface-research/00_design_so_far.md
  - .superpowers/audit/2026-12-09-interface-research/01_interface_research_audit.md
  - .superpowers/audit/2026-12-09-interface-research/02_solver_witness_research_audit.md
  - .superpowers/audit/2026-12-10-feasibility/01_scoping.md
  - semantics/spec/04_decision_brief.md
layer: semantics (audit; revision stock-take; see ADR-0005)
---

# Revision stock-take 03: the notation probe and the interface research

Nothing in this file edits the baseline, a spec, the kernel or the tests, and nothing in it is approved.

## 1. What was read, and what was not

Terms used below. The baseline is `semantics/claude_fable_semantics.md`; line N means a line of it. The probe is the notation probe of 2026-12-09: twelve language models, three questions, three prompt variants and three samples per cell, 324 responses in all (protocol, lines 34 to 72; report §1). The three questions carry placeholders: why a method X works for system A and not B (Q1), why a method fails only on an interval [a, b] (Q2), and whether a philosophy X of causality is consistent with a hypothesis Y of free will (Q3). The variants are F (free: write the problem formally), S (structured: state parts, connections, behaviours, fair-test changes, what is asked and a candidate explanation) and G (S plus a paragraph asking that missing items be marked open and that up to three readings be given). The judges are two language models that coded each response against a rubric of 17 codes; the hand audit is one LLM-assisted coder's blind coding of 30 responses, which decided which codes are reported (README §14.7). The IR is the kernel's internal model format. An encoding is one of six responses written by hand into the IR and run through the kernel's account check (README §15). The design record is `.superpowers/audit/2026-12-09-interface-research/00_design_so_far.md`; audit 01 and audit 02 are the two audits in that folder; the scoping is `.superpowers/audit/2026-12-10-feasibility/01_scoping.md`. The ledger is `semantics/spec/04_decision_brief.md`.

I read the baseline in full; the probe protocol, report, encoding notes and excerpts in full; the probe README sections 1 to 9.4 and 13.6 to 16; the generated tables file only by its markers, since the README (§16) says a script checked it equal to the report's tables; the design record, audits 01 and 02, the scoping, and ledger items A4, A9 and C8 with the summary table and section 7.

I did not open the raw JSON Lines files, the probe scripts, README sections 10 to 13.5 (cost and integrity tables), or audit 03 of 2026-12-09 (`03_fitness_of_built_tool.md`), which was not assigned. Audits 06 and 07 of `semantics/audit/`, on which ledger item C8 rests, I know only through the ledger.

## 2. What it shows

**PI-1. Almost every response was a formal statement with named parts and a stated question.** Both judges coded about 98 to 99 per cent of the 321 non-cut-off responses as a formal statement (R1), as naming parts (R3a) and as saying what is asked (R3f) (report §3.2, Table DOM-excl). Strength: these codes were dominated by one value, so the hand audit allows them only as description and not as codes that tell responses apart (README §14.7).

**PI-2. Changes and tests appeared almost only when the prompt asked for them.** Both judges found changes or interventions (R3d) in 19 of 105 F responses against 106 of 108 S and 103 of 108 G responses, and a list of tests (R3e) in 1 of 105 F responses against 98 of 108 S and 103 of 108 G (report §3.2, Tables R3d-excl and R3e-excl). No F response qualified for encoding (Table E-pool). Strength: R3d and R3e are two of the four codes that passed the hand audit (kappa at least 0.60 for every pairing; README §14.7). The report poses the contrast only as a question (report §7).

**PI-3. Unprompted, a response gave one reading; asked, it gave two or three, and they differed in structure.** Under F both judges counted one reading in 83 of 105 responses; under G, two or three in 106 of 108. Where there were several readings, the judges classed the difference as structural in 129 of 321 responses and as wording-only in none (report §3.4, Tables R5-excl and R5d-excl). Strength: R5 and R5d passed the hand audit, but the report itself says that two or three readings under G is compliance with the prompt, not a discovery.

**PI-4. The probe did not measure whether models kept unstated items as parameters or marked them open, nor any effect of the guard paragraph.** The judges agreed with each other only at kappa 0.305 on R4, and their counts diverged (parameters 273 against 192; open 33 against 115) (report §3.3, Table NR-excl; README §14.5). The count of invented specifics stated as fact (R4n) was zero in 319 of 321 responses for judge 1 and 318 for judge 2, and neither judge coded any response as filling a placeholder with a fact. Strength: R4 failed the audit; R4n is dominant-valued and descriptive only.

**PI-5. In the six best-specified responses, part behaviour was almost entirely missing.** Of 43 parts across the six encodings, 38 carry no stated behaviour; only five behaviours could be stated at all, one each in five readings, all one-line equivalences or threshold rules and none a table; where a response said a part was replaced, it seldom said by what (README §15; encoding notes, common defaults; report §3.5). Strength: one LLM-assisted encoder, six responses chosen by a fixed rule as the best specified, which the notes say are not a sample (encoding notes, line 10). This sits beside a judge code that points the other way: both judges coded behaviour as present (R3c) in 300 of 321 responses, but R3c failed the audit (inter-judge kappa 0.161) and the encoder read behaviour as a stated relation, the judges as behaviour in words (encoding notes, reading checks).

**PI-6. Which parts do the work and which are background was never stated as such.** In all six encodings the encoder had to decide which parts formed the working set and placed every other part in subnetwork background; each section records the response as silent on it (encoding notes, list (2), items such as 13 and 14 of the first reading, 11 and 12 of the fourth). Strength: as PI-5.

**PI-7. The responses stated four kinds of thing the IR could not hold.** These are statements that quantify over structures or over all inputs (existence of a model, a derivation of falsum, an optimum over parameters); quantities that exist only as a difference or an estimate (a gap between treatment arms, a robust estimate over runs, an equation with an error term); what makes a test fair (four readings state fairness criteria, a fifth lists unfair moves); and requests to find or attribute something (a mechanism, a minimal set of parts, an obstruction certificate). There are 27 such items over six readings, and all six queries were forced into the `production` kind (README §15; Table E-lists). Strength: as PI-5. The ledger takes the find-or-attribute gap up as A9.

**PI-8. All six encodings were refuted, and the probe did not isolate why.** Every encoding returned `refuted` with the non-circularity clause NC-2b failing; (F1) also failed in three (Table E-runs). The report says that 38 of 43 parts carried no stated behaviour and that whether this causes the result was not tested (report §3.5). Ledger item C8 later attributes the non-circularity failures to unstated behaviours encoded as the full relation (audit 06 K2) and, in one reading, to the clamp rule; and the (F1) failures to background placement (audit 07 §2). Strength: the attribution is second hand to me (I did not read audits 06 and 07); C8 is a correction that goes ahead unless the owner objects, not an approved finding.

**PI-9. The IR forced fields that no response stated.** For every encoding the kernel or encoder filled in: obligations (empty), contract provenance (`declared`), one boundary condition, the identity edit and the baseline pair (which is not among any reading's tests), default grain, boundary and continuity indices (`declared_default`), the mode `strengthened_v1`, and an exogenous input part for every port-setting edit (encoding notes, common defaults and forced fields). Strength: a direct record of the encoder's work.

**PI-10. In the design, the language model proposes readings, the person chooses, and the tool checks; the choice is the least evidenced step.** The design record gives the roles in substance in the owner's words: the model is a semantic parser that produces several candidate readings, a reading can be judged correct only with the person's input, and the tool never ranks readings (design record, Roles). Audit 01 (finding 6) finds that nothing in the repository tests whether people can recognise their own meaning in a formal reading; the only verified evidence on people checking model-produced material is the PlanBench user study (`valmeekam2023planning`), where assisted participants did no better and 3 of 48 accepted wrong suggestions, and the LLM-Modulo position paper (`kambhampati2024position`) keeps people to specification to avoid their unwittingly supplying the answer. Strength: one audit's judgement on two verified sources.

**PI-11. Formalisations fail more often by being well formed and wrong than by being malformed.** Audit 01 (finding 3) calls this its best-supported finding: Planetarium (`zuo2025planetarium`) reports 96.1 per cent of one model's problem files parsed, 94.4 per cent solvable and 24.8 per cent semantically correct; Logic-LM (`pan2023logiclm`) and LLM+P (`liu2023llmp`) point the same way. Strength: sources verified in the bibliography, but audit 05 L9-05 (reported in audit 01) found the specs overstate Planetarium, which is one study of one model; LLM+P is a preprint (scoping, C1 table). Audit 01 concludes that a reply showing what the lines commit to is checked against no intended target except by the person who reads it (citing review chapter 11, relation item 7).

**PI-12. Whether a language model can write a purpose-built notation was not tested.** The probe was elicitation only; a phase testing a candidate notation is outside its protocol (protocol, line 14). Notation family (R2) failed the hand audit (kappa 0.167 and 0.118 against the judges; report §3.1); mechanically, 22 of 321 responses had fenced blocks and none carried a language tag (Table M-model-excl). The external evidence audit 01 cites on unfamiliar languages (finding 2) consists of works checked by the auditor but not in the bibliography, two of them preprints; the audit treats them as leads for a verified search, not as established evidence.

**PI-13. Two passing explanations of one target cannot be separated inside their contract, so any separating case is a new question.** Audit 02 (finding 1) reads this from Derivations 2 and 7; both canonical separations in the witness corpus are single port-setting edits outside the original contract. Strength: one auditor's reading of the baseline's own theorems.

**PI-14. Reading unwritten parts as unconstrained supports some commitments on a partial reading, but not verdicts.** Audit 02 (finding 3) argues that if an answer is single-valued when every unwritten part has the full relation, it stays so in every completion, because completion can only shrink solution sets; but the account conditions are not monotone in the solution sets (the interference case of Part VI is the baseline's own example), so they must be reported as unsettled until the parts they read are written. It adds that nobody has yet proved which conditions can be decided on a partial reading. Strength: an auditor's argument, not a proof.

**PI-15. The consistency question has a monotone core that the account check does not supply.** Audit 02 (finding 5) reads the question whether X is consistent with Y as non-emptiness of the joint reading's solutions and a first answer to why not as a minimal set of parts whose joint constraint is empty, which is monotone and fits minimal-unsatisfiable-set enumeration (`liffiton2013enumerating`, verified). A full answer is then a criticism whose defect account passes (K1). Of (K2), it notes that Lic, Scope and Live are not defined in the baseline and must be supplied (citing audit 01 m9). Strength: one auditor's judgement; the six encodings did not test it, since the consistency reading was forced into `production` (PI-7).

**PI-16. The baseline covers inquiry as a vocabulary of record, not as a procedure, and the verified hybrids had people write the check.** The scoping judges that the semantics can record that a conjecture was formed, a question replaced or a licence lost, but contains no procedure for forming a conjecture, choosing what to explore or deciding how to revise (scoping §3, closing judgement). On where a checking method comes from, it finds that in every verified hybrid the evaluator or formal target was written by people (`romeraparedes2024mathematical`, `hubert2025olympiad`, `trinh2024solving`), that model self-critique was unreliable (`stechly2025self`, replicated with caveats, contested in mostly non-peer-reviewed reports), and that a sound checker cannot supply proposals the model fails to make (scoping §2, C2 and C4 tables). Strength: one reader, whose own feasibility table is labelled a reading, not a finding (scoping §6).

**PI-17. The design assumes that the model can supply part behaviour; the only verified evidence counts against trusting it unchecked.** Model-written planning domain models had 59 errors in 41 actions as annotated by experts, 56 of them factual, and correcting them took 59 feedback messages (`guan2023leveraging`, single study; scoping, C1 table). The scoping ranks its first search on this on the ground that the probe shows behaviour is what models leave out (scoping §5, S1). Strength: one study, plus the probe's six encodings (PI-5).

## 3. What it does not show

The probe's sample is twelve models from one service on one day, three samples per cell, one prompt wording per variant, and three questions that carry placeholders, so every response is about the placeholders and not about a concrete case (report §6). It bears on no person and makes no claim about how a model produces its output (report §1).

Coding reliability is the main limit. Only four of 17 codes passed the hand audit (R3d, R3e, R5, R5d); R3g was borderline; eight failed, including notation family (R2), variables with ranges (R3b), part behaviour (R3c), the mark separating assumed from measured (R3h), stated scope (R3i), treatment of unstated items (R4), saying the task is ill-posed (R6) and undeclared names (R8) (README §14.7). The audit is 30 responses coded once by one LLM-assisted coder, and with 30 a kappa near 0.60 cannot be told from it. The judges are themselves language models, and judge 1's justifying quote was verbatim in only 152 of 322 replies (report §6). So the probe does not show which notation models converge on, or whether they mark items open, mark assumed against measured, or state scope (report §3.6).

The six encodings are the best-specified responses under a fixed rule, all from S and G, encoded by one LLM-assisted agent, with twenty open quantities given a two-valued stand-in. They are not a sample, and `refuted` in all six does not tell how responses in general fare (report §3.6). The probe ran each reading's own candidate on the reading as encoded; it did not test whether a different encoding would pass, and the causes C8 records come from later audits I did not read (PI-8).

No candidate notation was tested (PI-12), so the probe says nothing about whether a model writes the owner's line-per-statement notation well or whether incremental submission helps.

On the division of work, nothing in the material tests people choosing among readings (audit 01, Question 3 (c)); the PlanBench result concerns accepting plan suggestions. The scoping's evidence on model-written domain models and checkers is a handful of single studies and preprints, and audit 02's claims about partial readings and the consistency core are arguments without proofs. The ledger's C8, A4 and A9 are recommendations; nothing in the ledger is approved.

## 4. Bearing on the baseline

Quotations that the rows rely on:

Baseline line 127: "A deleted component imposes the full relation on its ports."

Baseline line 433: "a deleted component imposes the full relation by (O), which would leave the effect unconstrained rather than absent."

Baseline line 198: "What makes a restriction appropriate to the question asked is a substantive, criticizable part of the claim; the semantics records the restriction and supplies no rule that certifies it."

Baseline line 299: "with any declared background held fixed."

Baseline line 530: "Work supplied from outside that boundary, a diagnosis, a decisive question, an instruction about what to read, remains an outside contribution however it is executed inside;"

Baseline line 650: "where the input is missing, the verdict is unsettled and the semantics says so rather than choosing the input from the verdict wanted."

Baseline line 755: "The same holds for attribution from emitted text and for use inferred from delivery logs."

Baseline line 705: "The remedy is a finer contract, which is a new question."

| Finding | Baseline location | Relation | Kind of change it points to |
|---|---|---|---|
| PI-1 | Part III, line 177 (question tuple) | no bearing | none |
| PI-2 | Part III, lines 180 to 186 (contract C, query, obligations, provenance); line 202 | the text is silent | none |
| PI-3 | Line 190 (different (C, Q) are different questions); line 202 | supports the text as written | none |
| PI-3 | Part III as a whole (no notion of several formal readings of one informal question) | the text is silent | the owner's intent decides |
| PI-4 | Line 650 | no bearing | none |
| PI-5, PI-8 | Line 127; line 433; Part XIV declared inputs, line 650 | the text is silent | add a new notion |
| PI-6 | Line 299 (declared background); Part VI, line 379 (named background) | the text uses a term it does not define | define a term |
| PI-7 (find or attribute) | Line 180 (any set-theoretic operation); line 190 (list of five) | the text is silent | clarify wording |
| PI-7 (fairness of tests) | Line 198; line 200 | supports the text as written | the owner's intent decides |
| PI-7 (quantification, differences) | Line 129 (port values may be functions, proofs, histories) | supports the text as written | none |
| PI-9 | Line 186 (O_p, ρ_p); line 194 (declared contract); line 53 (indices declared); line 650 | the text is silent | clarify wording |
| PI-10 | Line 246 (Declared); line 279; line 530 (Ownership) | the text is silent | the owner's intent decides |
| PI-11 | Line 755 (Derivation 9); line 488 | supports the text as written | none |
| PI-12 | Line 472 (recoding and tractability) | supports the text as written | none |
| PI-13 | Lines 699 to 705 (Derivation 2); lines 743 to 747 (Derivation 7) | supports the text as written | none |
| PI-14 | Line 127; Part VI, line 405 (interference); line 650 | the text is silent | add a condition |
| PI-15 | Line 485 (K1); line 495 (K2) | the text uses a term it does not define | define a term |
| PI-16 | Line 37; Derivation 5, lines 727 to 731; line 532 | supports the text as written | none |
| PI-17 | Line 49 | no bearing | none |

Notes on rows. PI-2 is marked silent because how a contract gets stated is a deliberate limit (line 49), not a gap; the probe shows only that a free prompt leaves it out. On PI-5 and PI-8, line 433 says why the full relation is right for deletion, but no line covers a component whose relation nobody stated; the encodings and the IR treated unstated as deleted, and the ledger (A4) says nothing licenses that. On PI-9, line 194 says a declared contract is stipulated by the modeller; when an encoder fills contract, obligations and indices for a model that stated none, the baseline does not say whose declaration it is, and line 650 calls for unsettled where the kernel filled defaults. On PI-10, the provenance clauses (lines 238 to 248) and ownership (line 530) do not say what provenance a reading has when one party writes it and another selects it; given line 49, the row bears only on how such a history is recorded.

Where findings meet. Line 127 and its use at line 433 are where PI-5, PI-8 and PI-14 converge: all three turn on whether an unwritten relation is the full relation. Part III, lines 177 to 202, gathers PI-2, PI-3, PI-7 and PI-9: models leave the contract, obligations and provenance unstated unless asked, give several structurally different readings when asked, and pose questions (find, attribute, is-consistent) that the IR's five kinds do not hold though line 180 is wider. Line 299's declared background is where PI-6 and the (F1) half of PI-8 meet. The provenance and ownership clauses (lines 238 to 248, 279, 530) are where PI-10, PI-16 and PI-17 meet: who states a question, who proposes a model and who checks it are three roles the design separates and the baseline records only as declaration, construction or outside contribution.

## 5. Bearing on open ledger items

- **A4** (a part whose behaviour was never stated): PI-5, PI-8 and PI-14 bear on it directly; it cites the probe report §3.5 and §7. PI-14 adds that a not-stated marker would need, for each account condition, a rule saying whether it can be decided on a partial reading.
- **A9** (the five question kinds): PI-7 (find or attribute) and PI-15 (consistency, with an answer to why not) bear on it; it cites the probe report §7.
- **C8** (a dated note on the cause of `refuted`): PI-8 is its subject; this report records that the probe itself did not isolate the cause and that the attribution rests on audits 06 and 07.
- **A3** (missing declared input: unsettled or refuted): PI-9 (indices and obligations filled by default) and PI-14.
- **A7 and A8** (fidelity with background; what may be background): PI-6 and the (F1) half of PI-8.
- **A5** (the clamp rule): PI-8, through C8's mention of the clamp rule in one reading.
- **A1** (mode): PI-9 (every encoding ran in `strengthened_v1` by default) and audit 02 finding 8, which notes the design sketch's verdict code belongs to that mode.
- **A10** (edits that change nothing): PI-5, since replacement edits in the encodings carried the full relation because the new behaviour was not stated.
- **A13** (narrowing after failure) and **X7** (record who wrote an account's evaluator): PI-16 and PI-10.
- **B5** (the relabelling gate): audit 01 finding 7 recommends moving it to the test suite and adding a same-up-to-renaming comparison between readings.
- **X9** (a place for informal requirements): PI-3, PI-7 (fairness criteria) and PI-10.
- **X10** (experiments 7B to 7E, including translation fidelity and method construction): PI-12, PI-16 and PI-17.
- **X11** (define Lic in (K2)): PI-15.

No finding bears on A2, A6, A11, A12, A14 to A17, B1 to B4, B6 to B12, C1 to C7, C9, C10 or the remaining X items, as far as this material shows.

## 6. Questions only the owner can answer

1. Is a part whose behaviour nobody stated meant to be the same as a deleted part (the full relation of line 127), or a distinct state under which verdicts that read it are unsettled in the sense of line 650?
2. When a language model writes a reading and a person chooses it, what provenance does the baseline intend the chosen contract and model to have: declared by the person, declared by the model's author, or constructed, and does the model's proposal count as an outside contribution under line 530?
3. Is the list at line 190 meant to be exhaustive, and are requests to find or attribute something, and questions of whether X is consistent with Y and why not, meant to be questions in the sense of Part III or criticisms in the sense of Part IX?
4. Line 198 leaves what makes a restriction appropriate outside the semantics. Do the fairness criteria that models state for their tests belong there too, or should the baseline give them a carrier?
5. In line 299, does declared background mean background the author of the account must declare, so that a tool placing parts in background on the author's behalf is not making a declaration at all?
