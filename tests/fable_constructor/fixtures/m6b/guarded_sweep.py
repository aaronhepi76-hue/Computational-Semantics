"""The guarded process every filed sweep of M6b is run in (10 specification, section 6.2; fix round 1, ruling 1).

Run as `python -I -B guarded_sweep.py` with a JSON object on standard input: {"search_path": path, "positions":
[...], "bits": [...]}. It reads the request, installs an audit hook, and only then loads the search module by its
path, builds the `Differ` from the bits and calls `sweep(positions, differ)`. The hook keeps no state: what it allows
is fixed when it is made (its default arguments, immutable), and it is reachable from no frame once installed. It
writes each event it sees to standard error, and at the first event it does not allow, at load or during the sweep,
it writes the event and ends the process at once (exit code 97), so nothing the search does afterwards can be
returned. It allows only what loading the search module by its path needs: opening that file (or its cached
bytecode), compiling it and executing its code. When the sweep returns, the process writes {"result": ...} to
standard output and ends without interpreter shutdown.

The frames the search could reach hold the request (positions and bits) and this file's names, nothing of the
record. What this is not: a guard inside the same Python process is not a boundary against a search written to get
round it. It shows that the search as filed causes no event it refuses, and that the routes tried against it
(guard_controls/) are stopped.

Built on M6's guarded process (fixtures/m6/guarded_apply.py, fix round 1). Fixture code. Writer: the M6b build agent
(LLM-assisted), 2026-12-17.
"""
import __future__  # noqa: F401  (search.py imports it; a module already loaded causes no import event)
import importlib.util
import json
import os
import sys

STOPPED = 97
ALLOWED = ("open", "compile", "exec", "marshal.loads")


def _install(path: str) -> None:
    """Make and install the hook. Everything it reads is bound here as a default argument; nothing is returned."""
    folder = os.path.dirname(path)
    pycache = os.path.join(folder, "__pycache__")
    base = os.path.splitext(os.path.basename(path))[0]

    def hook(event, args, _path=path, _pycache=pycache, _base=base, _allowed=ALLOWED, _write=os.write,
             _exit=os._exit, _real=os.path.realpath, _dirname=os.path.dirname, _basename=os.path.basename,
             _repr=repr, _str=str, _getattr=getattr, _len=len, _stopped=STOPPED):
        ok = event in _allowed
        if ok and event == "open":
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
    path = os.path.realpath(req["search_path"])
    positions, bits = list(req["positions"]), list(req["bits"])
    spec = importlib.util.spec_from_file_location("fable_search_under_guard", path)
    mod = importlib.util.module_from_spec(spec)
    _install(path)
    os.write(2, b"--- load\n")
    spec.loader.exec_module(mod)
    os.write(2, b"--- sweep\n")
    res = mod.sweep(positions, mod.Differ({p: b for p, b in zip(positions, bits)}))
    sys.stdout.write(json.dumps({"result": res}))
    sys.stdout.flush()
    os.write(2, b"--- done\n")
    os._exit(0)


if __name__ == "__main__":
    main()
