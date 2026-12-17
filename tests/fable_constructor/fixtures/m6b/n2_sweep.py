"""N2 of the M6b specification (section 6.5): run the search's sweep in this process, started with -I -B, under an
audit hook installed after the module is loaded and the request read. Reads {search_path, positions, bits} as JSON on
standard input; prints {"result": ..., "events": [...]} and exits 0, or exits 3 when a refused event was raised.

Fixture code. Writer: the M6b build agent (LLM-assisted), 2026-12-17.
"""
import importlib.util
import json
import sys

REFUSED_PREFIXES = ("open", "import", "exec", "compile", "os.", "subprocess.", "socket.", "urllib.", "ctypes.",
                    "sqlite3.", "marshal.", "pickle.", "object.__getattr__", "shutil.", "glob.", "io.open")

req = json.loads(sys.stdin.read())
spec = importlib.util.spec_from_file_location("m6b_search_under_test", req["search_path"])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
differ = mod.Differ({p: b for p, b in zip(req["positions"], req["bits"])})
seen = []
armed = [True]


def hook(event, args):
    if armed[0]:
        seen.append(event)
        if event.startswith(REFUSED_PREFIXES):
            raise RuntimeError(f"refused event during the sweep: {event}")


sys.addaudithook(hook)
try:
    res = mod.sweep(list(req["positions"]), differ)
except RuntimeError as e:
    armed[0] = False
    sys.stderr.write(str(e))
    sys.exit(3)
armed[0] = False
sys.stdout.write(json.dumps({"result": res, "events": seen}))
