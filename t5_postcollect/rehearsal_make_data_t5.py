#!/usr/bin/env python3
"""SYNTHETIC REHEARSAL, NOT RESULTS. Writes a synthetic t5 collection into WORK/osf/v45/data of a scratch clone:
t5_raw.jsonl (876 calls in t4's raw schema, from the locked tests' generator make_synthetic_t5 -> v0.42's
make_synthetic_t4), t5_batches.jsonl (journal, every batch recorded), collect_v0_45.log (the exact line formats the
locked acquire_v0_45.py prints, with one $80 pause and an approval relaunch), t5_budget_state.json (the approval),
t5_availability_v0_45.json; and a 3-row fixture FIXTURE (one v0.23 Phase A, one v0.19 Phase A, one Phase B call).
Every number in these files is invented. No model is called.

  python3 rehearsal_make_data_t5.py WORK FIXTURE
"""
import json
import sys
from pathlib import Path

work, fixture = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
sys.path.insert(0, str(work / "osf/v45/scripts"))
sys.path.insert(0, str(work / "osf/v45/scripts/tests"))
import make_synthetic_t5 as M5   # noqa: E402
import score_v0_42 as S          # noqa: E402

data = work / "osf/v45/data"
tmp = work.parent / "synthetic_gen"
base = M5.base_maps(S.load_t3_table())
raw, _, _ = M5.wave(lambda m, c, r: M5.noisy(base[m], m, c, r, 7), tmp, "t5", "2026-12-03T06:05:00+00:00",
                    end="2026-12-03T13:00:00+00:00")
(data / "t5_raw.jsonl").write_text((tmp / "t5_raw.jsonl").read_text(encoding="utf-8"), encoding="utf-8")

ok = [r for r in raw if r.get("status") == "ok"]
pick = [next(r for r in ok if r["call_id"].startswith("v23|A")), next(r for r in ok if r["call_id"].startswith("v19|A")),
        next(r for r in ok if r["phase"] == "B")]
fixture.parent.mkdir(parents=True, exist_ok=True)
fixture.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in pick), encoding="utf-8")

ids = sorted({r.get("batch_id") for r in raw if r.get("batch_id")})
with open(data / "t5_batches.jsonl", "w", encoding="utf-8") as f:
    for b in (ids or ["SYNTHETIC-batch-1"]):
        f.write(json.dumps({"event": "created", "batch_id": b, "utc": "2026-12-03T06:05:00+00:00", "requests": []}) + "\n")
        f.write(json.dumps({"event": "recorded", "batch_id": b, "utc": "2026-12-03T06:30:00+00:00"}) + "\n")

summ = lambda spent, halted, reason, appr: str({
    "actual_calls_usd": round(spent - 2.5, 4), "judge_reserve_usd": 2.5, "spent_usd": spent, "reserved_in_flight_usd": 0.0,
    "pause_at_usd": 80.0, "cap_usd": 100.0, "approved_past_80": appr, "approved_projection": False,
    "halted": halted, "halt_reason": reason})
log = [
    "SYNTHETIC REHEARSAL LOG, NOT RESULTS (invented numbers; line formats copied from acquire_v0_45.py)",
    "prereg guard passed: v0.45-prereg-r1 -> f827d9d7eff6f756c3a10bfae886d9d624d2f958; no other paid collection running",
    "collection window: no new request after 2026-12-06T06:05:00+00:00",
    f"876 specs, 0 already done; budget {summ(2.5, None, None, False)}",
    f"block 7 ('B', 'S1', 3): 90 calls to send; {summ(70.0, None, None, False)}",
    f"HALT (pause) in block 7: {summ(80.11, 'pause', 'spend $80.11 >= $80', False)}",
    f"result: pause {summ(80.11, 'pause', 'spend $80.11 >= $80', False)}",
    "prereg guard passed: v0.45-prereg-r1 -> f827d9d7eff6f756c3a10bfae886d9d624d2f958; no other paid collection running",
    f"876 specs, 850 already done; budget {summ(80.11, None, None, True)}",
]
(data / "collect_v0_45.log").write_text("\n".join(log) + "\n", encoding="utf-8")   # no final result line yet
(data / "t5_budget_state.json").write_text(json.dumps({"approvals": {"past_80": {
    "note": "SYNTHETIC REHEARSAL approval", "utc": "2026-12-03T12:00:00+00:00", "spent_at_approval_usd": 80.11}}}, indent=2))
(data / "t5_availability_v0_45.json").write_text(json.dumps({"read_by": "SYNTHETIC REHEARSAL", "models": {
    m: {"available": True, "page": "SYNTHETIC", "read_utc": "2026-12-02T12:00:00Z", "status_quoted": "SYNTHETIC"}
    for m in ("claude-fable-5-2", "gpt-6-astra", "gemini-4-argon")}}, indent=1))
FINAL = f"result: done {summ(81.0, None, None, True)}"
(work.parent / "final_result_line.txt").write_text(FINAL + "\n")
print(f"synthetic t5: {len(raw)} raw lines, {len(ok)} ok; {len(ids)} batch ids; fixture {fixture} (3 rows)")
