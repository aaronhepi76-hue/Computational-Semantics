"""Tests for the ADR-0006 containment check and the full pandoc citation grammar in
scripts/validate_repo.py (LLM-assisted).

Containment: in review/, reports/ and agenda/, references to the Claude Fable Semantics
and the harness may appear only in the one "## Relation to the semantics and harness
(non-evidential)" section or in "## Review log"; the evidence matrix, chapter digests and
glossary are blind. Citation grammar (Audit 05, finding L2-04): bare @key, @{key} and
YAML nocite keys must pass the same verified-key gate as [@key].

The validator uses pandoc's parse when pandoc is on PATH and an approximate scanner
otherwise. Tests marked BOTH run in both modes; tests in the "pandoc only" block are
regressions for cases only pandoc's parse gets right, and are skipped without pandoc.
"""

from __future__ import annotations

from pathlib import Path
import shutil
from types import ModuleType

import pytest

from tests.fable_harness.test_validate_repo import (
    _add_full_synthesis,
    _load_validate_repo,
    _make_minimal_valid_repo,
)

FM = "---\ntitle: Chapter 7\nstatus: draft\nsources: [01_foundations]\n---\n\n"
REL = "## Relation to the semantics and harness (non-evidential)"
HAVE_PANDOC = shutil.which("pandoc") is not None
needs_pandoc = pytest.mark.skipif(not HAVE_PANDOC, reason="pandoc is not on PATH")
BOTH = pytest.mark.parametrize(
    "mode", [pytest.param("pandoc", marks=needs_pandoc), "fallback"]
)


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


def _load(mode: str) -> ModuleType:
    mod = _load_validate_repo()
    if mode == "fallback":
        mod.PANDOC = None
    else:
        assert mod.PANDOC is not None
    return mod


def _run(mod: ModuleType, root: Path) -> tuple[int, list[str]]:
    rc = mod.main([], root=root)
    return rc, list(mod.errors)


def _write(root: Path, rel: str, text: str) -> None:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def _check(root: Path, rel: str, text: str, mode: str = "pandoc") -> tuple[int, list[str]]:
    _write(root, rel, text)
    return _run(_load(mode), root)


@BOTH
def test_fixture_repo_is_clean(repo: Path, mode: str) -> None:
    rc, errs = _run(_load(mode), repo)
    assert rc == 0, errs


def test_missing_pandoc_is_a_warning_or_with_flag_an_error(repo: Path) -> None:
    mod = _load("fallback")
    assert mod.main([], root=repo) == 0
    assert any("pandoc not found" in w for w in mod.warnings)
    mod = _load("fallback")
    assert mod.main(["--require-pandoc"], root=repo) == 1
    assert any("pandoc not found" in e for e in mod.errors)


# --- citation grammar (BOTH) --------------------------------------------------------


@BOTH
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
def test_bare_and_braced_citations_pass_the_verified_key_gate(repo: Path, mode: str, body: str, bad_key: str) -> None:
    rc, errs = _check(repo, "review/07_chapter.md", FM + body, mode)
    assert rc == 1
    assert any(f"@{bad_key}" in e and "07_chapter.md" in e for e in errs), errs


@BOTH
def test_nocite_keys_and_nocite_all_are_checked(repo: Path, mode: str) -> None:
    _write(
        repo,
        "reports/r.md",
        "---\ntitle: R\nstatus: draft\nsources: [01]\nnocite: |\n  @invented2099fake\n---\n\nText.\n",
    )
    _write(repo, "agenda/a.md", "---\ntitle: A\nstatus: draft\nsources: [01]\nnocite: \"@*\"\n---\n\nText.\n")
    rc, errs = _run(_load(mode), repo)
    assert rc == 1
    assert any("reports/r.md" in e and "@invented2099fake" in e for e in errs), errs
    assert any("agenda/a.md" in e and "nocite @*" in e for e in errs), errs


@BOTH
def test_non_citation_at_signs_are_ignored(repo: Path, mode: str) -> None:
    body = (
        "Mail a.b@example.com or <x@y.org>. An escaped \\@home is text [Marr:C].\n"
        "Code `@decorator` and a link [post](https://medium.com/@user) and <https://x.org/@y>.\n"
        "<!-- [@hidden2000] -->\n"
        "```\n@pytest.fixture\n```\n"
        "As @fodor1975language argued.\n"
    )
    rc, errs = _check(repo, "review/07_chapter.md", FM + body, mode)
    assert rc == 0, errs


def test_cited_keys_fallback_unit() -> None:
    mod = _load_validate_repo()
    assert mod.cited_keys("As shown by @smith2001.") == {"smith2001"}
    assert mod.cited_keys("@doe:2001.a-b+c here") == {"doe:2001.a-b+c"}
    assert mod.cited_keys("[@a1; @b2]") == {"a1", "b2"}
    assert mod.cited_keys("nocite: '@*'") == {"*"}
    assert mod.cited_keys("x@y.com") == set()


# --- containment (BOTH) -------------------------------------------------------------


@BOTH
def test_semantics_reference_outside_marked_section_is_an_error(repo: Path, mode: str) -> None:
    rc, errs = _check(
        repo, "review/07_chapter.md", FM + "# Ch\n\nThis supports CFS clause 3 [Marr:C] [@fodor1975language].\n", mode
    )
    assert rc == 1
    assert any("07_chapter.md" in e and "'CFS'" in e and "ADR-0006" in e for e in errs), errs


@BOTH
@pytest.mark.parametrize(
    "token",
    [
        "CFS-IR",
        "Claude Fable Semantics",
        "src/fable_harness",
        "strengthened_v1",
        "strict_baseline",
        "semantics/spec/02.md",
        "../semantics/research/x.md",
        "semantics/crosswalk/ch07.md",
        "semantics/index.md",
        "Claude-Fable",
        "the fable-harness",
    ],
)
def test_each_token_family_is_caught_outside_the_section(repo: Path, mode: str, token: str) -> None:
    rc, errs = _check(repo, "reports/report.md", "---\ntitle: R\nstatus: draft\nsources: [01]\n---\n\nSee " + token + ".\n", mode)
    assert rc == 1, token
    assert any("reports/report.md" in e and "ADR-0006" in e for e in errs), errs


@BOTH
@pytest.mark.parametrize(
    "text",
    [
        "Lexical semantics/pragmatics and a test harness are generic words.",
        "Course notes: [semantics course](https://example.edu/courses/semantics/).",
        "We compare against a strict baseline.",
        "Cubic feet per second (cfs) is a unit.",
    ],
)
def test_generic_words_are_not_flagged(repo: Path, mode: str, text: str) -> None:
    rc, errs = _check(repo, "reports/report.md", "---\ntitle: R\nstatus: draft\nsources: [01]\n---\n\n" + text + "\n", mode)
    assert rc == 0, errs


@BOTH
def test_marked_section_and_review_log_may_refer_to_the_semantics(repo: Path, mode: str) -> None:
    text = (
        FM
        + "# Ch\n\nPlain prose [Marr:C].\n\n"
        + "## Open questions\n\nPlain.\n\n"
        + REL
        + "\n\nThe evidence constrains CFS and `src/fable_harness` (strict_baseline) [@fodor1975language].\n\n"
        + "### A sub-heading stays inside\n\nClaude Fable and semantics/claude_fable_semantics.md.\n\n"
        + "## Review log\n\n- Moved a CFS remark into the relation section.\n"
    )
    _write(repo, "review/07_chapter.md", text)
    _write(repo, "agenda/research_agenda.md", "---\ntitle: A\nstatus: draft\nsources: [01]\n---\n\nPlain.\n\n" + REL + "\n\nCFS.\n")
    rc, errs = _run(_load(mode), repo)
    assert rc == 0, errs


@BOTH
def test_section_after_the_marked_section_is_outside_again(repo: Path, mode: str) -> None:
    text = FM + "Body [Marr:C].\n\n" + REL + "\n\nCFS here is fine.\n\n## Open questions\n\nDoes CFS hold?\n"
    rc, errs = _check(repo, "review/07_chapter.md", text, mode)
    assert rc == 1
    assert sum("'CFS'" in e for e in errs) == 1, errs


@BOTH
def test_heading_in_fenced_code_does_not_open_the_section(repo: Path, mode: str) -> None:
    text = FM + "Body [Marr:C].\n\n```\n" + REL + "\n```\n\nCFS leaks here.\n"
    rc, errs = _check(repo, "review/07_chapter.md", text, mode)
    assert rc == 1
    assert any("'CFS'" in e for e in errs), errs


@BOTH
def test_front_matter_counts_as_outside(repo: Path, mode: str) -> None:
    rc, errs = _check(repo, "review/07_chapter.md", "---\ntitle: CFS and the brain\nstatus: draft\nsources: [01]\n---\n\nBody [Marr:C].\n", mode)
    assert rc == 1
    assert any("'CFS'" in e for e in errs), errs


@BOTH
def test_two_marked_sections_are_an_error(repo: Path, mode: str) -> None:
    text = FM + "Body [Marr:C].\n\n" + REL + "\n\nA.\n\n## Review log\n\nB.\n\n" + REL + "\n\nC.\n"
    rc, errs = _check(repo, "review/07_chapter.md", text, mode)
    assert rc == 1
    assert any("at most one is allowed" in e for e in errs), errs


@BOTH
@pytest.mark.parametrize(
    "rel_path",
    ["bibliography/evidence_matrix.md", "bibliography/evidence_matrix/E01_x.md", "review/digests/07_digest.md", "docs/02_glossary.md"],
)
def test_blind_layers_refuse_references_and_the_section(repo: Path, mode: str, rel_path: str) -> None:
    fm = "---\ntitle: X\nstatus: draft\nsources: [01]\n---\n\n"
    rc, errs = _check(repo, rel_path, fm + "Entry [Marr:C] [@fodor1975language].\n\n" + REL + "\n\nCFS.\n", mode)
    assert rc == 1
    name = Path(rel_path).name
    assert any(name in e and "must not refer" in e for e in errs), errs
    assert any(name in e and "'CFS'" in e for e in errs), errs


@BOTH
def test_near_miss_heading_does_not_count_as_the_marked_section(repo: Path, mode: str) -> None:
    text = FM + "Body [Marr:C].\n\n## Relation to CFS\n\nCFS.\n"
    rc, errs = _check(repo, "review/07_chapter.md", text, mode)
    assert rc == 1
    assert sum("'CFS'" in e for e in errs) == 2, errs


@BOTH
def test_review_log_heading_must_be_exact(repo: Path, mode: str) -> None:
    text = FM + "Body [Marr:C].\n\n## Review log of how this evidence bears on CFS\n\nCFS is supported.\n"
    rc, errs = _check(repo, "review/07_chapter.md", text, mode)
    assert rc == 1
    assert sum("'CFS'" in e for e in errs) == 2, errs


@BOTH
def test_tokens_split_across_lines_are_caught(repo: Path, mode: str) -> None:
    text = FM + "Claim [Marr:C] supports the Claude\nFable Semantics and the fable\nharness.\n"
    rc, errs = _check(repo, "review/07_chapter.md", text, mode)
    assert rc == 1
    assert any("Claude" in e and "Fable" in e for e in errs), errs
    assert any("fable" in e and "harness" in e for e in errs), errs


@BOTH
@pytest.mark.parametrize("token", ["Claude\u00a0Fable", "C\u00adFS", "C\u200bFS"])
def test_unicode_disguised_tokens_are_caught(repo: Path, mode: str, token: str) -> None:
    rc, errs = _check(repo, "review/07_chapter.md", FM + f"Claim [Marr:C] about {token}.\n", mode)
    assert rc == 1, token


# --- pandoc only: regressions found by adversarial probes ---------------------------


@needs_pandoc
@pytest.mark.parametrize(
    "body",
    [
        # a code span wrapped across a line break must not hide a citation after it
        "Claim [Marr:C] uses the `rule\nlearner` model; see @shaky2020claim and `x`.\n",
        # an unclosed fence is a paragraph, not code
        "Para [Marr:C].\n\n```\n\nSee @shaky2020claim.\n",
        "Para [Marr:C].\n\n```inline``` See @shaky2020claim.\n",
        # an HTML comment opener inside code is not a comment
        "Use `<!--` to open [Marr:C]. See @shaky2020claim.\nClose it with `-->`.\n",
        # citations directly after @, _, an escaped backslash, or another citation
        "See @@shaky2020claim [Marr:C].\n",
        "See _@shaky2020claim [Marr:C].\n",
        "See @fodor1975language@shaky2020claim [Marr:C].\n",
        # a key with // or :/ is a different key from its verified prefix
        "See @fodor1975language//x [Marr:C].\n",
        # stray ] before ( is not a link target
        "Text \\](@shaky2020claim) here [Marr:C].\n",
    ],
)
def test_pandoc_citation_bypasses_are_closed(repo: Path, body: str) -> None:
    rc, errs = _check(repo, "review/07_chapter.md", FM + body)
    assert rc == 1, errs
    assert any("07_chapter.md" in e and "cites @" in e for e in errs), errs


@needs_pandoc
@pytest.mark.parametrize(
    "front",
    [
        'nocite: "\\x40*"\n',
        'title: "On \\x40shaky2020claim"\n',
        'abstract: "See \\x40shaky2020claim"\n',
        'nocite: ["@shaky2020claim"]\n',
    ],
)
def test_yaml_escaped_citations_are_caught(repo: Path, front: str) -> None:
    text = "---\ntitle: Chapter 7\nstatus: draft\nsources: [01_foundations]\n" + front + "---\n\nClaim [Marr:C].\n"
    text = text.replace("title: Chapter 7\n", "", 1) if front.startswith("title:") else text
    rc, errs = _check(repo, "review/07_chapter.md", text)
    assert rc == 1, errs


@needs_pandoc
def test_empty_braced_key_is_an_error(repo: Path) -> None:
    rc, errs = _check(repo, "review/07_chapter.md", FM + "See @{} [Marr:C].\n")
    assert rc == 1
    assert any("empty citation key" in e for e in errs), errs


@needs_pandoc
@pytest.mark.parametrize(
    "body",
    [
        "(@donkey) Every farmer who owns a donkey beats it [Marr:C].\n\nAs (@donkey) shows, the pronoun covaries.\n",
        "Text [Marr:C].\n\n    @dataclass\n    class A: pass\n\nMore.\n",
        "In hybrid logic $@_i \\varphi$ names a world [Marr:C].\n",
        "See the [post](https://medium.com/@arcprize/arc-agi-2 'ARC-AGI-2') [Marr:C].\n",
        "A [blog post][bp] [Marr:C].\n\n[bp]: https://medium.com/@arcprize/arc-agi-2\n",
        "Claim [Marr:C]. Run `python -m probe --owner\n@alice` on the set.\n",
        "<pre>\n@dataclass\n</pre>\n\nText [Marr:C].\n",
        "Claim [Marr:C]. We report **pass**@k throughout.\n",
    ],
)
def test_pandoc_has_no_citation_false_positives(repo: Path, body: str) -> None:
    rc, errs = _check(repo, "review/07_chapter.md", FM + body)
    assert rc == 0, errs


@needs_pandoc
@pytest.mark.parametrize(
    "body",
    [
        # a commented-out relation heading opens no section
        "## Findings\n\nClaim [Marr:C].\n\n<!--\n" + REL + "\n-->\n\nThis supports CFS.\n",
        # a setext heading ends the relation section
        REL + "\n\nOk.\n\nFindings\n--------\n\nClaim [Marr:C] supports CFS.\n",
        # footnote and reference-link definitions count where they are used
        "## Findings\n\nClaim [Marr:C].[^c]\n\n" + REL + "\n\nOk.\n\n[^c]: This is CFS clause 3.\n",
        "## Findings\n\nSee [the theory][t] [Marr:C].\n\n" + REL + "\n\nOk.\n\n[t]: semantics/claude_fable_semantics.md\n",
        # a mid-document YAML block is metadata, outside every section
        "## Findings\n\nClaim [Marr:C].\n\n" + REL + "\n\n---\nabstract: CFS is supported.\n...\n",
        # unclosed or inline tilde fences do not hide later headings
        REL + "\n\n~~~ok~~~\n\n## Findings\n\nClaim [Marr:C] supports CFS.\n",
        # *Claude* Fable and HTML entities
        "## Findings\n\nClaim [Marr:C] on *Claude* Fable.\n",
        "## Findings\n\nClaim [Marr:C] on C&#70;S.\n",
    ],
)
def test_pandoc_containment_bypasses_are_closed(repo: Path, body: str) -> None:
    rc, errs = _check(repo, "review/07_chapter.md", FM + body)
    assert rc == 1, errs
    assert any("ADR-0006" in e for e in errs), errs


@needs_pandoc
def test_relation_heading_with_attributes_is_accepted(repo: Path) -> None:
    text = FM + "Body [Marr:C].\n\n## Open questions\n\nQ.\n\n" + REL + " {#sec:relation}\n\nCFS Definition 3.\n"
    rc, errs = _check(repo, "review/07_chapter.md", text)
    assert rc == 0, errs


@needs_pandoc
def test_only_allowed_sections_may_follow_the_relation_section(repo: Path) -> None:
    ok = (
        "---\ntitle: R\nstatus: draft\nsources: [01]\n---\n\nBody.\n\n" + REL + "\n\nCFS.\n\n"
        "## Method and review note\n\nLLM-assisted.\n\n## References\n"
    )
    rc, errs = _check(repo, "reports/report.md", ok)
    assert rc == 0, errs
    bad = FM + "Body [Marr:C].\n\n" + REL + "\n\nCFS.\n\n## Summary\n\nPlain.\n"
    rc, errs = _check(repo, "review/07_chapter.md", bad)
    assert rc == 1
    assert any("'Summary' follows" in e for e in errs), errs


@needs_pandoc
def test_unparseable_front_matter_is_an_error(repo: Path) -> None:
    rc, errs = _check(repo, "review/07_chapter.md", "---\ntitle: [unclosed\nstatus: draft\nsources: [01]\n---\n\nBody [Marr:C].\n")
    assert rc == 1
    assert any("pandoc could not parse" in e for e in errs), errs
