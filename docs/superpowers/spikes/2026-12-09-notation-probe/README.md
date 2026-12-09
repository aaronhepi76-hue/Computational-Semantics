---
title: "Notation probe (spike): client, pilot, panel and cost model"
date: 2026-12-09
status: spike
method: "LLM-assisted throwaway spike under docs/superpowers/plans/2026-12-09-notation-probe.md. Models under test are named as experimental subjects."
---

# Notation probe (spike): client, pilot, panel and cost model

## 1 Purpose

Task 1 of the notation probe builds a minimal client for the cloud model service, runs one pilot prompt (question Q1, variant S) against every model the service lists as modified in 2026, applies the fixed panel rule, and estimates the cost of the 324-call grid and of coding it twice. The protocol is in `docs/superpowers/plans/2026-12-09-notation-probe.md`; this folder holds throwaway scripts and data only.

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
