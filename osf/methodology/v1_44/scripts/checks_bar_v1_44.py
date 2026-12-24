#!/usr/bin/env python3
"""checks_bar_v1_44.py -- where to put the bar of the leave-one-out checks: how often would a CONFIRMED (point estimate of 0.50 and every check) come out in
made-up worlds, with the category and vendor checks at 0.30, as in v1.39, up to 0.50? Writes prereg/checks_bar_v1_44.json. 300 worlds a row."""
import json

import numpy as np

import config_v1_44 as K
import power_v1_44 as P
import stats_v1_44 as T

ROWS = [n for n in P.W if n.startswith(("Like the archive", "Every brand's", "The six in use lean", "Only"))]


def main():
    out = {}
    for name in ROWS:
        o = []
        for i in range(300):
            X, Y, _ = P.world(np.random.default_rng([5, i]), **P.W[name])
            ix = T.keep(X, Y)
            X, Y = T.cut(X, ix), T.cut(Y, ix)
            c = T.checks(X, Y, P.NAMES)
            o.append((T.corr(T.means(X), T.means(Y)), min(v for k, v in c.items() if k.startswith("without")), c["with a curve in the older rate taken out"], c["size"]))
        o = np.array(o)
        out[name] = {**{f"checks at {h}": float(np.mean((o[:, 0] >= K.TRAVELS) & (o[:, 1] >= h) & (o[:, 2] >= 0.5) & (o[:, 3] >= 0.5))) for h in (0.3, 0.4, 0.5)}, "median size": float(np.median(o[:, 3]))}
        print(name, out[name], flush=True)
    (K.PREREG / "checks_bar_v1_44.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
