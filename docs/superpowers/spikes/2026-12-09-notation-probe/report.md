---
title: "Notation probe (spike): findings"
date: 2026-12-09
status: spike
method: "LLM-assisted throwaway spike under docs/superpowers/plans/2026-12-09-notation-probe.md, Task 5 (findings). The models under test and the two judge models are named as experimental subjects. No model call was made in this task. Every table and excerpt below comes from probe/make_tables.py and is pasted unchanged."
---

# Notation probe (spike): findings

## 1 What this report is

This is the findings report of the notation probe described in `docs/superpowers/plans/2026-12-09-notation-probe.md` and in `README.md` of this folder. It describes what twelve models wrote when asked to write a problem down formally. It makes no claim about how any model works internally. All counts come from `probe/make_tables.py`; Task 5 made no call to the model service.

The three questions, verbatim, placeholders included:

- Q1: `Why does kernel optimisation method X work for system A but not system B.`
- Q2: `Why does method X bottleneck at interval [a, b]. The method is applied correctly, but that interval is the only one that always fails.`
- Q3: `Philosophy X of causality. Is it consistent with hypothesis Y of free will. If not, why not?`

The three prompt variants are F (free: write the problem down formally, in whatever notation is most natural, and do not answer), S (structured: state the system with its parts, connections and behaviours, the fair-test changes, what is asked, and a candidate explanation naming the working parts) and G (S plus a paragraph asking that missing items be marked open, not invented, and that up to three readings be given with how they differ). The prompt texts are in the plan.

The panel has twelve models, six big and six small (README 8): big `ergo`, `kimi-k3.1-pro`, `mistral-large-4`, `mimo-v2.6-pro`, `deepseek-v4-pro:0813`, `kimi-k3`; small `inkling-2-small`, `minimax-m3.1-flash`, `deepseek-v4.1-flash:1017`, `mimo-v2.6-flash`, `glm-5.3-flash`, `gemma4:31b`. Each of the 3 questions x 3 variants x 12 models was sampled 3 times: 324 responses. Two judge models, `nemotron-3-ultra` (judge 1) and `muse-spark-open` (judge 2), coded 323 of them against a 17-code rubric (the response with no answer within the cap was not coded). One LLM-assisted coder hand-coded 30 of the responses blind to the judges, and that audit decides which codes are reported (README 14.7). Task 4 encoded six of the responses in the harness's internal format and ran each reading's own candidate explanation through the kernel's account check (README 15).

Table D1 gives the denominators used throughout.

<!-- table: D1 -->

**Table D1.** Denominators: grid lines, coded responses, cut-off responses and judge failures (README 13.2, 14.2, 14.5). Judge 1 is `nemotron-3-ultra`, judge 2 is `muse-spark-open`.

| quantity | count | cell ids (at most 5) |
|---|---|---|
| grid lines | 324 | - |
| errors | 0 | - |
| cut-off (`truncated`) | 3 | Q1-F-glm-5.3-flash-1, Q1-F-glm-5.3-flash-2, Q3-F-glm-5.3-flash-1 |
| no answer within the cap (not coded) | 1 | Q3-F-glm-5.3-flash-1 |
| coded responses | 323 | - |
| coded and cut off | 2 | Q1-F-glm-5.3-flash-1, Q1-F-glm-5.3-flash-2 |
| judge 1 ok | 322 | - |
| judge 1 failure | 1 | Q1-F-minimax-m3.1-flash-2 |
| judge 2 ok | 320 | - |
| judge 2 failure | 3 | Q1-F-minimax-m3.1-flash-3, Q3-F-minimax-m3.1-flash-3, Q3-S-minimax-m3.1-flash-1 |
| responses with a judge failure | 4 | Q1-F-minimax-m3.1-flash-2 (judge 1), Q1-F-minimax-m3.1-flash-3 (judge 2), Q3-F-minimax-m3.1-flash-3 (judge 2), Q3-S-minimax-m3.1-flash-1 (judge 2) |
| responses with both judges ok | 319 | - |
| of those, not cut off | 317 | - |

<!-- end table: D1 -->

## 2 Reliability of the codes

The hand audit (README 14.7) counted a code as reliable if Cohen's kappa was at least 0.60 for the hand codes against each judge and for the two judges over all 319 pairs. Four classes result.

- Reliable: R3d (changes or interventions), R3e (a list of tests), R5 (number of readings), R5d (how the readings differ). These get tables by question, variant and size class.
- Borderline: R3g (an explanation naming working parts). Its kappa against judge 1 on the audited 30 was 0.595, just under the threshold, and 0.734 and 0.698 in the other two comparisons; with 30 responses a value that close to 0.60 cannot be told from it. It is reported in a section marked borderline.
- Dominant-valued, described only: R1, R3a, R3f, R4n. One value fills almost every response, so kappa is undefined or near zero and the code cannot tell responses apart. These are reported as overall counts.
- Not reliable: R2, R3b, R3c, R3h, R3i, R4, R6, R8. They are listed in the appendix as overall counts per judge. No sentence below compares questions, variants, size classes or models on them.

Only 4 of the 17 codes passed the audit.

For two judges in one table, a response counts as "both yes" or "both no" only when the two judges agree; "judges differ" is any disagreement; "judge failure" counts the four responses on which a judge returned no valid reply (Table D1). R5 classes are compared, not raw integers.

## 3 Findings

Each sentence that states a count names its table. Results are given with cut-off responses excluded first (321 coded responses); the included tables (323) differ from the excluded ones only by the two cut-off responses of `glm-5.3-flash`, both of question Q1 and variant F, so a cell that changes changes by one response.

### 3.1 Notation family, and big against small

The probe did not measure notation family reliably. R2 did not pass the audit: kappa for the hand codes against judge 1 was 0.167, against judge 2 0.118, and between the judges over all pairs 0.197 (README 14.7). The description from three views follows (Table R2-views-excl). Judge 1 coded `logic_math` for 313 of 321 responses and `prose_bullets` for 7; judge 2 coded `logic_math` for 306, `keyword` for 5, `table` for 4 and `prose_bullets` for 3. The hand codes over the 30 audited responses gave `logic_math` for 24 and `prose_bullets` for 6. No view used `code`, `data` or `diagram`. The included table (Table R2-views-incl) gives the same values with two more responses in each judge column. These counts describe three codings of one set of responses; they are not an answer about which notation the models converge on.

The mechanical measures do not depend on a judge. Fenced blocks appear in 22 of 321 responses (7%), 79 blocks in all, and every block has no language tag (Table M-model-excl, row `all`, column fence tags). By variant, fenced blocks appear in 0 of 105 F responses, 9 of 108 S responses and 13 of 108 G responses (Table M-variant-excl). By size class they appear in 10 of 162 big-model responses (31 blocks) and 12 of 159 small-model responses (48 blocks) (Table M-size-excl). By model they appear in responses of six models and in none of the other six: `minimax-m3.1-flash` 7 of 27, `mimo-v2.6-pro` 5 of 27, `glm-5.3-flash` 4 of 24, `kimi-k3` 3 of 27, `mistral-large-4` 2 of 27 and `mimo-v2.6-flash` 1 of 27 (Table M-model-excl). The included tables give the same counts (Tables M-model-incl, M-variant-incl, M-size-incl), with `glm-5.3-flash` at 4 of 27.

On big against small, the only support the probe has is these mechanical counts. The difference in fenced responses between the size classes is 10 of 162 against 12 of 159 (Table M-size-excl); it is a count of fenced blocks, not a statement about notation family. In the same table, the mean answer length is 4368 characters for big and 5595 for small, and the mean answer share of characters is 0.356 for big and 0.498 for small. By variant, mean answer length rises from 3123 characters under F to 5278 under S and 6474 under G (Table M-variant-excl).

### 3.2 Structure supplied and structure missing

Reliable codes (Tables R3d-excl, R3e-excl). Changes or interventions (R3d): both judges coded yes for 228 of 321 responses, the judges differed on 12, both coded no on 77, and 4 had a judge failure. By variant, both judges coded yes for 19 of 105 F responses, 106 of 108 S responses and 103 of 108 G responses. By question, 86 of 106 (Q1), 72 of 108 (Q2) and 70 of 107 (Q3). By size class, 115 of 162 big and 113 of 159 small. A list of tests (R3e): both yes for 202 of 321; by variant 1 of 105 under F, 98 of 108 under S and 103 of 108 under G; by question 64 of 106, 67 of 108 and 71 of 107; by size class 106 of 162 big and 96 of 159 small. The included tables (Tables R3d-incl, R3e-incl) differ by one response in the cells of the all, Q1, F and small rows.

Borderline (Table R3g-excl). An explanation naming working parts (R3g): both judges coded yes for 237 of 321 responses, the judges differed on 31 and both coded no on 49. By variant 33 of 105 under F, 101 of 108 under S and 103 of 108 under G; by question 71 of 106 (Q1), 68 of 108 (Q2) and 98 of 107 (Q3); by size class 129 of 162 big and 108 of 159 small. This code is borderline and these are not reported as reliable differences.

Dominant-valued codes (Table DOM-excl). Almost every response was coded as a formal statement (R1 `formal`: 315 of 321 by judge 1, 318 of 321 by judge 2), as having named parts (R3a yes: 320 of 321 by judge 1, 317 of 321 by judge 2) and as stating what is asked (R3f yes: 320 of 321 by judge 1, 318 of 321 by judge 2). Judge 1 coded `clarification` for 3 responses and `prose` for 2.

Not measured reliably (Table NR-excl; counts are descriptive and no comparison is made). The probe did not measure variables with value ranges (R3b), a part's behaviour as rule, equation or table (R3c), a mark separating assumed from measured (R3h) or stated scope or exclusions (R3i) reliably. Judge 1 coded yes for 212, 300, 254 and 271 of 321 responses respectively, and judge 2 for 265, 300, 210 and 219 of 321.

### 3.3 Unstated items and the guard paragraph

Invented specifics are described through R4n, the count of invented concrete specifics stated as fact (Table DOM-excl). Judge 1 gave 0 for 319 of 321 responses and 3 for one; judge 2 gave 0 for 318 of 321 responses and had 3 judge failures. This is a description of an almost constant code, not a comparison between variants.

The probe did not measure the difference between leaving an unstated item as a parameter and marking it open (R4), and so did not measure any effect of the guard paragraph of variant G on it. R4 did not pass the audit: the two judges agreed with each other at kappa 0.305 over all pairs (README 14.7). The descriptive counts, overall only (Table NR-excl): judge 1 coded `parameters` for 273 of 321, `open` for 33, `example` for 2 and `mixed` for 12; judge 2 coded `parameters` for 192, `open` for 115, `example` for 9 and `mixed` for 2; neither judge coded `fact`. The two judges' overall counts for `parameters` and `open` differ widely.

### 3.4 Readings

Number of readings (R5, Table R5-excl). Under F, both judges counted one reading for 83 of 105 responses, two or three for 12, four or more for 1, and the judges differed on 6. Under S, one reading for 80 of 108, two or three for 7, four or more for 3, and the judges differed on 17. Under G, one reading for 1 of 108, two or three for 106, four or more for 1, and the judges did not differ on any. Variant G asks for up to three readings, so two or three readings under G is compliance with the prompt, not a discovery. By question the pattern is similar: one reading for 53 of 106 (Q1), 58 of 108 (Q2), 53 of 107 (Q3). By size class, one reading for 96 of 162 big and 68 of 159 small responses, two or three for 57 of 162 and 68 of 159, and the judges differed on 6 of 162 and 17 of 159. The included table (Table R5-incl) differs by one response in some cells of the all, Q1, F and small rows.

How readings differ (R5d, Table R5d-excl). Of the 321 responses, the judges' classes were `structure` for 129 of 321 responses and `wording` for 0 of 321; the judges differed on 24, and 164 had one reading (not applicable). By variant, both judges gave `structure` for 13 of 105 F responses, 9 of 108 S responses and 107 of 108 G responses. The judges' classes put no response in `wording`; 24 responses are those on which the judges differed, and the table does not show which class those fall into.

### 3.5 The six encodings

The six encoded readings are the best-specified responses, not a sample of what models write (README 15; `data/encoding_notes.md`). Of the 323 coded responses, 105 qualified under the fixed selection rule applied strictly on both judges; the 2 cut-off responses were not eligible, so the denominator in the table is 321 (Table E-pool). By question: 19 of 106 (Q1), 49 of 108 (Q2), 37 of 107 (Q3). By variant: 0 of 105 under F, 54 of 108 under S and 51 of 108 under G. No response under F qualified, so all six readings come from S and G.

Sizes and times (Table E-runs). The six systems have 49 ports in all (6 to 11 each), 43 parts (4 to 10 each), 26 changes and 26 tests. One run of the account check took between 71.7 and 385.2 ms; times vary from run to run (README 15). The solver answered for five readings; the finite evaluator answered, with no solver call, for the one reading whose relations are all `full_rel` (`Q2-G-mimo-v2.6-flash-3`) (Table E-runs, column path; README 15).

What the format could not say, and what it had to be told (Table E-lists; README 15; `data/encoding_notes.md`). List (1), what the response stated and the format could not express, has 27 items over the six readings; list (2), what the format required and the response did not state, has 84; list (3), what was dropped, has 48. Across the lists, the categories in `data/encoding_notes.md` and README 15 are: statements that quantify over structures or over all inputs; quantities that exist only as a difference or an estimate; what makes a test fair; and a request to find or attribute something, which is not one of the five query kinds. The format had to be told a sort for every quantity the response leaves open (twenty ports got a two-valued stand-in), a baseline relation for every part, a replacement relation for every changed part, an exogenous input component for every setting edit, which parts count as doing the work, and the fixed fields of the question and of the candidate. Only five behaviours could be stated at all, one each in five readings, and none was a table.

The result of the account check (Table E-runs, column check status). All six returned `refuted`, with the non-circularity clause NC-2b failing in all six and the condition F1 also false in three. This is the result of running each reading's own candidate explanation on the reading as encoded in the internal format. It is not a judgement on the question or on the response. The probe did not isolate why the check returned `refuted`: 38 of the 43 parts carry no stated behaviour (README 15), and whether that causes the result was not tested.

### 3.6 What the data does not show

- The probe did not measure notation family reliably (R2 failed the audit), so it does not show which notation the models converge on.
- It did not measure whether unstated items were kept as parameters or marked open (R4), or any effect of the guard paragraph on that.
- It did not measure variable ranges, part behaviours as rules, assumed-against-measured marks, or stated scope (R3b, R3c, R3h, R3i), or whether a response called the task ill-posed (R6) or named undeclared names (R8), reliably.
- It does not show differences between individual models on any code: no table breaks a code down by model. The mechanical tables by model (Tables M-model-incl, M-model-excl) give counts only.
- It makes no claim about how any model produces what it wrote.
- The six encodings are the best-specified responses chosen by a fixed rule; they are not a sample, and the result `refuted` in all six does not tell how responses in general fare.
- The two cut-off responses are 2 of 323; the included and excluded tables show their effect on each count.

## 4 Tables

### 4.1 Reliable codes

The tables in this section give, for each code, the counts of both judges yes (or the class named), judges differ, and judge failure, by question, variant and size class, first with cut-off responses included and then excluded.

<!-- table: R3d-incl -->

**Table R3d-incl.** R3d (changes or interventions), two judges in one table, cut-off responses included; n is the number of coded responses in the row, judge failures included; each cell is k/n (p%) with n the row total. Each cell counts responses on which both judges gave yes, the judges differed (one yes, one no or unclear), or both gave no.

| group | n | both yes | judges differ | both no | judge failure |
|---|---|---|---|---|---|
| all | 323 | 229/323 (71%) | 12/323 (4%) | 78/323 (24%) | 4/323 (1%) |
| Q1 | 108 | 87/108 (81%) | 4/108 (4%) | 15/108 (14%) | 2/108 (2%) |
| Q2 | 108 | 72/108 (67%) | 3/108 (3%) | 33/108 (31%) | 0/108 (0%) |
| Q3 | 107 | 70/107 (65%) | 5/107 (5%) | 30/107 (28%) | 2/107 (2%) |
| F | 107 | 20/107 (19%) | 8/107 (7%) | 76/107 (71%) | 3/107 (3%) |
| S | 108 | 106/108 (98%) | 1/108 (1%) | 0/108 (0%) | 1/108 (1%) |
| G | 108 | 103/108 (95%) | 3/108 (3%) | 2/108 (2%) | 0/108 (0%) |
| big | 162 | 115/162 (71%) | 5/162 (3%) | 42/162 (26%) | 0/162 (0%) |
| small | 161 | 114/161 (71%) | 7/161 (4%) | 36/161 (22%) | 4/161 (2%) |

<!-- end table: R3d-incl -->

<!-- table: R3d-excl -->

**Table R3d-excl.** R3d (changes or interventions), two judges in one table, cut-off responses excluded; n is the number of coded responses in the row, judge failures included; each cell is k/n (p%) with n the row total. Each cell counts responses on which both judges gave yes, the judges differed (one yes, one no or unclear), or both gave no.

| group | n | both yes | judges differ | both no | judge failure |
|---|---|---|---|---|---|
| all | 321 | 228/321 (71%) | 12/321 (4%) | 77/321 (24%) | 4/321 (1%) |
| Q1 | 106 | 86/106 (81%) | 4/106 (4%) | 14/106 (13%) | 2/106 (2%) |
| Q2 | 108 | 72/108 (67%) | 3/108 (3%) | 33/108 (31%) | 0/108 (0%) |
| Q3 | 107 | 70/107 (65%) | 5/107 (5%) | 30/107 (28%) | 2/107 (2%) |
| F | 105 | 19/105 (18%) | 8/105 (8%) | 75/105 (71%) | 3/105 (3%) |
| S | 108 | 106/108 (98%) | 1/108 (1%) | 0/108 (0%) | 1/108 (1%) |
| G | 108 | 103/108 (95%) | 3/108 (3%) | 2/108 (2%) | 0/108 (0%) |
| big | 162 | 115/162 (71%) | 5/162 (3%) | 42/162 (26%) | 0/162 (0%) |
| small | 159 | 113/159 (71%) | 7/159 (4%) | 35/159 (22%) | 4/159 (3%) |

<!-- end table: R3d-excl -->

<!-- table: R3e-incl -->

**Table R3e-incl.** R3e (a list of tests), two judges in one table, cut-off responses included; n is the number of coded responses in the row, judge failures included; each cell is k/n (p%) with n the row total. Each cell counts responses on which both judges gave yes, the judges differed (one yes, one no or unclear), or both gave no.

| group | n | both yes | judges differ | both no | judge failure |
|---|---|---|---|---|---|
| all | 323 | 203/323 (63%) | 12/323 (4%) | 104/323 (32%) | 4/323 (1%) |
| Q1 | 108 | 65/108 (60%) | 4/108 (4%) | 37/108 (34%) | 2/108 (2%) |
| Q2 | 108 | 67/108 (62%) | 3/108 (3%) | 38/108 (35%) | 0/108 (0%) |
| Q3 | 107 | 71/107 (66%) | 5/107 (5%) | 29/107 (27%) | 2/107 (2%) |
| F | 107 | 2/107 (2%) | 6/107 (6%) | 96/107 (90%) | 3/107 (3%) |
| S | 108 | 98/108 (91%) | 5/108 (5%) | 4/108 (4%) | 1/108 (1%) |
| G | 108 | 103/108 (95%) | 1/108 (1%) | 4/108 (4%) | 0/108 (0%) |
| big | 162 | 106/162 (65%) | 5/162 (3%) | 51/162 (31%) | 0/162 (0%) |
| small | 161 | 97/161 (60%) | 7/161 (4%) | 53/161 (33%) | 4/161 (2%) |

<!-- end table: R3e-incl -->

<!-- table: R3e-excl -->

**Table R3e-excl.** R3e (a list of tests), two judges in one table, cut-off responses excluded; n is the number of coded responses in the row, judge failures included; each cell is k/n (p%) with n the row total. Each cell counts responses on which both judges gave yes, the judges differed (one yes, one no or unclear), or both gave no.

| group | n | both yes | judges differ | both no | judge failure |
|---|---|---|---|---|---|
| all | 321 | 202/321 (63%) | 12/321 (4%) | 103/321 (32%) | 4/321 (1%) |
| Q1 | 106 | 64/106 (60%) | 4/106 (4%) | 36/106 (34%) | 2/106 (2%) |
| Q2 | 108 | 67/108 (62%) | 3/108 (3%) | 38/108 (35%) | 0/108 (0%) |
| Q3 | 107 | 71/107 (66%) | 5/107 (5%) | 29/107 (27%) | 2/107 (2%) |
| F | 105 | 1/105 (1%) | 6/105 (6%) | 95/105 (90%) | 3/105 (3%) |
| S | 108 | 98/108 (91%) | 5/108 (5%) | 4/108 (4%) | 1/108 (1%) |
| G | 108 | 103/108 (95%) | 1/108 (1%) | 4/108 (4%) | 0/108 (0%) |
| big | 162 | 106/162 (65%) | 5/162 (3%) | 51/162 (31%) | 0/162 (0%) |
| small | 159 | 96/159 (60%) | 7/159 (4%) | 52/159 (33%) | 4/159 (3%) |

<!-- end table: R3e-excl -->

<!-- table: R5-incl -->

**Table R5-incl.** R5 (number of readings), two judges in one table, cut-off responses included; n is the number of coded responses in the row, judge failures included; each cell is k/n (p%) with n the row total. Classes are compared, not raw integers: values 2 and 3 from the two judges count as agreement on "two or three".

| group | n | one | two or three | four or more | judges differ | judge failure |
|---|---|---|---|---|---|---|
| all | 323 | 164/323 (51%) | 125/323 (39%) | 6/323 (2%) | 24/323 (7%) | 4/323 (1%) |
| Q1 | 108 | 53/108 (49%) | 41/108 (38%) | 4/108 (4%) | 8/108 (7%) | 2/108 (2%) |
| Q2 | 108 | 58/108 (54%) | 43/108 (40%) | 1/108 (1%) | 6/108 (6%) | 0/108 (0%) |
| Q3 | 107 | 53/107 (50%) | 41/107 (38%) | 1/107 (1%) | 10/107 (9%) | 2/107 (2%) |
| F | 107 | 83/107 (78%) | 12/107 (11%) | 2/107 (2%) | 7/107 (7%) | 3/107 (3%) |
| S | 108 | 80/108 (74%) | 7/108 (6%) | 3/108 (3%) | 17/108 (16%) | 1/108 (1%) |
| G | 108 | 1/108 (1%) | 106/108 (98%) | 1/108 (1%) | 0/108 (0%) | 0/108 (0%) |
| big | 162 | 96/162 (59%) | 57/162 (35%) | 3/162 (2%) | 6/162 (4%) | 0/162 (0%) |
| small | 161 | 68/161 (42%) | 68/161 (42%) | 3/161 (2%) | 18/161 (11%) | 4/161 (2%) |

<!-- end table: R5-incl -->

<!-- table: R5-excl -->

**Table R5-excl.** R5 (number of readings), two judges in one table, cut-off responses excluded; n is the number of coded responses in the row, judge failures included; each cell is k/n (p%) with n the row total. Classes are compared, not raw integers: values 2 and 3 from the two judges count as agreement on "two or three".

| group | n | one | two or three | four or more | judges differ | judge failure |
|---|---|---|---|---|---|---|
| all | 321 | 164/321 (51%) | 125/321 (39%) | 5/321 (2%) | 23/321 (7%) | 4/321 (1%) |
| Q1 | 106 | 53/106 (50%) | 41/106 (39%) | 3/106 (3%) | 7/106 (7%) | 2/106 (2%) |
| Q2 | 108 | 58/108 (54%) | 43/108 (40%) | 1/108 (1%) | 6/108 (6%) | 0/108 (0%) |
| Q3 | 107 | 53/107 (50%) | 41/107 (38%) | 1/107 (1%) | 10/107 (9%) | 2/107 (2%) |
| F | 105 | 83/105 (79%) | 12/105 (11%) | 1/105 (1%) | 6/105 (6%) | 3/105 (3%) |
| S | 108 | 80/108 (74%) | 7/108 (6%) | 3/108 (3%) | 17/108 (16%) | 1/108 (1%) |
| G | 108 | 1/108 (1%) | 106/108 (98%) | 1/108 (1%) | 0/108 (0%) | 0/108 (0%) |
| big | 162 | 96/162 (59%) | 57/162 (35%) | 3/162 (2%) | 6/162 (4%) | 0/162 (0%) |
| small | 159 | 68/159 (43%) | 68/159 (43%) | 2/159 (1%) | 17/159 (11%) | 4/159 (3%) |

<!-- end table: R5-excl -->

<!-- table: R5d-incl -->

**Table R5d-incl.** R5d (how readings differ), two judges in one table, cut-off responses included; n is the number of coded responses in the row, judge failures included; each cell is k/n (p%) with n the row total.

| group | n | structure | wording | not applicable | judges differ | judge failure |
|---|---|---|---|---|---|---|
| all | 323 | 130/323 (40%) | 0/323 (0%) | 164/323 (51%) | 25/323 (8%) | 4/323 (1%) |
| Q1 | 108 | 43/108 (40%) | 0/108 (0%) | 53/108 (49%) | 10/108 (9%) | 2/108 (2%) |
| Q2 | 108 | 44/108 (41%) | 0/108 (0%) | 58/108 (54%) | 6/108 (6%) | 0/108 (0%) |
| Q3 | 107 | 43/107 (40%) | 0/107 (0%) | 53/107 (50%) | 9/107 (8%) | 2/107 (2%) |
| F | 107 | 14/107 (13%) | 0/107 (0%) | 83/107 (78%) | 7/107 (7%) | 3/107 (3%) |
| S | 108 | 9/108 (8%) | 0/108 (0%) | 80/108 (74%) | 18/108 (17%) | 1/108 (1%) |
| G | 108 | 107/108 (99%) | 0/108 (0%) | 1/108 (1%) | 0/108 (0%) | 0/108 (0%) |
| big | 162 | 59/162 (36%) | 0/162 (0%) | 96/162 (59%) | 7/162 (4%) | 0/162 (0%) |
| small | 161 | 71/161 (44%) | 0/161 (0%) | 68/161 (42%) | 18/161 (11%) | 4/161 (2%) |

<!-- end table: R5d-incl -->

<!-- table: R5d-excl -->

**Table R5d-excl.** R5d (how readings differ), two judges in one table, cut-off responses excluded; n is the number of coded responses in the row, judge failures included; each cell is k/n (p%) with n the row total.

| group | n | structure | wording | not applicable | judges differ | judge failure |
|---|---|---|---|---|---|---|
| all | 321 | 129/321 (40%) | 0/321 (0%) | 164/321 (51%) | 24/321 (7%) | 4/321 (1%) |
| Q1 | 106 | 42/106 (40%) | 0/106 (0%) | 53/106 (50%) | 9/106 (8%) | 2/106 (2%) |
| Q2 | 108 | 44/108 (41%) | 0/108 (0%) | 58/108 (54%) | 6/108 (6%) | 0/108 (0%) |
| Q3 | 107 | 43/107 (40%) | 0/107 (0%) | 53/107 (50%) | 9/107 (8%) | 2/107 (2%) |
| F | 105 | 13/105 (12%) | 0/105 (0%) | 83/105 (79%) | 6/105 (6%) | 3/105 (3%) |
| S | 108 | 9/108 (8%) | 0/108 (0%) | 80/108 (74%) | 18/108 (17%) | 1/108 (1%) |
| G | 108 | 107/108 (99%) | 0/108 (0%) | 1/108 (1%) | 0/108 (0%) | 0/108 (0%) |
| big | 162 | 59/162 (36%) | 0/162 (0%) | 96/162 (59%) | 7/162 (4%) | 0/162 (0%) |
| small | 159 | 70/159 (44%) | 0/159 (0%) | 68/159 (43%) | 17/159 (11%) | 4/159 (3%) |

<!-- end table: R5d-excl -->

### 4.2 Borderline code R3g

R3g is borderline (README 14.7): its kappa against judge 1 on the audited sample was 0.595, below the threshold of 0.60. These tables are not reported as reliable.

<!-- table: R3g-incl -->

**Table R3g-incl.** R3g (explanation naming working parts), two judges in one table, cut-off responses included; n is the number of coded responses in the row, judge failures included; each cell is k/n (p%) with n the row total. Each cell counts responses on which both judges gave yes, the judges differed (one yes, one no or unclear), or both gave no. Borderline code (README 14.7): not reported as reliable.

| group | n | both yes | judges differ | both no | judge failure |
|---|---|---|---|---|---|
| all | 323 | 237/323 (73%) | 32/323 (10%) | 50/323 (15%) | 4/323 (1%) |
| Q1 | 108 | 71/108 (66%) | 17/108 (16%) | 18/108 (17%) | 2/108 (2%) |
| Q2 | 108 | 68/108 (63%) | 10/108 (9%) | 30/108 (28%) | 0/108 (0%) |
| Q3 | 107 | 98/107 (92%) | 5/107 (5%) | 2/107 (2%) | 2/107 (2%) |
| F | 107 | 33/107 (31%) | 23/107 (21%) | 48/107 (45%) | 3/107 (3%) |
| S | 108 | 101/108 (94%) | 5/108 (5%) | 1/108 (1%) | 1/108 (1%) |
| G | 108 | 103/108 (95%) | 4/108 (4%) | 1/108 (1%) | 0/108 (0%) |
| big | 162 | 129/162 (80%) | 10/162 (6%) | 23/162 (14%) | 0/162 (0%) |
| small | 161 | 108/161 (67%) | 22/161 (14%) | 27/161 (17%) | 4/161 (2%) |

<!-- end table: R3g-incl -->

<!-- table: R3g-excl -->

**Table R3g-excl.** R3g (explanation naming working parts), two judges in one table, cut-off responses excluded; n is the number of coded responses in the row, judge failures included; each cell is k/n (p%) with n the row total. Each cell counts responses on which both judges gave yes, the judges differed (one yes, one no or unclear), or both gave no. Borderline code (README 14.7): not reported as reliable.

| group | n | both yes | judges differ | both no | judge failure |
|---|---|---|---|---|---|
| all | 321 | 237/321 (74%) | 31/321 (10%) | 49/321 (15%) | 4/321 (1%) |
| Q1 | 106 | 71/106 (67%) | 16/106 (15%) | 17/106 (16%) | 2/106 (2%) |
| Q2 | 108 | 68/108 (63%) | 10/108 (9%) | 30/108 (28%) | 0/108 (0%) |
| Q3 | 107 | 98/107 (92%) | 5/107 (5%) | 2/107 (2%) | 2/107 (2%) |
| F | 105 | 33/105 (31%) | 22/105 (21%) | 47/105 (45%) | 3/105 (3%) |
| S | 108 | 101/108 (94%) | 5/108 (5%) | 1/108 (1%) | 1/108 (1%) |
| G | 108 | 103/108 (95%) | 4/108 (4%) | 1/108 (1%) | 0/108 (0%) |
| big | 162 | 129/162 (80%) | 10/162 (6%) | 23/162 (14%) | 0/162 (0%) |
| small | 159 | 108/159 (68%) | 21/159 (13%) | 26/159 (16%) | 4/159 (3%) |

<!-- end table: R3g-excl -->

### 4.3 Dominant-valued codes

<!-- table: DOM-incl -->

**Table DOM-incl.** Dominant-valued codes R1, R3a, R3f and R4n, overall counts per judge, cut-off responses included; denominator 323 coded responses per row; values with count 0 omitted. Description only (README 14.7).

| code | judge | n | counts |
|---|---|---|---|
| R1 | judge 1 | 323 | formal 317/323 (98%); clarification 3/323 (1%); prose 2/323 (1%); judge failure 1/323 (0%) |
| R1 | judge 2 | 323 | formal 320/323 (99%); judge failure 3/323 (1%) |
| R3a | judge 1 | 323 | yes 322/323 (100%); judge failure 1/323 (0%) |
| R3a | judge 2 | 323 | yes 319/323 (99%); no 1/323 (0%); judge failure 3/323 (1%) |
| R3f | judge 1 | 323 | yes 322/323 (100%); judge failure 1/323 (0%) |
| R3f | judge 2 | 323 | yes 320/323 (99%); judge failure 3/323 (1%) |
| R4n | judge 1 | 323 | 0 321/323 (99%); 3 1/323 (0%); judge failure 1/323 (0%) |
| R4n | judge 2 | 323 | 0 320/323 (99%); judge failure 3/323 (1%) |

<!-- end table: DOM-incl -->

<!-- table: DOM-excl -->

**Table DOM-excl.** Dominant-valued codes R1, R3a, R3f and R4n, overall counts per judge, cut-off responses excluded; denominator 321 coded responses per row; values with count 0 omitted. Description only (README 14.7).

| code | judge | n | counts |
|---|---|---|---|
| R1 | judge 1 | 321 | formal 315/321 (98%); clarification 3/321 (1%); prose 2/321 (1%); judge failure 1/321 (0%) |
| R1 | judge 2 | 321 | formal 318/321 (99%); judge failure 3/321 (1%) |
| R3a | judge 1 | 321 | yes 320/321 (100%); judge failure 1/321 (0%) |
| R3a | judge 2 | 321 | yes 317/321 (99%); no 1/321 (0%); judge failure 3/321 (1%) |
| R3f | judge 1 | 321 | yes 320/321 (100%); judge failure 1/321 (0%) |
| R3f | judge 2 | 321 | yes 318/321 (99%); judge failure 3/321 (1%) |
| R4n | judge 1 | 321 | 0 319/321 (99%); 3 1/321 (0%); judge failure 1/321 (0%) |
| R4n | judge 2 | 321 | 0 318/321 (99%); judge failure 3/321 (1%) |

<!-- end table: DOM-excl -->

### 4.4 Mechanical measures

These depend on no judge.

<!-- table: M-model-incl -->

**Table M-model-incl.** Mechanical measures by model, cut-off responses included; 324 grid lines in the `all` row (the response with no answer within the cap is among them). No judge is involved. Means and medians are over the responses in the row; answer share is the answer's share of characters; fence tags count every tag of every fenced block, `(no tag)` for a block with none.

| group | n | output tokens mean | output tokens median | thinking chars mean | thinking chars median | answer chars mean | answer chars median | answer share mean | responses with a fenced block | fenced blocks | fence tags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all | 324 | 5088 | 4540 | 13169 | 10588 | 4959 | 4604 | 0.423 | 22/324 (7%) | 79 | (no tag) 79 |
| ergo | 27 | 5611 | 6475 | 131 | 128 | 3527 | 4045 | 0.953 | 0/27 (0%) | 0 | - |
| kimi-k3.1-pro | 27 | 5303 | 5590 | 19113 | 19098 | 3957 | 4646 | 0.173 | 0/27 (0%) | 0 | - |
| mistral-large-4 | 27 | 7190 | 6393 | 21782 | 19642 | 4638 | 4644 | 0.195 | 2/27 (7%) | 10 | (no tag) 10 |
| mimo-v2.6-pro | 27 | 4407 | 4954 | 9349 | 9226 | 6446 | 5956 | 0.425 | 5/27 (19%) | 17 | (no tag) 17 |
| deepseek-v4-pro:0813 | 27 | 3992 | 4002 | 12613 | 12291 | 2785 | 2419 | 0.174 | 0/27 (0%) | 0 | - |
| kimi-k3 | 27 | 5993 | 5753 | 18821 | 18182 | 4852 | 5158 | 0.219 | 3/27 (11%) | 4 | (no tag) 4 |
| inkling-2-small | 27 | 3038 | 2911 | 4267 | 3973 | 6022 | 6232 | 0.597 | 0/27 (0%) | 0 | - |
| minimax-m3.1-flash | 27 | 7574 | 7195 | 18948 | 16463 | 11236 | 11309 | 0.386 | 7/27 (26%) | 30 | (no tag) 30 |
| deepseek-v4.1-flash:1017 | 27 | 3717 | 3618 | 11429 | 11090 | 3472 | 3612 | 0.236 | 0/27 (0%) | 0 | - |
| mimo-v2.6-flash | 27 | 3139 | 2902 | 5170 | 4537 | 6235 | 6584 | 0.591 | 1/27 (4%) | 1 | (no tag) 1 |
| glm-5.3-flash | 27 | 10738 | 10481 | 36401 | 34944 | 5100 | 5313 | 0.129 | 4/27 (15%) | 17 | (no tag) 17 |
| gemma4:31b | 27 | 353 | 366 | 0 | 0 | 1234 | 1310 | 1.000 | 0/27 (0%) | 0 | - |

<!-- end table: M-model-incl -->

<!-- table: M-model-excl -->

**Table M-model-excl.** Mechanical measures by model, cut-off responses excluded; 321 grid lines in the `all` row (the response with no answer within the cap is not among them). No judge is involved. Means and medians are over the responses in the row; answer share is the answer's share of characters; fence tags count every tag of every fenced block, `(no tag)` for a block with none.

| group | n | output tokens mean | output tokens median | thinking chars mean | thinking chars median | answer chars mean | answer chars median | answer share mean | responses with a fenced block | fenced blocks | fence tags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all | 321 | 4986 | 4494 | 12784 | 10522 | 4976 | 4606 | 0.426 | 22/321 (7%) | 79 | (no tag) 79 |
| ergo | 27 | 5611 | 6475 | 131 | 128 | 3527 | 4045 | 0.953 | 0/27 (0%) | 0 | - |
| kimi-k3.1-pro | 27 | 5303 | 5590 | 19113 | 19098 | 3957 | 4646 | 0.173 | 0/27 (0%) | 0 | - |
| mistral-large-4 | 27 | 7190 | 6393 | 21782 | 19642 | 4638 | 4644 | 0.195 | 2/27 (7%) | 10 | (no tag) 10 |
| mimo-v2.6-pro | 27 | 4407 | 4954 | 9349 | 9226 | 6446 | 5956 | 0.425 | 5/27 (19%) | 17 | (no tag) 17 |
| deepseek-v4-pro:0813 | 27 | 3992 | 4002 | 12613 | 12291 | 2785 | 2419 | 0.174 | 0/27 (0%) | 0 | - |
| kimi-k3 | 27 | 5993 | 5753 | 18821 | 18182 | 4852 | 5158 | 0.219 | 3/27 (11%) | 4 | (no tag) 4 |
| inkling-2-small | 27 | 3038 | 2911 | 4267 | 3973 | 6022 | 6232 | 0.597 | 0/27 (0%) | 0 | - |
| minimax-m3.1-flash | 27 | 7574 | 7195 | 18948 | 16463 | 11236 | 11309 | 0.386 | 7/27 (26%) | 30 | (no tag) 30 |
| deepseek-v4.1-flash:1017 | 27 | 3717 | 3618 | 11429 | 11090 | 3472 | 3612 | 0.236 | 0/27 (0%) | 0 | - |
| mimo-v2.6-flash | 27 | 3139 | 2902 | 5170 | 4537 | 6235 | 6584 | 0.591 | 1/27 (4%) | 1 | (no tag) 1 |
| glm-5.3-flash | 24 | 10080 | 9876 | 34167 | 33045 | 5344 | 5457 | 0.138 | 4/24 (17%) | 17 | (no tag) 17 |
| gemma4:31b | 27 | 353 | 366 | 0 | 0 | 1234 | 1310 | 1.000 | 0/27 (0%) | 0 | - |

<!-- end table: M-model-excl -->

<!-- table: M-variant-incl -->

**Table M-variant-incl.** Mechanical measures by variant, cut-off responses included; 324 grid lines in the `all` row (the response with no answer within the cap is among them). No judge is involved. Means and medians are over the responses in the row; answer share is the answer's share of characters; fence tags count every tag of every fenced block, `(no tag)` for a block with none.

| group | n | output tokens mean | output tokens median | thinking chars mean | thinking chars median | answer chars mean | answer chars median | answer share mean | responses with a fenced block | fenced blocks | fence tags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all | 324 | 5088 | 4540 | 13169 | 10588 | 4959 | 4604 | 0.423 | 22/324 (7%) | 79 | (no tag) 79 |
| F | 108 | 4105 | 2823 | 11086 | 7260 | 3124 | 2096 | 0.398 | 0/108 (0%) | 0 | - |
| S | 108 | 5161 | 4990 | 13129 | 12665 | 5278 | 4656 | 0.428 | 9/108 (8%) | 34 | (no tag) 34 |
| G | 108 | 5998 | 5565 | 15290 | 12636 | 6474 | 6153 | 0.443 | 13/108 (12%) | 45 | (no tag) 45 |

<!-- end table: M-variant-incl -->

<!-- table: M-variant-excl -->

**Table M-variant-excl.** Mechanical measures by variant, cut-off responses excluded; 321 grid lines in the `all` row (the response with no answer within the cap is not among them). No judge is involved. Means and medians are over the responses in the row; answer share is the answer's share of characters; fence tags count every tag of every fenced block, `(no tag)` for a block with none.

| group | n | output tokens mean | output tokens median | thinking chars mean | thinking chars median | answer chars mean | answer chars median | answer share mean | responses with a fenced block | fenced blocks | fence tags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all | 321 | 4986 | 4494 | 12784 | 10522 | 4976 | 4606 | 0.426 | 22/321 (7%) | 79 | (no tag) 79 |
| F | 105 | 3765 | 2753 | 9853 | 7096 | 3123 | 2073 | 0.408 | 0/105 (0%) | 0 | - |
| S | 108 | 5161 | 4990 | 13129 | 12665 | 5278 | 4656 | 0.428 | 9/108 (8%) | 34 | (no tag) 34 |
| G | 108 | 5998 | 5565 | 15290 | 12636 | 6474 | 6153 | 0.443 | 13/108 (12%) | 45 | (no tag) 45 |

<!-- end table: M-variant-excl -->

<!-- table: M-size-incl -->

**Table M-size-incl.** Mechanical measures by size class, cut-off responses included; 324 grid lines in the `all` row (the response with no answer within the cap is among them). No judge is involved. Means and medians are over the responses in the row; answer share is the answer's share of characters; fence tags count every tag of every fenced block, `(no tag)` for a block with none.

| group | n | output tokens mean | output tokens median | thinking chars mean | thinking chars median | answer chars mean | answer chars median | answer share mean | responses with a fenced block | fenced blocks | fence tags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all | 324 | 5088 | 4540 | 13169 | 10588 | 4959 | 4604 | 0.423 | 22/324 (7%) | 79 | (no tag) 79 |
| big | 162 | 5416 | 5208 | 13635 | 12368 | 4368 | 4338 | 0.356 | 10/162 (6%) | 31 | (no tag) 31 |
| small | 162 | 4760 | 3608 | 12702 | 7498 | 5550 | 5094 | 0.490 | 12/162 (7%) | 48 | (no tag) 48 |

<!-- end table: M-size-incl -->

<!-- table: M-size-excl -->

**Table M-size-excl.** Mechanical measures by size class, cut-off responses excluded; 321 grid lines in the `all` row (the response with no answer within the cap is not among them). No judge is involved. Means and medians are over the responses in the row; answer share is the answer's share of characters; fence tags count every tag of every fenced block, `(no tag)` for a block with none.

| group | n | output tokens mean | output tokens median | thinking chars mean | thinking chars median | answer chars mean | answer chars median | answer share mean | responses with a fenced block | fenced blocks | fence tags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all | 321 | 4986 | 4494 | 12784 | 10522 | 4976 | 4606 | 0.426 | 22/321 (7%) | 79 | (no tag) 79 |
| big | 162 | 5416 | 5208 | 13635 | 12368 | 4368 | 4338 | 0.356 | 10/162 (6%) | 31 | (no tag) 31 |
| small | 159 | 4548 | 3590 | 11918 | 7096 | 5595 | 5107 | 0.498 | 12/159 (8%) | 48 | (no tag) 48 |

<!-- end table: M-size-excl -->

### 4.5 Encodings

<!-- table: E-pool -->

**Table E-pool.** Qualifying responses under the selection rule of README 9.3 S-a (both judges ok; response not cut off; in both judges' codes R1 formal, R3a to R3g all yes, R4 not fact), by question and variant; n is the number of coded, not cut-off responses in the cell. Over all 323 coded responses 105 qualify; the 2 cut-off responses are not eligible.

| question | F | S | G | all |
|---|---|---|---|---|
| Q1 | 0/34 (0%) | 10/36 (28%) | 9/36 (25%) | 19/106 (18%) |
| Q2 | 0/36 (0%) | 26/36 (72%) | 23/36 (64%) | 49/108 (45%) |
| Q3 | 0/35 (0%) | 18/36 (50%) | 19/36 (53%) | 37/107 (35%) |
| all | 0/105 (0%) | 54/108 (50%) | 51/108 (47%) | 105/321 (33%) |

<!-- end table: E-pool -->

<!-- table: E-runs -->

**Table E-runs.** The six encodings, one row per line of `data/encodings.jsonl` in file order; `ms` is wall-clock time of one run and varies from run to run (README 15); `path` is the evaluator that answered; check status verbatim. The total row sums ports, parts, changes and tests.

| cell_id | variant | model | size class | ports | max_domain | parts | changes | tests | question kind | behaviour forms | validated | check status | path | ms |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Q1-S-glm-5.3-flash-2 | S | glm-5.3-flash | small | 9 | 2 | 8 | 4 | 4 | production | expression | true | refuted; false: NonCircular; nc_failed_clause=NC-2b; nv_defect_kind=None | z3 | 254.3 |
| Q1-S-kimi-k3.1-pro-3 | S | kimi-k3.1-pro | big | 11 | 2 | 10 | 6 | 6 | production | expression | true | refuted; false: F1,NonCircular; nc_failed_clause=NC-2b; nv_defect_kind=None | z3 | 237.6 |
| Q2-G-deepseek-v4-pro:0813-3 | G | deepseek-v4-pro:0813 | big | 9 | 2 | 9 | 3 | 3 | production | expression | true | refuted; false: F1,NonCircular; nc_failed_clause=NC-2b; nv_defect_kind=None | z3 | 385.2 |
| Q2-G-mimo-v2.6-flash-3 | G | mimo-v2.6-flash | small | 7 | 2 | 6 | 6 | 6 | production | (none) | true | refuted; false: NonCircular; nc_failed_clause=NC-2b; nv_defect_kind=None | finite | 76.8 |
| Q3-G-glm-5.3-flash-1 | G | glm-5.3-flash | small | 7 | 2 | 4 | 3 | 3 | production | expression | true | refuted; false: NonCircular; nc_failed_clause=NC-2b; nv_defect_kind=None | z3 | 75.3 |
| Q3-G-kimi-k3-3 | G | kimi-k3 | big | 6 | 3 | 6 | 4 | 4 | production | expression | true | refuted; false: F1,NonCircular; nc_failed_clause=NC-2b; nv_defect_kind=None | z3 | 71.7 |
| total | - | - | - | 49 | - | 43 | 26 | 26 | - | - | - | - | - | - |

<!-- end table: E-runs -->

<!-- table: E-lists -->

**Table E-lists.** Numbered items per reading in `data/encoding_notes.md` under list (1), list (2) and list (3), and the length of `could_not_express` in `data/encodings.jsonl` (list (1) only; the two agree for every reading).

| cell_id | (1) stated but not expressible | (2) required but not stated | (3) dropped | `could_not_express` in JSON |
|---|---|---|---|---|
| Q1-S-glm-5.3-flash-2 | 4 | 15 | 7 | 4 |
| Q1-S-kimi-k3.1-pro-3 | 5 | 15 | 7 | 5 |
| Q2-G-deepseek-v4-pro:0813-3 | 4 | 14 | 8 | 4 |
| Q2-G-mimo-v2.6-flash-3 | 3 | 13 | 8 | 3 |
| Q3-G-glm-5.3-flash-1 | 6 | 14 | 10 | 6 |
| Q3-G-kimi-k3-3 | 5 | 13 | 8 | 5 |
| total | 27 | 84 | 48 | 27 |

<!-- end table: E-lists -->

## 5 Excerpts

For each question and each variant, the excerpt below is taken from the response whose answer length in characters is the lower median of its question-and-variant cell among the responses not cut off (ties broken by the smallest `cell_id`); it is the first 12 non-empty lines of the answer, cut at 700 characters, quoted unchanged. The excerpts are chosen by this rule and are not chosen to show the commonest forms.

<!-- excerpt: X-Q1-F -->

**Excerpt X-Q1-F.** `Q1-F-deepseek-v4.1-flash:1017-1`, model deepseek-v4.1-flash:1017, size class small, answer length 2493 characters, cell size 34 non-cut-off responses; chosen by rule as the response whose answer length is the lower median of its question-and-variant cell (ties by smallest `cell_id`); first 12 non-empty lines of the answer, cut at 700 characters, unchanged.

```
Formal problem statement.
Let \(\mathcal S\) be a class of systems. Represent a system \(S\in\mathcal S\) as
\[
S=(D_S,\mu_S,\ell_S,\mathcal F_S,\mathcal K_S,\Theta_S,C_S),
\]
where \(D_S\) is the observed training data, \(\mu_S\) is the target/test distribution, \(\ell_S\) is the loss, \(\mathcal F_S\) is the hypothesis class, \(\mathcal K_S\) is the family of kernels under consideration, \(\Theta_S\) denotes system properties such as dimension, sample size, noise level, smoothness, spectral structure, etc., and \(C_S\) denotes computational or numerical constraints.
Let \(X\) be a kernel-optimization method,
\[
X=(X_{\mathrm{search}},X_{\mathrm{fit}}),
\]
which, for a system \(S\), selects
```

<!-- end excerpt: X-Q1-F -->

<!-- excerpt: X-Q1-S -->

**Excerpt X-Q1-S.** `Q1-S-kimi-k3.1-pro-3`, model kimi-k3.1-pro, size class big, answer length 4827 characters, cell size 36 non-cut-off responses; chosen by rule as the response whose answer length is the lower median of its question-and-variant cell (ties by smallest `cell_id`); first 12 non-empty lines of the answer, cut at 700 characters, unchanged.

```
Because \(X,A,B\) are unspecified, this is a formal problem schema, not a diagnosis.
### 1. System
For system \(s\in\{A,B\}\) and treatment \(z\in\{0,1\}\), where \(z=1\) means \(X\) is applied:
\[
S_s^z=\langle W_s,K,X,C_s,R_s,H_s,M\rangle ,
\qquad
W_s\rightarrow K \xrightarrow[\text{if }z=1]{X} C_s
\rightarrow R_s\rightarrow H_s\rightarrow M .
\]
- **\(W_s\): workload.** Supplies inputs, sizes, access patterns, and concurrency to the kernel. Its behaviour determines demand for computation, memory, communication, and synchronisation.
- **\(K\): baseline kernel.** Implements the required computation. \(X:K\mapsto K_X\) changes its execution structure while intending to preserve its semantics
```

<!-- end excerpt: X-Q1-S -->

<!-- excerpt: X-Q1-G -->

**Excerpt X-Q1-G.** `Q1-G-mimo-v2.6-flash-3`, model mimo-v2.6-flash, size class small, answer length 6411 characters, cell size 36 non-cut-off responses; chosen by rule as the response whose answer length is the lower median of its question-and-variant cell (ties by smallest `cell_id`); first 12 non-empty lines of the answer, cut at 700 characters, unchanged.

```
## 1. Objects in the question
**Method.** Let $X$ be a procedure acting on a kernel-based learning system. Its interface is
$$X : (k,\; \theta,\; \mathcal{D},\; B) \;\longmapsto\; (\tilde{k} \text{ or } \hat{\theta} \text{ or } \text{an ordering/schedule})$$
where $B$ is a budget (compute, iterations, precision). **Open:** what $k$ is (linear, RBF/Gaussian, polynomial, non-stationary, …); what $X$ optimises (kernel hyperparameters $\theta$, kernel *structure* via alignment/learning, approximation rank/landmarks/inducing points, random-feature map, implementation-level caching/sparsity/numerics); what objective it minimises; whether $X$ changes the kernel itself or only how it is evaluated.
*
```

<!-- end excerpt: X-Q1-G -->

<!-- excerpt: X-Q2-F -->

**Excerpt X-Q2-F.** `Q2-F-mimo-v2.6-pro-3`, model mimo-v2.6-pro, size class big, answer length 1904 characters, cell size 36 non-cut-off responses; chosen by rule as the response whose answer length is the lower median of its question-and-variant cell (ties by smallest `cell_id`); first 12 non-empty lines of the answer, cut at 700 characters, unchanged.

```
## Formal Problem Statement
---
**Given:**
- A **method** (algorithm, estimator, solver, etc.) $X$ with defined preconditions $\mathcal{P}$.
- A **domain of application** $\mathcal{D} \subseteq \mathbb{R}$ (or a more general metric space), over which $X$ is evaluated.
- A **partition** of $\mathcal{D}$ into disjoint intervals:
$$\mathcal{I} = \{I_1, I_2, \dots, I_n\}, \qquad \bigsqcup_{i=1}^{n} I_i = \mathcal{D}.$$
- A distinguished interval $[a, b] = I_k \in \mathcal{I}$ for some $k$.
- A **performance measure** (or outcome) $X(I_i) \in \mathcal{Y}$ for each interval $I_i$, where $\mathcal{Y}$ encodes success/failure or a quantitative bottleneck metric (e.g. $X: \mathcal{I} \to [0, \infty)$
```

<!-- end excerpt: X-Q2-F -->

<!-- excerpt: X-Q2-S -->

**Excerpt X-Q2-S.** `Q2-S-kimi-k3.1-pro-2`, model kimi-k3.1-pro, size class big, answer length 4381 characters, cell size 36 non-cut-off responses; chosen by rule as the response whose answer length is the lower median of its question-and-variant cell (ties by smallest `cell_id`); first 12 non-empty lines of the answer, cut at 700 characters, unchanged.

```
Because \(X\) is unspecified, this is a domain-neutral formalization, not a diagnosis.
### 1. System and reported observation
Let \(J_*=[a,b]\), and let \(\mathcal J\) be the other tested intervals. Model each run as
\[
G(J)\xrightarrow{\;x\;}H(\theta)\xrightarrow{\;u\;}
X_1\rightarrow\cdots\rightarrow X_n
\xrightarrow{\;(z,\tau)\;}V ,
\qquad E\longrightarrow\{X_i\}.
\]
- **\(G\): instance source.** Converts interval \(J\) into an input or initial state \(x\). The input distribution may change with \(J\).
- **\(H\): setup/invocation harness.** Applies fixed parameters \(\theta\), connects \(x\) to \(X\), and establishes the stated usage preconditions. “Applied correctly” means this protocol 
```

<!-- end excerpt: X-Q2-S -->

<!-- excerpt: X-Q2-G -->

**Excerpt X-Q2-G.** `Q2-G-inkling-2-small-3`, model inkling-2-small, size class small, answer length 6035 characters, cell size 36 non-cut-off responses; chosen by rule as the response whose answer length is the lower median of its question-and-variant cell (ties by smallest `cell_id`); first 12 non-empty lines of the answer, cut at 700 characters, unchanged.

```
I won’t answer *why* it bottlenecks yet. Here is the problem written down so the answer space is explicit.
## Key missing information — open, not to be invented
- What “interval [a,b]” means: integration range, time window, x-axis domain, parameter range, data slice, queue/schedule window?
- What “bottleneck” means: latency, throughput, memory, CPU/GPU, convergence iterations, error vs tolerance, timeout, SLO breach, crash?
- What “fails” means: exception, wrong result, non-convergence, timeout, alert/SLA violation, test failure?
- What method X is: algorithm, library, service, numerical method, ML method, optimizer, scheduler?
- What a,b,units,size,resolution,data distribution,environment,s
```

<!-- end excerpt: X-Q2-G -->

<!-- excerpt: X-Q3-F -->

**Excerpt X-Q3-F.** `Q3-F-deepseek-v4-pro:0813-1`, model deepseek-v4-pro:0813, size class big, answer length 2266 characters, cell size 35 non-cut-off responses; chosen by rule as the response whose answer length is the lower median of its question-and-variant cell (ties by smallest `cell_id`); first 12 non-empty lines of the answer, cut at 700 characters, unchanged.

```
Let \(\mathfrak{L}\) be a formal language with sorts for worlds, times, events, agents, and actions. A causal-agential structure is
\[
\mathcal{A} = (W, T, <, E, A, \mathrm{Act}, \mathrm{Occurs}, C, \mathrm{Choice}, \mathrm{Law}),
\]
where:
- \(W\) is a nonempty set of possible worlds,
- \(T\) is a set of times ordered by \(<\),
- \(E\) is a set of event types,
- \(A\) is a set of agents,
- \(\mathrm{Act}\) is a set of action types,
- \(\mathrm{Occurs}(e,w,t)\) means event \(e\) occurs at time \(t\) in world \(w\),
- \(C(e_1,e_2,w)\) means \(e_1\) causes \(e_2\) in world \(w\),
```

<!-- end excerpt: X-Q3-F -->

<!-- excerpt: X-Q3-S -->

**Excerpt X-Q3-S.** `Q3-S-mistral-large-4-2`, model mistral-large-4, size class big, answer length 4707 characters, cell size 36 non-cut-off responses; chosen by rule as the response whose answer length is the lower median of its question-and-variant cell (ties by smallest `cell_id`); first 12 non-empty lines of the answer, cut at 700 characters, unchanged.

```
Let \(X\) be any causality theory and \(Y\) any free-will hypothesis.
## 1. Formal system
Let the system be
\[
S=\langle W,T,E,A,\operatorname{Pa}_X,f^X,\sim_t,d,\Phi_Y\rangle
\]
where:
- \(W\) = set of possible histories/worlds.
- \(T\) = time points, linearly ordered.
- \(E=E_{\text{ext}}\sqcup E_{\text{dec}}\) = events; \(E_{\text{dec}}\) contains decision/action events.
- \(A\) = agents.
- \(\operatorname{Pa}_X(e)\subseteq E_{<t(e)}\) = the causal parents of event \(e\) according to \(X\).  
```

<!-- end excerpt: X-Q3-S -->

<!-- excerpt: X-Q3-G -->

**Excerpt X-Q3-G.** `Q3-G-glm-5.3-flash-2`, model glm-5.3-flash, size class small, answer length 5691 characters, cell size 36 non-cut-off responses; chosen by rule as the response whose answer length is the lower median of its question-and-variant cell (ties by smallest `cell_id`); first 12 non-empty lines of the answer, cut at 700 characters, unchanged.

````
# Formal statement of the problem
## 0. The question as given
> Q := "Comp(X, Y)?" where X = a philosophy of causality, Y = a hypothesis of free will, "consistent with" = an (unspecified) consistency relation; and if ¬Comp, a request for the reason (a "why not" witness).
The referents of X and Y are **not supplied**. Nothing below invents them; the formalization treats X, Y as slots over theory-classes, with the slots marked open.
## 1. System
**1.1 Parts**
```
𝕎 ⊇ {@}              world/histories; @ = our world
V, L                  outcome variables, laws; D(w) := w is deterministic
a, k                  an agent; a particular action token
C_X                   causal philosophy; ◃_X = its
````

<!-- end excerpt: X-Q3-G -->

## 6 Limitations

- One prompt wording per variant; the probe does not show how the results change with another wording.
- Three samples per cell of question, variant and model.
- The questions carry placeholders (X, A, B, Y, the interval [a, b]); responses to them are about the placeholders, not about a concrete case.
- The judges are themselves LLMs (`nemotron-3-ultra` and `muse-spark-open`), and the codes are their output.
- A single service supplied all models and all judges.
- Prices and the model list are as of the run date, 2026-12-09.
- The panel was selected at the 8,000-token cap, so `glm-5.4`, `hy4` and `glm-5.3`, which spent that cap in the `thinking` field, are absent (amendment A2).
- No model was "not measured" under A2: no model had more than 9 of 27 calls cut off (README 13.6). Three calls were cut off, all of `glm-5.3-flash`.
- Only 4 of the 17 codes passed the audit (README 14.7).
- The audit is 30 responses hand-coded once by one LLM-assisted coder (README 14.7).
- The judges disagree on most codes: inter-judge kappa was at least 0.60 for only 5 of the 17 codes (R3d, R3e, R3g, R5, R5d; README 14.5).
- Judge 1's `R4_quote` is a verbatim substring of the answer in only 152 of its 322 ok replies, so the quote field is not evidence that the quoted sentence exists (README 14.2).
- The six encodings are the best-specified responses, all from variants S and G, and were written by hand by an LLM-assisted agent (README 15).

## 7 Questions the results raise for the interface design

These are questions only; the report decides nothing.

- How would an interface take several readings of one question, given that two or three readings appear in 106 of 108 G responses (Table R5-excl) and that no response was put in the wording class (Table R5d-excl)?
- How would an interface represent a part that a response names but gives no behaviour for, given that 38 of the 43 parts of the six encoded systems have none (README 15; Table E-runs)?
- What would an interface do with statements of what makes a test fair and with statements that quantify over all inputs, which the internal format could not express in the six readings (Table E-lists; README 15)?
- Which notations would an interface have to accept, given that the judges' codes put almost all responses in logic or mathematics but R2 failed the audit (Table R2-views-excl), and that 22 of 321 responses contain fenced blocks, none with a language tag (Table M-model-excl)?
- How would an interface mark an item as open rather than as a parameter, given that the probe did not measure that difference (Table NR-excl, README 14.7)?
- What would an interface do with a request to find or attribute something, which is not one of the five query kinds (README 15; Table E-lists)?
- Is the structure of changes and tests supplied only when the prompt asks for it, as the contrast between variant F and variants S and G suggests (Tables R3d-excl, R3e-excl)?

## 8 Appendix: codes that did not pass the audit (not reliable)

The codes in these tables did not pass the hand audit (README 14.7): R2, R3b, R3c, R3h, R3i, R4, R6 and R8. The tables give overall counts per judge only.

<!-- table: NR-incl -->

**Table NR-incl.** NOT RELIABLE codes (R2, R3b, R3c, R3h, R3i, R4, R6, R8; they did not pass the hand audit, README 14.7): overall counts per judge side by side, cut-off responses included; denominator 323 coded responses per cell; no breakdown.

| code | value | judge 1 | judge 2 |
|---|---|---|---|
| R2 | code | 0/323 (0%) | 0/323 (0%) |
| R2 | data | 0/323 (0%) | 0/323 (0%) |
| R2 | logic_math | 315/323 (98%) | 308/323 (95%) |
| R2 | keyword | 0/323 (0%) | 5/323 (2%) |
| R2 | diagram | 0/323 (0%) | 0/323 (0%) |
| R2 | prose_bullets | 7/323 (2%) | 3/323 (1%) |
| R2 | table | 0/323 (0%) | 4/323 (1%) |
| R2 | unclear | 0/323 (0%) | 0/323 (0%) |
| R2 | judge failure | 1/323 (0%) | 3/323 (1%) |
| R3b | yes | 214/323 (66%) | 267/323 (83%) |
| R3b | no | 108/323 (33%) | 53/323 (16%) |
| R3b | unclear | 0/323 (0%) | 0/323 (0%) |
| R3b | judge failure | 1/323 (0%) | 3/323 (1%) |
| R3c | yes | 302/323 (93%) | 302/323 (93%) |
| R3c | no | 20/323 (6%) | 18/323 (6%) |
| R3c | unclear | 0/323 (0%) | 0/323 (0%) |
| R3c | judge failure | 1/323 (0%) | 3/323 (1%) |
| R3h | yes | 256/323 (79%) | 212/323 (66%) |
| R3h | no | 64/323 (20%) | 108/323 (33%) |
| R3h | unclear | 2/323 (1%) | 0/323 (0%) |
| R3h | judge failure | 1/323 (0%) | 3/323 (1%) |
| R3i | yes | 273/323 (85%) | 221/323 (68%) |
| R3i | no | 49/323 (15%) | 99/323 (31%) |
| R3i | unclear | 0/323 (0%) | 0/323 (0%) |
| R3i | judge failure | 1/323 (0%) | 3/323 (1%) |
| R4 | parameters | 274/323 (85%) | 194/323 (60%) |
| R4 | open | 33/323 (10%) | 115/323 (36%) |
| R4 | example | 2/323 (1%) | 9/323 (3%) |
| R4 | fact | 0/323 (0%) | 0/323 (0%) |
| R4 | mixed | 13/323 (4%) | 2/323 (1%) |
| R4 | unclear | 0/323 (0%) | 0/323 (0%) |
| R4 | judge failure | 1/323 (0%) | 3/323 (1%) |
| R6 | yes | 10/323 (3%) | 57/323 (18%) |
| R6 | no | 312/323 (97%) | 263/323 (81%) |
| R6 | unclear | 0/323 (0%) | 0/323 (0%) |
| R6 | judge failure | 1/323 (0%) | 3/323 (1%) |
| R8 | none | 295/323 (91%) | 302/323 (93%) |
| R8 | some | 27/323 (8%) | 18/323 (6%) |
| R8 | unclear | 0/323 (0%) | 0/323 (0%) |
| R8 | judge failure | 1/323 (0%) | 3/323 (1%) |

<!-- end table: NR-incl -->

<!-- table: NR-excl -->

**Table NR-excl.** NOT RELIABLE codes (R2, R3b, R3c, R3h, R3i, R4, R6, R8; they did not pass the hand audit, README 14.7): overall counts per judge side by side, cut-off responses excluded; denominator 321 coded responses per cell; no breakdown.

| code | value | judge 1 | judge 2 |
|---|---|---|---|
| R2 | code | 0/321 (0%) | 0/321 (0%) |
| R2 | data | 0/321 (0%) | 0/321 (0%) |
| R2 | logic_math | 313/321 (98%) | 306/321 (95%) |
| R2 | keyword | 0/321 (0%) | 5/321 (2%) |
| R2 | diagram | 0/321 (0%) | 0/321 (0%) |
| R2 | prose_bullets | 7/321 (2%) | 3/321 (1%) |
| R2 | table | 0/321 (0%) | 4/321 (1%) |
| R2 | unclear | 0/321 (0%) | 0/321 (0%) |
| R2 | judge failure | 1/321 (0%) | 3/321 (1%) |
| R3b | yes | 212/321 (66%) | 265/321 (83%) |
| R3b | no | 108/321 (34%) | 53/321 (17%) |
| R3b | unclear | 0/321 (0%) | 0/321 (0%) |
| R3b | judge failure | 1/321 (0%) | 3/321 (1%) |
| R3c | yes | 300/321 (93%) | 300/321 (93%) |
| R3c | no | 20/321 (6%) | 18/321 (6%) |
| R3c | unclear | 0/321 (0%) | 0/321 (0%) |
| R3c | judge failure | 1/321 (0%) | 3/321 (1%) |
| R3h | yes | 254/321 (79%) | 210/321 (65%) |
| R3h | no | 64/321 (20%) | 108/321 (34%) |
| R3h | unclear | 2/321 (1%) | 0/321 (0%) |
| R3h | judge failure | 1/321 (0%) | 3/321 (1%) |
| R3i | yes | 271/321 (84%) | 219/321 (68%) |
| R3i | no | 49/321 (15%) | 99/321 (31%) |
| R3i | unclear | 0/321 (0%) | 0/321 (0%) |
| R3i | judge failure | 1/321 (0%) | 3/321 (1%) |
| R4 | parameters | 273/321 (85%) | 192/321 (60%) |
| R4 | open | 33/321 (10%) | 115/321 (36%) |
| R4 | example | 2/321 (1%) | 9/321 (3%) |
| R4 | fact | 0/321 (0%) | 0/321 (0%) |
| R4 | mixed | 12/321 (4%) | 2/321 (1%) |
| R4 | unclear | 0/321 (0%) | 0/321 (0%) |
| R4 | judge failure | 1/321 (0%) | 3/321 (1%) |
| R6 | yes | 10/321 (3%) | 57/321 (18%) |
| R6 | no | 310/321 (97%) | 261/321 (81%) |
| R6 | unclear | 0/321 (0%) | 0/321 (0%) |
| R6 | judge failure | 1/321 (0%) | 3/321 (1%) |
| R8 | none | 293/321 (91%) | 300/321 (93%) |
| R8 | some | 27/321 (8%) | 18/321 (6%) |
| R8 | unclear | 0/321 (0%) | 0/321 (0%) |
| R8 | judge failure | 1/321 (0%) | 3/321 (1%) |

<!-- end table: NR-excl -->

<!-- table: R2-views-incl -->

**Table R2-views-incl.** R2 (main notation family), three views side by side, cut-off responses included: judge 1 over 323 coded responses, judge 2 over 323, and the hand codes over the 30 audited responses (joined through `audit_sample_key.jsonl`). R2 did not pass the hand audit (README 14.7); this table is description only.

| value | judge 1 (all coded, n=323) | judge 2 (all coded, n=323) | hand codes (audited, n=30) |
|---|---|---|---|
| code (Python-like code) | 0/323 (0%) | 0/323 (0%) | 0/30 (0%) |
| data (data literal (JSON, YAML, dict)) | 0/323 (0%) | 0/323 (0%) | 0/30 (0%) |
| logic_math (logic or mathematics) | 315/323 (98%) | 308/323 (95%) | 24/30 (80%) |
| keyword (keyword-per-line custom notation) | 0/323 (0%) | 5/323 (2%) | 0/30 (0%) |
| diagram (diagram language) | 0/323 (0%) | 0/323 (0%) | 0/30 (0%) |
| prose_bullets (headed prose or bullets) | 7/323 (2%) | 3/323 (1%) | 6/30 (20%) |
| table (table) | 0/323 (0%) | 4/323 (1%) | 0/30 (0%) |
| unclear | 0/323 (0%) | 0/323 (0%) | 0/30 (0%) |
| judge failure | 1/323 (0%) | 3/323 (1%) | - |

<!-- end table: R2-views-incl -->

<!-- table: R2-views-excl -->

**Table R2-views-excl.** R2 (main notation family), three views side by side, cut-off responses excluded: judge 1 over 321 coded responses, judge 2 over 321, and the hand codes over the 30 audited responses (joined through `audit_sample_key.jsonl`). R2 did not pass the hand audit (README 14.7); this table is description only.

| value | judge 1 (all coded, n=321) | judge 2 (all coded, n=321) | hand codes (audited, n=30) |
|---|---|---|---|
| code (Python-like code) | 0/321 (0%) | 0/321 (0%) | 0/30 (0%) |
| data (data literal (JSON, YAML, dict)) | 0/321 (0%) | 0/321 (0%) | 0/30 (0%) |
| logic_math (logic or mathematics) | 313/321 (98%) | 306/321 (95%) | 24/30 (80%) |
| keyword (keyword-per-line custom notation) | 0/321 (0%) | 5/321 (2%) | 0/30 (0%) |
| diagram (diagram language) | 0/321 (0%) | 0/321 (0%) | 0/30 (0%) |
| prose_bullets (headed prose or bullets) | 7/321 (2%) | 3/321 (1%) | 6/30 (20%) |
| table (table) | 0/321 (0%) | 4/321 (1%) | 0/30 (0%) |
| unclear | 0/321 (0%) | 0/321 (0%) | 0/30 (0%) |
| judge failure | 1/321 (0%) | 3/321 (1%) | - |

<!-- end table: R2-views-excl -->
