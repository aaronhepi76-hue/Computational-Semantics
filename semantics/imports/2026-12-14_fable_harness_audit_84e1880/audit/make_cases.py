"""LLM-assisted test inputs, 2026-12-14. Build the case files and frozen comparison rules."""

import argparse
import json
from copy import deepcopy as clone
from pathlib import Path

from fable_harness.ir import load_compact_spec

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = json.loads(
    (ROOT / "hard-to-vary/references/formal-kernel-check.md")
    .read_text()
    .split("```json")[1]
    .split("```")[0]
)


def lamp():
    s = clone(EXAMPLE)
    s.pop("identifiability")
    return s


def canned(kind="plain"):
    t = {
        "org_id": "two_switches",
        "ports": {"x": "bool", "y": "bool"},
        "edits": [{"edit_id": "flip", "kind": "rel_replace", "repl": ["Coin", "Answer"]}],
        "relations": {"Coin": "not x", "Coin@flip": "x", "Answer": "not y", "Answer@flip": "y"},
    }
    if kind == "padded":
        t["relations"].update(Answer="not y and (x or not x)", **{"Answer@flip": "y and (x or not x)"})
    if kind == "footprint":
        t["components"] = {"Answer": ["x", "y"]}
    if kind == "bridge":
        t["relations"]["Bridge"] = "x == x and y == y"
    if kind == "genuine":
        t["relations"]["Bridge"] = "x == y"
    return {"target_org": t, "question": {"query": ["y"]}}


def renamed():
    s = canned("genuine")
    m = clone(s["target_org"])
    m["org_id"] = "renamed"
    m["ports"] = {"a": "bool", "b": "bool"}
    m["relations"] = {k: v.replace("x", "a").replace("y", "b") for k, v in m["relations"].items()}
    tr = {
        "port_glossary": {"x": "a", "y": "b"},
        "comp_glossary": {k: k for k in ["Coin", "Answer", "Bridge"]},
    }
    s["candidate"] = {"model_org": m, "transport": tr}
    return s


def faulty(both=False):
    s = lamp()
    m = clone(s["target_org"])
    m["org_id"] = "opposite"
    m["relations"]["Bulb"] = "lamp != mid"
    if both:
        m["relations"]["Relay"] = "mid != sw"
    s["candidate"] = {"model_org": m}
    return s


def collision(h):
    s = lamp()
    t = s["target_org"]
    t["ports"].update({"x": "bool", h: "bool"})
    t["components"] = {"R": ["x", h]}
    t["relations"]["R"] = {"rows": [[False, False], [True, True], [False, True], [True, False]]}
    m = clone(t)
    m["org_id"] = "M"
    m["relations"]["R"]["rows"] = m["relations"]["R"]["rows"][:2]
    s["candidate"] = {"model_org": m}
    s["identifiability"] = {"feature": h, "obs_ports": ["x"]}
    return s


def multiboundary():
    s = lamp()
    t = s["target_org"]
    t["boundaries"] = ["b0", "b1"]
    t["relations"].update({k + "@id@b1": v for k, v in t["relations"].items()})
    return s


def dual(multi=False):
    s = multiboundary() if multi else lamp()
    t = s["target_org"]
    m = clone(t)
    m["org_id"] = "different"
    m["relations"]["Bulb@id@b1" if multi else "Bulb"] = "lamp != mid"
    s["dual_metamorphic"] = dict(
        org_canon=clone(t),
        org_obf=m,
        comp_glossary={k: k for k in ["K_sw", "Relay", "Bulb"]},
        port_glossary={k: k for k in t["ports"]},
        check_both_directions=True,
    )
    return s


def history():
    s = lamp()
    s["target_org"]["knobs"][0].update(edits={"toggle": [True], "old": [False]})
    del s["target_org"]["knobs"][0]["edit_id"], s["target_org"]["knobs"][0]["values"]
    s["question"]["scope_exclusions"] = [
        dict(edit_id="old", reason_kind="formal_scope", rationale="Only upward transition retained")
    ]
    b = load_compact_spec(s)
    s["indices"] = b.indices.model_dump(mode="json")
    prior = dict(
        entry_id="e1",
        timestamp_event="t1",
        indices=clone(s["indices"]),
        contract_pairs=[["id", "b0"], ["toggle", "b0"], ["old", "b0"]],
        scope_exclusions=[],
        normal_conditions_desc="ordinary operation",
        failure_events_preceding=[],
    )
    new = dict(
        clone(prior),
        entry_id="e2",
        timestamp_event="t2",
        failure_events_preceding=["failed_old"],
        contract_pairs=[["id", "b0"], ["toggle", "b0"]],
        scope_exclusions=clone(s["question"]["scope_exclusions"]),
    )
    s["ledger"] = dict(prior_entries=[prior], new_entry=new)
    return s


def missing():
    s = lamp()
    s["target_org"].update(components={"Relay": ["mid", "sw"]})
    s["target_org"]["relations"]["Relay"] = "unstated"
    return s


def full(s):
    b = load_compact_spec(s)
    return {
        k: getattr(b, k).model_dump(mode="json")
        for k in ("target_org", "question", "candidate", "indices")
    }


def produce(where):
    where.mkdir(exist_ok=True, parents=True)
    catalog = {}

    def put(i, s, group, tag, title, note, **signature):
        assert i not in catalog
        catalog[i] = dict(group=group, kind=tag, title=title, reason=note, match=signature)
        raw = s if isinstance(s, str) else json.dumps(s, ensure_ascii=True, indent=2)
        (where / (i + ".json")).write_text(raw + "\n", encoding="utf-8")

    ok = dict(status="certified")
    reject = dict(status="refuted")
    put(
        "C01",
        EXAMPLE,
        "reference",
        "control",
        "Bundled example",
        "The lamp follows the switch and the observation determines the feature.",
        **ok,
        ident="identified",
        Bulb="held",
    )
    put(
        "C02",
        full(lamp()),
        "reference",
        "control",
        "Full IR round trip",
        "The full serialized lamp should agree with the compact lamp.",
        **ok,
        Bulb="held",
    )
    s = lamp()
    s["candidate"] = {"active_gamma": []}
    put(
        "C03",
        s,
        "reference",
        "control",
        "No active commitments",
        "The attachment should stop before assigning credit.",
        status="not_settled",
    )
    s = lamp()
    s["question"].update(contract_pairs=["id"])
    put(
        "C04",
        s,
        "reference",
        "control",
        "Identity alone",
        "No intervention is available.",
        status="not_settled",
    )
    put(
        "C05",
        faulty(),
        "reference",
        "control",
        "Inverted bulb",
        "Only the candidate reverses the lamp.",
        **reject,
        ce="f1_counterexample",
    )
    put(
        "C06",
        faulty(True),
        "reference",
        "control",
        "Two inversions cancel",
        "The final lamp agrees, but the relay is wrong.",
        **reject,
        ce="f1_counterexample",
    )
    s = lamp()
    s["candidate"] = {"boundary_ans_ports_e": ["lamp"]}
    put(
        "C07",
        s,
        "reference",
        "control",
        "Explicit answer at the boundary",
        "The boundary copy should be rejected.",
        **reject,
        ce="non_circularity_defect",
    )
    put(
        "C08",
        missing(),
        "diagnostics",
        "control",
        "Unstated relay",
        "The lack of a relay law should remain unresolved.",
        status="unsettled",
    )
    put(
        "C09",
        canned(),
        "clamp",
        "control",
        "Disconnected preset",
        "Two independent switches change together. The second one directly fixes y.",
        **reject,
        clamp=True,
    )
    put(
        "C10",
        canned("genuine"),
        "clamp",
        "control",
        "Genuine bridge plus preset",
        "The bridge x = y derives y without the preset. Expect a warning and no backup credit for the preset.",
        **ok,
        clamp=True,
        Answer="idle",
    )
    put(
        "F01",
        canned("padded"),
        "clamp",
        "finding",
        "Tautology hides a preset",
        "The same preset as C09 gains a reference to x that is true for both values. Its output is independent of x. The certificate and both held marks survive without a warning.",
        **ok,
        clamp=False,
        Answer="held",
        Coin="held",
    )
    put(
        "F02",
        canned("footprint"),
        "clamp",
        "finding",
        "Unused input changes the verdict",
        "Only the declared footprint of Answer changes from C09. Neither law reads x. All four possible assignments give exactly the same results as before.",
        **ok,
        clamp=False,
        Answer="held",
    )
    put(
        "F03",
        canned("bridge"),
        "clamp",
        "finding",
        "An always-true bridge gets credit",
        "The added bridge excludes zero rows. All three components earn held marks, including the preset, even though the warning recognizes it.",
        **ok,
        clamp=True,
        Answer="held",
        Bridge="held",
    )
    put(
        "F04",
        renamed(),
        "warnings",
        "finding",
        "Renaming ports loses the warning",
        "The one-to-one renaming of C10 maps x to a and y to b. The same preset is present and the warning disappears.",
        **ok,
        clamp=False,
        Answer="idle",
    )
    s = lamp()
    s["target_org"]["relations"]["Idle"] = "lamp == lamp"
    put(
        "F05",
        s,
        "warnings",
        "finding",
        "A tautology triggers a clamp warning",
        "The law permits both possible lamp values, so it cannot force an output.",
        **ok,
        clamp=True,
        Idle="idle",
    )
    s = canned()
    s["question"]["cfs_semantics_mode"] = "strict_baseline"
    put(
        "L01",
        s,
        "clamp",
        "limit",
        "Strict mode accepts the preset",
        "This weaker mode uses block removal and documents its warning. Compare C09. This is a known difference in the modes.",
        **ok,
        clamp=True,
    )
    put(
        "C11",
        collision("hidden"),
        "symbols",
        "control",
        "Independent bits versus equal bits",
        "The model loses two rows of R and observing x leaves the other bit free.",
        **reject,
        ident="ambiguous",
    )
    put(
        "F06",
        collision("x\x00free"),
        "symbols",
        "finding",
        "Two distinct port IDs share one solver variable",
        "A legal JSON escape changes the second name in C11. The model still loses two rows, yet every account check passes and the independent bit is reported identified.",
        **ok,
        ident="identified",
    )
    s = lamp()
    s["target_org"]["ports"].update(x="real")
    s["target_org"]["relations"]["Root"] = "x * x == 2.0"
    s["identifiability"] = {"obs_ports": ["lamp"], "feature": "x"}
    put(
        "F07",
        s,
        "evidence",
        "finding",
        "Irrational witnesses exported as exact rationals",
        "Ambiguity is correct. Neither reported rational satisfies x squared equals 2. The API evidence file gives the exact residuals.",
        **ok,
        ident="ambiguous",
    )
    s = lamp()
    s["target_org"]["relations"].update(B2="lamp == mid", B3="lamp == mid")
    put(
        "C12",
        s,
        "routes",
        "control",
        "Three parallel bulbs",
        "Any one bulb is sufficient after the relay.",
        **ok,
        Bulb="two_routes",
        arity=3,
    )
    s = lamp()
    s["target_org"]["ports"]["x"] = "bool"
    s["target_org"]["relations"].update(Direct="lamp == sw", R2="x == sw", B2="lamp == x")
    put(
        "F08",
        s,
        "routes",
        "finding",
        "Two routes of arity one",
        "There are three paths. The direct path gets no partners and an arity of one. Both complete two-hop paths are labeled idle.",
        **ok,
        Direct="two_routes",
        arity=1,
        Relay="idle",
    )
    s = lamp()
    s["target_org"]["relations"].update(D1="lamp == sw", D2="lamp == sw")
    put(
        "F09",
        s,
        "routes",
        "finding",
        "Two direct routes hide a serial route",
        "Removing D1 and D2 leaves the original working relay path. Neither original part is idle when that path is the only survivor.",
        **ok,
        D1="two_routes",
        arity=2,
        Relay="idle",
        Bulb="idle",
    )
    s = lamp()
    s["target_org"]["relations"].update(
        R2="mid == sw", R3="mid == sw", B2="lamp == mid", B3="lamp == mid", Idle="sw == sw"
    )
    put(
        "F10",
        s,
        "routes",
        "finding",
        "Independent groups give a tautology backup credit",
        "No single component can rescue two serial stages. The checker groups all seven survivors together and calls the tautology a backup.",
        **ok,
        Idle="two_routes",
        arity=7,
    )
    put(
        "C13",
        dual(),
        "dual",
        "control",
        "Opposite dual model",
        "The dual alone is refuted. The primary account remains valid.",
        **ok,
        dual="refuted",
    )
    s = dual()
    s["dual_metamorphic"]["contract_pairs"] = []
    put(
        "F11",
        s,
        "dual",
        "finding",
        "Empty dual contract earns a certificate",
        "C13 still contains opposite bulb laws. An empty comparison provides no evidence for a match.",
        **ok,
        dual="certified",
    )
    s = dual()
    s["dual_metamorphic"]["comp_glossary"] = {}
    put(
        "F12",
        s,
        "dual",
        "finding",
        "Zero components compared in both directions",
        "The empty component glossary is accepted as a bijection. Both directions miss the inverted bulb.",
        **ok,
        dual="certified",
    )
    s = dual()
    del s["dual_metamorphic"]["comp_glossary"]["Bulb"]
    put(
        "L02",
        s,
        "dual",
        "limit",
        "Partial glossary compares only shared parts",
        "There is no indication in the wrapper status that the differing bulb was omitted. This is a scoped F1 check.",
        **ok,
        dual="certified",
    )
    s = dual(True)
    put(
        "L03",
        s,
        "dual",
        "limit",
        "Only the first boundary is checked by default",
        "The models differ at b1, which is omitted from the default comparison. C14 includes it.",
        **ok,
        dual="certified",
    )
    s = clone(s)
    s["dual_metamorphic"]["contract_pairs"] = [[e, b] for b in ("b0", "b1") for e in ("id", "toggle")]
    put(
        "C14",
        s,
        "dual",
        "control",
        "Explicit second boundary",
        "With the complete contract the differing bulb at b1 is detected.",
        **ok,
        dual="refuted",
    )
    s = multiboundary()
    s["question"]["contract_pairs"] = [["id", "b0"], ["toggle", "b0"], ["toggle", "b1"]]
    put(
        "F13",
        s,
        "scope",
        "finding",
        "Missing baseline at the second boundary",
        "The strengthened closure helper rejects this same contract. The account check certifies it.",
        **ok,
    )
    s = history()
    put(
        "C15",
        s,
        "history",
        "control",
        "Post-failure subset",
        "Dropping old while keeping the same contract ID is detected.",
        **reject,
        ce="non_vacuity_defect",
    )
    s = history()
    s["ledger"]["prior_entries"][0]["contract_pairs"].pop(1)
    put(
        "F14",
        s,
        "history",
        "finding",
        "Replace a failed pair with an unrelated one",
        "The old pair is removed after failure and toggle is added. The ID is reused. A strict-subset test misses the removal.",
        **ok,
    )
    s = history()
    s["ledger"]["new_entry"]["contract_pairs"].append(["old", "b0"])
    put(
        "F15",
        s,
        "history",
        "finding",
        "Declared ledger and actual scope disagree",
        "The ledger claims the failed pair still belongs to the contract while the question excludes it.",
        **ok,
    )
    s = history()
    s["ledger"]["new_entry"]["indices"]["contract_id"] = "different"
    put(
        "F16",
        s,
        "history",
        "finding",
        "Ledger uses a fresh ID while the verdict keeps the old ID",
        "Only the ledger gets the replacement ID. The actual indices still identify the old contract.",
        **ok,
    )
    s = history()
    s["ledger"]["new_entry"]["failure_events_preceding"] = []
    put(
        "F17",
        s,
        "history",
        "finding",
        "Verdict and ledger append disagree",
        "The official append operation rejects narrowing under the same ID even without failure events. The account accepts the entry.",
        **ok,
    )
    s = history()
    s["ledger"]["new_entry"]["entry_id"] = "e1"
    s["ledger"]["new_entry"]["indices"]["contract_id"] = "new"
    s["indices"]["contract_id"] = "new"
    put(
        "F18",
        s,
        "history",
        "finding",
        "Duplicate ledger entry ID",
        "The account accepts e1 twice. Appending this proposed entry to the same ledger raises a duplicate-ID error.",
        **ok,
    )
    s = history()
    s["ledger"]["new_entry"]["indices"]["contract_id"] = "new"
    s["indices"]["contract_id"] = "new"
    put(
        "C16",
        s,
        "history",
        "control",
        "Fresh contract ID on both sides",
        "The ledger and verdict agree on a distinct claim after narrowing.",
        **ok,
    )
    s = lamp()
    s["target_org"]["edits"] = ["unused"]
    s["question"].update(contract_pairs=["toggle"], auto_exclude_other_edits=False)
    put(
        "C17",
        s,
        "scope",
        "control",
        "Silent omission",
        "Boolean false leaves an admitted edit without an exclusion.",
        **reject,
        ce="non_vacuity_defect",
    )
    s = clone(s)
    s["question"]["auto_exclude_other_edits"] = "false"
    put(
        "F19",
        s,
        "scope",
        "finding",
        "The string false enables exclusions",
        "A nonempty string is interpreted as true. A single type change to C17 generates an unrequested scope exclusion.",
        **ok,
    )
    for i, key in [("F20", "missing"), ("F21", "toggle")]:
        s = lamp()
        s["question"].update(contract_pairs=["id", "toggle"], scope_exclusions=[key])
        put(
            i,
            s,
            "scope",
            "finding",
            "Phantom scope condition" if key == "missing" else "Included edit also counts as excluded",
            "No edit named missing exists."
            if key == "missing"
            else "The intervention is in both the contract and the exclusions. The mark becomes conditional even though the intervention was tested.",
            **ok,
            Bulb="held_if",
        )
    s = lamp()
    s["candidate"] = {"active_gamma": ["Relay"]}
    put(
        "L04",
        s,
        "builder",
        "limit",
        "The builder expands an explicit active set",
        "Relay alone is submitted and all three parts end up active. The builder intentionally promotes components but the wrapper does not flag the change.",
        **ok,
        Bulb="held",
        K_sw="held",
    )
    s = lamp()
    s["canddiate"] = faulty()["candidate"]
    put(
        "F22",
        s,
        "builder",
        "finding",
        "Misspelled candidate silently becomes a self-check",
        "The inverted model in C05 is supplied under a misspelled top-level key. The result certifies the target against itself.",
        **ok,
    )
    s = full(lamp())
    s["candidate"]["transport"].update(src_org_id="wrong_source", dst_org_id="wrong_model")
    put(
        "F23",
        s,
        "binding",
        "finding",
        "Full transport names unrelated organizations",
        "Neither transport endpoint identifies the supplied organization. The full IR still certifies.",
        **ok,
    )
    s = full(lamp())
    s["question"]["org_handle"] = "different_target"
    s["candidate"]["question_handle"] = "different_question"
    put(
        "L05",
        s,
        "binding",
        "limit",
        "Object handles are not resolved",
        "The local kernel checks the supplied objects. No registry verifies either handle. An integrating driver needs to do this.",
        **ok,
    )
    s = lamp()
    s["target_org"]["relations"]["Bulb"] = "lamp == mid and ((1 / 0)**0 == 1)"
    put(
        "F24",
        s,
        "parser",
        "finding",
        "Division by zero disappears under exponent zero",
        "Lowering the outer power returns one without validating its base. The formula parser rejects the unwrapped division.",
        **ok,
    )
    s = lamp()
    s["target_org"]["relations"]["Bulb"] = "lamp == mid and (missing_port**0 == 1)"
    put(
        "F25",
        s,
        "parser",
        "finding",
        "Undeclared free name disappears under exponent zero",
        "The same early return hides an invalid port name before footprint checks.",
        **ok,
    )
    s = lamp()
    s["target_org"]["boundaries"] = []
    put(
        "F26",
        s,
        "builder",
        "finding",
        "Empty boundary list is replaced",
        "An explicit empty list becomes b0 despite a nonempty-boundary check in the loader.",
        **ok,
    )
    s = lamp()
    s["target_org"]["components"] = [["Relay", ["lamp"]], ["Relay", ["sw", "mid"]]]
    put(
        "F27",
        s,
        "builder",
        "finding",
        "Duplicate components silently overwrite",
        "A second Relay declaration replaces a conflicting one before the unique-key validator sees the input.",
        **ok,
    )
    s = lamp()
    s["question"]["query"] = {
        "target_ports": ["lamp"],
        "partition_map": [[[False, True], "off"], [[True, False], "on"]],
    }
    put(
        "F28",
        s,
        "builder",
        "finding",
        "Extra partition coordinates vanish",
        "Two values per row for one port are truncated before the kernel validates their lengths.",
        **ok,
    )
    s = lamp()
    s["question"]["query"] = {
        "target_ports": ["lamp"],
        "partition_map": [[[False], "off"], [[False], "on"], [[True], "on"]],
    }
    put(
        "F29",
        s,
        "builder",
        "finding",
        "Conflicting partition labels are accepted",
        "The same output value has two labels. Reversing the rows changes the answer. See the API evidence.",
        **ok,
    )
    s = lamp()
    s["question"]["contract_pairs"] = [["id", "b0"], ["toggle", "b0", "unbound"]]
    put(
        "F30",
        s,
        "builder",
        "finding",
        "A three-element contract pair is truncated",
        "The compact parser drops unbound before IR validation.",
        **ok,
    )
    s = lamp()
    s["question"]["query"] = ["misspelled"]
    put(
        "F31",
        s,
        "diagnostics",
        "finding",
        "Invalid question reported as a refutation",
        "A nonexistent port causes a footprint error. The wrapper labels every component refuted, despite having tested no well-formed query.",
        **reject,
        ce="FootprintViolationError",
    )
    s = missing()
    s["identifiability"] = {"obs_ports": ["lamp"], "feature": "sw"}
    put(
        "F32",
        s,
        "diagnostics",
        "finding",
        "Unstated relay plus diagnostic loses the report",
        "C08 gives a valid unresolved report. An optional feature check raises an uncaught exception before JSON output.",
        error="CFSIRError",
    )
    s = lamp()
    s["identifiability"] = {
        "obs_ports": ["lamp"],
        "obs_values": [{"kind": "bool", "value": True}],
        "feature": "sw",
    }
    put(
        "F33",
        s,
        "diagnostics",
        "finding",
        "Serialized Boolean observations fail to load",
        "The equivalent compact Boolean works in C01. A full GroundBool mapping reaches a coercer that accepts neither mapping nor full JSON.",
        error="CFSIRError",
    )
    s = lamp()
    s["target_org"]["ports"]["w"] = "real"
    s["target_org"]["relations"]["Half"] = "w == 1/2"
    s["identifiability"] = {"obs_ports": ["w"], "obs_values": ["1/2"], "feature": "sw"}
    put(
        "F34",
        s,
        "diagnostics",
        "finding",
        "Real observation read as an enum",
        "The primary account uses an exact half. The optional observation parser treats its rational string as an enum and aborts the CLI.",
        error="FragmentViolationError",
    )
    s = lamp()
    s["identifiability"] = [
        {"obs_ports": ["lamp"], "feature": "sw"},
        {"obs_ports": ["lamp"], "feature": "bad_port"},
    ]
    put(
        "F35",
        s,
        "diagnostics",
        "finding",
        "One invalid diagnostic discards earlier results",
        "A valid primary verdict and first diagnostic are lost when the second feature is invalid.",
        error="CFSIRError",
    )
    s = lamp()
    s["candidate"] = {"active_gamma": []}
    s["dual_metamorphic"] = {}
    put(
        "F36",
        s,
        "diagnostics",
        "finding",
        "Bad optional input suppresses the empty-set stop",
        "An empty active set normally produces the stop in C03. An incomplete dual block causes a raw lookup error before the stop is emitted.",
        error="KeyError",
    )
    s = lamp()
    raw = (
        json.dumps(s)[:-1]
        + ', "candidate": '
        + json.dumps(faulty()["candidate"])
        + ', "candidate": null}'
    )
    put(
        "F37",
        raw,
        "parser",
        "finding",
        "Duplicate JSON candidate keys lose the first model",
        "The raw file deliberately contains two candidate members. The last null replaces the inverted candidate and triggers a self-check.",
        **ok,
    )
    s = lamp()
    s["question"]["cfs_semantics_mode"] = "strict_baseline"
    s["candidate"] = {"cfs_semantics_mode": "strengthened_v1"}
    put(
        "C18",
        s,
        "reference",
        "control",
        "Inconsistent semantics modes",
        "This branch catches the mismatch between the question and candidate.",
        **reject,
        ce="CFSIRError",
    )
    s = lamp()
    s["identifiability"] = {"obs_ports": ["lamp"], "obs_values": [True], "feature": "sw"}
    put(
        "C19",
        s,
        "reference",
        "control",
        "Impossible observation",
        "A lit lamp at baseline has no witness.",
        **ok,
        ident="obs_infeasible",
    )
    for k, h in [("C20", "hidden"), ("F38", "lamp\x00free")]:
        s = lamp()
        t = s["target_org"]
        t["ports"][h] = "bool"
        t["components"] = {"R": ["lamp", h]}
        t["relations"]["R"] = {"rows": [[False, False], [True, True], [False, True], [True, False]]}
        m = clone(t)
        m["org_id"] = "incomplete"
        m["relations"]["R"]["rows"] = m["relations"]["R"]["rows"][:2]
        s["candidate"] = {"model_org": m}
        s["question"]["query"] = [h]
        s["identifiability"] = {"obs_ports": ["lamp"], "feature": h}
        if k == "C20":
            put(
                k,
                s,
                "symbols",
                "control",
                "Query the independent bit directly",
                "The target admits both answers under both edits. The model permits only the value of lamp.",
                **reject,
                ident="ambiguous",
            )
        else:
            put(
                k,
                s,
                "symbols",
                "finding",
                "The main answer itself differs under both edits",
                "Only a port name changes from C20. Both target answers are possible each time. The candidate admits only false at baseline and only true after the toggle. The account and its query-fidelity check both certify.",
                **ok,
                ident="identified",
                clamp=False,
            )
    exact = "1.0000000000000001"
    t = dict(
        org_id="target",
        ports={"x": "real", "y": "real"},
        knobs=[dict(comp_id="K", port_id="x", edit_id="go", values=[exact], baseline=[0])],
        relations={"R": "y == x"},
    )
    m = clone(t)
    m["org_id"] = "rounded"
    m["knobs"][0]["values"] = ["1.0"]
    s = dict(target_org=t, candidate=dict(model_org=m), question=dict(query=["y"]))
    put(
        "C21",
        s,
        "precision",
        "control",
        "Exact decimal string",
        "The target sets x to 1.0000000000000001 and the model sets it to 1.0. The output equals x.",
        **reject,
        ce="f1_counterexample",
    )
    raw = json.dumps(s, indent=2).replace(json.dumps(exact), exact)
    put(
        "F39",
        raw,
        "precision",
        "finding",
        "JSON number loses the deciding digit",
        "Removing quotes from the exact decimal in C21 rounds it to 1.0 before conversion to a rational. The distinct changes collapse to one value.",
        **ok,
    )
    (where / "catalog.json").write_text(json.dumps(catalog, indent=2) + "\n")
    print("Wrote", len(catalog), "cases")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, default=ROOT / "cases")
    produce(p.parse_args().out)
