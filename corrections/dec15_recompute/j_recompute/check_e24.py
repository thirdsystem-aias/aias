"""E24: v0.34 CV-CPC t1->t2 retest for spirits (v0.23), as gate P3 of score_v41.py rebuilds it."""
import sys
import numpy as np
import os as _os
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import rankstats as ST
import waves as WV
W = WV.load()
def cv(k):
    x = np.asarray(k, float); mu = x.mean()
    return None if mu < 1.0 else 1.0 / (1.0 + x.std(ddof=0) / mu)
for coding in ("published", "recode"):
    for ties in (False, True):
        ST.TIES[0] = ties
        out = {}
        for s in ("v0.19", "v0.20", "v0.21", "v0.22", "v0.23"):
            m1, m2 = W[(coding, "t1")]["metrics"][s], W[(coding, "t2")]["metrics"][s]
            both = [b for b in m1 if b in m2 and cv(m1[b]["k"]) is not None and cv(m2[b]["k"]) is not None]
            out[s] = round(ST.spearman([cv(m1[b]["k"]) for b in both], [cv(m2[b]["k"]) for b in both]), 6)
        print(coding, "ties" if ties else "float", out)
