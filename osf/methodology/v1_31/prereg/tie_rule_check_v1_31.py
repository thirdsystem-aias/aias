#!/usr/bin/env python3
"""v1.31 (proposed) draft r0: synthetic check of the tie rule of section 2 (scores rounded to 9 decimals
before any ranking step, as the AIAS 2.0 erratum of 30 November 2026, item 2). Synthetic numbers only;
no answer, judgement or score of any wave is read. Run from the repository root.

It imports v1.10's within_ranks unchanged (scripts/score_v1_10.py, the blob at tag v1.10-prereg-r2), whose
_rank_avg already rounds to 12 decimals before average ranking, and checks two cases on one category:
  A. 0.1 + 0.2 against 0.3 (equal in exact arithmetic, apart in the last binary digit): a plain average
     rank splits them (the fault the Nov 30 errata corrected in the v0.37, v0.41, v1.9 and AIAS 2.0
     scorers); v1.10's ranking already ties them.
  B. 0.3 against 0.3 + 3e-11 (a difference below fit_bt's convergence tolerance of 1e-10, the size by
     which two Bradley-Terry strengths that are equal in exact arithmetic can differ after fitting):
     v1.10's 12-decimal ranking splits them; the 9-decimal step of section 2 ties them.
Writes tie_rule_check_v1_31.json beside this file.
"""
import json, os, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True).stdout.strip()
BLOB = "0f8b981b2895a325b50629c85f8e0e6ce8e876f5"  # scripts/score_v1_10.py at tag v1.10-prereg-r2
got = subprocess.run(["git", "hash-object", os.path.join(ROOT, "scripts/score_v1_10.py")],
                     capture_output=True, text=True, check=True).stdout.strip()
if got != BLOB:
    sys.exit(f"REFUSED: scripts/score_v1_10.py is blob {got}, expected {BLOB}")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import score_v1_10 as R  # noqa: E402

DECIMALS = 9


def plain_avg_rank(a):
    """Average ranks with no rounding (what a scorer without a rounding step does)."""
    a = np.asarray(a, float)
    order = np.argsort(a, kind="mergesort")
    ranks = np.empty(len(a))
    i = 0
    while i < len(a):
        j = i
        while j + 1 < len(a) and a[order[j + 1]] == a[order[i]]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2.0 + 1.0
        i = j + 1
    return ranks


g = np.array(["c1"] * 4)
xa = np.array([0.1 + 0.2, 0.3, 0.5, 0.7])
xb = np.array([0.3, 0.3 + 3e-11, 0.5, 0.7])
out = {"decimals": DECIMALS,
       "A": {"x_repr": [repr(float(v)) for v in xa],
             "plain_ranks": plain_avg_rank(xa).tolist(),
             "v110_ranks": R.within_ranks(xa, g).tolist(),
             "v110_ranks_after_9dec": R.within_ranks(np.round(xa, DECIMALS), g).tolist()},
       "B": {"x_repr": [repr(float(v)) for v in xb],
             "plain_ranks": plain_avg_rank(xb).tolist(),
             "v110_ranks": R.within_ranks(xb, g).tolist(),
             "v110_ranks_after_9dec": R.within_ranks(np.round(xb, DECIMALS), g).tolist()}}
A, B = out["A"], out["B"]
out["checks"] = {"A_plain_splits": A["plain_ranks"][0] != A["plain_ranks"][1],
                 "A_v110_ties": A["v110_ranks"][0] == A["v110_ranks"][1],
                 "B_v110_splits": B["v110_ranks"][0] != B["v110_ranks"][1],
                 "B_9dec_ties": B["v110_ranks_after_9dec"][0] == B["v110_ranks_after_9dec"][1]}
out["passed"] = all(out["checks"].values())
with open(os.path.join(HERE, "tie_rule_check_v1_31.json"), "w") as f:
    json.dump(out, f, indent=1, sort_keys=True)
    f.write("\n")
print(json.dumps(out["checks"], sort_keys=True), "passed", out["passed"])
