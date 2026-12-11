"""K1.10: A-07's case 3 through check_account, with and without the assembly background component.

LLM-assisted. The kernel computes no Part VI supports, so this is the nearest run. The audit's case 3
(semantics/audit/12_later_text_audit/scripts/scratch_audit_A/audit_a_cases.py, case_part6) has an active
component k allowing {0,1}, an assembly background component a allowing {0}, an anchored target component j
allowing {0,1} and an unanchored target input i allowing {0}. Added here so that Account can be certified at all
(the audit case has no edit that moves the answer, which fails non-circularity for a reason unrelated to
background): an input port x with input components jx / kx (full) and a set_x1 edit, and relations on (x,u)
so that the target's answer is u = x. Target D: x in {0,1}, u in {0,1,2}; jx (x full), j on (x,u) (all six rows,
anchored), i on (x,u) (u = x, NOT anchored). Model E: xe, w; kx (full), k on (xe,w) (all six rows, active),
a on (xe,w) (w = xe, assembly background). Contract {(1,b0),(set_x1,b0)}; question: production on u.
Runs: (1) a in the assembly list; (2) a removed from the candidate's lists (still declared in E);
(3) a deleted from E altogether. Both modes.
"""
import cr_common  # noqa: F401
from cr_common import MODES, show_verdict

from fable_harness.ir import (
    AnchorMapEntry, BoundaryMapEntry, CandidateAccountIR, CompDecl, EditDecl, EditIdentityTag, EditMapEntry,
    EditPortSetTag, ExtRel, IntRangeSort, OrganizationIR, PortDecl, PortMapEntry, QProd, QuestionIR,
    RelationEntry, TransportIR, int_val,
)
from fable_harness.ir.builders import ExprBuilder
from fable_harness.kernel import check_account, validate_static_and_algebra

s01 = IntRangeSort(kind="int_range", lo=0, hi=1)
s02 = IntRangeSort(kind="int_range", lo=0, hi=2)
ID2 = [(0, 0), (1, 1)]
FULL6 = [(a, b) for a in (0, 1) for b in (0, 1, 2)]


def var_dag(p):
    b = ExprBuilder()
    b.var(p)
    return b.build()


def rel1(rows):
    return ExtRel(kind="ext_rel", rows=[[int_val(a)] for a in rows])


def rel2(rows):
    return ExtRel(kind="ext_rel", rows=[[int_val(a), int_val(b)] for a, b in rows])


def org(org_id, xp, up, comps):
    """comps: list of (comp_id, kind, rows) kind in {'x','xu'}; the first 'x' comp is the replaceable input."""
    inp = [c for c, k, _ in comps if k == "x"][0]
    comp_decls, rels = [], []
    for c, k, rows in comps:
        comp_decls.append(CompDecl(comp_id=c, footprint=[xp] if k == "x" else [xp, up]))
        rels.append(RelationEntry(comp_id=c, edit_id="1", boundary_id="b0", spec=rel1(rows) if k == "x" else rel2(rows)))
    rels.append(RelationEntry(comp_id=inp, edit_id="set_x1", boundary_id="b0", spec=rel1([1])))
    return OrganizationIR(
        org_id=org_id,
        ports=[PortDecl(port_id=xp, sort=s01), PortDecl(port_id=up, sort=s02)],
        components=comp_decls, boundaries=["b0"], identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
               EditDecl(edit_id="set_x1", repl=[inp],
                        edit_tag=EditPortSetTag(kind="port_set", port_id=xp, assigned_comp_id=inp, target_values=[int_val(1)]))],
        compose_table=[], relations=rels)


def run(label, e_comps, asm, mode):
    d = org("D_k110", "x", "u", [("jx", "x", [0, 1]), ("j", "xu", FULL6), ("i", "xu", ID2)])
    e = org("E_k110", "xe", "w", e_comps)
    q = QuestionIR(question_id="q_k110", org_handle=d.org_id, baseline_boundary="b0",
                   contract_pairs=[("1", "b0"), ("set_x1", "b0")], scope_exclusions=[],
                   query=QProd(kind="production", target_ports=["u"], partition_map=None), obligations_O=[],
                   contract_provenance="declared", inferred_respect="production", cfs_semantics_mode=mode)
    t = TransportIR(transport_id="t_k110", src_org_id=d.org_id, dst_org_id=e.org_id,
                    tau=[EditMapEntry(src_edit="1", dst_edit="1"), EditMapEntry(src_edit="set_x1", dst_edit="set_x1")],
                    sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
                    lam=[AnchorMapEntry(model_comp="kx", target_comps=["jx"]), AnchorMapEntry(model_comp="k", target_comps=["j"])],
                    pi=[PortMapEntry(target_port="xe", source_ports=["x"], value_map=None, expr_map=var_dag("x")),
                        PortMapEntry(target_port="w", source_ports=["u"], value_map=None, expr_map=var_dag("u"))])
    c = CandidateAccountIR(candidate_id="cand_k110", question_handle="q_k110", model_org=e, transport=t,
                           active_gamma=["kx", "k"], subnetwork_background=[], assembly_background=asm,
                           boundary_ans_ports_e=[], author_boundary_tag="inside_beta", cfs_semantics_mode=mode)
    v = check_account(validate_static_and_algebra(d), validate_static_and_algebra(e), q, c, cfs_semantics_mode=mode)
    show_verdict(v, f"{mode} {label}")


with_a = [("kx", "x", [0, 1]), ("k", "xu", FULL6), ("a", "xu", ID2)]
no_a = [("kx", "x", [0, 1]), ("k", "xu", FULL6)]
for mode in MODES:
    print(f"\n=== mode {mode} ===")
    print(" -- (1) assembly background component a present and listed")
    run("(1) a listed", with_a, ["a"], mode)
    print(" -- (2) a declared in E but not listed in any group of the candidate")
    try:
        run("(2) a unlisted", with_a, [], mode)
    except Exception as ex:
        print(f"  RAISED {type(ex).__name__}: {ex}")
    print(" -- (3) a deleted from E altogether")
    run("(3) a deleted", no_a, [], mode)
