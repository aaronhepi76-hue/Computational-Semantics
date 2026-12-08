"""CI enforcement gate for tests/fable_harness/normative_coverage.json against Spec 03 §8 (B167-173)."""

from __future__ import annotations

import ast
import importlib
import inspect
import json
from pathlib import Path
import re
from typing import Any
from urllib.parse import unquote

REPO_ROOT = Path(__file__).resolve().parents[2]
MANIFEST_PATH = REPO_ROOT / "tests" / "fable_harness" / "normative_coverage.json"
SPEC_03_PATH = REPO_ROOT / "semantics" / "spec" / "03_verification_kernel_and_witness_spec.md"

_ROW_RE = re.compile(r"^\|\s*`([^`]+)`\s*\|")
_BANNED_LLM_MODEL_RE = re.compile(
    r"(?i)\b(?:"
    r"gpt[-\s_]*\d|"
    r"gemini[-\s_]*\d|"
    r"llama[-\s_]*\d|"
    r"qwen[-\s_]*\d|"
    r"deepseek[-\s_]*(?:v|r)?\d|"
    r"mistral[-\s_]*\d|"
    r"claude(?!\s+fable\s+semantics\b)[-\s_]+(?:opus|sonnet|haiku|instant|\d)|"
    r"(?:opus|sonnet|haiku)[-\s_]*\d"
    r")\b"
)

_REQUIRED_ENTRY_KEYS = {
    "normative_id",
    "implementing_test_node_id",
    "milestone",
    "status",
    "waiver_reason",
    "required_assertions",
    "required_in_ci",
}
_ALLOWED_ENTRY_KEYS = _REQUIRED_ENTRY_KEYS | {"sub_benchmarks"}
_ALLOWED_MILESTONES = {"M1", "M2", "M3", "M4", "M5", "M2/M3"}
_ALLOWED_STATUSES = {"present", "pending", "waived"}
_SUB_BENCH_KEYS = {
    "sub_id",
    "milestone",
    "status",
    "implementing_test_node_id",
    "required_assertions",
    "required_in_ci",
}


def _extract_spec03_section8_ids() -> list[str]:
    text = SPEC_03_PATH.read_text(encoding="utf-8")
    in_sec8 = False
    ids: list[str] = []
    for line in text.splitlines():
        if line.startswith("## 8."):
            in_sec8 = True
            continue
        if in_sec8 and line.startswith("## "):
            break
        if in_sec8:
            m = _ROW_RE.match(line)
            if m:
                ids.append(m.group(1))
    return ids


def _assert_runnable_node(node_id: str, *, ast_cache: dict[Path, ast.Module]) -> None:
    assert "::" in node_id, f"Invalid pytest node ID {node_id!r}: missing '::'"
    file_rel, func_name = node_id.split("::", 1)
    assert file_rel.startswith("tests/fable_harness/test_") and file_rel.endswith(".py"), (
        f"Unexpected implementing test path {file_rel!r}"
    )
    file_path = REPO_ROOT / file_rel
    assert file_path.is_file(), f"Implementing test file missing: {file_rel}"

    if file_path not in ast_cache:
        ast_cache[file_path] = ast.parse(file_path.read_text(encoding="utf-8"), filename=str(file_path))
    tree = ast_cache[file_path]

    fn_nodes = [
        node
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == func_name
    ]
    assert len(fn_nodes) == 1, f"Expected top-level def {func_name} in {file_rel}, found {len(fn_nodes)}"
    fn = fn_nodes[0]

    for dec in fn.decorator_list:
        dec_src = ast.unparse(dec)
        assert not any(bad in dec_src for bad in ("skip", "xfail")), (
            f"Required normative test {node_id} has skip/xfail decorator: @{dec_src}"
        )

    for sub in ast.walk(fn):
        if isinstance(sub, ast.Call):
            call_src = ast.unparse(sub.func)
            assert call_src not in {"pytest.skip", "pytest.xfail", "skip", "xfail"}, (
                f"Required normative test {node_id} calls {call_src}()"
            )

    dotted = file_rel[:-3].replace("/", ".")
    mod = importlib.import_module(dotted)
    obj = getattr(mod, func_name, None)
    assert inspect.isfunction(obj), f"{node_id} did not resolve to an importable Python function"


def test_normative_coverage_manifest_bijection_and_ci_gate() -> None:
    spec_ids = _extract_spec03_section8_ids()
    assert len(spec_ids) == 63, f"Expected 63 Spec 03 §8 rows, found {len(spec_ids)}"

    raw_text = MANIFEST_PATH.read_text(encoding="utf-8")
    assert _BANNED_LLM_MODEL_RE.search(raw_text) is None, "Banned LLM model/version string in manifest"
    # Sanity check: theory name is allowed and does not trip banned pattern
    assert _BANNED_LLM_MODEL_RE.search("Claude Fable Semantics") is None

    manifest: dict[str, Any] = json.loads(raw_text)
    assert manifest.get("schema_version") == "1.0"
    assert manifest.get("spec_source") == "semantics/spec/03_verification_kernel_and_witness_spec.md#8"
    assert manifest.get("total_normative_rows") == 63

    entries = manifest.get("entries")
    assert isinstance(entries, list) and len(entries) == 63
    manifest_ids = [e["normative_id"] for e in entries]
    assert len(set(manifest_ids)) == 63, "Duplicate normative_id in manifest"
    assert manifest_ids == spec_ids, "Manifest normative_id sequence diverges from Spec 03 §8"

    ast_cache: dict[Path, ast.Module] = {}
    by_id: dict[str, dict[str, Any]] = {}

    for entry in entries:
        nid = entry["normative_id"]
        by_id[nid] = entry
        keys = set(entry.keys())
        assert _REQUIRED_ENTRY_KEYS <= keys, f"{nid} missing required keys: {_REQUIRED_ENTRY_KEYS - keys}"
        assert keys <= _ALLOWED_ENTRY_KEYS, f"{nid} has unexpected keys: {keys - _ALLOWED_ENTRY_KEYS}"
        if "sub_benchmarks" in entry:
            assert nid == "W4-09", f"Unexpected sub_benchmarks on {nid}"

        milestone = entry["milestone"]
        status = entry["status"]
        waiver_reason = entry["waiver_reason"]
        node_id = entry["implementing_test_node_id"]
        req_assertions = entry["required_assertions"]
        req_in_ci = entry["required_in_ci"]

        assert milestone in _ALLOWED_MILESTONES, f"{nid}: invalid milestone {milestone!r}"
        assert status in _ALLOWED_STATUSES, f"{nid}: invalid status {status!r}"
        assert isinstance(req_assertions, str) and req_assertions.strip(), f"{nid}: empty required_assertions"
        assert isinstance(req_in_ci, bool), f"{nid}: required_in_ci must be bool"

        if status == "waived":
            assert isinstance(waiver_reason, str) and waiver_reason.strip(), (
                f"{nid}: status='waived' requires non-empty waiver_reason"
            )
        else:
            assert waiver_reason is None, f"{nid}: waiver_reason must be null unless status=='waived'"

        # B173 & M1/M2 enforcement
        if milestone in {"M1", "M2", "M2/M3"}:
            assert req_in_ci is True, f"{nid}: {milestone} row must have required_in_ci=True"
            assert status == "present", f"{nid}: {milestone} row must have status='present'"

        if req_in_ci:
            assert status == "present", f"{nid}: required_in_ci=True requires status='present'"
            assert isinstance(node_id, str) and node_id.strip(), (
                f"{nid}: required_in_ci=True requires implementing_test_node_id"
            )

        if status == "present":
            assert isinstance(node_id, str) and node_id.strip()
            _assert_runnable_node(node_id, ast_cache=ast_cache)
        elif status == "pending":
            assert req_in_ci is False
            assert node_id is None

    # Validate W4-09 explicit M2/M3 sub_benchmarks split
    w4_09 = by_id["W4-09"]
    subs = w4_09.get("sub_benchmarks")
    assert isinstance(subs, list) and len(subs) == 8
    m2_subs = [s for s in subs if s["milestone"] == "M2"]
    m3_subs = [s for s in subs if s["milestone"] == "M3"]
    assert len(m2_subs) == 5
    assert len(m3_subs) == 3
    for s in subs:
        assert set(s.keys()) == _SUB_BENCH_KEYS
        assert isinstance(s["required_assertions"], str) and s["required_assertions"].strip()
        assert isinstance(s["required_in_ci"], bool)
        if s["status"] == "present":
            assert s["required_in_ci"] is True
            assert isinstance(s["implementing_test_node_id"], str)
            _assert_runnable_node(s["implementing_test_node_id"], ast_cache=ast_cache)
        else:
            assert s["status"] == "pending"
            assert s["required_in_ci"] is False
            assert s["implementing_test_node_id"] is None

    assert {s["sub_id"] for s in m3_subs} == {
        "W4-09[s_support_cache]",
        "W4-09[k_kind_scaling]",
        "W4-09[equiv_ell_shifts]",
    }

    # Sanity count verification across M1/M2 vs M3 vs W6
    present_rows = [e for e in entries if e["status"] == "present"]
    pending_rows = [e for e in entries if e["status"] == "pending"]
    assert len(present_rows) == 36
    assert len(pending_rows) == 27
    assert "mcp/metamorphic.py" in by_id["W6-Meta"]["required_assertions"]


def _resolve_doc_link(doc_path: Path, target: str) -> Path:
    """Resolve a relative Markdown link target against the linking document's directory.

    Drops any ``#fragment`` and decodes percent-escapes (``%20`` -> space) before resolving.
    """
    path_part = unquote(target.split("#", 1)[0])
    return (doc_path.parent / path_part).resolve()


def test_docs_links_and_llm_attribution_hygiene() -> None:
    """Verify updated docs have zero broken relative links and zero banned LLM model/version strings."""
    link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    doc_paths = [
        REPO_ROOT / "README.md",
        REPO_ROOT / "CHANGELOG.md",
        REPO_ROOT / "semantics" / "README.md",
    ]
    for doc_path in doc_paths:
        text = doc_path.read_text(encoding="utf-8")
        assert _BANNED_LLM_MODEL_RE.search(text) is None, (
            f"Banned LLM model/version string found in {doc_path.relative_to(REPO_ROOT)}"
        )
        if doc_path.name == "CHANGELOG.md":
            continue
        for target in link_re.findall(text):
            if target.startswith(("http://", "https://", "#")):
                continue
            resolved = _resolve_doc_link(doc_path, target)
            assert resolved.exists(), (
                f"Broken relative link {target!r} in {doc_path.relative_to(REPO_ROOT)}"
            )



def test_resolve_doc_link_decodes_percent_escapes(tmp_path: Path) -> None:
    doc = tmp_path / "README.md"
    doc.write_text("x", encoding="utf-8")
    (tmp_path / "reports").mkdir()
    (tmp_path / "reports" / "A report with spaces.md").write_text("x", encoding="utf-8")
    assert _resolve_doc_link(doc, "reports/A%20report%20with%20spaces.md#top").exists()
    assert _resolve_doc_link(doc, "reports/A report with spaces.md").exists()
    assert not _resolve_doc_link(doc, "reports/Missing%20file.md").exists()
