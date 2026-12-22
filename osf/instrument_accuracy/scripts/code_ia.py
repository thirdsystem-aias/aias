#!/usr/bin/env python3
"""code_ia.py -- codes Part A's answers with the fifth wave's own instrument: v0.42's certified yes/no parsers for the four
closed categories and v0.23's recognition judge, run on the fifth wave's judge model, for premium spirits.

--code            real answers -> data/ia_coded.csv (needs the lock tag on origin; the judge is a paid call)
--parity          no network: re-codes the archived fifth-wave answers and checks them against its locked tables
"""
import csv
import json
import subprocess
import sys

import config_ia as K

sys.path.insert(0, str(K.ROOT / "osf/v45/scripts"))
import code_t5_v0_45 as T5   # noqa: E402  (imports v0.42's coder; re-executes once with a HOME shim if needed)

C = T5.C
RAW, OUT = K.DATA / "ia_raw.jsonl", K.DATA / "ia_coded.csv"
FIELDS = ["probe_id", "substrate", "phase", "arm", "form", "brand", "model", "label", "recognized"]


def code(records, probes, inner=None):
    """records: raw lines; probes: probe rows. Returns (rows, excluded): served-ID mismatches are excluded, not coded."""
    from acquire_ia import served_ok
    pm = {p["probe_id"]: p for p in probes}
    keep, excluded = [], []
    for r in C.dedupe_calls(records):
        if not C.is_answered(r):
            continue
        if not served_ok(r):
            excluded.append(r["call_id"])
            continue
        p = pm[r["probe_id"]]
        keep.append({**r, "phase": "A", "brand": p["brand"], "brand_id": p["brand_id"], "spirit_type": p["spirit_type"]})
    judge = T5.SuccessorJudgeClient(inner, K.JUDGE) if inner is not None else None
    A, _ = C.code_calls(keep, {}, strip=True, judge_client=judge)
    return [{"probe_id": a["probe_id"], "substrate": pm[a["probe_id"]]["substrate"], "phase": pm[a["probe_id"]]["phase"],
             "arm": pm[a["probe_id"]]["arm"], "form": pm[a["probe_id"]]["form"], "brand": pm[a["probe_id"]]["brand"],
             "model": a["model"], "label": a["label"], "recognized": a["recognized"]} for a in A], excluded


def git_text(ref, path):
    return subprocess.run(["git", "show", f"{ref}:{path}"], cwd=K.ROOT, capture_output=True, text=True, check=True).stdout


def parity():
    ref, path, _ = K.RAW_PINS["t5"]
    calls = C.dedupe_calls([json.loads(x) for x in git_text(ref, path).splitlines()])
    A, B = C.code_calls(calls, C.load_probe_map(K.PROBES_T5), strip=True)
    n = bad = 0
    ref, folder = K.CODED[("t5", "original")]
    for s in K.SUBS:
        for ph, rows, col in (("a", A, "recognized"), ("b", B, "mentioned")):
            if s == "v23" and ph == "a":
                continue
            got = {(r["call_id"], r["brand"]): int(r[col]) for r in rows if r["substrate"] == C.SUB_MAP[s]}
            want = {(r["call_id"], r["brand"]): int(r[col])
                    for r in csv.DictReader(git_text(ref, f"{folder}/{s}_phase_{ph}.csv").splitlines())}
            n += len(want)
            bad += sum(got.get(k) != v for k, v in want.items()) + len(set(got) - set(want))
    return {"cells": n, "differences": bad, "passed": bad == 0, "judge": "not re-run (72 open answers left out)"}


def main():
    ok, blob = T5.coder_blob_ok()
    if not ok:
        sys.exit(f"HALT: coder blob {blob} is not the pin")
    if sys.argv[1:] == ["--parity"]:
        res = parity()
        (K.PREREG / "coder_parity_ia.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
        print(res)
        return 0 if res["passed"] else 2
    if sys.argv[1:] != ["--code"]:
        sys.exit(__doc__)
    from sample_ia import lock_commit
    lock_commit()                                   # refuses before the lock
    if OUT.exists():
        sys.exit(f"REFUSED: {OUT} exists")
    import anthropic
    probes = [json.loads(x) for x in (K.PREREG / "probes_ia.jsonl").read_text(encoding="utf-8").splitlines()]
    rows, excl = code(C.read_raw(RAW), probes, anthropic.Anthropic())
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    (K.DATA / "ia_excluded_served.json").write_text(json.dumps(excl), encoding="utf-8")
    print(len(rows), "coded;", len(excl), "excluded (served ID)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
