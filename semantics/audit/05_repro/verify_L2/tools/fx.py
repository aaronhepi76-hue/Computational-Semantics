"""Fixture runner: copy a base export, apply edits, run validate_repo.main(root=...)."""
import importlib.util, shutil, sys, tempfile, io, contextlib
from pathlib import Path

def load(vpath):
    spec = importlib.util.spec_from_file_location("vr_%d" % id(vpath), vpath)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def run(base, edits, args=(), validator=None, label=""):
    tmp = Path(tempfile.mkdtemp(dir="/tmp/claude-0/s/926410731695/scratchpad/audit/verify_L2/fx"))
    root = tmp / "repo"
    shutil.copytree(base, root, ignore=shutil.ignore_patterns("src", "tests", ".git"))
    for rel, content in edits.items():
        p = root / rel
        if content is None:
            if p.is_dir(): shutil.rmtree(p)
            else: p.unlink()
            continue
        if callable(content):
            content(p); continue
        p.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes): p.write_bytes(content)
        else: p.write_text(content, encoding="utf-8")
    vr = load(validator or (root / "scripts" / "validate_repo.py"))
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            rc = vr.main(list(args), root=root)
        res = (rc, list(vr.errors), [w for w in vr.warnings])
    except Exception as e:
        res = ("CRASH", type(e).__name__ + ": " + str(e)[:150], [])
    shutil.rmtree(tmp)
    print(f"[{label}] rc={res[0]} errors={res[1]} nwarn={len(res[2])} warn_sample={res[2][:3]}")
    return res
