"""M5: retention by two relations kept apart (02_milestones.md, M5), as this trial reads its rules.

retention(variants, checker_cells, runner_cells, checker_subsets, runner_subsets) -> report

checker_cells: {(variant, job): {"status": certified|refuted|timeout|unsettled|error, "same_relation": bool}}
runner_cells:  {(variant, claim, world, span): "holds" | "fails" | "not applicable"}

Report (never a merged row):
  checker[F] = {"Pres": [...], "same_relation_only": [...], "undecided": [...]}  # Pres(F), line 437
  runner[F]  = {"kept": [...], "out": [...], "not_comparable": [...]}
  separating[(v, u)] = {"checker": [jobs], "runner": [worlds]}
  content_count = certified checker cells not marked same relation
Rules: per-cell criterion (certified; holds); a variant's runner verdict in a world is the conjunction of its
claims there; a world where any of a variant's claims is not applicable makes every subset holding it not
comparable for that variant; separating = certified vs refuted, or holds vs fails; subsets only from the
filed lists (index 0); a subset added later goes to a new index.
"""
from __future__ import annotations

from itertools import combinations


def all_subsets(items):
    items = list(items)
    return [frozenset(c) for r in range(1, len(items) + 1) for c in combinations(items, r)]


def runner_verdicts(runner_cells):
    """(variant, world) -> holds | fails | not applicable; conjunction of the variant's claims in that world."""
    by = {}
    for (v, claim, w, span), verdict in runner_cells.items():
        by.setdefault((v, w), []).append(verdict)
    out = {}
    for k, vs in by.items():
        if any(x == "not applicable" for x in vs):
            out[k] = "not applicable"
        elif all(x == "holds" for x in vs):
            out[k] = "holds"
        else:
            out[k] = "fails"
    return out


def retention(variants, checker_cells, runner_cells, checker_subsets, runner_subsets, later=None):
    rv = runner_verdicts(runner_cells)
    ck_vars = sorted({v for v, _ in checker_cells} & set(variants))
    rn_vars = sorted({v for v, _ in rv} & set(variants))
    rep = {"index": 0, "variants": list(variants), "checker_variants": ck_vars, "runner_variants": rn_vars,
           "checker": {}, "runner": {}, "separating": {}, "later": {}}

    def ck(F):
        row = {"Pres": [], "same_relation_only": [], "undecided": [], "missing_job": []}
        for v in ck_vars:
            cells = [checker_cells.get((v, j)) for j in sorted(F)]
            if any(c is None for c in cells):
                row["missing_job"].append(v)
                continue
            st = [c["status"] for c in cells]
            if all(s == "certified" for s in st):
                row["Pres"].append(v)
                if all(c.get("same_relation") for c in cells):
                    row["same_relation_only"].append(v)
            elif "refuted" not in st:
                row["undecided"].append(v)
        return row

    def rn(F):
        row = {"kept": [], "out": [], "not_comparable": [], "missing_world": []}
        for v in rn_vars:
            vs = [rv.get((v, w)) for w in sorted(F)]
            if any(x is None for x in vs):
                row["missing_world"].append(v)
            elif any(x == "not applicable" for x in vs):
                row["not_comparable"].append(v)
            elif all(x == "holds" for x in vs):
                row["kept"].append(v)
            else:
                row["out"].append(v)
        return row

    for F in checker_subsets:
        rep["checker"][F] = ck(F)
    for F in runner_subsets:
        rep["runner"][F] = rn(F)
    for i, v in enumerate(variants):
        for u in variants[i + 1:]:
            jobs = sorted({j for (x, j) in checker_cells if x == v} & {j for (x, j) in checker_cells if x == u})
            sep_c = [j for j in jobs if {checker_cells[(v, j)]["status"], checker_cells[(u, j)]["status"]} == {"certified", "refuted"}]
            worlds = sorted({w for (x, w) in rv if x == v} & {w for (x, w) in rv if x == u})
            sep_r = [w for w in worlds if {rv[(v, w)], rv[(u, w)]} == {"holds", "fails"}]
            rep["separating"][(v, u)] = {"checker": sep_c, "runner": sep_r}
    rep["content_count"] = sum(1 for c in checker_cells.values() if c["status"] == "certified" and not c.get("same_relation"))
    rep["same_relation_cells"] = sorted(k for k, c in checker_cells.items() if c["status"] == "certified" and c.get("same_relation"))
    for F in (later or []):
        rep["later"][F] = {"index": 1, "checker": ck(F), "runner": rn(F)}
    return rep


def side_by_side(rep, F_checker=None, F_runner=None):
    """One line per variant, the two relations in separate columns; no merged verdict is computed."""
    lines = []
    for v in rep["variants"]:
        c = rep["checker"].get(F_checker)
        r = rep["runner"].get(F_runner)
        if c is None or v not in rep["checker_variants"]:
            cs = "no cells"
        elif v in c["Pres"]:
            cs = "in Pres" + (" (same relation only)" if v in c["same_relation_only"] else "")
        else:
            cs = next((k for k in ("undecided", "missing_job") if v in c[k]), "out")
        if r is None or v not in rep["runner_variants"]:
            rs = "no cells"
        else:
            rs = next(k for k in ("kept", "out", "not_comparable", "missing_world") if v in r[k])
        lines.append(f"{v:4s} | checker: {cs:32s} | runner: {rs}")
    return "\n".join(lines)
