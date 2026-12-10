---
title: "Research quality, missing work, and verification status"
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

# Research quality, missing work, and verification status

## Corpus covered

The fixed source snapshot contains 473 tracked files. Its research material includes:

- 24 research notes (`01`–`21`, `22`, `23`, `27`);
- 14 literature-review chapters and 14 digests;
- an integrated report and a 50-question research agenda;
- a 424-row landmark evidence matrix as reported in the changelog;
- 2,914 per-citation verification records in 148 JSON files at this snapshot;
- 2,204 bibliography entries reported by the validator, of which 2,203 are verified/corrected;
- the CFS baseline, four numbered semantics research reports, four specification documents, and audits 00–06;
- the harness implementation, tests, and audit reproduction scripts.

The bibliography counts have changed across dated builds. The figures above describe this snapshot, not an earlier count quoted elsewhere in the documentation.

## Strengths of the research process

1. **Layered provenance.** Notes, verification records, chapters, report, and agenda are separate layers with explicit sources.
2. **Counter-evidence is present.** The corpus does not merely collect symbolic-camp successes. It includes failed replications, contested interpretations, successful counterexamples to earlier LLM negatives, and weaknesses in human oracles.
3. **Citation verification is extensive.** The current validator reports zero errors. Verification records distinguish metadata existence from claim fidelity and preserve many corrections.
4. **Claims are graded.** The evidence matrix distinguishes established, replicated-with-caveats, single-study, contested, and failed-replication rows.
5. **Formal claims are attacked.** The semantics area includes hypothesis-drop witnesses, adversarial audits, finite and solver-backed checks, and explicit candidate amendments rather than silent edits to the baseline.
6. **The record is self-critical.** Later audits correct earlier claims, including the important correction that reduced `strict_baseline` behaviour is not full CFS behaviour.

## Important weaknesses

### 1. “Verified” does not mean the same thing everywhere

For the main bibliography, verification concerns bibliographic existence and a particular claim’s fidelity. It does not mean that every cited paper was read in full or independently replicated. The report lists sources read only as abstracts or in alternative versions, many preprints, and unresolved neural-implementation items.

For semantics research, Audit 05 `L3-03` finds that some documents labelled themselves `verified` without the independent gate confirmation required by their own research agenda. The validator checks record shape but does not independently establish every semantics citation or theorem. Readers should therefore distinguish bibliographic verification, claim-fidelity review, formal proof, executable reproduction, and owner approval.

### 2. Some headline formal claims remain under-evidenced

- Audit 05 `L3-02` finds that many original scratch scripts and timing artefacts were not committed. Some witnesses were later ported into tests, but this does not reproduce the original benchmark tables.
- `L3-04` finds the claimed “exact FPT” result over-attributed and under-proved.
- `L3-05` identifies mislabelled and unsupported complexity-table rows.
- `L3-06` finds that the `CA-2` causal-abstraction side is not mechanically checked on a common formal object.
- `L4-06` shows that an earlier `100% pass` audit missed wrong witness values.

These are reasons to downgrade particular claims, not to discard the entire formal research programme. Audit 05 also verifies important strengths, including many exact finite checks and the soundness of individual core examples.

### 3. Documentation sometimes lags the code

Specifications contain stale “no code exists” statements after implementation, required human decisions remain unchecked, and some file references are dead or local-only. These are governance and reproducibility defects. They matter for a theory whose public method emphasizes auditable provenance.

### 4. The literature synthesis is not current with cluster E

Notes 22, 23, and 27 were added after the 14-chapter synthesis. The search plan says cluster E has no chapter yet. Their implications for model writing, oracle provenance, and structural transfer therefore need to be integrated into the review chapters, report, evidence matrix, and agenda rather than left as isolated notes.

### 5. Planned topics 24–26 are absent

The search plan and `workflows/topics.json` contain full briefs for:

- 24: problem formulation, hypothesis generation, and theory revision;
- 25: adapting known methods to verifiably novel problems;
- 26: formal readings of philosophical and conceptual claims.

No corresponding note exists in the source branch. These omissions matter directly to CFS:

- Topic 24 would supply process evidence for constructing and revising questions and theories.
- Topic 25 would distinguish method retrieval, adaptation, and construction under explicit novelty controls.
- Topic 26 would test whether formalization preserves an informal target or merely selects one defensible interpretation.

The `supplementary/` notes provide bounded starts on all three. They do not claim the exhaustive coverage of the original 01–21 pipeline.

## New evidence added in this package

### Problem formulation and revision

The supplementary note connects classical ill-structured problem research, representation change, insight, robot-scientist discovery, equation discovery, abduction, AGM revision, and computational complexity. Its main conclusion is that many systems solve a problem once the representation and success criterion are fixed; evidence for constructing a new problem formulation is thinner and often mixed with human evaluation.

### Transfer to novel problems

The note combines classical analogy, counterfactual tasks, GSM-Symbolic, DreamCoder, and the 2026 Stevenson et al. comparison of children, adults, and LLMs on Latin, Greek, and symbol alphabets. The result is deliberately two-sided: partial transfer occurs, humans also need retrieval prompts, and unfamiliar formats expose sharp model failures. Novelty is still usually established by task construction or held-out splits, not by a complete audit of prior experience.

### Philosophical formalization

The note covers computational metaphysics, automated ontological arguments, adequate-formalization criteria, structural causation, agential possibility, and FOLIO. Its main conclusion is that a machine can prove a theorem relative to a formalization while the adequacy of that formalization remains a separate philosophical and evidential question. This is directly analogous to CFS’s target/transport separation.

## Verification performed for this review

### Repository validation

Command: `python3 scripts/validate_repo.py`  
Result: **0 errors, 12 framing-term warnings**, with 2,204 bibliography entries (2,203 verified/corrected). The warnings request human review of contexts, not automatic evidence of a charter violation.

### Full harness suite

Command: `HARNESS_PYTHON=/tmp/cfs-review/venv/bin/python make test-harness`  
Result: **459 passed, 2 failed** out of 461 collected. The failures are:

- `test_current_repo_passes_default_and_strict_notes`
- `test_cli_require_bib_and_require_synthesis_flags`

Both assert live-repository state/warning expectations. This reproduces the repository’s documented state. The run also reports all 39 SLA checks passing in this environment. A green suite would not prove the semantics; the observed failures likewise do not refute it.

### Audit 06 experiments

All five scripts completed successfully:

- `e1_reproduce.py`
- `e2_contrast.py`
- `e3_probe_stated.py`
- `e4_missing_input.py`
- `e5_query_sweep.py`

Their generated JSON outputs equal the committed outputs after timing fields are removed. The comparison record is `verification/audit06_output_comparison.json`.

### Independent finite checks

The new standard-library script passes its final assertions. It confirms the literal kind and composition defects, the `(I2)` edge case, the monotonicity failure of the proposed `S07` gate, the `(FS)` uncovered-region hazard, and several controls against overclaiming. The first support-enumerator rig was wrong about upward closure; it was corrected and all cases rerun. That failure is documented rather than hidden.

## Remaining high-value research gaps

1. **A process study of new checking methods.** Give experts unfamiliar problem classes, record how they formulate and revise checks, and assess adequacy independently.
2. **A construction-versus-adaptation benchmark.** Fix prior repertoire, require explicit bindings and method edits, and use tasks created after model training with contamination evidence.
3. **Expert agreement on formalization.** Measure expert–expert and machine–expert agreement on the same informal arguments, with adequacy criteria fixed in advance and disagreements preserved.
4. **Mechanistic map-class controls.** Compare trained and random systems under the same bounded map class and interventions, with power-set `(F1)` evaluated independently.
5. **Distributed construction histories.** Record reasons and criticisms as they pass among people, models, tools, and records, without assuming that the final presenter owns the construction.
6. **Evaluator revision histories.** Re-score search results under original and hardened evaluators and record which changes were made after failures.

## Coordination limitation

The user requested sub-agent assistance for verification and added research. No working sub-agent execution endpoint was available. The package therefore includes review briefs and a coordination log, but all substantive work was completed through separate source-locked passes by the orchestrator. No claim of independent agent agreement is made.
