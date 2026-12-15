---
title: "Attack round on the rule against an answer that moves only when it is overwritten"
created: 2026-12-15
status: draft
method: "LLM-assisted. Two research agents attacked the rule independently, each reading only the five paragraphs and the draft. The orchestrating session ran their scripts, checked what each agent had read, and wrote this index. No third party has checked the findings."
text: "semantics/spec/05_revision/draft/cfs_revision_draft.md as the closing batch left it (draft lines 121, 354, 362, 370 and 729; the five paragraphs are in piece.txt)"
layer: semantics (attack on a rule of the revision draft; see ADR-0005)
---

# Attack round on the rule against an answer that moves only when it is overwritten

## 1. What this folder is

The owner's Decision 5 asked for a rule a machine can check that excludes an account whose
answer moves only when it is overwritten, and said that the rule would be attacked again. The
closing batch of the revision drafted the rule (question R5.1 of the decisions ledger,
`semantics/spec/04_decision_brief.md`). This folder records a first attack on the rule as it
stands in the draft, run on 2026-12-15 as part of a trial the owner asked for.

Two agents worked apart on the same brief. Each read only `piece.txt`, the five paragraphs of
the draft that state the rule (draft lines 121, 354, 362, 370 and 729), and the draft itself.
Neither read the earlier audits, the batch files or the code. The brief asked for tricks (a
non-account that passes), refusals (a genuine account that fails), faults of wording and idle
words, with a script for each finding where a script can show it.

Nothing here changes the text, and nothing here is approved. The findings are for the
analysis that follows the owner's own attack results.

## 2. Files

| File | What it is |
|---|---|
| `piece.txt` | The five paragraphs as the closing batch left them. |
| `round_1/report.md`, `round_1/scripts/` | The first agent's report (findings F1 to F10) and its five scripts with their shared checker `ncd.py`. |
| `round_2/report.md`, `round_2/scripts/` | The second agent's report (findings F1 to F7) and its script. This agent also ran one swap trial with blind readers on the witness clause. |

Each script exits 0 and every claim line it prints ends in `HOLDS`: 54 claim lines in round 1
and 9 in round 2. Run one with `python3 NAME.py` from its own folder.

The reports are filed as they were handed in. In them "arm 1" and "arm 2" are rounds 1 and 2,
and "the pack" is a set of working rules of the owner's for testing whether each part of a piece
does work, which round 2 was asked to use beside the brief. The pack is not in the repository.
The last two sections of round 2's report are about that trial and not about the rule.

## 3. The findings side by side

| What was found | Kind | Round 1 | Round 2 | How it is shown |
|---|---|---|---|---|
| A component that restates the answer can be written so that the sentence of draft line 354 on "a replaced component [that] fixes a port" does not reach it; it then passes every condition a machine can check | trick | F1: a component that fixes no single port (u = v beside y = [u = v]) | F1: a relay (y = 1 copied through x = y and q = x, and the edit replaces x = y) | Each round's script. It holds on the reading that the judgment is needed only in the case that sentence names (see the seventh row). |
| A query whose reading reads the pair, which draft line 348 allows, gives an answer that moves when an idle component is overwritten | trick | F2 | not found | Round 1's script only. |
| The sentence "the block witness shows that active organization does work under change" is false where the edit also replaces a background component, and draft line 356 is then not delivered | wording | F3 | not found | Round 1's script only. |
| A genuine production account whose contrasts only change inputs is refused, since inputs are background | refusal | F4 | not found | Round 1's script only. |
| A genuine account whose contrast edits the law that assigns the read port is refused, and Attack B (draft line 729) does not name the case | refusal | F5 | F2 | Both scripts. |
| The words "replaces no component that assigns such a port and" change no verdict, because every assigner must already constrain what it assigns | idle words | F6: 87,408 small organizations | F3: 15,358 small organizations; in the swap trial two blind readers found no other place in the five paragraphs that leans on the words | Both scripts, and the trial. |
| Draft lines 354 and 362 disagree on when the judgment of structural non-restatement is needed | wording | F7 | F5 | Argued from the quoted words. |
| "Fixes a port" and "follows only through other components" are not defined, and the readings give different verdicts | wording | F8 | F4 | Argued; round 1's script shows the verdicts differ. |
| "Block" is undefined in Part V, and the pair's edit is an edit of the target where the components replaced are the candidate's | wording | F9 | F6 | Argued from the quoted words. |
| "While preserving the other boundary conditions" changes no verdict | idle words | F10 | F7 (a guess) | Argued; no script. |

Seven of the ten were found by both agents working apart. Three were found by round 1 alone.

## 4. Limits

- Each script encodes its own agent's reading of the rule. The orchestrating session ran the
  scripts and did not check the readings.
- Every case uses the identity transport from an organization to itself, with one boundary.
  Neither round reached transports that are not the identity, contracts with several
  boundaries, or set-level queries.
- Neither round checked that its cases satisfy every other condition of an account.
- The swap trial tested one clause. Its two rewordings were written by the agent that made
  the claim, which the trial's own rules call a weaker test than rewordings written by
  someone else.
