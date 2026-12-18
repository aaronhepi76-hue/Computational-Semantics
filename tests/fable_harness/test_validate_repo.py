"""Comprehensive tests for hardened offline repository checks in scripts/validate_repo.py."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
from types import ModuleType

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
VALIDATE_REPO_PATH = REPO_ROOT / "scripts" / "validate_repo.py"
VERIFY_BIB_PATH = REPO_ROOT / "scripts" / "verify_bib.py"


def _load_validate_repo() -> ModuleType:
    spec = importlib.util.spec_from_file_location("validate_repo_under_test", VALIDATE_REPO_PATH)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _make_minimal_valid_repo(root: Path) -> None:
    """Create minimal valid Layer 1, Layer 2a, and semantics artifacts (Layers 2b-4 absent)."""
    notes_dir = root / "research_notes" / "Symbolic cognition across minds and machines"
    notes_dir.mkdir(parents=True)
    (notes_dir / "01_foundations.md").write_text(
        "---\n"
        'id: "01"\n'
        "slug: foundations\n"
        "title: Foundations\n"
        "status: verified\n"
        "created: 2026-12-05\n"
        "---\n\n"
        "# Foundations\n\n"
        "Symbols compose systematically. [Marr:C] [Evidence:theoretical]\n",
        encoding="utf-8",
    )

    verif_dir = root / "bibliography" / "verification"
    verif_dir.mkdir(parents=True)
    (verif_dir / "01_foundations_p1.json").write_text(
        json.dumps(
            [
                {
                    "key": "fodor1975language",
                    "authors": ["Fodor, Jerry A."],
                    "year": 1975,
                    "title": "The Language of Thought",
                    "status": "verified",
                }
            ]
        ),
        encoding="utf-8",
    )

    sem_dir = root / "semantics"
    sem_verif_dir = sem_dir / "research" / "verification"
    sem_verif_dir.mkdir(parents=True)
    (sem_dir / "README.md").write_text("# Semantics README\n\nNo front matter required.\n", encoding="utf-8")
    (sem_dir / "claude_fable_semantics.md").write_text(
        "---\n"
        "title: Claude Fable Semantics\n"
        "imported: 2026-12-05\n"
        "---\n\n"
        "# Baseline\n",
        encoding="utf-8",
    )
    (sem_verif_dir / "01_cfs.json").write_text(
        json.dumps(
            [
                {
                    "key": "marcus2001algebraic",
                    "authors": ["Marcus, Gary F."],
                    "year": 2001,
                    "title": "The Algebraic Mind",
                    "status": "verified",
                }
            ]
        ),
        encoding="utf-8",
    )


def _add_full_synthesis(root: Path) -> None:
    """Populate Layers 2b-4 + references.bib + glossary with valid verified citations."""
    bib_dir = root / "bibliography"
    bib_dir.mkdir(parents=True, exist_ok=True)
    (bib_dir / "references.bib").write_text(
        "@book{fodor1975language,\n"
        "  author = {Fodor, Jerry A.},\n"
        "  title = {The {Language} of\n    Thought},\n"
        "  year = 1975,\n"
        "  verification = {verified},\n"
        "}\n",
        encoding="utf-8",
    )
    (bib_dir / "evidence_matrix.md").write_text(
        "---\n"
        "title: Evidence matrix\n"
        "status: draft\n"
        "sources:\n"
        "  - 01_foundations\n"
        "---\n\n"
        "Evidence entry [@fodor1975language].\n",
        encoding="utf-8",
    )

    review_dir = root / "review"
    review_dir.mkdir(parents=True, exist_ok=True)
    (review_dir / "01_chapter.md").write_text(
        "---\n"
        "title: Chapter 1\n"
        "status: draft\n"
        "sources: [01_foundations]\n"
        "---\n\n"
        "Claim [Marr:C] [@fodor1975language].\n",
        encoding="utf-8",
    )

    reports_dir = root / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    (reports_dir / "report.md").write_text(
        "---\n"
        "title: Synthesis Report\n"
        "status: draft\n"
        "sources: [01_foundations]\n"
        "---\n\n"
        "Report text [@fodor1975language].\n",
        encoding="utf-8",
    )

    agenda_dir = root / "agenda"
    agenda_dir.mkdir(parents=True, exist_ok=True)
    (agenda_dir / "research_agenda.md").write_text(
        "---\n"
        "title: Research Agenda\n"
        "status: draft\n"
        "sources: [01_foundations]\n"
        "---\n\n"
        "Open questions [@fodor1975language].\n",
        encoding="utf-8",
    )

    docs_dir = root / "docs"
    docs_dir.mkdir(parents=True, exist_ok=True)
    (docs_dir / "02_glossary.md").write_text(
        "---\n"
        "title: Glossary\n"
        "status: draft\n"
        "sources: [01_foundations]\n"
        "---\n\n"
        "Symbol [@fodor1975language].\n",
        encoding="utf-8",
    )


def test_current_repo_passes_default_and_strict_notes() -> None:
    # The live repository's warning count changes as the review pipeline adds
    # layers (for example the "references.bib not found" warning disappears once
    # the bibliography is built), so only the absence of errors is asserted here.
    # Exact warning counts are tested on the tmp_path fixtures.
    vr = _load_validate_repo()
    assert vr.main([], root=REPO_ROOT) == 0
    assert vr.errors == []

    assert vr.main(["--strict-notes"], root=REPO_ROOT) == 0
    assert vr.errors == []


def test_repeated_main_calls_reset_global_errors_and_warnings(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    vr = _load_validate_repo()
    bad_dir = tmp_path / "bad_repo"
    bad_dir.mkdir()
    assert vr.main([], root=bad_dir) == 1
    assert len(vr.errors) >= 1

    good_dir = tmp_path / "good_repo"
    _make_minimal_valid_repo(good_dir)
    assert vr.main([], root=good_dir) == 0
    assert vr.errors == []
    assert len(vr.warnings) == 1

    # Also verify monkeypatching module ROOT works when root=None
    monkeypatch.setattr(vr, "ROOT", good_dir)
    assert vr.main([]) == 0
    assert vr.errors == []
    assert len(vr.warnings) == 1


def test_cli_require_bib_and_require_synthesis_flags(tmp_path: Path) -> None:
    vr = _load_validate_repo()
    repo = tmp_path / "repo"
    _make_minimal_valid_repo(repo)

    assert vr.main([], root=repo) == 0
    assert vr.main(["--require-bib"], root=repo) == 1
    assert vr.main(["--require-synthesis"], root=repo) == 1

    # 0-byte references.bib fails --require-bib
    (repo / "bibliography" / "references.bib").write_text("", encoding="utf-8")
    assert vr.main(["--require-bib"], root=repo) == 1

    # Full synthesis repo passes --require-synthesis
    _add_full_synthesis(repo)
    assert vr.main(["--require-synthesis"], root=repo) == 0
    assert vr.errors == []

    # Subprocess CLI verification on the real repo. Only the exit code and the
    # error count are asserted: the warning count and whether --require-bib or
    # --require-synthesis pass depend on how far the review pipeline has got,
    # and those flags are tested on the fixtures above.
    proc_ok = subprocess.run(
        [sys.executable, str(VALIDATE_REPO_PATH)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc_ok.returncode == 0
    assert " 0 errors; " in proc_ok.stdout


def test_required_layer1_notes_missing_empty_nested_and_strict(tmp_path: Path) -> None:
    vr = _load_validate_repo()

    # Missing research_notes/... fails
    repo1 = tmp_path / "r1"
    _make_minimal_valid_repo(repo1)
    notes_dir1 = repo1 / "research_notes" / vr.TITLE
    (notes_dir1 / "01_foundations.md").unlink()
    notes_dir1.rmdir()
    assert vr.main([], root=repo1) == 1

    # Empty or README.md-only notes dir fails
    repo2 = tmp_path / "r2"
    _make_minimal_valid_repo(repo2)
    notes_dir2 = repo2 / "research_notes" / vr.TITLE
    (notes_dir2 / "01_foundations.md").unlink()
    (notes_dir2 / "README.md").write_text("# Notes index\n", encoding="utf-8")
    assert vr.main([], root=repo2) == 1

    # Nested markdown without front matter caught via .rglob("*.md")
    repo3 = tmp_path / "r3"
    _make_minimal_valid_repo(repo3)
    nested_dir = repo3 / "research_notes" / vr.TITLE / "sub"
    nested_dir.mkdir()
    (nested_dir / "02_nested.md").write_text("# Missing front matter\n", encoding="utf-8")
    assert vr.main([], root=repo3) == 1

    # Unverified note warns in default mode and errors under --strict-notes
    repo4 = tmp_path / "r4"
    _make_minimal_valid_repo(repo4)
    (repo4 / "research_notes" / vr.TITLE / "02_draft.md").write_text(
        "---\n"
        'id: "02"\n'
        "slug: draft\n"
        "title: Draft Note\n"
        "status: draft\n"
        "created: 2026-12-05\n"
        "---\n\n"
        "Claim [Marr:A].\n",
        encoding="utf-8",
    )
    assert vr.main([], root=repo4) == 0
    assert any("not verified" in w for w in vr.warnings)
    assert vr.main(["--strict-notes"], root=repo4) == 1


def test_required_layer2a_verification_missing_empty_or_malformed(tmp_path: Path) -> None:
    vr = _load_validate_repo()

    # Missing bibliography/verification/
    repo1 = tmp_path / "r1"
    _make_minimal_valid_repo(repo1)
    vfile = repo1 / "bibliography" / "verification" / "01_foundations_p1.json"
    vfile.unlink()
    vfile.parent.rmdir()
    assert vr.main([], root=repo1) == 1

    # Empty bibliography/verification/
    repo2 = tmp_path / "r2"
    _make_minimal_valid_repo(repo2)
    (repo2 / "bibliography" / "verification" / "01_foundations_p1.json").unlink()
    assert vr.main([], root=repo2) == 1

    # Non-list JSON
    repo3 = tmp_path / "r3"
    _make_minimal_valid_repo(repo3)
    (repo3 / "bibliography" / "verification" / "01_foundations_p1.json").write_text(
        "{}", encoding="utf-8"
    )
    assert vr.main([], root=repo3) == 1

    # Missing VERIF_FIELDS
    repo4 = tmp_path / "r4"
    _make_minimal_valid_repo(repo4)
    (repo4 / "bibliography" / "verification" / "01_foundations_p1.json").write_text(
        json.dumps([{"key": "x"}]), encoding="utf-8"
    )
    assert vr.main([], root=repo4) == 1


def test_required_semantics_rules_and_readme_exemption(tmp_path: Path) -> None:
    vr = _load_validate_repo()

    # Missing semantics/
    repo1 = tmp_path / "r1"
    _make_minimal_valid_repo(repo1)
    (repo1 / "semantics" / "README.md").unlink()
    (repo1 / "semantics" / "claude_fable_semantics.md").unlink()
    (repo1 / "semantics" / "research" / "verification" / "01_cfs.json").unlink()
    (repo1 / "semantics" / "research" / "verification").rmdir()
    (repo1 / "semantics" / "research").rmdir()
    (repo1 / "semantics").rmdir()
    assert vr.main([], root=repo1) == 1

    # Missing claude_fable_semantics.md
    repo2 = tmp_path / "r2"
    _make_minimal_valid_repo(repo2)
    (repo2 / "semantics" / "claude_fable_semantics.md").unlink()
    (repo2 / "semantics" / "other.md").write_text(
        "---\ntitle: Other\ncreated: 2026-12-05\n---\n", encoding="utf-8"
    )
    assert vr.main([], root=repo2) == 1

    # Nested semantics file missing title or created/imported
    repo3 = tmp_path / "r3"
    _make_minimal_valid_repo(repo3)
    spec_dir = repo3 / "semantics" / "spec"
    spec_dir.mkdir()
    (spec_dir / "bad.md").write_text("---\ntitle:   \n---\n", encoding="utf-8")
    assert vr.main([], root=repo3) == 1

    # Missing / empty / malformed semantics/research/verification/
    repo4 = tmp_path / "r4"
    _make_minimal_valid_repo(repo4)
    (repo4 / "semantics" / "research" / "verification" / "01_cfs.json").unlink()
    assert vr.main([], root=repo4) == 1

    (repo4 / "semantics" / "research" / "verification" / "01_cfs.json").write_text(
        json.dumps([{"key": "x", "authors": []}]), encoding="utf-8"
    )
    assert vr.main([], root=repo4) == 1

    # Valid baseline with README.md lacking front matter passes
    repo5 = tmp_path / "r5"
    _make_minimal_valid_repo(repo5)
    assert vr.main([], root=repo5) == 0


def test_conditional_synthesis_without_bib_and_empty_synthesis_dirs(tmp_path: Path) -> None:
    vr = _load_validate_repo()

    # Synthesis file without references.bib fails even with 0 citations
    for rel_path, content in [
        ("review/01_ch.md", "---\ntitle: C\nstatus: draft\nsources: [01]\n---\n\nText [Marr:C].\n"),
        ("reports/rep.md", "---\ntitle: R\nstatus: draft\nsources: [01]\n---\n\nText.\n"),
        ("agenda/ag.md", "---\ntitle: A\nstatus: draft\nsources: [01]\n---\n\nText.\n"),
        ("bibliography/evidence_matrix.md", "---\ntitle: E\nstatus: draft\nsources: [01]\n---\n\nText.\n"),
        ("bibliography/evidence_matrix/sub/e01.md", "---\ntitle: E\nstatus: draft\nsources: [01]\n---\n\nText.\n"),
        ("docs/02_glossary.md", "---\ntitle: G\nstatus: draft\nsources: [01]\n---\n\nText.\n"),
    ]:
        repo = tmp_path / rel_path.replace("/", "_")
        _make_minimal_valid_repo(repo)
        target = repo / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        assert vr.main([], root=repo) == 1, f"Expected failure for {rel_path} without references.bib"

    # Empty or README-only existing synthesis dir fails even when references.bib exists
    for dir_rel in ("review", "reports", "agenda", "bibliography/evidence_matrix"):
        repo = tmp_path / f"empty_{dir_rel.replace('/', '_')}"
        _make_minimal_valid_repo(repo)
        (repo / "bibliography" / "references.bib").write_text(
            "@book{fodor1975language,\n  title = {The Language of Thought},\n  verification = {verified},\n}\n",
            encoding="utf-8",
        )
        d = repo / dir_rel
        d.mkdir(parents=True, exist_ok=True)
        (d / "README.md").write_text("# Index only\n", encoding="utf-8")
        assert vr.main([], root=repo) == 1, f"Expected failure for empty {dir_rel}"

    # Incremental chapter workflow: review/01.md + references.bib without reports/agenda passes
    inc = tmp_path / "incremental"
    _make_minimal_valid_repo(inc)
    (inc / "bibliography" / "references.bib").write_text(
        "@book{fodor1975language,\n  title = {The Language of Thought},\n  verification = {verified},\n}\n",
        encoding="utf-8",
    )
    (inc / "review").mkdir()
    (inc / "review" / "01_ch.md").write_text(
        "---\ntitle: C\nstatus: draft\nsources: [01]\n---\n\nClaim [Marr:C] [@fodor1975language].\n",
        encoding="utf-8",
    )
    assert vr.main([], root=inc) == 0


def test_rglob_nested_review_marr_citations_and_framing(tmp_path: Path) -> None:
    vr = _load_validate_repo()

    # Nested review/digests/01_digest.md missing Marr tag fails
    repo1 = tmp_path / "nested_marr"
    _make_minimal_valid_repo(repo1)
    _add_full_synthesis(repo1)
    digests = repo1 / "review" / "digests"
    digests.mkdir()
    (digests / "01_digest.md").write_text(
        "---\ntitle: Digest\nstatus: draft\nsources:\n  - 01_foundations\n---\n\nNo Marr tag [@fodor1975language].\n",
        encoding="utf-8",
    )
    assert vr.main([], root=repo1) == 1

    # Nested evidence_matrix/sub/E01.md citing unknown key fails
    repo2 = tmp_path / "nested_ev"
    _make_minimal_valid_repo(repo2)
    _add_full_synthesis(repo2)
    ev_sub = repo2 / "bibliography" / "evidence_matrix" / "sub"
    ev_sub.mkdir(parents=True)
    (ev_sub / "E01.md").write_text(
        "---\ntitle: Ev\nstatus: draft\nsources: [01]\n---\n\nUnknown [@missing2026key].\n",
        encoding="utf-8",
    )
    assert vr.main([], root=repo2) == 1

    # review/README.md alongside valid chapter is skipped; framing term in reports warns with exit 0
    repo3 = tmp_path / "readme_and_framing"
    _make_minimal_valid_repo(repo3)
    _add_full_synthesis(repo3)
    (repo3 / "review" / "README.md").write_text("# Review index\n", encoding="utf-8")
    (repo3 / "reports" / "report.md").write_text(
        "---\ntitle: Rep\nstatus: draft\nsources:\n  - 01_foundations\n---\n\nRefutes bayesian framing [@fodor1975language].\n",
        encoding="utf-8",
    )
    assert vr.main([], root=repo3) == 0
    assert any("framing term 'bayesian'" in w for w in vr.warnings)


def test_parse_bib_multiline_nested_escapes_bare_and_verify_bib_compat(tmp_path: Path) -> None:
    vr = _load_validate_repo()
    bib_path = tmp_path / "test.bib"
    bib_path.write_text(
        "% @article{commented_out, title = {Fake}, year = 1999}\n"
        "@comment{ignore this whole block with {nested} braces}\n"
        '@preamble{"\\newcommand{\\noop}[1]{}"}\n'
        '@string{jnl = "Journal of Semantics"}\n'
        "@book{marcus2001algebraic,\n"
        "  author = {Marcus, Gary F.} # { and Coauthor},\n"
        "  title = {The {Algebraic}\n    {Mind} and \\{Braces\\}},\n"
        "  year = 2001,\n"
        '  note = "Quoted \\"inner\\" {nested} text" # " part2",\n'
        '  device = {12" screen and \\\\},\n'
        "  journal = jnl,\n"
        "  url = {https://example.com/@user,id/paper},\n"
        "  verification = {verified},\n"
        "}\n"
        '@article{chomsky1957syntactic,\n'
        '  author = "Noam Chomsky",\n'
        '  title = "Syntactic Structures",\n'
        "  year = 1957,\n"
        "  verification = {corrected}\n"
        "}\n"
        '@book(parencite2020,\n'
        '  title = "Parenthesized {Entry}",\n'
        '  year = 2020,\n'
        '  verification = {verified},\n'
        ")\n",
        encoding="utf-8",
    )

    errs: list[str] = []
    parsed = vr.parse_bib(bib_path, errors_out=errs)
    assert errs == []
    assert set(parsed.keys()) == {"marcus2001algebraic", "chomsky1957syntactic", "parencite2020"}
    m = parsed["marcus2001algebraic"]
    assert m["_type"] == "book"
    assert m["author"] == "Marcus, Gary F. and Coauthor"
    assert m["title"] == "The {Algebraic} {Mind} and \\{Braces\\}"
    assert m["year"] == "2001"
    assert m["note"] == 'Quoted \\"inner\\" {nested} text part2'
    assert m["device"] == '12" screen and \\\\'
    assert m["journal"] == "jnl"
    assert m["url"] == "https://example.com/@user,id/paper"
    assert m["verification"] == "verified"

    c = parsed["chomsky1957syntactic"]
    assert c["year"] == "1957"
    assert c["verification"] == "corrected"

    p = parsed["parencite2020"]
    assert p["title"] == "Parenthesized {Entry}"
    assert p["year"] == "2020"

    # Duplicate key + unterminated entry diagnostics
    bad_bib = tmp_path / "bad.bib"
    bad_bib.write_text(
        "@article{dup1, year = 2001}\n"
        "@article{dup1, year = 2002}\n"
        "@book{unterm, title = {Missing end\n",
        encoding="utf-8",
    )
    bad_errs: list[str] = []
    vr.parse_bib(bad_bib, errors_out=bad_errs)
    assert any("duplicate key dup1" in e for e in bad_errs)
    assert any("unterminated @book" in e for e in bad_errs)

    # Compatibility with scripts/verify_bib.py 1-arg import and call
    spec_vb = importlib.util.spec_from_file_location("verify_bib_compat_check", VERIFY_BIB_PATH)
    assert spec_vb is not None and spec_vb.loader is not None
    # Verify verify_bib's norm() handles our preserved nested braces cleanly
    sys.path.insert(0, str(REPO_ROOT / "scripts"))
    try:
        vb_mod = importlib.util.module_from_spec(spec_vb)
        spec_vb.loader.exec_module(vb_mod)
        one_arg_bib = vb_mod.parse_bib(bib_path)
        assert set(one_arg_bib.keys()) == {"marcus2001algebraic", "chomsky1957syntactic", "parencite2020"}
        assert vb_mod.norm(one_arg_bib["marcus2001algebraic"]["title"]) == "the algebraic mind and braces"
    finally:
        if str(REPO_ROOT / "scripts") in sys.path:
            sys.path.remove(str(REPO_ROOT / "scripts"))
        sys.modules.pop("validate_repo", None)
