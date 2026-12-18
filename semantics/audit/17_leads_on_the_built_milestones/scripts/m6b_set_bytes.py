"""Lead 69 (M6b): does test_m6b's comparison of set_m6b.l2 with make_set.text() notice a copy whose bytes differ
(every line ending written as CRLF)? A copy is written to a temporary directory; the filed file is not touched.
Run from the repository root:
    python3 semantics/audit/17_leads_on_the_built_milestones/scripts/m6b_set_bytes.py
"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.join(os.getcwd(), "tests", "fable_constructor", "fixtures", "m6b"))
import make_set  # noqa: E402

filed = open(make_set.OUT, "rb").read()
copy = os.path.join(tempfile.mkdtemp(), "set_m6b.l2")
open(copy, "wb").write(filed.replace(b"\n", b"\r\n"))
print("bytes of the copy equal the filed bytes:", open(copy, "rb").read() == filed)
print("the test's comparison (text mode) on the copy passes:", open(copy, encoding="utf-8").read() == make_set.text())
print("a byte comparison (make_set.py --check's) on the copy passes:", open(copy, "rb").read() == make_set.text().encode("utf-8"))
