#!/usr/bin/env python3
"""code_v0_66.py -- codes the answers with the fifth wave's own instrument: v0.42's certified yes/no parsers, unchanged. No model
is called and no judge is used.

--code            real answers -> data/v66_coded.csv (needs the lock tag on origin)
--draw-recheck    after coding: the blind list for the second web search of names (section 5.3) -> data/recheck_todo_v0_66.csv
--parity          re-codes the archived fifth-wave recognition answers and checks them against its locked tables
"""
import csv
import json
import random
import sys

import config_v0_66 as K

sys.path.insert(0, str(K.ROOT / "osf/v45/scripts"))
import code_t5_v0_45 as T5   # noqa: E402  (imports v0.42's coder; re-executes once with a HOME shim if needed)
from lock_v0_66 import git_bytes, lock_commit, seed   # noqa: E402

C = T5.C
RAW, OUT, TODO = K.DATA / "v66_raw.jsonl", K.DATA / "v66_coded.csv", K.DATA / "recheck_todo_v0_66.csv"
FIELDS = ["probe_id", "substrate", "arm", "kind", "form", "brand", "model", "label", "recognized", "text"]


def code(records, probes):
    """raw lines + questions -> (rows, excluded). Answers served by another model are excluded, not coded."""
    from acquire_v0_66 import served_ok
    pm = {p["probe_id"]: p for p in probes}
    keep, excluded = [], []
    for r in C.dedupe_calls(records):
        if C.is_answered(r):
            (keep if served_ok(r) else excluded).append(r)
    named = [{**r, "phase": "A", "brand": pm[r["probe_id"]]["brand"], "brand_id": pm[r["probe_id"]]["brand_id"]} for r in keep]
    A, _ = C.code_calls(named, {}, strip=True)
    text = {r["call_id"]: r["text"] for r in keep}
    rows = [{**{k: pm[a["probe_id"]][k] for k in ("probe_id", "substrate", "arm", "kind", "form", "brand")}, "model": a["model"],
             "label": a["label"], "recognized": a["recognized"], "text": text[a["call_id"]]} for a in A]
    return rows, [r["call_id"] for r in excluded]


def recheck_list(rows, seed_int):
    """Every invented name that any model recognized, with as many that none did, in random order and with no mark."""
    inv = {}
    for r in rows:
        if r["arm"] == "invented":
            inv[r["brand"]] = inv.get(r["brand"], False) or bool(int(r["recognized"]))
    rng = random.Random(seed_int)
    yes, no = sorted(b for b, v in inv.items() if v), sorted(b for b, v in inv.items() if not v)
    out = yes + rng.sample(no, min(len(yes), len(no)))
    rng.shuffle(out)
    return out


def parity():
    calls = C.dedupe_calls([json.loads(x) for x in git_bytes(*K.T5_RAW).decode("utf-8").splitlines()])
    A, _ = C.code_calls([c for c in calls if c["phase"] == "A" and c["substrate"] in K.SUBS], C.load_probe_map(K.PROBES_T5), strip=True)
    got, n, bad = {(r["call_id"], r["brand"]): (r["label"], int(r["recognized"])) for r in A}, 0, 0
    for s in K.SUBS:
        for r in csv.DictReader(git_bytes(K.T5_CODED[0], f"{K.T5_CODED[1]}/{s}_phase_a.csv").decode("utf-8").splitlines()):
            n += 1
            bad += got.get((r["call_id"], r["brand"])) != (r["label"], int(r["recognized"]))
    return {"answers": n, "differences": bad + abs(len(got) - n), "passed": bad == 0 and len(got) == n}


def write(path, rows, fields):
    if path.exists():
        sys.exit(f"REFUSED: {path} exists")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def main():
    ok, blob = T5.coder_blob_ok()
    if not ok:
        sys.exit(f"HALT: coder blob {blob} is not the pin")
    if sys.argv[1:] == ["--parity"]:
        res = parity()
        (K.PREREG / "coder_parity_v0_66.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
        print(res)
        return 0 if res["passed"] else 2
    if sys.argv[1:] not in (["--code"], ["--draw-recheck"]):
        sys.exit(__doc__)
    lock_commit()
    if sys.argv[1] == "--draw-recheck":
        names = recheck_list(list(csv.DictReader(open(OUT, encoding="utf-8"))), seed("recheck"))
        write(TODO, [{"name": n} for n in names], ["name", "found", "url", "checked_by", "checked_utc"])
        print(len(names), "names to search again")
        return 0
    probes = [json.loads(x) for x in (K.PREREG / "probes_v0_66.jsonl").read_text(encoding="utf-8").splitlines()]
    rows, excl = code(C.read_raw(RAW), probes)
    write(OUT, rows, FIELDS)
    print(len(rows), "coded;", len(excl), "excluded (served ID):", excl)
    return 0


if __name__ == "__main__":
    sys.exit(main())
