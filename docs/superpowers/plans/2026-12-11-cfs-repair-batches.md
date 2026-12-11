---
title: "CFS revision: repair of the later text in four batches (implementation plan)"
date: 2026-12-11
status: "in progress. The owner approved the design on 2026-12-11. On the same day the owner asked for the work to be carried through and to read the finished text (ledger, Decision 4), so the batches no longer wait for the owner's answers or approval; see the note under the goal"
method: "LLM-assisted plan, written from the approved design."
spec: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
---

# CFS Repair Batches Implementation Plan

> **For agentic workers:** the orchestrating session carries this plan out task by task. Research agents analyse, draft and review. A coding agent writes and runs code. The orchestrating session writes briefs, indexes and messages to the owner, and does no analysis, drafting or review of the semantics itself. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce a draft revised text of the Claude Fable Semantics by repairing the later text group by group, in four batches, with every changed paragraph tied to a finding and every change of theory tied to a decision of the owner.

**Architecture:** Each batch runs the same pipeline: analysis, code runs, the owner's answers, drafting, a sceptic, one repair round, assembly, the owner's approval. Amendments are exact old and new paragraphs in a fixed file format; a script builds the draft from the later text and the amendments, so nobody retypes the semantics. One orchestration script holds the briefs; its batch table is a JSON file.

**Tech Stack:** Markdown files under `semantics/spec/05_revision/`; Python 3 standard library for `scripts/build_revision_draft.py` and `scripts/check_quotations.py`; pytest for `tests/revision/`; a workflow script in `workflows/`.

**Spec:** `docs/superpowers/specs/2026-12-10-cfs-revision-design.md`. Read it with this plan.

**Changed after the plan was written (ledger, Decision 4, 2026-12-11).** The owner reads the finished text and is not asked each batch's questions first. In Task 4 and the tasks that repeat it: step 4 enters the questions in the ledger with the recommended answer marked "left to the recommendation" and does not wait; step 9 is a short note of progress, and the hand-over comes once, after Task 8. The orchestration script has the stages `analysis`, `drafting` and `repair` (the repair round and its re-check are a separate run, so that the amendments as drafted and the sceptic's verdicts are committed first). In Task 9 the repaired text is put in place as `semantics/claude_fable_semantics.md` with a plain header and no version history in it, unless the final check leaves a serious defect standing; the owner then reads it and hands over notes. No amendment writes anything about the document's history into the text.

## Global Constraints

- `semantics/claude_fable_semantics.md` and `semantics/claude_fable_semantics_later_text.md` are never edited. Checksums: baseline `5a5bb9878bc4e2eb…`; body of the later text (`tail -n +13`) `bfd540c9d9e85b4ab6cc09b86510adfecdff9599de1c2565bb72a71ed9679c24`.
- No file under `src/` changes. No existing file under `tests/` changes. Nothing is added to `tests/fable_harness/`. The only addition under `tests/` is `tests/revision/`.
- No file names a model or a model version. Provenance says "LLM-assisted".
- New open decisions go in the ledger (`semantics/spec/04_decision_brief.md`, section 8). The owner's answers are recorded there in the owner's words.
- Research agents write no amendment wording at the analysis step. They may write and run short standard-library scripts for finite cases; they do not run or import the harness.
- The book's text stays outside the repository; it is quoted at most thirty words at a time, by author, year and page.
- No request to any outside model service.
- One batch at a time. If a batch passes 2 million tokens, stop and tell the owner.
- Every commit ends with the two attribution lines of this session.

## Review Focus

Failure modes the design implies and no later step would catch by itself. Each has a test or a check in the task that owns it.

1. An old text that matches part of a longer paragraph, or matches twice (short lines such as a rule or a heading). Expected: the build refuses, naming the amendment. (Task 1 tests 3 and 4.)
2. An amendment that targets text an earlier amendment produced. Expected: applied in file order against the draft as it then stands. (Task 1 test 8.)
3. Backslashes, backticks, pipes, list markers and trailing spaces inside a fenced block. Expected: taken verbatim. (Task 1 test 14.)
4. The later text changing on disk. Expected: the build stops on a checksum mismatch before writing. (Task 1 test 12.)
5. A finding of a batch with no recorded outcome, or a changed paragraph with no finding. Expected: the outcome table of step 8 lists every finding of the batch exactly once, and the draft differs from the later text only where an amendment says so (true by construction; the difference file shows it). (Task 4, step 8.)

## File Structure

| Path | Responsibility |
|---|---|
| `scripts/build_revision_draft.py` | Parse amendment files, apply them to the body of the later text, write the draft, the difference and the line map. |
| `scripts/check_quotations.py` | Check quotations written in the four checked forms against the baseline, the later text, the draft and (when given) the book text. |
| `tests/revision/test_build_revision_draft.py`, `tests/revision/test_check_quotations.py` | Tests of the two scripts. |
| `workflows/revision_batch.js` | The briefs and the pipeline for the stages `analysis`, `drafting` and `final`. Model names come in through `args`. |
| `workflows/revision_batches.json` | The batch table: groups, findings, lines, ledger items, register entries, positions, choices of theory, runs. |
| `semantics/spec/05_revision/00_index.md` | State of each batch, decisions, finding-to-outcome table. Written by the orchestrating session from the agents' structured results. |
| `semantics/spec/05_revision/batch_N/01_analysis.md` | The analyst's report. |
| `semantics/spec/05_revision/batch_N/02_code_runs.md` | The coding agent's report (batches 1 and 2, and elsewhere only if asked). |
| `semantics/spec/05_revision/batch_N/03_amendments.md` | The drafter's amendments, in the format of Task 1. |
| `semantics/spec/05_revision/batch_N/04_verdicts.md` | The sceptic's verdicts. |
| `semantics/spec/05_revision/batch_N/05_harness_follow_up.md` | What the harness would need; no code changes now. |
| `semantics/spec/05_revision/batch_N/scripts/` | Finite-case scripts (research agents) and `code_runs/` (coding agent). |
| `semantics/spec/05_revision/draft/` | Generated: `cfs_revision_draft.md`, `difference_from_later_text.md`, `line_map.tsv`. |

## The amendment file format (used by Tasks 1, 2 and 4)

Anything outside an amendment block is prose and is ignored by the script. An amendment block is:

```
### Amendment 1.03

- kind: replace
- later lines: 336
- findings: A-01, A-10
- decision: R1.1
- derivations: 1, 2
- reason: One or two sentences on one line.

OLD
~~~text
(whole lines of the draft as it stands, exactly)
~~~

NEW
~~~text
(whole lines that take their place)
~~~
```

- `kind` is `replace` (blocks `OLD` and `NEW`), `insert_after` (blocks `ANCHOR` and `NEW`; the new lines go after the anchor, separated from it by one blank line) or `delete` (block `OLD`; the lines go, and one adjacent blank line with them).
- An id is `batch.number`, optionally with a letter (`1.03`, `1.03a`). Ids are unique across all files given to one build.
- `decision` is the id of a question the owner answered (`R1.1`) or the word `wording`.
- `later lines` names repository lines of the later text, or `amendment 1.02` when the old text was produced by an earlier amendment. It is for the reader; the script reports it and does not interpret it.
- A block's content is one or more whole lines. It may contain blank lines inside it, not at its ends.
- `OLD` or `ANCHOR` must occur exactly once in the draft as it stands, as a run of whole lines.

---

### Task 1: The scripts that build the draft and check quotations

**Files:**
- Create: `scripts/build_revision_draft.py`, `scripts/check_quotations.py`
- Test: `tests/revision/__init__.py`, `tests/revision/test_build_revision_draft.py`, `tests/revision/test_check_quotations.py`

**Interfaces (produces):**
- `parse_amendments(text: str, source: str) -> list[Amendment]`; `Amendment` is a dataclass with `id, kind, later_lines, findings, decision, derivations, reason, old, new, anchor, source` (`old`, `new`, `anchor` are `list[str] | None`).
- `apply_amendments(body: list[str], amendments: list[Amendment]) -> tuple[list[str], list[str]]`: the new lines, and for each new line its origin (`L<repository line of the later text>` or `A<amendment id>`). Raises `AmendmentError` with the amendment id and one of the reasons `not found`, `found N times`, `malformed`.
- Command line: `python3 scripts/build_revision_draft.py --later PATH [--amendments FILE ...] --out DIR --date YYYY-MM-DD [--check] [--expect-sha256 HEX]`. The body is the later text from its line 13. Exit 0 on success, 2 on any failure, with a message that names the amendment. `--check` validates and writes nothing. `--expect-sha256` defaults to the checksum in Global Constraints and is compared with the body before anything else.
- Output files in `DIR`: `cfs_revision_draft.md` (a front matter block of fixed length that says the file is generated, is not the baseline and is not edited by hand, then one blank line, then the body); `difference_from_later_text.md` (front matter, a table of the amendments, each amendment's old and new text, then a unified difference of the two bodies in one fenced block); `line_map.tsv` (columns `later_line`, `draft_line`, `status`, where status is `same`, `replaced by ID`, `deleted by ID` or `inserted by ID`).
- Command line: `python3 scripts/check_quotations.py --baseline PATH --later PATH [--draft PATH] [--book PATH] FILE ...`. It checks the forms `Baseline line N: "…"`, `Later text line N: "…"`, `Draft line N: "…"` and `Deutsch p. N: "…"` (ranges `N to M` and `N-M` allowed). A quotation passes when its letters and digits, in order, occur at the stated line or page, one either side allowed; an ellipsis splits a quotation into pieces that must each occur; a quotation of more than thirty words fails. A book quotation with no `--book` is counted as not checked, not as a failure. It prints one line of counts per file, lists failures with file and line, and exits 1 if any quotation failed. The working checker this ports is given to the coding agent as a reference.

- [ ] **Step 1: Write the failing tests** (`tests/revision/`, on small made-up texts in `tmp_path`, plus one test on the real later text).

  1. `test_no_amendments_reproduces_body_byte_for_byte`
  2. `test_replace_one_paragraph`
  3. `test_replace_rejects_partial_line_match`
  4. `test_old_text_found_twice_is_rejected`
  5. `test_old_text_not_found_names_the_amendment`
  6. `test_insert_after_adds_one_blank_line_then_the_paragraph`
  7. `test_delete_removes_paragraph_and_one_blank_line`
  8. `test_later_amendment_can_target_text_of_an_earlier_one`
  9. `test_duplicate_ids_rejected`
  10. `test_malformed_block_rejected` (no closing fence; unknown kind; a required field missing)
  11. `test_line_map_marks_same_replaced_deleted_inserted`
  12. `test_checksum_mismatch_stops_before_writing`
  13. `test_check_mode_writes_nothing`
  14. `test_fence_content_is_verbatim` (backslashes, backticks, pipes, a line starting with `- `, trailing spaces)
  15. `test_real_later_text_round_trip` (no amendments; the body of the draft equals `tail -n +13` of the later text and has the recorded checksum)
  16. Quotation checker: one passing and one failing quotation for each of the four forms; a thirty-one-word quotation fails; a book quotation without `--book` is "not checked"; exit codes 0 and 1.

- [ ] **Step 2: Run them and see them fail.** `.venv/bin/python -m pytest tests/revision -q -p no:cacheprovider`. Expected: failures for missing modules.
- [ ] **Step 3: Write the two scripts.** Standard library only.
- [ ] **Step 4: Run the tests and see them pass.** Same command; expected: all pass. Then `git status --short src tests/fable_harness` prints nothing.
- [ ] **Step 5: Review and commit.** The orchestrating session reads the diff, runs the tests itself and commits.

### Task 2: The orchestration script and the batch table

**Files:**
- Create: `workflows/revision_batch.js`, `workflows/revision_batches.json`

- [ ] **Step 1: Write `workflows/revision_batches.json`** with one object per batch from the tables in Tasks 4 to 7.
- [ ] **Step 2: Write `workflows/revision_batch.js`.** `args`: `root`, `title` (the research-notes folder), `date`, `stage` (`analysis`, `drafting`, `final`), `batch` (one object of the table), `decisions` (the owner's answers, for `drafting`), `models` (`research`, `coding`). Stages:
  - `analysis`: the analyst, then (when the batch has kernel coverage or the analyst asks) the coding agent with the analyst's hand-off.
  - `drafting`: the drafter, then the sceptic, then, only if the sceptic faulted something, a repair agent and a re-check of the faulted items.
  - `final`: two readers of the whole draft, then a sceptic on what they rate serious.
  Each brief states the design's rules for its step (design section 7), the reading list, the output file with its front matter, and a structured result (findings with status and kind; questions with options and the recommendation; amendments with ids; verdicts).
- [ ] **Step 3: Check it.** `node --check` on the script wrapped as a module; a dry run that prints each brief for batch 1; grep for model names (none).
- [ ] **Step 4: Commit.**

### Task 3: The revision folder and the pointers

**Files:**
- Create: `semantics/spec/05_revision/00_index.md`
- Modify: `semantics/README.md` (a row for `spec/05_revision/`), `CLAUDE.md` (one sentence in the last paragraph), `CHANGELOG.md`, `semantics/spec/04_decision_brief.md` (section 8: a pointer, and a table "Questions of the repair batches" that the batches fill)

- [ ] **Step 1: Write the index** with front matter, the batch table of the design, an empty decisions list and an empty finding-to-outcome table.
- [ ] **Step 2: Add the pointers.**
- [ ] **Step 3: Run the mechanical checks (below) and commit.**

### Task 4: Batch 1, the base

| | |
|---|---|
| Groups | 1 background in the fidelity checks; 6 roles and masking; 2 kinds |
| Findings | Group 1: A-01, A-02, A-07, A-10, A-11, A-14, D-05, D-06, D-07. Group 6: A-09, D-03, D-08, D-12. Group 2: A-13, B-01, C-03 |
| Judged | A-01 stands (serious); A-02 and B-01 stand with correction; D-03 is not a defect of the text |
| Derivations | 1, 2 and 10 |
| Ledger | A7, A8, A11, C7, X1, B4, B1 (CFS-S02, S03, S04, S06) |
| Positions of the later text (Y2) | A7 option 3; A11 option 2; X1; B1 parts S02, S03, S04, S06 |
| Comparer's problems | 1, 2, 13 |
| Choices of theory (default: stays) | T-03 |
| Left unchecked by the audit | what output and observation give under an unknown role; whether the chained and the full background joins ever differ on a suite witness |
| Kernel runs from report 04, section 8 | run 2 (D-03), run 3 (D-08), run 4 (D-07), and the two-port case of A-01 in both modes |
| Questions the audit expects for the owner | whether the check of a single component carries background, and if so whether a signature includes it or the corollary is limited; whether Derivation 10's extended contract is exchange-closed; whether the unedited pair at every compared boundary must be in the contract |

- [ ] **Step 1: Brief.** The batch's object in `workflows/revision_batches.json`.
- [ ] **Step 2: Analysis and code runs.** Run the script with `stage: "analysis"`. Outputs: `batch_1/01_analysis.md`, `batch_1/02_code_runs.md`, scripts.
- [ ] **Step 3: Check the outputs.** Mechanical checks; every finding of the batch appears once in the analyst's table with a status and a kind; no amendment wording in the analysis; `git status --short src tests` prints nothing. Where a code run disagrees with what the analysis expected and a recommendation rests on it, a research agent re-judges that recommendation before the owner is asked.
- [ ] **Step 4: The owner's questions.** Enter them in the ledger as R1.1, R1.2 and so on. Commit and push. Put them to the owner in one message (design section 7, step 4). Record the answers in the ledger in the owner's words.
- [ ] **Step 5: Drafting, sceptic, repair round.** Run the script with `stage: "drafting"` and the answers. Outputs: `batch_1/03_amendments.md`, `batch_1/04_verdicts.md`.
- [ ] **Step 6: Assembly.** `python3 scripts/build_revision_draft.py --later semantics/claude_fable_semantics_later_text.md --amendments semantics/spec/05_revision/batch_1/03_amendments.md --out semantics/spec/05_revision/draft --date <today>`. Expected: exit 0.
- [ ] **Step 7: Harness follow-up.** Write `batch_1/05_harness_follow_up.md` from the structured results.
- [ ] **Step 8: Checks and index.** Mechanical checks; the outcome table lists every finding of the batch exactly once (amended; no change needed, with the reason; does not stand; harness follow-up; left open by the owner's decision); every amendment whose `decision` is not `wording` names a question the owner answered. Update `00_index.md`, the changelog and the plan's cost line. Commit and push.
- [ ] **Step 9: Hand-over.** One page to the owner with the files (design section 7, step 9). Record the approval, or the points sent back, in the ledger.

### Task 5: Batch 2, the account

Same steps as Task 4, drafted against the draft that batch 1 produced.

| | |
|---|---|
| Groups | 5 the query, question fidelity, representation and violation; 4 the verdict "unsettled", scope and exclusions; 8 non-circular dependence |
| Findings | Group 5: A-06, B-06, B-07, B-08, B-14, D-01. Group 4: A-03, A-05, A-08, B-12, D-02, D-09, D-11. Group 8: D-04, D-15 |
| Judged | A-03 and D-04 stand with correction; D-01 and D-02 are not defects of the text |
| Derivations | 4 |
| Ledger | A2, A3, A4, A5, A6, A10, A12, B3, B6, B9, B1 (CFS-S01, S05, S08) |
| Positions (Y2) | A3 option 3; A4 option 2; A12 option 1; B3 option 1; B6 option 1; B9 touched; X3; B1 parts S05, S08 |
| Comparer's problems | 3, 4, 5, 6, 8, 9 |
| Choices of theory | T-10, T-11, T-16 |
| Kernel runs from report 04 | run 1 (D-01), run 5 (D-02), run 6 (D-11) |
| Questions expected | whether the interpretation in (R) is the transport's own translation; whether a violation is a failure of fidelity or of the expectation; how unsettled combines with failed; which outcome a missing scope gets; whether an unjustified exclusion blocks an account; what an uncovered failure does to a graded standard; whether the text states a test for restatement, adopts a named reading or says the clause is a judged one |

### Task 6: Batch 3, transports

Same steps, without code runs unless the analysis asks for one.

| | |
|---|---|
| Groups | 3 composition, Derivations 8 and 11 and the category sentence; 12 histories, populations and bounds; 11 the physical module |
| Findings | Group 3: B-02, B-03, B-04, B-10, B-15, D-14. Group 12: B-05, B-11, B-13, C-15. Group 11: B-09, C-08, C-09 |
| Judged | B-02 stands with correction |
| Derivations | 3, 8, 11, the category sentence, graded composition |
| Ledger | X2, X8, X16, B7, B8, B1 (CFS-S09) |
| Positions (Y2) | X2; X8; X16; B7 option 1; B8 option 1; B1 part S09 |
| Register entries (Y3) | G-01, G-05 |
| Comparer's problems | 7, 10, 11 |
| Choices of theory | T-13, T-14, T-15 |
| Questions expected | which reading of the restricted assembled source is meant; when the population must be fixed; which classification stands when normal conditions and operating conditions disagree; whether the decomposition is supplied or declared |

### Task 7: Batch 4, the reasoner

Same steps. Decision 1 of the owner applies: no new social or institutional requirement; the recommended answers follow it and each question is still asked.

| | |
|---|---|
| Groups | 7 substantive question construction; 9 undefined names, declared inputs and Derivation 6; 10 the participant setting, groups and Attack F |
| Findings | Group 7: A-04, C-01, C-04, C-14, D-13. Group 9: C-02, C-06, C-10, C-11, C-12. Group 10: A-12, C-05, C-07, C-13, D-10 |
| Judged | A-04 and C-02 stand with correction; C-01 turns on the owner's intent |
| Derivations | 5, 6; Attacks E and F |
| Ledger | X4, X7, X9, X11, X12, X13, X14, B10, B1 (CFS-S07; S10, S11 and S12 omitted by the later text) |
| Positions (Y2) | X4; X7; X12; B10; B1 part S07 and the three omissions |
| Register entries (Y3) | G-02, G-03, G-04, G-06, G-07, G-08 |
| Comparer's problems | 12, 13 |
| Choices of theory | T-01, T-04, T-05, T-06, T-07, T-09, T-12 (T-02 and T-08 are decided) |
| Left unchecked by the audit | whether Build at later line 555 already rejects a padded question |
| Questions expected | whether a contrast the query never reads is substantive question construction; which prior contract counts as the closest; whether a license is a status a lone system can hold; whether the five institutional conditions are conditions or a record; whether the list of declared inputs is open; whether the setting's factors are part of the target; whether deployment and newness are relative to the setting; what Attack F is meant to expose |

### Task 8: The final check

- [ ] **Step 1:** Run the script with `stage: "final"` on the assembled draft: one reader on Parts II to VIII and all eleven derivations; one on the rest and on the agreement of Parts 0, XIV and XV with the body, names defined before use, and whether every new clause does work; a sceptic on what they rate serious.
- [ ] **Step 2:** What stands is repaired in a closing batch that runs like Task 4, steps 5 to 9.
- [ ] **Step 3:** Update the ledger so that every item the draft settles records the position taken.

### Task 9: The owner's final approval

- [ ] Hand the owner the draft, the difference from the later text, the final check and the ledger. Record the answer. What follows an approval (the new baseline file, re-keying, the kernel mode, the witnesses) is separate work with its own plan.

## Mechanical checks (run before every commit that adds revision files)

```bash
cd /home/user/Computational-Semantics
make validate                                   # expect: 0 errors
sha256sum semantics/claude_fable_semantics.md   # expect: 5a5bb9878bc4e2eb...
tail -n +13 semantics/claude_fable_semantics_later_text.md | sha256sum   # expect: bfd540c9d9e85b4a...
python3 scripts/check_quotations.py --baseline semantics/claude_fable_semantics.md \
  --later semantics/claude_fable_semantics_later_text.md \
  [--draft semantics/spec/05_revision/draft/cfs_revision_draft.md] FILES   # expect: exit 0
git status --short src tests/fable_harness      # expect: no output
```

Also: no model name, no machine path and no mention of the book file in any new file; the key-leak check of the earlier plan before any commit that touches `docs/` or `.superpowers/`.

## Cost

| Step | Estimate | Used |
|---|---|---|
| Batch 1 | 1.1 to 1.5 million tokens | |
| Batch 2 | 1.1 to 1.5 million | |
| Batch 3 | 1.1 to 1.5 million | |
| Batch 4 | 1.1 to 1.5 million | |
| Final check | 1 to 1.4 million | |

The revision had used 8.69 million tokens before this plan.
