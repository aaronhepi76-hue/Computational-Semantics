import sys; sys.path.insert(0,'.')
from fx import run
from pathlib import Path
B=Path('/tmp/claude-0/s/926410731695/scratchpad/audit/verify_L2/v_head')
FM="---\ntitle: C\nstatus: draft\nsources: [01]\n---\n\n"
run(B,{"review/01_ch.md":FM+"As @invented2099fake argues [Marr:C]. See also @{fodor2010woof} and @fodor2010woof.\n"},label="bare/@{}")
run(B,{"reports/r.md":"---\ntitle: R\nstatus: draft\nsources: [01]\nnocite: |\n  @fodor2010woof\n---\n\nText.\n"},label="nocite")
run(B,{"review/01_ch.md":FM+"Claim [Marr:C] [-@fodor2010woof].\n"},label="[-@key] control")
run(B,{"review/01_ch.md":FM+"Claim [Marr:C] [see @fodor2010woof, p. 7].\n"},label="[see @key] control")
run(B,{"review/01_ch.md":FM+"Claim [Marr:C] [@fodor2010woof; @invented2099fake].\n"},label="multi control")
run(B,{"review/01_ch.md":FM+"Claim [Marr:C] [@{fodor2010woof}].\n"},label="bracketed @{key}")
