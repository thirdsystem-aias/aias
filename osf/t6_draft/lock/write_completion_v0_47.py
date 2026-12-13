#!/usr/bin/env python3
"""Write the completion record of the t6 collection (osf/v47/prereg/LOCK_STEPS.md step 13b), right after the tag
`v0.47-acquisition-locked` is pushed. No model call; one read-only `git ls-remote` and one `git rev-parse`.

The record states what the raw file and the ledger hold at that moment, so the collection facts do not depend on memory:
the tag and its commit, the SHA-256 and line count of `t6_raw.jsonl`, the first call and the last call end (UTC), the
spend (recorded calls, and with the judge reserve), the approvals given, the answered calls per model against the 966 expected, and the models whose guard trigger
file exists or whose answered share is below 90% of the calls expected for them. It writes
osf/v47/data/t6_completion_v0_47.json once and refuses to overwrite it (study v0.49's `--t6-record` reads it).
Usage: python3 osf/v47/lock/write_completion_v0_47.py [--dry-run]
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
sys.path.insert(0, str(ROOT / "osf/v47/scripts"))
import acquire_v0_47 as AQ  # noqa: E402
import budget_v0_47 as BG  # noqa: E402

ACQ_TAG = "v0.47-acquisition-locked"
OUT = ROOT / "osf/v47/data/t6_completion_v0_47.json"
SHORT_SHARE = 0.90


def tag_facts(tag=ACQ_TAG, root=ROOT):
    r = subprocess.run(["git", "-C", str(root), "ls-remote", "--tags", "origin", tag + "*"], capture_output=True, text=True,
                       timeout=60)
    if r.returncode or f"refs/tags/{tag}" not in r.stdout:
        raise SystemExit(f"REFUSED: {tag} is not on origin (push the tag first)")
    c = subprocess.run(["git", "-C", str(root), "rev-parse", tag + "^{commit}"], capture_output=True, text=True, timeout=60)
    if c.returncode:
        raise SystemExit(f"REFUSED: cannot resolve {tag} locally")
    return {"tag": tag, "commit": c.stdout.strip(), "on_origin": True}


def build_record(raw_path, state_path, tag, expected_by_model, expected_total, guard_dir=None, now=None):
    raw_path = Path(raw_path)
    if not raw_path.exists():
        raise SystemExit(f"REFUSED: {raw_path} does not exist")
    data = raw_path.read_bytes()
    rows = [json.loads(l) for l in data.decode("utf-8").splitlines() if l.strip()]
    done = AQ.done_ids(raw_path)
    answered = Counter()
    for cid in done:
        m = next((r["model_requested"] for r in rows if r["call_id"] == cid), None)
        if m:
            answered[m] += 1
    starts = [r["started_utc"] for r in rows if r.get("started_utc")]
    ends = [r["finished_utc"] for r in rows if r.get("finished_utc")]
    ledger = BG.Ledger(raw_path, state_path)
    gdir = Path(guard_dir) if guard_dir else raw_path.parent
    tripped = sorted(p.name[len("t6_guard_"):-len(".json")] for p in gdir.glob("t6_guard_*.json") if "cleared" not in p.name)
    short = sorted(m for m, n in expected_by_model.items() if n and answered.get(m, 0) < SHORT_SHARE * n)
    return {
        "acquisition_tag": tag,
        "raw": {"file": raw_path.name, "sha256": hashlib.sha256(data).hexdigest(), "lines": len(rows)},
        "first_call_started_utc": min(starts) if starts else None,
        "last_call_finished_utc": max(ends) if ends else None,
        "calls_answered": sum(answered.values()), "calls_expected": expected_total,
        "answered_by_model": dict(sorted(answered.items())),
        "expected_by_model": dict(sorted(expected_by_model.items())),
        "spend_usd": round(ledger.actual, 6),
        "spend_with_judge_reserve_usd": round(ledger.spent(), 6),
        "approvals": ledger.state().get("approvals") or {},
        "models_with_guard_trigger": tripped,
        "models_below_90_percent_answered": short,
        "recorded_utc": now,
    }


def expected_by_model():
    return dict(Counter(s["model"]["model_id"] for s in AQ.build_specs(AQ.load_probes())))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    import datetime
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    rec = build_record(AQ.RAW_PATH, AQ.STATE_PATH, tag_facts(), expected_by_model(), AQ.EXPECTED_TOTAL, now=now)
    text = json.dumps(rec, indent=2) + "\n"
    if a.dry_run:
        print(text)
        return 0
    if OUT.exists():
        raise SystemExit(f"REFUSED: {OUT} exists; the record is written once")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT}: {rec['calls_answered']} of {rec['calls_expected']} answered; spend ${rec['spend_usd']:.4f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
