#!/usr/bin/env python3
"""dryrun_aias_4_0_calibration.py

Dry run on synthetic worlds, one per outcome of section 4.1 plus the refusals. Each world's expected result is written
here, in EXPECTED, before the run; the run compares and records. No model call, no spend, no network call.

    python3 dryrun_aias_4_0_calibration.py [--write]     (--write stores prereg/dry_run/dryrun_aias_4_0_calibration.json)
"""
import argparse
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score_aias_4_0_calibration as S  # noqa: E402
import world_aias_4_0_calibration as W  # noqa: E402
import config_aias_4_0_calibration as CFG  # noqa: E402

# expected row (or REFUSED), release flag and the files written, fixed before the run
CORE = ["aias_4_0_calibration_checks.json", "aias_4_0_calibration_inputs.json", "aias_4_0_calibration_row.json",
        "aias_4_0_release_record.json"]
EXPECTED = {
    "pass": {"row": "PASS", "released": True,
             "files": sorted(CORE + ["aias_4_0_calibration_pcc.json", "aias_4_0_calibration_profile.csv",
                                     "aias_4_0_calibration_table.json"])},
    "pass_pcc_falsified": {"row": "PASS_PCC_FALSIFIED", "released": False,
                           "files": sorted(CORE + ["aias_4_0_calibration_pcc.json"])},
    "marginal": {"row": "MARGINAL", "released": False, "files": sorted(CORE)},
    "fail": {"row": "FAIL", "released": False, "files": sorted(CORE)},
    "undetermined": {"row": "UNDETERMINED", "released": False, "files": sorted(CORE)},
    "stage1_missing": {"row": "REFUSED", "released": False, "files": []},
    "units_sha_missing": {"row": "REFUSED", "released": False, "files": []},
    "units_sha_differs": {"row": "REFUSED", "released": False, "files": []},
    "unreadable_stage1": {"row": "REFUSED", "released": False, "files": []},
    "not_run_file": {"row": "NOT_RUN", "released": False, "files": sorted(CORE)},
    "one_provider_pass": {"row": "REFUSED", "released": False, "files": []},
    "parity_fail": {"row": "REFUSED", "released": False,
                    "files": ["aias_4_0_calibration_checks.json", "aias_4_0_calibration_inputs.json"]},
}


def run_world(root, name):
    d = Path(tempfile.mkdtemp(prefix=f"dry_{name}_"))
    s1, units = W.build(root, name, d / "world")
    out = d / "out"
    try:
        res = S.run(root, s1, units, out)
        got = {"row": res["row"]["row"], "released": res["row"]["released"]}
    except S.Refused as e:
        got = {"row": "REFUSED", "released": False, "reason": str(e)}
    got["files"] = sorted(p.name for p in out.glob("*")) if out.exists() else []
    return got


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(S.DEFAULT_ROOT))
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    results, ok = {}, True
    for name in W.WORLDS:
        got = run_world(a.root, name)
        exp = EXPECTED[name]
        match = got["row"] == exp["row"] and got["released"] == exp["released"] and got["files"] == exp["files"]
        ok = ok and match
        results[name] = {"expected": exp, "observed": got, "match": match}
        print(f"{name:20s} expected {exp['row']:20s} observed {got['row']:20s} {'OK' if match else 'MISMATCH'}")
    record = {"label": "dry run on synthetic worlds; no model call, no spend", "all_match": ok, "worlds": results}
    if a.write:
        p = Path(a.root) / CFG.DRYRUN_DIR / "dryrun_aias_4_0_calibration.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(record, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
