import sys; sys.path.insert(0,'.')
from fx import run
from pathlib import Path
B=Path('/tmp/claude-0/s/926410731695/scratchpad/audit/verify_L2/v_head')
def mkdir(p): p.mkdir(parents=True, exist_ok=True)
run(B,{"review/01.md":"---\ntitle:\nstatus:\nsources:\n---\n\nText [Marr:C].\n"},label="empty synth fields")
run(B,{"semantics/spec/b.md":"---\ntitle: >-\ncreated: null\n---\n\nBody\n"},label="sem title >- created null")
run(B,{"semantics/spec/c.md":"---\ntitle: \"\"\ncreated: 2026\n---\n\nBody\n"},label="sem title empty-quoted (control)")
run(B,{"semantics/spec/bom.md":"﻿---\ntitle: T\ncreated: 2026-12-07\n---\n\nBody\n"},label="BOM")
run(B,{"semantics/spec/l1.md":b"---\ntitle: Caf\xe9\ncreated: 2026-12-07\n---\n"},label="latin-1")
run(B,{"semantics/spec/notes.md":mkdir},label="dir named .md")
run(B,{"research_notes/Symbolic cognition across minds and machines/zz.md":"---\nid:\nslug:\ntitle:\nstatus: verified\ncreated:\n---\n[Marr:C]\n"},label="note empty fields")
