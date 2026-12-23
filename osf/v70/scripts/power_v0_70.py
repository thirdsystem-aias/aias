#!/usr/bin/env python3
"""power_v0_70.py -- what the registered rules say in made-up worlds, on the real list of brands.

Every category gets its registry brands and 70 names from outside. A name has a standing: about 2 for brands the models name
already, `level` for the unnamed ones, 0 for outside names (spread 1). Each model adds its own opinion (spread `own`) and each
run a little noise (0.4); the 50 highest are listed. In a filler world only the first 25 places are real and the rest are
drawn at random from 400 other names and from the category's unnamed and closed brands. Usage: power_v0_70.py [WORLDS] [DRAWS]
"""
import json
import sys

import numpy as np

import config_v0_70 as K
import score_v0_70 as S

BR = S.read(K.PREREG / "brands_v0_70.csv")
INV = json.loads((K.PREREG / "invented_v0_70.json").read_text(encoding="utf-8"))
WORLDS = [("Most unnamed brands are on the bench, models agree", 1.2, 0.5, False), ("About half are, models agree", 0.1, 0.5, False), ("Few are, models agree", -0.6, 0.5, False),
          ("Most are, models agree in part", 1.2, 1.2, False), ("Most are, each model has its own order", 1.2, 3.0, False), ("Past rank 25 the lists are filler", 1.2, 0.5, True)]


def world(level, own, filler, rng):
    rows = []
    for c in K.CATEGORIES:
        bs = [b for b in BR if b["category"] == c]
        names = [b["unit"] for b in bs] + [f"x:o{i}" for i in range(70)]
        mu = np.array([{"named": 2.0, "closed": -4.0}.get(b["group"], level) for b in bs] + [0.0] * 70) + rng.normal(0, 1, len(names))
        pool = [f"x:f{i}" for i in range(400)] + [b["unit"] for b in bs if b["group"] != "named"]
        for m in K.MODELS:
            v = mu + rng.normal(0, own, len(names))
            for w in K.LIST:
                for r in range(1, K.RUNS + 1):
                    o = [names[i] for i in np.argsort(-(v + rng.normal(0, 0.4, len(names))))[:K.DEPTH]]
                    if filler:
                        o = o[:25] + [x for x in rng.permutation(pool) if x not in o[:25]][:25]
                    rows += [{"call_id": f"{c}|{w}|{m}|{r}", "category": c, "task": w, "model": m, "run": r, "position": i + 1, "key": k} for i, k in enumerate(o)]
            if c in K.SORT_CATEGORIES:
                a = {b["unit"]: x for b, x in zip(bs, v)}
                a.update({"inv:" + x: -5.0 for x in INV[c]})
                for r in range(1, K.ORDERS + 1):
                    o = sorted(a, key=lambda k: -(a[k] + rng.normal(0, 0.4)))
                    rows += [{"call_id": f"{c}|sort|{m}|{r}", "category": c, "task": "sort", "model": m, "run": r, "position": i + 1, "key": k} for i, k in enumerate(o)]
    return rows


if __name__ == "__main__":
    n, draws = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (100, 200)
    out = []
    for i, (name, level, own, filler) in enumerate(WORLDS):
        R = [S.score(world(level, own, filler, np.random.default_rng(700100 + 1000 * i + j)), BR, INV, draws, full=False)[0] for j in range(n)]
        g = lambda f: round(float(np.mean([f(r) for r in R])), 3)      # noqa: E731
        t = lambda h, vs: {v: round(sum(r[h]["verdict"] == v for r in R) / n, 3) for v in vs}      # noqa: E731
        out.append({"world": name, "share_on_the_bench": g(lambda r: r["H_Bench"]["share"]), "rho": g(lambda r: r["H_Order"]["rho"]),
                    "usable_depth": g(lambda r: np.mean([x["depth"] for c in r["Usable_depth"].values() for x in c.values()])), "share_if_every_rank_counted": g(lambda r: r["S_Every_rank_counted"]["share"]),
                    "H_Bench": t("H_Bench", ("CONFIRMED", "UNDETERMINED", "FALSIFIED")), "H_Order": t("H_Order", ("CONFIRMED", "MARGINAL", "FALSIFIED"))})
        print(json.dumps(out[-1]), flush=True)
    # the size test, on the real list of service brands: standing tied to size by a true rank correlation r
    sized = [b for b in BR if b["group"] in ("rarely", "never") and b["size_rank"]]
    g, z, size = np.array([b["category"] for b in sized]), np.array([-float(b["size_rank"]) for b in sized]), []
    for r in (0.0, 0.2, 0.4, 0.6):
        lab = []
        for j in range(n):
            rng = np.random.default_rng(709000 + j)
            s = S.centred(z, g)
            y = r * s / s.std() + np.sqrt(1 - r * r) * rng.normal(0, 1, len(s))
            lab.append(S.label_order(S.order(np.array([y, z]), g, draws, seed=j), K.SIZE_BAR, K.SIZE_LOW))
        size.append({"true_correlation": r, "brands": len(sized), **{v: round(lab.count(v) / n, 3) for v in ("CONFIRMED", "MARGINAL", "FALSIFIED")}})
        print(size[-1], flush=True)
    (K.PREREG / "power_v0_70.json").write_text(json.dumps({"worlds_per_row": n, "draws": draws, "rows": out, "size": size}, indent=1) + "\n", encoding="utf-8")
