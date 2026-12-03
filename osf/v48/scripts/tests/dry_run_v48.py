#!/usr/bin/env python3
"""
dry_run_v48.py - the pre-lock dry run of the L5 kit (study v0.48), STUBBED RESPONSES ONLY.

Runs run_acquisition_v48.py --substrate all (M2 filter on, guard on, hash gate on,
one-collection check on) through harness_v48.py, whose fakes answer every call
locally; nothing is sent. Writes a summary of what the real run would send to
osf/v48/prereg/dry_run_v48.json (counts, call parameters, guard, MC_Served on the
stub ids, hash gate, network attempts). Stub answers and stub token counts are not data.

Usage (worktree root): ~/aias/.venv-v41/bin/python osf/v48/scripts/tests/dry_run_v48.py
"""
import collections
import csv
import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

WT = Path(__file__).resolve().parents[4]
S48 = WT / "osf/v48/scripts"
sys.path.insert(0, str(S48))
import mc_served_v48 as MC   # noqa: E402

tmp = Path(tempfile.mkdtemp(prefix="v48dry_"))
log = tmp / "calls.jsonl"
env = dict(os.environ, AIAS_ROOT=str(WT))
t0 = datetime.now(timezone.utc).isoformat(timespec="seconds")
p = subprocess.run([sys.executable, str(S48 / "tests/harness_v48.py"), str(log), str(S48 / "run_acquisition_v48.py"),
                    "--substrate", "all", "--data-dir", str(tmp / "data")],
                   env=env, capture_output=True, text=True, timeout=600)
calls = [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []
rows = list(csv.DictReader(open(tmp / "data/v48_provenance.csv", encoding="utf-8"))) if (tmp / "data/v48_provenance.csv").exists() else []
params = collections.Counter(f"{c['substrate']}|{c['phase']}|{c['sdk']}|max={c['max_tokens']}|temp={c['temperature']}" for c in calls)
out = {
    "what": "dry run, stubbed responses only; no request left the machine",
    "utc_start": t0, "exit_code": p.returncode,
    "network_connect_attempts": json.loads((tmp / "calls.jsonl.net").read_text())["socket_connect_attempts"],
    "calls_sent_to_stubs": len(calls),
    "calls_per_model": dict(collections.Counter(c["model"] for c in calls)),
    "calls_per_substrate_phase": dict(collections.Counter(f"{c['substrate']}|{c['phase']}" for c in calls)),
    "call_parameters": dict(sorted(params.items())),
    "sidecar_rows": len(rows),
    "run_summary": json.loads((tmp / "data/run_summary_v48.json").read_text()),
    "probe_hash_check": json.loads((tmp / "data/probe_hash_check_v48.json").read_text()),
    "mc_served_on_stub_ids": MC.check(rows),
    "one_collection_check": "on (no --skip-overlap-check); the run started, so no other paid collection was seen",
}
dest = WT / "osf/v48/prereg/dry_run_v48.json"
dest.write_text(json.dumps(out, indent=1))
print(json.dumps({k: out[k] for k in ("exit_code", "network_connect_attempts", "calls_sent_to_stubs",
                                      "calls_per_model", "sidecar_rows")}, indent=1))
print(out["run_summary"])
if p.returncode:
    print(p.stdout[-2000:], p.stderr[-2000:])
