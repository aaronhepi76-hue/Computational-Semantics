"""The guarded process the filed operator outputs are made in (09 specification, section 9.2, B2 and B3; fix round 1,
ruling 1).

Run as `python -I -B guarded_apply.py` with a JSON object on standard input: {"paths": [...], "module": name,
"module_path": path, "applier_path": path, "steps": [...], "sources": {id: text}}. It puts `paths` on sys.path, loads
the applier by its path (fable_constructor/applier.py, which imports nothing but __future__, so that no other part of
the package and nothing it imports is loaded: an import of a module already loaded causes no event), writes the
names of the modules loaded, and installs an audit hook before the operators module is imported. The hook keeps no state: what
it allows is fixed when it is made (its default arguments, immutable), and it is reachable from no frame once it is
installed. It writes each event it sees to standard error, and at the first event it does not allow, at import or
while the family is applied, it writes the event and ends the process at once (exit code 97), so nothing the
guarded code does afterwards can be returned. When the family has been applied, the process writes one JSON object
to standard output: the outputs and every call's arguments (B3).

What this is not: a guard inside the same Python process is not a boundary against an operator written to get round
it. It shows that the operators as filed cause no event it refuses, and that the routes tried against it are stopped
(09 specification, section 9.1 and 20).

Fixture code. Writer: the M6 build agent (LLM-assisted), 2026-12-17; rewritten in fix round 1.
"""
import __future__  # noqa: F401  (the modules B1 allows are loaded before the hook: their import causes no event)
import ast  # noqa: F401
import importlib
import importlib.util
import itertools  # noqa: F401
import json
import os
import re  # noqa: F401
import sys

STOPPED = 97
# events allowed after the hook is installed, while the module is imported and the family applied
ALLOWED = ("import", "open", "os.listdir", "os.scandir", "compile", "exec", "marshal.loads")


def _install(module: str, mod_path: str) -> None:
    """Make and install the hook. Everything it reads is bound here as a default argument; nothing is returned."""
    folder = os.path.dirname(mod_path)
    pycache = os.path.join(folder, "__pycache__")
    base = os.path.splitext(os.path.basename(mod_path))[0]

    def hook(event, args, _module=module, _path=mod_path, _folder=folder, _pycache=pycache, _base=base,
             _allowed=ALLOWED, _write=os.write, _exit=os._exit, _real=os.path.realpath, _dirname=os.path.dirname,
             _basename=os.path.basename, _repr=repr, _str=str, _getattr=getattr, _len=len, _stopped=STOPPED):
        ok = event in _allowed
        if ok and event == "import":
            ok = args[0] == _module
        elif ok and event in ("os.listdir", "os.scandir"):
            ok = _real(_str(args[0])) == _folder
        elif ok and event == "open":
            p = _real(_str(args[0]))
            ok = p == _path or (_dirname(p) == _pycache and _basename(p).startswith(_base + "."))
        elif ok and event == "compile":
            ok = _len(args) < 2 or _str(args[1]) in ("<unknown>", _path) or _real(_str(args[1])) == _path
        elif ok and event == "exec":
            ok = _getattr(args[0], "co_filename", None) == _path
        line = ("ok " if ok else "STOPPED ") + event + " " + _repr(args)[:200].replace("\n", " ") + "\n"
        _write(2, line.encode("utf-8", "replace"))
        if not ok:
            _exit(_stopped)

    sys.addaudithook(hook)


def main() -> None:
    req = json.loads(sys.stdin.read())
    for p in req["paths"]:
        if p not in sys.path:
            sys.path.insert(0, p)
    spec = importlib.util.spec_from_file_location("fable_applier", req["applier_path"])
    applier = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(applier)
    apply_family = applier.apply_family
    os.write(2, ("--- loaded " + " ".join(sorted(sys.modules)) + "\n").encode())
    _install(req["module"], os.path.realpath(req["module_path"]))
    os.write(2, b"--- import\n")
    mod = importlib.import_module(req["module"])
    os.write(2, b"--- apply\n")
    calls: list = []
    outs = apply_family(req["steps"], req["sources"], mod.OPERATORS, call_log=calls)
    sys.stdout.write(json.dumps({"outputs": outs, "calls": calls}))
    sys.stdout.flush()
    os.write(2, b"--- done\n")
    os._exit(0)          # no interpreter shutdown under the hook


if __name__ == "__main__":
    main()
