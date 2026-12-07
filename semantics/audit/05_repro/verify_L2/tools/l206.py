import sys; sys.path.insert(0,'.')
from fx import run
from pathlib import Path
B=Path('/tmp/claude-0/s/926410731695/scratchpad/audit/verify_L2/v_head')
def mkdir(p): p.mkdir(parents=True, exist_ok=True)
run(B,{"review":mkdir},label="D1 empty review/")
run(B,{"review/README.md":"# Review index\n"},label="D2 README-only review/")
run(B,{"review/digests":mkdir},label="D3 only empty review/digests/")
run(B,{"bibliography/evidence_matrix":mkdir},label="D4 empty evidence_matrix/")
run(B,{"review":"not a dir\n"},label="D5 file named review")
run(B,{"review":mkdir,"reports":mkdir,"agenda":mkdir},label="local-like 3 empty dirs")
run(B,{"review":mkdir,"reports":mkdir,"agenda":mkdir},args=["--require-synthesis"],label="local-like --require-synthesis")
