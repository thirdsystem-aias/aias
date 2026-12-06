#!/usr/bin/env python3
"""score_v1_28_entry2.py -- the second scoring run's entry point (postlock/DEVIATIONS_continued_v1_28.md, Entry 2).

Runs the locked scorer score_v1_28.py UNCHANGED (its SHA-256 is asserted before anything is patched) and changes only
what gate_p3 receives: v0.44's unit table (osf/v44/v44_unit_table.csv) names the category column "industry", the
locked gate_p3 reads r["substrate"]. Rows that lack a non-empty "substrate" get substrate = industry; rows that have
one are passed through as they are. Nothing else is touched: il_exact, the tolerance, the 159-unit count and every other
gate, loader and statistic are the locked scorer's. The environment record written to SCORED_ONCE gains the key
"deviation_entry2" naming this file and its SHA-256.

Use: python3 scripts/score_v1_28_entry2.py --run --stage <folder staged by prereg/b1_stage_v1_28.sh>
"""
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))

LOCKED_SCORER_SHA256 = "582e8f5e594ea367939736518ad66a6fa5a74d45317b53d8bec0fd4b04885a41"
_got = hashlib.sha256((HERE / "score_v1_28.py").read_bytes()).hexdigest()
if _got != LOCKED_SCORER_SHA256:
    raise SystemExit("REFUSED: scripts/score_v1_28.py is not the locked file (SHA-256 mismatch)")

import score_v1_28 as S   # noqa: E402  the locked scorer, imported unchanged

_orig = S.gate_p3
_orig_env_record = S.env_record


def gate_p3(il_full, unit_rows, tol=S.G_P2_TOL):
    """The locked gate_p3 on rows whose category column is read from industry where substrate is absent."""
    rows = [dict(r, substrate=r["industry"]) if not r.get("substrate") else r for r in unit_rows]
    return _orig(il_full, rows, tol)


def env_record():
    rec = _orig_env_record()
    rec["deviation_entry2"] = {
        "wrapper": "scripts/score_v1_28_entry2.py",
        "wrapper_sha256": hashlib.sha256(Path(__file__).resolve().read_bytes()).hexdigest(),
        "entry": "postlock/DEVIATIONS_continued_v1_28.md Entry 2",
        "note": "second scoring run; unit-table column industry read where substrate is absent"}
    return rec


S.gate_p3 = gate_p3          # run() looks gate_p3 and env_record up as module globals of score_v1_28
S.env_record = env_record

if __name__ == "__main__":
    S.main()
