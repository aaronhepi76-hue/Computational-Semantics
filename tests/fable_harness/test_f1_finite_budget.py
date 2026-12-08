"""The finite (F1) fast path respects the enumeration cap and the loop deadline (audit L7-03, spec 03 section 3.3)."""

from __future__ import annotations

import json

import pytest

from fable_harness.ir import (
    AnchorMapEntry,
    BoundaryMapEntry,
    CompDecl,
    EditDecl,
    EditIdentityTag,
    EditMapEntry,
    ExprBuilder,
    FullRel,
    IntRangeSort,
    OrganizationIR,
    PortDecl,
    PortMapEntry,
    RelationEntry,
    TransportIR,
)
from fable_harness.kernel import (
    CompiledOrg,
    KernelResourceCaps,
    validate_static_and_algebra,
    verify_f1_portfolio,
)
import fable_harness.kernel.finite_eval as fin_mod

from tests.fable_harness.sla_telemetry import get_sla_scale

_SLA_SCALE = get_sla_scale()  # the real-clock budgets scale with FABLE_SLA_SCALE (review R-3)
CAPS = KernelResourceCaps(per_call_timeout_ms=int(200 * _SLA_SCALE), per_loop_timeout_ms=int(500 * _SLA_SCALE))
Z3_STAGES = ["stage1_folded_forward", "stage2_clusters", "stage3_bfs_le2", "stage4_finite_mbqi"]


def _shared_port_models(n: int) -> tuple[CompiledOrg, CompiledOrg, TransportIR, list[str]]:
    """Model of semantics/audit/05_repro/budget_fast.py: n FullRel components over one shared port."""
    r01 = IntRangeSort(kind="int_range", lo=0, hi=1)

    def _org(oid: str, port: str, pref: str) -> OrganizationIR:
        return OrganizationIR(
            org_id=oid,
            ports=[PortDecl(port_id=port, sort=r01)],
            components=[CompDecl(comp_id=f"{pref}{i}", footprint=[port]) for i in range(n)],
            boundaries=["b0"],
            identity_edit="1",
            edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
            compose_table=[],
            relations=[
                RelationEntry(
                    comp_id=f"{pref}{i}", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")
                )
                for i in range(n)
            ],
        )

    b = ExprBuilder()
    b.var("u0")
    transport = TransportIR(
        transport_id="t",
        src_org_id="D",
        dst_org_id="E",
        tau=[EditMapEntry(src_edit="1", dst_edit="1")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(n)],
        pi=[PortMapEntry(target_port="w0", source_ports=["u0"], value_map=None, expr_map=b.build())],
    )
    co_d = validate_static_and_algebra(_org("D", "u0", "j"))
    co_e = validate_static_and_algebra(_org("E", "w0", "k"))
    return co_d, co_e, transport, [f"k{i}" for i in range(n)]


def test_large_cluster_skips_finite_enumeration() -> None:
    co_d, co_e, t, gamma = _shared_port_models(16)
    v = verify_f1_portfolio(co_d, co_e, t, gamma, [("1", "b0")], caps=CAPS)
    details = json.loads(v.details_json)
    assert v.status == "certified"
    assert details["stages_used"] == Z3_STAGES
    assert details["subsets_checked"] == 136          # 65,535 and about 7 s before the fix


@pytest.mark.parametrize("n, stages, subsets", [(12, ["stage0_finite_rel_join"], 4095), (13, Z3_STAGES, 91)])
def test_verdict_is_the_same_on_both_sides_of_the_cap(n: int, stages: list[str], subsets: int) -> None:
    co_d, co_e, t, gamma = _shared_port_models(n)
    v = verify_f1_portfolio(co_d, co_e, t, gamma, [("1", "b0")], caps=CAPS)
    details = json.loads(v.details_json)
    assert (v.status, details["stages_used"], details["subsets_checked"]) == ("certified", stages, subsets)


def test_finite_enumeration_stops_at_the_deadline(monkeypatch: pytest.MonkeyPatch) -> None:
    co_d, co_e, t, gamma = _shared_port_models(8)      # 255 subsets, under the cap
    clock = {"t": 0.0}

    def _stepping() -> float:
        clock["t"] += 0.010
        return clock["t"]

    monkeypatch.setattr(fin_mod.time, "perf_counter", _stepping)
    res = fin_mod.try_finite_verify_f1_portfolio(
        co_d, co_e, t, gamma, [], [("1", "b0")], {"1": "1"}, {"b0": "b0"}, [gamma],
        "strengthened_v1", KernelResourceCaps(), deadline=0.050)
    assert res is None
