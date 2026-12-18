"""One line for each milestone's test: the record it built, checked whole by record schema 1's checker
(semantics/spec/06_constructor_bridge/15_record_schema_specification.md, sections 7.1 and 7.6), against what was
expected of it before the checker was run on it (fixtures/record_schema/expected_reports.json, `written_again`)."""
from __future__ import annotations

import json
import os

from fable_constructor import logcheck as LC

EXPECTED = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures", "record_schema",
                        "expected_reports.json")


def expected(entry: str) -> dict:
    return json.load(open(EXPECTED, encoding="utf-8"))["written_again"][entry]


def assert_conforms(path: str, entry: str, head: dict | None = None, prior: str | None = None) -> dict:
    """The log at `path` reports exactly the breaks and notes its entry of expected_reports.json gives (by property
    and by note, as counts). `prior` is the log its prior_record input names, handed in under its own path (L7, O3,
    S2, P1). A log with a prior_record input is checked with the other log handed in: a note that it was not (N2)
    fails it (ruling 1.2 of the review)."""
    want = expected(entry)
    priors = {prior: LC.check_log(prior)} if prior is not None else {}
    r = LC.check_log(path, head=head, priors=priors)
    notes: dict[str, int] = {}
    for n in r["notes"]:
        notes[n["note"]] = notes.get(n["note"], 0) + 1
    assert "N2" not in notes, LC.text(r)[:4000]
    assert r["counts"] == want["breaks"], (entry, LC.text(r)[:4000])
    assert notes == want["notes"], (entry, notes, LC.text(r)[:4000])
    return r
