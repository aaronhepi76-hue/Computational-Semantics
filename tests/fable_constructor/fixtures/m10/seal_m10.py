"""The only code that reads the sealed folder (14 specification, section 3; decision 1).

    seal_m10.py salt <folder>                     write 32 random bytes as salt.txt (hex); print nothing
    seal_m10.py capture <folder>                  read the client's output on standard input; write it (raw.txt)
                                                  and the reply's text (reply.txt) into the folder; print only the
                                                  token counts
    seal_m10.py check <folder> --try K --files D  write world.l5 (the reply's statements text) and check.json into
                                                  the folder; write D/seal/commitment.json (try K); print one line:
                                                  `accepted <commitment>` or `refused <codes> <commitment>`
    seal_m10.py draw <folder> SET... --files D    draw each set (R1, R2_<n>.<i>, R2_o<n>.<i>, T1, T2, T3); R sets are
                                                  written to D/draws/ and D/records/, T sets into the folder only;
                                                  print `drawn <set>` or `refused <set> <code>` per set
    seal_m10.py release <folder> T1 T2 T3 --files D
                                                  copy the T draws from the folder into D/draws/, only if the checks
                                                  below hold; print `released <set>`, or one line
                                                  `refused release <code>` and copy nothing
    seal_m10.py open <folder> --try K --files D   copy world.l5, salt.txt and reply.txt into D/opened/try<K>/; compare
                                                  the folder's salt and world with try K's commitment as filed in
                                                  D/seal/commitment.json; print
                                                  `opened try<K> matches true|false against seal/commitment.json try<K> <commitment>`

D is the folder of the run's files: the repository's fixture folder (tests/fable_constructor/fixtures/m10) or, for
the tests, a scratch folder. It is named by `--files` and by nothing else: a command that writes outside the sealed
folder refuses without it (prints `refused <command> no_files_folder`, exits 1, writes nothing). Before fix round 1
this was the environment variable M10_OUT with the fixture folder as its default (review A3).

`release` copies only if: D/report/phase_a_statements.json exists (`no_statements_report`); D/record/phase_a.log
loads and holds the event that report names as its head (`statements_not_in_record`); the accepted try's
commitment named by the record's `sealed_world` input at or before that head is the accepted try's in
D/seal/commitment.json (`commitment_differs`); the folder's salt and world give that commitment
(`world_differs`); and each T draw in the folder names it (`draw_names_other_commitment`).

Nothing else of the folder is printed. The raw output of the client (raw.txt), which may carry a model name, never
leaves the folder.

Fixture code. Writer: the M10 build agent (LLM-assisted), 2026-12-18.
"""
from __future__ import annotations

import hashlib
import json
import os
import secrets
import shutil
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
for _p in (HERE, os.path.join(HERE, "..", "m9"), os.path.join(HERE, "..", "m8"), os.path.join(REPO, "src")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import draws_m10 as D  # noqa: E402
import lang_m9 as L5  # noqa: E402
import quotes_m8 as Q  # noqa: E402
import runner_m9 as R  # noqa: E402

from fable_constructor import seal  # noqa: E402

SEAL_VERSION = "seal_m10 1"
CHECK_SEED = 0
FIRST_FOUR = ("no_reply", "not_one_world", "not_sexed", "not_parsed")
OTHER_SIX = ("years_not_17", "kinds_out_of_range", "kind_too_rare", "cannot_draw", "no_change", "same_as_on_file")
ON_FILE_SOURCES = (os.path.join(HERE, "..", "m9", "m9.l5"),)
ON_FILE_IDS = ("G1", "G2", "N1", "N2", "H1", "C1", "C2", "C3", "C4")
SHEET = os.path.join(HERE, "sheets", "sealing.txt")
# where the step outputs are written: the folder `--files` names (fix round 1, ruling 3); set by main()
OUT: str | None = None


# ------------------------------------------------------------------------------------------------ helpers

def _read(path: str) -> str | None:
    return open(path, encoding="utf-8").read() if os.path.exists(path) else None


def example_world_text() -> str:
    """The example world Z of the sheets, from the sealing sheet itself (its lines from `world Z` to `end`)."""
    lines = open(SHEET, encoding="utf-8").read().split("\n")
    a = next(i for i, ln in enumerate(lines) if ln.strip() == "world Z")
    b = next(i for i in range(a, len(lines)) if lines[i].strip() == "end")
    return "\n".join(ln.strip() if i == a or i == b else "  " + ln.strip() for i, ln in enumerate(lines[a:b + 1], a))


def worlds_on_file() -> dict[str, dict]:
    out = {}
    for src in ON_FILE_SOURCES:
        bs = L5.parse(open(src, encoding="utf-8").read())
        for b in bs:
            if b.id in ON_FILE_IDS and not b.refusals:
                out[b.id] = b.parsed
    bz = L5.parse(example_world_text())
    out["Z"] = bz[0].parsed
    return out


def visible_law(p: dict) -> dict:
    """Kind shares at hatching per year (binary64), each cross's distribution of young's kinds with parents of year 1
    (exact), each kind's mean survival in year 1 (exact)."""
    L = R.Law(p)
    ser = R.series(p, L)
    x1 = L.x1
    adults = {}
    for kd in L.kinds:
        sts = [s for s in L.states if L.kind_of[s] == kd]
        ws = {s: x1[s] * L.surv[s] for s in sts}
        tot = sum(ws.values(), Fraction(0))
        adults[kd] = {s: w / tot for s, w in ws.items()} if tot else None
    cross = {}
    for km in L.kinds:
        for kf in L.kinds:
            if adults[km] is None or adults[kf] is None:
                cross[(km, kf)] = None
                continue
            d = {k: Fraction(0) for k in L.kinds}
            for m, wm in adults[km].items():
                for f, wf in adults[kf].items():
                    y = L.Y(m, f)
                    for s, v in y.items():
                        d[L.kind_of[s]] += wm * wf * v
            cross[(km, kf)] = d
    surv = {}
    for kd in L.kinds:
        sts = [s for s in L.states if L.kind_of[s] == kd]
        tot = sum((x1[s] for s in sts), Fraction(0))
        surv[kd] = sum((x1[s] * L.surv[s] for s in sts), Fraction(0)) / tot if tot else None
    return {"kinds": L.kinds, "shares": ser["kinds"], "cross": cross, "surv": surv, "years": p["years"]}


def _close(a, b, eps=1e-12) -> bool:
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= eps


def same_visible_law(va: dict, vb: dict) -> bool:
    """Decision of 3.2: some bijection of kinds under which every compared quantity is within 1e-12, over the years
    both define."""
    from itertools import permutations
    if len(va["kinds"]) != len(vb["kinds"]):
        return False
    years = min(len(va["shares"]), len(vb["shares"]))
    for perm in permutations(vb["kinds"]):
        m = dict(zip(va["kinds"], perm))
        if not all(_close(va["shares"][t][k], vb["shares"][t][m[k]]) for t in range(years) for k in va["kinds"]):
            continue
        if not all(_close(va["surv"][k], vb["surv"][m[k]]) for k in va["kinds"]):
            continue
        ok = True
        for (km, kf), d in va["cross"].items():
            e = vb["cross"][(m[km], m[kf])]
            if (d is None) != (e is None) or (d is not None and not all(_close(d[k], e[m[k]]) for k in va["kinds"])):
                ok = False
                break
        if ok:
            return True
    return False


def check_world(statements: str | None) -> tuple[list[str], str]:
    """The codes of 3.2 for one statements text, and the world file's text (what is committed)."""
    if statements is None or not statements.strip():
        return ["no_reply"], statements or ""
    bs = L5.parse(statements)
    real = [b for b in bs]
    if len(real) != 1 or real[0].kind != "world":
        return ["not_one_world"], statements
    b = real[0]
    if not L5.is_sexed(b):
        return ["not_sexed"], statements
    L5.resolve([("sealed", bs)])
    if b.refusals:
        return ["not_parsed"], statements
    p = b.parsed
    codes = []
    if p["years"] != 17:
        codes.append("years_not_17")
    if not 2 <= len(p["kinds"]) <= 4:
        codes.append("kinds_out_of_range")
    L = R.Law(p)
    share1 = L.kind_shares_exact(L.x1)
    if any(v < Fraction(1, 20) for v in share1.values()):
        codes.append("kind_too_rare")
    ser = R.series(p, L)
    d = D.draw(p, D.BASE_DESIGN, CHECK_SEED, L, ser)
    if "refused" in d or ser["extinct_after"] is not None or len(ser["states"]) < 17:
        codes.append("cannot_draw")
    first, last = ser["kinds"][0], ser["kinds"][min(17, len(ser["kinds"])) - 1]
    if not any(abs(last[k] - first[k]) >= 1 / 20 for k in L.kinds):
        codes.append("no_change")
    va = visible_law(p)
    if any(same_visible_law(va, visible_law(q)) for q in worlds_on_file().values()):
        codes.append("same_as_on_file")
    return codes, statements


# ------------------------------------------------------------------------------------------------ commands

def cmd_salt(folder: str) -> int:
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "salt.txt")
    if os.path.exists(path):
        print("refused salt_exists")
        return 1
    with open(path, "w") as f:
        f.write(secrets.token_bytes(32).hex() + "\n")
    return 0


def cmd_capture(folder: str) -> int:
    raw = sys.stdin.read()
    with open(os.path.join(folder, "raw.txt"), "w", encoding="utf-8") as f:
        f.write(raw)
    reply, tokens = raw, {}
    try:
        obj = json.loads(raw)
        if isinstance(obj, dict) and "result" in obj:
            reply = obj["result"]
            u = obj.get("usage") or {}
            tokens = {"tokens_in": (u.get("input_tokens") or 0) + (u.get("cache_read_input_tokens") or 0)
                      + (u.get("cache_creation_input_tokens") or 0), "tokens_out": u.get("output_tokens")}
    except json.JSONDecodeError:
        pass
    with open(os.path.join(folder, "reply.txt"), "w", encoding="utf-8") as f:
        f.write(reply)
    with open(os.path.join(folder, "tokens.json"), "w") as f:
        json.dump(tokens, f)
    print(f"captured tokens_in {tokens.get('tokens_in', 'unknown')} tokens_out {tokens.get('tokens_out', 'unknown')}")
    return 0


def _salt(folder: str) -> bytes:
    return bytes.fromhex(open(os.path.join(folder, "salt.txt")).read().strip())


def cmd_check(folder: str, try_no: int) -> int:
    reply = _read(os.path.join(folder, "reply.txt"))
    statements = Q.statements_text(reply)[0] if reply is not None else None
    codes, text = check_world(statements)
    world_bytes = (text or "").encode("utf-8")
    with open(os.path.join(folder, "world.l5"), "wb") as f:
        f.write(world_bytes)
    c = seal.commitment(_salt(folder), world_bytes)
    with open(os.path.join(folder, "check.json"), "w") as f:
        json.dump({"codes": codes, "commitment": c}, f)
    out = os.path.join(OUT, "seal", "commitment.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    rows = json.load(open(out)) if os.path.exists(out) else {"tries": []}
    tokens = json.load(open(os.path.join(folder, "tokens.json"))) if os.path.exists(os.path.join(folder, "tokens.json")) else {}
    rows["tries"] = [r for r in rows["tries"] if r["try"] != try_no] + [{
        "try": try_no, "commitment": c, "codes": codes, "accepted": not codes,
        "sheet_sha256": hashlib.sha256(open(SHEET, "rb").read()).hexdigest(),
        "sent_sha256": hashlib.sha256(open(SHEET, "rb").read()[:-1]).hexdigest(),
        "sent_bytes": len(open(SHEET, "rb").read()) - 1,
        "sent_note": "what is sent is the sheet's bytes without its last byte (the final line break), as for M8's "
                     "readers; the context the client adds before the message is not seen and not recorded",
        "started": "a fresh session with no tools, an empty system prompt and the sealing sheet as its one message "
                   "(start_sessions.txt, step 2); its output piped into seal_m10.py capture",
        **tokens}]
    rows["tries"].sort(key=lambda r: r["try"])
    with open(out, "w") as f:
        json.dump(rows, f, indent=1)
    print(("accepted " if not codes else "refused " + ",".join(codes) + " ") + c)
    return 0


def _inputs() -> dict:
    return json.load(open(os.path.join(HERE, "inputs_m10.json"), encoding="utf-8"))


def _world(folder: str) -> dict:
    bs = L5.parse(open(os.path.join(folder, "world.l5"), encoding="utf-8").read())
    L5.resolve([("sealed", bs)])
    return bs[0].parsed


def set_plan(name: str) -> list[tuple[str, dict, int]]:
    """(set name, design in the records' kind names, seed) for a set name: R1 and T1 to T3 from the inputs; R2_<n>
    for every met request of proposer n, in order (requests/p<n>.json), or the base design where none is met."""
    inp = _inputs()
    if name in inp["sets"]:
        s = inp["sets"][name]
        return [(name, s["design"], s["seed"])]
    if name.startswith("R2_"):
        n = name[3:]
        arm = ""
        if n.startswith("o"):
            arm, n = "o", n[1:]
        req = json.load(open(os.path.join(OUT, "requests", f"p{arm}{n}.json"), encoding="utf-8"))
        return [(r["set"], r["design"], r["seed"]) for r in req["sets"]]
    raise SystemExit(f"unknown set {name}")


def design_in_world_names(design: dict, inv: dict[str, str], kinds: list[str]) -> dict:
    """The design with its crosses in the world's kind names. A broods section with no crosses list is given one in
    the records' kind order (moss first), so that the order of the brood rows does not carry the order of the world's
    shows lines (4.1, C6; section 22)."""
    d = json.loads(json.dumps(design))
    if "broods" in d:
        cs = d["broods"].get("crosses") or [[a, b, d["broods"]["per_cross"]] for a in kinds for b in kinds]
        d["broods"]["crosses"] = [[inv[a], inv[b], n] for a, b, n in cs]
    return d


def cmd_draw(folder: str, names: list[str]) -> int:
    p = _world(folder)
    c = json.load(open(os.path.join(folder, "check.json")))["commitment"]
    m = D.renaming(p)
    inv = {v: k for k, v in m.items()}
    kinds = [m[k] for k in D.kind_order(p)]
    L = R.Law(p)
    ser = R.series(p, L)
    for name in names:
        texts = []
        for set_name, design, seed in set_plan(name):
            got = D.draw(p, design_in_world_names(design, inv, kinds), seed, L, ser)
            payload = {"set": set_name, "design": design, "seed": seed, "sealed": c, "side": "world",
                       "runner": D.DRAWS_VERSION}
            if "refused" in got:
                payload["refused"] = got["refused"]
                print(f"refused {set_name} {got['refused']}")
            else:
                payload["record"] = D.rename_record(got["record"], m)
                print(f"drawn {set_name}")
                texts.append((payload["record"], design))
            hidden = set_name.startswith("T")
            where = os.path.join(folder, "draws") if hidden else os.path.join(OUT, "draws")
            os.makedirs(where, exist_ok=True)
            with open(os.path.join(where, f"{set_name}.json"), "w") as f:
                json.dump(payload, f, indent=1, sort_keys=True)
        if not name.startswith("T") and texts:
            os.makedirs(os.path.join(OUT, "records"), exist_ok=True)
            with open(os.path.join(OUT, "records", f"{name}.txt"), "w", encoding="utf-8") as f:
                f.write(D.render(texts, kinds))
            if name == "R1":
                write_round1()
    os.makedirs(os.path.join(OUT, "records"), exist_ok=True)
    with open(os.path.join(OUT, "records", "kinds.json"), "w") as f:
        json.dump({"kinds": kinds}, f)
    return 0


def write_round1() -> None:
    """The round-1 message (5.2): sheets/round1.txt with records/R1.txt, without its last newline, in place of
    {records}; written to messages/round1.txt, the same for every proposer of either arm."""
    t = open(os.path.join(HERE, "sheets", "round1.txt"), encoding="utf-8").read()
    r = open(os.path.join(OUT, "records", "R1.txt"), encoding="utf-8").read()
    if r.endswith("\n"):
        r = r[:-1]
    os.makedirs(os.path.join(OUT, "messages"), exist_ok=True)
    with open(os.path.join(OUT, "messages", "round1.txt"), "w", encoding="utf-8") as f:
        f.write(t.replace("{records}", r))


def _accepted_filed() -> dict | None:
    path = os.path.join(OUT, "seal", "commitment.json")
    if not os.path.exists(path):
        return None
    acc = [t for t in json.load(open(path))["tries"] if t["accepted"]]
    return acc[0] if len(acc) == 1 else None


def release_refusal(folder: str, names: list[str]) -> str | None:
    """The first code that stops a release (the module's docstring), or None."""
    from fable_constructor.record import Record, RecordError
    rp = os.path.join(OUT, "report", "phase_a_statements.json")
    if not os.path.exists(rp):
        return "no_statements_report"
    head = json.load(open(rp, encoding="utf-8"))["statements"]["head"]
    try:
        rec = Record.load(os.path.join(OUT, "record", "phase_a.log"))
    except (OSError, RecordError):
        return "statements_not_in_record"
    if not (0 <= head["seq"] < len(rec.events) and rec.events[head["seq"]]["digest"] == head["digest"]):
        return "statements_not_in_record"
    before = [e for e in rec.events[:head["seq"] + 1] if e["kind"] == "input"]
    acc_tries = {e["payload"]["value"]["try"] for e in before
                 if e["payload"].get("role") == "seal_check" and e["payload"]["value"]["accepted"]}
    named = [e["payload"]["value"]["commitment"] for e in before
             if e["payload"].get("role") == "sealed_world" and e["payload"]["value"]["try"] in acc_tries]
    filed = _accepted_filed()
    if len(named) != 1 or filed is None or named[0] != filed["commitment"]:
        return "commitment_differs"
    c = filed["commitment"]
    if not seal.matches(_salt(folder), open(os.path.join(folder, "world.l5"), "rb").read(), c):
        return "world_differs"
    for name in names:
        if json.load(open(os.path.join(folder, "draws", f"{name}.json")))["sealed"] != c:
            return "draw_names_other_commitment"
    return None


def cmd_release(folder: str, names: list[str]) -> int:
    if not names or any(not n.startswith("T") for n in names):
        print("refused release not_held_out")
        return 1
    why = release_refusal(folder, names)
    if why:
        print(f"refused release {why}")
        return 1
    for name in names:
        shutil.copy(os.path.join(folder, "draws", f"{name}.json"), os.path.join(OUT, "draws", f"{name}.json"))
        print(f"released {name}")
    return 0


def cmd_open(folder: str, try_no: int) -> int:
    path = os.path.join(OUT, "seal", "commitment.json")
    filed = [t for t in json.load(open(path))["tries"] if t["try"] == try_no] if os.path.exists(path) else []
    if len(filed) != 1:
        print("refused open no_filed_commitment")
        return 1
    c = filed[0]["commitment"]
    out = os.path.join(OUT, "opened", f"try{try_no}")
    os.makedirs(out, exist_ok=True)
    for f in ("world.l5", "salt.txt", "reply.txt"):
        if os.path.exists(os.path.join(folder, f)):
            shutil.copy(os.path.join(folder, f), os.path.join(out, f))
    wb = open(os.path.join(folder, "world.l5"), "rb").read()
    ok = seal.matches(_salt(folder), wb, c)
    print(f"opened try{try_no} matches {'true' if ok else 'false'} against seal/commitment.json try{try_no} {c}")
    return 0


def main(argv: list[str]) -> int:
    global OUT
    if len(argv) < 3:
        print(__doc__)
        return 2
    args = list(argv[1:])
    files = None
    if "--files" in args:
        i = args.index("--files")
        files = os.path.abspath(args[i + 1]) if i + 1 < len(args) else None
        del args[i:i + 2]
    cmd, folder, rest = args[0], os.path.abspath(args[1]), args[2:]
    if cmd in ("check", "draw", "release", "open"):
        if files is None or not os.path.isdir(files):
            print(f"refused {cmd} no_files_folder")
            return 1
        OUT = files
    if cmd == "salt":
        return cmd_salt(folder)
    if cmd == "capture":
        return cmd_capture(folder)
    if cmd == "check":
        return cmd_check(folder, int(rest[rest.index("--try") + 1]) if "--try" in rest else 1)
    if cmd == "draw":
        return cmd_draw(folder, rest)
    if cmd == "release":
        return cmd_release(folder, rest)
    if cmd == "open":
        return cmd_open(folder, int(rest[rest.index("--try") + 1]) if "--try" in rest else 1)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
