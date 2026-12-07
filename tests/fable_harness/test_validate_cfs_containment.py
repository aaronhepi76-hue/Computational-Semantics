"""Tests for the ADR-0006 containment check and the full pandoc citation grammar in
scripts/validate_repo.py (LLM-assisted).

Containment: in review/, reports/ and agenda/, references to the Claude Fable Semantics
and the harness may appear only in the one "## Relation to the semantics and harness
(non-evidential)" section or in "## Review log"; the evidence matrix, chapter digests and
glossary are blind. Citation grammar (Audit 05, finding L2-04): bare @key, @{key} and
YAML nocite keys must pass the same verified-key gate as [@key].
"""

from __future__ import annotations

from pathlib import Path
from types import ModuleType

import pytest

from tests.fable_harness.test_validate_repo import (
    _add_full_synthesis,
    _load_validate_repo,
    _make_minimal_valid_repo,
)

FM = "---\ntitle: Chapter 7\nstatus: draft\nsources: [01_foundations]\n---\n\n"
REL = "## Relation to the semantics and harness (non-evidential)"


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    _make_minimal_valid_repo(tmp_path)
    _add_full_synthesis(tmp_path)
    bib = tmp_path / "bibliography" / "references.bib"
    bib.write_text(
        bib.read_text(encoding="utf-8")
        + "@misc{shaky2020claim,\n  title = {Shaky},\n  year = 2020,\n  verification = {unverifiable},\n}\n",
        encoding="utf-8",
    )
    return tmp_path


def _run(mod: ModuleType, root: Path) -> tuple[int, list[str]]:
    rc = mod.main([], root=root)
    return rc, list(mod.errors)


def _write(root: Path, rel: str, text: str) -> None:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def test_fixture_repo_is_clean(repo: Path) -> None:
    mod = _load_validate_repo()
    rc, errs = _run(mod, repo)
    assert rc == 0, errs


# --- citation grammar -------------------------------------------------------------


@pytest.mark.parametrize(
    "body, bad_key",
    [
        ("As @invented2099fake argues [Marr:C].\n", "invented2099fake"),
        ("See @{invented2099fake} [Marr:C].\n", "invented2099fake"),
        ("See [@{invented2099fake}] [Marr:C].\n", "invented2099fake"),
        ("As @shaky2020claim argues [Marr:C].\n", "shaky2020claim"),
        ("Claim [Marr:C] [see @fodor1975language, p. 7; -@invented2099fake].\n", "invented2099fake"),
    ],
)
def test_bare_and_braced_citations_pass_the_verified_key_gate(repo: Path, body: str, bad_key: str) -> None:
    _write(repo, "review/07_chapter.md", FM + body)
    mod = _load_validate_repo()
    rc, errs = _run(mod, repo)
    assert rc == 1
    assert any(f"@{bad_key}" in e and "07_chapter.md" in e for e in errs), errs


def test_nocite_keys_and_nocite_all_are_checked(repo: Path) -> None:
    _write(
        repo,
        "reports/r.md",
        "---\ntitle: R\nstatus: draft\nsources: [01]\nnocite: |\n  @invented2099fake\n---\n\nText.\n",
    )
    _write(repo, "agenda/a.md", "---\ntitle: A\nstatus: draft\nsources: [01]\nnocite: \"@*\"\n---\n\nText.\n")
    mod = _load_validate_repo()
    rc, errs = _run(mod, repo)
    assert rc == 1
    assert any("reports/r.md" in e and "@invented2099fake" in e for e in errs), errs
    assert any("agenda/a.md" in e and "nocite @*" in e for e in errs), errs


def test_non_citation_at_signs_are_ignored(repo: Path) -> None:
    body = (
        "Mail a.b@example.com or <x@y.org>. An escaped \\@home is text [Marr:C].\n"
        "Code `@decorator` and a link [post](https://medium.com/@user) and <https://x.org/@y>.\n"
        "<!-- [@hidden2000] -->\n"
        "```\n@pytest.fixture\n```\n"
        "As @fodor1975language argued.\n"
    )
    _write(repo, "review/07_chapter.md", FM + body)
    mod = _load_validate_repo()
    rc, errs = _run(mod, repo)
    assert rc == 0, errs


def test_cited_keys_unit() -> None:
    mod = _load_validate_repo()
    assert mod.cited_keys("As shown by @smith2001.") == {"smith2001"}
    assert mod.cited_keys("@doe:2001.a-b+c here") == {"doe:2001.a-b+c"}
    assert mod.cited_keys("[@a1; @b2]") == {"a1", "b2"}
    assert mod.cited_keys("nocite: '@*'") == {"*"}
    assert mod.cited_keys("x@y.com") == set()


# --- containment (ADR-0006) -------------------------------------------------------


def test_semantics_reference_outside_marked_section_is_an_error(repo: Path) -> None:
    _write(repo, "review/07_chapter.md", FM + "# Ch\n\nThis supports CFS clause 3 [Marr:C] [@fodor1975language].\n")
    mod = _load_validate_repo()
    rc, errs = _run(mod, repo)
    assert rc == 1
    assert any("07_chapter.md" in e and "'CFS'" in e and "ADR-0006" in e for e in errs), errs


@pytest.mark.parametrize(
    "token",
    ["CFS-IR", "Claude Fable Semantics", "src/fable_harness", "strengthened_v1", "semantics/spec/02.md", "../semantics/research/x.md"],
)
def test_each_token_family_is_caught_outside_the_section(repo: Path, token: str) -> None:
    _write(repo, "reports/report.md", "---\ntitle: R\nstatus: draft\nsources: [01]\n---\n\nSee " + token + ".\n")
    mod = _load_validate_repo()
    rc, errs = _run(mod, repo)
    assert rc == 1, token
    assert any("reports/report.md" in e and "ADR-0006" in e for e in errs), errs


def test_marked_section_and_review_log_may_refer_to_the_semantics(repo: Path) -> None:
    text = (
        FM
        + "# Ch\n\nLexical semantics/pragmatics and a test harness are generic words [Marr:C].\n\n"
        + "## Open questions\n\nPlain.\n\n"
        + REL
        + "\n\nThe evidence constrains CFS and `src/fable_harness` (strict_baseline) [@fodor1975language].\n\n"
        + "### A sub-heading stays inside\n\nClaude Fable and semantics/claude_fable_semantics.md.\n\n"
        + "## Review log\n\n- Moved a CFS remark into the relation section.\n"
    )
    _write(repo, "review/07_chapter.md", text)
    _write(repo, "agenda/research_agenda.md", "---\ntitle: A\nstatus: draft\nsources: [01]\n---\n\nPlain.\n\n" + REL + "\n\nCFS.\n")
    mod = _load_validate_repo()
    rc, errs = _run(mod, repo)
    assert rc == 0, errs


def test_section_after_the_marked_section_is_outside_again(repo: Path) -> None:
    text = FM + "Body [Marr:C].\n\n" + REL + "\n\nCFS here is fine.\n\n## Open questions\n\nDoes CFS hold?\n"
    _write(repo, "review/07_chapter.md", text)
    mod = _load_validate_repo()
    rc, errs = _run(mod, repo)
    assert rc == 1
    line = text.split("\n").index("Does CFS hold?") + 1
    cfs_errs = [e for e in errs if "'CFS'" in e]
    assert len(cfs_errs) == 1 and f"line {line}:" in cfs_errs[0], errs


def test_heading_in_fenced_code_does_not_open_the_section(repo: Path) -> None:
    text = FM + "Body [Marr:C].\n\n```\n" + REL + "\n```\n\nCFS leaks here.\n"
    _write(repo, "review/07_chapter.md", text)
    mod = _load_validate_repo()
    rc, errs = _run(mod, repo)
    assert rc == 1
    assert any("'CFS'" in e for e in errs), errs


def test_front_matter_counts_as_outside(repo: Path) -> None:
    _write(repo, "review/07_chapter.md", "---\ntitle: CFS and the brain\nstatus: draft\nsources: [01]\n---\n\nBody [Marr:C].\n")
    mod = _load_validate_repo()
    rc, errs = _run(mod, repo)
    assert rc == 1
    assert any("line 2" in e and "'CFS'" in e for e in errs), errs


def test_two_marked_sections_are_an_error(repo: Path) -> None:
    text = FM + "Body [Marr:C].\n\n" + REL + "\n\nA.\n\n## Summary\n\nB.\n\n" + REL + "\n\nC.\n"
    _write(repo, "review/07_chapter.md", text)
    mod = _load_validate_repo()
    rc, errs = _run(mod, repo)
    assert rc == 1
    assert any("at most one is allowed" in e for e in errs), errs


@pytest.mark.parametrize(
    "rel_path",
    ["bibliography/evidence_matrix.md", "bibliography/evidence_matrix/E01_x.md", "review/digests/07_digest.md", "docs/02_glossary.md"],
)
def test_blind_layers_refuse_references_and_the_section(repo: Path, rel_path: str) -> None:
    fm = "---\ntitle: X\nstatus: draft\nsources: [01]\n---\n\n"
    _write(repo, rel_path, fm + "Entry [Marr:C] [@fodor1975language].\n\n" + REL + "\n\nCFS.\n")
    mod = _load_validate_repo()
    rc, errs = _run(mod, repo)
    assert rc == 1
    name = Path(rel_path).name
    assert any(name in e and "must not refer" in e for e in errs), errs
    assert any(name in e and "'CFS'" in e for e in errs), errs


def test_near_miss_heading_does_not_count_as_the_marked_section(repo: Path) -> None:
    text = FM + "Body [Marr:C].\n\n## Relation to CFS\n\nCFS.\n"
    _write(repo, "review/07_chapter.md", text)
    mod = _load_validate_repo()
    rc, errs = _run(mod, repo)
    assert rc == 1
    assert sum("'CFS'" in e for e in errs) == 2, errs
