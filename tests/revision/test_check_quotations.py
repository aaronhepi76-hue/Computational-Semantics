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
