"""AIAS v1.32 (proposed) scorer, DRAFT r0 STUB: stability of co-mention tone across model versions.

What this stub holds (pre-registration sections 2, 3.1, 4.1 to 4.3): the 9-decimal tie step in
front of v1.10's pooled within-category rho, the floors, the retest benchmark, every verdict rule
(H20_Gen, the stability rows, the separability row, the noise guard) and the study-level matrix
(NOT RUN, VOID, the primary's word, the exploratory label). Tests: tests/test_v1_32.py, synthetic
numbers only.

What it does not hold yet (section 14.1, item 3): TONE per wave through v1.21's own functions,
the permutation and within-answer shuffle nulls, the re-coding, the added windows, the judge batch,
sensitivities, descriptives, PG1 to PG5 and the exactly-once guard. `--run` refuses.

No model call, no network, no data read.
"""
from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path
from typing import Dict, Iterable, Optional, Sequence

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]                     # osf/methodology/v1_32/scripts -> repository root
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))
import score_v1_10 as V  # noqa: E402  v1.10's locked correlation machinery (tag v1.10-prereg-r2)

PHASE_ID = "v1.32"
PREREG_TAG = "v1.32-prereg-r1"
STATUS = "DRAFT r0 stub, not locked"
V110_SHA256 = "651cb8c240e914e2a82f9b31aa5e46eb5d9d61dbb7a8b4d7072b91d2997975a5"

ROUND_DECIMALS = 9                 # section 2, tie rule (AIAS 2.0 erratum of Nov 30)
CAT_MIN_UNITS, POOLED_MIN, MIN_CATS = 4, 20, 3   # v1.11 section 5 floors, as v1.21 section 6
ALPHA = 0.05
DELTA_CONF, DELTA_FALS, BENCH_FLOOR = 0.10, 0.25, 0.30   # v1.26's bands (section 4.2)
STAB_CONF, STAB_FALS = 0.50, 0.30                        # v1.21 H4's rule
SEP_CONF, SEP_FALS = 0.30, 0.50                          # v1.21 H6's bands
SEEDS = {"perm_G": 132001, "perm_L": 132002, "perm_N": 132003,
         "shuffle_G": 132011, "shuffle_L": 132012, "shuffle_N": 132013,
         "boot": 132020, "boot_delta": 132021, "judge_order": 132030, "selfcon": 132031,
         "precision_sim": 132300}
WORDS = ("CONFIRMED", "MARGINAL", "FALSIFIED", "UNDETERMINED")


def _finite(*xs) -> bool:
    return all(x is not None and isinstance(x, (int, float)) and math.isfinite(x) for x in xs)


def round9(values: Iterable[float]) -> np.ndarray:
    """Every score is rounded to 9 decimals before any ranking step (section 2)."""
    return np.round(np.asarray(list(values), dtype=float), ROUND_DECIMALS)


def floors(groups: Sequence[str]) -> dict:
    """Floors for one comparison: a category enters with >= 4 units rated at both waves; the
    statistic is determinable with >= 20 pooled units in >= 3 entering categories."""
    g = np.asarray(list(groups))
    counts = {c: int((g == c).sum()) for c in dict.fromkeys(g.tolist())}
    entering = {c: n for c, n in counts.items() if n >= CAT_MIN_UNITS}
    n_pooled = sum(entering.values())
    return {"entering": sorted(entering), "n_pooled": n_pooled,
            "determinable": n_pooled >= POOLED_MIN and len(entering) >= MIN_CATS}


def pooled_rho9(x: Sequence[float], y: Sequence[float], groups: Sequence[str]) -> dict:
    """rho_w on the units of the categories that enter, after the 9-decimal step (v1.10's
    pooled_within_rho, imported unchanged)."""
    fl = floors(groups)
    g = np.asarray(list(groups))
    keep = np.isin(g, fl["entering"])
    xs, ys = round9(np.asarray(x, float)[keep]), round9(np.asarray(y, float)[keep])
    rho = float(V.pooled_within_rho(xs, ys, g[keep])) if keep.sum() >= 3 else float("nan")
    return {"rho": rho, **fl}


def benchmark(rho_l: Optional[float], rho_n: Optional[float]) -> Optional[float]:
    """rho_B = sqrt(rho_L * rho_N) when both are positive; otherwise undefined (None)."""
    if not _finite(rho_l, rho_n) or rho_l <= 0 or rho_n <= 0:
        return None
    return math.sqrt(rho_l * rho_n)


def stability_verdict(rho, p_perm, p_shuffle, determinable: bool) -> str:
    """v1.21 H4's rule (H20_Retest_Legacy, H20_Retest_N3, H20_Gen_Abs)."""
    if not determinable or not _finite(rho, p_perm, p_shuffle):
        return "UNDETERMINED"
    if rho >= STAB_CONF and p_perm < ALPHA and p_shuffle < ALPHA:
        return "CONFIRMED"
    if rho < STAB_FALS or p_perm >= ALPHA or p_shuffle >= ALPHA:
        return "FALSIFIED"
    return "MARGINAL"


def separability_verdict(abs_rho, determinable: bool) -> str:
    """v1.21 H6's bands (H20_Change_Naming)."""
    if not determinable or not _finite(abs_rho):
        return "UNDETERMINED"
    if abs_rho <= SEP_CONF:
        return "CONFIRMED"
    if abs_rho >= SEP_FALS:
        return "FALSIFIED"
    return "MARGINAL"


def noise_guard(retest_l: dict, retest_n: dict) -> bool:
    """True when a benchmark leg is FALSIFIED by its shuffle p (section 4.2): the primary and its
    J2 version are then UNDETERMINED. Each dict: {'verdict': word, 'p_shuffle': float}."""
    for r in (retest_l, retest_n):
        if r.get("verdict") == "FALSIFIED" and _finite(r.get("p_shuffle")) and r["p_shuffle"] >= ALPHA:
            return True
    return False


def h20_gen_verdict(rho_g, rho_l, rho_n, p_perm_g, p_shuffle_g,
                    det_g: bool, det_l: bool, det_n: bool, guard: bool = False) -> dict:
    """H20_Gen (and H20_Gen_J2 on TONE_J2), section 4.2, applied in the order written."""
    rho_b = benchmark(rho_l, rho_n)
    out = {"rho_G": rho_g, "rho_L": rho_l, "rho_N": rho_n, "rho_B": rho_b, "delta_G": None}
    if not (det_g and det_l and det_n):
        return {**out, "verdict": "UNDETERMINED", "reason": "floors"}
    if rho_b is None:
        return {**out, "verdict": "UNDETERMINED", "reason": "benchmark undefined"}
    if rho_b < BENCH_FLOOR:
        return {**out, "verdict": "UNDETERMINED", "reason": "benchmark below 0.30"}
    if guard:
        return {**out, "verdict": "UNDETERMINED", "reason": "noise guard"}
    if not _finite(rho_g, p_perm_g, p_shuffle_g):
        return {**out, "verdict": "UNDETERMINED", "reason": "statistic not finite"}
    delta = rho_b - rho_g
    out["delta_G"] = delta
    if delta <= DELTA_CONF and p_perm_g < ALPHA and p_shuffle_g < ALPHA:
        word = "CONFIRMED"
    elif delta >= DELTA_FALS or p_perm_g >= ALPHA:
        word = "FALSIFIED"
    else:
        word = "MARGINAL"
    return {**out, "verdict": word, "reason": None}


def study_verdict(gate: Optional[str], pablo_decision_to_run: bool, void_reasons: Sequence[str],
                  parity_failures: Sequence[str], h20_gen: Optional[str], exploratory: bool = False) -> dict:
    """Section 4.3, cases 1 to 4 in order; the exploratory label of section 3.4's fallback."""
    if gate != "PASS" and not pablo_decision_to_run:
        return {"verdict": "NOT RUN", "case": 1, "label": None}
    if void_reasons:
        return {"verdict": "VOID", "case": 2, "reasons": list(void_reasons), "label": None}
    if parity_failures:
        return {"verdict": "VOID", "case": 3, "reasons": list(parity_failures), "label": None}
    if h20_gen not in WORDS:
        raise ValueError(f"H20_Gen word not defined: {h20_gen!r}")
    return {"verdict": h20_gen, "case": 4, "label": "exploratory" if exploratory else None}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=f"AIAS {PHASE_ID} scorer ({STATUS})")
    ap.add_argument("--run", action="store_true", help="score the study (refuses in the r0 stub)")
    a = ap.parse_args(argv)
    if a.run:
        print(f"REFUSED: {STATUS}; the lock ({PREREG_TAG}) and the full kit (section 14.1) come first")
        return 2
    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
