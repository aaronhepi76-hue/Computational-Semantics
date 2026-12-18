"""The record's rules as a schema (record schema 1): the grammar of events and the properties over it, each decided
from the log, event by event, in the order the log holds them.

Built from semantics/spec/06_constructor_bridge/15_record_schema_specification.md (the 15 specification), sections
3 and 4. Case-free and language-free: the schema knows kinds, roles, digests and reads, never a language, a case or
a runner. `check_event` returns every break of one event; `Record.append` refuses an event with any break (after
the rules `record.validate` applies, which keep their codes); `logcheck` runs `check_event` over a whole log. The
rules `record.py` already held (its `_validate_kind`, the M6b, M9 and M10 rules) are called from here, not written
again: a refusal by one of them is reported under the property the 15 specification gives it (`V0_PROPERTY`).
"""
from __future__ import annotations

import datetime as _dt
import hashlib
import json
import re
from typing import Any, Iterable

from . import record as R

SCHEMA = "record schema 1"
DIGEST = re.compile(r"^ev_sha256:[0-9a-f]{64}$")

# Section 2: events that hold or are computed from a verdict on an account. A draw is data, not a verdict (9.1).
VERDICT_KINDS = ("check", "runner_cell", "comparison", "search", "replay", "vary")
VERDICT_ROLES = ("separation_bits", "survivors")
CELL_KINDS = ("job_set", "compile", "check", "runner_cell")
ROW_KINDS = {"statement": "statements", "compile": "compiles", "check": "checks", "runner_cell": "runner_cells",
             "draw": "draws"}
OUTCOMES = ("same", "different", "timeout resolved", "timeout on replay", "other version", "not recompiled",
            "sealed, not replayed")
VERDICT_WORDS = ("holds", "fails", "not applicable", "unevaluable")


def tag(e: dict) -> str:
    p = e.get("payload") if isinstance(e.get("payload"), dict) else {}
    if e.get("kind") == "input":
        return f"input:{p.get('role')}"
    if e.get("kind") == "statement":
        return f"statement:{p.get('block_kind')}"
    return str(e.get("kind"))


def role(e: dict) -> str | None:
    return e["payload"].get("role") if e.get("kind") == "input" and isinstance(e.get("payload"), dict) else None


def is_machine(e: dict) -> bool:
    w = e.get("writer")
    return isinstance(w, dict) and w.get("as") in R.MACHINE_AS


# ------------------------------------------------------------------------------------------------ the grammar (3)

STATEMENT_REFS = ("statement:problem", "statement:world", "statement:account", "statement:options")
# 3.2: who files each kind ("machine" is any machine writer) and the payload fields it must hold.
KIND_WRITERS = {"source": ("person", "model", "script"), "statement": ("person", "model", "script", "operator", "search"),
                "refusal": R.MACHINE_AS, "acceptance": ("person",), "admission": ("person",), "job_set": R.MACHINE_AS,
                "compile": R.MACHINE_AS, "check": ("checker",), "runner_cell": ("runner",), "search": ("search",),
                "replay": R.MACHINE_AS, "vary": R.MACHINE_AS, "draw": ("runner",), "comparison": R.MACHINE_AS,
                "opening": R.MACHINE_AS}
REQUIRED = {"source": ("text", "sha256", "language"),
            "statement": ("text", "language", "parser", "block_kind", "content", "content_digest", "id", "name"),
            "input": ("role", "value", "content_digest"),
            "acceptance": ("event",), "admission": ("world_content_digest",),
            "job_set": ("form", "target_content_digest", "jobs"),
            "compile": ("spec", "compiler", "args", "loader_record", "spec_content_digest", "target_content_digest",
                        "question_content_digest", "transport_content_digest", "update_component"),
            "check": ("result", "rerun", "call", "checker", "judgment", "context", "form", "label"),
            "runner_cell": ("verdict", "runner", "runner_part", "args", "account", "world"),
            "replay": ("checker", "context", "summary", "left_out", "is_replay", "statements", "compiles", "checks",
                       "runner_cells", "draws", "derived"),
            "vary": ("changed", "pairs", "supporting"),
            "opening": ("salt", "file_sha256", "commitment", "matches")}
# 3.2: the tags an event of each kind may read (statements: by form, STATEMENT_READS; inputs: by role, ROLE_READS).
KIND_READS = {
    "source": ("source", *STATEMENT_REFS, "draw", "runner_cell", "input:code_digests", "input:prior_record"),
    "refusal": None,        # by the kind it refuses (STATEMENT_REFUSAL_READS, or that kind's reads)
    "acceptance": None,     # exactly the event accepted (C8)
    "admission": None,      # the world's statement and anything the person read
    "job_set": ("input:job_family", "input:base_world", "input:bound_setting", "input:contract_provenance",
                "input:query", "input:run", "input:scope_exclusion", "input:restatement_judgment", "input:assignment",
                "input:target", "statement:world", "source"),
    "compile": ("job_set", "statement:account", "source", "input:bound_setting", "input:prefixes", "input:run",
                "input:target", "input:restatement_judgment", "input:assignment", "input:base_world",
                "input:contract_provenance", "input:job_family", "input:port_naming", "input:query",
                "input:resource_caps", "input:variant", "input:scope_exclusion"),
    "check": ("compile", "input:family", "input:set_searched", "input:built_ir"),
    "runner_cell": ("input:runner", "statement:world", "statement:account", "source", "input:tolerance",
                    "input:summaries", "input:set_searched", "draw"),
    "search": ("input:set_searched", "input:separation_bits", "statement:account", "input:account_block"),
    "replay": tuple(ROW_KINDS) + STATEMENT_REFS,   # R1 ties the reads to the rows
    "vary": None,           # R7: the two inputs, the checks its pairs name and what `supporting` names
    "draw": ("input:runner", "input:draw_design", "input:seeds", "statement:world", "input:generator_parameters",
             "input:sealed_world"),
    "comparison": ("draw", "input:summaries", "input:tolerance"),
    "opening": ("input:sealed_world",),
}
_ANY = ("person", "model", "script")
_NONE: tuple = ()
_PM = ("person", "model")
# 3.3: the roles a script may file beside a person or a model, each as a record on file or written again files it:
# "computes" (the script derives the value from what the input reads or from code) or "files" (the script files a
# value a person, a model or a fixture script states). Every other role that is not script-only is a person's or a
# model's: the roles that hold a judgment (restatement_judgment, steering_reading, retention_criterion, contrary,
# criterion_table and the like) among them. restatement_judgment is the one narrow case: M1's fixture script states
# one "only so that the mode runs; nobody judged it" (M1's inputs.json), and a script may file it only in that form
# (SCRIPT_JUDGMENT).
SCRIPT_ROLES = {
    "runner": "computes: the runner's file, sha256 and data files (M3 to M10)",
    "tolerance": "computes: from the generator parameters, design and seeds (M9)",
    "draw_design": "computes: from the request rule and the retention criterion (M10)",
    "seeds": "computes: from earlier seeds (M10's refits)",
    "subsets": "computes: from the sets drawn (M10)",
    "family": "computes: the members, from the statements it reads (M5, M6, M6b, M10)",
    "job_family": "computes: one job's family, from the statements it reads (M6b)",
    "operator_family": "computes: the expanded family (M10)",
    "query": "files: the value M1's compile script states (M1's record)",
    "contract_provenance": "files: the value M1's compile script states (M1's record)",
    "scope_exclusion": "files: the exclusions M1's fixture script states (M1, M3, M6, M6b, M8)",
    "assignment": "files: the assignment M1's fixture script states (M1's record)",
    "restatement_judgment": "files: M1's script-stated judgment, nobody's judgment, in the form SCRIPT_JUDGMENT names",
}


def _roles_writers(r: str, base: tuple = _PM) -> tuple:
    return base + ("script",) if r in SCRIPT_ROLES else base


ROLE_RULES = {
    "base_world": (_PM, ("statement:world", "source")),
    "job_family": (_roles_writers("job_family"), ("statement:world", "statement:problem", "source")),
    "family": (_roles_writers("family"), ("statement:account", "input:variant")),
    # a script's variant is allowed as the first version allowed it, and is a subject of O2 and O3 (blind_subject)
    "variant": (("person", "model", "script", "operator"), ("source", "input:port_naming", "input:assignment")),
    "target": (_PM, _NONE),
    "assignment": (_roles_writers("assignment"), ("source",)),
    "query": (_roles_writers("query"), ("source",)),
    "operator_family": (("model", "script"), ("statement:account", "statement:options", "statement:world",
                                              "input:operator_family")),
    "contrary": (_PM, ("statement:world",)),
    "state_family": (_PM, ("source",)),
    "set_searched": (_PM, ("statement:world", "statement:problem")),
    "stated_worlds": (_PM, ("statement:world",)),
    "separation_bits": (("script",), ("input:set_searched", "runner_cell", "check")),
    "account_block": (("script",), ("source",)),
    "generator_parameters": (("script",), ("statement:world",)),
    "tolerance": (_roles_writers("tolerance"), ("input:draw_design", "input:generator_parameters", "input:seeds",
                                                 "input:summaries")),
    "draw_design": (_roles_writers("draw_design"), ("input:request_rule", "source", "input:retention_criterion")),
    "seeds": (_roles_writers("seeds"), ("input:seeds",)),
    "subsets": (_roles_writers("subsets"), ("input:subsets",)),
    "sealed_world": (("script",), ("input:prior_record",)),
    "seal_check": (("script",), ("input:sealed_world",)),
    "survivors": (("script",), ("runner_cell",)),
    "prior_record": (("script",), _NONE),
    "built_ir": (_PM, _NONE),
}


def role_writers(r: str | None) -> tuple:
    """W4 for an input: the writers its role allows (roles not in ROLE_RULES: a person or a model, or a script for
    the roles of SCRIPT_ROLES)."""
    rr = ROLE_RULES.get(r)
    return rr[0] if rr else _roles_writers(r)


def script_judgment(e: dict) -> bool:
    """SCRIPT_JUDGMENT: a restatement_judgment a script files is the one whose value says the script stated it
    (`stated_by` is the writer's name), as M1's fixture states its judgment."""
    v = e["payload"].get("value")
    return isinstance(v, dict) and v.get("stated_by") == e["writer"].get("name")


# 3.2: a refusal names the kind it refuses (`refuses`; a statement where it names none, as every refusal on file
# does) and reads what an event of that kind may read. A statement's refusal reads what any form of statement may
# read, and the family whose request it refuses (M6's directed request, refused by the operator family alone).
STATEMENT_REFUSAL_READS = ("source", *STATEMENT_REFS, "input:operator_family", "input:family", "opening",
                           "input:fill_rule", "draw", "search", "input:prior_record")


def statement_form(e: dict) -> str:
    """3.2.1: the form of a statement, told apart by its writer and by the payload keys each form holds."""
    p, w = e["payload"], e["writer"].get("as")
    if w == "search" or "found_by" in p:
        return "found"
    if w == "operator" or "operator" in p:
        return "operator"
    if "refiles" in p:
        return "refiling"
    if "fills" in p or "filled" in p:
        return "fill"
    if "sealed_by" in p:
        return "opened"
    if "source" in p or w in ("person", "model"):
        return "block"
    return "by_rule"


STATEMENT_READS = {"block": ("source", *STATEMENT_REFS), "opened": ("opening",), "refiling": ("statement:world",
                   "statement:account", "statement:problem", "statement:options"),
                   "fill": ("statement:world", "input:fill_rule", "draw"), "by_rule": ("statement:world", "input:prior_record"),
                   "operator": ("input:operator_family", *STATEMENT_REFS), "found": ("search", "statement:world")}


# ------------------------------------------------------------------------------------------------ the state

class State:
    """What the properties need of the events before the one checked: the events by digest, the seq of the first
    cell, each event's reach (whether its read closure holds a verdict-bearing event, or a draw) and the sealed
    inputs opened. `others` maps a prior_record's file to that log's State, where the caller handed it in."""

    def __init__(self, others: dict[str, "State"] | None = None):
        self.events: list[dict] = []
        self.by: dict[str, dict] = {}
        self.first_cell: int | None = None
        self.reach_v: dict[str, int] = {}    # 0 none, 1 a verdict-bearing event, 2 unknown (a log not handed in)
        self.reach_vd: dict[str, int] = {}   # the same with draws counted
        self.opened: set[str] = set()
        self.others = others or {}

    def add(self, e: dict) -> None:
        d = e.get("digest")
        self.events.append(e)
        if not isinstance(d, str):
            return
        self.by[d] = e
        if e.get("kind") in CELL_KINDS and self.first_cell is None:
            self.first_cell = e.get("seq")
        if e.get("kind") == "opening":
            self.opened.update(r for r in e.get("reads", []) if isinstance(r, str))
        own_v = 1 if verdict_bearing(e) else 0
        own_vd = 1 if (own_v or e.get("kind") == "draw") else 0
        rv, rvd = self._reach_of_reads(e)
        self.reach_v[d], self.reach_vd[d] = max(own_v, rv), max(own_vd, rvd)

    def other_for(self, file: Any) -> "State | None":
        """The handed-in log a prior_record's `file` names (see names_log), or None."""
        for k, other in self.others.items():
            if names_log(file, k):
                return other
        return None

    def _reach_of_reads(self, e: dict) -> tuple[int, int]:
        rv = rvd = 0
        if role(e) == "prior_record":
            v = e["payload"].get("value") or {}
            other = self.other_for(v.get("file")) if isinstance(v, dict) else None
            if other is None:
                return 2, 2
            od = v.get("event_digest")
            return other.reach_v.get(od, 2), other.reach_vd.get(od, 2)
        for r in e.get("reads", []) if isinstance(e.get("reads"), list) else []:
            if isinstance(r, str) and r in self.by:
                rv, rvd = _worse(rv, self.reach_v.get(r, 0)), _worse(rvd, self.reach_vd.get(r, 0))
        return rv, rvd

    def reach(self, digests: Iterable[str], draws: bool = False) -> int:
        table, out = (self.reach_vd if draws else self.reach_v), 0
        for d in digests:
            out = _worse(out, table.get(d, 0))
        return out

    def in_closure(self, starts: Iterable[str], wanted: set[str]) -> set[str]:
        """The digests of `wanted` found in the read closure of `starts` (searched until all are found)."""
        found, seen, todo = set(), set(), [s for s in starts if s in self.by]
        while todo and found != wanted:
            x = todo.pop()
            if x in seen:
                continue
            seen.add(x)
            if x in wanted:
                found.add(x)
            todo += [r for r in self.by[x].get("reads", []) if r in self.by and r not in seen]
        return found


def names_log(file: Any, handed: str) -> bool:
    """A prior_record's `file` (a path from the repository root, or relative to it) names the log handed in under
    `handed` (its name or path) when, leading `./` and `../` parts dropped, it is `handed` or a tail of `handed` at
    a folder boundary."""
    if not isinstance(file, str) or not file:
        return False
    parts = [x for x in file.replace("\\", "/").split("/") if x not in ("", ".", "..")]
    tail = "/".join(parts)
    h = handed.replace("\\", "/")
    return bool(tail) and (h == tail or h.endswith("/" + tail))


def _worse(a: int, b: int) -> int:
    """Reach values: 1 (reaches) is worse than 2 (unknown), which is worse than 0."""
    return 1 if 1 in (a, b) else (2 if 2 in (a, b) else 0)


def outcome_source(e: dict) -> bool:
    """O4: a source a machine writer files whose text, read as JSON, states a cell's outcome (a key `verdict`, or a
    string value that is one of the verdict words)."""
    if e.get("kind") != "source" or not is_machine(e):
        return False
    try:
        doc = json.loads(e["payload"].get("text") or "")
    except (ValueError, TypeError):
        return False
    todo = [doc]
    while todo:
        x = todo.pop()
        if isinstance(x, dict):
            if "verdict" in x:
                return True
            todo += list(x.values())
        elif isinstance(x, list):
            todo += x
        elif isinstance(x, str) and x in VERDICT_WORDS:
            return True
    return False


def verdict_bearing(e: dict) -> bool:
    return e.get("kind") in VERDICT_KINDS or role(e) in VERDICT_ROLES or outcome_source(e)


# ------------------------------------------------------------------------------------------------ breaks

def brk(prop: str, e: dict, required: str, found: Any = None, path: str | None = None) -> dict:
    return {"property": prop, "seq": e.get("seq"), "digest": e.get("digest"), "tag": tag(e), "path": path,
            "required": required, "found": found}


def refs(obj: Any, path: str = "") -> Iterable[tuple[str, str]]:
    """P1: every string in a payload that is wholly an event digest, with its path. Digests inside a text are text."""
    if isinstance(obj, str):
        if DIGEST.match(obj):
            yield path, obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from refs(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from refs(v, f"{path}[{i}]")


# Refusals by record.py's own rules, reported under the 15 specification's properties.
def v0_property(e: dict, code: str) -> str:
    k, r = e.get("kind"), role(e)
    if code == "writer_of_kind" or code.endswith("_writer"):
        return "W4"
    if code == "content_digest":
        return "D2" if k in ("statement", "input") else ("D1" if k == "source" else "D3")
    if code == "input_role":
        return "G1"
    by_kind = {"search": "S1", "draw": "C4", "comparison": "C5", "opening": "C7", "admission": "C8",
               "acceptance": "C8", "job_set": "C9", "compile": "C1", "check": "C2.v0", "runner_cell": "G1"}
    if k == "statement":
        p = e["payload"]
        return "C7" if "sealed_by" in p else ("C6" if e["writer"].get("as") == "search" else
                                               ("G1" if code == "payload" else "P2"))
    if k == "input":
        return {"family": "C10", "separation_bits": "S1", "sealed_world": "G1", "seal_check": "G2",
                "generator_parameters": "G2"}.get(r, "P2")
    return by_kind.get(k, "G1")


# ------------------------------------------------------------------------------------------------ the properties

def check_event(e: dict, st: State, line: str | None = None) -> list[dict]:
    """Every break of event `e`, given the events before it (`st`). `line` is the line the log holds (L1); None when
    the event is being appended. The chain (L3) is checked against the stated digest of the event before."""
    out: list[dict] = []
    add = out.append
    if line is not None:
        try:
            ok = R.canonical(e).decode("ascii") == line
        except (TypeError, ValueError):
            ok = False
        if not ok:
            add(brk("L1", e, "the line is the canonical serialization of the object it holds"))
    if set(e) != set(R.FIELDS):
        add(brk("L2", e, "exactly the ten fields of 3.1", sorted(set(e) ^ set(R.FIELDS))))
        if not all(f in e for f in ("seq", "kind", "writer", "reads", "payload")):
            return out
    _envelope(e, st, add)
    if not isinstance(e.get("payload"), dict) or not isinstance(e.get("writer"), dict) or e.get("kind") not in R.KINDS:
        return out
    if not isinstance(e.get("reads"), list) or not all(isinstance(r, str) and r in st.by for r in e["reads"]):
        return out
    try:
        R._validate_kind(e, st.by, e.get("seq"))
    except RecordError as x:
        add(brk(v0_property(e, x.code), e, x.reason, x.code))
    except (KeyError, TypeError, IndexError, AttributeError) as x:
        add(brk(v0_property(e, "payload"), e, "the payload has the form record.py's rules read", repr(x)))
    # 1.1 of the review: a malformed field is a break (of the property that covers it, G1 where no other does),
    # never an exception out of the checker or out of Record.append
    covered: set[str] = set()

    def guarded(f, *args):
        try:
            return f(e, st, add, *args)
        except (KeyError, TypeError, IndexError, AttributeError, ValueError) as x:
            add(brk("G1", e, f"the payload has the form {f.__name__.lstrip('_')} reads", repr(x)))
            return None
    guarded(_grammar)
    guarded(_digests)
    covered = guarded(_payload_refs) or set()
    guarded(_copied_from)
    guarded(_p1, covered)
    for f in (_compile, _check, _runner_cell, _draw, _search, _job_set, _family, _refusal, _operator, _source,
              _replay, _vary):
        guarded(f)
    seen, uniq = set(), []
    for b in out:
        if b["property"] not in seen:
            seen.add(b["property"])
            uniq.append(b)
    return uniq


RecordError = R.RecordError


def _envelope(e: dict, st: State, add) -> None:
    prev = st.events[-1] if st.events else None
    if type(e.get("seq")) is not int or e.get("seq") != len(st.events):
        add(brk("L3", e, "seq is the event's place in the log", e.get("seq"), "seq"))
    if e.get("prev") != (prev.get("digest") if prev else None):
        add(brk("L3", e, "prev is the stated digest of the event before", e.get("prev"), "prev"))
    try:
        if e.get("digest") != R.event_digest(e):
            add(brk("L3", e, "digest is the event digest of the other nine fields", e.get("digest"), "digest"))
    except (TypeError, ValueError) as x:
        add(brk("L3", e, "the event can be digested", repr(x), "digest"))
    rs = e.get("reads")
    if not isinstance(rs, list) or len(set(map(str, rs))) != len(rs) or any(
            not (isinstance(r, str) and DIGEST.match(r) and r in st.by) for r in rs):
        add(brk("L5", e, "reads are distinct digests of earlier events of the log",
                [r for r in rs if r not in st.by] if isinstance(rs, list) else rs, "reads"))
    try:
        t = _dt.datetime.fromisoformat(e.get("at"))
        bad = t.utcoffset() != _dt.timedelta(0)
        if prev is not None and isinstance(prev.get("at"), str):
            bad = bad or t < _dt.datetime.fromisoformat(prev["at"])
    except (TypeError, ValueError):
        bad = True
    if bad:
        add(brk("L6", e, "at is ISO 8601 at offset zero, not earlier than the event before", e.get("at"), "at"))
    w = e.get("writer")
    if not (isinstance(w, dict) and set(w) == {"name", "as"} and isinstance(w.get("name"), str) and w["name"].strip()
            and w.get("as") in R.WRITER_AS):
        add(brk("W1", e, "writer is {name, as}, name non-empty, as one of seven", w, "writer"))
        return
    b = e.get("boundary")
    if b not in R.BOUNDARIES or (w["as"] in R.MACHINE_AS and b != "inside_beta"):
        add(brk("W2", e, "boundary is a tag; a machine writer's is inside_beta", b, "boundary"))
    a = e.get("acceptor")
    if a is not None and not (isinstance(a, dict) and a.get("as") == "person" and a.get("name")):
        add(brk("W3", e, "acceptor is null or a person", a, "acceptor"))
    k = e.get("kind")
    if k not in R.KINDS:
        add(brk("G1", e, "kind is one of the sixteen", k, "kind"))
        return
    if k == "input":
        allowed = role_writers(role(e))
        if role(e) == "restatement_judgment" and w["as"] == "script" and isinstance(e.get("payload"), dict) \
                and not script_judgment(e):
            allowed = _PM
    else:
        allowed = KIND_WRITERS.get(k, R.WRITER_AS)
    if w["as"] not in allowed:
        add(brk("W4", e, f"a {tag(e)} is filed by {' or '.join(allowed)}", w["as"], "writer.as"))


def _grammar(e: dict, st: State, add) -> None:
    k, p = e["kind"], e["payload"]
    if k == "input" and p.get("role") not in R.INPUT_ROLES:
        return add(brk("G1", e, "an input's role is one of INPUT_ROLES", p.get("role"), "payload.role"))
    if k == "refusal":
        if not ("refusals" in p or "code" in p):
            add(brk("G1", e, "a refusal names its refusals or its code", sorted(p)))
        if p.get("refuses", "statement") not in R.KINDS:
            add(brk("G1", e, "a refusal names the kind it refuses", p.get("refuses"), "payload.refuses"))
    else:
        miss = [f for f in REQUIRED.get(k, ()) if f not in p]
        if miss:
            add(brk("G1", e, f"a {k} holds {', '.join(REQUIRED[k])}", miss))
    reads = [st.by[r] for r in e["reads"]]
    if k == "statement":
        allowed = STATEMENT_READS[statement_form(e)]
    elif k == "input":
        rr = ROLE_RULES.get(p.get("role"))
        allowed = rr[1] if rr else _NONE
    elif k == "refusal":
        named = p.get("refuses", "statement")
        allowed = STATEMENT_REFUSAL_READS if named == "statement" else KIND_READS.get(named, ())
    else:
        allowed = KIND_READS.get(k)
    if allowed is None:
        return
    bad = sorted({tag(r) for r in reads if tag(r) not in allowed})
    if bad:
        add(brk("G2", e, f"a {tag(e)} reads only {', '.join(allowed) or 'nothing'}", bad, "reads"))


def _digests(e: dict, st: State, add) -> None:
    k, p = e["kind"], e["payload"]
    if k == "source":
        if not (isinstance(p.get("text"), str) and isinstance(p.get("sha256"), str)
                and hashlib.sha256(p["text"].encode("utf-8")).hexdigest() == p["sha256"]):
            add(brk("D1", e, "a source holds its text and the sha256 of that text", sorted(p)))
    if k == "compile":
        try:
            tr = p["loader_record"]["loaded"]["candidate"]["transport"]
        except (KeyError, TypeError):
            tr = None
        if p.get("question_content_digest") is None or (tr is not None and p.get("transport_content_digest") is None):
            add(brk("D3", e, "a compile names its question's digest, and its transport's where the loader built one",
                    {"question": p.get("question_content_digest"), "transport": p.get("transport_content_digest")}))


def _payload_refs(e: dict, st: State, add) -> set[str]:
    """P2 (the places that name an event read directly, beyond record.py's) and P3 (content digests named agree
    with what is read). Returns the digests P2 examined, which P1 then skips."""
    k, p, covered = e["kind"], e["payload"], set()
    reads = set(e["reads"])
    if k == "statement":
        form = statement_form(e)
        src = p.get("source")
        if src is not None and not isinstance(src, str):
            add(brk("P2", e, "a statement's source is an event digest", type(src).__name__, "payload.source"))
        elif "refiles" in p and not isinstance(p["refiles"], str):
            add(brk("P2", e, "a refiling's refiles is an event digest", type(p["refiles"]).__name__, "payload.refiles"))
        elif src is not None and form != "found":
            covered.add(src)
            if form == "refiling":
                ref = p.get("refiles")
                covered.add(ref)
                if ref not in reads:
                    add(brk("P2", e, "a refiling reads the statement it refiles", ref, "payload.refiles"))
                elif st.by[ref]["payload"].get("source") != src:
                    add(brk("P2", e, "a refiling names the source of the statement it refiles", src, "payload.source"))
            elif src not in reads:
                add(brk("P2", e, "a statement reads the source it names", src, "payload.source"))
            elif st.by[src]["kind"] != "source":
                add(brk("P2", e, "a statement's source is a source", tag(st.by[src]), "payload.source"))
    if k == "compile":
        js = [st.by[r] for r in e["reads"] if st.by[r]["kind"] == "job_set"]
        if len(js) == 1:
            jp = js[0]["payload"]
            if jp.get("target_content_digest") != p.get("target_content_digest"):
                add(brk("P3.target", e, "a compile's target digest is its job set's", p.get("target_content_digest")))
            q = (p.get("spec") or {}).get("question")
            jobs = jp.get("jobs") if isinstance(jp.get("jobs"), list) else []
            if not any(isinstance(j, dict) and "question" in j and j["question"] == q for j in jobs):
                add(brk("P3.question", e, "a compile's question is the question of one job of its job set", None,
                        "payload.spec.question"))
    return covered


EXEMPT = ("prior_record",)


def _copied_from(e: dict, st: State, add) -> None:
    """L7, the part one log decides: a copy names {seq, event_digest, payload_digest}, reads exactly one
    prior_record input (whose log it is checked against, logcheck._l7), and its payload outside `copied_from` has
    that payload digest. A log with no prior_record input therefore holds no copy."""
    p = e["payload"]
    if "copied_from" not in p:
        return
    cf = p["copied_from"]
    if not (isinstance(cf, dict) and set(cf) == {"seq", "event_digest", "payload_digest"}):
        return add(brk("L7", e, "copied_from is {seq, event_digest, payload_digest}", cf, "payload.copied_from"))
    prs = [r for r in e["reads"] if role(st.by[r]) == "prior_record"]
    if len(prs) != 1:
        add(brk("L7", e, "a copy reads exactly one prior_record input, naming the log it is copied from", len(prs),
                "reads"))
    body = {k: v for k, v in p.items() if k != "copied_from"}
    if R.sha256(body) != cf.get("payload_digest"):
        add(brk("L7", e, "a copy's payload outside copied_from has the payload digest it names", None,
                "payload.copied_from.payload_digest"))


def _p1(e: dict, st: State, add, covered: set[str]) -> None:
    p = e["payload"]
    if role(e) in EXEMPT:
        return
    named = {d: path for path, d in refs({k: v for k, v in p.items() if k != "copied_from"}, "payload")
             if d not in covered}
    if e["kind"] == "replay":   # R1 ties every row's event to the reads
        named = {d: path for d, path in named.items() if d not in set(e["reads"])}
    if not named:
        return
    rest = set(named) - set(e["reads"])
    if not rest:
        return
    found = st.in_closure(e["reads"], rest)
    missing = sorted(rest - found)
    # a digest of no event of this log, held by an event that reads a prior_record input, names an event of the log
    # that input names (ruling 1.2 of the review): with that log handed in it must be one of its events; not handed
    # in, it is not checked (the checker notes N2 on the prior_record input)
    prs = [st.by[r] for r in e["reads"] if r in st.by and role(st.by[r]) == "prior_record"]
    if prs:
        others = [st.other_for((x["payload"].get("value") or {}).get("file")) for x in prs]
        handed = [o for o in others if o is not None]
        foreign = [d for d in missing if d not in st.by]
        missing = [d for d in missing if d in st.by]
        if handed:
            missing += [d for d in foreign if not any(d in o.by for o in handed)]
    if missing:
        add(brk("P1", e, "every event digest a payload holds is in the event's read closure",
                f"{len(missing)} not (first {missing[0]})", named[missing[0]]))


def _accounts(rs: list[dict]) -> list[dict]:
    variants = [r for r in rs if role(r) == "variant"]
    if variants:
        return variants
    return [r for r in rs if tag(r) == "statement:account" or r["kind"] == "source"]


def _job_set_of(st: State, compile_ev: dict) -> dict | None:
    js = [st.by[r] for r in compile_ev["reads"] if r in st.by and st.by[r]["kind"] == "job_set"]
    return js[0] if len(js) == 1 else None


def _compile(e: dict, st: State, add) -> None:
    if e["kind"] != "compile":
        return
    rs = [st.by[r] for r in e["reads"]]
    js = _job_set_of(st, e)
    if js is None:
        return
    form = js["payload"].get("form")
    acc = _accounts(rs)
    if not acc:
        add(brk("C1.account", e, "a compile reads its account (an account statement, variant inputs, or for "
                                 "compile_down a source)", sorted(tag(r) for r in rs)))
    elif any(a["kind"] == "source" for a in acc) and form == "one_target":
        add(brk("C1.source", e, "a one_target compile's account is a statement or a variant, not a source (lead 43)", form))
    elif any(a["kind"] == "source" and st.reach_v.get(a["digest"], 0) != 0 for a in acc):
        add(brk("C1.source", e, "a source taken as a compile's account reaches no verdict-bearing event (an outcome "
                                "source is no account)", form))
    elif len(acc) > 1:
        strip = lambda v: R.canonical({kk: vv for kk, vv in v.items() if kk != "label"}) if isinstance(v, dict) else v  # noqa: E731
        if not all(role(a) == "variant" for a in acc) or len({strip(a["payload"]["value"]) for a in acc}) != 1:
            add(brk("C1.several", e, "several accounts only as variant inputs equal outside `label`", len(acc)))


def _check(e: dict, st: State, add) -> None:
    if e["kind"] != "check":
        return
    p = e["payload"]
    rs = [st.by[r] for r in e["reads"]]
    comp = [r for r in rs if r["kind"] == "compile"]
    built = [r for r in rs if role(r) == "built_ir"]
    call = p.get("call") if isinstance(p.get("call"), dict) else {}
    if comp:
        js = _job_set_of(st, comp[0])
        if js is not None and p.get("form") != js["payload"].get("form"):
            add(brk("C2.form", e, "a check's form is its compile's job set's form", p.get("form"), "payload.form"))
        if call.get("indices_passed") and call.get("indices") != \
                comp[0]["payload"].get("loader_record", {}).get("loaded", {}).get("indices"):
            add(brk("C2.indices", e, "indices passed are the loader's for the compile's spec", None, "payload.call"))
    elif built:
        if p.get("form") != "built_ir":
            add(brk("C2.form", e, "a check of built IR has form built_ir", p.get("form"), "payload.form"))
        if call.get("indices_passed"):
            add(brk("C2.indices", e, "a check of built IR passes no indices (they are not stored)", True))
    if call.get("ledger_passed") or call.get("new_ledger_entry_passed"):
        add(brk("C2.ledger", e, "no ledger is passed to a filed check (the record stores none)", True))
    status = (p.get("result") or {}).get("status") if isinstance(p.get("result"), dict) else None
    want = status == "timeout" and call.get("rerun_on_timeout", True) is not False
    if want != (p.get("rerun") is not None):
        add(brk("C2.rerun", e, "a timed-out call is re-run once unless the call says rerun_on_timeout false",
                {"status": status, "rerun": p.get("rerun") is not None,
                 "rerun_on_timeout": call.get("rerun_on_timeout")}, "payload.rerun"))


def _runner_cell(e: dict, st: State, add) -> None:
    if e["kind"] != "runner_cell":
        return
    p = e["payload"]
    rs = [st.by[r] for r in e["reads"]]
    ri = [r for r in rs if role(r) == "runner"]
    if len(ri) != 1:
        add(brk("C3.runner", e, "a runner cell reads exactly one runner input", len(ri), "reads"))
    else:
        v, pr = ri[0]["payload"].get("value") or {}, p.get("runner") or {}
        same = isinstance(v, dict) and isinstance(pr, dict) and v.get("file") == pr.get("file") and \
            v.get("sha256") == pr.get("sha256") and ("data_files" not in v or v["data_files"] == pr.get("data_files"))
        if not same:
            add(brk("C3.runner", e, "the runner input names the payload's runner (file, sha256, data files)", None,
                    "payload.runner"))
    if not any(tag(r) == "statement:world" for r in rs):
        add(brk("C3.world", e, "a runner cell reads at least one world statement", None, "reads"))
    if not any(tag(r) in ("statement:account", "source") for r in rs):
        add(brk("C3.account", e, "a runner cell reads its account (a statement, or the source holding its block)",
                None, "reads"))
    if p.get("verdict") not in ("holds", "fails", "not applicable", "unevaluable", "read"):
        add(brk("C3.verdict", e, "a runner cell's verdict is one of five", p.get("verdict"), "payload.verdict"))


def _draw(e: dict, st: State, add) -> None:
    if e["kind"] != "draw" or e["payload"].get("side") != "world":
        return
    st_reads = [st.by[r] for r in e["reads"] if st.by[r]["kind"] == "statement"]
    if st_reads and st_reads[0]["payload"].get("block_kind") != "world":
        add(brk("C4", e, "a draw of the world side reads a world statement", tag(st_reads[0]), "reads"))


def _search(e: dict, st: State, add) -> None:
    if e["kind"] != "search":
        return
    for i, f in enumerate(e["payload"].get("found") or []):
        if not isinstance(f, dict) or "admission" not in f:
            add(brk("C6", e, "every found entry holds the key admission (null)", None, f"payload.found[{i}]"))
            break
    bits = {r for r in e["reads"] if role(st.by[r]) == "separation_bits"}
    r = st.reach([x for x in e["reads"] if x not in bits], draws=True)
    if r == 1:
        add(brk("S2", e, "the search reaches a verdict or a draw only through its bits", None, "reads"))


def _job_set(e: dict, st: State, add) -> None:
    if e["kind"] != "job_set":
        return
    p = e["payload"]
    jobs = p.get("jobs")
    if not (isinstance(jobs, list) and jobs and all(isinstance(j, dict) and "job" in j and "question" in j for j in jobs)):
        add(brk("C9", e, "a job set's jobs are a non-empty list of {job, question}", None, "payload.jobs"))
    if p.get("form") == "one_target":
        n = sum(1 for r in e["reads"] if role(st.by[r]) == "job_family")
        if n != 1:
            add(brk("C9", e, "a one_target job set reads exactly one job family", n, "reads"))


def _family(e: dict, st: State, add) -> None:
    if role(e) != "family":
        return
    v = e["payload"].get("value")
    ms = v.get("members") if isinstance(v, dict) else None
    if not ms:
        return add(brk("C10", e, "a family has at least one member", None, "payload.value.members"))
    cds = [st.by[m["event"]]["payload"].get("content_digest") for m in ms
           if isinstance(m, dict) and m.get("event") in st.by]
    if len(set(cds)) != len(cds):
        add(brk("C10", e, "no two members of a family have one content digest (decision 15)", None,
                "payload.value.members"))


def _refusal(e: dict, st: State, add) -> None:
    if e["kind"] == "refusal" and not e["reads"]:
        add(brk("C11", e, "a refusal reads what it refuses", None, "reads"))


def _operator_meta(e: dict) -> dict:
    op = e["payload"].get("operator")
    return op if isinstance(op, dict) else e["payload"]


SUBJECT_ROLES = ("variant", "account_block")


def blind_subject(e: dict) -> bool:
    """O2 and O3 apply to: every event an operator writes, every account statement a machine writer files, and
    every variant or account_block input a script files (ruling 1.8 of the review)."""
    return (e.get("writer") or {}).get("as") == "operator" or (tag(e) == "statement:account" and is_machine(e)) or \
        (role(e) in SUBJECT_ROLES and (e.get("writer") or {}).get("as") == "script")


def _operator(e: dict, st: State, add) -> None:
    w = e["writer"]["as"]
    if w == "operator" and e["kind"] in ("statement", "refusal"):
        meta = _operator_meta(e)
        fams = [r for r in e["reads"] if role(st.by[r]) == "operator_family"]
        srcs = meta.get("sources") or []
        if meta.get("kind") != "blind":
            add(brk("O1", e, "an operator's output is marked blind", meta.get("kind"), "payload.operator.kind"))
        elif len(fams) != 1 or set(e["reads"]) != set(srcs) | set(fams):
            add(brk("O1", e, "an operator's output reads one operator family and the sources it names, nothing else",
                    {"families": len(fams), "reads": len(e["reads"]), "sources": len(srcs)}, "reads"))
    if not blind_subject(e):
        return
    o2 = e["kind"] in ("statement", "refusal") or (role(e) in SUBJECT_ROLES and e["writer"]["as"] == "script")
    if o2 and st.first_cell is not None:
        add(brk("O2", e, "filed before the first job set, compile, check or runner cell",
                f"the first cell is seq {st.first_cell}"))
    r = st.reach(e["reads"])
    if r == 1:
        add(brk("O3", e, "its read closure holds no verdict-bearing event", None, "reads"))


def _source(e: dict, st: State, add) -> None:
    # O4 asks that an outcome source read at least one verdict-bearing event (another outcome source included), a
    # draw, or a prior_record input; it does not hold that every outcome the text states is among its reads, because
    # the package does not read the text (ruling 1.7 of the review)
    if outcome_source(e) and not any(verdict_bearing(st.by[r]) or st.by[r]["kind"] == "draw"
                                     or role(st.by[r]) == "prior_record" for r in e["reads"]):
        add(brk("O4", e, "a machine's source that states cells' outcomes reads the cells it was computed from",
                sorted(tag(st.by[r]) for r in e["reads"]), "reads"))


# Section 4.6 (R6): the payload keys replay compares, by kind; every other key of a row's event is named in left_out.
# This is a declaration of what replay.py compares, not something the log can check; test_record_schema.py holds it
# to the code (a copy with each compared key changed replays with a row that is not `same`). A runner cell's and a
# draw's compared keys are every key but the filer's (replay.RUNNER_CELL_META, DRAW_META) and `secs`.
COMPARED = {"statement": ("text", "content", "content_digest", "block_kind"),
            "compile": ("spec", "spec_content_digest", "loader_record"),
            "check": ("result", "rerun")}


SHA256_HEX = re.compile(r"^[0-9a-f]{64}$")


def _meta(kind: str) -> tuple:
    from .replay import DRAW_META, RUNNER_CELL_META
    return DRAW_META if kind == "draw" else RUNNER_CELL_META


def compared_keys(e: dict, meta: Iterable[str]) -> set[str]:
    k, p = e["kind"], e["payload"]
    if k in COMPARED:
        return set(COMPARED[k]) & set(p)
    return {x for x in p if x not in set(meta) and x != "secs"}


def _replay(e: dict, st: State, add) -> None:
    if e["kind"] != "replay":
        return
    p = e["payload"]
    rows = {key: p.get(key) if isinstance(p.get(key), list) else [] for key in ROW_KINDS.values()}
    allrows = [r for v in rows.values() for r in v]
    named = [r.get("event") for r in allrows]
    if not allrows:
        add(brk("R1", e, "a replay holds at least one row", None))
    if sorted(named) != sorted(e["reads"]) or len(set(named)) != len(named):
        add(brk("R1", e, "a replay reads exactly the events of its rows, one row each", len(named), "reads"))
    lo = p.get("left_out") if isinstance(p.get("left_out"), dict) else {}
    kinds_lo = lo.get("kinds") if isinstance(lo.get("kinds"), dict) else {}
    uncovered = []
    for kind, key in ROW_KINDS.items():
        evs = {x["digest"] for x in st.events if x.get("kind") == kind and isinstance(x.get("digest"), str)}
        have = {r.get("event") for r in rows[key]}
        if evs - have:
            uncovered.append(key)
            if not (isinstance(kinds_lo.get(key), str) and kinds_lo[key].strip()):
                add(brk("R1", e, "a row for every event of each kind before the replay, or left_out names the kind "
                                 "with its reason", f"{key}: {len(evs - have)} without a row", f"payload.{key}"))
    for kind, key in ROW_KINDS.items():
        for i, r in enumerate(rows[key]):
            o = r.get("outcome")
            ok = o in OUTCOMES and (o not in ("timeout resolved", "timeout on replay") or key == "checks") and \
                (o != "sealed, not replayed" or key == "draws")
            if ok and o == "sealed, not replayed":
                d = st.by.get(r.get("event"))
                sw = [x for x in (d or {}).get("reads", []) if role(st.by[x]) == "sealed_world"]
                ok = bool(sw) and sw[0] not in st.opened
            if not ok:
                add(brk("R2", e, "a row's outcome is one of the outcomes its kind may have", o, f"payload.{key}[{i}]"))
                break
    derived = p.get("derived") if isinstance(p.get("derived"), list) else []
    counts: dict[str, int] = {}
    for r in allrows + derived:
        counts[r.get("outcome")] = counts.get(r.get("outcome"), 0) + 1
    if counts != p.get("summary"):
        add(brk("R3", e, "summary counts the rows' outcomes, derived rows included", p.get("summary"), "payload.summary"))
    # R1 and R4 against what left_out names (ruling 1.3 of the review): the compared keys of the rows' events that
    # left_out does not name are what the replay compares
    compared_left, named_compared = 0, 0
    for kind, key in ROW_KINDS.items():
        named_lo = lo.get(key) if isinstance(lo.get(key), dict) else {}
        meta = _meta(kind)
        for r in rows[key]:
            d = st.by.get(r.get("event"))
            if d is None:
                continue
            ck = compared_keys(d, meta)
            compared_left += len(ck - set(named_lo))
            named_compared += len(ck & set(named_lo))
    if allrows and compared_left == 0:
        add(brk("R1", e, "a replay compares something: some compared key of a kind with rows is not left out", None,
                "payload.left_out"))
    want = not uncovered and not named_compared and \
        not any(r.get("outcome") in ("other version", "not recompiled") for r in allrows)
    if p.get("is_replay") is not want:
        add(brk("R4", e, "is_replay is true exactly when rows cover every kind, left_out names no compared key and no "
                         "row is other version or not recompiled", p.get("is_replay"), "payload.is_replay"))
    missing = {key: sum(1 for r in rows[key] if r.get("outcome") in ("same", "different") and not (
        isinstance(r.get("replayed_sha256"), str) and SHA256_HEX.match(r["replayed_sha256"]))) for key in rows}
    missing = {k: n for k, n in missing.items() if n}
    bad_derived = sum(1 for r in derived if not ("recorded" in r and "replay" in r))
    if missing or bad_derived:
        add(brk("R5", e, "every same or different row holds replayed_sha256, 64 hexadecimal characters; every derived "
                         "row its two values",
                {**missing, **({"derived": bad_derived} if bad_derived else {})}))
    gaps = {}
    for kind, key in ROW_KINDS.items():
        named_lo = lo.get(key) if isinstance(lo.get(key), dict) else {}
        meta = _meta(kind)
        for r in rows[key]:
            d = st.by.get(r.get("event"))
            if d is None or r.get("outcome") not in ("same", "different", "timeout resolved", "timeout on replay"):
                continue
            nc = set(d["payload"]) - compared_keys(d, meta) - set(named_lo)
            if kind in ("check",) and "result.secs" not in named_lo:
                nc.add("result.secs")
            if kind in ("runner_cell", "draw") and "secs" in d["payload"] and "secs" not in named_lo:
                nc.add("secs")
            if nc:
                gaps.setdefault(key, set()).update(nc)
    if gaps:
        add(brk("R6", e, "left_out names every payload key replay does not compare", {k: sorted(v) for k, v in gaps.items()},
                "payload.left_out"))


def _vary(e: dict, st: State, add) -> None:
    if e["kind"] != "vary":
        return
    from .cells import effective
    from .replay import compared, diff_fields
    p = e["payload"]
    ch = p.get("changed") or {}
    reads = set(e["reads"])
    old, new = (ch.get("old") or {}), (ch.get("new") or {})
    oe, ne = st.by.get(old.get("event")), st.by.get(new.get("event"))
    if oe is None or ne is None or old.get("event") not in reads or new.get("event") not in reads:
        return add(brk("R7", e, "a vary reads the old and the new input it names", None, "payload.changed"))
    if not (role(oe) == role(ne) == ch.get("role")) or oe["seq"] >= ne["seq"]:
        add(brk("R7", e, "the two inputs have the changed role, the new filed after the old", ch.get("role")))
    for side, ev in (("old", oe), ("new", ne)):
        if (ch.get(side) or {}).get("content_digest") != ev["payload"].get("content_digest"):
            add(brk("P3.vary", e, "the vary names the content digest the input holds",
                    (ch.get(side) or {}).get("content_digest"), f"payload.changed.{side}.content_digest"))
            break
    sup = [d for v in (p.get("supporting") or {}).values() for d in v]
    keys = []
    for i, pr in enumerate(p.get("pairs") or []):
        keys.append(R.canonical(pr.get("key")))
        o, n = st.by.get(pr.get("old")), st.by.get(pr.get("new"))
        for side, x in (("old", o), ("new", n)):
            if pr.get(side) is not None and (x is None or x["kind"] != "check" or pr[side] not in reads):
                return add(brk("R7", e, "every check a pair names is a check the vary reads", pr.get(side),
                               f"payload.pairs[{i}].{side}"))
        if o is not None and o["seq"] > ne["seq"] or n is not None and n["seq"] < ne["seq"]:
            return add(brk("R7", e, "a pair's old check is filed before the new input, its new check after it", None,
                           f"payload.pairs[{i}]"))
        if o is None or n is None:
            continue

        def target(c):
            comp = [st.by[r] for r in c["reads"] if st.by[r]["kind"] == "compile"]
            return comp[0]["payload"].get("target_content_digest") if comp else None
        label = "different targets" if target(o) != target(n) else "same target"
        a = compared(effective(o["payload"]["result"], o["payload"]["rerun"]))
        b = compared(effective(n["payload"]["result"], n["payload"]["rerun"]))
        fields = diff_fields(a, b)
        if pr.get("label") != label or pr.get("fields") != fields or pr.get("differ") is not bool(fields):
            return add(brk("R7", e, "a pair's label, fields and differ are those its two checks give",
                           {"label": pr.get("label"), "fields": pr.get("fields")}, f"payload.pairs[{i}]"))
    if len(set(keys)) != len(keys):
        add(brk("R7", e, "the pairs have distinct keys", None, "payload.pairs"))
    named = {old.get("event"), new.get("event")} | {pr.get(s) for pr in p.get("pairs") or [] for s in ("old", "new")} | set(sup)
    named.discard(None)
    if not set(sup) <= reads or named != reads:
        add(brk("R7", e, "a vary reads its two inputs, the checks its pairs name and what supporting names, nothing "
                         "else", len(reads ^ named), "reads"))


# ------------------------------------------------------------------------------------------------ refusing

def refuse(e: dict, st: State, line: str | None = None) -> None:
    """Record.append: refuse an event with any break, the property as the refusal's code."""
    bs = check_event(e, st, line)
    if bs:
        b = bs[0]
        found = "" if b["found"] is None else f"; found {b['found']}"
        raise RecordError(b["property"], f"{b['required']}{found} [15, {SECTION.get(b['property'].split('.')[0], '4')}]",
                          e.get("seq"))


def refuse_line(e: dict, st: State, line: str) -> None:
    refuse(e, st, line)


SECTION = {**{p: "4.1" for p in ("L1", "L2", "L3", "L4", "L5", "L6", "L7")},
           **{p: "4.2" for p in ("W1", "W2", "W3", "W4")}, **{p: "4.3" for p in ("G1", "G2", "D1", "D2", "D3")},
           **{p: "4.4" for p in ("P1", "P2", "P3")},
           **{p: "4.5" for p in ("C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "C9", "C10", "C11")},
           **{p: "4.6" for p in ("R1", "R2", "R3", "R4", "R5", "R6", "R7")},
           **{p: "4.7" for p in ("O1", "O2", "O3", "O4")}, **{p: "4.8" for p in ("S1", "S2")}}

# every identifier a break can carry, sub-identifiers included (C2.v0 is record.py's own rule on what a check reads,
# one compile and the family of a one_target compile, or one built_ir input)
SUB_IDS = ("P3.target", "P3.question", "P3.vary", "C1.account", "C1.source", "C1.several", "C2.v0", "C2.form",
           "C2.rerun", "C2.ledger", "C2.indices", "C3.runner", "C3.world", "C3.account", "C3.verdict")
PROPERTIES = tuple(SECTION) + SUB_IDS
