"""M1: the brought-in files are byte-identical to what the bridge's table names (02_milestones.md, 'What has to
be brought in first'). Each copy's sha256 is asserted against the manifest and the table's prefix; where a source
is present in the working tree (the workspace git does not track), it is checked to be unchanged too."""
from __future__ import annotations

import hashlib
import json
import os

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.join(HERE, "fixtures")
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
MANIFEST = json.load(open(os.path.join(FIX, "MANIFEST.json")))


def sha(p: str) -> str:
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def test_manifest_lists_the_m1_rows() -> None:
    # M4 added X009's rows (for "M4, M6b") and M5 the round 4 M5 references; this test counts the rows M1 brought in
    m1 = [e for e in MANIFEST["files"] if not e["path"].startswith(("brought_in/x009/", "brought_in/round_4_m5/", "brought_in/x003/", "brought_in/x010/",
                                                                        "brought_in/m8_audit/", "brought_in/x005/"))]
    assert len(m1) == 21
    assert {e["for"] for e in m1} == {
        "M1, M2, M5, M6b", "M1 (b)", "M1 (b), probes", "M1 (b), variants", "M1, M5, as references",
        "M1 (b), references for (r2) and (r3)"}


@pytest.mark.parametrize("entry", MANIFEST["files"], ids=lambda e: e["path"])
def test_copy_digest(entry: dict) -> None:
    d = sha(os.path.join(FIX, entry["path"]))
    assert d == entry["sha256"], f"{entry['path']}: {d} is not the manifest's {entry['sha256']}"
    assert d.startswith(entry["table_prefix"]), f"{entry['path']}: {d[:16]} is not the table's {entry['table_prefix']}"


@pytest.mark.parametrize("entry", MANIFEST["files"], ids=lambda e: e["path"])
def test_source_unchanged_where_present(entry: dict) -> None:
    src = os.path.join(REPO, entry["source"])
    if not os.path.exists(src):
        pytest.skip(f"source not in this working tree: {entry['source']}")
    assert sha(src) == entry["sha256"], f"source changed: {entry['source']}"
