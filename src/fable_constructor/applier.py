"""The applier of a family of operators (semantics/spec/06_constructor_bridge/09_m6_operators_specification.md,
section 7.8), kept in a module that imports nothing but `__future__`, so that the guarded process of section 9.2 (B2) can load it by
its path before the guard is installed without loading the rest of the package or what it imports (fix round 1,
ruling 1). fable_constructor.variation re-exports it.

Writer: the M6 build agent (LLM-assisted), 2026-12-17.
"""
from __future__ import annotations


def apply_family(steps: list[dict], sources: dict[str, str], operators: dict[str, Callable | None],
                 call_log: list | None = None) -> list[dict]:
    """Apply the blind steps of a family in order. A step is {step, operator, kind, sources, args}: `sources` is a
    list of ids of `sources`, or {"outputs_of_step": k}, the ids of the texts step k output. Each output is
    {step, operator, source, args, tag, id, text} or, for an operator's own refusal, {..., code, reason, text: None}.
    A step of any other kind is not applied: a directed step is answered by `refuse_directed`, a step of a kind
    that is neither by `refuse_step` (section 9.3); `variation.unapplied_steps` lists them for the caller to file. `call_log`, when
    given, receives every call's arguments."""
    texts = dict(sources)
    by_step: dict[int, list[str]] = {}
    out: list[dict] = []
    for st in steps:
        if st.get("kind") != "blind":
            continue
        op = operators[st["operator"]]
        srcs = st["sources"]
        ids = by_step.get(srcs["outputs_of_step"], []) if isinstance(srcs, dict) else list(srcs)
        made: list[str] = []
        for sid in ids:
            if call_log is not None:
                call_log.append({"operator": st["operator"], "source": sid, "text": texts[sid], "args": st["args"]})
            for o in op(sid, texts[sid], st["args"]):
                row = {"step": st["step"], "operator": st["operator"], "source": sid, "args": st["args"],
                       "tag": o["tag"], "id": sid + o["tag"]}
                if "text" in o:
                    row["text"] = o["text"]
                    texts[row["id"]] = o["text"]
                    made.append(row["id"])
                else:
                    row.update(text=None, code=o["code"], reason=o["reason"])
                out.append(row)
        by_step[st["step"]] = made
    return out
