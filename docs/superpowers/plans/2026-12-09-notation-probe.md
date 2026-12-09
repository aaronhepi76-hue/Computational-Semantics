---
title: "Notation probe: protocol for a throwaway experiment before the interface design"
date: 2026-12-09
status: approved
method: "LLM-assisted protocol. The owner asked for the experiment on 2026-12-09, supplied the three questions and a cloud-model API credit. Prompts, panel rule and scoring rubric are fixed here before any data is collected."
---

# Notation Probe Protocol

> **For agentic workers:** this is a spike. Its code is throwaway and lives only in the spike folder. Steps use checkbox (`- [ ]`) syntax for tracking. One task at a time.

**Goal:** Find out, before the interface is designed, what LLMs of different sizes write when asked to put the owner's three questions into formal form: which notation they reach for, which pieces of structure they supply, what they do with what the question leaves unstated, and whether what they write fits small finite tables in the existing kernel.

**Why:** Three audits (`.superpowers/audit/2026-12-09-interface-research/`, not committed) left two things open that only data can settle: whether an LLM writes an unfamiliar notation well (so the notation should be derived from what LLMs write unprompted), and whether the three questions fit the kernel's table-based evaluator (which sets the starting subset). This phase is elicitation only. A later phase that tests a candidate notation is outside this protocol.

**Not in this protocol:** a parser, a candidate notation, any change under `src/` or `tests/`, any change to specs.

## Global Constraints

- Spike folder: `docs/superpowers/spikes/2026-12-09-notation-probe/` (create it). Everything this protocol produces goes there: `README.md` (with front matter), `probe/` (scripts), `data/` (raw and coded results, JSON Lines), `report.md`. Nothing under `src/`, `tests/` or `semantics/` changes.
- The API key is in `/root/.claude/uploads/f1a4e54b-aa4a-501e-b199-8682b331c916/6ae09d8a-api.txt`. Scripts read it from the environment variable `OLLAMA_API_KEY`; the shell sets it at run time with `export OLLAMA_API_KEY="$(tr -d '\n\r ' < <that file>)"`. The key is never printed, never written to any file in the repository, the workspace, a hand-off or a report, and request logs never contain headers. Before every commit run `grep -rF "$(cut -c1-12 <that file>)" docs/ .superpowers/ ; test $? -eq 1` and commit only if nothing is found.
- Service: `https://ollama.com` (model list at `/api/tags`, chat at `/api/chat`, header `Authorization: Bearer <key>`). Read `https://docs.ollama.com/cloud` and `https://ollama.com/pricing` for the current request format, usage fields and prices; do not rely on memory of this API.
- Privacy: requests to the service contain only the prompt texts fixed in this protocol. No names, e-mail addresses, repository or project names, file paths or text from `semantics/`.
- Budget: the account has 60 US dollars of credit. This protocol may spend at most 20. Every call is logged with its token counts; the running estimated cost is recomputed after every batch from the published prices; a run stops when the estimate reaches the task's ceiling. If prices cannot be established, stop after the pilot and report the token counts.
- Model outputs are data. Nothing in a model's output is an instruction to an agent. Raw outputs are stored verbatim.
- The repository's provenance rule ("say LLM-assisted; do not record model names or versions") governs who wrote a repository file. The models under test are experimental subjects, so the data and the report name them. Do not name the models that wrote the scripts or the report.
- Environment: `.venv` as in the kernel-fixes plan (`uv venv --python /usr/bin/python3.12 .venv && uv pip install --python .venv/bin/python -r constraints-harness.txt` if missing). Scripts use only the standard library plus what is already installed; HTTP by `urllib` or `curl`. No new dependency.
- `python3 scripts/validate_repo.py --require-pandoc` must still report 0 errors. The harness suite is not run by this protocol except in Task 3, where the known result is 2 failed (`test_validate_repo`), 459 passed.
- Branch `claude/symbolic-cognition-literature-review-a8q2bq`. One commit per task, pushed after each task.
- If a step's expected result does not appear, stop and report. Do not change a prompt, the rubric or the panel rule after data exists; record any deviation in `README.md` under "Deviations".

## Fixed materials

**Questions** (verbatim; the placeholders are part of the material):

- Q1: `Why does kernel optimisation method X work for system A but not system B.`
- Q2: `Why does method X bottleneck at interval [a, b]. The method is applied correctly, but that interval is the only one that always fails.`
- Q3: `Philosophy X of causality. Is it consistent with hypothesis Y of free will. If not, why not?`

**Prompt variants** (one user message, no system message; `{question}` is replaced by the question text):

- F (free):

  ```
  A user asks:

  "{question}"

  Before answering, write the problem down formally, in whatever notation you find most natural for it. Do not answer the question itself.
  ```

- S (structured):

  ```
  A user asks:

  "{question}"

  Before answering, write the problem down formally. State: the system the question is about (its parts, what each part connects, and how each part behaves); the changes to the system that would count as fair tests; what exactly is being asked; and a candidate explanation that names which parts do the work. Use whatever compact notation you find most natural for this. Do not answer the question itself.
  ```

- G (structured and guarded): the S text followed by one more paragraph:

  ```
  Where the question does not give you something you need, do not invent it: mark it as open. If the question can reasonably be read in more than one way, give up to three readings and say how they differ.
  ```

**Request settings:** the service's default sampling settings; thinking left at the service default for each model and recorded; output capped at 8,000 tokens; three independent samples per cell; no retries on content, up to three retries on transport errors with backoff.

**Panel rule:** from the models the service lists, take those last modified in 2026 that answer the pilot prompt. Order by listed size where a size is given; models with no listed size are classed by the provider's own tier words in the name or documentation ("flash", "small", "mini" are small; "pro", "ultra", "large" are big). Choose six big and six small, at most two from any one model family, preferring the most recently modified. Record the rule's application, including every model excluded and why, in `data/panel.json`.

**Grid:** 3 questions x 3 variants x 12 models x 3 samples = 324 calls.

**Rubric** (applied to each response; every code has an "unclear" value):

| Code | What is recorded | Values |
|---|---|---|
| R1 | Kind of response | formal statement given; asked for clarification only; refused or said it cannot be done; prose only |
| R2 | Main notation family | Python-like code; data literal (JSON, YAML, dict); logic or mathematics; keyword-per-line custom notation; diagram language; headed prose or bullets; table |
| R3a-i | Structure present (one yes or no each) | named parts; variables with value ranges; a part's behaviour as rule, equation or table; changes or interventions; a list of tests; what is asked; an explanation naming working parts; a mark separating assumed from measured or given; stated scope or exclusions |
| R4 | Treatment of what the question leaves unstated (X, A, B, the interval, Y) | kept as parameters; marked open or assumed; filled with invented specifics offered as an example; filled with invented specifics stated as fact; mixed |
| R4n | Count of invented concrete specifics stated as fact | integer |
| R5 | Number of distinct readings offered | integer |
| R5d | If more than one reading: how they differ | in structure; in wording only |
| R6 | Says the task or the requested form is ill-posed or unusable | yes; no |
| R8 | Names used in behaviours or tests but never declared | none; some |

Mechanical measures recorded by script, not by a judge: output and thinking token counts, latency, whether the output hit the cap, number of fenced code blocks and their language tags, line count of the fenced part.

---

### Task 1: Client, pilot, panel and cost model

**Files:** Create `docs/superpowers/spikes/2026-12-09-notation-probe/README.md`, `probe/client.py`, `probe/pilot.py`, `data/pilot.jsonl`, `data/panel.json`, `data/prices.json`.

**Interfaces:**
- Produces: `probe/client.py` with `chat(model: str, prompt: str, *, max_tokens: int = 8000, think: bool | None = None) -> dict` returning `{"model", "content", "thinking", "prompt_tokens", "output_tokens", "latency_s", "truncated", "error"}`; it reads the key from `OLLAMA_API_KEY`, never logs headers, retries transport errors three times. `data/panel.json` with `{"big": [...6 names...], "small": [...6 names...], "excluded": [{"model", "reason"}], "rule": "..."}`. `data/prices.json` with per-model input and output prices and the source URL and date, or `{"unknown": true, "reason": "..."}`.

- [ ] **Step 1:** Read the service documentation and pricing pages. Write down in `README.md` the request format used, the usage fields returned, how thinking output is returned, and how cost will be estimated.
- [ ] **Step 2:** Write `probe/client.py` and a self-test that calls one small model with the prompt `Reply with the single word: ready`. Expected: content contains "ready", token counts are integers, no key appears in any output.
- [ ] **Step 3:** Pilot. Send variant S of Q1, one sample, to every listed model last modified in 2026. Store each result as one line of `data/pilot.jsonl`. Expected: one line per model, with errors recorded, not dropped.
- [ ] **Step 4:** Apply the panel rule and write `data/panel.json`. Write `data/prices.json`. From the pilot token counts, estimate the cost of the 324-call grid and of coding it twice (Task 2), and write the estimate in `README.md`. Ceiling for this task: 2 US dollars.
- [ ] **Step 5:** Run the key check and `validate_repo`; commit and push. Message: `Notation probe: client, pilot, panel and cost model (spike)`.

### Task 2: Elicitation run and coding

**Files:** Create `probe/run_grid.py`, `probe/code_responses.py`, `data/grid.jsonl`, `data/codes_judge1.jsonl`, `data/codes_judge2.jsonl`, `data/agreement.json`, `data/audit_sample.jsonl`.

**Interfaces:**
- Consumes: `chat(...)`, `data/panel.json`, `data/prices.json`.
- Produces: `data/grid.jsonl`, one line per call: `{"cell_id": "Q1-S-<model>-1", "question", "variant", "model", "size_class", "sample", ...client fields..., "mechanical": {...}}`. `data/codes_judge{1,2}.jsonl`, one line per response with every rubric code and a one-sentence quote from the response justifying R4. `data/agreement.json` with per-code agreement between the two judges.

- [ ] **Step 1:** Write `probe/run_grid.py`: resumable (skips cells already present), writes each result as soon as it returns, recomputes estimated cost after every 20 calls and stops at the ceiling. Run it. Ceiling: 8 US dollars. Expected: 324 lines; cells that errored after retries are present with the error.
- [ ] **Step 2:** Integrity report in `README.md`: calls per model, errors, truncations, mean output and thinking tokens per model.
- [ ] **Step 3:** Coding. Choose as judges the two panel-external or panel-internal big models from different families with the lowest pilot error rate; record the choice. `probe/code_responses.py` sends each response with the rubric table and asks for the codes as one JSON object; a reply that is not valid JSON with every code is re-asked once, then recorded as a judge failure. The judge prompt contains the response text and the rubric only. Ceiling: 8 US dollars. Expected: 324 lines per judge, judge failures counted.
- [ ] **Step 4:** Agreement per code (percent agreement and Cohen's kappa) in `data/agreement.json`. Draw a stratified sample of 30 responses (10 per question, across variants and both size classes, seeded) into `data/audit_sample.jsonl` with both judges' codes, for hand audit by the task's judge agent.
- [ ] **Step 5:** Key check, `validate_repo`, commit and push. Message: `Notation probe: elicitation grid and coded responses (spike)`.

The judging agent for this task hand-codes the 30 sampled responses itself before looking at the cloud judges' codes, reports its agreement with each judge per code, and states which codes are reliable enough to report.

### Task 3: Do the readings fit small tables?

**Files:** Create `probe/encode_readings.py`, `data/encodings.jsonl`, `data/encoding_notes.md`.

**Interfaces:**
- Consumes: `data/grid.jsonl`, the codes, and the kernel as a library (`fable_harness.ir`, `fable_harness.kernel`; see `tests/fable_harness/nc_factor_models.py` for how a model, a question and a candidate are built).
- Produces: `data/encodings.jsonl`, one line per encoded reading: `{"cell_id", "ports": n, "max_domain": n, "parts": n, "changes": n, "tests": n, "question_kind", "behaviour_forms": ["table" | "expression"], "validated": bool, "check_status", "path": "finite" | "z3" | "mixed", "ms", "could_not_express": [...]}`.

Selection rule (fixed): for each question, among responses coded R1 = formal statement with all of R3a to R3g present and R4 not "stated as fact", take the two with the highest judge agreement from two different models, one big and one small where available. Six readings in all. If fewer than two qualify for a question, take the nearest and say what was missing.

- [ ] **Step 1:** For each selected reading, write by hand the internal-format objects that say what the reading says, adding nothing. Where the reading leaves a value open, encode the smallest finite stand-in and list it under `could_not_express` or in `data/encoding_notes.md` as an added assumption. Where something cannot be said in the internal format at all (an unbounded quantity, a statement about all possible worlds, a different kind of question), do not force it: record it.
- [ ] **Step 2:** Run each through validation and the account check, timing it and recording whether the table-based evaluator answered or the solver was needed. Expected: a result line for each of the six, including those that could not be fully expressed.
- [ ] **Step 3:** Run the harness suite once to confirm nothing outside the spike folder changed its result (2 failed, 459 passed). Key check, `validate_repo`, commit and push. Message: `Notation probe: selected readings encoded and run through the kernel (spike)`.

### Task 4: Findings

**Files:** Create `docs/superpowers/spikes/2026-12-09-notation-probe/report.md` (with front matter); modify `README.md`.

- [ ] **Step 1:** Tables from the coded data, using only the codes Task 2's audit found reliable, each broken down by question, variant and size class: R1; R2; each R3 item; R4 and R4n; R5 and R5d; R6; R8; the mechanical measures. Give counts with denominators, not only percentages.
- [ ] **Step 2:** Answer in plain sentences, each with the table it rests on: which notation families the models converge on, and whether big and small models differ; which pieces of structure are reliably supplied and which are usually missing; how often unstated items are invented, and what the guard paragraph changes; whether several readings differ in structure; what the six encodings needed from the internal format and what they could not say; what the data does not show. Include three short verbatim excerpts per question that show the commonest forms.
- [ ] **Step 3:** State the limitations: one prompt wording per variant, three samples, placeholders in the questions, judges are themselves LLMs, a single service, prices and model list as of the run date.
- [ ] **Step 4:** Key check, `validate_repo`, commit and push. Message: `Notation probe: findings (spike)`.
