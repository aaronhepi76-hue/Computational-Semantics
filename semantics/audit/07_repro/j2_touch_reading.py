"""Judging-pass diagnostic (not a proposal): D-touch = D-cur, but k counts as a clamp only if k's own footprint meets
a queried E port. Run over the Experiment 5 cases plus the two whole-codomain restaters of j1."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import _h as H  # noqa: E402
import _nc as N  # noqa: E402
import x5_narrower_clamp_readings as X5  # noqa: E402
import j1_whole_codomain_restater as J1  # noqa: E402


class NCT(N.NC):
    def clamp_info(self, k, fac, definition="cur"):
        if definition == "touch":
            rec = super().clamp_info(k, fac, "cur")
            touches = bool(set(self.e_fp[k]) & set(self.v_q_e))
            rec["definition"] = "touch"
            rec["k_touches_queried_port"] = touches
            rec["is_clamp"] = rec["is_clamp"] and touches
            return rec
        return super().clamp_info(k, fac, definition)


cases = [(lab, case) for lab, _g, _e, case in X5.build_cases()]
cases += [(n, J1.make_case(n, p)) for n, p in (("free_restater_unpadded", False), ("free_restater_padded", True))]
print(f"{'case':55s} D-cur | D-proper | D-touch")
for lab, case in cases:
    en = NCT(case)
    out = []
    for d in ("cur", "proper", "touch"):
        r = en.run(d)
        v = r["predicted_strengthened_v1"]
        cl = r["factors"][0]["clamp_set"] if r["factors"] else None
        out.append(f"{v['status'][:4]}:{v.get('clause') or '-'}{v.get('branch') or ''}{cl}")
    print(f"{lab:55s} " + " | ".join(out))
