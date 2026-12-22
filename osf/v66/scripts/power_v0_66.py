#!/usr/bin/env python3
"""power_v0_66.py -- exact operating characteristics of the registered rule (binomial; no study data)."""
from scipy.stats import binom

import config_v0_66 as K
from stats_v0_66 import cp, label_low

if __name__ == "__main__":
    n = K.N_INVENTED
    lab = [label_low(*cp(x, n), K.FA_BAR) for x in range(n + 1)]
    ok, bad = max(x for x in range(n + 1) if lab[x] == "CONFIRMED"), min(x for x in range(n + 1) if lab[x] == "FALSIFIED")
    L = [f"n={n} invented names; CONFIRMED at 0 to {ok}; FALSIFIED at {bad} or more; upper end at 0: {cp(0, n)[1]:.4f}, at {ok}: {cp(ok, n)[1]:.4f}"]
    for p in (0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.08, 0.10, 0.12, 0.15, 0.20, 0.30):
        c, f = binom.cdf(ok, n, p), 1 - binom.cdf(bad - 1, n, p)
        L.append(f"  true rate {p:.2f}: one model CONFIRMED {c:.3f}, FALSIFIED {f:.3f}; both series models CONFIRMED {c * c:.3f}, "
                 f"either FALSIFIED {1 - (1 - f) ** 2:.3f}")
    h = n // 2
    L.append("half the names at each rate:")
    for a, b in ((0.0, 0.05), (0.0, 0.10), (0.0, 0.15), (0.02, 0.20)):
        c = sum(binom.pmf(i, h, a) * binom.cdf(ok - i, h, b) for i in range(ok + 1))
        L.append(f"  coined {a:.2f}, plausible {b:.2f}: one model CONFIRMED {c:.3f}")
    L.append(f"one kind alone (descriptive), n={h}: interval at 0: 0 to {cp(0, h)[1]:.4f}; at 6: {cp(6, h)[0]:.4f} to {cp(6, h)[1]:.4f}")
    L.append(f"obscure brands per model, n=100 (descriptive): interval at 50: {cp(50, 100)[0]:.3f} to {cp(50, 100)[1]:.3f}")
    (K.PREREG / "power_note_v0_66.txt").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
