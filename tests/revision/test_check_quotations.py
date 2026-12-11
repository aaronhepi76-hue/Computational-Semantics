"""Tests for scripts/check_quotations.py."""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "check_quotations.py"

BASELINE = ["Zero line", "The part is not the whole.", "Alpha beta gamma.", "Fourth line here", "Fifth"]
LATER = ["One", "Two", "A later sentence, with commas.", "Four", "Five", "Six"]
DRAFT = ["---", "title", "---", "", "Draft sentence number one.", "next", "last"]
BOOK = "[[page 1]]\nIntro words.\n[[page 2]]\nThe explanation is hard to vary.\n[[page 3]]\nClosing page.\n"


def _setup(tmp_path: Path, report: str):
    files = {}
    for name, lines in (("baseline", BASELINE), ("later", LATER), ("draft", DRAFT)):
        files[name] = tmp_path / f"{name}.md"
        files[name].write_text("\n".join(lines) + "\n", encoding="utf-8")
    files["book"] = tmp_path / "book.txt"
    files["book"].write_text(BOOK, encoding="utf-8")
    files["report"] = tmp_path / "report.md"
    files["report"].write_text(report, encoding="utf-8")
    return files


def run(files, with_draft=True, with_book=True):
    args = [sys.executable, str(SCRIPT), "--baseline", str(files["baseline"]), "--later", str(files["later"])]
    if with_draft:
        args += ["--draft", str(files["draft"])]
    if with_book:
        args += ["--book", str(files["book"])]
    args.append(str(files["report"]))
    return subprocess.run(args, capture_output=True, text=True)


def test_each_form_passes(tmp_path):
    report = "\n".join([
        'Baseline line 2: "the part is NOT the whole"',
        'Later text line 3: "a later sentence"',
        'Draft line 5: "Draft sentence number one."',
        'Deutsch p. 2: "explanation is hard to vary"',
        'Baseline lines 2 to 3: "not the whole ... alpha beta"',
        'Deutsch p. 1: "explanation is hard to vary"',  # one page either side is allowed
        "",
    ])
    proc = run(_setup(tmp_path, report))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "failures 0" in proc.stdout


def test_each_form_fails_when_the_words_are_elsewhere(tmp_path):
    for line in (
        'Baseline line 5: "the part is not the whole"',
        'Later text line 1: "a later sentence"',
        'Draft line 1: "Draft sentence number one."',
        'Deutsch p. 3: "intro words"',
    ):
        proc = run(_setup(tmp_path, line + "\n"))
        assert proc.returncode == 1, line
        assert "report.md" in proc.stdout and "failures 1" in proc.stdout, line


def test_thirty_one_word_quotation_fails(tmp_path):
    words = " ".join(f"w{i}" for i in range(31))
    thirty = " ".join(f"w{i}" for i in range(30))
    files = _setup(tmp_path, "")
    files["baseline"].write_text(words + "\n", encoding="utf-8")
    files["report"].write_text(f'Baseline line 1: "{thirty}"\n', encoding="utf-8")
    assert run(files).returncode == 0
    files["report"].write_text(f'Baseline line 1: "{words}"\n', encoding="utf-8")
    proc = run(files)
    assert proc.returncode == 1 and "30 words" in proc.stdout


def test_book_quotation_without_book_is_not_checked(tmp_path):
    files = _setup(tmp_path, 'Deutsch p. 3: "nothing like this is in the book"\n')
    proc = run(files, with_book=False)
    assert proc.returncode == 0
    assert "not checked 1" in proc.stdout
    assert "failures 0" in proc.stdout


def test_draft_quotation_without_draft_fails(tmp_path):
    files = _setup(tmp_path, 'Draft line 5: "Draft sentence number one."\n')
    proc = run(files, with_draft=False)
    assert proc.returncode == 1
    assert "--draft" in proc.stdout


def _quote_report(tmp_path, baseline_line, quote):
    files = _setup(tmp_path, f'Baseline line 1: "{quote}"\n')
    files["baseline"].write_text(baseline_line + "\n", encoding="utf-8")
    return run(files)


def test_operators_must_match(tmp_path):
    assert _quote_report(tmp_path, "if a < b then c", "if a < b then c").returncode == 0
    assert _quote_report(tmp_path, "if a < b then c", "if a = b then c").returncode == 1


def test_caret_is_not_the_same_as_underscore(tmp_path):
    assert _quote_report(tmp_path, "the term x_1 here", "the term x^1 here").returncode == 1
    assert _quote_report(tmp_path, "the term x^1 here", "the term x^1 here").returncode == 0


def test_non_ascii_math_symbols_must_match(tmp_path):
    assert _quote_report(tmp_path, "a \u220e b", "a b").returncode == 1
    assert _quote_report(tmp_path, "x \u2291 y", "x \u2292 y").returncode == 1
    assert _quote_report(tmp_path, "x \u2291 y", "x \u2291 y").returncode == 0


def test_typography_emphasis_and_backslashes_do_not_matter(tmp_path):
    line = "He said \"hello\" - it's well-known, *very* \\_snake\\_case\\_ and C:\\\\path"
    quote = "He said \u201chello\u201d \u2013 it\u2019s well\u2013known, very snake case and C:path"
    assert _quote_report(tmp_path, line, quote).returncode == 0


def test_nfd_quotation_matches_precomposed_line(tmp_path):
    assert _quote_report(tmp_path, "un caf\u00e9 noir", "un cafe\u0301 noir").returncode == 0


def test_range_with_hyphen_and_to_and_and(tmp_path):
    ok = _setup(tmp_path, 'Baseline lines 2-3: "not the whole alpha beta"\n')
    assert run(ok).returncode == 0
    ok["report"].write_text('Baseline lines 1 and 5: "zero line"\n')
    assert run(ok).returncode == 0
    ok["report"].write_text('Baseline lines 1 and 5: "fifth"\n')
    assert run(ok).returncode == 0
    # "and" names two lines, not the span: line 3 is outside both windows
    ok["report"].write_text('Baseline lines 1 and 5: "alpha beta gamma"\n')
    proc = run(ok)
    assert proc.returncode == 1 and "failures 1" in proc.stdout


def test_one_quotation_counts_as_one_failure(tmp_path):
    words = " ".join(f"w{i}" for i in range(31))
    files = _setup(tmp_path, f'Baseline line 1: "{words}"\n')
    proc = run(files)
    assert proc.returncode == 1 and "failures 1" in proc.stdout


def test_missing_input_file_exits_two_naming_the_file(tmp_path):
    files = _setup(tmp_path, "")
    files["later"].unlink()
    proc = run(files)
    assert proc.returncode == 2
    assert "later.md" in proc.stderr and len(proc.stderr.strip().split("\n")) == 1
    files = _setup(tmp_path, "")
    files["report"] = tmp_path / "nope.md"
    proc = run(files)
    assert proc.returncode == 2 and "nope.md" in proc.stderr


def test_and_range_does_not_match_across_the_gap_between_the_windows(tmp_path):
    files = _setup(tmp_path, 'Baseline lines 1 and 5: "b d"\n')
    files["baseline"].write_text("a\nb\nc\nd\ne\nf\n", encoding="utf-8")
    proc = run(files)
    assert proc.returncode == 1 and "failures 1" in proc.stdout
    files["report"].write_text('Baseline lines 1 and 5: "a b"\n')
    assert run(files).returncode == 0
    files["report"].write_text('Baseline lines 1 and 5: "d e"\n')
    assert run(files).returncode == 0


def test_file_that_is_not_utf8_exits_two_naming_the_file(tmp_path):
    for key in ("later", "report", "baseline"):
        files = _setup(tmp_path / key if (tmp_path / key).mkdir() is None else tmp_path, "")
        files[key].write_bytes(b"ab\xff\xfecd\n")
        proc = run(files)
        assert proc.returncode == 2, key
        assert str(files[key]) in proc.stderr and len(proc.stderr.strip().split("\n")) == 1, key
