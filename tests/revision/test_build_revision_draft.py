"""Tests for scripts/build_revision_draft.py on small made-up texts and on the real later text."""

from __future__ import annotations

import hashlib
import importlib.util
from pathlib import Path
import subprocess
import sys
from types import ModuleType

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "build_revision_draft.py"
REAL_LATER = REPO_ROOT / "semantics" / "claude_fable_semantics_later_text.md"
REAL_BODY_SHA256 = "bfd540c9d9e85b4ab6cc09b86510adfecdff9599de1c2565bb72a71ed9679c24"
HEADER_LINES_IN_DRAFT = 10  # nine front matter lines and one blank line


def _load() -> ModuleType:
    spec = importlib.util.spec_from_file_location("build_revision_draft_under_test", SCRIPT)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod  # dataclasses need the module registered
    spec.loader.exec_module(mod)
    return mod


brd = _load()


def amendment_text(
    amendment_id: str,
    kind: str,
    old: list[str] | None = None,
    new: list[str] | None = None,
    anchor: list[str] | None = None,
    reason: str = "A reason.",
) -> str:
    out = [
        f"### Amendment {amendment_id}",
        "",
        f"- kind: {kind}",
        "- later lines: 13",
        "- findings: A-01",
        "- decision: wording",
        f"- reason: {reason}",
        "",
    ]
    for label, block in (("ANCHOR", anchor), ("OLD", old), ("NEW", new)):
        if block is not None:
            out += [label, "~~~text", *block, "~~~", ""]
    return "\n".join(out) + "\n"


def parse(text: str) -> list:
    return brd.parse_amendments(text, "test.md")


def make_later(tmp_path: Path, body: str) -> tuple[Path, str]:
    header = "".join(f"header line {i}\n" for i in range(1, 13))
    path = tmp_path / "later.md"
    path.write_bytes((header + body).encode("utf-8"))
    return path, hashlib.sha256(body.encode("utf-8")).hexdigest()


def run_cli(*args: object) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True
    )


def build(tmp_path: Path, body: str, *amendment_texts: str, extra: list[str] | None = None):
    later, sha = make_later(tmp_path, body)
    files = []
    for n, text in enumerate(amendment_texts):
        f = tmp_path / f"amend{n}.md"
        f.write_text(text, encoding="utf-8", newline="")
        files.append(f)
    out = tmp_path / "out"
    args = ["--later", later, "--out", out, "--date", "2026-12-11", "--expect-sha256", sha]
    if files:
        args += ["--amendments", *files]
    args += extra or []
    return run_cli(*args), out


def test_no_amendments_reproduces_body_byte_for_byte(tmp_path):
    body = "# Title\n\nline with trailing spaces   \r\nunicode   separator é\n\n\nlast line\n"
    proc, out = build(tmp_path, body)
    assert proc.returncode == 0, proc.stderr
    draft = (out / "cfs_revision_draft.md").read_bytes()
    assert draft.split(b"\n", HEADER_LINES_IN_DRAFT)[HEADER_LINES_IN_DRAFT] == body.encode("utf-8")
    assert draft.startswith(b"---\n")
    assert (out / "difference_from_later_text.md").exists()
    assert (out / "line_map.tsv").exists()


def test_replace_one_paragraph():
    body = ["# T", "", "para one", "para two", "", "tail"]
    ams = parse(amendment_text("1.01", "replace", old=["para one", "para two"], new=["new text"]))
    lines, origins = brd.apply_amendments(body, ams)
    assert lines == ["# T", "", "new text", "", "tail"]
    assert origins == ["L13", "L14", "A1.01", "L17", "L18"]


def test_replace_rejects_partial_line_match():
    body = ["A long paragraph line", "", "other"]
    ams = parse(amendment_text("1.01", "replace", old=["A long paragraph"], new=["x"]))
    with pytest.raises(brd.AmendmentError) as exc:
        brd.apply_amendments(body, ams)
    assert exc.value.amendment_id == "1.01"
    assert exc.value.reason == "not found"


def test_old_text_found_twice_is_rejected():
    body = ["intro", "", "---", "", "middle", "", "---", "", "end"]
    ams = parse(amendment_text("2.05", "replace", old=["---"], new=["***"]))
    with pytest.raises(brd.AmendmentError) as exc:
        brd.apply_amendments(body, ams)
    assert exc.value.amendment_id == "2.05"
    assert exc.value.reason == "found 2 times"


def test_old_text_not_found_names_the_amendment(tmp_path):
    proc, out = build(
        tmp_path,
        "alpha\n\nbeta\n",
        amendment_text("3.07", "replace", old=["gamma"], new=["delta"]),
    )
    assert proc.returncode == 2
    assert "3.07" in proc.stderr
    assert "not found" in proc.stderr
    assert not out.exists()


def test_insert_after_adds_one_blank_line_then_the_paragraph():
    ams = parse(amendment_text("1.01", "insert_after", anchor=["a"], new=["X", "Y"]))
    lines, origins = brd.apply_amendments(["a", "", "b"], ams)
    assert lines == ["a", "", "X", "Y", "", "b"]
    assert origins == ["L13", "A1.01", "A1.01", "A1.01", "L14", "L15"]
    # anchor at the very end of the text
    lines, _ = brd.apply_amendments(["b", "", "a"], ams)
    assert lines == ["b", "", "a", "", "X", "Y"]
    # the line after the anchor must be blank
    with pytest.raises(brd.AmendmentError) as exc:
        brd.apply_amendments(["a", "b"], ams)
    assert exc.value.reason == "malformed"


def test_delete_removes_paragraph_and_one_blank_line():
    ams = parse(amendment_text("1.01", "delete", old=["b"]))
    assert brd.apply_amendments(["a", "", "b", "", "c"], ams)[0] == ["a", "", "c"]
    assert brd.apply_amendments(["a", "", "b"], ams)[0] == ["a"]
    assert brd.apply_amendments(["b", "", "a"], ams)[0] == ["a"]


def test_later_amendment_can_target_text_of_an_earlier_one():
    text = amendment_text("1.01", "replace", old=["x"], new=["y"]) + amendment_text(
        "1.02", "replace", old=["y"], new=["z"]
    )
    lines, origins = brd.apply_amendments(["w", "", "x"], parse(text))
    assert lines == ["w", "", "z"]
    assert origins[2] == "A1.02"


def test_amendments_apply_across_files_in_the_order_given(tmp_path):
    first = amendment_text("1.01", "replace", old=["x"], new=["y"])
    second = amendment_text("1.02", "replace", old=["y"], new=["z"])
    proc, out = build(tmp_path, "x\n", first, second)
    assert proc.returncode == 0, proc.stderr
    assert (out / "cfs_revision_draft.md").read_text().endswith("\nz\n")
    # in the reverse order 1.02 finds no "y" yet, so the build refuses and names it
    reverse_dir = tmp_path / "reverse"
    reverse_dir.mkdir()
    proc, _ = build(reverse_dir, "x\n", second, first)
    assert proc.returncode == 2 and "1.02" in proc.stderr


def test_duplicate_ids_rejected():
    text = amendment_text("1.01", "replace", old=["x"], new=["y"]) + amendment_text(
        "1.01", "replace", old=["y"], new=["z"]
    )
    with pytest.raises(brd.AmendmentError) as exc:
        brd.apply_amendments(["x"], parse(text))
    assert exc.value.amendment_id == "1.01"
    assert exc.value.reason == "malformed"


def test_malformed_block_rejected():
    good = amendment_text("1.01", "replace", old=["x"], new=["y"])
    # no closing fence
    with pytest.raises(brd.AmendmentError) as exc:
        parse(good.replace("~~~\n\nNEW", "\nNEW", 1))
    assert exc.value.reason == "malformed" and exc.value.amendment_id == "1.01"
    # unknown kind
    with pytest.raises(brd.AmendmentError) as exc:
        parse(good.replace("kind: replace", "kind: rewrite"))
    assert exc.value.reason == "malformed"
    # a required field missing
    with pytest.raises(brd.AmendmentError) as exc:
        parse(good.replace("- decision: wording\n", ""))
    assert exc.value.reason == "malformed"
    # a block that the kind does not allow
    with pytest.raises(brd.AmendmentError):
        parse(amendment_text("1.01", "delete", old=["x"], new=["y"]))
    # blank line at the end of a block
    with pytest.raises(brd.AmendmentError):
        parse(amendment_text("1.01", "delete", old=["x", ""]))


def test_parse_reads_fields_and_ignores_prose():
    text = (
        "# Batch notes\n\nSome prose. OLD is a word here.\n\n"
        + amendment_text("1.03a", "replace", old=["x"], new=["y"]).replace(
            "- reason:", "- derivations: 1, 2\n- reason:"
        )
        + "## Not an amendment\n\n- kind: replace\n"
    )
    (am,) = parse(text)
    assert (am.id, am.kind, am.findings, am.decision, am.derivations) == (
        "1.03a", "replace", "A-01", "wording", "1, 2",
    )
    assert am.old == ["x"] and am.new == ["y"] and am.anchor is None
    assert am.source == "test.md"


def test_line_map_marks_same_replaced_deleted_inserted(tmp_path):
    body = "# H\n\nkeep\n\nold para\n\ngone\n\nanchor\n\nend\n"
    proc, out = build(
        tmp_path,
        body,
        amendment_text("1.01", "replace", old=["old para"], new=["new1", "new2"])
        + amendment_text("1.02", "delete", old=["gone"])
        + amendment_text("1.03", "insert_after", anchor=["anchor"], new=["ins"]),
    )
    assert proc.returncode == 0, proc.stderr
    rows = [r.split("\t") for r in (out / "line_map.tsv").read_text().split("\n") if r]
    assert rows[0] == ["later_line", "draft_line", "status"]
    assert rows[1:] == [
        ["13", "11", "same"],
        ["14", "12", "same"],
        ["15", "13", "same"],
        ["16", "14", "same"],
        ["17", "15", "replaced by 1.01"],
        ["18", "17", "same"],
        ["19", "", "deleted by 1.02"],
        ["20", "", "deleted by 1.02"],
        ["21", "18", "same"],
        ["22", "21", "same"],
        ["23", "22", "same"],
        ["", "16", "inserted by 1.01"],
        ["", "19", "inserted by 1.03"],
        ["", "20", "inserted by 1.03"],
    ]
    draft = (out / "cfs_revision_draft.md").read_text().split("\n")
    assert draft[15 - 1] == "new1" and draft[20 - 1] == "ins" and draft[18 - 1] == "anchor"
    diff = (out / "difference_from_later_text.md").read_text()
    assert diff.startswith("---\n") and "1.01" in diff and "+ins" in diff


def test_checksum_mismatch_stops_before_writing(tmp_path):
    later, _ = make_later(tmp_path, "alpha\n")
    out = tmp_path / "out"
    proc = run_cli("--later", later, "--out", out, "--date", "2026-12-11", "--expect-sha256", "0" * 64)
    assert proc.returncode == 2
    assert "SHA-256" in proc.stderr or "sha256" in proc.stderr.lower()
    assert not out.exists()
    # the default checksum is the recorded one, so a made-up text fails without the flag
    proc = run_cli("--later", later, "--out", out, "--date", "2026-12-11")
    assert proc.returncode == 2 and not out.exists()


def test_check_mode_writes_nothing(tmp_path):
    ok, out = build(
        tmp_path, "x\n", amendment_text("1.01", "replace", old=["x"], new=["y"]), extra=["--check"]
    )
    assert ok.returncode == 0, ok.stderr
    assert not out.exists()
    bad_dir = tmp_path / "bad"
    bad_dir.mkdir()
    bad, out = build(
        bad_dir, "x\n", amendment_text("1.01", "replace", old=["q"], new=["y"]), extra=["--check"]
    )
    assert bad.returncode == 2 and not out.exists()


def test_fence_content_is_verbatim(tmp_path):
    content = [
        r"back\slash \n `tick` ``double`` | pipe | cells |",
        "- list item",
        "* star item   ",
        "trailing spaces   ",
        "  indented",
        "",
        "## not a heading for the parser",
        "~~ two tildes",
        "OLD",
    ]
    text = "# prose\n\n" + amendment_text("1.01", "replace", old=["x"], new=content)
    (am,) = parse(text)
    assert am.new == content
    proc, out = build(tmp_path, "x\n", text)
    assert proc.returncode == 0, proc.stderr
    draft = (out / "cfs_revision_draft.md").read_bytes()
    assert draft.split(b"\n", HEADER_LINES_IN_DRAFT)[HEADER_LINES_IN_DRAFT] == ("\n".join(content) + "\n").encode()


def test_real_later_text_round_trip(tmp_path):
    out = tmp_path / "out"
    proc = run_cli("--later", REAL_LATER, "--out", out, "--date", "2026-12-11")
    assert proc.returncode == 0, proc.stderr
    draft = (out / "cfs_revision_draft.md").read_bytes()
    body = draft.split(b"\n", HEADER_LINES_IN_DRAFT)[HEADER_LINES_IN_DRAFT]
    tail = subprocess.run(["tail", "-n", "+13", str(REAL_LATER)], capture_output=True).stdout
    assert body == tail
    assert hashlib.sha256(body).hexdigest() == REAL_BODY_SHA256
    rows = (out / "line_map.tsv").read_text().split("\n")
    assert rows[1].split("\t") == ["13", "11", "same"]
    assert rows[-2].split("\t") == ["882", "880", "same"]


def _line_map_rows(out: Path) -> list[list[str]]:
    return [r.split("\t") for r in (out / "line_map.tsv").read_text().split("\n") if r][1:]


def test_line_map_has_a_row_for_every_line_of_a_later_amendment(tmp_path):
    first = amendment_text("1.01", "insert_after", anchor=["anchor"], new=["ins"])
    second = amendment_text("1.02", "replace", old=["ins"], new=["y"])
    proc, out = build(tmp_path, "# H\n\nanchor\n\nend\n", first, second)
    assert proc.returncode == 0, proc.stderr
    assert _line_map_rows(out) == [
        ["13", "11", "same"],
        ["14", "12", "same"],
        ["15", "13", "same"],
        ["16", "16", "same"],
        ["17", "17", "same"],
        ["", "14", "inserted by 1.01"],
        ["", "15", "inserted by 1.02"],
    ]


def test_line_map_has_a_row_for_the_extra_lines_of_a_longer_new_block(tmp_path):
    proc, out = build(
        tmp_path,
        "# H\n\nold\n\nend\n",
        amendment_text("1.01", "replace", old=["old"], new=["n1", "n2", "n3"]),
    )
    assert proc.returncode == 0, proc.stderr
    assert _line_map_rows(out) == [
        ["13", "11", "same"],
        ["14", "12", "same"],
        ["15", "13", "replaced by 1.01"],
        ["16", "16", "same"],
        ["17", "17", "same"],
        ["", "14", "inserted by 1.01"],
        ["", "15", "inserted by 1.01"],
    ]


NEAR_MISS_HEADINGS = [
    "## Amendment 1.01",
    "#### Amendment 1.01",
    "### amendment 1.01",
    "###  Amendment 1.01",
]


@pytest.mark.parametrize("heading", NEAR_MISS_HEADINGS)
def test_near_miss_heading_is_refused_not_dropped(heading):
    text = amendment_text("1.01", "replace", old=["x"], new=["y"]).replace("### Amendment 1.01", heading)
    with pytest.raises(brd.AmendmentError) as exc:
        parse(text)
    assert exc.value.reason == "malformed"


def test_stray_label_and_stray_fence_outside_an_amendment_are_refused():
    with pytest.raises(brd.AmendmentError) as exc:
        parse("# Notes\n\nOLD\n~~~text\nx\n~~~\n")
    assert exc.value.reason == "malformed"
    with pytest.raises(brd.AmendmentError) as exc:
        parse("# Notes\n\n~~~text\nx\n~~~\n")
    assert exc.value.reason == "malformed"
    # after the amendment ended at another heading, a label is stray too
    good = amendment_text("1.01", "replace", old=["x"], new=["y"])
    with pytest.raises(brd.AmendmentError):
        parse(good + "## Afterword\n\nNEW\n")


def test_prose_that_mentions_amendment_or_old_is_ignored():
    text = (
        "# Batch\n\nThe amendment below is OLD news; an Amendment 1.09 was withdrawn.\n"
        "## Amendments in this batch\n\nOLD text and NEW text appear in sentences.\n\n"
        + amendment_text("1.01", "replace", old=["x"], new=["y"])
    )
    assert [a.id for a in parse(text)] == ["1.01"]


def test_difference_file_marks_the_one_changed_word(tmp_path):
    words = [f"word{i}" for i in range(40)]
    changed = words[:20] + ["CHANGED"] + words[21:]
    proc, out = build(
        tmp_path,
        " ".join(words) + "\n",
        amendment_text("1.01", "replace", old=[" ".join(words)], new=[" ".join(changed)]),
    )
    assert proc.returncode == 0, proc.stderr
    diff = (out / "difference_from_later_text.md").read_text()
    assert "Changed words" in diff
    marked = [l for l in diff.split("\n") if "[-" in l and "like this" not in l]
    assert len(marked) == 1 and marked[0].count("[-") == 1
    assert "[-word20-]{+CHANGED+}" in marked[0]
    assert marked[0].replace("[-word20-]{+CHANGED+}", "word20") == " ".join(words)


def read_marks(marked: str, marks: tuple[str, str, str, str]) -> tuple[str, str]:
    """Read a marked block left to right: an opening mark, then everything up to the first
    closing mark. Return (old text, new text) with the marks and the other side's runs removed."""
    ro, rc, ao, ac = marks
    old, new, i = [], [], 0
    while i < len(marked):
        for opener, closer, sides in ((ro, rc, (old,)), (ao, ac, (new,))):
            if marked.startswith(opener, i):
                end = marked.index(closer, i + len(opener))
                for side in sides:
                    side.append(marked[i + len(opener) : end])
                i = end + len(closer)
                break
        else:
            old.append(marked[i])
            new.append(marked[i])
            i += 1
    return "".join(old), "".join(new)


WORD_MARK_CASES = {
    "latex": (
        ["Let $x \\in [0,1]$ and $f(x) = x+1$."],
        ["Let $x \\in [-1,1]$ and $f(x) = x^{+}+1$."],
    ),
    "marks_already_in_text": (
        ["keep [-- and --] and {++ and ++} here old"],
        ["keep [-- and --] and {++ and ++} here new"],
    ),
    "single_minus": (["a - b"], ["a + b"]),
    "single_plus_and_minus_words": (["x + y - z"], ["x - y + z"]),
    "ends_in_minus": (["the pre- fix"], ["the pre-- fix"]),
    "begins_with_bracket": (["see here"], ["see ]here"]),
    "whitespace_only": (["a  b"], ["a b"]),
    "different_line_counts": (["one two", "three four"], ["one two", "three", "five four", "six"]),
}


@pytest.mark.parametrize("case", sorted(WORD_MARK_CASES))
def test_word_marks_round_trip_to_old_and_new(case):
    old, new = WORD_MARK_CASES[case]
    marks = brd.choose_marks(old, new)
    marked = "\n".join(brd.word_diff(old, new))
    assert read_marks(marked, marks) == ("\n".join(old), "\n".join(new))


def test_marks_grow_until_they_occur_in_neither_text():
    assert brd.choose_marks(["plain"], ["words"]) == ("[-", "-]", "{+", "+}")
    old, new = WORD_MARK_CASES["marks_already_in_text"]
    assert brd.choose_marks(old, new) == ("[---", "---]", "{+++", "+++}")


def test_word_marks_use_one_block_when_the_paragraphs_differ_in_number(tmp_path):
    old, new = WORD_MARK_CASES["different_line_counts"]
    text = "\n".join(old)
    proc, out = build(tmp_path, text + "\n", amendment_text("1.01", "replace", old=old, new=new))
    assert proc.returncode == 0, proc.stderr
    diff = (out / "difference_from_later_text.md").read_text()
    block = diff.split("Changed words:\n\n", 1)[1].split("~~~text\n", 1)[1].split("\n~~~\n", 1)[0]
    assert diff.count("Changed words:") == 1
    assert read_marks(block, brd.choose_marks(old, new)) == ("\n".join(old), "\n".join(new))


def test_difference_file_states_the_marks_in_use(tmp_path):
    proc, out = build(tmp_path, "x\n", amendment_text("1.01", "replace", old=["x"], new=["y"]))
    assert proc.returncode == 0, proc.stderr
    diff = (out / "difference_from_later_text.md").read_text()
    assert "Removed words are marked [-like this-] and added words {+like this+}." in diff
    old, new = WORD_MARK_CASES["latex"]  # contains "[-" and "+}", so the marks grow once
    proc, out = build(tmp_path / "latex", old[0] + "\n", amendment_text("1.01", "replace", old=old, new=new)) if (tmp_path / "latex").mkdir() is None else (None, None)
    diff = (out / "difference_from_later_text.md").read_text()
    assert "Removed words are marked [--like this--] and added words {++like this++}." in diff
    old, new = WORD_MARK_CASES["marks_already_in_text"]
    proc, out = build(tmp_path / "grown", old[0] + "\n", amendment_text("1.01", "replace", old=old, new=new)) if (tmp_path / "grown").mkdir() is None else (None, None)
    diff = (out / "difference_from_later_text.md").read_text()
    assert "Removed words are marked [---like this---] and added words {+++like this+++}." in diff


def test_fence_grows_for_a_tilde_line_indented_up_to_three_spaces(tmp_path):
    proc, out = build(tmp_path, "x\n", amendment_text("1.01", "replace", old=["x"], new=[" ~~~"]))
    assert proc.returncode == 0, proc.stderr
    assert "~~~~text" in (out / "difference_from_later_text.md").read_text()


def test_provenance_line_in_draft_and_difference_front_matter(tmp_path):
    proc, out = build(tmp_path, "x\n")
    assert proc.returncode == 0, proc.stderr
    method = (
        'method: "LLM-assisted amendments applied by script to the owner\'s later text; '
        'not edited by hand. Nothing in it is approved until the owner says so."'
    )
    draft = (out / "cfs_revision_draft.md").read_text().split("\n")
    assert draft[3].startswith("status:") and draft[4] == method
    assert draft[HEADER_LINES_IN_DRAFT - 1] == "" and draft[HEADER_LINES_IN_DRAFT] == "x"
    diff = (out / "difference_from_later_text.md").read_text().split("\n")
    assert method in diff[:8]


def test_unreadable_later_text_and_amendment_file_are_named(tmp_path):
    later = tmp_path / "later.md"
    later.write_bytes(b"\xff\xfe\n")
    proc = run_cli("--later", later, "--check")
    assert proc.returncode == 2 and str(later) in proc.stderr
    good, _ = make_later(tmp_path, "x\n")
    _, sha = make_later(tmp_path, "x\n")
    bad = tmp_path / "amend.md"
    bad.write_bytes(b"\xff\xfe\n")
    proc = run_cli("--later", good, "--amendments", bad, "--check", "--expect-sha256", sha)
    assert proc.returncode == 2 and str(bad) in proc.stderr
