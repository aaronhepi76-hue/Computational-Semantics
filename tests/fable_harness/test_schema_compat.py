"""M1 Exit Gate 1 (I-01..I-08): AST hygiene, JSON Schema Draft 2020-12, and handle determinism tests."""

from __future__ import annotations

import ast
import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator
from pydantic import ValidationError
import pytest

from fable_harness.ir import (
    MCP_PHASE_SCHEDULE,
    MCP_TOOLS,
    CandidateAccountIR,
    DeclaredIndices,
    DefineOrganizationInput,
    EditMapEntry,
    ExprDAG,
    GivenDependency,
    NormativeInterface,
    NormativeTuple,
    OrganizationIR,
    QProd,
    QuestionIR,
    ReplayLogEntry,
    ScopeExclusion,
    StrictModel,
    ThetaInterface,
    ToolHandleOutput,
    TransportIR,
    VerdictEnvelope,
    audit_json_schema_invariants,
    canonical_json_bytes,
    compute_ir_handle,
    desugar_prefix_items,
    transform_schema_for_anthropic,
)
from fable_harness.ir.question import ScopeExclusion as _ScopeExclusion
from fable_harness.ir.transport import (
    AnchorMapEntry,
    BoundaryMapEntry,
    PortMapEntry,
)
from tests.fable_harness.witness_builders import (
    build_derivation10_P,
    build_shadow_qfnra,
    build_xor_masker,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
SRC_DIR = REPO_ROOT / "src" / "fable_harness"

CORE_MODELS: list[type[StrictModel]] = [
    ExprDAG,
    OrganizationIR,
    QuestionIR,
    TransportIR,
    CandidateAccountIR,
    VerdictEnvelope,
    ToolHandleOutput,
    ReplayLogEntry,
]


def _all_src_py_files() -> list[Path]:
    files = sorted(SRC_DIR.rglob("*.py"))
    assert files, f"Expected Python files under {SRC_DIR}"
    return files


def _all_strict_model_subclasses() -> list[type[StrictModel]]:
    """Collect all StrictModel subclasses defined under fable_harness.ir and fable_harness.kernel."""
    import fable_harness.ir as ir_mod
    import fable_harness.kernel as kernel_mod

    seen: set[type[StrictModel]] = set()
    for mod in (ir_mod, kernel_mod):
        for val in vars(mod).values():
            if isinstance(val, type) and issubclass(val, StrictModel) and val is not StrictModel:
                seen.add(val)
    return sorted(seen, key=lambda c: f"{c.__module__}.{c.__qualname__}")


def test_ast_hygiene_src_package() -> None:
    """I-01 / I-03 / I-04: Zero eval/exec/compile, zero Field(discriminator=), zero StrictModel defaults."""
    py_files = _all_src_py_files()
    parsed: dict[Path, ast.Module] = {}
    class_bases: dict[str, set[str]] = {}
    class_nodes: list[tuple[Path, ast.ClassDef]] = []

    for path in py_files:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        parsed[path] = tree
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name) and node.func.id in {"eval", "exec", "compile"}:
                    pytest.fail(f"{path}:{node.lineno}: forbidden call to {node.func.id}()")
                if isinstance(node.func, ast.Attribute) and node.func.attr in {"eval", "exec", "compile"}:
                    # Exclude z3 model.eval(...) if ever called inside kernel; check builtins-style calls only
                    if isinstance(node.func.value, ast.Name) and node.func.value.id == "builtins":
                        pytest.fail(f"{path}:{node.lineno}: forbidden call to builtins.{node.func.attr}()")
                is_field_call = (
                    isinstance(node.func, ast.Name) and node.func.id == "Field"
                ) or (
                    isinstance(node.func, ast.Attribute) and node.func.attr == "Field"
                )
                if is_field_call:
                    for kw in node.keywords:
                        if kw.arg == "discriminator":
                            pytest.fail(f"{path}:{node.lineno}: forbidden Field(discriminator=...)")

            if isinstance(node, ast.ClassDef):
                bases: set[str] = set()
                for b in node.bases:
                    if isinstance(b, ast.Name):
                        bases.add(b.id)
                    elif isinstance(b, ast.Attribute):
                        bases.add(b.attr)
                class_bases[node.name] = bases
                class_nodes.append((path, node))

    strict_names: set[str] = {"StrictModel"}
    changed = True
    while changed:
        changed = False
        for cname, bases in class_bases.items():
            if cname not in strict_names and (bases & strict_names):
                strict_names.add(cname)
                changed = True

    for path, cls_node in class_nodes:
        if cls_node.name not in strict_names:
            continue
        for stmt in cls_node.body:
            if isinstance(stmt, ast.AnnAssign) and stmt.value is not None:
                target_name = stmt.target.id if isinstance(stmt.target, ast.Name) else None
                if target_name != "model_config":
                    pytest.fail(
                        f"{path}:{stmt.lineno}: StrictModel subclass {cls_node.name} has defaulted "
                        f"attribute {target_name!r}"
                    )


def test_runtime_strict_models_required_and_closed() -> None:
    """I-02 / I-04: Every StrictModel subclass forbids extra fields and requires every field."""
    subclasses = _all_strict_model_subclasses()
    assert len(subclasses) >= 40
    for cls in subclasses:
        assert cls.model_config.get("extra") == "forbid", f"{cls.__name__} missing extra='forbid'"
        for fname, finfo in cls.model_fields.items():
            assert finfo.is_required(), f"{cls.__name__}.{fname} must not have a default"


@pytest.mark.parametrize("model_cls", CORE_MODELS, ids=lambda c: c.__name__)
def test_core_ir_schema_invariants(model_cls: type[StrictModel]) -> None:
    """I-02..I-07: Draft 2020-12 and provider strict schema invariants on core IR models."""
    schema = model_cls.model_json_schema()
    Draft202012Validator.check_schema(schema)

    tx = transform_schema_for_anthropic(schema)
    Draft202012Validator.check_schema(tx)

    stats = audit_json_schema_invariants(schema, name=model_cls.__name__)
    assert stats["mcp_2020_12_ok"] is True
    assert stats["optional_properties"] == 0
    assert stats["default_keyword_count"] == 0
    assert stats["oneOf_count"] == 0
    assert stats["discriminator_count"] == 0
    assert stats["missing_additional_props_false"] == 0
    assert stats["dict_additional_props_schema"] == 0
    assert stats["has_ref_cycle"] is False
    assert stats["max_static_depth"] <= 10
    assert stats["openai_strict_ok"] is True
    assert stats["anthropic_sdk_transformed_ok"] is True
    assert stats["llguidance_xgrammar2_ok"] is True

    ds = desugar_prefix_items(schema)
    Draft202012Validator.check_schema(ds)
    ds_stats = audit_json_schema_invariants(ds, name=f"{model_cls.__name__}.desugared")
    assert ds_stats["prefix_items_count"] == 0
    assert ds_stats["missing_additional_props_false"] == 0
    assert ds_stats["dict_additional_props_schema"] == 0
    assert ds_stats["openai_strict_ok"] is True
    assert ds_stats["anthropic_sdk_transformed_ok"] is True
    assert ds_stats["llguidance_xgrammar2_ok"] is True


def test_all_12_mcp_tools_schema_and_phase_schedule() -> None:
    """I-01..I-08: All 12 MCP input/output schemas pass provider audits and <= 9 unions/phase."""
    assert len(MCP_TOOLS) == 12
    scheduled_tools = [t for tools in MCP_PHASE_SCHEDULE.values() for t in tools]
    assert set(scheduled_tools) == set(MCP_TOOLS.keys())
    assert len(scheduled_tools) == 12

    tool_union_counts: dict[str, int] = {}
    for tool_name, (in_cls, out_cls) in MCP_TOOLS.items():
        in_schema = in_cls.model_json_schema()
        out_schema = out_cls.model_json_schema()
        Draft202012Validator.check_schema(in_schema)
        Draft202012Validator.check_schema(out_schema)
        Draft202012Validator.check_schema(transform_schema_for_anthropic(in_schema))
        Draft202012Validator.check_schema(transform_schema_for_anthropic(out_schema))

        in_stats = audit_json_schema_invariants(in_schema, name=f"{tool_name}.input")
        out_stats = audit_json_schema_invariants(out_schema, name=f"{tool_name}.output")

        for st in (in_stats, out_stats):
            assert st["mcp_2020_12_ok"] is True
            assert st["optional_properties"] == 0
            assert st["default_keyword_count"] == 0
            assert st["oneOf_count"] == 0
            assert st["discriminator_count"] == 0
            assert st["missing_additional_props_false"] == 0
            assert st["dict_additional_props_schema"] == 0
            assert st["has_ref_cycle"] is False
            assert st["max_static_depth"] <= 10
            assert st["openai_strict_ok"] is True
            assert st["anthropic_sdk_transformed_ok"] is True
            assert st["llguidance_xgrammar2_ok"] is True

        assert in_stats["union_param_count"] <= 9 < 16, (
            f"{tool_name} exceeded per-tool union limit: {in_stats['union_param_count']}"
        )
        tool_union_counts[tool_name] = in_stats["union_param_count"]

        ds_in = desugar_prefix_items(in_schema)
        Draft202012Validator.check_schema(ds_in)
        ds_stats = audit_json_schema_invariants(ds_in, name=f"{tool_name}.input.desugared")
        assert ds_stats["prefix_items_count"] == 0
        assert ds_stats["missing_additional_props_false"] == 0
        assert ds_stats["openai_strict_ok"] is True
        assert ds_stats["anthropic_sdk_transformed_ok"] is True
        assert ds_stats["llguidance_xgrammar2_ok"] is True

    for phase_name, tools in MCP_PHASE_SCHEDULE.items():
        phase_union_sum = sum(tool_union_counts[t] for t in tools)
        assert phase_union_sum <= 9 < 16, (
            f"Phase {phase_name} union sum {phase_union_sum} exceeds <= 9 < 16"
        )


def test_desugar_prefix_items_field_naming() -> None:
    """desugar_prefix_items converts tuple schemas into closed object schemas with semantic keys."""
    q_ds = desugar_prefix_items(QuestionIR.model_json_schema())
    pair_def = q_ds["properties"]["contract_pairs"]["items"]
    assert pair_def["type"] == "object"
    assert pair_def["required"] == ["edit_id", "boundary_id"]
    assert pair_def["additionalProperties"] is False

    t_ds = desugar_prefix_items(TransportIR.model_json_schema())
    pm_def = t_ds["$defs"]["PortMapEntry"]["properties"]["value_map"]["anyOf"][0]["items"]
    assert pm_def["type"] == "object"
    assert pm_def["required"] == ["source_values", "target_value"]
    assert pm_def["additionalProperties"] is False


def test_canonical_json_sha256_and_roundtrip_idempotency() -> None:
    """Canonical JSON, compute_ir_handle SHA-256 stability, and JSON round-trip idempotency."""
    org_d10, var_a, excl_a = build_derivation10_P(include_set_occ=False)
    org_sh, _, c_prod, _ = build_shadow_qfnra()
    org_xor, c_xor = build_xor_masker()

    question = QuestionIR(
        question_id="q_d10_occ",
        org_handle=compute_ir_handle("org", org_d10),
        baseline_boundary="b0",
        contract_pairs=var_a,
        scope_exclusions=excl_a,
        query=QProd(kind="production", target_ports=["occ_2"], partition_map=None),
        obligations_O=["predict occlusion outcome"],
        contract_provenance="constructed",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    transport = TransportIR(
        transport_id="t_id_xor",
        src_org_id=org_xor.org_id,
        dst_org_id=org_xor.org_id,
        tau=[EditMapEntry(src_edit=e.edit_id, dst_edit=e.edit_id) for e in org_xor.edits],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp=c.comp_id, target_comps=[c.comp_id]) for c in org_xor.components],
        pi=[
            PortMapEntry(
                target_port=p.port_id,
                source_ports=[p.port_id],
                value_map=None,
                expr_map=_var_dag(p.port_id),
            )
            for p in org_xor.ports
        ],
    )
    account = CandidateAccountIR(
        candidate_id="cand_xor",
        question_handle=compute_ir_handle("q", question),
        model_org=org_xor,
        transport=transport,
        active_gamma=["cu", "cup", "cw"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    indices = DeclaredIndices(
        grain_l="cell",
        boundary_beta="sys",
        continuity_omega="persist",
        contract_id="C_ext",
        standard_or_metric=None,
    )
    verdict = VerdictEnvelope(
        claim_name="check_account",
        status="certified",
        indices=indices,
        cfs_semantics_mode="strengthened_v1",
        given=[GivenDependency(source_kind="declared_input", field_path="C_ext", summary="22 pairs")],
        unsettled_reasons=[],
        counterexample=None,
        details_json="{}",
    )
    handle_out = ToolHandleOutput(
        handle=compute_ir_handle("org", org_sh),
        is_error=False,
        summary="ok",
        echo_json="{}",
    )
    theta = ThetaInterface(
        occurrences=[],
        histories=[],
        selection_episodes=[],
        construction_witnesses=[],
        induction_episodes=[],
        deployments=[],
    )
    norm = NormativeInterface(
        relation_id="N_empty",
        tuples=[NormativeTuple(action="act", context="ctx", reason="rsn", value="good")],
        provenance_source="normative_given",
    )
    def_inp = DefineOrganizationInput(organization=org_xor, reparameterizations=[])
    in_bytes = canonical_json_bytes(def_inp)
    out_bytes = canonical_json_bytes(handle_out)
    import hashlib

    replay = ReplayLogEntry(
        seq_no=0,
        timestamp_utc="2026-12-06T00:00:00Z",
        tool_name="define_organization",
        cfs_semantics_mode="strengthened_v1",
        input_sha256=hashlib.sha256(in_bytes).hexdigest(),
        input_payload_json=in_bytes.decode("ascii"),
        output_sha256=hashlib.sha256(out_bytes).hexdigest(),
        output_handle=handle_out.handle,
        verdict_status="handle_ok",
        is_error=False,
        random_seed=42,
        runtime_versions="python=3.12.16;pydantic=2.14.4",
    )

    samples: list[tuple[str, StrictModel]] = [
        ("org", org_d10),
        ("org", org_sh),
        ("q", question),
        ("t", transport),
        ("cand", account),
        ("verdict", verdict),
        ("handle", handle_out),
        ("theta", theta),
        ("norm", norm),
        ("replay", replay),
    ]
    for prefix, model in samples:
        cls = type(model)
        dumped_1 = model.model_dump_json()
        parsed = cls.model_validate_json(dumped_1)
        assert parsed == model
        assert canonical_json_bytes(parsed) == canonical_json_bytes(model)
        assert compute_ir_handle(prefix, parsed) == compute_ir_handle(prefix, model)
        assert parsed.model_dump_json() == dumped_1
        Draft202012Validator(cls.model_json_schema()).validate(json.loads(dumped_1))

        # Extra fields must be forbidden (I-02)
        bad_payload: dict[str, Any] = json.loads(dumped_1)
        bad_payload["__unexpected_extra_key__"] = 123
        with pytest.raises(ValidationError):
            cls.model_validate(bad_payload)

        # Prefix handle format check
        h = compute_ir_handle(prefix, model)
        assert h.startswith(f"{prefix}_sha256:")
        assert len(h.split(":", 1)[1]) == 64

    # Silence unused import warning for _ScopeExclusion & c_prod & c_xor
    assert len(c_prod) == 4 and len(c_xor) == 5 and _ScopeExclusion is ScopeExclusion


def _var_dag(port_id: str) -> ExprDAG:
    from fable_harness.ir import ExprBuilder

    b = ExprBuilder()
    b.var(port_id)
    return b.build()
