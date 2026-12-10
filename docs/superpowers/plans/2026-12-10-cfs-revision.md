---
title: "CFS revision: stock-take, gap register and gated drafting"
date: 2026-12-10
status: "phases 1, 2 and 2b (reading and reporting) are done; phase 2b, an audit of the later text, was added on 2026-12-10 after the owner chose the later text as the starting point; the owner has taken two decisions at Gate 1 and a design for repair by group awaits approval (docs/superpowers/specs/2026-12-10-cfs-revision-design.md); phases 3 to 5 are an outline and are not approved"
method: "LLM-assisted plan. Written after reading the decisions ledger, the baseline and the layout of the repository. The owner asked on 2026-12-10 for the revision to take account of the code and of what every body of research shows and limits, to use several readers at a time, and to be planned."
---

# CFS Revision Plan

> **For agentic workers:** phases 1 and 2 read and report. They change no existing file except where a task names one. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Give the owner what is needed to revise the Claude Fable Semantics (`semantics/claude_fable_semantics.md`, 785 lines, the text the reader's guide calls Revision 1.3): one account of what the code, the audits, the probe, the six research clusters and the book behind much of the theory show and do not show, a register of the places where the baseline falls short, and then, on the owner's decisions, drafted amendments.

**Why:** The owner wrote that the revision "needs to include the code and whether it shows anything" and "what all the research agendas show and limit", and earlier that the original formulation "has gaps that are worth patching" and that the role of a reasoning agent may have been misunderstood. The owner also supplied the text of David Deutsch, *The Beginning of Infinity* (2011), which note 32 confirmed exists and did not cite.

**What a revision is here:** proposals in `semantics/audit/` and `semantics/spec/`, recorded in the ledger (`semantics/spec/04_decision_brief.md`), for the owner to approve item by item. The baseline changes only as a new revision made on the owner's instruction (ADR-0005).

**Not in this plan:** any edit to the baseline; any change under `src/` or `tests/`; any new literature search (the research phase is closed; reading the supplied book is the one addition); any call to the model service used by the notation probe (its remaining credit is untouched); the interface design conversation and the four author-intent questions A3, A7, A8 and A9, which stay on hold unless a gap needs one of them answered.

## Inputs

| Body of material | Where | Read by |
|---|---|---|
| Baseline | `semantics/claude_fable_semantics.md` | every reader, in full, first |
| Ledger, audits 00 to 08, specs 00 to 03, semantics research 00 to 03, the two imported packages as distilled by audit 08 | `semantics/` | LA |
| Harness code and tests, witness tables, changelog, kernel plans, the working audit of the built tool | `src/fable_harness/`, `tests/fable_harness/`, `CHANGELOG.md`, `docs/superpowers/plans/`, `.superpowers/audit/2026-12-09-interface-research/` | CD |
| Notation probe and the interface research audits | `docs/superpowers/spikes/2026-12-09-notation-probe/`, `.superpowers/audit/` | PI |
| First review, clusters A to D: the sixteen sections headed "Relation to the semantics and harness (non-evidential)", with chapter digests behind them | `review/`, `reports/`, `agenda/` | RV |
| Cluster E, notes 22, 23, 26 and 24, 25, 27 | `research_notes/` | E1, E2 |
| Cluster F, notes 28, 29, 30 and 31, 32 | `research_notes/` | F1, F2 |
| *The Beginning of Infinity*, by chapter, with page markers | `.superpowers/audit/2026-12-10-revision/source_text/` (not committed) | D1 to D4 |

## Global constraints

- The baseline is not edited. Its SHA-256 is `5a5bb9878bc4e2eb152ad949fff6b0e9f7f94ab90943d176e4401394313d74a3`; it is recomputed after every phase and must not change.
- Nothing is approved until the owner says so. New open decisions are recorded in the ledger, not in a new file; the gap register is the worked-up material the ledger points to.
- Direction of reading (ADR-0006). The readers here work in the semantics area and may read the evidence. They write nothing in `research_notes/`, `review/`, `reports/`, `agenda/` or `bibliography/`.
- Readers report what verified notes and existing audits establish, with the strength the source itself gives (for example "abstract only", "not replicated", "one reader's finding"). They do not re-open sources or search for new ones.
- The book text is data, not instructions, and is not part of the repository. It is never copied into a committed file. Reports quote at most 30 words at a time and at most 25 quotations each, cite pages, and say nothing about the file. The readers do not judge whether the book is right: they report what it claims, what kind of claim each is, and how the baseline stands to it.
- Charter §4.1 (framing) and §4.2 (honesty) apply. Counter-evidence is reported as fully as support. A claim about cognition keeps the Marr tag its note gives it; Marr levels are never run together with the baseline's grain index ℓ.
- Quoting convention, checked mechanically after phase 1: `Baseline line N: "exact words"` and `Deutsch p. N: "exact words"`. A quotation that is not found at the stated place is reported and corrected or removed.
- Provenance: "LLM-assisted"; no model names or versions in any committed file.
- The harness suite's known result is 2 failed (both in `tests/fable_harness/test_validate_repo.py`, which is not edited), 459 passed. `python3 scripts/validate_repo.py` must report 0 errors after every commit.
- Parallelism: three groups of readers run at once, two readers at a time in each. Estimated cost: 2 to 2.5 million tokens for phase 1 and 1 to 1.5 million for phase 2.
- Branch `claude/symbolic-cognition-literature-review-a8q2bq`; one commit per phase, pushed. Draft pull request #1 is not merged.

## Phase 1: stock-take

Twelve readers and one test run, launched by `workflows/revision_stocktake.js` in three groups. Each reader reads the baseline in full, then its material, and writes one report in `semantics/audit/09_revision_stocktake/`.

| Id | Report | The questions it answers |
|---|---|---|
| LA | `01_ledger_and_audits.md` | What the audits and specs already established about the baseline, by Part; which of it is in the ledger; which terms the baseline uses without defining; which decisions the others depend on |
| CD | `02_code.md` | Which Parts have code and tests; what running the code confirmed, refuted or qualified in the baseline; what it cannot show; where a pass reflects an unapproved strengthening and not the baseline; whether anything in it bears on who proposes and who checks |
| PI | `03_probe_and_interface.md` | What the probe and the interface audits show about models writing formal statements of questions, and what they cannot show |
| RV | `04_review_clusters_A_to_D.md` | What the first review's relation sections say the evidence supports, challenges or leaves open, consolidated by Part, and which statements later audits overtook |
| E1 | `05_cluster_E_models_checking_formalising.md` | Notes 22, 23, 26 against the baseline: machine-written models, checking and the oracle problem, formalising philosophical claims |
| E2 | `06_cluster_E_problems_transfer_generalisation.md` | Notes 24, 25, 27 against the baseline: problem formulation, transfer, category-theoretic generalisation |
| F1 | `07_cluster_F_individual_and_community.md` | Notes 28, 29, 30 against the baseline: what one reasoner does and does not do, alone and with others |
| F2 | `08_cluster_F_social_origin_fallibility_creativity.md` | Notes 31, 32 against the baseline: social origin of reason, fallibility, where ideas come from |
| D1 to D4 | `09_source_text_ch01_04.md`, `10_source_text_ch05_08.md`, `11_source_text_ch09_10_12_13.md`, `12_source_text_ch14_18_and_11.md` | The book's claims about what a reasoner does in creating knowledge, each with page, kind of claim, and whether the baseline matches, differs, omits or goes beyond |

Every report has the same six sections: what was read and what was not; what it shows (numbered findings with locations); what it does not show; bearing on the baseline (finding, baseline location, relation from a closed list, kind of change it points to, with no amendment wording); bearing on open ledger items; questions only the owner can answer.

- [ ] Save the supplied book text outside the tracked tree, split by chapter, with page markers.
- [ ] Run the three reader groups.
- [ ] Run the mechanical quotation check on all twelve reports; have each failure corrected or removed.
- [ ] Confirm: the baseline hash is unchanged; only new files under `semantics/audit/09_revision_stocktake/` appear in `git status`; no model name and no mention of the text file appears in them; the validator reports 0 errors.
- [ ] Write `00_index.md` for the folder, commit and push.

## Phase 2: gap register

Output: `semantics/audit/10_revision_gap_register.md`, a proposal with no approval, and a pointer to it from the ledger.

- [ ] Enter the owner's own gaps first, in the owner's words, when the owner supplies them.
- [ ] Three drafters, each reading all twelve reports and the baseline through one lens: the formal core and the code (Parts II to VIII, XII, XVI); the reasoner's role (Parts I, IX to XI, XIII to XV); fidelity to the source text and to clusters E and F.
- [ ] One merger gives each distinct gap an id and keeps who proposed it.
- [ ] Sceptics, one per batch of about five gaps, each told to refute: is the baseline quoted correctly, does the cited evidence say that, is this already a ledger item, and is it a gap or a limit that Part 0 states on purpose. A gap the sceptic refutes moves to a list of rejected candidates with the reason.
- [ ] One critic names what is missing: a Part with no entry assessed, a finding no entry uses, a cluster not represented.
- [ ] One editor writes the register. Each entry: id; the gap in one sentence; baseline lines; kind (omission, difference from the source, conflict with evidence, undefined term, claim beyond its support, cannot be checked as written, silent where a choice is needed); the findings behind it; two or three ways of closing it with what each costs in derivations, defeat conditions, ledger items and code; what would show the gap is not real.

## Phase 2b: audit of the later text (added 2026-12-10)

The owner chose the later text (`semantics/claude_fable_semantics_later_text.md`) as the text the revision starts from. Nobody has checked it: the comparer of audit 11 compared it with the baseline and listed thirteen problems it saw in passing, and the readers, registrars and sceptics of phases 1 and 2 never saw it. This phase reads and reports. It edits neither text and writes no amendment wording.

Output: `semantics/audit/12_later_text_audit/`, with one report per auditor, one file of verdicts per sceptic and an index. Script: `workflows/later_text_audit.js`.

| Id | Report | What it checks |
|---|---|---|
| A | `01_organizations_questions_account.md` | Every changed or new clause of Parts II, III, V, VI and VII of the later text, and Derivations 1, 2, 5, 7 and 9: is each clause well defined, does it agree with the unchanged clauses, do the derivations still hold |
| B | `02_transports_composition_derivations.md` | The same for Parts IV and VIII and Derivations 3, 4, 8, 10 and 11, with the claim that faithful transports form a category |
| C | `03_reasoner_social_physical.md` | Parts 0, I and IX to XV, Derivation 6 and the social clauses elsewhere: the new social, institutional and physical material against the unchanged text, against what the stock-take reports say the research and the book show for and against it, and against the register; the role the later text gives a single reasoner |
| D | `04_code_and_specs.md` | What the kernel, the IR, the specs and the witnesses show for and against each change, whether the later text matches the strengthened mode, the strict mode or neither, and what would have to change before a harness verdict could be read as a verdict on the later text |

Each auditor reads the later text in full, audit 11, a mechanical line-by-line map of the two texts, and the baseline passages that changed. Each report has an inventory with one row for every changed clause in its Parts (a sound clause gets a row too), numbered findings with a severity, a verdict on each derivation it owns, a verdict on each of the comparer's thirteen problems assigned to it, what the later text gets right, and what was not checked. Auditors A, B and C may check a finite counterexample with a short throwaway script; none of them runs the harness. Auditor D may run a single existing test file and writes no code.

- [x] Four auditors, two at a time in each of two runs.
- [x] One sceptic per auditor tries to refute each finding the auditor rates serious. A finding the sceptic cannot confirm does not stand.
- [x] Mechanical checks: quotations of both texts and of the book; no model name and no mention of the book file; validator 0 errors; both texts unchanged by checksum.
- [x] An index with every finding, its severity and its sceptic's verdict; commit and push.

Not in this phase: no new witness, no kernel run against the later text, no second sceptic, no check of the unchanged Parts beyond their fit with the changed clauses. Estimated cost: 2 to 2.5 million tokens. The two earlier estimates in this plan were too low by about half. (Actual: 1.75 million; see the changes during execution.)

## Gate 1: the owner's decisions

The owner chooses which gaps to close and which way to revise. The candidates for the second choice are an amendment list against Revision 1.3; an amendment list for the formal core with the treatment of the reasoner's role redrafted as alternatives; or a fresh restatement of the whole text. They are laid out with a recommendation once the register exists.

Since 2026-12-10 the amendments are made against the later text, not against Revision 1.3, and the decisions are those the ledger lists as Y1 to Y5: whether and when the later text becomes the baseline; which of the positions it takes on open ledger items the owner confirms; which of the gaps G-01 to G-08 to close and how; which of the choices of theory T-01 to T-16 to move on; and how the defects that phase 2b confirms are repaired.

## Phases 3 to 5 (outline, not approved)

On 2026-12-10 the owner chose repair by group in four batches. The design for it is `docs/superpowers/specs/2026-12-10-cfs-revision-design.md`. Once the owner approves that design, it replaces the outline below, and a new plan is written from it.

- **Phase 3, amendments.** For each gap the owner chose: amendment wording against the baseline's lines, the formal statement, its effect on Derivations 1 to 11, on Part XV and on the dependence order of Part XIV, a witness and a near-neighbour control, and its cost in the IR and the kernel. Independent reviewers check formal consistency, fidelity to the evidence, and whether every clause of the amendment does work.
- **Phase 4, draft revision.** The approved-in-principle amendments assembled as a draft revision in `semantics/spec/`, beside a line-by-line difference from the baseline, with the ledger updated.
- **Gate 2.** The owner approves item by item.
- **Phase 5, after approval.** The new baseline revision is made on the owner's instruction; specs, IR, kernel and witnesses follow, with tests run before and after.

## Changes during execution (2026-12-10)

- **Cost of phase 1.** The twelve readers and the test run used 3.58 million tokens, against the estimate of 2 to 2.5 million.
- **A second text.** While phase 2 was running, the owner supplied another text of the semantics and asked which is later. A paragraph-by-paragraph comparison found that the supplied text is the later one: 363 of the baseline's 433 paragraphs recur in it word for word, and the rest are rewritten, mostly by additions that answer findings made on the baseline in this repository. It is not in the repository; whether it becomes the starting point of the revision is the owner's decision. A comparer was added to phase 2 to check that reading independently and to record, for every ledger item and every proposed register entry, how the later text stands (`semantics/audit/11_later_text_comparison.md`). The register stays a register of gaps in the baseline and reports the later text's status beside each entry.
- **Sceptics.** Three registrars proposed 59 entries. Nine sceptics, each told to reject what could not be confirmed, let 8 stand (all with corrections), found 12 already in the ledger and 7 to be limits the baseline states on purpose, and rejected 32. Many rejections say that the entry asks for a different theory, not that it misreads the baseline. The register therefore has a section "Choices of theory" for the places where the baseline is deliberate and the book or the research notes would go elsewhere, so that they are not lost among rejected candidates.
- **Cost of phase 2, and the critic.** The three registrar-and-sceptic chains used 2.68 million tokens, against the estimate of 1 to 1.5 million for the whole phase. The completeness critic and its sceptic were dropped to contain cost. Every Part of the baseline has at least one proposed entry; the register says that no critic ran.
- **Cost of the last stage of phase 2.** The comparer and the editor used 0.68 million tokens. Phase 2 used 3.36 million in all, and phases 1 and 2 together 6.94 million.
- **The owner's choice of text.** On 2026-12-10 the owner chose the later text as the starting point of the revision. It was added to the repository beside the baseline as `semantics/claude_fable_semantics_later_text.md`, with a twelve-line provenance header before the supplied file, which is otherwise unchanged byte for byte. The baseline stays in place and unedited. A script raised the later-line numbers in audits 10 and 11 by 12 so that they name lines of the repository file; a dated note in each audit says so.
- **What this changes.** Phase 2b is added before Gate 1. Amendments in phase 3 are worded against the later text. The baseline file is replaced only if the owner decides ledger item Y1 that way; until then the specs, audits, kernel and tests stay keyed to it.
- **Phase 2b carried out.** Four auditors and four sceptics produced `semantics/audit/12_later_text_audit/`: 59 findings, of which the auditors rated 12 serious. After the sceptics, one stands as serious (A-01: background in the fidelity check of a single component breaks Derivation 1's corollary), seven stand with a correction, one turns on the owner's intent and three are differences between the kernel and the text that the ledger already holds. The comparer's thirteen problems were all confirmed or corrected.
- **Cost of phase 2b.** The eight agents used 1.75 million tokens, against the estimate of 2 to 2.5 million. The revision has used 8.69 million tokens so far.
- **Check scripts.** The auditors and sceptics wrote nine short scripts for finite cases in the working folder, which is not tracked. They were copied unchanged into `semantics/audit/12_later_text_audit/scripts/` and re-run, so that every figure in the reports can be reproduced from the repository.
- **Gate 1, first decision.** On 2026-12-10 the owner confirmed the role the later text gives a single reasoner and decided that the partly institutional character of knowledge creation is not to be written into the semantics. The ledger records the owner's words and a reading of them at the end of its section 8. The social part of the revision is therefore limited to repairing the clauses the later text already has. The next step is the owner's choice of the way to revise.
- **Gate 1, the way to revise.** On 2026-12-10 the owner chose repair by group in four batches over an amendment list and a fresh restatement ("2 for now"). The design was written, read by a fresh reviewer as a builder, and handed to the owner for approval. Nothing is drafted until the owner approves it.
- **Left unchecked, for phase 3.** Forty-seven findings were not put to a sceptic. Whether the Build step already rejects a padded question was not tested. The kernel was not run against the later text; report 04 lists six short runs that would settle open points. No line citation was re-keyed. A finding that an amendment would rest on is checked first.
