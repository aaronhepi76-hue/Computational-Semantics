"""K2.1 (Report 04 run 1, D-01): compute_qrange on the coarse witness and on the faithful coarse example.

Part A: build_part_v_3comp_and_deriv11's coarse transport t_coarse (three target components,
        u in {0,1,2}; three model components, w in {a,b}), over the five partition queries of
        build_b3_partition_queries, with the base contract c_base and with the deletion contract c_del.
        The identity transport t_fine on the same target is run as the comparison.
Part B: the sceptic's faithful coarse example: one target component j over u in {0,1,2} with the full
        relation, one model component k over w in {a,b} with the full relation, map 0,2 -> a and 1 -> b,
        contract [(1,b0)], and the same five partition queries. The kernel's (F1) and (F2) checks are
        run on it first, to see whether the kernel finds it faithful. The identity transport on the
        same target is the comparison.
Both modes (strengthened_v1 and strict_baseline) are run. LLM-assisted.
"""
from k2_common import banner, MODES, show_verdict  # noqa: F401  (puts the repo root and src on sys.path)

from fable_harness.ir import (
    AnchorMapEntry, BoundaryMapEntry, CompDecl, EditDecl, EditIdentityTag, EditMapEntry, EnumSort,
    ExprBuilder, ExtRel, IntRangeSort, OrganizationIR, PortDecl, PortMapEntry, RelationEntry,
    TransportIR, enum_val, int_val,
)
from fable_harness.kernel import (
    check_f2_and_tau, compute_qrange, validate_static_and_algebra, verify_f1_portfolio,
)
from tests.fable_harness.m2_witness_builders import (
    build_b3_partition_queries, build_part_v_3comp_and_deriv11,
)


def var_dag(port):
    b = ExprBuilder()
    b.var(port)
    return b.build()


def report(label, qr, queries):
    kept = [q for q in queries if q in qr.qrange_ids]
    print(f"{label}: kept {len(qr.qrange_ids)} of {len(queries)}: {sorted(qr.qrange_ids)}")
    for qid in queries:
        e = qr.entries[qid]
        cex = e.verdict.counterexample
        cx = None if cex is None else (cex.defect_kind, getattr(cex, "edit_id", None))
        print(f"    {qid:26s} factorizes={e.factorizes!s:5s} passes_a={e.passes_a!s:5s} "
              f"status={e.verdict.status:9s} cex={cx}")


queries = build_b3_partition_queries()
qids = list(queries)

# ------------------------------------------------------------------ Part A
banner("PART A: build_part_v_3comp_and_deriv11 (W2-04 witness)")
d_3, e_coarse, t_coarse, _f, _tp, _tc, t_fine, c_base, c_del = build_part_v_3comp_and_deriv11()
print("c_base =", c_base, "; c_del =", c_del)
for mode in MODES:
    print(f"\n[mode {mode}]")
    co_d = validate_static_and_algebra(d_3)
    co_e = validate_static_and_algebra(e_coarse)
    for cname, contract in (("c_base", c_base), ("c_del", c_del)):
        qr_f = compute_qrange(co_d, co_d, t_fine, ["j1", "j2", "j3"], contract, queries, cfs_semantics_mode=mode)
        report(f"fine   identity transport, {cname}", qr_f, qids)
        qr_c = compute_qrange(co_d, co_e, t_coarse, ["k1", "k2", "k3"], contract, queries, cfs_semantics_mode=mode)
        report(f"coarse t_coarse,           {cname}", qr_c, qids)

# ------------------------------------------------------------------ Part B
banner("PART B: the sceptic's faithful coarse example (one target component, one model component)")
r02 = IntRangeSort(kind="int_range", lo=0, hi=2)
ab = EnumSort(kind="enum", symbols=["a", "b"])
d_faith = OrganizationIR(
    org_id="D_faith", ports=[PortDecl(port_id="u", sort=r02)],
    components=[CompDecl(comp_id="j", footprint=["u"])], boundaries=["b0"], identity_edit="1",
    edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
    compose_table=[],
    relations=[RelationEntry(comp_id="j", edit_id="1", boundary_id="b0",
                             spec=ExtRel(kind="ext_rel", rows=[[int_val(0)], [int_val(1)], [int_val(2)]]))],
)
e_faith = OrganizationIR(
    org_id="E_faith", ports=[PortDecl(port_id="w", sort=ab)],
    components=[CompDecl(comp_id="k", footprint=["w"])], boundaries=["b0"], identity_edit="1",
    edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
    compose_table=[],
    relations=[RelationEntry(comp_id="k", edit_id="1", boundary_id="b0",
                             spec=ExtRel(kind="ext_rel", rows=[[enum_val("a")], [enum_val("b")]]))],
)
t_faith = TransportIR(
    transport_id="t_faith", src_org_id=d_faith.org_id, dst_org_id=e_faith.org_id,
    tau=[EditMapEntry(src_edit="1", dst_edit="1")],
    sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
    lam=[AnchorMapEntry(model_comp="k", target_comps=["j"])],
    pi=[PortMapEntry(target_port="w", source_ports=["u"],
                     value_map=[([int_val(0)], enum_val("a")), ([int_val(1)], enum_val("b")),
                                ([int_val(2)], enum_val("a"))], expr_map=None)],
)
t_faith_id = TransportIR(
    transport_id="t_faith_id", src_org_id=d_faith.org_id, dst_org_id=d_faith.org_id,
    tau=[EditMapEntry(src_edit="1", dst_edit="1")],
    sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
    lam=[AnchorMapEntry(model_comp="j", target_comps=["j"])],
    pi=[PortMapEntry(target_port="u", source_ports=["u"], value_map=None, expr_map=var_dag("u"))],
)
contract = [("1", "b0")]
for mode in MODES:
    print(f"\n[mode {mode}]")
    co_d = validate_static_and_algebra(d_faith)
    co_e = validate_static_and_algebra(e_faith)
    v1 = verify_f1_portfolio(co_d, co_e, t_faith, ["k"], contract, cfs_semantics_mode=mode)
    show_verdict("(F1) on the faithful coarse example", v1)
    v2 = check_f2_and_tau(co_d, co_e, t_faith, ["k"], contract, cfs_semantics_mode=mode)
    show_verdict("(F2) and tau on the faithful coarse example", v2)
    qr_f = compute_qrange(co_d, co_d, t_faith_id, ["j"], contract, queries, cfs_semantics_mode=mode)
    report("identity transport, contract [(1,b0)]", qr_f, qids)
    qr_c = compute_qrange(co_d, co_e, t_faith, ["k"], contract, queries, cfs_semantics_mode=mode)
    report("faithful coarse,    contract [(1,b0)]", qr_c, qids)

# ------------------------------------------------------------------ Part C (extra, to see whole-domain reading)
banner("PART C (extra): same faithful example, but the target's solutions at the pair are {0,1} only (2 is not a solution)")
d_part = d_faith.model_copy(update={
    "org_id": "D_faith_01",
    "relations": [RelationEntry(comp_id="j", edit_id="1", boundary_id="b0",
                                spec=ExtRel(kind="ext_rel", rows=[[int_val(0)], [int_val(1)]]))]})
d_part = OrganizationIR.model_validate(d_part.model_dump())
t_part = t_faith.model_copy(update={"transport_id": "t_part", "src_org_id": d_part.org_id})
t_part_id = t_faith_id.model_copy(update={"transport_id": "t_part_id", "src_org_id": d_part.org_id,
                                          "dst_org_id": d_part.org_id})
for mode in MODES:
    print(f"\n[mode {mode}]")
    co_d = validate_static_and_algebra(d_part)
    co_e = validate_static_and_algebra(e_faith)
    show_verdict("(F2) and tau, solutions {0,1}", check_f2_and_tau(co_d, co_e, t_part, ["k"], contract, cfs_semantics_mode=mode))
    qr_f = compute_qrange(co_d, co_d, t_part_id, ["j"], contract, queries, cfs_semantics_mode=mode)
    report("identity transport, solutions {0,1}", qr_f, qids)
    qr_c = compute_qrange(co_d, co_e, t_part, ["k"], contract, queries, cfs_semantics_mode=mode)
    report("coarse map,         solutions {0,1}", qr_c, qids)
