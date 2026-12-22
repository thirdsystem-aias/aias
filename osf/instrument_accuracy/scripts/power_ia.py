#!/usr/bin/env python3
"""power_ia.py -- operating characteristics of the registered rules, by calculation (Part A) and simulation (Part B).
No study data: the mean number of registry brands named per answer (about 5.6) is the fifth wave's coded count."""
import numpy as np
from scipy.stats import binom

import config_ia as K
from stats_ia import cp, label_high, label_low, ratio_with_design

L = []


def part_a():
    ny = sum(K.N_INVENTED[s] for s in K.YN_SUBS)
    for name, n in (("closed question", ny), ("open question", K.N_INVENTED["v23"]), ("one closed category (descriptive)", 30)):
        lab = {x: label_low(*cp(x, n), K.FA_BAR) for x in range(n + 1)}
        ok, bad = [x for x in lab if lab[x] == "CONFIRMED"], [x for x in lab if lab[x] == "FALSIFIED"]
        L.append(f"{name}: n={n}; CONFIRMED at {f'0 to {max(ok)}' if ok else 'no count'}; FALSIFIED at {min(bad)} or more; "
                 f"interval at 0 false alarms: 0 to {cp(0, n)[1]:.4f}")
        if not ok:
            continue
        for p in (0.005, 0.01, 0.02, 0.03, 0.05, 0.10, 0.15, 0.20, 0.30):
            c, f = binom.cdf(max(ok), n, p), 1 - binom.cdf(min(bad) - 1, n, p)
            L.append(f"  true rate {p:.3f}: one model CONFIRMED {c:.3f}, FALSIFIED {f:.3f}; both series models CONFIRMED {c * c:.3f}")


def part_b(reps=1000):
    rng = np.random.default_rng(K.SEED_POWER)
    L.append(f"matching: 60 strata x {K.PER_STRATUM} answers, mean 5.6 named brands per answer (Poisson), bar {K.ACC_BAR}, "
             f"design-effect floor {K.DEFF_FLOOR}, {reps} simulated samples per row")
    for icc in (0.05, 0.20):
        for err in (0.005, 0.01, 0.02, 0.03, 0.05, 0.08, 0.10):
            a, b = err * (1 / icc - 1), (1 - err) * (1 / icc - 1)
            got = {"CONFIRMED": 0, "FALSIFIED": 0, "UNDETERMINED": 0}
            for _ in range(reps):
                x = rng.poisson(5.6, (60, K.PER_STRATUM))
                y = x - rng.binomial(x, rng.beta(a, b, x.shape))
                r = ratio_with_design({i: list(zip(y[i].tolist(), x[i].tolist())) for i in range(60)}, K.DEFF_FLOOR)
                got[label_high(r["lo"], r["hi"], K.ACC_BAR)] += 1
            L.append(f"  error {err:.3f}, within-answer correlation {icc:.2f}: " + ", ".join(f"{k} {v / reps:.3f}" for k, v in got.items()))


def judge(n=90):
    ok = min(x for x in range(n + 1) if label_high(*cp(x, n), K.JUDGE_BAR) == "CONFIRMED")
    L.append(f"judge check: n={n}; CONFIRMED at {ok} or more agreements; probability at true agreement 0.95: "
             f"{1 - binom.cdf(ok - 1, n, 0.95):.3f}, at 0.98: {1 - binom.cdf(ok - 1, n, 0.98):.3f}")


if __name__ == "__main__":
    part_a()
    part_b()
    judge()
    (K.PREREG / "power_note_ia.txt").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
