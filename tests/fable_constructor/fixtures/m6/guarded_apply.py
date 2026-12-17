"""The guarded process the filed operator outputs are made in (09 specification, section 9.2, B2 and B3).

Run as `python -I -B guarded_apply.py` with a JSON object on standard input: {"paths": [...], "module": name,
"module_path": path, "steps": [...], "sources": {id: text}}. It puts `paths` on sys.path, imports the applier
(fable_constructor.variation) and the standard modules the operators may use, installs an audit hook, and only then
imports the operators module and applies the family. It writes one JSON object to standard output: the outputs, every
call's arguments (B3), and the audit events seen while the module was imported and while the family was applied,
with those outside what is allowed listed under `forbidden`. The process holds no record, no cell and no verdict.

Fixture code. Writer: the M6 build agent (LLM-assisted), 2026-12-17.
"""
import __future__  # noqa: F401  (imported before the hook, as the operators module imports it)
import dataclasses  # noqa: F401
import importlib
import itertools  # noqa: F401
import json
import os
import re  # noqa: F401
import sys
import typing  # noqa: F401

FORBIDDEN_APPLY = ("open", "import", "exec", "os.", "subprocess.", "socket.", "urllib.", "ctypes.", "sqlite3.",
                   "sys._getframe", "object.__getattr__", "object.__setattr__", "object.__delattr__", "shutil.",
                   "glob.", "marshal.", "pickle.", "code.", "builtins.input", "webbrowser.", "http.", "ftplib.")


def main() -> None:
    req = json.loads(sys.stdin.read())
    for p in req["paths"]:
        if p not in sys.path:
            sys.path.insert(0, p)
    from fable_constructor.variation import apply_family

    mod_path = os.path.realpath(req["module_path"])
    folder = os.path.dirname(mod_path)
    base = os.path.splitext(os.path.basename(mod_path))[0]
    phase = {"now": "import"}
    seen: dict[str, list] = {"import": [], "apply": []}
    forbidden: list[dict] = []

    def allowed_at_import(event: str, args: tuple) -> bool:
        if event == "import":
            return args[0] == req["module"]
        if event in ("os.listdir", "os.scandir"):
            return os.path.realpath(str(args[0])) == folder
        if event == "open":
            p = os.path.realpath(str(args[0]))
            return p == mod_path or (os.path.dirname(p) == os.path.join(folder, "__pycache__")
                                     and os.path.basename(p).startswith(base + "."))
        if event == "compile":
            return len(args) > 1 and os.path.realpath(str(args[1])) == mod_path
        if event == "exec":
            return getattr(args[0], "co_filename", None) == mod_path or getattr(args[0], "co_filename", "") == req["module_path"]
        return event in ("marshal.loads", "object.__getattr__")

    def hook(event: str, args: tuple) -> None:
        if phase["now"] == "done":
            return
        where = phase["now"]
        rec = {"event": event, "args": str(args)[:200]}
        seen[where].append(rec)
        if where == "import" and not allowed_at_import(event, args):
            forbidden.append({"phase": where, **rec})
        if where == "apply" and event != "compile" and any(event == f or (f.endswith(".") and event.startswith(f))
                                                           for f in FORBIDDEN_APPLY):
            forbidden.append({"phase": where, **rec})

    sys.addaudithook(hook)
    mod = importlib.import_module(req["module"])
    phase["now"] = "apply"
    calls: list = []
    error = None
    try:
        outs = apply_family(req["steps"], req["sources"], mod.OPERATORS, call_log=calls)
    except Exception as e:  # reported, not hidden
        outs, error = [], f"{type(e).__name__}: {e}"
    phase["now"] = "done"
    sys.stdout.write(json.dumps({"outputs": outs, "calls": calls, "events": seen, "forbidden": forbidden,
                                 "error": error}))


if __name__ == "__main__":
    main()
