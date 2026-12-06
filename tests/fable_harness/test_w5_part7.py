"""M1 Exit Gate 3 (W5-06, W5-01, W5-02): Part VII QF_NRA, QF_LRA, and QF_LIA exact tests."""

from __future__ import annotations

import json
import math
import time
from itertools import permutations

import z3

from fable_harness.ir import (
    CompDecl,
    EditDecl,
    EditIdentityTag,
    ExprBuilder,
    GroundEnum,
    GroundReal,
    OrganizationIR,
    PortDecl,
    QId,
    QProd,
    QRule,
    RealSort,
    RelationEntry,
    SMTRel,
    real_val,
)
from fable_harness.kernel import (
    CompiledOrg,
    check_account,
    check_query_fidelity,
    derive_roles,
    infer_respect,
    validate_static_and_algebra,
)
from tests.fable_harness.m2_witness_builders import (
    build_w5_03_eliminative_explanation,
    build_w5_04_skew3_formal,
    build_w5_05_constitutive_rule,
)
from tests.fable_harness.witness_builders import (
    build_mod5_or_mod3_qflia,
    build_shadow_discrete,
    build_shadow_qfnra,
    build_two_balance_qflra,
)


def _feature_h_dag():
    b = ExprBuilder()
    b.var("h")
    return b.build()


def test_w5_06_shadow_qfnra_sla_roles_and_respect() -> None:
    """W5-06: QF_NRA shadow s = h * c validate+derive_roles+infer_respect <= 100.0 ms."""
    org, reparams, c_prod, c_id = build_shadow_qfnra()
    q_h_wrong = QProd(kind="production", target_ports=["h"], partition_map=None)
    q_s_prod = QProd(kind="production", target_ports=["s"], partition_map=None)
    q_id = QId(
        kind="identification",
        obs_ports=["s"],
        feature_expr=_feature_h_dag(),
        obs_value=[real_val(3, 1)],
        mode="identified_bool",
    )

    t0 = time.perf_counter()
    co_shadow = validate_static_and_algebra(org, reparameterizations=reparams)
    roles = derive_roles(co_shadow, c_prod)
    res_mis = infer_respect(q_h_wrong, co_shadow, c_id)
    res_prod = infer_respect(q_s_prod, co_shadow, c_prod)
    res_id = infer_respect(q_id, co_shadow, c_id)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    assert elapsed_ms <= 100.0, f"W5-06 took {elapsed_ms:.2f} ms > 100.0 ms"
    assert roles.inputs == ["c", "h", "s"]
    assert roles.downstream == [("s", "c"), ("s", "h")]
    assert roles.outputs == [("s", "comp_shadow")]
    assert roles.observations == []

    assert res_mis[0] == "misposed"
    assert res_prod[0] == "production"
    assert res_id[0] == "identification"

    # On identification-only contract C_id, s is set directly so h and c are not downstream
    roles_id = derive_roles(co_shadow, c_id)
    assert roles_id.downstream == []


def test_w5_06_shadow_discrete_and_continuous_interval_and_algebraic_num() -> None:
    """Cover discrete D_shadow, continuous interval QF_NRA QE, and irrational AlgebraicNumRef decoding."""
    # 1. Discrete D_shadow
    d_sh, c_prod_d, c_id_d = build_shadow_discrete()
    co_d = validate_static_and_algebra(d_sh)
    roles_d = derive_roles(co_d, c_prod_d)
    assert roles_d.inputs == ["c", "h", "s"]
    assert roles_d.downstream == [("s", "c"), ("s", "h")]
    assert roles_d.outputs == [("s", "comp_shadow")]
    assert roles_d.observations == []
    assert infer_respect(QProd(kind="production", target_ports=["h"], partition_map=None), co_d, c_id_d)[0] == "misposed"
    assert infer_respect(QProd(kind="production", target_ports=["s"], partition_map=None), co_d, c_prod_d)[0] == "production"
    assert (
        infer_respect(
            QId(
                kind="identification",
                obs_ports=["s"],
                feature_expr=_feature_h_dag(),
                obs_value=[real_val(2, 1)],
                mode="identified_bool",
            ),
            co_d,
            c_id_d,
        )[0]
        == "identification"
    )

    # 2. Irrational AlgebraicNumRef decoding: h * h == 2 with h > 0
    b_sqrt2 = ExprBuilder()
    b_sqrt2.eq(b_sqrt2.mul(b_sqrt2.var("h"), b_sqrt2.var("h")), b_sqrt2.real_const(2, 1))
    org_sqrt2 = OrganizationIR(
        org_id="irrational_sqrt2",
        ports=[PortDecl(port_id="h", sort=RealSort(kind="real", nonnegative=False, strictly_positive=True))],
        components=[CompDecl(comp_id="c_sq", footprint=["h"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[
            RelationEntry(
                comp_id="c_sq",
                edit_id="1",
                boundary_id="b0",
                spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_sqrt2.build()),
            )
        ],
    )
    co_sq = validate_static_and_algebra(org_sqrt2)
    s = z3.Solver(ctx=co_sq.ctx)
    s.add(co_sq.sol_formula("1", "b0"))
    assert s.check() == z3.sat
    model = s.model()
    raw_h = model.eval(co_sq.port_vars["h"][0], model_completion=True)
    assert isinstance(raw_h, z3.AlgebraicNumRef)
    decoded_h = co_sq.decode_port_val(model, "h")
    assert isinstance(decoded_h, GroundReal)
    assert decoded_h.num > 0
    assert abs((decoded_h.num / decoded_h.den) - math.sqrt(2.0)) < 1e-10

    # 3. Continuous interval QF_NRA shadow (h in [1, 2], c in [1, 3]) exercising Tactic('qe') fallback
    def _interval_dag(pid: str, lo: int, hi: int) -> object:
        b = ExprBuilder()
        b.and_(b.ge(b.var(pid), b.real_const(lo, 1)), b.le(b.var(pid), b.real_const(hi, 1)))
        return b.build()

    org_cont, reparams, c_prod_c, _ = build_shadow_qfnra()
    new_rels = []
    for rel in org_cont.relations:
        if rel.edit_id == "1" and rel.comp_id == "comp_h":
            new_rels.append(
                RelationEntry(
                    comp_id="comp_h",
                    edit_id="1",
                    boundary_id="b0",
                    spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=_interval_dag("h", 1, 2)),  # type: ignore[arg-type]
                )
            )
        elif rel.edit_id == "1" and rel.comp_id == "comp_c":
            new_rels.append(
                RelationEntry(
                    comp_id="comp_c",
                    edit_id="1",
                    boundary_id="b0",
                    spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=_interval_dag("c", 1, 3)),  # type: ignore[arg-type]
                )
            )
        else:
            new_rels.append(rel)
    org_interval = OrganizationIR(
        org_id="shadow_qfnra_interval",
        ports=org_cont.ports,
        components=org_cont.components,
        boundaries=org_cont.boundaries,
        identity_edit=org_cont.identity_edit,
        edits=org_cont.edits,
        compose_table=org_cont.compose_table,
        relations=new_rels,
    )
    co_int = validate_static_and_algebra(org_interval, reparameterizations=reparams)
    roles_int = derive_roles(co_int, c_prod_c)
    assert roles_int.inputs == ["c", "h", "s"]
    assert roles_int.downstream == [("s", "c"), ("s", "h")]
    assert roles_int.outputs == [("s", "comp_shadow")]


def test_w5_01_two_balance_qflra_and_i4() -> None:
    """W5-01: Two-balance QF_LRA kernel identifies (bB - bA) while leaving x unidentifiable until (I4) cal."""
    org, _ = build_two_balance_qflra()
    t0 = time.perf_counter()
    co: CompiledOrg = validate_static_and_algebra(org)

    env1, _, _ = co.make_fresh_port_env("z1")
    env2, _, _ = co.make_fresh_port_env("z2")

    sol1_base = co.sol_formula("1", "b0", env=env1)
    sol2_base = co.sol_formula("1", "b0", env=env2)
    same_readings = z3.And(
        env1["y1"][0] == env2["y1"][0],
        env1["y2"][0] == env2["y2"][0],
    )

    # bB - bA is identified across all pairs with matching readings (unsat)
    s_diff = z3.Solver(ctx=co.ctx)
    s_diff.add(sol1_base, sol2_base, same_readings)
    s_diff.add((env1["bB"][0] - env1["bA"][0]) != (env2["bB"][0] - env2["bA"][0]))
    assert s_diff.check() == z3.unsat

    # Unknown mass x is NOT identified (sat)
    s_x = z3.Solver(ctx=co.ctx)
    s_x.add(sol1_base, sol2_base, same_readings, env1["x"][0] != env2["x"][0])
    assert s_x.check() == z3.sat

    # (I4) Repeating row 1 preserves kernel: x remains unidentifiable (sat)
    sol1_rep = co.sol_formula("repeat_row1", "b0", env=env1)
    sol2_rep = co.sol_formula("repeat_row1", "b0", env=env2)
    s_rep = z3.Solver(ctx=co.ctx)
    s_rep.add(
        sol1_rep,
        sol2_rep,
        same_readings,
        env1["y3"][0] == env2["y3"][0],
        env1["x"][0] != env2["x"][0],
    )
    assert s_rep.check() == z3.sat

    # (I4) Independent calibration on bB identifies x (unsat)
    sol1_cal = co.sol_formula("independent_cal", "b0", env=env1)
    sol2_cal = co.sol_formula("independent_cal", "b0", env=env2)
    s_cal = z3.Solver(ctx=co.ctx)
    s_cal.add(
        sol1_cal,
        sol2_cal,
        same_readings,
        env1["y3"][0] == env2["y3"][0],
        env1["x"][0] != env2["x"][0],
    )
    assert s_cal.check() == z3.unsat

    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    assert elapsed_ms <= 100.0, f"W5-01 took {elapsed_ms:.2f} ms > 100.0 ms"


def test_w5_02_mod3_23_token_obstruction_vs_divisible() -> None:
    """W5-02: QF_LIA 23-token mod-3 invariant obstruction vs divisible QF_LRA contrast."""
    org_qflia, org_qflra = build_mod5_or_mod3_qflia()
    t0 = time.perf_counter()
    co_lia = validate_static_and_algebra(org_qflia)
    co_lra = validate_static_and_algebra(org_qflra)

    # 1. Step invariance of (z0 + z1 + z2) mod 3 across all 1-token transfers
    s_inv = z3.Solver(ctx=co_lia.ctx)
    s_inv.add(co_lia.all_domain_constraints())
    s_inv.add(co_lia.compile_component_rel("transfer_step", "1", "b0"))
    s_inv.add(z3.Not(co_lia.compile_component_rel("inv_mod3", "1", "b0")))
    assert s_inv.check() == z3.unsat

    # 2. Equal 3-way split of 23 indivisible tokens is unreachable (unsat in QF_LIA)
    s_goal = z3.Solver(ctx=co_lia.ctx)
    s_goal.add(co_lia.sol_formula("check_goal_split", "b0"))
    assert s_goal.check() == z3.unsat

    # 3. Divisible QF_LRA contrast admits exact 23/3 equal split (sat)
    s_div = z3.Solver(ctx=co_lra.ctx)
    s_div.add(co_lra.sol_formula("1", "b0"))
    assert s_div.check() == z3.sat
    m_div = s_div.model()
    assert co_lra.decode_port_val(m_div, "r0") == real_val(23, 3)
    assert co_lra.decode_port_val(m_div, "r1") == real_val(23, 3)
    assert co_lra.decode_port_val(m_div, "r2") == real_val(23, 3)

    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    assert elapsed_ms <= 100.0, f"W5-02 took {elapsed_ms:.2f} ms > 100.0 ms"


def test_w5_03_eliminative_zeroed_coupling_vs_component_deletion() -> None:
    """W5-03: Zeroed coupling E_zero passes Account while deleted component E_del fails (F1)/(F2)/(A)/(NC)."""
    d_elim, q_elim, cand_zero, cand_del = build_w5_03_eliminative_explanation()
    co_d = validate_static_and_algebra(d_elim)
    co_ez = validate_static_and_algebra(cand_zero.model_org)
    co_ed = validate_static_and_algebra(cand_del.model_org)

    t0 = time.perf_counter()
    v_zero = check_account(co_d, co_ez, q_elim, cand_zero)
    v_del = check_account(co_d, co_ed, q_elim, cand_del)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    det_zero = json.loads(v_zero.details_json)
    assert v_zero.status == "certified"
    assert det_zero["F1"] is True
    assert det_zero["F2"] is True
    assert det_zero["A"] is True
    assert det_zero["NonCircular"] is True
    assert det_zero["NonVacuous"] is True
    assert det_zero["Account"] is True

    det_del = json.loads(v_del.details_json)
    assert v_del.status == "refuted"
    assert det_del["F1"] is False
    assert det_del["F2"] is False
    assert det_del["A"] is False
    assert det_del["NonCircular"] is False
    assert det_del["NonVacuous"] is True
    assert det_del["Account"] is False
    assert elapsed_ms <= 100.0, f"W5-03 took {elapsed_ms:.2f} ms > 100.0 ms"


def test_w5_04_skew3_leibniz_qfnra_and_formal_contract() -> None:
    """W5-04: 3x3 skew-symmetric Leibniz det3 in QF_NRA + 4-edit formal D_skew_formal Account=True."""
    d_sk, e_sk, q_sk, cand_sk = build_w5_04_skew3_formal()
    co_d = validate_static_and_algebra(d_sk)
    co_e = validate_static_and_algebra(e_sk)

    t0 = time.perf_counter()
    # 1. Symbolic QF_NRA Leibniz expansion of 3x3 skew-symmetric matrix determinant
    mat = [[z3.Real(f"m_{i}{j}") for j in range(3)] for i in range(3)]
    perms_3 = list(permutations(range(3)))

    def _sgn(perm: tuple[int, ...]) -> int:
        inv = sum(1 for i in range(len(perm)) for j in range(i + 1, len(perm)) if perm[i] > perm[j])
        return 1 if inv % 2 == 0 else -1

    det3 = z3.Sum(*[_sgn(p) * mat[0][p[0]] * mat[1][p[1]] * mat[2][p[2]] for p in perms_3])
    skew3 = z3.And(
        *(mat[i][i] == 0 for i in range(3)),
        *(mat[j][i] == -mat[i][j] for i in range(3) for j in range(i + 1, 3)),
    )
    s_skew = z3.Solver()
    s_skew.add(skew3, det3 != 0)
    assert s_skew.check() == z3.unsat

    # Nonzero 3x3 skew witness [[0,1,0],[-1,0,0],[0,0,0]]
    s_nv = z3.Solver()
    s_nv.add(skew3, mat[0][1] == 1, mat[0][2] == 0, mat[1][2] == 0, det3 == 0)
    assert s_nv.check() == z3.sat

    # Drop skewness -> I_3 has det = 1 != 0
    s_i3 = z3.Solver()
    for i in range(3):
        for j in range(3):
            s_i3.add(mat[i][j] == (1 if i == j else 0))
    s_i3.add(det3 != 0)
    assert s_i3.check() == z3.sat and s_i3.model().evaluate(det3) == 1

    # Drop oddness (n = 2) -> [[0, 1], [-1, 0]] skew-symmetric has det = 1 != 0
    a2 = [[z3.Real(f"a_{i}{j}") for j in range(2)] for i in range(2)]
    det2 = a2[0][0] * a2[1][1] - a2[0][1] * a2[1][0]
    s_j2 = z3.Solver()
    s_j2.add(a2[0][0] == 0, a2[1][1] == 0, a2[1][0] == -a2[0][1], a2[0][1] == 1, det2 != 0)
    assert s_j2.check() == z3.sat and s_j2.model().evaluate(det2) == 1

    # 2. Full formal Account check on 4-edit formal contract {1, rm_skew, rm_odd, rm_both}
    v_sk = check_account(co_d, co_e, q_sk, cand_sk)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    det_sk = json.loads(v_sk.details_json)
    assert v_sk.status == "certified"
    assert det_sk["F1"] is True
    assert det_sk["F2"] is True
    assert det_sk["A"] is True
    assert det_sk["NonCircular"] is True
    assert det_sk["NonVacuous"] is True
    assert det_sk["Account"] is True
    assert elapsed_ms <= 150.0, f"W5-04 took {elapsed_ms:.2f} ms > 150.0 ms"


def test_w5_05_constitutive_rule_invariance_and_qrule_fidelity() -> None:
    """W5-05: Constitutive Rule <= Z x Sigma is world-edit invariant, rule-edit variable."""
    d_rule, q_rule, cand_rule, _, _ = build_w5_05_constitutive_rule()
    co_rule = validate_static_and_algebra(d_rule)

    t0 = time.perf_counter()
    # Rule signature invariant under world_1 vs 1, variable under rule_flip vs 1.
    rel_base = co_rule.get_effective_rel_spec("rule", "1", "b0")
    rel_world = co_rule.get_effective_rel_spec("rule", "world_1", "b0")
    rel_flip = co_rule.get_effective_rel_spec("rule", "rule_flip", "b0")
    assert rel_base == rel_world
    assert rel_flip != rel_base

    # Evaluate QRule query fidelity through check_query_fidelity.
    v_q = check_query_fidelity(co_rule, co_rule, q_rule, cand_rule)
    assert v_q.status == "certified"

    # Verify status at z=0 flips from 'valid' (1, world_1) to 'invalid' (rule_flip).
    s_flip = z3.Solver(ctx=co_rule.ctx)
    s_flip.add(co_rule.sol_formula("rule_flip", "b0"))
    assert s_flip.check() == z3.sat
    assert co_rule.decode_port_val(s_flip.model(), "sigma") == GroundEnum(kind="enum", value="invalid")

    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    assert elapsed_ms <= 50.0, f"W5-05 took {elapsed_ms:.2f} ms > 50.0 ms"
