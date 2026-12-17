"""Replay and vary (section 4 of the M2 specification, with S2 and S3). Replay re-runs recorded checks from the
record and appends a `replay` event; vary appends a `vary` event setting old cells beside new ones. Neither edits
an earlier event. The parser, compilers and runners of a case are handed in by name; each is called only when its
file on disk has the sha256 the record names."""
from __future__ import annotations

import os
from typing import Any, Callable

from .cells import (checker_provenance, context, default_caps, effective, loader_record, run_recorded)
from .derive import no_receipt_of_spec, reads_of
from .record import Record, RecordError, content_digest, file_sha256, sha256

REPLAY_WRITER = {"name": "replay (fable_constructor.replay.replay)", "as": "script"}
VARY_WRITER = {"name": "vary (fable_constructor.replay.vary_event)", "as": "script"}
CHECK_FIELDS = ("status", "conjunct_status", "nc_failed_clause", "counterexample", "details_sha256")
RUNNER_FIELDS = ("verdict", "counts", "failures", "first_failures")


class NotAReplay(RecordError):
    pass


def compared(result: dict, fields=CHECK_FIELDS) -> dict:
    out = {k: result.get(k) for k in fields}
    ce = out.get("counterexample")
    if isinstance(ce, dict):
        out["counterexample"] = {k: ce.get(k) for k in ("kind", "pair", "direction", "y", "z")}
    return out


def diff_fields(a: dict, b: dict) -> list[str]:
    return [k for k in a if a[k] != b.get(k)]


def compare_check(rec_first: dict, rec_rerun: dict | None, new_first: dict, new_rerun: dict | None) -> dict:
    """S2: compared through the effective result; the same is a match with timeouts reported beside it; a
    recorded timeout that replay decides is `timeout resolved`; the reverse `timeout on replay`."""
    old_e, new_e = effective(rec_first, rec_rerun), effective(new_first, new_rerun)
    timeouts = {"recorded": rec_first.get("status") == "timeout", "replay": new_first.get("status") == "timeout"}
    if old_e.get("status") == "timeout" and new_e.get("status") != "timeout":
        outcome, fields = "timeout resolved", ["status"]
    elif new_e.get("status") == "timeout" and old_e.get("status") != "timeout":
        outcome, fields = "timeout on replay", ["status"]
    else:
        fields = diff_fields(compared(old_e), compared(new_e))
        outcome = "same" if not fields else "different"
    return {"outcome": outcome, "fields": fields, "timeouts": timeouts,
            "replayed_sha256": sha256(compared(new_e)),
            "differences": {f: {"recorded": compared(old_e).get(f), "replay": compared(new_e).get(f)} for f in fields}}


def _file_ok(repo: str, ref: dict) -> bool:
    p = os.path.join(repo, ref["file"])
    return os.path.exists(p) and file_sha256(p) == ref["sha256"]


def gate(rec: Record, checker_now: dict) -> None:
    """Section 4.1 (2): the checker is the recorded one and the recorded caps are what passing them gives;
    otherwise the run is refused as a replay."""
    caps_now = default_caps()
    for e in rec.of_kind("check"):
        p = e["payload"]
        if p["checker"] != checker_now:
            raise NotAReplay("not_a_replay", f"the checker is {checker_now}, the record's is {p['checker']}", e["seq"])
        caps = p["call"]["caps"]
        if caps["source"] == "checker_default" and caps["values"] != caps_now:
            raise NotAReplay("not_a_replay", "the checker's default caps are not the recorded values", e["seq"])


def replay(rec: Record, repo: str, parsers: dict[str, Callable[[str], str]] | None = None,
           recompilers: dict[str, Callable[[dict], dict]] | None = None,
           runners: dict[str, Callable[[dict], dict]] | None = None,
           derive: Callable[[dict[str, dict]], dict[str, dict]] | None = None,
           checker_now: dict | None = None, only: Callable[[dict], bool] | None = None) -> tuple[dict, dict]:
    """Replay the record (section 4.1). Returns the replay event and the replayed results by event digest.
    `only` selects the events replayed (all by default). `derive` maps effective results by check digest to
    derived values {name: {key: value}}, computed from the recorded and from the replayed cells and compared."""
    parsers, recompilers, runners = parsers or {}, recompilers or {}, runners or {}
    checker_now = checker_now if checker_now is not None else checker_provenance(repo)
    gate(rec, checker_now)
    sel = [e for e in list(rec.events) if (only is None or only(e))]
    out: dict[str, list] = {"statements": [], "compiles": [], "checks": [], "runner_cells": [], "derived": []}
    results: dict[str, dict] = {}
    for e in sel:
        p = e["payload"]
        if e["kind"] == "statement":
            ref = p["parser"]
            if ref["name"] in parsers and _file_ok(repo, ref):
                got = parsers[ref["name"]](p["text"])
                out["statements"].append({"event": e["digest"], "outcome": "same" if got == p["content_digest"] else "different"})
            else:
                out["statements"].append({"event": e["digest"], "outcome": "other version"})
        elif e["kind"] == "compile":
            ref = p["compiler"]
            row: dict[str, Any] = {"event": e["digest"]}
            if not _file_ok(repo, ref):
                row["outcome"] = "other version"
            elif ref["name"] not in recompilers:
                row["outcome"] = "not recompiled"
            else:
                spec = recompilers[ref["name"]](p["args"])
                lr = loader_record(spec)
                same_spec = content_digest("spec", spec) == p["spec_content_digest"]
                same_lr = sha256(lr) == sha256(p["loader_record"])
                nr_old = no_receipt_of_spec(p["spec"], p["update_component"])
                nr_new = no_receipt_of_spec(spec, p["update_component"])
                row["outcome"] = "same" if (same_spec and same_lr) else "different"
                row["fields"] = [f for f, ok in (("spec", same_spec), ("loader_record", same_lr)) if not ok]
                out["derived"].append({"name": "no_receipt", "event": e["digest"],
                                       "outcome": "same" if nr_old == nr_new else "different",
                                       "recorded": nr_old, "replay": nr_new})
            out["compiles"].append(row)
        elif e["kind"] == "check":
            src = rec.get(e["reads"][0])
            first, rerun = run_recorded(rec, p["call"], src)
            results[e["digest"]] = {"result": first, "rerun": rerun}
            out["checks"].append({"event": e["digest"], **compare_check(p["result"], p["rerun"], first, rerun)})
        elif e["kind"] == "runner_cell":
            ref = p["runner"]
            if ref["name"] in runners and _file_ok(repo, ref):
                got = runners[ref["name"]](p["args"])
                a, b = compared(p, RUNNER_FIELDS), compared(got, RUNNER_FIELDS)
                f = diff_fields(a, b)
                results[e["digest"]] = got
                out["runner_cells"].append({"event": e["digest"], "outcome": "same" if not f else "different",
                                            "fields": f, "replayed_sha256": sha256(b)})
            else:
                out["runner_cells"].append({"event": e["digest"], "outcome": "other version"})
    if derive is not None:
        old = {d: effective(rec.get(d)["payload"]["result"], rec.get(d)["payload"]["rerun"]) for d in results
               if rec.get(d)["kind"] == "check"}
        new = {d: effective(r["result"], r["rerun"]) for d, r in results.items() if rec.get(d)["kind"] == "check"}
        dold, dnew = derive(old), derive(new)
        for name in sorted(set(dold) | set(dnew)):
            for key in sorted(set(dold.get(name, {})) | set(dnew.get(name, {}))):
                a, b = dold.get(name, {}).get(key), dnew.get(name, {}).get(key)
                out["derived"].append({"name": name, "key": key, "outcome": "same" if a == b else "different",
                                       **({} if a == b else {"recorded": a, "replay": b})})
    rows = [r for v in out.values() for r in v]
    summary = {k: sum(1 for r in rows if r["outcome"] == k) for k in sorted({r["outcome"] for r in rows})}
    payload = {"checker": checker_now, "context": context(), "summary": summary,
               "is_replay": not any(r["outcome"] == "other version" for r in rows), **out}
    reads = sorted({e["digest"] for e in sel if e["kind"] in ("statement", "compile", "check", "runner_cell")},
                   key=lambda d: rec.get(d)["seq"])
    ev = rec.append("replay", REPLAY_WRITER, payload, reads=reads)
    return ev, results


# ------------------------------------------------------------------------------------------------ vary

def vary_event(rec: Record, old_input: dict, new_input: dict, old_checks: list[dict], new_checks: list[dict],
               key: Callable[[dict], tuple]) -> dict:
    """Section 4.2 and S3: name the input changed (old and new event digests and content digests) and list, for
    each key (variant, job by world content digest, run, bound setting), the old cell and the new, whether they
    differ, and whether they were computed on different targets. No earlier event is touched."""
    old = {key(c): c for c in old_checks}
    new = {key(c): c for c in new_checks}
    pairs = []
    for k in sorted(set(old) | set(new), key=lambda t: tuple(str(x) for x in t)):
        o, n = old.get(k), new.get(k)
        row: dict[str, Any] = {"key": list(k), "old": o["digest"] if o else None, "new": n["digest"] if n else None}
        if o and n:
            to = reads_of(rec, o, "compile")[0]["payload"]["target_content_digest"]
            tn = reads_of(rec, n, "compile")[0]["payload"]["target_content_digest"]
            row["label"] = "different targets" if to != tn else "same target"
            a = compared(effective(o["payload"]["result"], o["payload"]["rerun"]))
            b = compared(effective(n["payload"]["result"], n["payload"]["rerun"]))
            row["fields"] = diff_fields(a, b)
            row["differ"] = bool(row["fields"])
        pairs.append(row)
    payload = {"changed": {"role": new_input["payload"]["role"],
                           "old": {"event": old_input["digest"], "content_digest": content_digest("input", old_input["payload"])},
                           "new": {"event": new_input["digest"], "content_digest": content_digest("input", new_input["payload"])}},
               "pairs": pairs}
    reads = [old_input["digest"], new_input["digest"]] + [c["digest"] for c in old_checks + new_checks]
    return rec.append("vary", VARY_WRITER, payload, reads=reads)
