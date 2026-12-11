#!/usr/bin/env python3
# LLM-assisted. Batch 3 of the CFS revision, code runs (02_code_runs.md).
# Runs the analysis script b3_composition_readings.py --full unchanged, in a child process, and prints
# everything it prints and its exit status. That script encodes its finite cases itself
# and calls neither kernel mode, so the two modes are not involved. This wrapper also
# lists the public names of fable_harness.kernel and fable_harness.ir that mention
# composition, transport, occlusion, relabelling or population, to record that no
# kernel function covers the case. Run from the repository root with:
#   .venv/bin/python semantics/spec/05_revision/batch_3/scripts/code_runs/run_K3_3_composition_readings_full.py 
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[6]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

SCRIPT = ROOT / "semantics/spec/05_revision/batch_3/scripts/b3_composition_readings.py"
ARGS = ["--full"]


def probe_kernel():
    import importlib
    import pkgutil

    import fable_harness.ir as ir
    import fable_harness.kernel as kernel

    words = ("compos", "transport", "occlu", "relabel", "popul", "map_class")
    print("kernel/ir public names that mention", words)
    found = []
    for pkg in (kernel, ir):
        mods = [pkg] + [
            importlib.import_module(m.name)
            for m in pkgutil.walk_packages(pkg.__path__, pkg.__name__ + ".")
        ]
        for mod in mods:
            for name in dir(mod):
                if not name.startswith("_") and any(w in name.lower() for w in words):
                    found.append(mod.__name__ + "." + name)
    for f in sorted(set(found)):
        print("  ", f)
    print("  (count: %d)" % len(set(found)))


def main():
    probe_kernel()
    cmd = [sys.executable, str(SCRIPT)] + ARGS
    print("running:", " ".join(cmd))
    sys.stdout.flush()
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=600, cwd=str(ROOT))
    print(res.stdout, end="")
    if res.stderr:
        print("[stderr]", res.stderr, end="")
    print("exit status of the analysis script:", res.returncode)
    return res.returncode


if __name__ == "__main__":
    sys.exit(main())
