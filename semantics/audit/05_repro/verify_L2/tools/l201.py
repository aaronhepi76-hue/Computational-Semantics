import sys; sys.path.insert(0, '.')
from fx import run
from pathlib import Path
B = Path('/tmp/claude-0/s/926410731695/scratchpad/audit/verify_L2/v_head')
FM = "---\ntitle: C\nstatus: draft\nsources: [01]\n---\n\n"
def append_bib(extra):
    def f(p):
        p.write_text(p.read_text(encoding='utf-8') + extra, encoding='utf-8')
    return f
def sub_bib(old, new):
    def f(p):
        t = p.read_text(encoding='utf-8'); assert old in t; p.write_text(t.replace(old, new, 1), encoding='utf-8')
    return f
run(B, {"bibliography/references.bib": append_bib("\n@misc{mcp2026tools,\n  title = {Tools},\n  url = {https://modelcontextprotocol.io/specification/2026-07-28/server/tools},\n  verification = {verified},\n}\n"),
        "review/01_ch.md": FM + "Claim [Marr:C] [@mcp2026tools].\n"}, label="E1 semantics key in bib")
# E2: find fodor2010woof block
t = (B/"bibliography/references.bib").read_text(encoding='utf-8')
i = t.find("@"+"", t.find("fodor2010woof")-30)
blk = t[t.find("fodor2010woof"):t.find("fodor2010woof")+800]
print(blk[:600])
