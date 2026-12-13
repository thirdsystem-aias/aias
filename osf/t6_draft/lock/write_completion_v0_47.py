#!/usr/bin/env python3
"""Write the completion record of the t6 collection (osf/v47/prereg/LOCK_STEPS.md step 13b), right after the tag
`v0.47-acquisition-locked` is pushed. No model call; one read-only `git ls-remote` and one `git rev-parse`.

The record states what the raw file and the ledger hold at that moment, so the collection facts do not depend on memory:
the tag and its commit, the SHA-256 and line count of `t6_raw.jsonl`, the first call and the last call end (UTC), the
spend (recorded calls, and with the judge reserve), the approvals given, the answered calls per model against the 966 expected, and the models whose guard trigger
file exists or whose answered share is below 90% of the calls expected for them. For each model stopped by a guard it
lists the trigger file's reason, call ID and time and the IDs of the calls the model did not answer (cleared triggers are
listed with their note). It cites the start-of-collection check of study v1.34's tag (`t6_v1_34_start_check_v0_47.json`,
its SHA-256 and the first check). The tag's local commit must equal origin's peeled commit, or it refuses. It writes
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


def origin_commit(tag, root=ROOT):
    """The commit that `tag` peels to on origin (the peeled line of an annotated tag, else the tag's own object)."""
    r = subprocess.run(["git", "-C", str(root), "ls-remote", "--tags", "origin", f"refs/tags/{tag}", f"refs/tags/{tag}^{{}}"],
                       capture_output=True, text=True, timeout=60)
    if r.returncode:
        raise SystemExit(f"REFUSED: git ls-remote failed ({r.stderr[:120]})")
    obj = peeled = None
    for line in r.stdout.splitlines():
        h, _, ref = line.partition("\t")
        if ref == f"refs/tags/{tag}":
            obj = h
        elif ref == f"refs/tags/{tag}^{{}}":
            peeled = h
    if not obj:
        raise SystemExit(f"REFUSED: {tag} is not on origin (push the tag first)")
    return peeled or obj


def tag_facts(tag=ACQ_TAG, root=ROOT):
    remote = origin_commit(tag, root)
    c = subprocess.run(["git", "-C", str(root), "rev-parse", tag + "^{commit}"], capture_output=True, text=True, timeout=60)
    if c.returncode:
        raise SystemExit(f"REFUSED: cannot resolve {tag} locally")
    local = c.stdout.strip()
    if local != remote:
        raise SystemExit(f"REFUSED: {tag} is {local[:8]} locally but {remote[:8]} on origin; the tag was moved after the push")
    return {"tag": tag, "commit": local, "on_origin": True, "origin_commit": remote}


def guard_stops(gdir, expected_ids_by_model, answered_ids):
    """Per model with an uncleared trigger file: the trigger's reason, call ID and time, and the IDs of the calls it did
    not answer. Cleared triggers are listed apart, with the clearing note."""
    stops, cleared = {}, []
    for p in sorted(Path(gdir).glob("t6_guard_*.json")):
        try:
            t = json.loads(p.read_text(encoding="utf-8"))
        except ValueError:
            t = {}
        if "cleared" in p.name:
            cleared.append({"model": t.get("model"), "reason": t.get("reason"), "call_id": t.get("call_id"), "utc": t.get("utc"),
                            "cleared_utc": t.get("cleared_utc"), "note": t.get("note")})
            continue
        m = t.get("model") or p.name[len("t6_guard_"):-len(".json")]
        left = sorted(c for c in (expected_ids_by_model or {}).get(m, []) if c not in answered_ids)
        stops[m] = {"reason": t.get("reason"), "call_id": t.get("call_id"), "utc": t.get("utc"),
                    "unanswered_calls": len(left), "unanswered_call_ids": left}
    return stops, cleared


def start_check_citation(gdir):
    """Cites the start-of-collection origin check of study v1.34's tag, if the record exists."""
    p = Path(gdir) / "t6_v1_34_start_check_v0_47.json"
    if not p.exists():
        return None
    data = p.read_bytes()
    checks = json.loads(data.decode("utf-8")).get("checks") or []
    return {"file": p.name, "sha256": hashlib.sha256(data).hexdigest(), "checks": len(checks),
            "first_check": checks[0] if checks else None}


def build_record(raw_path, state_path, tag, expected_by_model, expected_total, guard_dir=None, now=None, expected_ids_by_model=None):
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
    stops, cleared = guard_stops(gdir, expected_ids_by_model, set(done))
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
        "guard_stops": stops,
        "guard_triggers_cleared": cleared,
        "v1_34_start_check": start_check_citation(gdir),
        "models_below_90_percent_answered": short,
        "recorded_utc": now,
    }


def expected_ids_by_model():
    out = {}
    for s in AQ.build_specs(AQ.load_probes()):
        out.setdefault(s["model"]["model_id"], []).append(s["call_id"])
    return out


def expected_by_model():
    return {m: len(v) for m, v in expected_ids_by_model().items()}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    import datetime
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    ids = expected_ids_by_model()
    rec = build_record(AQ.RAW_PATH, AQ.STATE_PATH, tag_facts(), {m: len(v) for m, v in ids.items()}, AQ.EXPECTED_TOTAL, now=now,
                       expected_ids_by_model=ids)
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
