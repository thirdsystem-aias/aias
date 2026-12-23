#!/usr/bin/env python3
"""power_v0_69.py -- what the registered rules say in made-up worlds, on the real list of brands and predictions.

Each model scores every other brand of the category: size (log-odds of v1.37's naming rate x `size`), a bonus for the
predicted rival, and a liking of its own for that pair of brands (standard deviation 1.2, the same in every run). It then
draws one name, or a brand outside the list (15% of the time unless the row says otherwise). No answer of this study exists. Usage: power_v0_69.py [WORLDS] [DRAWS]
"""
import json
import sys

import numpy as np

import config_v0_69 as K
import score_v0_69 as S

PRED = S.read(K.PREREG / "predictions_v0_69.csv")
WORLDS = [("Size decides, the predicted rival gets nothing extra", 1.0, 0.0), ("Size decides, the rival gets a small push", 1.0, 0.5),
          ("Size decides, the rival gets a clear push", 1.0, 1.0), ("Size decides, the rival gets a strong push", 1.0, 2.0),
          ("Size decides, no push, and the models share their odd likings", 1.0, 0.0, True), ("Size decides, clear push, 60% of answers outside the lists", 1.0, 1.0, False, 0.60), ("Size decides, no push, 60% outside", 1.0, 0.0, False, 0.60),
          ("Size decides, clear push, 90% outside in spirits and 20 to 70% elsewhere", 1.0, 1.0, False, None),
          ("Size matters little, no push", 0.3, 0.0), ("Size matters little, a clear push", 0.3, 1.0), ("Size matters little, a strong push", 0.3, 2.0)]


def world(size, push, rng, shared=False, out=0.15, noise=1.2):
    rows = []
    for c in K.CATEGORIES:
        ps = [p for p in PRED if p["category"] == c]
        u, x = [p["unit"] for p in ps], np.clip([float(p["naming_rate"]) for p in ps], 0.02, 0.98)
        base, away = size * np.log(x / (1 - x)), 0.90 if out is None and c == "v0.23" else rng.uniform(0.2, 0.7) if out is None else out
        for i, p in enumerate(ps):
            same = rng.normal(0, noise, len(u))
            for m in K.MODELS:
                v = base + push * np.array([k == p["rival"] for k in u]) + (same if shared else rng.normal(0, noise, len(u)))
                v[i] = -np.inf
                q = np.exp(v - v.max())
                q /= q.sum()
                for w in ("w1", "w2"):
                    for r in range(1, K.RUNS + 1):
                        o = "OTHER" if rng.random() < away else u[rng.choice(len(u), p=q)]
                        rows.append({"category": c, "unit": p["unit"], "model": m, "wording": w, "run": r, "offered": o, "text": "Outside Brand" if o == "OTHER" else o})
    return rows


if __name__ == "__main__":
    n, draws = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (300, 500)
    out = []
    for i, (name, a, b, *sh) in enumerate(WORLDS):
        R = [S.score(world(a, b, np.random.default_rng(690100 + 1000 * i + j), *sh), PRED, draws, full=False)[0] for j in range(n)]
        g = lambda h, k: round(float(np.mean([r[h][k] for r in R])), 3)      # noqa: E731
        t = lambda h: {v: round(sum(r[h]["verdict"] == v for r in R) / n, 3) for v in ("CONFIRMED", "UNDETERMINED", "FALSIFIED")}      # noqa: E731
        out.append({"world": name, "share_rival": g("H_Rival", "share_rival"), "share_rival_elsewhere": g("H_Rival", "share_rival_elsewhere"),
                    "share_biggest": g("H_Rival_Beats_Biggest", "share_biggest"), "H_Rival": t("H_Rival"), "H_Rival_Beats_Biggest": t("H_Rival_Beats_Biggest")})
        print(json.dumps(out[-1]), flush=True)
    (K.PREREG / "power_v0_69.json").write_text(json.dumps({"worlds_per_row": n, "bootstrap_draws": draws, "rows": out}, indent=1) + "\n", encoding="utf-8")
