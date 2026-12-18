"""One line for each milestone's test: the record it built, checked whole by record schema 1's checker
(semantics/spec/06_constructor_bridge/15_record_schema_specification.md, section 7.1)."""
from __future__ import annotations

import json

from fable_constructor import logcheck as LC


def assert_conforms(path: str, head: dict | None = None, prior: str | None = None) -> dict:
    """The log at `path` breaks no property; `prior` is the log its prior_record input names, handed in for L7."""
    priors = {}
    if prior is not None:
        with open(path) as f:
            for line in f:
                e = json.loads(line)
                if e["kind"] == "input" and e["payload"].get("role") == "prior_record":
                    priors[e["payload"]["value"]["file"]] = LC.check_log(prior)
                    break
    r = LC.check_log(path, head=head, priors=priors)
    assert r["conforms"], LC.text(r)[:4000]
    return r
