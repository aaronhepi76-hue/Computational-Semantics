"""K2.3 (Report 04 run 6, D-11): evaluate_fs_standard with one failing pair outside every class, then with
every weight zero.

evaluate_fs_standard(fid_pairs, std, contract_pairs) has no cfs_semantics_mode parameter and is not called by
check_account, so there is one run, not two. The only switch the function has is std.require_full_coverage,
which is run both ways (that flag is the strengthened-mode addition, CFS-S08, in the code's own words).

Case 1: contract pairs c1, c2, out (weights 0.5, 0.3, 0.2); one class K = {c1, c2}; epsilon 0.1; the pairs the
        model reproduces (fid_pairs) are c1 and c2, so 'out' fails and lies in no class.
Case 2: the same pairs and class, every weight 0. PairWeight requires weight > 0 (its validator refuses 0), so
        the zero-weight pairs are built with PairWeight.model_construct, which skips that validator. That is a
        departure from the public constructor; the plain constructor is also run to show the refusal.
        Case 2 is run with fid_pairs = {c1, c2} and with fid_pairs = {} (everything failing).
Case 3: all weights zero with a contract that has a class K2 = {out} only, to see the zero-weight class division.
LLM-assisted.
"""
from k2_common import banner

from fable_harness.ir import ContrastClass, GradedStandardFS, PairWeight, evaluate_fs_standard

B = "b0"
pairs = [("c1", B), ("c2", B), ("out", B)]


def std(weights, classes, full):
    return GradedStandardFS(standard_id="fs_run", weights=weights, contrast_classes=classes,
                            epsilon=0.1, require_full_coverage=full)


def run(label, fid, s, contract):
    try:
        a = evaluate_fs_standard(fid, s, contract_pairs=contract)
        print(f"{label}: {a.model_dump(mode='json')}")
    except Exception as exc:
        print(f"{label}: RAISED {type(exc).__name__}: {exc}")


banner("Case 1: one failing pair 'out' outside every class")
w1 = [PairWeight(edit_id="c1", boundary_id=B, weight=0.5), PairWeight(edit_id="c2", boundary_id=B, weight=0.3),
      PairWeight(edit_id="out", boundary_id=B, weight=0.2)]
cls1 = [ContrastClass(class_id="K", pairs=[("c1", B), ("c2", B)])]
for full in (False, True):
    run(f"require_full_coverage={full}", {("c1", B), ("c2", B)}, std(w1, cls1, full), pairs)
run("require_full_coverage=False, contract_pairs=None", {("c1", B), ("c2", B)}, std(w1, cls1, False), None)

banner("Case 2: every weight zero")
try:
    PairWeight(edit_id="c1", boundary_id=B, weight=0.0)
    print("PairWeight(weight=0.0) accepted")
except Exception as exc:
    print(f"PairWeight(weight=0.0) via the public constructor: RAISED {type(exc).__name__}: {str(exc).splitlines()[0]}")
w0 = [PairWeight.model_construct(edit_id=p, boundary_id=B, weight=0.0) for p, _ in pairs]
print("zero-weight pairs built with model_construct:", [(w.edit_id, w.weight) for w in w0])
for full in (False, True):
    for fid_name, fid in (("fid={c1,c2}", {("c1", B), ("c2", B)}), ("fid={}", set())):
        s0 = std(w0, cls1, full)
        run(f"class K={{c1,c2}}, require_full_coverage={full}, {fid_name}", fid, s0, pairs)

banner("Case 3: every weight zero, class K2 = {out} only (the class has zero weight)")
cls3 = [ContrastClass(class_id="K2", pairs=[("out", B)])]
for full in (False, True):
    run(f"require_full_coverage={full}, fid={{c1,c2}}", {("c1", B), ("c2", B)}, std(w0, cls3, full), pairs)

banner("Case 4 (extra): only the uncovered pair 'out' has weight 0 (c1 0.5, c2 0.3); total weight positive")
w4 = [PairWeight(edit_id="c1", boundary_id=B, weight=0.5), PairWeight(edit_id="c2", boundary_id=B, weight=0.3),
      PairWeight.model_construct(edit_id="out", boundary_id=B, weight=0.0)]
for full in (False, True):
    run(f"require_full_coverage={full}, fid={{c1,c2}}", {("c1", B), ("c2", B)}, std(w4, cls1, full), pairs)
