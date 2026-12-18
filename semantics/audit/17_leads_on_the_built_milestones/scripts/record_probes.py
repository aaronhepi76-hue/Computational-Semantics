"""Leads 19, 24, 42, 43, 44, 45, 46, 70 and 91: events handed to the record's append, in a fresh log in a temporary
directory. Each probe prints ACCEPTED or REFUSED with the record's code. The record is
src/fable_constructor/record.py as filed; nothing in the repository is written.
Run from the repository root:
    PYTHONPATH=src python3 semantics/audit/17_leads_on_the_built_milestones/scripts/record_probes.py
"""
import hashlib
import os
import tempfile

from fable_constructor.record import Record, RecordError, content_digest, input_payload, statement_digest

MODEL = {"name": "probe writer", "as": "model"}
SCRIPT = {"name": "probe script", "as": "script"}
RUNNER = {"name": "probe runner", "as": "runner"}
SEARCH = {"name": "probe search", "as": "search"}


def new():
    d = tempfile.mkdtemp()
    return Record(os.path.join(d, "log.jsonl"))


def stmt(rec, kind, content, sid, reads=(), source=None):
    p = {"id": sid, "text": f"{kind} {sid}\nend", "language": "L2", "parser": {"name": "probe", "version": "0"},
         "block_kind": kind, "content": content, "content_digest": statement_digest(kind, content)}
    if source is not None:
        p["source"] = source
    return rec.append("statement", MODEL, p, reads=list(reads), boundary="inside_beta")


def inp(rec, role, value, reads=(), writer=MODEL):
    return rec.append("input", writer, input_payload(role, value), reads=list(reads), boundary="inside_beta")


def try_(label, f):
    try:
        f()
        print(f"{label:78s} ACCEPTED")
    except RecordError as e:
        print(f"{label:78s} REFUSED ({e.code})")


def compile_payload(spec, **extra):
    p = {"spec": spec, "compiler": {"name": "probe"}, "loader_record": {}, "spec_content_digest": content_digest("spec", spec),
         "target_content_digest": content_digest("target", spec.get("target_org"))}
    p.update(extra)
    return p


SPEC = {"target_org": {"org_id": "T"}, "question": {"question_id": "q"}, "candidate": {}}

# lead 19: a family of variants whose two members have one content digest
rec = new()
a1 = stmt(rec, "account", {"claims": [1]}, "A1")
a2 = stmt(rec, "account", {"claims": [1]}, "A2")
try_("19: a family listing two account statements of one content digest",
     lambda: inp(rec, "family", {"members": [{"event": a1["digest"]}, {"event": a2["digest"]}]}, [a1["digest"], a2["digest"]]))

# leads 24 and 42: a compile_down compile that reads its job set and nothing else
rec = new()
js = rec.append("job_set", SCRIPT, {"form": "compile_down", "target_content_digest": "t", "jobs": []})
try_("24/42: a compile of the compile_down form reading no source, statement or input",
     lambda: rec.append("compile", SCRIPT, compile_payload(SPEC), reads=[js["digest"]]))
js1 = rec.append("job_set", SCRIPT, {"form": "at_state", "target_content_digest": "t", "jobs": []})
try_("control: the same compile in an at_state job set",
     lambda: rec.append("compile", SCRIPT, compile_payload(SPEC), reads=[js1["digest"]]))

# lead 43: a one_target compile reading a source as its account
rec = new()
w = stmt(rec, "world", {"run": 1}, "W0")
fam = inp(rec, "job_family", {"base": w["digest"], "worlds": [{"id": "W0", "statement": w["digest"]}]}, [w["digest"]])
js = rec.append("job_set", SCRIPT, {"form": "one_target", "target_content_digest": "t", "jobs": []}, reads=[fam["digest"]])
text = "account X x\nend\n"
src = rec.append("source", MODEL, {"text": text, "sha256": hashlib.sha256(text.encode()).hexdigest(), "language": "L1"},
                 boundary="inside_beta")
try_("43: a one_target compile whose only account read is a source",
     lambda: rec.append("compile", SCRIPT, compile_payload(SPEC), reads=[js["digest"], src["digest"]]))
try_("control: the same compile reading the world statement only",
     lambda: rec.append("compile", SCRIPT, compile_payload(SPEC), reads=[js["digest"], w["digest"]]))

# lead 44: a statement whose payload names a source it does not read
try_("44: a statement naming a source in its payload, with reads empty",
     lambda: stmt(rec, "world", {"run": 2}, "W1", reads=(), source=src["digest"]))

# lead 45: a source with no text and no sha256
try_("45: a source with no text and no sha256",
     lambda: rec.append("source", MODEL, {"language": "L1"}, boundary="inside_beta"))
try_("45: a source with text and a wrong sha256 (control)",
     lambda: rec.append("source", MODEL, {"text": "x", "sha256": "0" * 64, "language": "L1"}, boundary="inside_beta"))

# lead 46: a compile without a question digest, and one whose question digest is wrong (in a compile_down job set,
# which by lead 24 needs no account read, so that only the digests are at issue)
rec = new()
js = rec.append("job_set", SCRIPT, {"form": "compile_down", "target_content_digest": "t", "jobs": []})
try_("46: a compile naming no question_content_digest",
     lambda: rec.append("compile", SCRIPT, compile_payload(SPEC), reads=[js["digest"]]))
try_("46: a compile with a wrong question_content_digest (control)",
     lambda: rec.append("compile", SCRIPT, compile_payload(SPEC, question_content_digest="question_sha256:0"),
                        reads=[js["digest"]]))
try_("46: a compile with transport_content_digest null and no loaded transport",
     lambda: rec.append("compile", SCRIPT, compile_payload(SPEC, transport_content_digest=None), reads=[js["digest"]]))

# lead 91: a draw of the world side that reads an account statement
rec = new()
acc = stmt(rec, "account", {"claims": [1]}, "G")
run = inp(rec, "runner", {"file": "r.py"})
des = inp(rec, "draw_design", {"broods": {"per_cross": 1}})
seeds = inp(rec, "seeds", {"world": [1], "generator": []})
try_("91: a world-side draw whose one statement read is an account statement",
     lambda: rec.append("draw", RUNNER, {"side": "world", "seed": 1, "runner": "r", "runner_part": "x",
                                         "world": acc["payload"]["content_digest"], "design": des["digest"],
                                         "record": {"broods": [1]}},
                        reads=[run["digest"], des["digest"], seeds["digest"], acc["digest"]]))

# lead 70: a search whose found entry has no admission key
rec = new()
w = stmt(rec, "world", {"run": 1}, "W0")
a1 = stmt(rec, "account", {"claims": [1]}, "A")
a2 = stmt(rec, "account", {"claims": [2]}, "B")
st = inp(rec, "set_searched", {"worlds": [{"statement": w["digest"]}]}, [w["digest"]])
cell = rec.append("runner_cell", RUNNER, {"verdict": "holds", "runner": "r", "runner_part": "x"}, reads=[w["digest"]])
bits = inp(rec, "separation_bits", {"bits": [True]}, [st["digest"], cell["digest"]], writer=SCRIPT)


def search(entry):
    return rec.append("search", SEARCH, {"set": st["digest"], "bits": bits["digest"],
                                         "pair": [{"event": a1["digest"]}, {"event": a2["digest"]}],
                                         "handed": [[0, True]], "found": [entry]},
                      reads=[st["digest"], bits["digest"], a1["digest"], a2["digest"]])


try_("70: a found entry with no admission key", lambda: search({"position": 0, "statement": w["digest"]}))
try_("70: a found entry with admission: null", lambda: search({"position": 0, "statement": w["digest"], "admission": None}))
try_("70: a found entry with an admission (control)",
     lambda: search({"position": 0, "statement": w["digest"], "admission": "yes"}))
