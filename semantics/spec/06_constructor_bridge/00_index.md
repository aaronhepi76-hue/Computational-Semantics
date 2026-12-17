---
title: "Constructor bridge: index of the proposal"
created: 2026-12-16
status: draft
method: "LLM-assisted. Written by the orchestrating session from the three files of this folder, the reports of the audit rounds and the log of their cost. It records the state of the work. It decides nothing, and the repository owner has not reviewed it."
ledger: "semantics/spec/04_decision_brief.md (section 8, last subsection)"
text: "semantics/claude_fable_semantics.md (not edited)"
layer: semantics (proposal for a constructor above the checker; see ADR-0005)
---

# Constructor bridge: index of the proposal

Nothing in this folder edits the canonical text, a spec, the kernel or the tests, and no code has been written
for it. Nothing in it is approved until the owner says so.

## 1. What this folder is

The owner asked for "a strong theory that builds the bridge between the semantics and an actual constructor",
with "clear buildable milestones" that an agent can in fact build, and then for revision and audit cycles on
it "until the revisions become pedantic". The constructor is the layer above the checker: it
takes a problem and helps produce and vary candidate accounts, which the checker then judges.

| File | What it holds |
|---|---|
| `01_bridge_theory.md` | The theory: what the semantics gives a constructor, the six parts of one, why recombination does not make a part, what the semantics does not state and a constructor needs (candidates S-1, S-2, S-3, S-5, S-6), what is not known, what cuts against the theory, and twelve decisions that are the owner's (its section 9). |
| `02_milestones.md` | Eleven milestones, M1 to M10 with M6b after M6, each with what the harness already has of it, what is built, a test, what it leaves out, and what shows an agent can do it; the table of files that have to be brought into the repository first; the proposal for a first case. |
| `03_evidence_from_build_sessions.md` | What the other two files rest on: the sixteen build sessions of 2026-12-16 and the trials run during the audit rounds (its sections 6 to 6d), and a table of which claim rests on what (its section 7). |

## 2. How it was checked

One agent drafted and revised; every round was read by agents who had not seen the proposal before, each with
one job. The jobs were: the proposal against the canonical text, the specs and the code; the proposal against
the record of the build sessions, re-running what it cites; an attempt to build the first milestones from the
document alone (rounds 2 and 4); and a reading of two versions of a passage by readers given no context
(round 3). A finding was counted when it changed a claim or what gets built.

| Round | Readers' jobs | Findings that change a claim or a build |
|---|---|---|
| 1 | text and code; evidence | 29 |
| 2 | trial build of M1 and M5; text and code | 39 |
| 3 | evidence; two versions of a passage read apart | 14 |
| 4 | trial build of M1 and M5; text and code | 32 |
| 5 | text and code; evidence | 23 |
| 6 | text and code; evidence | 15 |
| 7 | the passages changed in revision 6 only | 5 |
| 8 | the passages changed in revision 8 only (the owner's answers and two changes) | 18 |
| 9 | the passages changed in revision 10 only (two further answers from the owner) | 8 |

The fifth revision was a consolidation: statements that had been rewritten in most rounds left the theory, runs
and counts moved to the evidence file, and the milestones were set to measure and report under stated readings
where the text does not fix one. The sixth and seventh revisions were corrections only. The seventh revision
was checked against its diff by the orchestrating session and was not read by a further agent.

On 2026-12-17 the owner answered two of the decisions (natural selection is the first case; the constructor is
for candidates, with credited construction later) and said of two changes put to them: "Work those two changes
into the proposal now". The eighth revision wrote them in: a search for a world that separates two accounts
that tie (theory section 4.4a, milestone M6b), and a narrower rule on inputs (theory section 4.3: the machine
or the model may propose any input, the record says who wrote it, each is fixed before the run that reads it,
and only the admission of a world as evidence is kept outside the machine). A reader of the changed passages
found 18 points, most of them that M6b could not be built as written; the ninth revision corrected them and was
checked against its diff by the orchestrating session, not by a further agent. M6b has not been built in
trial, and the owner has not reviewed the wording of either change.

The owner then answered the two readings that revision had marked as the proposal's own: "background" in a tie
means the background stated for the target, and "more distinctive variations" means both the worlds and the
accounts, "But only if the verifiers output can be used as evidence or refuting competing explanations". The
tenth revision wrote these in (four reasons for a tie in theory section 4.4a and M6b; operators recorded as
blind or directed in section 4.4 and M6). A reader found 8 points, and the eleventh revision corrected them and
was checked against its diff by the orchestrating session. The owner's condition can be read two ways, both set
out in section 4.4 and put to the owner in section 9, item 8; no directed operator is built until that is
settled.

The trial build of round 4 passed the tests the proposal then stated for M1 (98 assertions) and M5 (35
assertions), and a second agent re-ran it with identical cells. The text of M1 and M5 has been revised since,
and the clauses added since have not been built; each milestone lists them under "Shown doable by".

The readers' reports, the revision notes and the trial builds are working material kept outside the tracked
repository. The files a milestone needs from there are listed, with their sha256 prefixes, in the table "What
has to be brought in first" of `02_milestones.md`; bringing them in is for the owner to approve.

## 3. What waits for the owner

The twelve decisions of `01_bridge_theory.md`, section 9, of which the owner has answered items 1 and 3, and
the candidates S-1, S-2, S-3, S-5 and S-6 of its section 6. They are recorded in the ledger, `semantics/spec/04_decision_brief.md`, in the last subsection of
its section 8. Under the repository's rule that formal specs are audited before production code is written, no
milestone that adds production code starts before its own specification has been written and audited (M2 is
the first).
