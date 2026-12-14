"""The seeded resampling values that enter the AIAS 2.0 addendum table, replicated with
separate code from the locked procedures (seeds and draw order as in score_v41.py and score_v0_37.py):
  E02-E04  v0.41 frame-structure null for phi (seed 410045, 10,000 draws)
  E10/E11  v0.41 bootstrap interval of D for phi (seed 410042), E13/E14 the same for recall
  D02      v0.37 within-substrate permutation p of rho(IL-Direct, phi) (seed 370037)"""
import json
import sys

import numpy as np

import os as _os
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import recio as IO
import rankstats as ST
import v18_rebuild as V18
import waves as WV
import check_waves as CW
import check_more as CM

import os as _os
OUT = _os.environ.get("RECOMPUTE_OUT") or _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "results")
OMNI = V18.OMNI


def frame_null_phi(w2, t3raw, obs, seed=410045, draws=10_000):
    kept = list(IO.PANEL)
    rng = np.random.default_rng(seed)
    prep = []
    for s in OMNI:
        frames = t3raw["frames"][s]
        fr = sorted({f for b in frames.values() for m, fs in b.items() if m in kept for f in fs}, key=str)
        fidx = {f: i for i, f in enumerate(fr)}
        brands = []
        for b in t3raw["counts"][s]:
            if b in w2[s] and w2[s][b]["phi"] is not None:
                hits = [(kept.index(m), fidx[f]) for m, fs in frames.get(b, {}).items() if m in kept for f in fs]
                brands.append((w2[s][b]["phi"], np.array(hits, int).reshape(-1, 2)))
        prep.append((len(fr), brands))
    nulls = np.empty(draws)
    for d in range(draws):
        xs, ys = [], []
        for nf, brands in prep:
            perm = np.array([rng.permutation(len(kept)) for _ in range(nf)]).reshape(nf, len(kept))
            for phi2, hits in brands:
                k = np.zeros(len(kept), int)
                if len(hits):
                    np.add.at(k, perm[hits[:, 1], hits[:, 0]], 1)
                p3 = V18.phi_of(list(k))[0]
                if p3 is not None:
                    xs.append(phi2); ys.append(p3)
        nulls[d] = ST.spearman(xs, ys)
    nulls = nulls[np.isfinite(nulls)]
    return {"E04_p_frame": float((np.sum(nulls >= obs - 1e-12) + 1) / (len(nulls) + 1)),
            "E02_null_mean": float(nulls.mean()), "E03_null_p95": float(np.percentile(nulls, 95))}


def decay_ci(w1, w2, w3, key, stat, seed=410042, n_boot=10_000):
    rows = [(s, b, w1[s][b][key], w2[s][b][key], w3[s][b][key]) for s in OMNI for b in w1[s]
            if b in w2[s] and b in w3[s] and None not in (w1[s][b][key], w2[s][b][key], w3[s][b][key])]
    g = np.array([r[0] for r in rows])
    v1, v2, v3 = (np.array([r[i] for r in rows], float) for i in (2, 3, 4))
    rng = np.random.default_rng(seed)
    gidx = ST.group_index(g)
    boots = []
    for _ in range(n_boot):
        idx = np.concatenate([rng.choice(gi, size=len(gi), replace=True) for gi in gidx])
        d = stat(v1[idx], v2[idx], g[idx]) - stat(v1[idx], v3[idx], g[idx])
        if np.isfinite(d):
            boots.append(d)
    lo, hi = np.percentile(boots, [2.5, 97.5])
    return float(lo), float(hi)


def v37_perm(recs, t1m, obs, seed=370037, draws=10_000):
    il = {(r["sub"], r["b"]): r["R_cult"] - r["R_cat"] for r in recs}
    rows = [(sub, il[(sub, b)], m["phi"]) for sub in CM.TRIO for b, m in t1m[sub].items() if m["phi"] is not None]
    subs = np.array([r[0] for r in rows])
    ilv = np.array([r[1] for r in rows], float)
    phi = np.array([r[2] for r in rows], float)
    sub_idx = [np.where(subs == s)[0] for s in CM.TRIO]

    def pooled(ilx):
        xs = np.concatenate([ST.rank(ilx[i]) for i in sub_idx])
        ys = np.concatenate([ST.rank(phi[i]) for i in sub_idx])
        return ST.pearson(xs, ys)
    rng = np.random.default_rng(seed)
    ge = 0
    for _ in range(draws):
        p = ilv.copy()
        for i in sub_idx:
            if len(i) > 1:
                p[i] = rng.permutation(p[i])
        if abs(pooled(p)) >= abs(obs):
            ge += 1
    return ge / draws, pooled(ilv)


def main():
    W = WV.load()
    res = {}
    for coding, recode in (("published", False), ("recode", True)):
        recs = CM.v17_records(recode)
        for ties in (False, True):
            ST.TIES[0] = ties
            key = f"{coding}|{'ties' if ties else 'float'}"
            w1, w2, w3 = (CW.ordered(W[(coding, t)]["metrics"]) for t in ("t1", "t2", "t3"))
            x, y, g, _ = CW.pairs(w2, w3)
            obs = ST.spearman(x, y)
            o = frame_null_phi(w2, W[(coding, "t3")], obs)
            o["E10_E11_ci_D_phi"] = decay_ci(w1, w2, w3, "phi", lambda a, b, gg: ST.spearman(a, b))
            o["E13_E14_ci_D_recall"] = decay_ci(w1, w2, w3, "pi_hat", ST.pw_rho)
            rho = CM.v37_stats(recs, W[(coding, "t1")]["metrics"])["D01_pooled_rho_il_phi"]
            o["D02_perm_p"], o["D01_check"] = v37_perm(recs, W[(coding, "t1")]["metrics"], rho)
            res[key] = o
            print(key, json.dumps(o))
    ST.TIES[0] = False
    json.dump(res, open(f"{OUT}/check_streams_results.json", "w"), indent=2)


if __name__ == "__main__":
    main()
