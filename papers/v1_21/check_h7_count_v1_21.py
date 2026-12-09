#!/usr/bin/env python3
"""
check_h7_count_v1_21.py - why H7_t5 counts fewer windows than were judged (paper r1, 9 December 2026). Descriptive
check only; changes no locked file and no verdict.

Applies the locked scorer's own H7_t5 window filter (score_v1_21.h7_t5: valid J1 and J2 outputs that BOTH refer to
the brand) to the deposited Stage J unit outcomes, and lists every judged t5 window the filter leaves out, with the
reason and both judges' stored replies (data/judge_raw_v1_21.jsonl, main pass). Output: h7_window_count_v1_21.json
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
V121 = ROOT / "osf/methodology/v1_21"
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(V121 / "scripts"))


def main() -> int:
    import score_v1_21 as T
    sj, waves = T.read_stage_j(V121 / "outputs")
    w5 = waves["t5"]
    verdicts = json.loads((V121 / "outputs/v1_21_verdicts.json").read_text(encoding="utf-8"))
    h7 = verdicts["H7_t5_Self_Preference"]
    raw = {}
    for line in (V121 / "data/judge_raw_v1_21.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line)
            if r["pass"] == "main" and r.get("valid"):
                raw[(r["role"], r["unit_id"])] = r["text"]
    import csv
    with (V121 / "prereg/units_v1_21.csv").open(encoding="utf-8", newline="") as f:
        texts = {u["unit_id"]: u["text"] for u in csv.DictReader(f)}
    left_out = []
    counted = 0
    for r in w5.rows:
        a, b = r["J1"], r["J2"]
        reasons = []
        if a["status"] != T.VALID:
            reasons.append(f"J1 status {a['status']}")
        if b["status"] != T.VALID:
            reasons.append(f"J2 status {b['status']}")
        if a["status"] == T.VALID and not a["refers"]:
            reasons.append("J1 refers_to_brand = false")
        if b["status"] == T.VALID and not b["refers"]:
            reasons.append("J2 refers_to_brand = false")
        if reasons:
            uid = r.get("unit_id")
            left_out.append({"unit_id": uid, "category": r["category"], "brand": r["brand"],
                             "provider": r["provider"], "model": r.get("model"), "reasons": reasons,
                             "window_text": texts.get(uid),
                             "J1_reply": raw.get(("J1", uid)), "J2_reply": raw.get(("J2", uid))})
        else:
            counted += 1
    n_units = sum(1 for _ in (V121 / "prereg/units_v1_21.csv").open(encoding="utf-8")) - 1
    out = {"what": "H7_t5 window count: judged t5 windows vs windows counted by the locked H7_t5 filter",
           "rule": "score_v1_21.h7_t5: windows with valid J1 and J2 outputs that both refer to the brand",
           "units_csv_rows": n_units, "stage_j_t5_rows": len(w5.rows), "counted_by_filter": counted,
           "counted_in_verdicts": h7["n_own_provider"] + h7["n_other"], "left_out": left_out,
           "reproduces_verdict_count": counted == h7["n_own_provider"] + h7["n_other"],
           "inputs_sha256": {p: hashlib.sha256((V121 / p).read_bytes()).hexdigest() for p in
                             ("outputs/unit_outcomes_t5_v1_21.csv", "outputs/v1_21_verdicts.json",
                              "data/judge_raw_v1_21.jsonl", "prereg/units_v1_21.csv")},
           "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (HERE / "h7_window_count_v1_21.json").write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n",
                                                     encoding="utf-8")
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
