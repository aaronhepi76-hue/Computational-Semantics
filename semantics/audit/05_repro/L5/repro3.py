from fable_harness.ir import *
def entry(eid, cid, pairs, fails, excl=()):
    return ScopeLedgerEntry(entry_id=eid, timestamp_event=eid,
        indices=DeclaredIndices(grain_l="g", boundary_beta="b", continuity_omega="o", contract_id=cid, standard_or_metric=None),
        contract_pairs=pairs, scope_exclusions=list(excl), normal_conditions_desc="", failure_events_preceding=fails)
prior = entry("e0", "C1", [("1","b0"),("a","b0"),("c","b0")], [])
L = ScopeAndNormalLedger([prior])
# (i) post-failure swap: drop failing pair ("a","b0"), add ("d","b0"), SAME contract_id
swap = entry("e1", "C1", [("1","b0"),("c","b0"),("d","b0")], ["fail_on_a"])
print("swap after failure, same contract_id:", classify_ledger_transition(prior, swap), L.evaluate_append(swap))
# (ii) post-failure retroactive scope exclusion: same pairs minus nothing, add exclusion for failing edit 'a'? (contract same)
excl = entry("e2", "C1", [("1","b0"),("c","b0")] + [("a","b0")], ["fail_on_a"],
             [ScopeExclusion(edit_id="a", reason_kind="formal_scope", rationale="added after failure")])
print("retroactive exclusion after failure, same contract_id:", L.evaluate_append(excl))
# (iii) no-failure strict narrowing with same contract_id: dry-run says NEW_INDEX_CLAIM, append raises
narrow = entry("e3", "C1", [("1","b0"),("c","b0")], [])
print("no-failure narrowing same contract_id: classify ->", classify_ledger_transition(prior, narrow), "| evaluate_append ->", L.evaluate_append(narrow))
try:
    L.append(narrow); print("append accepted")
except PostFailureNarrowingError as e:
    print("append raises PostFailureNarrowingError, error_code =", e.error_code, "| failure_events_preceding =", narrow.failure_events_preceding)
