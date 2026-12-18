"""Leads 28 and 40 (vary's content digests), 34 and 35 (a refusal inside a recorded call), 41 (an absent key and a
null key) and 57 (a status M5's relation does not know). Calls into src/fable_constructor as filed; no checker is
called and nothing in the repository is written. Run from the repository root:
    PYTHONPATH=src python3 semantics/audit/17_leads_on_the_built_milestones/scripts/replay_probes.py
"""
import os
import tempfile

from fable_constructor import cells, replay
from fable_constructor.record import Record, content_digest, input_payload

# leads 28 and 40: the digests the vary event names for the changed input
rec = Record(os.path.join(tempfile.mkdtemp(), "log.jsonl"))
W = {"name": "probe", "as": "model"}
old = rec.append("input", W, input_payload("job_family", {"worlds": []}), boundary="inside_beta")
new = rec.append("input", W, input_payload("job_family", {"worlds": [], "x": 1}), boundary="inside_beta")
ev = replay.vary_event(rec, old, new, [], [], key=lambda c: ())
named = ev["payload"]["changed"]["old"]["content_digest"]
print("28/40: vary names the old input's content digest as", named[:30] + "...")
print("       the input's own content digest (role and value) is", old["payload"]["content_digest"][:30] + "...")
print("       equal:", named == old["payload"]["content_digest"],
      "| equal to the digest of the whole payload:", named == content_digest("input", old["payload"]))

# leads 34 and 35: a refusal raised while running a recorded call
call = cells.call_record(None, False)
call["ledger_passed"] = True
r = cells._timed(lambda: cells._call_kwargs(call))
print("35: a recorded call with a ledger, run as file_check and replay run it ->", {k: r[k] for k in ("status", "error")})
first, rerun = cells.with_rerun(lambda: (_ for _ in ()).throw(cells.RecordError("indices_differ", "probe")))
print("34: a call raising indices_differ inside with_rerun ->", {k: first[k] for k in ("status", "error")})

# lead 41: diff_fields with a key absent on one side and null on the other
print("41: diff_fields({'verdict': 'holds'}, {'verdict': 'holds', 'new_key': None}) ->",
      replay.diff_fields({"verdict": "holds"}, {"verdict": "holds", "new_key": None}))
print("    diff_fields({'verdict': 'holds'}, {'verdict': 'holds', 'new_key': 0}) (control) ->",
      replay.diff_fields({"verdict": "holds"}, {"verdict": "holds", "new_key": 0}))

# lead 57: M5's checker table handed a cell whose result has no status
from fable_constructor import retention  # noqa: E402

for label, res in (("no status", {}), ("status null", {"status": None}), ("status 'conditional_certified' (control)",
                                                                           {"status": "conditional_certified"})):
    try:
        retention.checker_table([{"variant": "V", "job": "J", "result": res, "rerun": None, "checker": {"c": 1}}], ["V"], ["J"])
        print(f"57: a cell with {label}: ACCEPTED into the table")
    except retention.RecordError as e:
        print(f"57: a cell with {label}: REFUSED ({e.code})")
