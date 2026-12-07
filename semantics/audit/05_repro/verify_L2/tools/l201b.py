import sys; sys.path.insert(0, '.')
from fx import run
from pathlib import Path
B = Path('/tmp/claude-0/s/926410731695/scratchpad/audit/verify_L2/v_head')
FM = "---\ntitle: C\nstatus: draft\nsources: [01]\n---\n\n"
def sub_bib(old, new):
    def f(p):
        t = p.read_text(encoding='utf-8'); assert old in t; p.write_text(t.replace(old, new, 1), encoding='utf-8')
    return f
old = "  pages        = {7--8},\n  verification = {unverifiable},"
run(B, {"review/01_ch.md": FM + "Claim [Marr:C] [@fodor2010woof].\n"}, label="E2 control: unverifiable cited")
run(B, {"bibliography/references.bib": sub_bib(old, old.replace("unverifiable","verified")),
        "review/01_ch.md": FM + "Claim [Marr:C] [@fodor2010woof].\n"}, label="E2 tampered to verified")
def app(p): p.write_text(p.read_text(encoding='utf-8') + "\n@article{invented2099fake,\n  title = {Fake},\n  verification = {verified},\n}\n", encoding='utf-8')
run(B, {"bibliography/references.bib": app, "reports/r.md": FM + "Text [@invented2099fake].\n"}, label="E3 invented")
