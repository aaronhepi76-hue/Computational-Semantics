---
title: "Design: repairing the later text of the semantics, group by group"
date: 2026-12-10
status: "approved by the owner on 2026-12-11; changed on the same day by the owner's Decision 4 in the points listed at the end of section 2"
method: "LLM-assisted design. Written after the audit of the later text (semantics/audit/12_later_text_audit/), the owner's first decision at Gate 1 and the owner's choice of the way to revise. A fresh reviewer read it as a builder before it went to the owner and asked three questions (whether tests may be added, what the code runs can show, who runs the finite-case scripts); the answers are written into sections 3, 4, 7, 8 and 14."
plan: "docs/superpowers/plans/2026-12-10-cfs-revision.md (phases 3 to 5 of that plan are replaced by this design once it is approved)"
---

# Design: repairing the later text of the semantics, group by group

## 1. Intent

The owner wants a revised text of the Claude Fable Semantics that can become the new baseline. The starting point is the later text (`semantics/claude_fable_semantics_later_text.md`), which the owner wrote and chose on 2026-12-10. The audit of that text found one serious defect, eleven findings that a sceptic corrected, set aside or referred to the owner, and forty-seven findings that no sceptic has yet judged. The revision repairs what the audit found and changes nothing else.

The reason for doing it this way: the later text already closes much of what was found against the baseline, and its one serious defect was introduced by a repair. A repair of an interlocked formal text can break a result elsewhere, so every repair here is checked against the derivations before the owner is asked to approve it.

## 2. What the owner has decided

Recorded in the ledger, `semantics/spec/04_decision_brief.md`, at the end of its section 8.

1. **The role of a single reasoner (decision 1, 2026-12-10).** The role the later text gives a single reasoner is the one the owner intends. The owner holds that knowledge creation, other than by natural selection, is partly institutional, and decided that this does not go into the semantics. So the revision changes nothing in what the theory claims about the reasoner, and on the social side it only repairs clauses the later text already has.
2. **The way to revise (2026-12-10).** Asked to choose between an amendment list, repair by group in four batches, and a fresh restatement, the owner answered: "2 for now. I don't mind the reading." The words "for now" are kept in mind: a repaired draft is a sound starting point if the owner later wants a restatement or a move in the theory.
3. **The design is approved (decision 3, 2026-12-11).** Asked to approve this design, the owner answered: "Yup. Go crazy!"
4. **One canonical text, read by the owner at the end (decision 4, 2026-12-11).** The owner wrote: "Can you make this canonical without any versioning history in it." and then "Yeah just do it. I'll read through it when done and hand over my notes". The ledger gives the reading in full.

**What decision 4 changes in this design.** The sections below are left as the owner approved them; these points now hold in their place.

- Section 7, steps 4 and 9, section 9 and calls 1 and 7 of section 14: the owner is not asked the questions of a batch before it is drafted and does not approve a batch before the next one starts. The questions are still worked out with their options and entered in the ledger. The recommended answer is drafted and recorded as "left to the recommendation", which step 4 already allows, and the owner can reverse it. The recommendation is the option that the owner's own text and recorded decisions support best; where they do not decide, it is the option that changes least in what the theory claims, marked as a default.
- Section 10 (Y1), section 11 and call 5 of section 14: the repaired text is put in place as `semantics/claude_fable_semantics.md` after the final check, with a plain header, unless a serious defect still stands. The owner then reads it and hands over notes. The texts it replaces are kept as separate files, because the specs, the audits, the kernel and the tests cite them by line. Re-keying stays separate work.
- Section 8: no amendment writes anything about the document's own history into the text, and each sceptic checks for that.
- Everything else stands, including the stop when a batch passes 2 million tokens.

## 3. Goals, limits and what would make this a failure

**Goals.**

- A draft revised text, built from the later text by replacing clauses, in which every changed paragraph is tied to a finding and, where the change alters what the theory claims, to a decision the owner took.
- Every derivation (1 to 11), the category sentence and graded composition either holds as stated in the draft, or carries the hypothesis it needs in its own statement, or is marked as not claimed. Each is re-checked after the batch that touches it and again on the assembled draft.
- For the Parts the kernel covers (II, III, V and VII), each repair is reported with what the kernel's two existing modes return on the cases the repair turns on, and with whether the repaired clause agrees with one mode, differs from both or has no code. The kernel implements the baseline and its strengthened variant, not the later text, so it cannot certify an amended definition. Evidence about the amended definitions comes from finite-case scripts.
- The owner is asked only the questions that change what the theory claims, each with the options, what each option costs and a recommended answer.
- After every batch the draft agrees with itself, so the work can stop after any batch.

**Not goals.**

- No edit to the baseline or to the later text.
- No change to the harness: no file under `src/` changes, no existing file under `tests/` changes, and nothing is added to the harness suite in `tests/fable_harness/`. No third kernel mode and no re-keying of line citations. These follow the owner's final approval and are separate work. The one addition under `tests/` is a new folder for the tests of the script that builds the draft (section 8).
- No new social or institutional requirement, and no move on a choice of theory (section 10).
- No rewriting for style. A paragraph with no finding against it stays word for word.

**What would make it a failure even if every step ran.**

- A repair that closes a finding and breaks a derivation or another clause.
- A change in what the theory claims that the owner did not decide.
- A changed paragraph with no finding and no decision behind it.
- New names that are not defined before use, or new clauses that no condition, derivation or attack uses.
- A finding dropped without a stated reason.

## 4. Constraints

- The repository's rules in `CLAUDE.md` apply: neither text is edited; proposals go to `semantics/spec/` for the owner's approval; new open decisions are recorded in the ledger, not in a new file; Marr levels are never conflated with the grain index; front matter on every new file; no model names in any file.
- Nothing is approved until the owner says so. An approval is recorded in the ledger in the owner's words.
- The orchestrating session writes briefs, the specifications of scripts, indexes and the messages to the owner. It does no analysis, drafting or review of the semantics itself. Analysis, drafting and review are done by research agents. A research agent may write and run a short throwaway script for a finite case, as the auditors did; it does not run or import the harness. Anything that runs the harness, and the script that builds the draft, goes to a coding agent.
- The text of the book behind much of the theory stays outside the repository. It is cited by author, year and page and quoted at most thirty words at a time.
- No request is made to any outside model service.
- Quotations of the two texts and of the book use the three forms the quotation script checks (`Baseline line N:`, `Later text line N:`, `Deutsch p. N:`).

## 5. Approaches considered

1. **An amendment list.** One numbered amendment per finding, each approved separately. Small and traceable, but many findings interlock (the nine about background have to be settled together), so approving them one at a time can leave a text that disagrees with itself. It asks the most of the owner's time.
2. **Repair by group, in four batches.** The audit's twelve groups are taken in the order the theory depends on them, three groups to a batch. Clauses that depend on each other are repaired together, later batches build on approved earlier ones, and the owner answers about two dozen questions instead of ruling on fifty-nine amendments. A batch is more to read than one amendment. **Chosen by the owner.**
3. **A fresh restatement.** The cleanest text, but 363 of the baseline's 433 non-empty lines recur word for word in the later text and most have no finding against them; a rewrite puts all of them at risk, loses the line references the specs and the code rely on, and needs a full new audit.

## 6. The four batches

The order follows the dependence order the later text states at its line 718. The groups and their findings are those of section 3 of `semantics/audit/12_later_text_audit/00_index.md`.

| Batch | Groups (index numbers) | Findings | Parts and derivations | Does the kernel cover it |
|---|---|---|---|---|
| 1. The base | 1 background in the fidelity checks; 6 roles and masking; 2 kinds | 16 (4 judged, 12 not) | Parts II and V, with the sentences of Parts 0 and VI that restate them; Derivations 1, 2 and 10 | yes |
| 2. The account | 5 the query, question fidelity, representation and violation; 4 the verdict "unsettled", scope and exclusions; 8 non-circular dependence | 15 (4 judged, 11 not) | mainly Parts III, IV (representation), V and VII, with single lines of Parts II, VI and XIV; Derivation 4 | yes |
| 3. Transports | 3 composition, Derivations 8 and 11 and the category sentence; 12 histories, populations and bounds; 11 the physical module | 13 (1 judged, 12 not) | Parts IV, VIII and XII; Derivations 3, 8 and 11 | no (finite cases only) |
| 4. The reasoner | 7 substantive question construction; 9 undefined names, declared inputs and Derivation 6; 10 the participant setting, groups and Attack F | 15 (3 judged, 12 not) | mainly Parts 0 and IX to XV; Derivations 5 and 6; Attacks E and F | no |

Derivations 7 and 9 are untouched by the audit's findings. They are re-checked only in the final check (section 11).

Each batch also amends the sentences of Part 0 (the summary of claims), Part XIV (declared inputs, indices, dependence order, membership) and Part XV (the attacks) that restate what the batch changed.

Three items the audit left unchecked have a home: what the definitions of output and observation give under an unknown role (batch 1); the six kernel runs listed in section 8 of report 04 (batches 1 and 2); and whether Build at later line 555 already rejects a padded question, which ledger item X4 asked to have tested first (batch 4).

## 7. How one batch runs

One batch at a time. The next batch starts when the owner has approved the one before.

1. **Brief.** The orchestrating session lists the batch's groups, findings, later-text lines, ledger items, register entries and derivations, the decisions already taken, and the draft as it stands.
2. **Analysis (one research agent).** No amendment wording is written at this step.
   - It re-checks every finding of the batch that no sceptic has judged. It tries to refute the finding from the text first. A finding it cannot confirm does not stand. Where a finite case can decide the matter, it writes a short script and keeps it. For a judged finding it takes the sceptic's corrected statement.
   - It sorts every standing finding into one of two kinds. A **wording repair** is determined once the finding is accepted and does not change what the theory claims. A **theory question** has more than one repair consistent with the text, and the repairs differ in what the theory claims.
   - For each theory question it gives two or three options, what each does to every derivation and attack it touches, to the other groups and the later batches, and to what the kernel's two modes return. Every claimed effect on a derivation comes with a proof sketch tied to lines or with a finite case. It recommends one option and says why.
   - It gives the same treatment to each register entry (G-01 to G-08) and each position of the later text on an open ledger item that lives in the batch's Parts: close or leave open, confirm, correct or reverse.
   - Where the kernel covers the Part, it writes a hand-off of the runs that would show what the code does on the cases the options turn on.
3. **Code runs (the coding agent, batches 1 and 2, and elsewhere only if the analysis asks).** It carries out the hand-off: the existing builders, in both modes, on the cases the options turn on, and the runs from report 04 that belong to the batch. A run may call the existing builders from a script kept in the batch's folder; no file under `src/` or `tests/` changes. For each case it reports what each mode returned against what the analysis expected, and it says plainly where the code cannot speak because no mode implements an option.
4. **The owner's questions.** The theory questions are entered in the ledger. The orchestrating session then puts them to the owner in one message: each question in one plain sentence, the options, what each costs, the recommended answer, and what the code shows. The wording repairs are listed in a line each, so the owner can object to any of them. If the owner leaves a question to the recommendation, that is recorded as such and can be reversed later.
5. **Drafting (one research agent).** With the analysis, the code runs and the owner's answers, it writes the batch's amendments (section 8). It then re-checks every derivation and attack the batch touches against the amended text and states each as: holds as stated; holds with a hypothesis that the amended text now states; or not claimed. It re-runs the finite cases on the amended definitions with its own short scripts, which are kept in the batch's folder. It keeps to the economy rule: no new name that is not defined before use, no new clause that nothing uses.
6. **Sceptic (one fresh research agent).** It has two duties. First, to break the batch: for every derivation and attack touched, to look for a counterexample under the amended text, and to check every new or changed clause against the unchanged text for conflict. Second, fidelity: each amendment does what the finding and the owner's decision say and no more, and nothing in what the theory claims changes without a decision. It gives a verdict on each amendment: stands, stands with correction, or does not stand.
7. **One repair round, if needed.** A fresh research agent corrects the amendments the sceptic faulted, and the sceptic's objections are re-checked once. What still fails is reported to the owner as open. It is not papered over.
8. **Assembly and mechanical checks.** A script applies the batch's amendments to the draft. The checks: every old text matched exactly once; quotations; no model name and no mention of the book file; the validator reports no errors; both texts unchanged by checksum; and every finding of the batch has one recorded outcome (amended; no change needed, with the reason; does not stand; turned into a harness follow-up; or left open by the owner's decision).
9. **Hand-over.** The owner gets a one-page summary (what changed and why, the state of each derivation, what the code shows, what the sceptic found and how it was answered, what is still open, the cost) with the files. The owner approves the batch or sends it back.

An approval of a batch means that the next batch builds on its text. It does not make the draft the baseline.

A later batch may reopen an earlier amendment when its own repair needs it. It says so in its hand-over, names the amendment it changes, and its sceptic re-checks the derivations affected.

If the analysis finds a defect that the audit did not list, it is added as a finding with its own id and treated like the others.

## 8. Amendments and the draft

- An amendment works on whole paragraphs. The semantics keeps one paragraph to a line, so a paragraph is a line of the text. An amendment replaces one or more paragraphs, inserts a paragraph after a named one, or deletes one.
- An amendment is written as the exact old text and the exact new text, each in a fenced block, with its id, the later-text lines the old text comes from, the findings it answers, the decision behind it if it changes what the theory claims, the reason, and the derivations it touches. Nobody retypes the semantics: a script takes the two blocks as they stand.
- The draft is generated. A script starts from the body of the later text (its lines 13 to 882) and applies the approved amendments in order. It refuses an amendment whose old text does not occur exactly once in the draft as it then stands. Nobody edits the draft by hand.
- Each batch is drafted against the draft that the batches before it produced.
- The script also writes a difference from the later text (each amendment with its old and new text, and a line-by-line difference) and a map from the later text's lines to the draft's lines, for the re-keying that follows the final approval.
- The script is kept in the repository as `scripts/build_revision_draft.py`, with its tests in a new folder `tests/revision/`, so that anyone can rebuild the draft. The coding agent writes both from a short specification. The harness suite in `tests/fable_harness/` is not touched.
- The notation, the names of the Parts, the labels of conditions and the numbering of derivations stay as the later text has them. A new label is introduced only where a finding requires it.
- A finding about the code (for example that the intermediate representation cannot write a setting) produces no amendment. It goes on a follow-up list for the harness, kept batch by batch.

## 9. The owner's part

- **Per batch, two readings.** First the theory questions (step 4). Then the hand-over (step 9).
- **About two dozen theory questions in all**, on the audit's count: three or four in batch 1, seven in batch 2, four in batch 3 and eight in batch 4, plus the register entries of section 10. The analysis may find that some are settled by the text and that others exist.
- **Decision 1 already points one way for batch 4.** The recommended answers there will follow it (for example, that a license is a status a lone system can hold, and that no new social requirement is added), but each question is still asked.
- **The final approval** comes after the last batch and the final check (section 11).

## 10. The open ledger items Y1 to Y5

- **Y1 (when the later text or a revision of it becomes the baseline).** Not during the batches. The draft becomes the baseline only on the owner's word after the final check. Until then every spec, audit, kernel rule and test stays keyed to the present baseline.
- **Y2 (the twenty positions the later text takes on open ledger items).** Each is confirmed, corrected or reversed in the batch where its clause lives, on the evidence of section 4 of the audit's index. None is left implicit: a position with no finding against it is listed in the hand-over as kept.
- **Y3 (the register's gaps G-01 to G-08).** Each is taken up in the batch where it lives, as a question to the owner of the form "close it this way, or leave it open and say so in the text": G-01 and G-05 in batch 3; G-02, G-03, G-04, G-06, G-07 and G-08 in batch 4.
- **Y4 (the choices of theory T-01 to T-16).** T-02 and T-08 are decided: the theory stays. For the other fourteen the default in this design is that the theory stays where it is. Each batch's questions name, in a line each, the choices that live in its Parts, so the owner can say otherwise. Moving the theory on one of them is not a repair; if the owner wants it, it becomes its own piece of work after the repair.
- **Y5 (how the audit's defects are repaired).** This design.

## 11. After the last batch

1. **Final check.** Two research agents read the whole draft. One takes the formal core (Parts II to VIII and the derivations) and re-verifies every derivation, 7 and 9 included, on the final text. The other takes the rest and the bookkeeping of the whole text: that Parts 0, XIV and XV agree with the body, that every name is defined before use, and that every new clause does work. A sceptic tries to refute whatever they rate serious. What stands is repaired in a short closing batch that runs like the others.
2. **The owner's final approval.** The owner sees the draft, the difference from the later text, the final check and the ledger with every position recorded. The owner then says whether the draft becomes the baseline.
3. **What follows, as separate work with its own plan.** Making the new baseline file on the owner's instruction; re-keying the specs and audits (report 04 counts 456 expanded line references in spec 01, of which 213 can be re-keyed by script); the kernel mode and witnesses that the approved text needs, from the harness follow-up lists; tests before and after.

## 12. Files

Everything the revision writes goes under `semantics/spec/05_revision/`.

- `00_index.md`: the state of each batch, the decisions, and a table from every finding to its outcome.
- `batch_1/` to `batch_4/` (and `closing/` if the final check needs it): `01_analysis.md`, `02_code_runs.md` where there are any, `03_amendments.md`, `04_verdicts.md`, `05_harness_follow_up.md`, and `scripts/`.
- `draft/`: the generated draft, the difference from the later text and the line map. The draft's header says that it is generated, that it is not the baseline and that it is not edited by hand.
- `final_check/`: the two reports and the sceptic's verdicts.

The ledger gets the questions and the decisions. `semantics/README.md`, `CLAUDE.md` and `CHANGELOG.md` get a pointer when the first batch's files are committed. The script that builds the draft is `scripts/build_revision_draft.py`, with its tests in `tests/revision/`.

## 13. Cost and stopping rules

- The revision has used 8.69 million tokens so far (reading and reporting).
- A batch is expected to take 1.1 to 1.5 million tokens: the analysis, the code runs, the drafting, the sceptic and, if needed, the repair round. The final check is expected to take 1 to 1.4 million. In all, about 5 to 7.5 million. Two earlier estimates in this revision came to about half of what was used, and one was about a quarter too high.
- The cost of each batch is reported in its hand-over.
- If a batch passes 2 million tokens, the work stops and the owner is told before anything more is run.
- The owner can stop after any batch. The draft at that point is consistent and says which groups it has repaired.

## 14. Calls made in this design that the owner has not made

The owner can overrule any of them on reading.

1. The theory questions of a batch are answered before any wording is drafted for it.
2. The fourteen undecided choices of theory default to "the theory stays", and moving on one is separate work after the repair.
3. The register's eight gaps are taken up inside the batches, two in batch 3 and six in batch 4.
4. Findings about the code go on a follow-up list. No code changes during the revision.
5. The draft becomes the baseline only at the final approval. Re-keying, the kernel and the tests come after that, as separate work.
6. One sceptic per batch, with the duty to break it and the duty of fidelity. Whether every new clause does work is checked by the drafter's rule and again in the final check.
7. One batch at a time, and a stop at 2 million tokens in a batch.
8. Everything the revision writes goes under `semantics/spec/05_revision/`, except the script that builds the draft and its tests.
9. "What the code shows" means, during the revision, what the kernel's two existing modes return and where a repaired clause agrees with a mode, differs from both or has no code. Testing the amended definitions in the kernel needs a new mode. That waits for the final approval, because the repository's rule is that a spec is audited before production harness code is written.
10. Research agents run their own short finite-case scripts. Only the coding agent runs the harness.

## 15. Left to the plan

The exact file formats; the briefs for the analyst, the coding agent, the drafter and the sceptic; the orchestration script; the specification and tests of the script that builds the draft; the table of ledger items and of the later text's twenty positions by batch; the mechanical checks as commands; and the wording of the pointers in the README, the agent instructions and the changelog.
