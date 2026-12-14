"""LLM-assisted, 2026-12-14. Generate the portable case index from the recorded run."""

import json
from collections import Counter
from html import escape as esc
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(f):
    return json.loads((ROOT / f).read_text(encoding="utf-8"))


SITES = {
    "clamp": "kernel/f2_a_nc_nv.py 4200–4481 and attachment 471–507",
    "warnings": "attachment 475–507 and ir/builders.py 1244–1264",
    "symbols": "kernel/z3_compiler.py 220–315 and 388–433",
    "evidence": "kernel/z3_compiler.py 1557–1565",
    "routes": "attachment 715–808",
    "dual": "kernel/f2_a_nc_nv.py 5864–5958 and ir/builders.py 1703–1798",
    "scope": "kernel/f2_a_nc_nv.py 4814–5131 and attachment 568–586",
    "history": "ir/primitives.py 354–450 and kernel/f2_a_nc_nv.py 5000–5055",
    "builder": "ir/formula_parser.py 1635–2302",
    "binding": "ir/transport.py 73–168 and kernel/f2_a_nc_nv.py 5132–5160",
    "parser": "ir/formula_parser.py 1414–1443",
    "diagnostics": "attachment 302–355, 538–566 and 810–831",
    "precision": "attachment 824–831 and ir/formula_parser.py 339–412",
    "reference": "attachment 363–566",
}
SPECIFIC = {
    "F19": "ir/formula_parser.py 2148",
    "F22": "ir/formula_parser.py 2160–2165",
    "F26": "ir/formula_parser.py 1692",
    "F27": "ir/formula_parser.py 1925–1940",
    "F28": "ir/formula_parser.py 1995–2012",
    "F29": "kernel/finite_eval.py 1137–1154 and kernel/f2_a_nc_nv.py 1279–1308",
    "F30": "ir/formula_parser.py 2133–2139",
    "F37": "attachment 824–831",
    "F13": "kernel/algebra_checks.py 386–414 and kernel/f2_a_nc_nv.py 5132–5160",
    "F33": "kernel/f2_a_nc_nv.py 5610–5626",
    "F34": "kernel/f2_a_nc_nv.py 5610–5626",
}
FRONT = ["F38", "F01", "F39", "A01", "F08", "F14", "F13", "A03", "F11", "F07"]
TEMPLATE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Fable Harness · Failure catalog</title>
<style>
:root{--ink:#172b2c;--green:#006651;--light:#f5f5ef;--rust:#942f15;--rule:#d6ddd9}
*{box-sizing:border-box}body{margin:0;background:var(--light);color:var(--ink);font:16px/1.5 system-ui,sans-serif}
header{background:#122f31;color:#f3f7ee;padding:38px 0 34px}
main,header>div{width:min(1080px,92%);margin:auto}
.small,code,pre,.id,.type{font-family:ui-monospace,monospace}
.small,.type{font-size:12px;letter-spacing:.045em;text-transform:uppercase;font-weight:650}
.small{color:#99dcca}
h1{font-size:clamp(32px,5vw,56px);line-height:1.05;font-weight:570;letter-spacing:-.045em;margin:18px 0}
header p{max-width:750px;color:#dbe9e5;font-size:17px;margin-bottom:25px}
nav,.tools,.refs{display:flex;gap:12px 21px;flex-wrap:wrap;align-items:center}
a{color:var(--green);text-underline-offset:4px;text-decoration-thickness:1px}
header a{color:#b0eddc}a:hover{text-decoration-thickness:2px}
section{margin:28px 0 54px}.tools{margin-bottom:18px;gap:10px}
input,select{padding:12px;border:1px solid #9cafac;border-radius:5px;background:white;color:var(--ink);font:inherit}
input{flex:1;min-width:180px;}#count{margin-left:auto;font-weight:600;font-size:14px}
summary{display:grid;grid-template-columns:58px 100px 1fr 24px;align-items:center;gap:10px;cursor:pointer;padding:15px}
summary::-webkit-details-marker{display:none}
summary:after{content:'+';text-align:right;font-size:20px;font-weight:400}
details[open] summary:after{content:'−'}
summary:hover{background:#f2f8f6}details{border-top:1px solid var(--rule);background:white}
.id{font-size:15px;color:#475e5e}.type{color:var(--rust)}.control .type{color:var(--green)}.limit .type{color:#6d5627}
details[open]{border-left:4px solid var(--green)}
details[open] summary{padding-left:11px}
article{padding:0 46px 23px 193px}article p{margin-top:0;max-width:735px}pre{background:#f1f5f4;white-space:pre-wrap;overflow-wrap:anywhere;padding:14px;border-radius:5px;font-size:13px;max-height:290px;overflow:auto}
.loc,footer{font-size:14px;color:#506563;overflow-wrap:anywhere}
footer{margin-bottom:42px}code{overflow-wrap:anywhere}
@media(max-width:700px){summary{grid-template-columns:44px 1fr 18px;gap:6px}.type{grid-column:2}.title{grid-column:1/3}summary:after{grid-area:1/3}article{padding:0 15px 20px 12px}input{flex-basis:100%}select{max-width:55%}.tools{gap:6px}#count{flex-basis:100%}}
</style></head><body><header><div>
<div class="small">Fable Harness &nbsp; / &nbsp; 84e1880 &nbsp; / &nbsp; 14 Dec 2026</div>
<h1>Failure catalog</h1>
<p>45 reproducible failure scenarios, 21 controls and 9 limits. Related cases can share a cause. Open a row to see the test, the recorded result and the code involved.</p>
<nav><a href="README.md">Audit report</a><a href="results/regressions.log">Regression log</a><a href="results/structures.json">Subset evidence</a><a href="results/cli.csv">CLI table</a><a href="results/upstream.log">Upstream suite</a></nav>
</div></header><main><section><div class="tools">
<input type="search" id="term" placeholder="Search by ID, symptom or component" aria-label="Search cases">
<select id="kind" aria-label="Case type"><option value="">All types</option><option value="finding">Findings</option><option value="control">Controls</option><option value="limit">Limits</option></select>
<select id="area" aria-label="Area"><option value="">All areas</option>%%AREAS%%</select>
<span id="count" aria-live="polite">75 cases</span></div>
<div id="list">%%CASES%%</div>
</section><footer>Local files only. From this directory, <code>python run.py --quick</code> replays ten examples.
See <a href="README.md">README.md</a> for installation and interpretation. LLM-assisted analysis.</footer></main>
<script>
const term=document.querySelector('#term'),kind=document.querySelector('#kind'),area=document.querySelector('#area');
const rows=Array.from(document.querySelectorAll('details'));
function filter(){
 let n=0;
 for (const row of rows){
 const ok=(!kind.value||row.classList.contains(kind.value))&&(!area.value||area.value===row.dataset.area)&&
 row.textContent.toLowerCase().includes(term.value.trim().toLowerCase());
 row.hidden=!ok;if(ok)n++;
 }
 document.querySelector('#count').textContent=n+(n===1?' case':' cases');
}
for (const input of [term,kind,area]){input.addEventListener('input',filter);input.addEventListener('change',filter)}
function focusCase(){const el=document.getElementById(location.hash.slice(1));if(el&&el.tagName==='DETAILS'){term.value=kind.value=area.value='';filter();el.open=true;el.scrollIntoView()}}
addEventListener('hashchange',focusCase);focusCase();
</script></body></html>"""


def build():
    cat = read("cases/catalog.json")
    cli = read("results/cli.json")
    api = read("results/api.json")
    rows = {}
    for i, c in cat.items():
        output = f"results/cli/{i}." + ("log" if cli[i]["returncode"] else "json")
        links = {"Input": f"cases/{i}.json", "Output": output}
        if i in api:
            links["API evidence"] = "results/api.json"
        if i in ("F08", "F09", "F10", "C12"):
            links["All subsets"] = f"results/{i}-subsets.csv"
        rows[i] = (
            c["kind"],
            c["group"],
            c["title"],
            c["reason"],
            SPECIFIC.get(i, SITES[c["group"]]),
            cli[i]["observed"],
            links,
        )
    for i, c in api.items():
        if i.startswith("A"):
            rows[i] = (
                c["kind"],
                "api",
                c["title"],
                c["reason"],
                c["source"],
                c["evidence"],
                {"Test": "audit/api.py", "Evidence": "results/api.json"},
            )
    assert Counter(r[0] for r in rows.values()) == {"control": 21, "limit": 9, "finding": 45}
    order = FRONT + sorted(
        set(rows) - set(FRONT), key=lambda k: ({"finding": 0, "limit": 1, "control": 2}[rows[k][0]], k)
    )
    md = [
        "---",
        "title: Fable Harness case catalog",
        "created: 2026-12-14",
        "method: LLM-assisted local testing",
        "---",
        "",
        "# Case catalog",
        "",
        "Each ID is a scenario. Shared causes are discussed in [the report](README.md). Paths beginning with `kernel/` or `ir/` are relative to `source/src/fable_harness/`. The attachment checker is `hard-to-vary/scripts/htv_fable_check.py`.",
        "",
        "[Marr:A] [Evidence:computational]",
    ]
    blocks = []
    for i in order:
        kind, group, title, reason, loc, obs, links = rows[i]
        refs = "".join(f'<a href="{path}">{label}</a>' for label, path in links.items())
        observed = esc(json.dumps(obs, indent=2, ensure_ascii=True))
        command = "python run.py" if i.startswith("A") else f"python run.py --case {i}"
        blocks.append(f"""<details id="{i}" class="{kind}" data-area="{group}">
<summary><span class="id">{i}</span><span class="type">{kind}</span><strong class="title">{esc(title)}</strong></summary>
<article><p>{esc(reason)}</p><p class="loc">{esc(group.upper())} · {esc(loc)}</p>
<div class="refs">{refs}</div><pre>{observed}</pre><code>{command}</code></article></details>""")
        md.extend(
            ["", f"## {i} · {title}", "", f"**{kind.capitalize()}** · {group} · {loc}", "", reason, ""]
        )
        if not i.startswith("A"):
            md.extend(["Recorded fields include `" + json.dumps(obs, ensure_ascii=True) + "`.", ""])
        md.append(" · ".join(f"[{label}]({path})" for label, path in links.items()))
    areas = "".join(
        f'<option value="{g}">{g.upper() if g == "api" else g.capitalize()}</option>'
        for g in sorted({r[1] for r in rows.values()})
    )
    (ROOT / "index.html").write_text(
        TEMPLATE.replace("%%AREAS%%", areas).replace("%%CASES%%", "\n".join(blocks)), encoding="utf-8"
    )
    (ROOT / "CASES.md").write_text("\n".join(md) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build()
