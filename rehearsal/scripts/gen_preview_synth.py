#!/usr/bin/env python3
"""SYNTHETIC AIAS 6.0 Preview results (rehearsal of the AIAS 3.0 data lock; lane C, Sun 2026-11-29).

Uses the LOCKED Preview scorer (598990b, copied read-only into pv/) and its own synthetic() world and structure()
function, so the file has the real results schema for every field AIAS 3.0 reads (doc.K, doc.structure.status.Cov,
structure.S_tests[*Cov*], structure.I_tests.Cov, structure.H_PC_N3, S_tests.PxC.rho). NOT program data.

Scenarios: searches overlap weights of Cov on P until Cov's status is the wanted one.
  python3 gen_preview_synth.py OUTDIR
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "pv" / "osf" / "aias_6_0_preview" / "scripts"))
import score_aias_6_0_preview as PV  # noqa: E402

WANT = {"DISTINCT": "A_distinct", "PARTLY DISTINCT": "B_partly", "NOT DISTINCT": "C_not_distinct"}
STATES = {"R": PV.PASS_RETEST, "S": PV.PASS_AI, "Cov": PV.PASS, "G": PV.PASS}


def make(seed, w, n_perm):
    ov = {"Cov": ("P", w)} if w else None
    scores, mentions = PV.synthetic(seed, overlap=ov)
    res = PV.structure(scores, STATES, mentions=mentions, n_perm=n_perm, boot=False)
    return res


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    found = {}
    for w in (0.0, 0.3, 0.45, 0.6, 0.75, 0.9, 0.97):
        for seed in (600999, 601001, 601003):
            res = make(seed, w, 500)
            st = res["status"].get("Cov")
            if st in WANT and st not in found:
                found[st] = (seed, w, res)
                print(f"seed {seed} w {w}: Cov {st}; I-test {res['I_tests'].get('Cov', {}).get('verdict')}")
        if len(found) == len(WANT):
            break
    for st, (seed, w, res) in found.items():
        res["DRY_RUN"] = f"SYNTHETIC rehearsal (seed {seed}, Cov overlap on P w={w}); not program data"
        doc = {"SYNTHETIC": True, "phase": res.get("phase"), "prereg_tag": res.get("prereg_tag"),
               "note": "SYNTHETIC rehearsal file in the results schema of score_aias_6_0_preview.py (598990b); "
                       "built from its synthetic() world; NOT the Preview's results",
               "K": res["K"], "structure": res}
        p = out / f"results_aias_6_0_preview_SYNTHETIC_{WANT[st]}.json"
        p.write_text(json.dumps(PV._jsonable(doc) if hasattr(PV, "_jsonable") else doc, indent=1, default=str))
        print("wrote", p)
    missing = set(WANT) - set(found)
    if missing:
        print("not reached:", missing)


if __name__ == "__main__":
    main()
