#!/usr/bin/env python3
"""v1.22 rehearsal: does AIAS 4.0's release scorer (branch aias-4.0-scorer, read-only) accept what v1.22's Stage 1
writes? Runs 4.0's OWN read_gate and mq_gate, and reads the HB2 G*_t5 file through the same reader interface
(exists / json / rows) as 4.0's read_t5, on a rehearsal output folder. Nothing in the 4.0 worktree is changed.

Usage: python3 check_aias4_interface_v1_22.py --out-dir out/PASS [--expect PASS|REFUSED]
"""
import argparse
import csv
import importlib.util
import json
import sys
from pathlib import Path

AI_PATH = Path.home() / "aias/_worktrees/aias-4.0-scorer/osf/aias_4_0/scripts/score_aias_4_0.py"
REL = "osf/methodology/v1_22/outputs/"


class LocalRd:
    """4.0's reader interface over a rehearsal folder: REL/<x> -> out_dir/<x> whatever the ref."""

    def __init__(self, out_dir):
        self.out_dir = Path(out_dir)
        self.calls = []

    def _p(self, ref, path):
        self.calls.append((ref, path))
        if not path.startswith(REL):
            raise FileNotFoundError(path)
        return self.out_dir / path[len(REL):]

    def exists(self, ref, path):
        return self._p(ref, path).exists()

    def json(self, ref, path):
        return json.loads(self._p(ref, path).read_text(encoding="utf-8"))

    def rows(self, ref, path):
        with open(self._p(ref, path), newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))


def load_ai():
    spec = importlib.util.spec_from_file_location("score_aias_4_0_readonly", AI_PATH)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(AI_PATH.parent))
    spec.loader.exec_module(mod)
    return mod


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--expect", choices=("PASS", "REFUSED"))
    a = ap.parse_args(argv)
    AI = load_ai()
    cfg = AI.CONFIG
    rd = LocalRd(a.out_dir)
    res = {"aias4_scorer": str(AI_PATH), "config_v1_22": cfg["v1.22"]}
    doc, gb = AI.read_gate(rd, cfg)
    res["read_gate_GB"] = gb
    try:
        res["mq_gate"] = AI.mq_gate(doc, gb, cfg)
        res["outcome"] = "PASS"
    except AI.Halt as e:
        res["mq_gate"] = f"{type(e).__name__}: {e}"
        res["outcome"] = "REFUSED"
    rows = rd.rows(cfg["v1.22"]["ref"], cfg["v1.22"]["g_star_t5"])
    res["g_star_t5"] = {"rows": len(rows), "columns": list(rows[0].keys()) if rows else None,
                        "values_parsed": sum(1 for r in rows if AI._num(r.get("value")) is not None),
                        "substrates": sorted({r["substrate"] for r in rows})}
    res["missing_for_4_0"] = {k: "not written by v1.22 Stage 1 (4.0 config None)" for k in ("g_stats_t5", "g_star_pool")
                              if cfg["v1.22"].get(k) is None}
    res["reader_calls"] = rd.calls
    res["matches_expectation"] = (a.expect is None) or (a.expect == res["outcome"])
    print(json.dumps(res, indent=1, default=str))
    Path(a.out_dir, "aias4_interface_check.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    return 0 if res["matches_expectation"] else 1


if __name__ == "__main__":
    sys.exit(main())
