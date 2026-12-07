"""Canonical hashing, schema transformations, and Draft 2020-12 invariant audits."""

from __future__ import annotations

import copy
import hashlib
import json
from typing import Any

from jsonschema import Draft202012Validator

from fable_harness.ir.base import StrictModel

_RELOCATABLE_CONSTRAINT_KEYWORDS = (
    "minimum",
    "maximum",
    "exclusiveMinimum",
    "exclusiveMaximum",
    "multipleOf",
    "minLength",
    "maxLength",
    "pattern",
)

_TUPLE_PAIR_PROPERTY_NAMES = frozenset(
    {
        "contract_pairs",
        "pairs",
        "encoded_pairs",
        "unencoded_pairs",
        "history_pairs",
        "uncovered_pairs",
    }
)


def canonical_json_bytes(model: StrictModel) -> bytes:
    """Serialize a StrictModel into canonical sorted-key ASCII JSON bytes."""
    payload = model.model_dump(mode="json")
    return json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=True,
        allow_nan=False,
    ).encode("utf-8")


def compute_ir_handle(prefix: str, model: StrictModel) -> str:
    """Compute immutable sha256 content-addressed handle '<prefix>_sha256:<hex>'."""
    clean_prefix = prefix.rstrip(":").removesuffix("_sha256")
    digest = hashlib.sha256(canonical_json_bytes(model)).hexdigest()
    return f"{clean_prefix}_sha256:{digest}"


def transform_schema_for_anthropic(schema: dict[str, Any]) -> dict[str, Any]:
    """Transform a Draft 2020-12 JSON Schema for strict structured-output APIs.

    Moves unsupported numeric/string constraint keywords into field descriptions
    and guarantees explicit additionalProperties: false on all object schemas.
    """
    transformed = copy.deepcopy(schema)

    def _visit(node: Any) -> None:
        if isinstance(node, dict):
            notes: list[str] = []
            for kw in _RELOCATABLE_CONSTRAINT_KEYWORDS:
                if kw in node:
                    val = node.pop(kw)
                    notes.append(f"{kw}={val}")

            if "maxItems" in node:
                notes.append(f"maxItems={node.pop('maxItems')}")
            if "minItems" in node and isinstance(node["minItems"], int) and node["minItems"] > 1:
                notes.append(f"minItems={node.pop('minItems')}")

            if notes:
                note_str = f"[constraints: {', '.join(notes)}]"
                existing = node.get("description")
                if isinstance(existing, str) and existing:
                    node["description"] = f"{existing} {note_str}"
                else:
                    node["description"] = note_str

            if node.get("type") == "object" and "additionalProperties" not in node:
                node["additionalProperties"] = False

            for val in node.values():
                _visit(val)
        elif isinstance(node, list):
            for item in node:
                _visit(item)

    _visit(transformed)
    return transformed


def desugar_prefix_items(schema: dict[str, Any]) -> dict[str, Any]:
    """Desugar Draft 2020-12 'prefixItems' tuples into closed object schemas."""
    cloned = copy.deepcopy(schema)

    def _tuple_field_names(prop_name: str | None, arity: int) -> list[str]:
        if arity == 2:
            if prop_name in _TUPLE_PAIR_PROPERTY_NAMES:
                return ["edit_id", "boundary_id"]
            if prop_name == "value_map":
                return ["source_values", "target_value"]
            if prop_name == "partition_map":
                return ["values", "label"]
        return [f"item_{idx}" for idx in range(arity)]

    def _visit(node: Any, prop_name: str | None) -> Any:
        if isinstance(node, dict):
            if "prefixItems" in node and isinstance(node["prefixItems"], list):
                prefix_items = node.pop("prefixItems")
                node.pop("minItems", None)
                node.pop("maxItems", None)
                names = _tuple_field_names(prop_name, len(prefix_items))
                props: dict[str, Any] = {}
                for fname, item_schema in zip(names, prefix_items):
                    props[fname] = _visit(item_schema, None)
                new_obj: dict[str, Any] = {
                    k: _visit(v, None)
                    for k, v in node.items()
                    if k not in ("type", "items")
                }
                new_obj["type"] = "object"
                new_obj["properties"] = props
                new_obj["required"] = names
                new_obj["additionalProperties"] = False
                return new_obj

            out: dict[str, Any] = {}
            for k, v in node.items():
                if k == "properties" and isinstance(v, dict):
                    out[k] = {pk: _visit(pv, pk) for pk, pv in v.items()}
                elif k in ("items", "anyOf", "oneOf", "allOf"):
                    out[k] = _visit(v, prop_name)
                else:
                    out[k] = _visit(v, None)
            return out

        if isinstance(node, list):
            return [_visit(item, prop_name) for item in node]
        return node

    result = _visit(cloned, None)
    assert isinstance(result, dict)
    return result


def _collect_schema_stats(schema: dict[str, Any], name: str) -> dict[str, Any]:
    Draft202012Validator.check_schema(schema)

    stats: dict[str, Any] = {
        "name": name,
        "bytes": len(json.dumps(schema)),
        "defs_count": len(schema.get("$defs", {})),
        "total_properties": 0,
        "optional_properties": 0,
        "union_properties": 0,
        "oneOf_count": 0,
        "anyOf_count": 0,
        "discriminator_count": 0,
        "missing_additional_props_false": 0,
        "dict_additional_props_schema": 0,
        "default_keyword_count": 0,
        "numeric_string_constraints": 0,
        "prefix_items_count": 0,
        "max_static_depth": 0,
        "has_ref_cycle": False,
        "root_is_object": (
            schema.get("type") == "object"
            and "anyOf" not in schema
            and "oneOf" not in schema
        ),
    }

    defs = schema.get("$defs", {})
    ref_graph: dict[str, set[str]] = {k: set() for k in defs}

    def collect_refs(obj: Any, cur_def: str | None) -> None:
        if isinstance(obj, dict):
            ref = obj.get("$ref")
            if isinstance(ref, str):
                if ref == "#":
                    stats["has_ref_cycle"] = True
                elif ref.startswith("#/$defs/") and cur_def is not None:
                    target = ref[len("#/$defs/"):]
                    ref_graph.setdefault(cur_def, set()).add(target)
            for v in obj.values():
                collect_refs(v, cur_def)
        elif isinstance(obj, list):
            for v in obj:
                collect_refs(v, cur_def)

    for dname, dval in defs.items():
        collect_refs(dval, dname)

    visiting: set[str] = set()
    visited: set[str] = set()

    def has_cycle(u: str) -> bool:
        visiting.add(u)
        for w in ref_graph.get(u, ()):
            if w in visiting:
                return True
            if w not in visited and has_cycle(w):
                return True
        visiting.remove(u)
        visited.add(u)
        return False

    for dname in list(ref_graph.keys()):
        if dname not in visited and has_cycle(dname):
            stats["has_ref_cycle"] = True

    def walk(node: Any, depth: int) -> None:
        if depth > stats["max_static_depth"]:
            stats["max_static_depth"] = depth
        if isinstance(node, dict):
            if "oneOf" in node:
                stats["oneOf_count"] += 1
            if "anyOf" in node:
                stats["anyOf_count"] += 1
            if "discriminator" in node:
                stats["discriminator_count"] += 1
            if "default" in node:
                stats["default_keyword_count"] += 1
            if "prefixItems" in node:
                stats["prefix_items_count"] += 1
            for kw in _RELOCATABLE_CONSTRAINT_KEYWORDS:
                if kw in node:
                    stats["numeric_string_constraints"] += 1
            if node.get("type") == "object":
                ap = node.get("additionalProperties", None)
                if ap is not False:
                    if isinstance(ap, dict):
                        stats["dict_additional_props_schema"] += 1
                    else:
                        stats["missing_additional_props_false"] += 1
                props = node.get("properties", {})
                req = set(node.get("required", []))
                stats["total_properties"] += len(props)
                for pk, pv in props.items():
                    if pk not in req:
                        stats["optional_properties"] += 1
                    if isinstance(pv, dict) and (
                        "anyOf" in pv
                        or "oneOf" in pv
                        or isinstance(pv.get("type"), list)
                    ):
                        stats["union_properties"] += 1
            for v in node.values():
                walk(v, depth + 1)
        elif isinstance(node, list):
            for v in node:
                walk(v, depth)

    walk(schema, 0)

    stats["opt"] = stats["optional_properties"]
    stats["default"] = stats["default_keyword_count"]
    stats["oneOf"] = stats["oneOf_count"]
    stats["union_param_count"] = stats["union_properties"]

    stats["mcp_2020_12_ok"] = stats["root_is_object"]
    stats["openai_strict_ok"] = (
        stats["root_is_object"]
        and stats["missing_additional_props_false"] == 0
        and stats["dict_additional_props_schema"] == 0
        and stats["optional_properties"] == 0
        and stats["oneOf_count"] == 0
        and stats["discriminator_count"] == 0
        and stats["total_properties"] <= 5000
    )
    stats["anthropic_raw_strict_ok"] = (
        stats["root_is_object"]
        and not stats["has_ref_cycle"]
        and stats["oneOf_count"] == 0
        and stats["missing_additional_props_false"] == 0
        and stats["dict_additional_props_schema"] == 0
        and stats["optional_properties"] <= 24
        and stats["union_properties"] <= 16
        and stats["numeric_string_constraints"] == 0
    )
    llg_ok = (
        stats["oneOf_count"] == 0 and stats["dict_additional_props_schema"] == 0
    )
    stats["llguidance_xgrammar_ok"] = llg_ok
    stats["llguidance_xgrammar2_ok"] = llg_ok
    return stats


def audit_json_schema_invariants(schema: dict[str, Any], name: str = "") -> dict[str, Any]:
    """Audit a Draft 2020-12 schema against invariants I-01 through I-08."""
    stats = _collect_schema_stats(schema, name)

    transformed = transform_schema_for_anthropic(schema)
    tx_stats = _collect_schema_stats(transformed, f"{name}.transformed")
    stats["anthropic_sdk_transformed_ok"] = (
        tx_stats["anthropic_raw_strict_ok"]
        and stats["root_is_object"]
        and not stats["has_ref_cycle"]
        and stats["oneOf_count"] == 0
        and stats["dict_additional_props_schema"] == 0
        and stats["optional_properties"] <= 24
        and stats["union_properties"] <= 16
    )
    return stats


__all__ = [
    "canonical_json_bytes",
    "compute_ir_handle",
    "transform_schema_for_anthropic",
    "desugar_prefix_items",
    "audit_json_schema_invariants",
]
