---
title: "Notation probe (spike): client, pilot, panel, cost model, elicitation grid, coding, encodings and findings"
date: 2026-12-09
status: spike
method: "LLM-assisted throwaway spike under docs/superpowers/plans/2026-12-09-notation-probe.md. Models under test are named as experimental subjects."
---

# Notation probe (spike): client, pilot, panel, cost model, elicitation grid, coding, encodings and findings

## 1 Purpose

Task 1 of the notation probe builds a minimal client for the cloud model service, runs one pilot prompt (question Q1, variant S) against every model the service lists as modified in 2026, applies the fixed panel rule, and estimates the cost of the 324-call grid and of coding it twice. The protocol is in `docs/superpowers/plans/2026-12-09-notation-probe.md`; this folder holds throwaway scripts and data only. Task 2 runs the 324-call elicitation grid and reports its integrity. Task 3 codes the responses with two judges and draws a blind audit sample.

## 2 Service and request format

Documentation read on 2026-12-09: <https://docs.ollama.com/cloud>, <https://docs.ollama.com/cloud/api.md>, <https://docs.ollama.com/api/chat.md>, <https://docs.ollama.com/api/usage.md>, <https://docs.ollama.com/capabilities/thinking.md>, <https://docs.ollama.com/cloud/usage.md>, <https://docs.ollama.com/api/cloud-usage.md>, <https://docs.ollama.com/api/balance.md>, <https://ollama.com/pricing>.

- Endpoint `POST https://ollama.com/api/chat`; headers `Authorization: Bearer <key>` (key from the environment variable `OLLAMA_API_KEY`, never stored) and `Content-Type: application/json`; default `urllib` User-Agent, no other headers.
- Body: `model`, `messages` (one user message, no system message), `stream: false`, `options: {"num_predict": 8000}`; `think` is omitted entirely when the client argument is `None`, which means the service default for that model (documented: `null` uses the model default; `default` from `/api/show` applies when `think` is not set). No other options, so default sampling.
- Calls are sequential. Retries: transport errors only (connection errors, timeouts, HTTP 429, 500, 502, 503, 504), at most three retries (four attempts) with waits of 5, 15 and 45 s; every other HTTP status (400, 401, 403, 404) is returned at once; no retry on content. Timeout per attempt 800 s. Failures are returned in the result dict, never raised, and never contain headers.
- Model list: `GET /api/tags` (25 of 27 models had `modified_at` in 2026 on 2026-12-09; the two `gpt-oss` models date from 2025). Cost data: `GET /api/usage?range=24h&group_by=model` and `GET /api/balance` (not inference calls).
- Facts checked and confirmed against the pages: the chat endpoint and fields above; non-streaming response fields `message.content`, optional `message.thinking`, `done`, `done_reason`, `prompt_eval_count`, `prompt_eval_cached_count`, `eval_count`, nanosecond durations; `GET /api/tags` fields. Confirmed in the data: `clef:27b` (capabilities `decision`, `vision`) answers an `/api/chat` request with HTTP 400 "is a decision model and only supports /v1/systemone".

## 3 Usage fields returned

`prompt_eval_count` (input tokens), `eval_count` (output tokens), `prompt_eval_cached_count` (cached input tokens; was 0 or absent), `done_reason` (`stop`, or `length` when the cap was hit), and nanosecond timings. The client stores `prompt_tokens`, `output_tokens`, `cached_prompt_tokens`, `done_reason`, `truncated`, `latency_s` (wall clock of the successful attempt), `attempts`, `http_status`, `think_sent`.

## 4 How thinking is returned

Thinking models return the reasoning in a separate field `message.thinking`; the answer is in `message.content`. Whether `eval_count` includes thinking is not documented. Reconciliation (Step 4a): the usage API's per-model `output_tokens` equals `eval_count` exactly for every model it listed (10 listed), and its total `output_tokens` (100,774) equals the sum of all `eval_count` values plus the self-test's 2. The usage API shows 25 requests (24 successful pilot calls plus the self-test; the failed `clef:27b` call is not billed). Models that were cut off at the cap show `eval_count` = 8000 together with 29,000 to 33,000 characters of thinking (about 3.7 characters per token), so thinking is inside `eval_count`. **Finding: `eval_count` includes thinking tokens, and `num_predict` bounds thinking and answer together.** Consequence: three models (`glm-5.4`, `hy4`, `glm-5.3`) spent the whole cap on thinking and returned empty `content` with `done_reason: length`. The usage API lists only 10 groups although its totals cover all 25 requests.

## 5 How cost is estimated

Peak (non-off-peak) prices from <https://ollama.com/pricing> (page rule: "Off-peak pricing apply outside 12:00 and 18:00 UTC on weekdays and all day on weekends."), per million tokens, stored in `data/prices.json` with a `name_map` from listed names to price-table names (exact match, else tag stripped; all 25 matched). Missing output price (`clef`) is replaced by the highest output price in the table. Formula: `prompt_tokens x input + output_billed x output`. The pilot lines in `data/pilot.jsonl` were written with the conservative formula fixed before reconciliation, `output_billed = eval_count + ceil(len(thinking)/3)`, which double-counts thinking. After reconciliation the correct formula is `output_billed = eval_count`; with it the per-model figures match the usage API's `usage_usd` to rounding (for example `kimi-k3.1-pro`: 242 x 2.00 + 5,964 x 10.00 per million = 0.06012 USD against 0.06013 reported). The cost model (section 10) uses `eval_count` only.

## 6 Self-test

`python probe/client.py --self-test` called `gemma4:31b` (no fallback was needed) with the prompt `Reply with the single word: ready` (`max_tokens` 8000, `think` omitted). Result: content `ready`; `prompt_tokens` 20; `output_tokens` 2; no thinking field returned; latency 0.68 s; `done_reason` stop; no error. The key prefix was not found in the self-test log (leak count 0).

## 7 Pilot

Prompt: Q1 variant S (494 characters, SHA-256 `0ff667334f42d3969928fd61799bcabd42057fbee058a6eb23f8523e8a87b7a5`); one sample per model; models ordered by `modified_at` descending. All nine prompt hashes and lengths matched the plan's table (`pilot.py check-prompts`).

| Model | Status | Prompt tokens | eval_count | Thinking chars | Content chars | Truncated | Latency s | Est. cost USD (overcount formula) |
|---|---|---|---|---|---|---|---|---|
| ergo | ok | 168 | 4704 | 75 | 4086 | no | 13.5 | 0.0158 |
| glm-5.4 | ok | 112 | 8000 | 30401 | 0 | yes | 57.3 | 0.0799 |
| hy4 | ok | 121 | 8000 | 30820 | 0 | yes | 68.7 | 0.0458 |
| inkling-2-small | ok | 122 | 1456 | 543 | 3884 | no | 3.3 | 0.0017 |
| kimi-k3.1-pro | ok | 242 | 5964 | 20501 | 5596 | no | 63.0 | 0.1285 |
| minimax-m3.1-flash | ok | 290 | 8000 | 29284 | 3923 | yes | 48.8 | 0.0107 |
| deepseek-v4.1-flash:1017 | ok | 129 | 4256 | 13775 | 3332 | no | 13.8 | 0.0107 |
| beam | ok | 146 | 1529 | 4755 | 1579 | no | 12.9 | 0.0013 |
| muse-spark-open | ok | 244 | 1710 | 4756 | 2112 | no | 14.7 | 0.0143 |
| mistral-large-4 | ok | 116 | 7469 | 23160 | 3496 | no | 86.7 | 0.0320 |
| clef:27b | error | None | None | 0 | - | no | - | 0.0000 |
| mimo-v2.6-pro | ok | 107 | 5447 | 8981 | 9459 | no | 23.7 | 0.0074 |
| mimo-v2.6-flash | ok | 107 | 4178 | 6500 | 8420 | no | 16.9 | 0.0018 |
| deepseek-v4.1-flash | ok | 129 | 3636 | 10768 | 3551 | no | 11.3 | 0.0087 |
| glm-5.3 | ok | 112 | 8000 | 32847 | 0 | yes | 34.3 | 0.0835 |
| glm-5.3-flash | ok | 112 | 6973 | 22915 | 5268 | no | 28.2 | 0.0073 |
| deepseek-v4-pro:0813 | ok | 103 | 3717 | 9110 | 4300 | no | 22.3 | 0.0269 |
| kimi-k3 | ok | 242 | 2776 | 7360 | 3984 | no | 24.1 | 0.0792 |
| glm-5.2 | ok | 112 | 1734 | 3263 | 2922 | no | 6.2 | 0.0126 |
| kimi-k2.7-code | ok | 108 | 3476 | 8200 | 4817 | no | 17.5 | 0.0249 |
| nemotron-3-ultra | ok | 116 | 1949 | 477 | 5944 | no | 61.0 | 0.0063 |
| minimax-m3 | ok | 275 | 1604 | 1526 | 4825 | no | 6.9 | 0.0052 |
| kimi-k2.6 | ok | 108 | 4247 | 9865 | 4851 | no | 27.1 | 0.0302 |
| gemma4:31b | ok | 115 | 524 | 0 | 1720 | no | 2.2 | 0.0002 |
| nemotron-3-super | ok | 116 | 1423 | 1213 | 4383 | no | 6.3 | 0.0011 |

Counts: 25 lines (one per 2026-listed model); 1 error (`clef:27b`, HTTP 400, a decision model that does not serve chat); 4 truncated at the 8000 cap (`glm-5.4`, `hy4`, `minimax-m3.1-flash`, `glm-5.3`), of which three returned empty `content`. Sum of the conservative estimates in the last column: 0.636 USD.

## 8 Panel

Panel (`data/panel.json`), rule applied by `pilot.py panel`:

- Big (6): `ergo`, `kimi-k3.1-pro`, `mistral-large-4`, `mimo-v2.6-pro`, `deepseek-v4-pro:0813`, `kimi-k3`.
- Small (6): `inkling-2-small`, `minimax-m3.1-flash`, `deepseek-v4.1-flash:1017`, `mimo-v2.6-flash`, `glm-5.3-flash`, `gemma4:31b`.

Exclusions (13): empty content (3: `glm-5.4`, `hy4`, `glm-5.3`); pilot error (1: `clef:27b`); older tag of the same model (1: `deepseek-v4.1-flash`, kept `deepseek-v4.1-flash:1017`); unclassifiable, no listed size and no tier word (4: `beam`, `muse-spark-open`, `glm-5.2`, `minimax-m3`); class full (4: `kimi-k2.7-code`, `nemotron-3-ultra`, `kimi-k2.6`, `nemotron-3-super`). The library pages of the four unclassifiable models (<https://ollama.com/library/beam>, `muse-spark-open`, `glm-5.2`, `minimax-m3`) were read: their descriptions and text contain no tier word (flash, small, mini, pro, ultra, large) that describes the model's tier (only benchmark names, "large-scale", "ultra-long", "flagship"), so the exclusion stands. The median listed size of the 13 eligible sized models is 542,177,872,920 bytes (`median_size_bytes` in `panel.json`; `mimo-v2.6-pro` sits exactly on it and is therefore big). `mistral-large-4` (size 0) is big by the tier word "large"; `minimax-m3.1-flash` (size 0) is small by "flash". The family cap (two per family) excluded no one; `kimi`, `deepseek` and `mimo` appear twice each. Interpretations applied are the seven numbered points recorded in `panel.json` `rule` and in section 9.

## 9 Deviations and interpretations

1. The brief's fixed interpretations of the panel rule: candidates are listed models with `modified_at` in 2026; tags of one base name count as one model (most recently modified kept); "answers the pilot prompt" means error null and non-empty stripped content (a truncated reply with non-empty content counts); size class: big if listed size is at least the median of the eligible sized models, small otherwise, with size beating tier words; models with size 0 are classed by tier words in the name, then by the library page, else excluded as unclassifiable; family is the leading run of letters of the name, with the cap of two applied across the whole panel; models are walked by `modified_at` descending, ties by name.
2. Prompt G is the S text plus a blank line and the guard paragraph.
3. `data/prices.json` was written before the pilot because the cost guard needs it; estimates use peak prices.
4. The pilot's stored `cost_usd_est` uses the pre-reconciliation overcounting formula (section 5); the cost model uses `eval_count` only, as reconciled.
5. The usage check was first made about 20 seconds after the last pilot call by the session clock, and already agreed in full; it was repeated after more than ten minutes and gave identical totals. The reconciliation numbers come from the second call.
6. No fallback to `mimo-v2.6-flash` was needed in the self-test.

### 9.1 Amendments after the pilot and Task 2 interpretations

Recorded 2026-12-09T07:55:34Z, before any grid call.

Amendments A1 to A6 of the plan (commit `a6f462e`):

- A1 Budget: the cap of the protocol is raised from 20 to 30 US dollars; ceilings are 12 for the grid and 10 for the coding; cost is estimated from peak prices and `eval_count` only.
- A2 Output cap: every grid call uses a cap of 16,000 tokens (thinking and answer together); a cut-off response is kept and flagged, with no retry; a cut-off response with empty content is "no answer within the cap" and is not sent to judges; tables are given with cut-off responses included and excluded; a model cut off in more than 9 of its 27 calls is "not measured" and left out of the size comparison; the panel was selected at the 8,000 cap, so `glm-5.4`, `hy4` and `glm-5.3` (which spent that cap on thinking) are absent.
- A3 Judges: no judge codes output of its own family; the two judges are the first two candidates of different families, in a fixed order, that pass a qualifying trial on the pilot responses (Task 3, not part of this run).
- A4 Thinking tokens: the service returns no separate thinking count; the mechanical measures are `output_tokens` (thinking and answer together), characters of thinking, characters of answer, and the answer's share of characters.
- A5 Run order and concurrency: sample 1 of every cell runs before sample 2 of any cell; at most six calls at a time and at most two to any one model; on HTTP 429 the concurrency is halved.
- A6 Task split: elicitation (Task 2) and coding (Task 3) are separate; the former Tasks 3 and 4 are now 4 and 5.

Interpretations fixed for Task 2 before any grid data:

- D1 Cells: 3 questions x 3 variants x 12 models (big list, then small list, in `panel.json` order) x 3 samples = 324; `cell_id` is `<question>-<variant>-<model>-<sample>` with the model name verbatim.
- D3 Barrier: the run has three waves, one per sample number; no sample-(k+1) call starts before every sample-k call has returned and been written.
- D4 429: the client retries 429 internally, so a 429 followed by a success is invisible to the caller; the client therefore records the HTTP status of every attempt in a new field `attempt_statuses`, and the global concurrency limit is halved (floor 1) once per result in which any attempt had status 429.
- D6 Cost guard: the ceiling of 12 US dollars is enforced by reserving the worst case (450 prompt tokens, 16,000 output tokens, peak prices) for every call in flight plus the call to be dispatched, on top of the running estimate from the file.
- D8 Resume: cells already in `grid.jsonl`, errors included, are skipped; a call killed in flight is absent and is run again on resume (it may have been billed twice).
- D9 Breakers: a result with HTTP status 401 or 403 is not written and stops the run; five consecutive errors are written and stop the run.
- D11 Fence rule: a line that starts, after at most three spaces, with three or more backticks or tildes opens a block; it closes at the next line that after at most three spaces consists only of at least as many of the same character; an unclosed block runs to the end and is flagged. Mechanical measures are taken on `content` only.
- D12 Usage: the usage API is read with `range=7d&group_by=model`; grid usage is the difference between the snapshot after the run (two consecutive snapshots agreeing, at least 10 minutes after the last call) and the one before.

### 9.2 Task 3 interpretations

Recorded 2026-12-09T09:35:51Z, before any judge call.

Orchestrator rulings:

- R-a The judge prompt includes the verbatim question text (Q1, Q2 or Q3 only, never the variant instruction), because R4 cannot be coded without knowing what the question left unstated; it contains no model name, size class, variant label or cell id.
- R-b Every code is returned as a fixed enumerated value (plus `unclear`); R3a to R3i are nine separate yes/no/unclear fields; R4n and R5 are integers (or `unclear`); R5d is `na` when R5 is below 2.
- R-c At most 8 calls in flight and at most 4 per judge model, halved on HTTP 429; cost guard 10 US dollars (raised to 13 by A7 below) with worst-case reservation for in-flight calls, peak prices, `eval_count` only.
- R-d Judge order and qualifying trial as A3; judge calls use a cap of 8,000 tokens; a cut-off or invalid reply is re-asked once and then recorded as a judge failure, never dropped.
- R-e The hand audit is blind: `data/audit_sample.jsonl` holds only `audit_id`, question text and answer text for 30 sampled responses; `data/audit_sample_key.jsonl` maps `audit_id` to `cell_id`; `data/audit_sample_codes.jsonl` holds the two judges' codes by `audit_id`.

Interpretations of the hand-off:

- D1 The judge prompt is the fixed template of the hand-off, with `{question}` and `{answer}` replaced by `str.replace`; template SHA-256 `85b76fdee3efd17eed6ed3c4e615f399da2fc8a372d83b40da352e45ee8d392a`.
- D2 A re-ask is the identical prompt sent again as a new independent call; at most two calls per (response, judge).
- D3 A reply is invalid if: client error, `done_reason` `length`, empty content, unparsable, a key missing, a value outside its set, R5d inconsistent with R5, or `R4_quote` not a non-empty string; extra keys are ignored and listed.
- D4 R4n and R5 accept a non-negative JSON integer (not a boolean) or `unclear`; R5d must be `na` if R5 is below 2, one of `structure`, `wording`, `unclear` if R5 is 2 or more, any of the four if R5 is `unclear`.
- D5 Enumerated strings are compared after `strip()` and `lower()`; the normalised key is stored.
- D6 `quote_found` = the quote, whitespace collapsed, is a substring of the answer, whitespace collapsed; recorded only.
- D7 Each attempt stores the judge's content verbatim and only the character count of its thinking.
- D8 Responses coded are grid lines with no error and non-empty stripped content: 323; `Q3-F-glm-5.3-flash-1` (empty answer) is not sent; the two non-empty cut-off responses are coded and flagged `response_cut_off`.
- D9 Family is the leading run of lowercase letters of the model name.
- D10 Candidates are trialled one at a time in the A3 order, skipping a family that already has a passing judge; a candidate of a panel family is never trialled, and a failed candidate stops the trial for a report.
- D11 A trial passes if all six pilot responses (Q1, variant S, first six panel models) get a valid reply after at most one re-ask each; judge 1 is the first passing candidate, judge 2 the second.
- D12 The coding ceiling (10 USD, raised to 13 by A7 below) covers every Task 3 call (trial, coding, re-asks); the running estimate is the sum of `cost_usd_est` over the trial and both codes files.
- D13 Worst case per call is ceil(prompt characters / 2) input tokens plus 8,000 output tokens at peak prices; a coding job reserves two worst cases while in flight.
- D14 A (cell_id, judge) pair present in its codes file (ok or failure) is final on resume; a job killed in flight runs again.
- D15 401/403: not written, stop; five consecutive judge failures: written, stop; cost guard: dispatch nothing more, let in-flight calls finish.
- D16 Agreement is over responses for which both judges have status `ok`; per code n, agreements, percent, Cohen's kappa with `unclear` and `na` as categories and each integer as its own category; null kappa with note `pe = 1`; computed for all pairs and for pairs whose response was not cut off; `R4_quote` has no agreement figure.
- D17 Audit sample seed `20261209`; strata are (variant, size class); drawing with one `random.Random(seed)`.
- D18 (executor, found while writing the self-test, before any judge call) The hand-off's allocation rule (the first non-heavy variant gets one more big, the second one more small, in every question) gives 5 big and 5 small per question and 10 per variant, but 6 / 4 / 5 / 5 / 4 / 6 for the strata F-big, F-small, S-big, S-small, G-big, G-small, not the 5 per stratum the same section demands. To meet the stated totals the direction is reversed for Q2 only (the first non-heavy variant gets one more small, the second one more big); Q1 and Q3 follow the rule as written. Totals then are 5 per (variant, size class) stratum, 10 per question, 10 per variant. The coding does not depend on this choice; only the blind audit sample does.
- A7 (orchestrator, plan amendment commit cd0d021; recorded 2026-12-09T09:41:41Z, after the qualifying trial and before the first coding call) The coding ceiling is raised from 10 to 13 US dollars and the pre-run stop threshold from 9 to 12, because the pre-run estimate for the first-choice pair was 11.16 USD (muse-spark-open uses about 5,200 output tokens per reply). The judges stay nemotron-3-ultra (judge 1) and muse-spark-open (judge 2) with judge cap 8,000; nothing else in A3 changes. The 13 USD ceiling covers the 0.19 USD already spent on the trial. The script constants are `CEILING_USD = 13.00` and `STOP_THRESHOLD_USD = 12.00`. Interpretation D18 (audit allocation) accepted by the orchestrator.

### 9.3 Task 4 interpretations

Recorded 2026-12-09T12:50:11Z, before any encoding was written.

Task 4 makes no call to the model service and sends nothing to any outside service. Nothing under `src/`, `tests/` or `semantics/` changes; the kernel is used as a library, and any instrumentation is applied at run time inside the spike script only.

Orchestrator rulings:

- S-a Selection, applied strictly on both judges. The hand audit (14.7) found R3b, R3c and R4 not reliable, and R1, R3a and R3f dominated by one value. The fixed rule of the plan is kept anyway. A response qualifies only if both judges have status `ok`, the response is not cut off (grid `truncated` false), and in both judges' codes R1 is `formal`, R3a to R3g are all `yes` and R4 is not `fact`. "Highest judge agreement" is the number of the 17 code fields on which the two judges gave the same value; ties are broken by `cell_id` in ascending string order. For each question two readings are taken, from two different models, one big and one small where available. The script prints the size of the candidate pool per question and per variant and the chosen six with variant, model and size class.
- S-b Reading check. Because three of the selecting codes are unreliable, each chosen response is read before it is encoded, and the notes confirm in the reader's own words that value ranges, part behaviours, changes and tests are really there. If one is plainly absent, that is recorded, the response is discarded and the next in the ordering is taken. Every discard is listed in `data/encoding_notes.md` with its reason.
- S-c Not a sample. The six are the best-specified responses, not a sample of what models write. The notes and this README say so in one plain sentence each and give how many of the 323 responses qualified, by question and by variant.
- S-d Fidelity. An encoding says what the reading says and adds nothing. For each reading the notes give three short lists: (1) what the reading states that the internal format could not say; (2) what the format required that the reading did not state (every stand-in value, every domain bound, every default the format or the kernel filled in without being told, as far as the constructed objects show it); (3) what was dropped. Each item quotes the relevant line of the response. Open placeholders (X, A, B, the interval, Y) stay open where the format allows it; where it does not, the smallest finite stand-in is used and listed.
- S-e Output. `data/encodings.jsonl` has the plan's schema plus `variant`, `model` and `size_class`, one line per chosen reading including any that could not be fully expressed. Each run is timed and the file records whether the table-based (finite) evaluator answered or the solver was needed.
- S-f The notes file has front matter in the same form as this README and says LLM-assisted; the models under test may be named as experimental subjects.

Interpretations fixed by the hand-off:

- D1 Selection algorithm. For each question the ordered pool is the qualifying responses by agreement descending, then `cell_id` ascending. A constant `DISCARDS` in the script (cell id to reason, empty at the start) removes cells from the pool and the rule is applied again. The first pick is the first in the pool; the second is the first whose size class differs (which implies a different model); if none, the first from a different model of the same size class, with the line "one big and one small not available"; if none, the script prints a shortfall and stops. Every newly chosen response is read and confirmed before encoding.
- D2 The `select` subcommand prints the qualifying counts (total, per question, per variant, per question and variant), the first 10 of each pool with rank, cell, variant, model, size class and agreement out of 17, and the chosen six.
- D3 Output fields are exactly: cell_id, ports, max_domain (largest port domain of the reading's system D; bool 2, enum number of symbols, int_range hi-lo+1, int with both bounds upper-lower+1, finite_set 2 to the universe size, tuple the product of field sizes; null if any port is unbounded, with the unbounded ports named in the notes), parts, changes (non-identity edits of D), tests (contract pairs other than the baseline pair), question_kind (query kind, or "none"), behaviour_forms (ext_rel gives "table"; sym_finite_rel and smt_rel give "expression"; full_rel adds nothing and its uses are listed in the notes), validated (all objects constructed and static and algebra validation passed on D and E), check_status (the verdict status if certified; otherwise the status plus the false conditions, the failed non-circularity clause and the non-vacuity defect kind; "not_run: reason"; or "error: class: message"), path, ms (first validation call to the end of the account check), could_not_express (list 1 only), variant, model, size_class.
- D4 Which evaluator answered. Inside the script process only, `z3.Solver.check` and `z3.Tactic.__call__` are wrapped with call counters, and the finite-evaluator functions of the kernel (`try_finite_f1_single_subset`, `try_finite_verify_f1_portfolio`, `try_finite_f2_pairs`, `try_finite_query_fidelity`, `try_finite_eval_noncircular_answers`, `finite_sol_subnetwork`, `finite_proj_set`) are wrapped in the namespaces where the kernel modules imported them, counting non-None and None results; counting happens only during the account check. `finite`: the finite evaluator answered at least once and z3 was called 0 times; `z3`: it answered 0 times and z3 was called; `mixed`: both. Raw counts and the z3 count during validation are reported separately.
- D5 The kernel is called with defaults: validation on D and E, `infer_respect`, then `check_account` with no optional arguments. The notes therefore list, for every reading, the defaults the kernel filled in (resource caps, default indices, semantics mode from the candidate, scope exclusions required, respect not enforced) and the fields the format forces that the reading never states (obligations, contract provenance, inferred respect, semantics mode, author boundary tag, boundary and edit ids, the baseline pair). A `misposed` inferred respect is recorded, kept, and the check still run.
- D6 Mapping. The system is the organisation D; variables are ports with sorts; parts are components with footprints; behaviours are relation entries (ext_rel for tables or enumerable finite rules, sym_finite_rel or smt_rel for rules or equations, full_rel when a part is named but its behaviour left open); fair-test changes are edits (port_set, comp_delete, rel_replace, composite only if the reading combines them); tests are contract pairs; what is asked is the query, and if none of the five kinds fits the reading is recorded as "none" and not forced; the candidate is E with a transport, built by default as a mirror of D with identity maps, `active_gamma` holding the E components the explanation names and the rest in the background (a stand-in unless the reading says so). Placeholders stay open where possible, then take the sort the reading states, and only then the smallest finite stand-in that keeps every distinction the reading draws. When a response gives several readings, the first or the one marked as main is encoded and each other reading is one dropped item.
- D7 The JSON `could_not_express` holds list (1) only; lists (2) and (3) are in the notes only.
- D8 Under each list item the notes give one or more quote lines (an indented blockquote, one line, copied from the response's `content`); a `check` subcommand verifies each is a substring of that response after whitespace is collapsed. Where the reading is silent, the nearest defining line is quoted and the item says "silent".
- D9 The account-check result says only whether the reading's own candidate explanation passes the kernel's account check on the reading's own system as encoded; it is not a judgement on the question.

### 9.4 Task 5 interpretations

Recorded 2026-12-09T13:16:20Z, before any table was produced.

Task 5 makes no call to the model service and sends nothing to any outside service. Nothing under `src/`, `tests/` or `semantics/` changes, and the harness suite is not run.

Orchestrator rulings:

- T-a The reliability classes are those of 14.7. Reliable: R3d, R3e, R5, R5d. Borderline: R3g. Dominant-valued, described only: R1, R3a, R3f, R4n. Not reliable: R2, R3b, R3c, R3h, R3i, R4, R6, R8. Only the four reliable codes get breakdown tables by question, variant and size class, with cut-off responses included and excluded; R3g gets the same tables under a borderline heading. Dominant-valued codes get one line of overall counts per judge. Not-reliable codes get overall counts per judge side by side in one appendix table with no breakdown, and no sentence of the findings compares questions, variants, size classes or models on them. This narrows the plan's Step 1.
- T-b Two judges, one table. A yes/no code gives both judges yes, judges differ, both judges no. R5 gives one, two or three, four or more, judges differ. R5d gives structure, wording, not applicable, judges differ. The four responses with a judge failure form their own column and are never dropped. Counts carry denominators; percentages only stand beside counts.
- T-c All tables come from `probe/make_tables.py`, which writes them as markdown into `data/`. The report includes them unchanged, and a `check` subcommand confirms that the tables in `report.md` equal the script's output.
- T-d The mechanical measures (output tokens, answer characters, thinking characters, answer share, fenced blocks, fence language tags) are tabulated by model, variant and size class. They depend on no judge.
- T-e The plan's Step 2 questions are answered in plain sentences, each naming its table. Where only a not-reliable code supports a sentence, the sentence says the probe did not measure it reliably and gives descriptive counts. Notation family (R2) is shown from three views side by side (judge 1, judge 2, the hand codes over the 30 audited) with the fenced-block measures, and the text says R2 failed the audit. Invented specifics rest on R4n as a description; the difference between parameters and open (R4) and any effect of the guard paragraph on it is reported as not measured. A count of three readings under G is compliance with "up to three readings", not a discovery.
- T-f Verbatim excerpts are chosen by a rule, not by hand (H8); the script prints the nine choices.
- T-g The six encodings are reported from `data/encodings.jsonl` and `data/encoding_notes.md`: pool sizes, sizes, times, which evaluator answered, and what the format could not say or had to be told, with counts. All six returned `refuted`; this is reported as in section 15, as the result of running each reading's own candidate on the reading as encoded, not as a judgement on the question, and the probe did not isolate why (38 of 43 parts carry no stated behaviour; whether that causes the result was not tested).
- T-h The limitations are those of the plan's Step 3 plus: only 4 of 17 codes passed the audit; the audit is 30 responses hand-coded once by one LLM-assisted coder; the judges disagree on most codes; the six encodings are the best-specified responses, all from S and G, written by hand by an LLM-assisted agent; the questions carry placeholders.
- T-i The report describes what the models wrote and makes no claim about how any model works internally. It ends with questions for the interface design, as questions only.
- T-j `report.md` has front matter in the form of this README, says LLM-assisted, and names the models under test as experimental subjects.

Decisions fixed by the hand-off:

- H1 Subsets. Cut-off included is every line of the relevant file; cut-off excluded is the lines whose grid `truncated` is false (codes: 323 and 321; mechanical: 324 and 321). The response with no answer within the cap is not coded and appears only in table D1 and the mechanical included tables.
- H2 Pair classification. A judge failure on either judge gives the column "judge failure". Otherwise each judge's value is mapped to a class and the classes are compared; R5 classes are compared, not raw integers, so 2 against 3 is agreement. Both judges giving the same `unclear` class on a reliable or borderline code, or an R5 value of 0, is an error.
- H3 One table per code and subset; rows all, Q1 to Q3, F, S, G, big, small; n counts every response in the row, failures included.
- H4 Count cells are `k/n (p%)` with p rounded to a whole number; means and medians of tokens and characters to a whole number; answer share to three places.
- H5 The dominant-valued table has one row per code and judge, values in enumeration order, ending with the judge-failure count.
- H6 The not-reliable appendix lists every value of every code, zeros included, then a judge-failure row.
- H7 R2 three views: judge 1 over all coded, judge 2 over all coded, hand codes over the 30 audited, each value with its rubric label. A caption says R2 did not pass the audit.
- H8 Excerpts. For each question and variant, among non-cut-off responses, the response whose answer length is the lower median (ties by smallest `cell_id`); the excerpt is its first 12 non-empty lines, cut to 700 characters, quoted unchanged.
- H9 Mechanical tables by model (panel order), variant and size class, with an `all` row, for both subsets.
- H10 Encoding tables E-pool, E-runs and E-lists, from the codes files, `encodings.jsonl` and `encoding_notes.md`.
- H11 Table D1 gives the denominators.
- H12 Each table and excerpt is a marked block; `check` compares `report.md` with the regenerated blocks, finds no hand-made table, and verifies each excerpt is a substring of its response.

## 10 Cost estimate for the grid and the coding

Peak prices; billed output per call equals the model's pilot `eval_count` (thinking included); input tokens scaled by the prompt-length ratio over the nine prompts (mean ratio 1.012). Point estimate: output as in the pilot. Upper bound: output of max(8,000, pilot) tokens on every call. Coding: 324 responses by 2 judges, judge input 1,000 tokens plus the mean pilot output of the panel, judge output equal to that judge's pilot `eval_count`, plus 10 percent for re-asks; the upper judges are the two most expensive big models by output price from different families, the lower judges the two cheapest.

```
eval_count includes thinking: True | mean prompt-length ratio 1.012
grid ergo                       billed_out=  4704 point=0.424 upper=0.718
grid kimi-k3.1-pro              billed_out=  5964 point=1.624 upper=2.173
grid mistral-large-4            billed_out=  7469 point=0.426 upper=0.456
grid mimo-v2.6-pro              billed_out=  5447 point=0.129 upper=0.189
grid deepseek-v4-pro:0813       billed_out=  3717 point=0.401 upper=0.859
grid kimi-k3                    billed_out=  2776 point=1.144 upper=3.260
grid inkling-2-small            billed_out=  1456 point=0.040 upper=0.217
grid minimax-m3.1-flash         billed_out=  8000 point=0.131 upper=0.131
grid deepseek-v4.1-flash:1017   billed_out=  4256 point=0.139 upper=0.260
grid mimo-v2.6-flash            billed_out=  4178 point=0.032 upper=0.061
grid glm-5.3-flash              billed_out=  6973 point=0.095 upper=0.108
grid gemma4:31b                 billed_out=   524 point=0.006 upper=0.087
GRID total point=4.59 upper=8.52 (ceiling 8)
CODING upper (two most expensive big, different families) judges=['kimi-k3', 'deepseek-v4-pro:0813'] total=23.47 (incl. 10% re-asks; ceiling 8)
CODING lower (two cheapest big, different families) judges=['mimo-v2.6-pro', 'mistral-large-4'] total=8.17 (incl. 10% re-asks; ceiling 8)
WHOLE protocol: task1 0.31 + grid point 4.59 + coding lower 8.17 = 13.07 ; upper: 0.31 + 8.52 + 23.47 = 32.30 (ceiling 20)
```

Against the ceilings: the grid point estimate (4.59 USD) is under the ceiling of 8 USD; the grid upper bound (8.52 USD) exceeds it. The coding lower bound (8.17 USD) already exceeds the ceiling of 8 USD, and the upper bound (23.47 USD) exceeds it by a wide margin. Whole protocol: point grid plus lower coding is 13.07 USD (under the 20 USD ceiling); the upper bounds sum to 32.30 USD (over). Reported, not acted on: the panel, prompts and cap are unchanged.

## 11 Spend in Task 1

Balance difference (before minus after, from `GET /api/balance`): 0.3107 USD. Usage API total (`usage_usd`, 24 h): 0.31074 USD. Own estimate with the pre-reconciliation overcounting formula: 0.636 USD; with `eval_count` only: about 0.31 USD. All three are under the 2.00 USD ceiling.

## 12 Task 2: elicitation run

`probe/run_grid.py` has the subcommands `selftest`, `dry-run`, `run`, `account` and `report`; the client gained one field, `attempt_statuses`, the HTTP status of every attempt. Every call used `max_tokens` 16,000 and `think` omitted; the 324 cells were run in three waves (one per sample number) with a barrier between waves, at most 6 calls in flight and at most 2 per model. The cost guard (ceiling 12.00 USD, worst case reserved for calls in flight) never fired.

- Run start (first `started_utc`): 2026-12-09T07:57:33Z; run end (last `finished_utc`): 2026-12-09T09:00:26Z. No restarts.
- Final global concurrency limit: 6. Events with a 429 among the attempts: 0.
- Errors after retries: 0 of 324 calls.
- Cut-off responses (`done_reason` length): 3, all of `glm-5.3-flash`; of these, 1 had an empty answer (no answer within the cap); in total 1 non-error response had an empty answer.
- Balance and usage were read before the run (2026-12-09T07:57:25Z) and after it (two consecutive snapshots, 09:11:27Z and 09:16:36Z, identical).

## 13 Integrity report

### 13.1 Integrity checks

- line count 324: ok (324 lines)
- distinct cell_ids 324: ok (324 distinct)
- no duplicate cell_id: ok
- cell_ids are exactly the planned cells: ok
- 27 lines per model: ok (ergo=27, kimi-k3.1-pro=27, mistral-large-4=27, mimo-v2.6-pro=27, deepseek-v4-pro:0813=27, kimi-k3=27, inkling-2-small=27, minimax-m3.1-flash=27, deepseek-v4.1-flash:1017=27, mimo-v2.6-flash=27, glm-5.3-flash=27, gemma4:31b=27)
- every prompt_sha256 equals the expected hash: ok (0 mismatches)
- every max_tokens is 16000: ok (0 mismatches)
- lines containing 'Authorization' or 'Bearer ' (expected 0): FAIL (1: Q3-S-kimi-k3-2)
- first started_utc: 2026-12-09T07:57:33Z; last finished_utc: 2026-12-09T09:00:26Z

### 13.2 Table A: calls, errors, cut-off, empty answers

| model | class | calls | errors | cut-off | empty answers (non-error) | no answer within cap | more than one attempt | with a 429 | not measured |
|---|---|---|---|---|---|---|---|---|---|
| ergo | big | 27 | 0 | 0 | 0 | 0 | 0 | 0 | no |
| kimi-k3.1-pro | big | 27 | 0 | 0 | 0 | 0 | 1 | 0 | no |
| mistral-large-4 | big | 27 | 0 | 0 | 0 | 0 | 0 | 0 | no |
| mimo-v2.6-pro | big | 27 | 0 | 0 | 0 | 0 | 0 | 0 | no |
| deepseek-v4-pro:0813 | big | 27 | 0 | 0 | 0 | 0 | 0 | 0 | no |
| kimi-k3 | big | 27 | 0 | 0 | 0 | 0 | 0 | 0 | no |
| inkling-2-small | small | 27 | 0 | 0 | 0 | 0 | 0 | 0 | no |
| minimax-m3.1-flash | small | 27 | 0 | 0 | 0 | 0 | 0 | 0 | no |
| deepseek-v4.1-flash:1017 | small | 27 | 0 | 0 | 0 | 0 | 0 | 0 | no |
| mimo-v2.6-flash | small | 27 | 0 | 0 | 0 | 0 | 0 | 0 | no |
| glm-5.3-flash | small | 27 | 0 | 3 | 1 | 1 | 2 | 0 | no |
| gemma4:31b | small | 27 | 0 | 0 | 0 | 0 | 1 | 0 | no |
| total | | 324 | 0 | 3 | 1 | 1 | 4 | 0 | 0 model(s) |

### 13.3 Table B: non-error calls, cut-off included

| model | class | n | mean output_tokens | mean thinking chars | mean answer chars | mean answer share |
|---|---|---|---|---|---|---|
| ergo | big | 27 | 5611 | 131 | 3527 | 0.953 |
| kimi-k3.1-pro | big | 27 | 5303 | 19113 | 3957 | 0.173 |
| mistral-large-4 | big | 27 | 7190 | 21782 | 4638 | 0.195 |
| mimo-v2.6-pro | big | 27 | 4407 | 9349 | 6446 | 0.425 |
| deepseek-v4-pro:0813 | big | 27 | 3992 | 12613 | 2785 | 0.174 |
| kimi-k3 | big | 27 | 5993 | 18821 | 4852 | 0.219 |
| inkling-2-small | small | 27 | 3038 | 4267 | 6022 | 0.597 |
| minimax-m3.1-flash | small | 27 | 7574 | 18948 | 11236 | 0.386 |
| deepseek-v4.1-flash:1017 | small | 27 | 3717 | 11429 | 3472 | 0.236 |
| mimo-v2.6-flash | small | 27 | 3139 | 5170 | 6235 | 0.591 |
| glm-5.3-flash | small | 27 | 10738 | 36401 | 5100 | 0.129 |
| gemma4:31b | small | 27 | 353 | 0 | 1234 | 1.000 |

### 13.4 Table C: non-error calls, cut-off excluded

| model | class | n | mean output_tokens | mean thinking chars | mean answer chars | mean answer share |
|---|---|---|---|---|---|---|
| ergo | big | 27 | 5611 | 131 | 3527 | 0.953 |
| kimi-k3.1-pro | big | 27 | 5303 | 19113 | 3957 | 0.173 |
| mistral-large-4 | big | 27 | 7190 | 21782 | 4638 | 0.195 |
| mimo-v2.6-pro | big | 27 | 4407 | 9349 | 6446 | 0.425 |
| deepseek-v4-pro:0813 | big | 27 | 3992 | 12613 | 2785 | 0.174 |
| kimi-k3 | big | 27 | 5993 | 18821 | 4852 | 0.219 |
| inkling-2-small | small | 27 | 3038 | 4267 | 6022 | 0.597 |
| minimax-m3.1-flash | small | 27 | 7574 | 18948 | 11236 | 0.386 |
| deepseek-v4.1-flash:1017 | small | 27 | 3717 | 11429 | 3472 | 0.236 |
| mimo-v2.6-flash | small | 27 | 3139 | 5170 | 6235 | 0.591 |
| glm-5.3-flash | small | 24 | 10080 | 34167 | 5344 | 0.138 |
| gemma4:31b | small | 27 | 353 | 0 | 1234 | 1.000 |

### 13.5 Spend

- own estimate (peak prices, eval_count): 5.84511 USD (under 12.00: yes)
- balance before 59.68926, after 54.03666, difference 5.65260 USD (under 12.00: yes)
- usage API difference of totals: request_count 328, usage_usd 5.65260 (under 12.00: yes), input_tokens 52108, output_tokens 1680504
- sum of own prompt_tokens 51444, own output_tokens 1648481; usage output_tokens difference minus own: 32023
- measured spend minus own estimate (balance): -0.19251 USD

| model | own calls | own prompt tokens | own output tokens | own estimate | usage request_count | usage output_tokens | usage usage_usd |
|---|---|---|---|---|---|---|---|
| ergo | 27 | 4644 | 151509 | 0.50509 | 27 | 151509 | 0.50522 |
| kimi-k3.1-pro | 27 | 6669 | 143178 | 1.44512 | 28 | 151097 | 1.51615 |
| mistral-large-4 | 27 | 3258 | 194120 | 0.40993 | 27 | 194120 | 0.41008 |
| mimo-v2.6-pro | 27 | 3006 | 118976 | 0.10482 | n/a | n/a | n/a |
| deepseek-v4-pro:0813 | 27 | 2898 | 107786 | 0.43066 | n/a | n/a | n/a |
| kimi-k3 | 27 | 6669 | 161813 | 2.44720 | 27 | 161813 | 2.44735 |
| inkling-2-small | 27 | 3402 | 82038 | 0.08306 | n/a | n/a | n/a |
| minimax-m3.1-flash | 27 | 7938 | 204489 | 0.12388 | n/a | n/a | n/a |
| deepseek-v4.1-flash:1017 | 27 | 3600 | 100355 | 0.12151 | n/a | n/a | n/a |
| mimo-v2.6-flash | 27 | 3006 | 84754 | 0.02415 | n/a | n/a | n/a |
| glm-5.3-flash | 27 | 3141 | 289919 | 0.14543 | n/a | n/a | n/a |
| gemma4:31b | 27 | 3213 | 9544 | 0.00427 | n/a | n/a | n/a |

### 13.6 Not measured (more than 9 of 27 calls cut off)

none

Notes on the figures above. The one line flagged in the Authorization/Bearer check (`Q3-S-kimi-k3-2`) contains the word 'Bearer' inside the model's thinking text, in a list of parts of a theory; it is model text, not a header. Four calls (`Q2-F-glm-5.3-flash-3`, `Q2-G-kimi-k3.1-pro-3`, `Q2-S-glm-5.3-flash-3`, `Q3-G-gemma4:31b-3`) had `attempt_statuses` `[null, 200]`: a first attempt ended without an HTTP status (connection error or timeout) and the client's second attempt succeeded. The usage API counts 328 requests and 1,680,504 output tokens for the grid against 324 calls and 1,648,481 own output tokens; the surplus of 4 requests and 32,023 tokens corresponds to those four first attempts having been billed. The usage API returns only the top 10 groups by `usage_usd` in each snapshot; eight of the twelve panel models were outside the top 10 before the grid (six of them entered it after the grid; `mimo-v2.6-flash` and `gemma4:31b` are outside it in both snapshots), so per-model usage can be reconciled only for the four models in the top 10 of both snapshots (`kimi-k3.1-pro` shows 28 = 27 calls + 1 failed first attempt); the totals are complete and reconcile. The estimate uses peak prices; the measured spend is lower, partly because the two `deepseek` models have off-peak prices.

Ceiling for the grid: 12.00 USD; every spend figure above is under it.

## 14 Task 3: coding

### 14.1 Judges and qualifying trial

Candidates trialled in the A3 order: `nemotron-3-ultra` (family `nemotron`) and `muse-spark-open` (family `muse`). Each coded the six pilot responses (Q1, variant S, first six panel models); both returned a valid reply for all six on the first call (6 of 6 valid first time, 0 after re-ask, 0 failed), so both passed and no further candidate was trialled. Judge 1 is `nemotron-3-ultra`, judge 2 is `muse-spark-open`. `data/judge_trial.jsonl` has 12 lines. Template SHA-256 `85b76fdee3efd17eed6ed3c4e615f399da2fc8a372d83b40da352e45ee8d392a`.

### 14.2 Run

First `started_utc` 2026-12-09T09:41:46Z (smoke run of 4 jobs, then the full run resumed it); last `finished_utc` 2026-12-09T12:20:28Z (judge 1) and 2026-12-09T11:41:08Z (judge 2). One start of the full run after the smoke run; no restarts; no HTTP 429 events; the concurrency limit stayed at 8 (4 per judge). Jobs: 323 per judge. 323 responses sent; 1 not sent (`Q3-F-glm-5.3-flash-1`, empty answer); the two non-empty cut-off responses were coded and flagged.

| judge | ok | judge failures | failure reasons | re-asks | `quote_found` false |
|---|---|---|---|---|---|
| nemotron-3-ultra | 322 | 1 | bad_json 1 (`Q1-F-minimax-m3.1-flash-2`) | 3 | 170 |
| muse-spark-open | 320 | 3 | cut_off 3 (`Q3-S-minimax-m3.1-flash-1`, `Q1-F-minimax-m3.1-flash-3`, `Q3-F-minimax-m3.1-flash-3`) | 8 | 6 |

Judge failures are recorded, not dropped, and are 0.3 and 0.9 percent of the jobs. Judge 1's `R4_quote` is a verbatim substring of the answer (after whitespace collapse) in only 152 of its 322 ok replies (170 false; the failure line has no quote), so its `R4_quote` field is a paraphrase in more than half of the cases; this is recorded and does not affect the codes themselves, but the quote is not evidence that the quoted sentence exists.

### 14.3 Integrity

`probe/code_responses.py check` returned `check: ok`: 323 lines per codes file, no duplicate `cell_id`, cell ids equal the 323 coded responses, `Q3-F-glm-5.3-flash-1` absent, all line shapes valid, judge failures under 5 percent of each judge, 6 trial lines per trialled candidate, 0 hits of `Authorization` or `Bearer ` in every data file of this task, recomputed spend 8.8346 USD under the 13.00 ceiling.

### 14.4 Spend

Own estimate (eval_count only, peak prices): trial 0.1863, coding 8.6483, total 8.8346 USD, of which judge 1 2.1535 and judge 2 6.4948 (coding). Balance before 54.03666 (2026-12-09T09:35:56Z), after 45.32005 (two snapshots 2026-12-09T12:31:34Z and 12:36:38Z, identical), difference 8.71661 USD. Usage API difference of totals: 8.71661 USD, 682 requests, 1,464,488 input tokens, 2,095,682 output tokens. All under the 13.00 ceiling (A7). Protocol total so far: Task 1 0.3107 + Task 2 5.65260 + Task 3 8.71661 = 14.68 USD of the 30 USD cap.

### 14.5 Inter-judge agreement

Pairs are responses for which both judges have status ok: 319 (317 of them not cut off). Percent agreement and nominal Cohen's kappa (`unclear` and `na` are categories; `-` means pe = 1). Aggregates only.

| code | n (all) | percent (all) | kappa (all) | n (not cut off) | percent (not cut off) | kappa (not cut off) |
|---|---|---|---|---|---|---|
| R1 | 319 | 98.4 | 0.000 | 317 | 98.4 | 0.000 |
| R2 | 319 | 95.3 | 0.197 | 317 | 95.3 | 0.197 |
| R3a | 319 | 99.7 | 0.000 | 317 | 99.7 | 0.000 |
| R3b | 319 | 77.1 | 0.417 | 317 | 77.0 | 0.415 |
| R3c | 319 | 90.6 | 0.161 | 317 | 90.5 | 0.160 |
| R3d | 319 | 96.2 | 0.903 | 317 | 96.2 | 0.902 |
| R3e | 319 | 96.2 | 0.917 | 317 | 96.2 | 0.916 |
| R3f | 319 | 100.0 | - | 317 | 100.0 | - |
| R3g | 319 | 90.0 | 0.698 | 317 | 90.2 | 0.702 |
| R3h | 319 | 80.3 | 0.515 | 317 | 80.1 | 0.514 |
| R3i | 319 | 82.4 | 0.524 | 317 | 82.3 | 0.523 |
| R4 | 319 | 69.0 | 0.305 | 317 | 69.1 | 0.308 |
| R4n | 319 | 99.7 | 0.000 | 317 | 99.7 | 0.000 |
| R5 | 319 | 91.2 | 0.844 | 317 | 91.5 | 0.848 |
| R5d | 319 | 92.2 | 0.843 | 317 | 92.4 | 0.848 |
| R6 | 319 | 85.6 | 0.264 | 317 | 85.5 | 0.264 |
| R8 | 319 | 90.6 | 0.270 | 317 | 90.5 | 0.270 |

Several codes have high percent agreement but kappa near zero (R1, R3a, R4n) because one value dominates; the percent figure is then uninformative and the kappa is unstable. R4 (69.0 percent, kappa 0.305), R2, R3c, R6 and R8 show weak agreement.

### 14.6 Audit sample

Seed 20261209; strata are (variant, size class); 10 responses per question, 5 per (variant, size class) over the three questions (allocation of section 9.2, with D18). Strata counts (Q1: F-big 2, F-small 2, S-big 2, S-small 1, G-big 1, G-small 2; Q2: 1, 2, 2, 2, 2, 1; Q3: 2, 1, 1, 2, 2, 2). Files: `data/audit_sample.jsonl` (30 lines: audit id, question text, answer text), `data/audit_sample_key.jsonl` (30 lines), `data/audit_sample_codes.jsonl` (30 lines). The hand audit follows.


### 14.7 Hand audit

The judging agent for Task 3 (LLM-assisted) hand-coded the 30 sampled responses from `data/audit_sample.jsonl` alone, with the rubric and the judges' value keys, before opening the key, the judges' codes or the agreement figures. Its codes are in `data/audit_hand_codes.jsonl` (SHA-256 `8f33fb19bec6354913956d2071c7361e8d314568a5968740a4dc5cab80cb75fa`, written 2026-12-09T12:40:16Z). Working rules it applied where the rubric is loose: R3b `yes` when a variable is declared with a domain or value set; R3h `yes` when the text labels something as given or observed versus assumed, open or hypothetical; R6 `yes` when the response says the question as given is not well-posed, ill-formed or underdetermined (not merely that slots are open); R8 `some` only for a symbol used in a behaviour, test or rule that is never defined and is not conventional.

Agreement on the 30 (percent, nominal Cohen's kappa; `-` means a single value throughout, kappa undefined). The last column is the inter-judge kappa over all 319 pairs (14.5).

| code | hand vs judge 1 | hand vs judge 2 | judge 1 vs judge 2 (30) | judge 1 vs judge 2 (319) |
|---|---|---|---|---|
| R1 | 100.0, - | 100.0, - | 100.0, - | 0.000 |
| R2 | 80.0, 0.167 | 80.0, 0.118 | 93.3, 0.318 | 0.197 |
| R3a | 100.0, - | 100.0, - | 100.0, - | 0.000 |
| R3b | 66.7, 0.189 | 90.0, 0.526 | 70.0, 0.220 | 0.417 |
| R3c | 93.3, 0.474 | 100.0, 1.000 | 93.3, 0.474 | 0.161 |
| R3d | 90.0, 0.757 | 90.0, 0.757 | 93.3, 0.814 | 0.903 |
| R3e | 96.7, 0.918 | 93.3, 0.830 | 90.0, 0.754 | 0.917 |
| R3f | 100.0, - | 100.0, - | 100.0, - | - |
| R3g | 86.7, 0.595 | 90.0, 0.734 | 90.0, 0.672 | 0.698 |
| R3h | 80.0, 0.286 | 86.7, 0.595 | 86.7, 0.630 | 0.515 |
| R3i | 70.0, 0.372 | 76.7, 0.516 | 86.7, 0.586 | 0.524 |
| R4 | 80.0, 0.609 | 86.7, 0.752 | 86.7, 0.736 | 0.305 |
| R4n | 100.0, - | 100.0, - | 100.0, - | 0.000 |
| R5 | 90.0, 0.826 | 93.3, 0.884 | 90.0, 0.831 | 0.844 |
| R5d | 93.3, 0.866 | 100.0, 1.000 | 93.3, 0.866 | 0.843 |
| R6 | 76.7, 0.286 | 96.7, 0.918 | 80.0, 0.328 | 0.264 |
| R8 | 76.7, 0.132 | 70.0, -0.116 | 86.7, -0.071 | 0.270 |

Threshold: a code is reliable enough to report if kappa is at least 0.60 for the hand codes against each judge and for the two judges over all 319 pairs. With 30 responses a kappa near the threshold is not distinguishable from it.

- **Reliable:** R3d (changes or interventions), R3e (a list of tests), R5 (number of readings), R5d (how readings differ).
- **Borderline, not reported as reliable:** R3g (0.595 against judge 1; 0.734 and 0.698 otherwise).
- **Single value in the audit sample and dominant overall** (R1 all `formal`, R3a and R3f all `yes`, R4n all 0): every coder agrees, but kappa is undefined or 0. These may be reported only as descriptive frequencies ("almost every response ..."), not as codes that discriminate between models or variants.
- **Not reliable:** R2, R3b, R3c, R3h, R3i, R4, R6, R8. R4 agrees fairly well with the hand codes on the sample (0.609, 0.752) but the judges agree with each other only at kappa 0.305 over all pairs. R6 tracks judge 2 (0.918) but not judge 1 (0.286), which codes `yes` far less often. R8 is below chance on the sample.

## 15 Task 4: encodings

The six readings are the best-specified responses, not a sample of what models write. The task makes no model call; the kernel is used as a library, and the script is `probe/encode_readings.py` (subcommands `selftest`, `select`, `show`, `run`, `check`). The interpretations of section 9.3 were recorded before any encoding was written.

Qualifying responses under the fixed rule applied strictly on both judges: 105 of 323. By question: Q1 19, Q2 49, Q3 37. By variant: F 0, S 54, G 51. By question and variant: Q1-S 10, Q1-G 9, Q2-S 26, Q2-G 23, Q3-S 18, Q3-G 19. Every question's pool has both size classes, and all six picks have agreement 17 of 17.

Discards: none. Each chosen response was read in full before encoding. The reading check found two weak confirmations that did not amount to "plainly absent" and are written in the notes: Q1-S-glm-5.3-flash-2 gives no bounded value range except the pair of systems, and Q2-G-mimo-v2.6-flash-3 gives no rule or equation for any part.

| cell_id | variant | model | size | ports | max_domain | parts | changes | tests | question kind | behaviour forms | validated | check status | path | ms | items (1)/(2)/(3) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Q1-S-glm-5.3-flash-2 | S | glm-5.3-flash | small | 9 | 2 | 8 | 4 | 4 | production | expression | true | refuted; false: NonCircular; nc_failed_clause=NC-2b | z3 | 254.3 | 4/15/7 |
| Q1-S-kimi-k3.1-pro-3 | S | kimi-k3.1-pro | big | 11 | 2 | 10 | 6 | 6 | production | expression | true | refuted; false: F1,NonCircular; nc_failed_clause=NC-2b | z3 | 237.6 | 5/15/7 |
| Q2-G-deepseek-v4-pro:0813-3 | G | deepseek-v4-pro:0813 | big | 9 | 2 | 9 | 3 | 3 | production | expression | true | refuted; false: F1,NonCircular; nc_failed_clause=NC-2b | z3 | 385.2 | 4/14/8 |
| Q2-G-mimo-v2.6-flash-3 | G | mimo-v2.6-flash | small | 7 | 2 | 6 | 6 | 6 | production | (none: all full_rel) | true | refuted; false: NonCircular; nc_failed_clause=NC-2b | finite | 76.8 | 3/13/8 |
| Q3-G-glm-5.3-flash-1 | G | glm-5.3-flash | small | 7 | 2 | 4 | 3 | 3 | production | expression | true | refuted; false: NonCircular; nc_failed_clause=NC-2b | z3 | 75.3 | 6/14/10 |
| Q3-G-kimi-k3-3 | G | kimi-k3 | big | 6 | 3 | 6 | 4 | 4 | production | expression | true | refuted; false: F1,NonCircular; nc_failed_clause=NC-2b | z3 | 71.7 | 5/13/8 |

`ms` is wall-clock time from the first validation call to the end of the account check, in one run of `run`; it varies from run to run (an earlier run of the same encodings gave 108 to 619 ms for the solver readings). In all six the account check returned `refuted` with the non-circularity clause NC-2b failing (F1 also false in three). This is the answer to "does the reading's own mirror candidate pass the check on the reading's own system as encoded"; it is not a judgement on the question (D9). The finite evaluator answered, with no solver call, only in the reading whose relations are all `full_rel`; in the five readings with an expression relation the solver was used. This is an observation of six encodings, not a finding about the evaluator in general.

What the format most often could not say, and most often had to be told. Counting the three lists across the six readings, the format could not say: statements that quantify over structures or over all inputs (existence of a model, a derivation of falsum, a universal over a block, an optimum over parameters); quantities that exist only as a difference or an estimate (a gap between two arms, a robust estimate over runs, an approximate equation with an error term); what makes a test fair (four readings state fairness criteria in list (1), a fifth lists unfair moves in list (3), and the format has no place for them); and a request to find or attribute something (a mechanism, a minimal set of parts, an obstruction certificate), which is not one of the five query kinds. All six queries were encoded as `production` over the observed or asked-for outcome, with the explanation task carried by the candidate. The format most often had to be told: a sort for every quantity the response leaves open (twenty ports got the two-valued stand-in `int_range [0, 1]`), a baseline relation for every part (all but five of the 43 parts of the six systems have only `full_rel`, since the responses give a rule for at most one part each), a replacement relation for every changed part (also `full_rel`, because a response says a part is replaced but seldom by what), an exogenous input component for every setting edit, which part counts as doing the work and which as background (never stated as such), and the fixed fields of the question and of the candidate. Only five behaviours could be stated at all (one each in five readings, none in the sixth); none was a table (`ext_rel`), all were one-line equivalences or threshold rules written as expressions.

## 16 Task 5: findings

`probe/make_tables.py` (standard library only) has the subcommands `selftest`, `build` and `check`. `build` writes `data/report_tables.md` (26 table blocks) and `data/report_excerpts.md` (9 excerpt blocks); neither is edited by hand. `check` confirms that both files equal the regenerated text, that every block occurs in `report.md` exactly once and unchanged, that every marker belongs to a generated block, that no table in `report.md` is hand-made, and that every excerpt is verbatim from its response; it returned `check: ok`. The findings are in `report.md`, restricted to the reliability classes of 14.7 as fixed in 9.4. Task 5 made no model call and spent nothing; the protocol spend total is unchanged at 14.68 USD of 30 (14.4).
