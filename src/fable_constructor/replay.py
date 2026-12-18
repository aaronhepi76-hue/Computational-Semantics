"""Replay and vary (section 4 of the M2 specification, with S2 and S3). Replay re-runs recorded checks from the
record and appends a `replay` event; vary appends a `vary` event setting old cells beside new ones. Neither edits
an earlier event. The parser, compilers and runners of a case are handed in by name; each is called only when its
file on disk has the sha256 the record names."""
from __future__ import annotations

import os
from typing import Any, Callable

from .cells import checker_provenance, context, default_caps, effective, loader_record, run_recorded
from .derive import no_receipt_of_spec, reads_of
from .record import Record, RecordError, content_digest, file_sha256, sha256, statement_digest

REPLAY_WRITER = {"name": "replay (fable_constructor.replay.replay)", "as": "script"}
VARY_WRITER = {"name": "vary (fable_constructor.replay.vary_event)", "as": "script"}
# Ruling 2: every field a cell carries is compared; these are left out, by name, with the reason.
CHECK_LEFT_OUT = {"secs": "wall-clock time of the call: context, not a result"}
# A runner cell's payload holds the runner's result beside what the filer says about the cell; every key that is not
# one of these is the runner's and is compared (so a runner that returns a new field has it compared).
RUNNER_CELL_META = ("part", "key", "account", "claim", "world", "runner", "runner_part", "args")
# A draw's world is compared (audit 17, lead 90; the 15 specification, section 10): it is what the draw was drawn from.
DRAW_META = tuple(k for k in RUNNER_CELL_META if k != "world")
RUNNER_LEFT_OUT = {"secs": "wall-clock time: context, not a result"}
# R6 (the 15 specification, 4.6): every payload key of a row's event that replay does not compare is named, with its
# reason. Keys not listed here are named with the default reason of their kind.
KEY_REASONS = {
    "statements": {"parser": "names the parser run; its files' sha256 are checked, not compared",
                   "_": "filed beside the statement by its writer, not produced by the parser"},
    "compiles": {"compiler": "names the compiler run; its files' sha256 are checked, not compared",
                 "args": "what the recompiler is called with, not its result",
                 "target_content_digest": "a digest of part of the spec, which is compared",
                 "question_content_digest": "a digest of part of the spec, which is compared",
                 "transport_content_digest": "a digest of part of the loader record, which is compared",
                 "update_component": "passed as filed to both sides of the no_receipt derivation; not recomputed "
                                     "from what the compile reads, so not compared",
                 "_": "filed beside the compile, not produced by the compiler"},
    "checks": {"result.secs": CHECK_LEFT_OUT["secs"], "call": "what the checker is called with, not its result",
               "checker": "the checker's provenance, gated before replay (4.1 (2)), not compared",
               "context": "the machine the cell ran on: context, not a result",
               "_": "filed beside the check by the filer, not produced by the checker"},
    "runner_cells": {"secs": RUNNER_LEFT_OUT["secs"], "_": "filed beside the runner's result by the filer"},
    "draws": {"secs": RUNNER_LEFT_OUT["secs"], "_": "filed beside the runner's result by the filer"},
}
ROW_KEYS = {"statement": "statements", "compile": "compiles", "check": "checks", "runner_cell": "runner_cells",
            "draw": "draws"}


class NotAReplay(RecordError):
    pass


def compared(result: dict, left_out: dict = CHECK_LEFT_OUT) -> dict:
    """The fields of a result that are compared: all but those left out by name."""
    return {k: v for k, v in result.items() if k not in left_out}


def diff_fields(a: dict, b: dict) -> list[str]:
    """The keys on which two results differ; a key held by one and not the other differs, even where the other's
    value would read as null (audit 17, lead 41)."""
    return sorted(k for k in set(a) | set(b) if (k in a) != (k in b) or a.get(k) != b.get(k))


def runner_result(payload: dict, meta: tuple = RUNNER_CELL_META) -> dict:
    return {k: v for k, v in payload.items() if k not in meta and k not in RUNNER_LEFT_OUT}


def left_out_of(rows: dict[str, list], rec: Record) -> dict:
    """R6: for each kind of row, every payload key of the rows' events that is not compared, with its reason."""
    from .schema import compared_keys
    out: dict[str, dict] = {}
    for kind, key in ROW_KEYS.items():
        reasons = KEY_REASONS[key]
        named: dict[str, str] = {}
        if key == "checks":
            named["result.secs"] = reasons["result.secs"]
        for r in rows.get(key, []):
            e = rec.get(r["event"])
            meta = DRAW_META if kind == "draw" else RUNNER_CELL_META
            for k in sorted(set(e["payload"]) - compared_keys(e, meta)):
                named[k] = reasons.get(k, reasons["_"])
        out[key] = dict(sorted(named.items()))
    return out


def draw_fields_differing(a: dict, b: dict) -> list[str]:
    """M9 (13 specification, 7.3; stage 2 ruling 3): a draw's fields compared exactly, except that where the recorded
    draw names `years_abs` (the generator side, whose series depends on the Python version through the builtin
    `sum`) the years are compared share by share within it."""
    tol = a.get("years_abs")
    if tol is None:
        return diff_fields(a, b)
    out = diff_fields({k: v for k, v in a.items() if k not in ("record", "python")},
                      {k: v for k, v in b.items() if k not in ("record", "python")})
    ra, rb = a.get("record") or {}, b.get("record") or {}
    out += [f"record.{k}" for k in sorted(set(ra) | set(rb)) if k != "years" and ra.get(k) != rb.get(k)]
    ya, yb = ra.get("years"), rb.get("years")
    if ya is not None or yb is not None:
        same = (isinstance(ya, list) and isinstance(yb, list) and len(ya) == len(yb) and all(
            set(x) == set(y) and all(abs(x[k] - y[k]) <= float(tol) for k in x) for x, y in zip(ya, yb)))
        if not same:
            out.append("record.years")
    return sorted(out)


def sealed_unopened(rec: Record, e: dict) -> bool:
    """M10: the draw reads a sealed_world input and the record holds no opening of that input."""
    sealed = [d for d in e["reads"] if rec.get(d)["kind"] == "input" and rec.get(d)["payload"].get("role") == "sealed_world"]
    if not sealed:
        return False
    return not any(o["reads"] == [sealed[0]] for o in rec.of_kind("opening"))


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
        # a re-run filed beside a settled first call is not what replaying the call gives (the review's 1.4); a
        # timed-out call's re-run is compared through the effective result, as S2 has it
        if rec_rerun is not None and rec_first.get("status") != "timeout":
            fields = sorted(set(fields) | {"rerun"})
        outcome = "same" if not fields else "different"
    return {"outcome": outcome, "fields": fields, "timeouts": timeouts,
            "replayed_sha256": sha256(compared(new_e)),
            "differences": {f: {"recorded": compared(old_e).get(f), "replay": compared(new_e).get(f)} for f in fields}}


def files_differing(repo: str, ref: dict) -> list[str]:
    """Ruling 1: the code file a ref names and every data file it lists (`data_files`), checked against the
    sha256 the record holds. Returns the files that differ or are missing."""
    out = []
    for f in [{"file": ref["file"], "sha256": ref["sha256"]}, *ref.get("data_files", [])]:
        path = os.path.join(repo, f["file"])
        if not os.path.exists(path) or file_sha256(path) != f["sha256"]:
            out.append(f["file"])
    return out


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
           recompilers: dict[str, Callable[[dict, Record, dict], dict]] | None = None,
           runners: dict[str, Callable[[dict, Record, dict], dict]] | None = None,
           derive: Callable[[dict[str, dict]], dict[str, dict]] | None = None,
           checker_now: dict | None = None, only: Callable[[dict], bool] | None = None,
           left_out_kinds: dict[str, str] | None = None) -> tuple[dict, dict]:
    """Replay the record (section 4.1). Returns the replay event and the replayed results by event digest.
    A recompiler or runner is called as fn(args, record, event): it takes what it uses from the record, and every
    file it reads from disk is listed in its ref and checked first. `only` selects the events replayed (all by
    default). `derive` maps effective results by check digest to derived values {name: {key: value}}, computed
    from the recorded and from the replayed cells and compared. `left_out_kinds` gives, for each kind of row whose
    events `only` leaves out (statements, compiles, checks, runner_cells, draws), the reason it is left out (R1 of
    the 15 specification); the record refuses a replay that leaves a kind out without one."""
    parsers, recompilers, runners = parsers or {}, recompilers or {}, runners or {}
    checker_now = checker_now if checker_now is not None else checker_provenance(repo)
    gate(rec, checker_now)
    sel = [e for e in list(rec.events) if (only is None or only(e))]
    out: dict[str, list] = {"statements": [], "compiles": [], "checks": [], "runner_cells": [], "draws": [], "derived": []}
    results: dict[str, dict] = {}
    for e in sel:
        p = e["payload"]
        if e["kind"] == "statement":
            ref = p["parser"]
            bad = files_differing(repo, ref) if ref.get("file") else ["(no parser file)"]
            if bad:
                out["statements"].append({"event": e["digest"], "outcome": "other version", "files": bad})
            elif ref["name"] not in parsers:
                out["statements"].append({"event": e["digest"], "outcome": "not recompiled"})
            else:
                got = parsers[ref["name"]](p["text"])
                # ruling 1: the stored content is digested again too, since the derived states read it
                fields = [f for f, ok in (("text", got == p["content_digest"]),
                                          ("content", statement_digest(p["block_kind"], p["content"]) == p["content_digest"]))
                          if not ok]
                out["statements"].append({"event": e["digest"], "outcome": "different" if fields else "same", "fields": fields,
                                          "replayed_sha256": sha256({"content_digest": got})})
        elif e["kind"] == "compile":
            ref = p["compiler"]
            row: dict[str, Any] = {"event": e["digest"]}
            bad = files_differing(repo, ref)
            if bad:
                row.update(outcome="other version", files=bad)
            elif ref["name"] not in recompilers:
                row["outcome"] = "not recompiled"
            else:
                spec = recompilers[ref["name"]](p["args"], rec, e)
                lr = loader_record(spec)
                same_spec = content_digest("spec", spec) == p["spec_content_digest"]
                same_lr = sha256(lr) == sha256(p["loader_record"])
                stored_ok = content_digest("spec", p["spec"]) == p["spec_content_digest"]   # ruling 1: what the check runs
                nr_old = no_receipt_of_spec(p["spec"], p["update_component"])
                nr_new = no_receipt_of_spec(spec, p["update_component"])
                row["fields"] = [f for f, ok in (("spec", same_spec), ("loader_record", same_lr), ("stored_spec", stored_ok))
                                 if not ok]
                row["outcome"] = "different" if row["fields"] else "same"
                row["replayed_sha256"] = sha256({"spec": content_digest("spec", spec), "loader_record": sha256(lr)})
                out["derived"].append({"name": "no_receipt", "event": e["digest"],
                                       "outcome": "same" if nr_old == nr_new else "different",
                                       "recorded": nr_old, "replay": nr_new})
            out["compiles"].append(row)
        elif e["kind"] == "check":
            src = rec.get(e["reads"][0])
            first, rerun = run_recorded(rec, p["call"], src)
            results[e["digest"]] = {"result": first, "rerun": rerun}
            out["checks"].append({"event": e["digest"], **compare_check(p["result"], p["rerun"], first, rerun)})
        elif e["kind"] in ("runner_cell", "draw"):
            # M9 (13 specification, decision 2): a draw is replayed as a runner cell is, listed under `draws`
            key = "runner_cells" if e["kind"] == "runner_cell" else "draws"
            ref = p["runner"]
            bad = files_differing(repo, ref)
            if e["kind"] == "draw" and sealed_unopened(rec, e):
                # M10 (14 specification, decision 2): a draw of a sealed world is not replayed before its opening
                out[key].append({"event": e["digest"], "outcome": "sealed, not replayed"})
            elif bad:
                out[key].append({"event": e["digest"], "outcome": "other version", "files": bad})
            elif ref["name"] not in runners:
                out[key].append({"event": e["digest"], "outcome": "not recompiled"})
            else:
                got = runners[ref["name"]](p["args"], rec, e)
                meta = RUNNER_CELL_META if e["kind"] == "runner_cell" else DRAW_META
                a, b = runner_result(p, meta), runner_result(got, meta)
                f = diff_fields(a, b) if e["kind"] == "runner_cell" else draw_fields_differing(a, b)
                results[e["digest"]] = got
                out[key].append({"event": e["digest"], "outcome": "same" if not f else "different",
                                 "fields": f, "replayed_sha256": sha256(b)})
    if derive is not None:
        old = {d: effective(rec.get(d)["payload"]["result"], rec.get(d)["payload"]["rerun"]) for d in results
               if rec.get(d)["kind"] == "check"}
        new = {d: effective(r["result"], r["rerun"]) for d, r in results.items() if rec.get(d)["kind"] == "check"}
        dold, dnew = derive(old), derive(new)
        for name in sorted(set(dold) | set(dnew)):
            for key in sorted(set(dold.get(name, {})) | set(dnew.get(name, {}))):
                a, b = dold.get(name, {}).get(key), dnew.get(name, {}).get(key)
                out["derived"].append({"name": name, "key": key, "outcome": "same" if a == b else "different",
                                       "recorded": a, "replay": b})
    rows = [r for v in out.values() for r in v]
    summary = {k: sum(1 for r in rows if r["outcome"] == k) for k in sorted({r["outcome"] for r in rows})}
    left_out = left_out_of(out, rec)
    kinds = {}
    for kind, key in ROW_KEYS.items():
        have = {r["event"] for r in out[key]}
        if any(e["digest"] not in have for e in rec.of_kind(kind)):
            kinds[key] = (left_out_kinds or {}).get(key)
    if kinds:
        left_out["kinds"] = kinds
    # R4: a replay is one where every kind is covered and every row was re-run with the recorded files and code
    payload = {"checker": checker_now, "context": context(), "summary": summary, "left_out": left_out,
               "is_replay": not kinds and not any(r["outcome"] in ("other version", "not recompiled") for r in rows),
               **out}
    reads = sorted({e["digest"] for e in sel if e["kind"] in ("statement", "compile", "check", "runner_cell", "draw")},
                   key=lambda d: rec.get(d)["seq"])
    ev = rec.append("replay", REPLAY_WRITER, payload, reads=reads)
    return ev, results


# ------------------------------------------------------------------------------------------------ vary

def vary_event(rec: Record, old_input: dict, new_input: dict, old_checks: list[dict], new_checks: list[dict],
               key: Callable[[dict], tuple], supporting: dict[str, list[dict]] | None = None) -> dict:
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
                           "old": {"event": old_input["digest"], "content_digest": old_input["payload"]["content_digest"]},
                           "new": {"event": new_input["digest"], "content_digest": new_input["payload"]["content_digest"]}},
               "pairs": pairs,
               "supporting": {k: [c["digest"] for c in v] for k, v in (supporting or {}).items()}}
    sup = [c["digest"] for v in (supporting or {}).values() for c in v]
    reads = list(dict.fromkeys([old_input["digest"], new_input["digest"]] + [c["digest"] for c in old_checks + new_checks] + sup))
    return rec.append("vary", VARY_WRITER, payload, reads=reads)
