"""The checker of record schema 1 (the 15 specification, section 6): every property over a whole log, every break
reported, not only the first.

    python -m fable_constructor.logcheck LOG [--head FILE | --head-json '{"seq": .., "digest": ..}']
        [--prior LOG ...] [--known FILE] [--repo PATH] [--text]

A log is a plain file or an `.xz` file. Its head is the file beside it (`<log>.head`, the `.xz` stripped), or one
handed in. `--prior` hands in a log a `prior_record` input names (L7), checked with its own known breaks where
`--known` lists them. `--known` is a breaks-on-file list (`breaks_on_file.json`): the log conforms when its breaks
are exactly those listed for it. Exit 0 when the log conforms, 1 when not, 2 when it cannot be opened.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import lzma
import os
import sys
from typing import Any

from . import schema as S

CHECKER_FILE = os.path.abspath(__file__)


def _open(path: str):
    """Binary: a line that is not ASCII is an L1 break, not an error out of the reader."""
    return lzma.open(path, "rb") if path.endswith(".xz") else open(path, "rb")


def file_sha256(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def head_path(path: str) -> str:
    return (path[:-3] if path.endswith(".xz") else path) + ".head"


def check_log(path: str, head: dict | None = None, priors: dict[str, dict] | None = None,
              known: dict | None = None, repo: str | None = None) -> dict:
    """The report of section 6.2 for the log at `path`. `priors` maps the name or path of a handed-in log to its
    report (check_log's own output, with its `_state`); a prior_record names it when its `file` is that name or a
    tail of it (schema.names_log), and a prior_record naming none of the logs handed in is an L7 break; `known` is the breaks-on-file entry for this
    log ({"breaks": [{property, seq}, ...]}) or None."""
    priors = priors or {}
    st = S.State(others={k: v["_state"] for k, v in priors.items()})
    breaks: list[dict] = []
    notes: list[dict] = []
    n = 0
    with _open(path) as f:
        for i, raw in enumerate(f):
            line = raw.decode("utf-8", errors="replace").rstrip("\n")
            if not line.strip():
                continue
            if not raw.isascii():
                breaks.append({"property": "L1", "seq": None, "digest": None, "tag": None, "path": f"line {i + 1}",
                               "required": "each line is ASCII", "found": "a byte outside ASCII"})
            try:
                e = json.loads(line)
            except json.JSONDecodeError as x:
                breaks.append({"property": "L1", "seq": None, "digest": None, "tag": None, "path": f"line {i + 1}",
                               "required": "each line is a JSON object", "found": str(x)})
                continue
            if not isinstance(e, dict):
                breaks.append({"property": "L1", "seq": None, "digest": None, "tag": None, "path": f"line {i + 1}",
                               "required": "each line is a JSON object", "found": type(e).__name__})
                continue
            breaks += S.check_event(e, st, line)
            _notes(e, st, notes, priors, repo)
            st.add(e)
            n += 1
    last = {"seq": st.events[-1].get("seq"), "digest": st.events[-1].get("digest")} if st.events else \
        {"seq": None, "digest": None}
    head_from = None
    if head is None and os.path.exists(head_path(path)):
        with open(head_path(path)) as hf:
            head, head_from = json.load(hf), "file"
    elif head is not None:
        head_from = "handed"
    if head is None:
        notes.append({"note": "L4 not checked", "why": "no head beside the log and none handed in"})
    elif not isinstance(head, dict) or {"seq": head.get("seq"), "digest": head.get("digest")} != last:
        breaks.append({"property": "L4", "seq": last["seq"], "digest": last["digest"], "tag": None, "path": None,
                       "required": "the head is the last event's {seq, digest}", "found": head})
    for e in st.events:
        if S.role(e) == "prior_record":
            breaks += _l7(e, st, priors, notes)
    report = {"checker": {"name": "fable_constructor.logcheck", "schema": S.SCHEMA,
                          "file": "src/fable_constructor/logcheck.py", "sha256": file_sha256(CHECKER_FILE),
                          "schema_sha256": file_sha256(S.__file__)},
              "log": {"path": path, "sha256": file_sha256(path), "events": n, "head": head, "head_from": head_from},
              "properties": list(S.PROPERTIES), "breaks": breaks, "notes": notes,
              "counts": counts(breaks)}
    if known is not None:
        report["known"] = compare_known(breaks, known)
        report["conforms"] = not report["known"]["new"] and not report["known"]["gone"]
    else:
        report["conforms"] = not breaks
    report["_state"] = st
    return report


def counts(breaks: list[dict]) -> dict[str, int]:
    out: dict[str, int] = {}
    for b in breaks:
        out[b["property"]] = out.get(b["property"], 0) + 1
    return dict(sorted(out.items()))


def compare_known(breaks: list[dict], known: dict) -> dict:
    """The breaks against a known list: {property: [seqs]} on each side."""
    got = {(b["property"], b["seq"]) for b in breaks}
    want = {(p, s) for p, seqs in (known.get("breaks") or {}).items() for s in seqs}
    return {"matched": len(got & want), "new": sorted(got - want, key=str), "gone": sorted(want - got, key=str)}


def _l7(e: dict, st: S.State, priors: dict, notes: list) -> list[dict]:
    v = e["payload"].get("value")
    if not isinstance(v, dict) or set(v) != {"event_digest", "file", "seq", "sha256"}:
        return [S.brk("L7", e, "a prior_record names {event_digest, file, seq, sha256}", v, "payload.value")]
    other = next((rep for k, rep in priors.items() if S.names_log(v["file"], k)), None)
    if other is None:
        if priors:
            # ruling 1.2 of the review: a log was handed in, and it is not the one this input names
            return [S.brk("L7", e, "the log handed in is the one the prior_record names", sorted(priors),
                          "payload.value.file")]
        notes.append({"note": "N2", "seq": e["seq"], "why": f"L7 not checked: {v['file']} was not handed in"})
        return []
    out = []
    if other["log"]["sha256"] != v["sha256"] or other["log"]["head"] != {"seq": v["seq"], "digest": v["event_digest"]}:
        out.append(S.brk("L7", e, "the other log has the sha256 and the head the prior_record names",
                         {"sha256": other["log"]["sha256"], "head": other["log"]["head"]}, "payload.value"))
    if not other["conforms"]:
        out.append(S.brk("L7", e, "the other log conforms (against its known breaks)", other.get("known"), "payload.value"))
    ost: S.State = other["_state"]
    for c in st.events:
        cf = c.get("payload", {}).get("copied_from") if isinstance(c.get("payload"), dict) else None
        # a copy is checked against the log of the prior_record it reads, and no other (ruling 1.6 of the review);
        # its form, its one prior_record read and its payload digest are schema._copied_from's
        if not isinstance(cf, dict) or e["digest"] not in (c.get("reads") or []):
            continue
        src = ost.by.get(cf.get("event_digest"))
        body = {k: x for k, x in c["payload"].items() if k != "copied_from"}
        ok = src is not None and src.get("seq") == cf.get("seq") and src["payload"] == body
        if not ok:
            out.append(S.brk("L7", c, "a copy holds the payload of the event it names in the log of the prior_record it "
                                      "reads", cf, "payload.copied_from"))
    return out


def _notes(e: dict, st: S.State, notes: list, priors: dict, repo: str | None) -> None:
    if S.role(e) == "family" and isinstance(e["payload"].get("value"), dict):
        members = {m.get("event") for m in e["payload"]["value"].get("members", []) if isinstance(m, dict)}
        for c in st.events:
            if c.get("kind") == "check":
                comp = [st.by[r] for r in c["reads"] if r in st.by and st.by[r]["kind"] == "compile"]
                if comp and members & set(comp[0]["reads"]):
                    notes.append({"note": "N1", "seq": e["seq"], "why": f"a family filed after a check of a member "
                                                                         f"(seq {c['seq']})"})
                    break
    if S.blind_subject(e) or e.get("kind") == "search":
        if st.reach(e.get("reads", [])) == 2:
            notes.append({"note": "N2", "seq": e["seq"], "why": "O3/S2 not checked through a log not handed in"})
    if repo is not None:
        p = e.get("payload") if isinstance(e.get("payload"), dict) else {}
        for key in ("parser", "compiler", "runner"):
            ref = p.get(key)
            if isinstance(ref, dict) and ref.get("file"):
                from .replay import files_differing
                bad = files_differing(repo, ref)
                if bad:
                    notes.append({"note": "N3", "seq": e["seq"], "why": f"{key} files differ: {bad}"})


def text(report: dict) -> str:
    lines = [f"{report['log']['path']}: {report['log']['events']} events, "
             f"{'conforms' if report['conforms'] else 'does not conform'} ({S.SCHEMA})"]
    for b in report["breaks"]:
        found = "" if b["found"] is None else f"; found {b['found']}"
        where = f"seq {b['seq']} ({b['tag']}) {b['digest']}" if b["seq"] is not None else str(b["path"])
        lines.append(f"{b['property']} at {where}: {b['required']}{found} "
                     f"[15, {S.SECTION.get(b['property'].split('.')[0], '4')}]")
    for x in report["notes"]:
        lines.append(f"note {x['note']}{'' if x.get('seq') is None else ' at seq ' + str(x['seq'])}: {x['why']}")
    if "known" in report:
        k = report["known"]
        lines.append(f"known: {k['matched']} matched, new {k['new']}, gone {k['gone']}")
    return "\n".join(lines)


def public(report: dict) -> dict:
    return {k: v for k, v in report.items() if not k.startswith("_")}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="fable_constructor.logcheck")
    ap.add_argument("log")
    ap.add_argument("--head")
    ap.add_argument("--head-json")
    ap.add_argument("--prior", action="append", default=[])
    ap.add_argument("--known")
    ap.add_argument("--repo")
    ap.add_argument("--text", action="store_true")
    a = ap.parse_args(argv)
    try:
        known_all = json.load(open(a.known)) if a.known else None
        head = json.load(open(a.head)) if a.head else (json.loads(a.head_json) if a.head_json else None)
        priors: dict[str, Any] = {}
        for p in a.prior:
            name = _as_named(p, known_all)
            priors[name] = check_log(p, known=_entry(known_all, name))
        rep = check_log(a.log, head=head, priors=priors, known=_entry(known_all, _as_named(a.log, known_all)), repo=a.repo)
    except OSError as x:
        print(f"cannot open: {x}", file=sys.stderr)
        return 2
    print(text(rep) if a.text else json.dumps(public(rep), indent=1, default=str))
    return 0 if rep["conforms"] else 1


def _as_named(path: str, known_all: dict | None) -> str:
    """The name a log goes by in the known list and in prior_record values: its path from the repository root."""
    for name in (known_all or {}).get("logs", {}):
        if os.path.abspath(path).endswith(name):
            return name
    return path


def _entry(known_all: dict | None, name: str) -> dict | None:
    if known_all is None:
        return None
    return known_all.get("logs", {}).get(name, {"breaks": {}})


if __name__ == "__main__":
    sys.exit(main())
