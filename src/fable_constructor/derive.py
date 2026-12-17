"""Derived statuses (section 3.5 of the M2 specification): no event states one; each is computed from the log as
of a given seq. The world-state readings need the case's parameterization and are derived by the caller from the
log; everything here is case-free."""
from __future__ import annotations

from itertools import combinations
from typing import Iterable

from .cells import effective
from .record import Record, RecordError, content_digest, is_account


def _upto(rec: Record, as_of: int | None) -> list[dict]:
    return rec.events if as_of is None else rec.events[: as_of + 1]


def reads_of(rec: Record, ev: dict, kind: str, role: str | None = None) -> list[dict]:
    out = [rec.get(r) for r in ev["reads"]]
    return [e for e in out if e["kind"] == kind and (role is None or e["payload"].get("role") == role)]


def compile_of(rec: Record, check: dict) -> dict | None:
    return next(iter(reads_of(rec, check, "compile")), None)


def account_of(rec: Record, ev: dict) -> str | None:
    """The account a check's compile reads (an account statement, a variant input or a source), by event digest:
    what completeness and relations key a variant by (fix round 1, ruling 4), not a label."""
    comp = ev if ev["kind"] == "compile" else compile_of(rec, ev)
    if comp is None:
        return None
    acc = [r for r in comp["reads"] if is_account(rec.get(r))]
    return acc[0] if acc else None


def job_of(rec: Record, ev: dict) -> str | None:
    """The job of a check: the job of its job set whose question is the question of its compiled spec."""
    comp = ev if ev["kind"] == "compile" else compile_of(rec, ev)
    if comp is None:
        return None
    js = reads_of(rec, comp, "job_set")[0]
    q = content_digest("question", comp["payload"]["spec"]["question"])
    jobs = [j["job"] for j in js["payload"]["jobs"] if content_digest("question", j["question"]) == q]
    return jobs[0] if len(jobs) == 1 else None


def member_name(rec: Record, digest: str) -> str:
    e = rec.get(digest)
    if e["kind"] == "statement":
        return e["payload"]["id"]
    if e["kind"] == "input":
        return e["payload"]["value"].get("name", digest)
    return e["payload"].get("file", digest)


# ------------------------------------------------------------------------------------------------ acceptance

def acceptance(rec: Record, digest: str, as_of: int | None = None) -> dict:
    """An event's acceptance: its acceptor field, and later acceptance events (section 3.1)."""
    ev = rec.get(digest)
    by = [ev["acceptor"]] if ev["acceptor"] else []
    src = [ev["digest"]] if ev["acceptor"] else []
    for e in _upto(rec, as_of):
        if e["kind"] == "acceptance" and e["payload"]["event"] == digest:
            by.append(e["writer"])
            src.append(e["digest"])
    return {"accepted": bool(by), "by": by, "from_events": src}


# ------------------------------------------------------------------------------------------------ worlds

def world_status(rec: Record, world_content_digest: str, as_of: int | None = None) -> dict:
    """Decisions 12 and 12a: admitted if a person's admission event names the content digest; a conjecture if any
    filing of that content has writer.as search or model. Admission does not remove the conjecture mark."""
    evs = _upto(rec, as_of)
    filings = [e for e in evs if e["kind"] == "statement" and e["payload"]["content_digest"] == world_content_digest]
    adm = [e for e in evs if e["kind"] == "admission" and e["payload"]["world_content_digest"] == world_content_digest]
    return {"admitted": bool(adm), "conjecture": any(e["writer"]["as"] in ("search", "model") for e in filings),
            "from_events": [e["digest"] for e in filings + adm]}


def job_set_of(rec: Record, ev: dict) -> dict | None:
    comp = ev if ev["kind"] == "compile" else next(iter(reads_of(rec, ev, "compile")), None)
    if comp is None:
        return None
    return next(iter(reads_of(rec, comp, "job_set")), None)


def cell_worlds(rec: Record, check: dict, as_of: int | None = None) -> dict | None:
    """Section 3.4: the worlds a one_target cell's contract contrasts (the base and the job's world) and, apart,
    the target's other worlds, each with its admission and conjecture mark. None for other forms."""
    js = job_set_of(rec, check)
    if js is None or js["payload"]["form"] != "one_target":
        return None
    fam = reads_of(rec, js, "input", "job_family")[0]["payload"]["value"]
    base = rec.get(fam["base"])
    job = job_of(rec, check)
    worlds = {w["id"]: rec.get(w["statement"]) for w in fam["worlds"]}

    def st(e: dict) -> dict:
        return {"id": e["payload"]["id"], "content_digest": e["payload"]["content_digest"],
                **world_status(rec, e["payload"]["content_digest"], as_of)}
    return {"contract": [st(base), st(worlds[job])], "others": [st(e) for w, e in worlds.items() if w != job]}


# ------------------------------------------------------------------------------------------------ no_receipt

def no_receipt(rec: Record, ev: dict) -> bool | None:
    """Decision 14. A checker cell: the candidate's update component relation, the candidate's prefix removed, is
    the same text as the target's. A runner cell: its claim's quantity is read from the runner's own step. A
    check of built IR, or a compile naming no update component: None."""
    if ev["kind"] == "runner_cell":
        rp = ev["payload"]["runner_part"]
        return rp["quantity_from"] == rp["runner_step"]
    comp = ev if ev["kind"] == "compile" else next(iter(reads_of(rec, ev, "compile")), None)
    if comp is None:
        return None
    return no_receipt_of_spec(comp["payload"]["spec"], comp["payload"]["update_component"])


def no_receipt_of_spec(spec: dict, uc: dict | None) -> bool | None:
    if not uc:
        return None
    t = spec["target_org"]["relations"][uc["target"]]
    c = spec["candidate"]["model_org"]["relations"][uc["candidate"]]
    return c.replace(uc["prefix"], "") == t


# ------------------------------------------------------------------------------------------------ completeness

def checks_of_job_set(rec: Record, js_digest: str) -> list[dict]:
    out = []
    for e in rec.of_kind("check"):
        comp = reads_of(rec, e, "compile")
        if comp and js_digest in comp[0]["reads"]:
            out.append(e)
    return out


def completeness(rec: Record, family_digest: str, job_set_digests: Iterable[str]) -> dict:
    """A cell for every variant of the family on every job of every job set named (section 3.5), matched by the
    account event the compile reads and the job its question is, not by labels."""
    members = [m["event"] for m in rec.get(family_digest)["payload"]["value"]["members"]]
    missing, n = [], 0
    for js in job_set_digests:
        jobs = [j["job"] for j in rec.get(js)["payload"]["jobs"]]
        have = {(account_of(rec, c), job_of(rec, c)) for c in checks_of_job_set(rec, js) if family_digest in c["reads"]}
        for v in members:
            for j in jobs:
                if (v, j) in have:
                    n += 1
                else:
                    missing.append((js, member_name(rec, v), j))
    return {"complete": not missing, "cells": n, "missing": missing}


def family_report(rec: Record, family_digest: str) -> dict:
    """Decision 16: the family's members not among any filed problem's rivals, and, per problem, the rivals not in
    the family (with whether a statement of that id is filed at all). Reported, not refused."""
    names = [member_name(rec, m["event"]) for m in rec.get(family_digest)["payload"]["value"]["members"]]
    problems = [e for e in rec.of_kind("statement") if e["payload"].get("block_kind") == "problem"]
    rivals = {e["payload"]["id"]: list(e["payload"]["content"].get("rivals", [])) for e in problems}
    filed = {e["payload"]["id"] for e in rec.of_kind("statement")}
    all_rivals = {r for rs in rivals.values() for r in rs}
    return {"members_not_among_any_rivals": [n for n in names if n not in all_rivals],
            "rivals_not_in_family": {p: [r for r in rs if r not in names] for p, rs in rivals.items()},
            "rivals_not_filed": {p: [r for r in rs if r not in filed] for p, rs in rivals.items()}}


# ------------------------------------------------------------------------------------------------ separation

def separating_pairs(rec: Record, checks: list[dict]) -> list[dict]:
    """Section 3.8: two cells of the same job set, job and mode, for two accounts, whose effective statuses
    differ."""
    groups: dict[tuple, list[dict]] = {}
    for c in checks:
        js = job_set_of(rec, c)
        mode = compile_of(rec, c)["payload"]["spec"]["question"]["cfs_semantics_mode"]
        groups.setdefault((js["digest"], job_of(rec, c), mode), []).append(c)
    out = []
    for (js, job, mode), cs in groups.items():
        for a, b in combinations(cs, 2):
            sa = effective(a["payload"]["result"], a["payload"]["rerun"])["status"]
            sb = effective(b["payload"]["result"], b["payload"]["rerun"])["status"]
            if sa != sb:
                out.append({"job_set": js, "job": job, "mode": mode, "cells": [a["digest"], b["digest"]],
                            "variants": [member_name(rec, account_of(rec, a)), member_name(rec, account_of(rec, b))],
                            "statuses": [sa, sb]})
    return out


# ------------------------------------------------------------------------------------------------ duplicate filing

def duplicate_filings(rec: Record) -> list[dict]:
    """Decision 15: a statement whose content digest equals an earlier statement's is a duplicate filing of it."""
    first: dict[str, str] = {}
    out = []
    for e in rec.of_kind("statement"):
        d = e["payload"]["content_digest"]
        if d in first:
            out.append({"event": e["digest"], "duplicate_of": first[d]})
        else:
            first[d] = e["digest"]
    return out


def narrowing_after_refutation(rec: Record) -> list[dict]:
    """S4: a job set filed after a refutation on a job set of the same target whose jobs it narrows or whose
    exclusions it changes. Reported, not refused."""
    out = []
    sets = rec.of_kind("job_set")
    for i, later in enumerate(sets):
        for earlier in sets[:i]:
            if earlier["payload"]["target_content_digest"] != later["payload"]["target_content_digest"]:
                continue
            refuted = any(effective(c["payload"]["result"], c["payload"]["rerun"])["status"] == "refuted"
                          and c["seq"] < later["seq"] for c in checks_of_job_set(rec, earlier["digest"]))
            if not refuted:
                continue
            ej = {j["job"]: j["question"] for j in earlier["payload"]["jobs"]}
            lj = {j["job"]: j["question"] for j in later["payload"]["jobs"]}
            if set(lj) < set(ej) or any(lj[j].get("scope_exclusions") != ej[j].get("scope_exclusions") for j in lj if j in ej):
                out.append({"earlier": earlier["digest"], "later": later["digest"]})
    return out


# ------------------------------------------------------------------------------------------------ relations (S3)

def relation_cells(rec: Record, checks: list[dict]) -> list[dict]:
    """S3: a table or relation takes cells of one target digest and, per variant, one transport digest, and
    refuses a set that mixes them, or a cell without a family of variants (decision 17)."""
    targets, transports = set(), {}
    for c in checks:
        if not reads_of(rec, c, "input", "family"):
            raise RecordError("no_family", f"check {c['seq']} has no family of variants and enters no relation", c["seq"])
        comp = reads_of(rec, c, "compile")[0]["payload"]
        targets.add(comp["target_content_digest"])
        transports.setdefault(account_of(rec, c), set()).add(comp["transport_content_digest"])
    if len(targets) > 1:
        raise RecordError("mixed_digests", f"the cells are computed on {len(targets)} targets")
    bad = {v: len(t) for v, t in transports.items() if len(t) > 1}
    if bad:
        raise RecordError("mixed_digests", f"variants with more than one transport: {sorted(member_name(rec, v) for v in bad)}")
    return checks
