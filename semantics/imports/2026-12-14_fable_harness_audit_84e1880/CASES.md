---
title: Fable Harness case catalog
created: 2026-12-14
method: LLM-assisted local testing
---

# Case catalog

Each ID is a scenario. Shared causes are discussed in [the report](README.md). Paths beginning with `kernel/` or `ir/` are relative to `source/src/fable_harness/`. The attachment checker is `hard-to-vary/scripts/htv_fable_check.py`.

[Marr:A] [Evidence:computational]

## F38 · The main answer itself differs under both edits

**Finding** · symbols · kernel/z3_compiler.py 220–315 and 388–433

Only a port name changes from C20. Both target answers are possible each time. The candidate admits only false at baseline and only true after the toggle. The account and its query-fidelity check both certify.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "R": "held", "Relay": "held", "ident": "identified"}`.

[Input](cases/F38.json) · [Output](results/cli/F38.json) · [API evidence](results/api.json)

## F01 · Tautology hides a preset

**Finding** · clamp · kernel/f2_a_nc_nv.py 4200–4481 and attachment 471–507

The same preset as C09 gains a reference to x that is true for both values. Its output is independent of x. The certificate and both held marks survive without a warning.

Recorded fields include `{"status": "certified", "clamp": false, "Answer": "held", "Coin": "held"}`.

[Input](cases/F01.json) · [Output](results/cli/F01.json)

## F39 · JSON number loses the deciding digit

**Finding** · precision · attachment 824–831 and ir/formula_parser.py 339–412

Removing quotes from the exact decimal in C21 rounds it to 1.0 before conversion to a rational. The distinct changes collapse to one value.

Recorded fields include `{"status": "certified", "clamp": false, "K": "held", "R": "held"}`.

[Input](cases/F39.json) · [Output](results/cli/F39.json) · [API evidence](results/api.json)

## A01 · A certificate can refer to a different model

**Finding** · api · kernel/f2_a_nc_nv.py, check_account

The same candidate embeds an inverted bulb. Passing the target as the separate model argument reverses the verdict. The kernel never checks that both model inputs agree.

[Test](audit/api.py) · [Evidence](results/api.json)

## F08 · Two routes of arity one

**Finding** · routes · attachment 715–808

There are three paths. The direct path gets no partners and an arity of one. Both complete two-hop paths are labeled idle.

Recorded fields include `{"status": "certified", "clamp": false, "B2": "idle", "Bulb": "idle", "Direct": "two_routes", "K_sw": "held", "R2": "idle", "Relay": "idle", "arity": 1}`.

[Input](cases/F08.json) · [Output](results/cli/F08.json) · [All subsets](results/F08-subsets.csv)

## F14 · Replace a failed pair with an unrelated one

**Finding** · history · ir/primitives.py 354–450 and kernel/f2_a_nc_nv.py 5000–5055

The old pair is removed after failure and toggle is added. The ID is reused. A strict-subset test misses the removal.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held_if", "K_sw": "held_if", "Relay": "held_if"}`.

[Input](cases/F14.json) · [Output](results/cli/F14.json) · [API evidence](results/api.json)

## F13 · Missing baseline at the second boundary

**Finding** · scope · kernel/algebra_checks.py 386–414 and kernel/f2_a_nc_nv.py 5132–5160

The strengthened closure helper rejects this same contract. The account check certifies it.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held"}`.

[Input](cases/F13.json) · [Output](results/cli/F13.json) · [API evidence](results/api.json)

## A03 · A satisfiable law is reported as an unsatisfiable core

**Finding** · api · kernel/algebra_checks.py, extract_minimal_unsat_core

The single permitted row sets the port to false. A solver tracking variable with the same name forces it true. A name change alone turns an empty core into [A].

[Test](audit/api.py) · [Evidence](results/api.json)

## F11 · Empty dual contract earns a certificate

**Finding** · dual · kernel/f2_a_nc_nv.py 5864–5958 and ir/builders.py 1703–1798

C13 still contains opposite bulb laws. An empty comparison provides no evidence for a match.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held", "dual": "certified"}`.

[Input](cases/F11.json) · [Output](results/cli/F11.json)

## F07 · Irrational witnesses exported as exact rationals

**Finding** · evidence · kernel/z3_compiler.py 1557–1565

Ambiguity is correct. Neither reported rational satisfies x squared equals 2. The API evidence file gives the exact residuals.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held", "Root": "idle", "ident": "ambiguous"}`.

[Input](cases/F07.json) · [Output](results/cli/F07.json) · [API evidence](results/api.json)

## A02 · One query ID is both passing and failing

**Finding** · api · kernel/f2_a_nc_nv.py, compute_qrange

The first query asks about mid and passes. A failing lamp query overwrites the dictionary entry but leaves the same ID on the passing list.

[Test](audit/api.py) · [Evidence](results/api.json)

## A04 · Reading the append-only ledger exposes mutable history

**Finding** · api · ir/primitives.py, ScopeAndNormalLedger.entries

Removing one pair through the entries property changes the stored past without an append. The same post-failure claim changes from refuted to certified.

[Test](audit/api.py) · [Evidence](results/api.json)

## A06 · Extra observation and rule-state coordinates vanish

**Finding** · api · ir/formula_parser.py, _normalize_query

One port is given two Boolean values. The compact loader silently discards the second value in both query families. Compare the production partition case F28.

[Test](audit/api.py) · [Evidence](results/api.json)

## A07 · Equivalent feature strings take inconsistent parsing paths

**Finding** · api · kernel/f2_a_nc_nv.py, check_identifiability

A bare feature surrounded by spaces and an unparenthesized Boolean constant are both treated as unknown ports. Parentheses are enough to make the same expressions work.

[Test](audit/api.py) · [Evidence](results/api.json)

## F02 · Unused input changes the verdict

**Finding** · clamp · kernel/f2_a_nc_nv.py 4200–4481 and attachment 471–507

Only the declared footprint of Answer changes from C09. Neither law reads x. All four possible assignments give exactly the same results as before.

Recorded fields include `{"status": "certified", "clamp": false, "Answer": "held", "Coin": "held"}`.

[Input](cases/F02.json) · [Output](results/cli/F02.json)

## F03 · An always-true bridge gets credit

**Finding** · clamp · kernel/f2_a_nc_nv.py 4200–4481 and attachment 471–507

The added bridge excludes zero rows. All three components earn held marks, including the preset, even though the warning recognizes it.

Recorded fields include `{"status": "certified", "clamp": true, "Answer": "held", "Bridge": "held", "Coin": "held"}`.

[Input](cases/F03.json) · [Output](results/cli/F03.json)

## F04 · Renaming ports loses the warning

**Finding** · warnings · attachment 475–507 and ir/builders.py 1244–1264

The one-to-one renaming of C10 maps x to a and y to b. The same preset is present and the warning disappears.

Recorded fields include `{"status": "certified", "clamp": false, "Answer": "idle", "Bridge": "held", "Coin": "held"}`.

[Input](cases/F04.json) · [Output](results/cli/F04.json)

## F05 · A tautology triggers a clamp warning

**Finding** · warnings · attachment 475–507 and ir/builders.py 1244–1264

The law permits both possible lamp values, so it cannot force an output.

Recorded fields include `{"status": "certified", "clamp": true, "Bulb": "held", "Idle": "idle", "K_sw": "held", "Relay": "held"}`.

[Input](cases/F05.json) · [Output](results/cli/F05.json)

## F06 · Two distinct port IDs share one solver variable

**Finding** · symbols · kernel/z3_compiler.py 220–315 and 388–433

A legal JSON escape changes the second name in C11. The model still loses two rows, yet every account check passes and the independent bit is reported identified.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "R": "idle", "Relay": "held", "ident": "identified"}`.

[Input](cases/F06.json) · [Output](results/cli/F06.json) · [API evidence](results/api.json)

## F09 · Two direct routes hide a serial route

**Finding** · routes · attachment 715–808

Removing D1 and D2 leaves the original working relay path. Neither original part is idle when that path is the only survivor.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "idle", "D1": "two_routes", "D2": "two_routes", "K_sw": "held", "Relay": "idle", "arity": 2}`.

[Input](cases/F09.json) · [Output](results/cli/F09.json) · [All subsets](results/F09-subsets.csv)

## F10 · Independent groups give a tautology backup credit

**Finding** · routes · attachment 715–808

No single component can rescue two serial stages. The checker groups all seven survivors together and calls the tautology a backup.

Recorded fields include `{"status": "certified", "clamp": false, "B2": "two_routes", "B3": "two_routes", "Bulb": "two_routes", "Idle": "two_routes", "K_sw": "held", "R2": "two_routes", "R3": "two_routes", "Relay": "two_routes", "arity": 7}`.

[Input](cases/F10.json) · [Output](results/cli/F10.json) · [All subsets](results/F10-subsets.csv)

## F12 · Zero components compared in both directions

**Finding** · dual · kernel/f2_a_nc_nv.py 5864–5958 and ir/builders.py 1703–1798

The empty component glossary is accepted as a bijection. Both directions miss the inverted bulb.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held", "dual": "certified"}`.

[Input](cases/F12.json) · [Output](results/cli/F12.json)

## F15 · Declared ledger and actual scope disagree

**Finding** · history · ir/primitives.py 354–450 and kernel/f2_a_nc_nv.py 5000–5055

The ledger claims the failed pair still belongs to the contract while the question excludes it.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held_if", "K_sw": "held_if", "Relay": "held_if"}`.

[Input](cases/F15.json) · [Output](results/cli/F15.json) · [API evidence](results/api.json)

## F16 · Ledger uses a fresh ID while the verdict keeps the old ID

**Finding** · history · ir/primitives.py 354–450 and kernel/f2_a_nc_nv.py 5000–5055

Only the ledger gets the replacement ID. The actual indices still identify the old contract.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held_if", "K_sw": "held_if", "Relay": "held_if"}`.

[Input](cases/F16.json) · [Output](results/cli/F16.json) · [API evidence](results/api.json)

## F17 · Verdict and ledger append disagree

**Finding** · history · ir/primitives.py 354–450 and kernel/f2_a_nc_nv.py 5000–5055

The official append operation rejects narrowing under the same ID even without failure events. The account accepts the entry.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held_if", "K_sw": "held_if", "Relay": "held_if"}`.

[Input](cases/F17.json) · [Output](results/cli/F17.json) · [API evidence](results/api.json)

## F18 · Duplicate ledger entry ID

**Finding** · history · ir/primitives.py 354–450 and kernel/f2_a_nc_nv.py 5000–5055

The account accepts e1 twice. Appending this proposed entry to the same ledger raises a duplicate-ID error.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held_if", "K_sw": "held_if", "Relay": "held_if"}`.

[Input](cases/F18.json) · [Output](results/cli/F18.json) · [API evidence](results/api.json)

## F19 · The string false enables exclusions

**Finding** · scope · ir/formula_parser.py 2148

A nonempty string is interpreted as true. A single type change to C17 generates an unrequested scope exclusion.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held"}`.

[Input](cases/F19.json) · [Output](results/cli/F19.json) · [API evidence](results/api.json)

## F20 · Phantom scope condition

**Finding** · scope · kernel/f2_a_nc_nv.py 4814–5131 and attachment 568–586

No edit named missing exists.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held_if", "K_sw": "held_if", "Relay": "held_if"}`.

[Input](cases/F20.json) · [Output](results/cli/F20.json)

## F21 · Included edit also counts as excluded

**Finding** · scope · kernel/f2_a_nc_nv.py 4814–5131 and attachment 568–586

The intervention is in both the contract and the exclusions. The mark becomes conditional even though the intervention was tested.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held_if", "K_sw": "held_if", "Relay": "held_if"}`.

[Input](cases/F21.json) · [Output](results/cli/F21.json)

## F22 · Misspelled candidate silently becomes a self-check

**Finding** · builder · ir/formula_parser.py 2160–2165

The inverted model in C05 is supplied under a misspelled top-level key. The result certifies the target against itself.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held"}`.

[Input](cases/F22.json) · [Output](results/cli/F22.json) · [API evidence](results/api.json)

## F23 · Full transport names unrelated organizations

**Finding** · binding · ir/transport.py 73–168 and kernel/f2_a_nc_nv.py 5132–5160

Neither transport endpoint identifies the supplied organization. The full IR still certifies.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held"}`.

[Input](cases/F23.json) · [Output](results/cli/F23.json)

## F24 · Division by zero disappears under exponent zero

**Finding** · parser · ir/formula_parser.py 1414–1443

Lowering the outer power returns one without validating its base. The formula parser rejects the unwrapped division.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held"}`.

[Input](cases/F24.json) · [Output](results/cli/F24.json) · [API evidence](results/api.json)

## F25 · Undeclared free name disappears under exponent zero

**Finding** · parser · ir/formula_parser.py 1414–1443

The same early return hides an invalid port name before footprint checks.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held"}`.

[Input](cases/F25.json) · [Output](results/cli/F25.json) · [API evidence](results/api.json)

## F26 · Empty boundary list is replaced

**Finding** · builder · ir/formula_parser.py 1692

An explicit empty list becomes b0 despite a nonempty-boundary check in the loader.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held"}`.

[Input](cases/F26.json) · [Output](results/cli/F26.json) · [API evidence](results/api.json)

## F27 · Duplicate components silently overwrite

**Finding** · builder · ir/formula_parser.py 1925–1940

A second Relay declaration replaces a conflicting one before the unique-key validator sees the input.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held"}`.

[Input](cases/F27.json) · [Output](results/cli/F27.json) · [API evidence](results/api.json)

## F28 · Extra partition coordinates vanish

**Finding** · builder · ir/formula_parser.py 1995–2012

Two values per row for one port are truncated before the kernel validates their lengths.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held"}`.

[Input](cases/F28.json) · [Output](results/cli/F28.json) · [API evidence](results/api.json)

## F29 · Conflicting partition labels are accepted

**Finding** · builder · kernel/finite_eval.py 1137–1154 and kernel/f2_a_nc_nv.py 1279–1308

The same output value has two labels. Reversing the rows changes the answer. See the API evidence.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held"}`.

[Input](cases/F29.json) · [Output](results/cli/F29.json) · [API evidence](results/api.json)

## F30 · A three-element contract pair is truncated

**Finding** · builder · ir/formula_parser.py 2133–2139

The compact parser drops unbound before IR validation.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held"}`.

[Input](cases/F30.json) · [Output](results/cli/F30.json) · [API evidence](results/api.json)

## F31 · Invalid question reported as a refutation

**Finding** · diagnostics · attachment 302–355, 538–566 and 810–831

A nonexistent port causes a footprint error. The wrapper labels every component refuted, despite having tested no well-formed query.

Recorded fields include `{"status": "refuted", "clamp": false, "Bulb": "refuted", "K_sw": "refuted", "Relay": "refuted", "ce": "FootprintViolationError"}`.

[Input](cases/F31.json) · [Output](results/cli/F31.json)

## F32 · Unstated relay plus diagnostic loses the report

**Finding** · diagnostics · attachment 302–355, 538–566 and 810–831

C08 gives a valid unresolved report. An optional feature check raises an uncaught exception before JSON output.

Recorded fields include `{"error": "CFSIRError"}`.

[Input](cases/F32.json) · [Output](results/cli/F32.log)

## F33 · Serialized Boolean observations fail to load

**Finding** · diagnostics · kernel/f2_a_nc_nv.py 5610–5626

The equivalent compact Boolean works in C01. A full GroundBool mapping reaches a coercer that accepts neither mapping nor full JSON.

Recorded fields include `{"error": "CFSIRError"}`.

[Input](cases/F33.json) · [Output](results/cli/F33.log)

## F34 · Real observation read as an enum

**Finding** · diagnostics · kernel/f2_a_nc_nv.py 5610–5626

The primary account uses an exact half. The optional observation parser treats its rational string as an enum and aborts the CLI.

Recorded fields include `{"error": "FragmentViolationError"}`.

[Input](cases/F34.json) · [Output](results/cli/F34.log)

## F35 · One invalid diagnostic discards earlier results

**Finding** · diagnostics · attachment 302–355, 538–566 and 810–831

A valid primary verdict and first diagnostic are lost when the second feature is invalid.

Recorded fields include `{"error": "CFSIRError"}`.

[Input](cases/F35.json) · [Output](results/cli/F35.log)

## F36 · Bad optional input suppresses the empty-set stop

**Finding** · diagnostics · attachment 302–355, 538–566 and 810–831

An empty active set normally produces the stop in C03. An incomplete dual block causes a raw lookup error before the stop is emitted.

Recorded fields include `{"error": "KeyError"}`.

[Input](cases/F36.json) · [Output](results/cli/F36.log)

## F37 · Duplicate JSON candidate keys lose the first model

**Finding** · parser · attachment 824–831

The raw file deliberately contains two candidate members. The last null replaces the inverted candidate and triggers a self-check.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held"}`.

[Input](cases/F37.json) · [Output](results/cli/F37.json)

## A05 · Compiled results go stale after in-place edits

**Limit** · api · kernel/z3_compiler.py, CompiledOrg.__init__

The compiled object still points to the changed organization but retains old component laws. Recompile after mutation. This test deliberately modifies a live object.

[Test](audit/api.py) · [Evidence](results/api.json)

## A08 · Non-vacuity by itself can accept a no-change test

**Limit** · api · kernel/f2_a_nc_nv.py, eval_nonvacuous

Standalone non-vacuity accepts a named no-op. With a candidate it accepts a port set back to the baseline. The full account rejects both, so this is a limit of the individual check.

[Test](audit/api.py) · [Evidence](results/api.json)

## A09 · Empty scopes at lower-level APIs

**Limit** · api · kernel/f1_portfolio.py and kernel/f2_a_nc_nv.py

Some universally quantified subchecks return certified on an empty scope. They are insufficient by themselves to attest to an account. F11 and F12 expose this in the optional dual check.

[Test](audit/api.py) · [Evidence](results/api.json)

## A10 · A port named true is interpreted as a literal

**Limit** · api · ir/formula_parser.py, parse_primary

The IR permits this port name while the compact formula treats it as a keyword. The resulting formula constrains no variable.

[Test](audit/api.py) · [Evidence](results/api.json)

## L01 · Strict mode accepts the preset

**Limit** · clamp · kernel/f2_a_nc_nv.py 4200–4481 and attachment 471–507

This weaker mode uses block removal and documents its warning. Compare C09. This is a known difference in the modes.

Recorded fields include `{"status": "certified", "clamp": true, "Answer": "held", "Coin": "idle"}`.

[Input](cases/L01.json) · [Output](results/cli/L01.json)

## L02 · Partial glossary compares only shared parts

**Limit** · dual · kernel/f2_a_nc_nv.py 5864–5958 and ir/builders.py 1703–1798

There is no indication in the wrapper status that the differing bulb was omitted. This is a scoped F1 check.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held", "dual": "certified"}`.

[Input](cases/L02.json) · [Output](results/cli/L02.json)

## L03 · Only the first boundary is checked by default

**Limit** · dual · kernel/f2_a_nc_nv.py 5864–5958 and ir/builders.py 1703–1798

The models differ at b1, which is omitted from the default comparison. C14 includes it.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held", "dual": "certified"}`.

[Input](cases/L03.json) · [Output](results/cli/L03.json)

## L04 · The builder expands an explicit active set

**Limit** · builder · ir/formula_parser.py 1635–2302

Relay alone is submitted and all three parts end up active. The builder intentionally promotes components but the wrapper does not flag the change.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held"}`.

[Input](cases/L04.json) · [Output](results/cli/L04.json) · [API evidence](results/api.json)

## L05 · Object handles are not resolved

**Limit** · binding · ir/transport.py 73–168 and kernel/f2_a_nc_nv.py 5132–5160

The local kernel checks the supplied objects. No registry verifies either handle. An integrating driver needs to do this.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held"}`.

[Input](cases/L05.json) · [Output](results/cli/L05.json)

## C01 · Bundled example

**Control** · reference · attachment 363–566

The lamp follows the switch and the observation determines the feature.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held", "ident": "identified"}`.

[Input](cases/C01.json) · [Output](results/cli/C01.json)

## C02 · Full IR round trip

**Control** · reference · attachment 363–566

The full serialized lamp should agree with the compact lamp.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held"}`.

[Input](cases/C02.json) · [Output](results/cli/C02.json)

## C03 · No active commitments

**Control** · reference · attachment 363–566

The attachment should stop before assigning credit.

Recorded fields include `{"status": "not_settled", "clamp": false}`.

[Input](cases/C03.json) · [Output](results/cli/C03.json)

## C04 · Identity alone

**Control** · reference · attachment 363–566

No intervention is available.

Recorded fields include `{"status": "not_settled", "clamp": false, "Bulb": "unknown", "K_sw": "unknown", "Relay": "unknown"}`.

[Input](cases/C04.json) · [Output](results/cli/C04.json)

## C05 · Inverted bulb

**Control** · reference · attachment 363–566

Only the candidate reverses the lamp.

Recorded fields include `{"status": "refuted", "clamp": false, "Bulb": "refuted", "K_sw": "refuted", "Relay": "refuted", "ce": "f1_counterexample"}`.

[Input](cases/C05.json) · [Output](results/cli/C05.json)

## C06 · Two inversions cancel

**Control** · reference · attachment 363–566

The final lamp agrees, but the relay is wrong.

Recorded fields include `{"status": "refuted", "clamp": false, "Bulb": "refuted", "K_sw": "refuted", "Relay": "refuted", "ce": "f1_counterexample"}`.

[Input](cases/C06.json) · [Output](results/cli/C06.json)

## C07 · Explicit answer at the boundary

**Control** · reference · attachment 363–566

The boundary copy should be rejected.

Recorded fields include `{"status": "refuted", "clamp": false, "Bulb": "refuted", "K_sw": "refuted", "Relay": "refuted", "ce": "non_circularity_defect"}`.

[Input](cases/C07.json) · [Output](results/cli/C07.json)

## C08 · Unstated relay

**Control** · diagnostics · attachment 302–355, 538–566 and 810–831

The lack of a relay law should remain unresolved.

Recorded fields include `{"status": "unsettled", "clamp": false, "Bulb": "not_settled", "K_sw": "not_settled", "Relay": "not_settled"}`.

[Input](cases/C08.json) · [Output](results/cli/C08.json)

## C09 · Disconnected preset

**Control** · clamp · kernel/f2_a_nc_nv.py 4200–4481 and attachment 471–507

Two independent switches change together. The second one directly fixes y.

Recorded fields include `{"status": "refuted", "clamp": true, "Answer": "refuted", "Coin": "refuted", "ce": "non_circularity_defect"}`.

[Input](cases/C09.json) · [Output](results/cli/C09.json)

## C10 · Genuine bridge plus preset

**Control** · clamp · kernel/f2_a_nc_nv.py 4200–4481 and attachment 471–507

The bridge x = y derives y without the preset. Expect a warning and no backup credit for the preset.

Recorded fields include `{"status": "certified", "clamp": true, "Answer": "idle", "Bridge": "held", "Coin": "held"}`.

[Input](cases/C10.json) · [Output](results/cli/C10.json)

## C11 · Independent bits versus equal bits

**Control** · symbols · kernel/z3_compiler.py 220–315 and 388–433

The model loses two rows of R and observing x leaves the other bit free.

Recorded fields include `{"status": "refuted", "clamp": false, "Bulb": "refuted", "K_sw": "refuted", "R": "refuted", "Relay": "refuted", "ident": "ambiguous", "ce": "f1_counterexample"}`.

[Input](cases/C11.json) · [Output](results/cli/C11.json)

## C12 · Three parallel bulbs

**Control** · routes · attachment 715–808

Any one bulb is sufficient after the relay.

Recorded fields include `{"status": "certified", "clamp": false, "B2": "two_routes", "B3": "two_routes", "Bulb": "two_routes", "K_sw": "held", "Relay": "held", "arity": 3}`.

[Input](cases/C12.json) · [Output](results/cli/C12.json) · [All subsets](results/C12-subsets.csv)

## C13 · Opposite dual model

**Control** · dual · kernel/f2_a_nc_nv.py 5864–5958 and ir/builders.py 1703–1798

The dual alone is refuted. The primary account remains valid.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held", "dual": "refuted"}`.

[Input](cases/C13.json) · [Output](results/cli/C13.json)

## C14 · Explicit second boundary

**Control** · dual · kernel/f2_a_nc_nv.py 5864–5958 and ir/builders.py 1703–1798

With the complete contract the differing bulb at b1 is detected.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held", "dual": "refuted"}`.

[Input](cases/C14.json) · [Output](results/cli/C14.json)

## C15 · Post-failure subset

**Control** · history · ir/primitives.py 354–450 and kernel/f2_a_nc_nv.py 5000–5055

Dropping old while keeping the same contract ID is detected.

Recorded fields include `{"status": "refuted", "clamp": false, "Bulb": "refuted", "K_sw": "refuted", "Relay": "refuted", "ce": "non_vacuity_defect"}`.

[Input](cases/C15.json) · [Output](results/cli/C15.json) · [API evidence](results/api.json)

## C16 · Fresh contract ID on both sides

**Control** · history · ir/primitives.py 354–450 and kernel/f2_a_nc_nv.py 5000–5055

The ledger and verdict agree on a distinct claim after narrowing.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held_if", "K_sw": "held_if", "Relay": "held_if"}`.

[Input](cases/C16.json) · [Output](results/cli/C16.json) · [API evidence](results/api.json)

## C17 · Silent omission

**Control** · scope · kernel/f2_a_nc_nv.py 4814–5131 and attachment 568–586

Boolean false leaves an admitted edit without an exclusion.

Recorded fields include `{"status": "refuted", "clamp": false, "Bulb": "refuted", "K_sw": "refuted", "Relay": "refuted", "ce": "non_vacuity_defect"}`.

[Input](cases/C17.json) · [Output](results/cli/C17.json)

## C18 · Inconsistent semantics modes

**Control** · reference · attachment 363–566

This branch catches the mismatch between the question and candidate.

Recorded fields include `{"status": "refuted", "clamp": false, "Bulb": "refuted", "K_sw": "refuted", "Relay": "refuted", "ce": "CFSIRError"}`.

[Input](cases/C18.json) · [Output](results/cli/C18.json)

## C19 · Impossible observation

**Control** · reference · attachment 363–566

A lit lamp at baseline has no witness.

Recorded fields include `{"status": "certified", "clamp": false, "Bulb": "held", "K_sw": "held", "Relay": "held", "ident": "obs_infeasible"}`.

[Input](cases/C19.json) · [Output](results/cli/C19.json)

## C20 · Query the independent bit directly

**Control** · symbols · kernel/z3_compiler.py 220–315 and 388–433

The target admits both answers under both edits. The model permits only the value of lamp.

Recorded fields include `{"status": "refuted", "clamp": false, "Bulb": "refuted", "K_sw": "refuted", "R": "refuted", "Relay": "refuted", "ident": "ambiguous", "ce": "f1_counterexample"}`.

[Input](cases/C20.json) · [Output](results/cli/C20.json) · [API evidence](results/api.json)

## C21 · Exact decimal string

**Control** · precision · attachment 824–831 and ir/formula_parser.py 339–412

The target sets x to 1.0000000000000001 and the model sets it to 1.0. The output equals x.

Recorded fields include `{"status": "refuted", "clamp": false, "K": "refuted", "R": "refuted", "ce": "f1_counterexample"}`.

[Input](cases/C21.json) · [Output](results/cli/C21.json) · [API evidence](results/api.json)
