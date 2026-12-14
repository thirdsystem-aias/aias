"""v0.41 H_Phi_LongHorizon permutation p (seed 410041, one-sided, y permuted within substrate)."""
import sys
import os as _os
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import rankstats as ST
import waves as WV
import check_waves as CW
W = WV.load()
for coding in ("published", "recode"):
    for ties in (False, True):
        ST.TIES[0] = ties
        w2, w3 = (CW.ordered(W[(coding, t)]["metrics"]) for t in ("t2", "t3"))
        x, y, g, _ = CW.pairs(w2, w3)
        rho = ST.spearman(x, y)
        p = ST.perm_p(x, y, g, rho, 410041, "one")
        v = "CONFIRMED" if rho >= 0.50 and p < 0.05 else "CHECK"
        print(coding, "ties" if ties else "float", round(rho, 6), p, v, "(frame null p from check_streams_results.json)")
