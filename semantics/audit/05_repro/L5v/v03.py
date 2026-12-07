from fable_harness.ir import *
from fable_harness.ir.primitives import classify_ledger_transition, ScopeAndNormalLedger
def E(eid, cid, pairs, fails, excl=()):
    return ScopeLedgerEntry(entry_id=eid, timestamp_event="t"+eid,
        indices=DeclaredIndices(grain_l="g", boundary_beta="b", continuity_omega="w", contract_id=cid, standard_or_metric=None),
        contract_pairs=pairs, scope_exclusions=list(excl), normal_conditions_desc="", failure_events_preceding=fails)
prior=E("p","C1",[("1","b0"),("a","b0"),("c","b0")],[])
cases={
 "i swap failing pair, same cid, post-failure": E("n","C1",[("1","b0"),("c","b0"),("d","b0")],["fail_on_a"]),
 "ii same pairs + post-failure exclusion of a": E("n","C1",[("1","b0"),("a","b0"),("c","b0")],["fail_on_a"],[ScopeExclusion(edit_id="a",reason_kind="physical_scope",rationale="added after failure")]),
 "iii strict narrowing, no failure, same cid": E("n","C1",[("1","b0"),("c","b0")],[]),
 "iv strict narrowing, post-failure, same cid": E("n","C1",[("1","b0"),("c","b0")],["fail_on_a"]),
 "v strict narrowing, post-failure, new cid": E("n","C2",[("1","b0"),("c","b0")],["fail_on_a"]),
}
for k,n in cases.items():
    L=ScopeAndNormalLedger([prior])
    cl=classify_ledger_transition(prior,n); ev=L.evaluate_append(n)
    try:
        r=L.append(n); ap="returned "+r
    except Exception as e:
        ap=f"raised {type(e).__name__} code={getattr(e,'error_code',None)}"
    print(k, "| classify:",cl,"| evaluate_append:",ev,"| append:",ap)
