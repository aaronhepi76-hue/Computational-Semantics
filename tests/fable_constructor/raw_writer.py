"""A raw writer for test grounds (the 15 specification, section 10 and ruling A1 of its reading).

`Record.append` refuses an event that breaks record schema 1. Some tests need a ground that breaks it on purpose (a
statement with no id, a job set with no jobs, a check with a bare payload), so that the refusal they test is the one
that is reached. Such grounds are written here: `raw_append` writes the event, its chain (seq, prev, digest) and the
head, and applies no property, neither record.py's rules nor the schema's. Each test that uses it says which
property it then expects `Record.append`, `Record.load` or the checker to refuse.
"""
from __future__ import annotations

import json
from typing import Iterable

from fable_constructor.record import MACHINE_AS, Record, canonical, event_digest


def raw_append(rec: Record, kind: str, writer: dict | None, payload: dict, reads: Iterable[str] = (),
               boundary: str | None = None, acceptor: dict | None = None) -> dict:
    seq = len(rec.events)
    if isinstance(writer, dict) and writer.get("as") in MACHINE_AS and boundary is None:
        boundary = "inside_beta"
    ev = {"seq": seq, "kind": kind, "writer": writer, "acceptor": acceptor, "boundary": boundary,
          "reads": list(reads), "prev": rec.events[-1]["digest"] if rec.events else None, "at": rec.clock(),
          "payload": payload}
    ev["digest"] = event_digest(ev)
    with open(rec.path, "a", encoding="ascii") as f:
        f.write(canonical(ev).decode("ascii") + "\n")
    rec.events.append(ev)
    rec.by_digest[ev["digest"]] = ev
    if rec._schema_state is not None:
        rec._schema_state.add(ev)
    with open(rec.head_path, "w") as f:
        json.dump({"seq": ev["seq"], "digest": ev["digest"]}, f)
    return ev
