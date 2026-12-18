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
         "runner_cell", "search", "replay", "vary",
         "draw", "comparison",   # M9 (13 specification, decision 2): records drawn from a world; two sets compared
         "opening")   # M10 (14 specification, decision 2): a sealed world's commitment opened
WRITER_AS = ("person", "model", "script", "search", "operator", "checker", "runner")
MACHINE_AS = ("script", "search", "operator", "checker", "runner")      # inside_beta by definition (decision 13)
BOUNDARIES = ("inside_beta", "outside_beta")
FIELDS = ("seq", "kind", "writer", "acceptor", "boundary", "reads", "prev", "at", "payload", "digest")
INPUT_ROLES = ("base_world", "job_family", "family", "variant", "target_update", "port_naming", "prefixes",
               "bound_setting", "run", "assignment", "restatement_judgment", "query", "contract_provenance",
               "scope_exclusion", "resource_caps", "runner", "built_ir", "set_searched", "target",
               "tolerance",       # M4 (07 specification, 5.3): what counts as passing a runner check
               "operator_family", "contrary", "state_family", "steering_reading",   # M6 (09 specification, decision 2)
               "stated_worlds", "separation_bits",   # M6b (10 specification, decision 2)
               "account_block",   # M6b fix round 1, ruling 2: one account's block of a source
               "draw_design", "seeds", "summaries", "generator_parameters",   # M9 (13 specification, decision 2)
               # M10 (14 specification, decision 2)
               "sealed_world", "seal_check", "seal_conditions", "kind_names", "participants", "units_rule",
               "sheet_words", "request_rule", "retention_criterion", "criterion_table", "series_treatment", "rounds",
               "fill_rule", "subsets", "code_digests", "survivors", "prior_record")
JOB_SET_FORMS = ("one_target", "at_state", "compile_down")
# Who may file a kind of event (fix round 1, ruling 3): a cell is filed by what ran it; the record's own steps by a
# machine. Kinds not listed may be filed by any writer.
WRITERS_OF_KIND = {"check": ("checker",), "runner_cell": ("runner",), "compile": MACHINE_AS, "job_set": MACHINE_AS,
                   "replay": MACHINE_AS, "vary": MACHINE_AS, "search": ("search",),
                   "draw": ("runner",), "comparison": MACHINE_AS, "opening": MACHINE_AS}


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
        self._schema_state = None   # the 15 specification's state, built on the first append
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
        # record schema 1 (the 15 specification, 6.4): the rules above keep their codes; every break of the schema's
        # properties is then refused, the property as the code
        from . import schema
        if self._schema_state is None:
            self._schema_state = schema.State()
            for e in self.events:
                self._schema_state.add(e)
        schema.refuse(ev, self._schema_state)
        line = canonical(ev).decode("ascii")
        with open(self.path, "a", encoding="ascii") as f:
            f.write(line + "\n")
        self.events.append(ev)
        self.by_digest[ev["digest"]] = ev
        self._schema_state.add(ev)
        with open(self.head_path, "w") as f:
            json.dump({"seq": ev["seq"], "digest": ev["digest"]}, f)
        return ev

    # ------------------------------------------------------------------ load

    @classmethod
    def load(cls, path: str, clock: Callable[[], str] = utc_now, schema: int = 0) -> "Record":
        """Read a log: every field present, every event digest and `prev` recomputed, every event re-validated,
        then the last event compared with the head file (decision 13b). Refused at the first mismatch. The rules
        are those the logs on file were written under (schema 0); with `schema=1`, every event is also checked
        against the 15 specification's properties and the log refused at the first break (6.4)."""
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
                if schema == 1:
                    from . import schema as S
                    if not events:
                        st = S.State()
                    S.refuse_line(ev, st, line.rstrip("\n"))
                    st.add(ev)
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
        if p["role"] in ("set_searched", "stated_worlds"):
            _world_list(ev, by, seq)
        if p["role"] == "separation_bits":
            _separation_bits(ev, by, seq)
        if p["role"] == "account_block":
            _account_block(ev, by, seq)
        if p["role"] == "generator_parameters":
            _need(len(rs) == 1 and rs[0]["kind"] == "statement", "reads",
                  "generator parameters read exactly one statement, the world they are derived from (M9)", seq)
        if p["role"] == "seal_check":
            _need(len(rs) == 1 and _role_of(rs[0]) == "sealed_world", "reads",
                  "a seal_check input reads exactly one sealed_world input (M10)", seq)
        if p["role"] == "sealed_world":
            _need(isinstance(v, dict) and isinstance(v.get("commitment"), str), "payload",
                  "a sealed_world input holds a commitment (M10)", seq)
            _need("world" not in v and "text" not in v, "payload", "a sealed_world input holds no world (M10)", seq)
        if p["role"] == "family" and isinstance(v, dict):
            for m in v.get("members", []):
                e = _ref(by, m.get("event"), ("statement", "input"), seq, "the family")
                _need(is_account(e) and e["kind"] != "source", "payload_ref", "a family's member is an account or a variant", seq)
                _need(m["event"] in ev["reads"], "payload_ref", f"the family names {m['event']} and does not read it", seq)
        check_stored_digests(ev, seq)
    elif k == "source":
        check_stored_digests(ev, seq)
    elif k == "search":
        _search(ev, by, seq)
    elif k == "draw":
        _draw(ev, by, seq)
    elif k == "comparison":
        _comparison(ev, by, seq)
    elif k == "opening":
        _opening(ev, by, seq)
    elif k == "statement":
        for f in ("text", "language", "parser", "block_kind", "content", "content_digest"):
            _need(f in p, "payload", f"a statement names its {f}", seq)
        if "sealed_by" in p:
            _sealed_statement(ev, by, seq)
        if p.get("source") is not None:
            _ref(by, p["source"], ("source",), seq, "the statement's source")
        if ev["writer"]["as"] == "search":
            _found_statement(ev, by, seq)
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


# ------------------------------------------------------------------------------------------------ M6b's rules
# The 10 specification, decision 2, as fix round 1 (ruling 2) made it: the record, not the driver, says what a search
# was handed, over which set, from which cells, and which two accounts it was about.

def _role(e: dict) -> str | None:
    return e["payload"].get("role") if e["kind"] == "input" else None


def _world_list(ev: dict, by: dict[str, dict], seq: int) -> None:
    """A set_searched or stated_worlds input names world statements, at least one, and reads every one it names."""
    p, v = ev["payload"], ev["payload"]["value"]
    _need(isinstance(v, dict), "payload", f"a {p['role']} input's value is an object naming its worlds", seq)
    ws = v.get("worlds")
    _need(isinstance(ws, list) and bool(ws), "payload", f"a {p['role']} input names at least one world", seq)
    for w in ws + list(v.get("left_out") or []):
        _need(isinstance(w, dict), "payload", f"a world of a {p['role']} input is an object", seq)
        e = _ref(by, w.get("statement"), ("statement",), seq, f"the {p['role']}")
        _need(e["payload"].get("block_kind") == "world", "payload_ref",
              f"the {p['role']} names a {e['payload'].get('block_kind')} statement as a world", seq)
        _need(w["statement"] in ev["reads"], "payload_ref", f"the {p['role']} names {w['statement']} and does not read it", seq)


def _set_statements(e: dict) -> list[str]:
    return [w["statement"] for w in e["payload"]["value"]["worlds"]]


def _cell_worlds(c: dict, by: dict[str, dict]) -> list[str]:
    """The world statements a cell was computed on: a runner cell's world statement; a check's job family's worlds."""
    if c["kind"] == "runner_cell":
        return [r for r in c["reads"] if by[r]["kind"] == "statement" and by[r]["payload"].get("block_kind") == "world"]
    comp = [by[r] for r in c["reads"] if by[r]["kind"] == "compile"]
    js = [by[r] for x in comp for r in x["reads"] if by[r]["kind"] == "job_set"]
    fam = [by[r] for x in js for r in x["reads"] if _role(by[r]) == "job_family"]
    return [w["statement"] for f in fam for w in f["payload"]["value"].get("worlds", [])]


def _separation_bits(ev: dict, by: dict[str, dict], seq: int) -> None:
    """Filed by a script; reads exactly one set and, besides it, only cells, each on a world of that set, every world
    of the set covered; one bool per world of the set."""
    _need(ev["writer"]["as"] == "script", "writer_of_kind", "a separation_bits input is filed by a script", seq)
    rs = _read_kinds(ev, by)
    sets = [r for r in rs if _role(r) == "set_searched"]
    _need(len(sets) == 1, "reads", "a separation_bits input reads exactly one set_searched input", seq)
    cells = [r for r in rs if r is not sets[0]]
    _need(bool(cells), "reads", "a separation_bits input reads the cells its bits are taken from", seq)
    _need(all(c["kind"] in ("runner_cell", "check") for c in cells), "reads",
          "a separation_bits input reads its set and cells, nothing else", seq)
    worlds = _set_statements(sets[0])
    inside, covered = set(worlds), set()
    for c in cells:
        cw = _cell_worlds(c, by)
        _need(len(cw) == 1 and cw[0] in inside, "reads", f"the cell {c['digest']} is not on one world of the set", seq)
        covered.add(cw[0])
    _need(covered == inside, "reads", "a separation_bits input reads a cell on every world of its set", seq)
    v = ev["payload"]["value"]
    _need(isinstance(v, dict) and isinstance(v.get("bits"), list), "payload", "a separation_bits input holds its bits", seq)
    _need(len(v["bits"]) == len(worlds) and all(type(b) is bool for b in v["bits"]), "payload",
          "a separation_bits input holds one bool per world of its set", seq)
    if "set" in v:
        _need(v["set"] == sets[0]["digest"], "payload_ref", "the bits name a set other than the one they read", seq)


def _account_block(ev: dict, by: dict[str, dict], seq: int) -> None:
    """One account's block of a source: reads that source and nothing else; the block's text is in the source's text,
    is one block (no later line starts at the margin) and opens with `account <id>`."""
    v = ev["payload"]["value"]
    _need(isinstance(v, dict) and all(isinstance(v.get(f), str) for f in ("account", "source", "text")), "payload",
          "an account_block names its account, its source and its text", seq)
    _need(ev["reads"] == [v["source"]], "reads", "an account_block reads its source and nothing else", seq)
    src = _ref(by, v["source"], ("source",), seq, "the account_block")
    lines = v["text"].rstrip("\n").split("\n")
    _need(lines[0].split("#")[0].split()[:2] == ["account", v["account"]], "payload",
          f"the account_block's text does not open with `account {v['account']}`", seq)
    body = lines[1:-1] if lines[-1] == "end" else lines[1:]
    _need(all(not x or x[0] in " \t#" for x in body), "payload", "the account_block's text is more than one block", seq)
    _need(v["text"] in src["payload"].get("text", ""), "payload", "the account_block's text is not in its source", seq)


def _is_search_account(e: dict) -> bool:
    return (e["kind"] == "statement" and e["payload"].get("block_kind") == "account") or _role(e) == "account_block"


def _search(ev: dict, by: dict[str, dict], seq: int) -> None:
    """One set, the bits taken over that set, two accounts (account statements or account blocks) and nothing else;
    the payload names them, says it was handed the bits position by position, and finds only worlds of the set at
    positions whose bit is True (all of them, when it says it swept), none admitted."""
    rs, p = _read_kinds(ev, by), ev["payload"]
    sets = [r for r in rs if _role(r) == "set_searched"]
    bits = [r for r in rs if _role(r) == "separation_bits"]
    _need(len(sets) == 1, "reads", "a search reads exactly one set_searched input", seq)
    _need(len(bits) == 1, "reads", "a search reads exactly one separation_bits input", seq)
    st, be = sets[0], bits[0]
    _need(st["digest"] in be["reads"], "reads", "a search reads the set its bits were taken over", seq)
    accs = [r for r in rs if r is not st and r is not be]
    _need(len(accs) == 2 and len({a["digest"] for a in accs}) == 2 and all(_is_search_account(a) for a in accs), "reads",
          "a search reads its set, its bits and two accounts (account statements or account blocks), nothing else", seq)
    _need(p.get("set") == st["digest"] and p.get("bits") == be["digest"], "payload_ref",
          "the search names a set or bits other than those it reads", seq)
    pair = p.get("pair")
    _need(isinstance(pair, list) and sorted(x.get("event") for x in pair if isinstance(x, dict)) ==
          sorted(a["digest"] for a in accs), "payload_ref", "the search's pair is not the two accounts it reads", seq)
    b = be["payload"]["value"]["bits"]
    _need(p.get("handed") == [[i, x] for i, x in enumerate(b)], "payload",
          "what the search says it was handed is not its bits, position by position", seq)
    worlds = _set_statements(st)
    found = p.get("found")
    _need(isinstance(found, list), "payload", "a search lists what it found", seq)
    for f in found:
        _need(isinstance(f, dict) and type(f.get("position")) is int and 0 <= f["position"] < len(worlds), "payload",
              "a found entry names a position of the set", seq)
        _need(b[f["position"]] is True, "payload", f"position {f['position']} is found and its bit is not True", seq)
        _need(f.get("statement") == worlds[f["position"]], "payload_ref",
              f"the found entry at position {f['position']} names a statement other than the set's", seq)
        _need(f.get("admission") is None, "payload", "a search admits nothing (M6b: admission null)", seq)
    if p.get("swept") is True:
        _need([f["position"] for f in found] == [i for i, x in enumerate(b) if x], "payload",
              "a swept search finds every position whose bit is True, in order", seq)


def _found_statement(ev: dict, by: dict[str, dict], seq: int) -> None:
    """A statement written by a search reads that search's event and the set's statement of a world it found."""
    rs, p = _read_kinds(ev, by), ev["payload"]
    sev = [r for r in rs if r["kind"] == "search"]
    _need(len(sev) == 1 and len(rs) == 2, "reads",
          "a statement written by a search reads its search event and the found world's statement", seq)
    _need(p.get("found_by") == sev[0]["digest"], "payload_ref", "found_by is not the search event the statement reads", seq)
    other = next(r for r in rs if r is not sev[0])
    _need(other["kind"] == "statement" and other["digest"] in [f.get("statement") for f in sev[0]["payload"].get("found", [])],
          "reads", "the statement a search writes is a world that search found", seq)
    _need(p.get("content_digest") == other["payload"].get("content_digest"), "content_digest",
          "a found world's statement has the content digest of the set's statement", seq)


# ------------------------------------------------------------------------------------------------ M9: draws

def _role_of(e: dict) -> str | None:
    return e["payload"].get("role") if e["kind"] == "input" else None


def _draw(ev: dict, by: dict[str, dict], seq: int) -> None:
    """M9 (13 specification, 7.2): a draw reads one runner input, one draw design, one seeds input and either one
    world statement or one generator_parameters input, nothing else; it names its side and seed, its runner, and a
    record or a refusal; its seed is one of the seeds input's for its side."""
    rs, p = _read_kinds(ev, by), ev["payload"]
    roles = [_role_of(r) for r in rs]
    for role in ("runner", "draw_design", "seeds"):
        _need(roles.count(role) == 1, "reads", f"a draw reads exactly one {role} input", seq)
    src = [r for r in rs if _role_of(r) not in ("runner", "draw_design", "seeds")]
    _need(len(src) == 1 and (src[0]["kind"] == "statement" or _role_of(src[0]) in ("generator_parameters", "sealed_world")),
          "reads", "a draw reads one world statement, one generator_parameters input or one sealed_world input, and "
          "nothing else", seq)
    for f in ("side", "seed", "runner", "runner_part"):
        _need(f in p, "payload", f"a draw names its {f}", seq)
    _need(("record" in p) != ("refused" in p), "payload", "a draw holds a record or a refusal, not both", seq)
    _need(p["side"] in ("world", "generator"), "payload", f"{p['side']!r} is not a side", seq)
    # fix round 1, ruling 7 (7.2 as amended 2026-12-18): the side is bound to what the draw reads, and the world
    # digest to the statement read (directly, or through the generator parameters)
    if _role_of(src[0]) == "sealed_world":
        # M10 (14 specification, decision 2): a sealed draw is of the world side, names the commitment and no world
        _need(p["side"] == "world", "payload", "a draw of a sealed world is of the world side", seq)
        _need("world" not in p and p.get("sealed") == src[0]["payload"]["value"]["commitment"], "payload_ref",
              "a sealed draw names the commitment it reads, and no world", seq)
        stmt = None
    elif p["side"] == "world":
        _need(src[0]["kind"] == "statement", "reads", "a draw of the world side reads a world statement", seq)
        stmt = src[0]
    else:
        _need(_role_of(src[0]) == "generator_parameters", "reads",
              "a draw of the generator side reads generator_parameters", seq)
        stmt = by[src[0]["reads"][0]]
    if stmt is not None:
        _need(p.get("world") == stmt["payload"].get("content_digest"), "payload_ref",
              "the draw's world is not the content digest of the statement it reads", seq)
    dv = next(r for r in rs if _role_of(r) == "draw_design")["payload"]["value"]
    if "record" in p and not (isinstance(dv, dict) and "broods" not in dv):
        # M10 (14 specification, 4.1): a design may leave out its broods; a draw of such a design holds none
        _need(isinstance(p["record"], dict) and isinstance(p["record"].get("broods"), list) and bool(p["record"]["broods"]),
              "payload", "a draw's record holds its broods", seq)
    seeds = next(r for r in rs if _role_of(r) == "seeds")["payload"]["value"]
    _need(isinstance(seeds, dict) and p["seed"] in seeds.get(p["side"], []), "payload",
          f"seed {p['seed']!r} is not among the seeds input's for the {p['side']} side", seq)
    design = next(r for r in rs if _role_of(r) == "draw_design")
    _need(p.get("design") == design["digest"], "payload_ref", "the draw names a design other than the one it reads", seq)


def _comparison(ev: dict, by: dict[str, dict], seq: int) -> None:
    """M9 (13 specification, 7.2): a comparison reads draws, exactly one summaries input and one tolerance input,
    nothing else; every draw it reads has the same design."""
    rs = _read_kinds(ev, by)
    roles = [_role_of(r) for r in rs]
    _need(roles.count("summaries") == 1, "reads", "a comparison reads exactly one summaries input", seq)
    _need(roles.count("tolerance") == 1, "reads", "a comparison reads exactly one tolerance input", seq)
    draws = [r for r in rs if r["kind"] == "draw"]
    _need(len(draws) + 2 == len(rs) and draws, "reads", "a comparison reads draws, its summaries and its tolerance, nothing else", seq)
    _need(len({d["payload"]["design"] for d in draws}) == 1, "reads", "the draws a comparison reads have one design", seq)
    # fix round 1, ruling 7: two sets of draws (by side and world), and, where one set is the generator's, the
    # tolerance input of that set's world. Two world-side sets (a control against a control) may read any world's
    # tolerance: the record cannot tell which world the two are controls of.
    sets = {(d["payload"]["side"], d["payload"]["world"]) for d in draws}
    _need(len(sets) == 2, "reads", "a comparison reads two sets of draws", seq)
    tol = next(r for r in rs if _role_of(r) == "tolerance")
    gps = [by[d] for d in tol["reads"] if _role_of(by[d]) == "generator_parameters"]
    tw = by[gps[0]["reads"][0]]["payload"].get("content_digest") if len(gps) == 1 else None
    gen_worlds = {w for side, w in sets if side == "generator"}
    if gen_worlds:
        _need(tw in gen_worlds, "reads", "a comparison reads the tolerance input of the generator world it compares", seq)


# ------------------------------------------------------------------------------------------------ M10: sealing

def _opening(ev: dict, by: dict[str, dict], seq: int) -> None:
    """M10 (14 specification, decision 2 (b)): an opening reads exactly one sealed_world input; its payload holds the
    salt, the world file's sha256, the commitment (that of the input it reads) and whether it matches."""
    rs, p = _read_kinds(ev, by), ev["payload"]
    _need(len(rs) == 1 and _role_of(rs[0]) == "sealed_world", "reads", "an opening reads exactly one sealed_world input", seq)
    for f in ("salt", "file_sha256", "commitment", "matches"):
        _need(f in p, "payload", f"an opening names its {f}", seq)
    _need(type(p["matches"]) is bool, "payload", "an opening's matches is true or false", seq)
    _need(p["commitment"] == rs[0]["payload"]["value"]["commitment"], "payload_ref",
          "the opening names a commitment other than the sealed_world input's", seq)


def _sealed_statement(ev: dict, by: dict[str, dict], seq: int) -> None:
    """M10 (decision 2 (c)): a statement with `sealed_by` (the content digest of a sealed_world input) reads an
    opening of an input with that content digest."""
    sb = ev["payload"]["sealed_by"]
    ok = False
    for r in _read_kinds(ev, by):
        if r["kind"] == "opening":
            sw = by[r["reads"][0]]
            ok = ok or sw["payload"].get("content_digest") == sb
    _need(ok, "reads", "a statement sealed_by a sealed_world input reads an opening of it (M10)", seq)
