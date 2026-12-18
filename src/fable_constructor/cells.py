"""Checker cells: the loader record of a compiled spec (S7), the checker's provenance and call (section 3.3), a
check run from a spec stored in a compile event or from built IR stored in an input (decision 17), read as M1
reads it, and a timed-out call re-run once (S2). From the M2 specification
(05_m2_language_and_record_specification.md)."""
from __future__ import annotations

import dataclasses
import hashlib
import importlib.metadata
import json
import os
import platform
import subprocess
import time
from typing import Any

from fable_harness.ir import CandidateAccountIR, OrganizationIR, QuestionIR, load_compact_spec
from fable_harness.kernel import KernelResourceCaps, check_account

from .record import Record, RecordError, content_digest

VERSION_KEYS = ("python", "z3-solver", "clingo", "pydantic")
BUILT_IR_CLASSES = {"OrganizationIR": OrganizationIR, "QuestionIR": QuestionIR, "CandidateAccountIR": CandidateAccountIR}


# ------------------------------------------------------------------------------------------------ the loader (S7)

def _has(d: dict, key: str) -> bool:
    return isinstance(d, dict) and key in d


def loader_record(spec: dict) -> dict:
    """Load the spec as the checker's caller does and write down what the loader built (canonical JSON) and, by
    path, every value it filled that the spec did not state (S7's table). Calls no checker."""
    b = load_compact_spec(json.loads(json.dumps(spec)))
    cand = b.candidate.model_dump(mode="json")
    loaded = {"target_org": b.target_org.model_dump(mode="json"), "question": b.question.model_dump(mode="json"),
              "candidate": cand, "indices": b.indices.model_dump(mode="json")}
    c, q, t = spec["candidate"], spec["question"], spec["candidate"]["transport"]
    filled: dict[str, Any] = {}

    def fill(path: str, stated: bool, value: Any) -> None:
        if not stated:
            filled[path] = value

    for side, org, dumped in (("target_org", spec["target_org"], loaded["target_org"]),
                              ("model_org", c["model_org"], cand["model_org"])):
        fill(f"{side}.boundaries", _has(org, "boundaries"), dumped["boundaries"])
        fill(f"{side}.compose_table", _has(org, "compose_table"), dumped["compose_table"])
    for k in ("org_handle", "baseline_boundary", "obligations_O", "inferred_respect", "contract_provenance",
              "cfs_semantics_mode"):
        fill(f"question.{k}", _has(q, k), loaded["question"][k])
    fill("question.contract_pairs.boundary", all(not isinstance(x, str) for x in q.get("contract_pairs", [])),
         loaded["question"]["contract_pairs"])
    for k in ("question_handle", "subnetwork_background", "assembly_background", "boundary_ans_ports_e",
              "author_boundary_tag", "restatement_judgment", "candidate_id", "cfs_semantics_mode"):
        fill(f"candidate.{k}", _has(c, k), cand[k])
    fill("transport.sigma", _has(t, "sigma"), cand["transport"]["sigma"])
    fill("transport.transport_id", _has(t, "transport_id"), cand["transport"]["transport_id"])
    if "glossary" in t:
        fill("transport.direction", _has(t, "direction"), "obf_to_canon")
    fill("indices", _has(spec, "indices"), loaded["indices"])
    if q.get("auto_exclude_other_edits"):
        filled["question.scope_exclusions(automatic)"] = loaded["question"]["scope_exclusions"]
    return {"loaded": loaded, "loader_filled": filled}


# ------------------------------------------------------------------------------------------------ provenance

def checker_provenance(repo: str) -> dict:
    """The commit of the last change to src/fable_harness, whether that path's tree is clean, and the versions as
    a mapping with the keys python, z3-solver, clingo, pydantic (section 3.3)."""
    commit = subprocess.run(["git", "-C", repo, "log", "-1", "--format=%H", "--", "src/fable_harness"],
                            capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "-C", repo, "status", "--porcelain", "--", "src/fable_harness"],
                           capture_output=True, text=True).stdout.strip()
    versions = {"python": platform.python_version()}
    for pkg in VERSION_KEYS[1:]:
        try:
            versions[pkg] = importlib.metadata.version(pkg)
        except importlib.metadata.PackageNotFoundError:
            versions[pkg] = None
    return {"commit": commit, "tree_clean": not dirty, "versions": versions}


def versions_string(versions: dict) -> str:
    """The ReplayLogEntry form of the versions, in the order section 3.3 states."""
    return ";".join(f"{k}={versions.get(k)}" for k in VERSION_KEYS)


def default_caps() -> dict:
    return dataclasses.asdict(KernelResourceCaps())


def context() -> dict:
    """Context, not identity (section 3.3): the machine, and FABLE_SLA_SCALE where set."""
    return {"machine": {"platform": platform.platform(), "processor": platform.processor() or platform.machine()},
            "FABLE_SLA_SCALE": os.environ.get("FABLE_SLA_SCALE")}


def call_record(indices: dict | None, indices_passed: bool, caps: dict | None = None, mode_argument: str | None = None) -> dict:
    """Every argument passed to check_account beyond the four objects (section 3.3). Caps not passed are recorded
    as the values of KernelResourceCaps() at the recorded commit, marked as the checker's default."""
    return {"mode_argument": mode_argument,
            "caps": {"passed": caps is not None, "values": caps if caps is not None else default_caps(),
                     "source": "passed" if caps is not None else "checker_default"},
            "indices_passed": indices_passed, "indices": indices if indices_passed else None,
            "ledger_passed": False, "new_ledger_entry_passed": False,
            "require_scope_exclusions": True, "relabelling_edits": [], "enforce_respect": False,
            "claim_name": "check_account"}


# ------------------------------------------------------------------------------------------------ reading a verdict

def _frac(z: dict) -> str:
    val = z.get("value")
    return f"{val['num']}/{val['den']}" if isinstance(val, dict) and "num" in val else str(val)


def read_verdict(v) -> dict:
    """What the checker returned, as M1 records it (M1 specification, decisions 3, 8 and 16): the status, every
    conjunct status and nc_failed_clause from the details, the envelope's counterexample with both witness
    sides, and the sha256 of details_json."""
    d = json.loads(v.details_json) if v.details_json else {}
    ce = None
    if v.counterexample is not None:
        raw = v.counterexample.model_dump(mode="json")
        ce = {"kind": type(v.counterexample).__name__, "pair": raw.get("edit_id"), "direction": raw.get("direction"),
              "y": {z["port_id"]: _frac(z) for z in (raw.get("y_witness") or [])},
              "z": {z["port_id"]: _frac(z) for z in (raw.get("z_witness") or [])}}
        if ce["kind"] != "F1Counterexample":
            ce["pair"] = None
            ce["raw"] = raw
    return {"status": v.status, "conjunct_status": d.get("conjunct_status"),
            "nc_failed_clause": d.get("nc_failed_clause"), "nv_defect_kind": d.get("nv_defect_kind"),
            "unsettled_reasons": list(getattr(v, "unsettled_reasons", []) or []), "counterexample": ce,
            "details_sha256": hashlib.sha256((v.details_json or "").encode("utf-8")).hexdigest()}


def _timed(call) -> dict:
    t0 = time.time()
    try:
        r = call()
    except Exception as e:  # recorded, not hidden
        r = {"status": "error", "error": f"{type(e).__name__}: {e}"[:500]}
    r["secs"] = round(time.time() - t0, 3)
    return r


def with_rerun(call) -> tuple[dict, dict | None]:
    """S2: a call that returns `timeout` is re-run once; both results are kept."""
    first = _timed(call)
    return first, (_timed(call) if first.get("status") == "timeout" else None)


def effective(result: dict, rerun: dict | None) -> dict:
    """S2: a cell is read through its re-run where the first call timed out."""
    return rerun if (result.get("status") == "timeout" and rerun is not None) else result


# ------------------------------------------------------------------------------------------------ running a check

def _call_kwargs(call: dict) -> dict[str, Any]:
    """The recorded call, passed as recorded (ruling 1): the keyword arguments beside the four objects."""
    kw: dict[str, Any] = {"require_scope_exclusions": call["require_scope_exclusions"],
                          "relabelling_edits": list(call["relabelling_edits"]), "enforce_respect": call["enforce_respect"]}
    if call.get("claim_name") is not None:
        kw["claim_name"] = call["claim_name"]
    if call["caps"]["passed"]:
        kw["caps"] = KernelResourceCaps(**call["caps"]["values"])
    if call["mode_argument"] is not None:
        kw["cfs_semantics_mode"] = call["mode_argument"]
    if call["ledger_passed"] or call["new_ledger_entry_passed"]:
        raise RecordError("call_not_replayable", "a ledger was passed; the record does not store one")
    return kw


def _run_spec(spec: dict, call: dict) -> dict:
    b = load_compact_spec(json.loads(json.dumps(spec)))
    kw = _call_kwargs(call)
    if call["indices_passed"]:
        # the indices are the loader's for this spec; they must be the recorded ones
        if b.indices.model_dump(mode="json") != call["indices"]:
            raise RecordError("indices_differ", "the loader's indices for the stored spec are not the recorded ones")
        kw["indices"] = b.indices
    return read_verdict(check_account(b.target_org, b.candidate.model_org, b.question, b.candidate, **kw))


def rebuild_built_ir(value: dict) -> dict:
    """Decision 17: the objects of a built_ir input, rebuilt with model_validate by their class names."""
    return {k: BUILT_IR_CLASSES[o["class"]].model_validate(o["object"]) for k, o in value["objects"].items()}


def _run_built_ir(value: dict, call: dict) -> dict:
    o = rebuild_built_ir(value)
    kw = _call_kwargs(call)
    if call["indices_passed"]:
        raise RecordError("call_not_replayable", "indices passed with built IR are not stored")
    return read_verdict(check_account(o["target"], o["model"], o["question"], o["candidate"], **kw))


def run_recorded(rec: Record, check_payload_call: dict, source: dict) -> tuple[dict, dict | None]:
    """Run a check from what the record stores: the spec of a compile event, or a built_ir input. The stored
    object is digested again before it is used and refused if it no longer has its recorded digest (ruling 1)."""
    p = source["payload"]
    # audit 17, leads 34 and 35: a call that cannot be repeated from the record is refused here, before the timed
    # call, so that it is never filed (or replayed) as an error cell
    _call_kwargs(check_payload_call)
    if source["kind"] == "compile":
        if content_digest("spec", p["spec"]) != p["spec_content_digest"]:
            raise RecordError("content_digest", "the stored spec no longer has its recorded digest", source["seq"])
        if check_payload_call["indices_passed"]:
            if load_compact_spec(json.loads(json.dumps(p["spec"]))).indices.model_dump(mode="json") != \
                    check_payload_call["indices"]:
                raise RecordError("indices_differ", "the loader's indices for the stored spec are not the recorded ones")
        return with_rerun(lambda: _run_spec(p["spec"], check_payload_call))
    if check_payload_call["indices_passed"]:
        raise RecordError("call_not_replayable", "indices passed with built IR are not stored")
    if content_digest("input", {"role": p["role"], "value": p["value"]}) != p.get("content_digest"):
        raise RecordError("content_digest", "the stored built IR no longer has its recorded digest", source["seq"])
    return with_rerun(lambda: _run_built_ir(p["value"], check_payload_call))


def built_ir_value(objects: dict[str, Any]) -> dict:
    """The value of a built_ir input: each object as model_dump(mode='json') with its class name."""
    return {"objects": {k: {"class": type(o).__name__, "object": o.model_dump(mode="json")} for k, o in objects.items()}}


# ------------------------------------------------------------------------------------------------ filing

COMPILER_WRITER = {"name": "the compile (fable_constructor.cells.file_compile, calling the named compiler)", "as": "script"}
CHECKER_WRITER = {"name": "the checker (fable_harness.kernel.check_account, called by fable_constructor)", "as": "checker"}


def file_compile(rec: Record, spec: dict, compiler: dict, args: dict, reads: list[str],
                 update_component: dict | None = None, meta: dict | None = None) -> dict:
    """A compile event: one cell's spec as passed to the loader, the compiler (name, file, sha256) and the
    arguments it was called with, the loader record, and the content digests of spec, target and transport."""
    lr = loader_record(spec)
    payload = {"spec": spec, "compiler": compiler, "args": args, "loader_record": lr,
               "spec_content_digest": content_digest("spec", spec),
               "target_content_digest": content_digest("target", spec["target_org"]),
               "question_content_digest": content_digest("question", spec["question"]),
               "transport_content_digest": content_digest("transport", lr["loaded"]["candidate"]["transport"]),
               "update_component": update_component, "meta": meta}
    return rec.append("compile", COMPILER_WRITER, payload, reads=reads)


def file_check(rec: Record, source: dict, call: dict, checker: dict, reads_extra: list[str] = (),
               judgment: dict | None = None, form: str | None = None, label: dict | None = None) -> dict:
    """Run a check from `source` (a compile event or a built_ir input) and file it (section 3.3)."""
    first, rerun = run_recorded(rec, call, source)
    payload = {"form": form, "label": label, "result": first, "rerun": rerun, "call": call, "checker": checker,
               "judgment": judgment, "context": context()}
    return rec.append("check", CHECKER_WRITER, payload, reads=[source["digest"], *reads_extra])
