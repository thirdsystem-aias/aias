"""D02 again with scipy's pearsonr as the locked v0.37 scorer uses it (float equality at permutation ties)."""
import json, sys
import numpy as np
from scipy import stats
import os as _os
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import rankstats as ST
import waves as WV
import check_more as CM

def run(recs, t1m, seed=370037, draws=10_000):
    il = {(r["sub"], r["b"]): r["R_cult"] - r["R_cat"] for r in recs}
    rows = [(s, il[(s, b)], m["phi"]) for s in CM.TRIO for b, m in t1m[s].items() if m["phi"] is not None]
    subs = np.array([r[0] for r in rows]); ilv = np.array([r[1] for r in rows], float); phi = np.array([r[2] for r in rows], float)
    idx = [np.where(subs == s)[0] for s in CM.TRIO]
    def stat(x):
        xs = np.concatenate([stats.rankdata(ST.R(x[i]), method="average") for i in idx])
        ys = np.concatenate([stats.rankdata(ST.R(phi[i]), method="average") for i in idx])
        return float(stats.pearsonr(xs, ys)[0])
    obs = stat(ilv); rng = np.random.default_rng(seed); ge = 0
    for _ in range(draws):
        p = ilv.copy()
        for i in idx:
            if len(i) > 1:
                p[i] = rng.permutation(p[i])
        if abs(stat(p)) >= abs(obs):
            ge += 1
    return obs, ge / draws

W = WV.load()
for coding, recode in (("published", False), ("recode", True)):
    recs = CM.v17_records(recode)
    for ties in (False, True):
        ST.TIES[0] = ties
        print(coding, "ties" if ties else "float", run(recs, W[(coding, "t1")]["metrics"]))
