"""The constructor's record: an append-only log of events, one JSON object per line, with a head file beside it.

Built from semantics/spec/06_constructor_bridge/05_m2_language_and_record_specification.md (the M2 specification),
sections 3.1, 3.2 and 3.6, decisions 12, 13, 13a, 13b and S5. Nothing here knows a language or a case.
"""
from __future__ import annotations

import datetime as _dt
import hashlib
import json
import os
from typing import Any, Callable, Iterable

KINDS = ("source", "statement", "refusal", "input", "acceptance", "admission", "job_set", "compile", "check",
         "runner_cell", "search", "replay", "vary")
WRITER_AS = ("person", "model", "script", "search", "operator", "checker", "runner")
MACHINE_AS = ("script", "search", "operator", "checker", "runner")      # inside_beta by definition (decision 13)
BOUNDARIES = ("inside_beta", "outside_beta")
FIELDS = ("seq", "kind", "writer", "acceptor", "boundary", "reads", "prev", "at", "payload", "digest")
INPUT_ROLES = ("base_world", "job_family", "family", "variant", "target_update", "port_naming", "prefixes",
               "bound_setting", "run", "assignment", "restatement_judgment", "query", "contract_provenance",
               "scope_exclusion", "resource_caps", "runner", "built_ir", "set_searched", "target",
               "tolerance",       # M4 (07 specification, 5.3): what counts as passing a runner check
               "operator_family", "contrary", "state_family", "steering_reading",   # M6 (09 specification, decision 2)
               "stated_worlds", "separation_bits")   # M6b (10 specification, decision 2)
JOB_SET_FORMS = ("one_target", "at_state", "compile_down")
# Who may file a kind of event (fix round 1, ruling 3): a cell is filed by what ran it; the record's own steps by a
# machine. Kinds not listed may be filed by any writer.
WRITERS_OF_KIND = {"check": ("checker",), "runner_cell": ("runner",), "compile": MACHINE_AS, "job_set": MACHINE_AS,
                   "replay": MACHINE_AS, "vary": MACHINE_AS, "search": ("search",)}


class RecordError(Exception):
    """A refusal by the record: a code, the seq it concerns (None before an event has one) and a reason."""

    def __init__(self, code: str, reason: str, seq: int | None = None):
        super().__init__(f"{code}{'' if seq is None else f' at seq {seq}'}: {reason}")
        self.code, self.reason, self.seq = code, reason, seq


# ------------------------------------------------------------------------------------------------ digests

def canonical(obj: Any) -> bytes:
    """Decision 13a: sorted keys, separators `,` and `:`, ASCII, no NaN, as canonical_json_bytes serializes."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False).encode("utf-8")


def sha256(obj: Any) -> str:
    return hashlib.sha256(canonical(obj)).hexdigest()


def content_digest(what: str, obj: Any) -> str:
    """A content digest (decision 13a): what is filed, named by what it is (spec, target, transport, input...)."""
    return f"{what}_sha256:{sha256(obj)}"


def statement_digest(block_kind: str, content: Any) -> str:
    """A statement's content digest (section 3.6): its kind and parsed content, as the parser's identity()."""
    return "stmt_sha256:" + sha256({"kind": block_kind, "content": content})


def input_payload(role: str, value: Any) -> dict:
    """An input's payload with its content digest (role and value, section 3.6), which load recomputes."""
    return {"role": role, "value": value, "content_digest": content_digest("input", {"role": role, "value": value})}


def event_digest(event: dict) -> str:
    return "ev_sha256:" + sha256({k: v for k, v in event.items() if k != "digest"})


def file_sha256(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def utc_now() -> str:
    return _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="microseconds")


# ------------------------------------------------------------------------------------------------ the record

class Record:
    """An append-only log at `path` with its head at `path + '.head'`. `Record(path)` starts a new log (the path
    must not exist); `Record.load(path)` reads an existing one, refusing it at the first fault (decision 13b)."""

    def __init__(self, path: str, clock: Callable[[], str] = utc_now, _events: list[dict] | None = None):
        self.path, self.head_path, self.clock = path, path + ".head", clock
        self.events: list[dict] = _events if _events is not None else []
        self.by_digest: dict[str, dict] = {e["digest"]: e for e in self.events}
        if _events is None:
            if os.path.exists(path):
                raise RecordError("log_exists", f"{path} already holds a log; load it instead")
            open(path, "w").close()

    # ------------------------------------------------------------------ append

    def append(self, kind: str, writer: dict | None, payload: dict, reads: Iterable[str] = (),
               boundary: str | None = None, acceptor: dict | None = None) -> dict:
        """File one event. A person or a model states its boundary tag; the record's own processes are
        inside_beta by definition (decision 13). Refused (RecordError) on any fault; nothing is written then."""
        seq = len(self.events)
        if isinstance(writer, dict) and writer.get("as") in MACHINE_AS:
            if boundary not in (None, "inside_beta"):
                raise RecordError("boundary_machine", f"a {writer['as']} is inside_beta by definition", seq)
            boundary = "inside_beta"
        ev = {"seq": seq, "kind": kind, "writer": writer, "acceptor": acceptor, "boundary": boundary,
              "reads": list(reads), "prev": self.events[-1]["digest"] if self.events else None,
              "at": self.clock(), "payload": payload}
        if writer is None:
            ev.pop("writer")
        if boundary is None:
            ev.pop("boundary")
        validate(ev, self.events, self.by_digest)
        ev["digest"] = event_digest(ev)
        line = canonical(ev).decode("ascii")
        with open(self.path, "a", encoding="ascii") as f:
            f.write(line + "\n")
        self.events.append(ev)
        self.by_digest[ev["digest"]] = ev
        with open(self.head_path, "w") as f:
            json.dump({"seq": ev["seq"], "digest": ev["digest"]}, f)
        return ev

    # ------------------------------------------------------------------ load

    @classmethod
    def load(cls, path: str, clock: Callable[[], str] = utc_now) -> "Record":
        """Read a log: every field present, every event digest and `prev` recomputed, every event re-validated,
        then the last event compared with the head file (decision 13b). Refused at the first mismatch."""
        events: list[dict] = []
        by: dict[str, dict] = {}
        with open(path, encoding="ascii") as f:
            for n, line in enumerate(f):
                if not line.strip():
                    continue
                try:
                    ev = json.loads(line)
                except json.JSONDecodeError as e:
                    raise RecordError("not_read", f"line {n + 1} is not JSON: {e}", n) from e
                missing = [k for k in FIELDS if k not in ev]
                if missing:
                    raise RecordError("missing_field", f"the event lacks {', '.join(missing)}", ev.get("seq", n))
                if ev["digest"] != event_digest(ev):
                    raise RecordError("digest_mismatch", "the event's digest is not the digest of its fields", ev["seq"])
                validate(ev, events, by)
                events.append(ev)
                by[ev["digest"]] = ev
        if not os.path.exists(path + ".head"):
            raise RecordError("no_head", "there is no head file beside the log")
        with open(path + ".head") as f:
            head = json.load(f)
        last = {"seq": events[-1]["seq"], "digest": events[-1]["digest"]} if events else {"seq": None, "digest": None}
        if head != last:
            raise RecordError("head_mismatch", f"the log ends at {last}, the head file says {head}", last["seq"])
        return cls(path, clock, _events=events)

    # ------------------------------------------------------------------ reading

    def get(self, digest: str) -> dict:
        return self.by_digest[digest]

    def of_kind(self, kind: str) -> list[dict]:
        return [e for e in self.events if e["kind"] == kind]

    def inputs(self, role: str) -> list[dict]:
        return [e for e in self.events if e["kind"] == "input" and e["payload"].get("role") == role]


# ------------------------------------------------------------------------------------------------ validation

def _need(cond: bool, code: str, reason: str, seq: int) -> None:
    if not cond:
        raise RecordError(code, reason, seq)


def validate(ev: dict, earlier: list[dict], by: dict[str, dict]) -> None:
    """The rules every event meets, on append and again on load."""
    seq = ev.get("seq")
    _need(seq == len(earlier), "seq", f"seq {seq} is not {len(earlier)}", seq)
    _need(ev.get("kind") in KINDS, "kind", f"{ev.get('kind')!r} is not a kind of event", seq)
    w = ev.get("writer")
    _need(isinstance(w, dict), "no_writer", "the event has no writer", seq)
    _need(isinstance(w.get("name"), str) and bool(w["name"].strip()), "no_writer", "the writer has no name", seq)
    _need(w.get("as") in WRITER_AS, "writer_as", f"{w.get('as')!r} is not a kind of writer", seq)
    _need("boundary" in ev and ev["boundary"] is not None, "no_boundary", "the event has no boundary tag", seq)
    _need(ev["boundary"] in BOUNDARIES, "boundary", f"{ev['boundary']!r} is not a boundary tag", seq)
    if w["as"] in MACHINE_AS:
        _need(ev["boundary"] == "inside_beta", "boundary_machine", f"a {w['as']} is inside_beta by definition", seq)
    acc = ev.get("acceptor")
    if acc is not None:
        _need(isinstance(acc, dict) and acc.get("as") == "person" and bool(acc.get("name")), "acceptor",
              "an acceptor is a person who accepts in the same act", seq)
    _need(ev.get("prev") == (earlier[-1]["digest"] if earlier else None), "prev", "prev is not the last event's digest", seq)
    reads = ev.get("reads")
    _need(isinstance(reads, list), "reads", "reads is not a list", seq)
    for r in reads:
        _need(r in by, "reads_unknown", f"reads {r}, which is no earlier event", seq)
    p = ev.get("payload")
    _need(isinstance(p, dict), "payload", "the payload is not an object", seq)
    _validate_kind(ev, by, seq)


def _read_kinds(ev: dict, by: dict[str, dict]) -> list[dict]:
    return [by[r] for r in ev["reads"]]


def _ref(by: dict[str, dict], d: Any, kinds: tuple, seq: int, what: str) -> dict:
    _need(isinstance(d, str) and d in by, "payload_ref", f"{what} names {d!r}, which is no earlier event", seq)
    _need(by[d]["kind"] in kinds, "payload_ref", f"{what} names a {by[d]['kind']} event", seq)
    return by[d]


def is_account(e: dict) -> bool:
    """What a compile may read as its account (S5): an account statement, a source, or a variant input."""
    return ((e["kind"] == "statement" and e["payload"].get("block_kind") == "account") or e["kind"] == "source"
            or (e["kind"] == "input" and e["payload"].get("role") == "variant"))


def check_stored_digests(ev: dict, seq: int) -> None:
    """Ruling 1: a stored object has the digest the event records for it, on append and on load."""
    k, p = ev["kind"], ev["payload"]
    if k == "source" and isinstance(p.get("text"), str) and isinstance(p.get("sha256"), str):
        _need(hashlib.sha256(p["text"].encode("utf-8")).hexdigest() == p["sha256"], "content_digest",
              "the source's text does not have the sha256 the source names", seq)
    elif k == "statement":
        _need(p["content_digest"] == statement_digest(p["block_kind"], p["content"]), "content_digest",
              "the statement's content digest is not that of its content", seq)
    elif k == "input":
        _need(p.get("content_digest") == content_digest("input", {"role": p["role"], "value": p["value"]}),
              "content_digest", "the input's content digest is not that of its role and value", seq)
    elif k == "compile":
        spec = p["spec"]
        for f, what, obj in (("spec_content_digest", "spec", spec), ("target_content_digest", "target", spec.get("target_org")),
                             ("question_content_digest", "question", spec.get("question"))):
            if f in p:
                _need(p[f] == content_digest(what, obj), "content_digest", f"the compile's {f} is not that of its {what}", seq)
        if p.get("transport_content_digest") is not None:
            tr = p["loader_record"]["loaded"]["candidate"]["transport"]
            _need(p["transport_content_digest"] == content_digest("transport", tr), "content_digest",
                  "the compile's transport digest is not that of the loaded transport", seq)


def _validate_kind(ev: dict, by: dict[str, dict], seq: int) -> None:
    k, p, rs = ev["kind"], ev["payload"], _read_kinds(ev, by)
    if k in WRITERS_OF_KIND:
        _need(ev["writer"]["as"] in WRITERS_OF_KIND[k], "writer_of_kind",
              f"a {k} is filed by a {' or '.join(WRITERS_OF_KIND[k])}, not a {ev['writer']['as']}", seq)
    if k == "admission":
        _need(ev["writer"]["as"] == "person", "admission_writer", "a world is admitted by a person (decision 12)", seq)
        _need(isinstance(p.get("world_content_digest"), str), "payload", "an admission names a world's content digest", seq)
        worlds = [r for r in rs if r["kind"] == "statement"]
        _need(bool(worlds), "reads", "an admission reads the world's statement", seq)
        _need(any(r["payload"]["content_digest"] == p["world_content_digest"] for r in worlds), "admission_digest",
              "an admission names the content digest of the statement it reads", seq)
    elif k == "acceptance":
        _need(p.get("event") in ev["reads"], "reads", "an acceptance reads the event it accepts", seq)
        _need(ev["writer"]["as"] == "person", "acceptance_writer", "an acceptance is a person's", seq)
    elif k == "input":
        _need(p.get("role") in INPUT_ROLES, "input_role", f"{p.get('role')!r} is not an input role", seq)
        _need("value" in p, "payload", "an input has a value", seq)
        v = p["value"]
        if p["role"] in ("job_family", "base_world", "set_searched", "stated_worlds") and isinstance(v, dict):
            named = ([v["base"]] if "base" in v else []) + [w["statement"] for w in v.get("worlds", [])] + (
                [v["statement"]] if "statement" in v else []) + [w["statement"] for w in v.get("left_out", [])]
            for d in named:
                _ref(by, d, ("statement",), seq, f"the {p['role']}")
                _need(d in ev["reads"], "payload_ref", f"the {p['role']} names {d} and does not read it", seq)
        if p["role"] == "separation_bits":
            sets = [r for r in rs if r["kind"] == "input" and r["payload"]["role"] == "set_searched"]
            _need(len(sets) == 1, "reads", "a separation_bits input reads exactly one set_searched input (M6b)", seq)
        if p["role"] == "family" and isinstance(v, dict):
            for m in v.get("members", []):
                e = _ref(by, m.get("event"), ("statement", "input"), seq, "the family")
                _need(is_account(e) and e["kind"] != "source", "payload_ref", "a family's member is an account or a variant", seq)
                _need(m["event"] in ev["reads"], "payload_ref", f"the family names {m['event']} and does not read it", seq)
        check_stored_digests(ev, seq)
    elif k == "source":
        check_stored_digests(ev, seq)
    elif k == "search":
        # M6b (10 specification, decision 2): one set, one input of bits, and otherwise only the two accounts
        roles = [r["payload"]["role"] for r in rs if r["kind"] == "input"]
        _need(roles.count("set_searched") == 1, "reads", "a search reads exactly one set_searched input", seq)
        _need(roles.count("separation_bits") == 1, "reads", "a search reads exactly one separation_bits input", seq)
        others = [r for r in rs if not (r["kind"] == "input" and r["payload"]["role"] in ("set_searched", "separation_bits"))]
        _need(all(is_account(r) for r in others), "reads", "a search reads its set, its bits and accounts, nothing else", seq)
    elif k == "statement":
        for f in ("text", "language", "parser", "block_kind", "content", "content_digest"):
            _need(f in p, "payload", f"a statement names its {f}", seq)
        if p.get("source") is not None:
            _ref(by, p["source"], ("source",), seq, "the statement's source")
        check_stored_digests(ev, seq)
    elif k == "job_set":
        _need(p.get("form") in JOB_SET_FORMS, "job_set_form", f"{p.get('form')!r} is not a form of job set", seq)
        _need(isinstance(p.get("target_content_digest"), str), "payload", "a job set names its target", seq)
        if p["form"] == "one_target":
            _need(any(r["kind"] == "input" and r["payload"]["role"] == "job_family" for r in rs), "reads",
                  "a job set of the one_target form reads its job family (S5)", seq)
    elif k == "compile":
        for f in ("spec", "compiler", "loader_record", "spec_content_digest", "target_content_digest"):
            _need(f in p, "payload", f"a compile names its {f}", seq)
        js = [r for r in rs if r["kind"] == "job_set"]
        _need(len(js) == 1, "reads", "a compile reads one job set", seq)
        if js[0]["payload"]["form"] != "compile_down":
            _need(any(is_account(r) for r in rs), "reads", "a compile reads the account it compiles (S5)", seq)
        check_stored_digests(ev, seq)
    elif k == "check":
        comp = [r for r in rs if r["kind"] == "compile"]
        built = [r for r in rs if r["kind"] == "input" and r["payload"]["role"] == "built_ir"]
        if built:
            _need(not comp and len(rs) == 1, "reads", "a check of built IR reads that input and nothing else (decision 17)", seq)
        else:
            _need(len(comp) == 1, "reads", "a check reads its compile (S5)", seq)
            js = [by[r] for r in comp[0]["reads"] if by[r]["kind"] == "job_set"]
            if js and js[0]["payload"]["form"] == "one_target":
                fams = [r for r in rs if r["kind"] == "input" and r["payload"]["role"] == "family"]
                _need(len(fams) == 1, "reads", "a check of the one_target form reads its family of variants (S5)", seq)
                members = {m["event"] for m in fams[0]["payload"]["value"].get("members", [])}
                _need(bool(members), "empty_family", "the family of variants has no member", seq)
                acc = [r for r in comp[0]["reads"] if is_account(by[r])]
                _need(any(a in members for a in acc), "not_in_family",
                      "the account the compile reads is not a member of the family the check reads", seq)
        _need("result" in p and "call" in p and "checker" in p, "payload", "a check names its result, call and checker", seq)
    elif k == "runner_cell":
        for f in ("verdict", "runner", "runner_part"):
            _need(f in p, "payload", f"a runner cell names its {f}", seq)
