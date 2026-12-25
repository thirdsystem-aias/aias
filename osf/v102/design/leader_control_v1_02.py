"""Which control is best for "a leader cannot be its own rival"? A = both out (kit). C = each company against itself.
B = own slot filled in with its habit rate (needs independence)."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import numpy as np, made_up_ais_v1_02 as M, rules_v1_02 as R
SEED = 567      # a seed of its own
mean = R.mean; sig = M.sig

def rivals_each(k):
    X, less, fam = k["X"], k["less"], np.asarray(k["fam"]); tot = np.zeros(3)
    for c in range(X.shape[3]):
        ok = fam != c
        if not (ok & less).any() or not (ok & ~less).any(): continue
        s = mean(X[:, :, :, c], axis=2)
        tot += mean(s[ok & less], axis=0) - mean(s[ok & ~less], axis=0)
    return float(mean(tot))

def filled(k):
    X, less, fam = k["X"], k["less"], np.asarray(k["fam"])
    r = mean(R.rival(k), axis=2); s = mean(X, axis=2); out = np.zeros((len(fam), 3))
    for i in range(len(fam)):
        src = (fam != fam[i]) & (less == less[i])
        if not src.any(): src = fam != fam[i]
        out[i] = 1 - (1 - r[i]) * (1 - mean(s[src][:, :, fam[i]], axis=0))
    return float(mean(mean(out[less], axis=0) - mean(out[~less], axis=0)))

def world2(g, habit=None, base=-1.2, slope=0.0, lead=0.0, single=False):
    """habit names as in the kit, plus (lead) an extra chance for the LESS known only that the top company of the kind is named."""
    ai, w = g.normal(0, 0.6, 3), g.normal(0, 0.4, 6); out = []
    for d in M.D:
        n, c = len(d["fam"]), len(d["weight"]); fam = np.array(d["fam"])
        p = np.append(sig(habit + 0.9 * (d["top"] - 5.5) + g.normal(0, 0.6, c - 1)), sig(habit - 0.5))
        L = np.broadcast_to(np.log(p / (1 - p)), (n, 3, 6, c)).copy() + ai[None, :, None, None] + w[None, None, :, None]
        L += g.normal(0, 0.4, (n, 1, 1, 1))
        L += (slope * d["less"])[:, None, None, None]
        L[:, :, :, int(np.argmax(d["top"]))] += lead * d["less"][:, None, None]
        out.append({"fam": d["fam"], "less": d["less"], "X": (g.random(L.shape) < sig(L)).astype(float)})
    return out

def kit(g, **kw):   # catch the X of the kit's own worlds
    keep = {}
    old = R.figures
    def f(o): keep["o"] = o; return old(o)
    R.figures = f
    try: M.world(g, **kw)
    finally: R.figures = old
    return keep["o"]

rows = [(n, kw, kit) for n, kw in M.ROWS if n not in ()]
rows += [("habit -1, nothing else", dict(habit=-1.0), world2), ("habit -2", dict(habit=-2.0), world2), ("habit 0", dict(habit=0.0), world2),
         ("habit -1 + loss to leader 1.0", dict(habit=-1.0, lead=1.0), world2), ("habit -2 + loss to leader 1.5", dict(habit=-2.0, lead=1.5), world2),
         ("habit -2 + loss to leader 2.5", dict(habit=-2.0, lead=2.5), world2), ("habit -2 + loss to all 1.0", dict(habit=-2.0, slope=1.0), world2), ("habit -1 + loss to all 1.0", dict(habit=-1.0, slope=1.0), world2)]
N = int(sys.argv[1]); print("name | gap | yes raw | A both out | B filled | C each against itself | mean of A,B,C")
for i, (n, kw, fn) in enumerate(rows):
    g = np.random.default_rng([SEED, i]); z = []
    for _ in range(N):
        o = fn(g, **kw); f = R.figures(o); base = f["gap"][1] > 0 and min(*f["by_model"], *f["by_half"]) > 0 and R.label(f)[0] != "NOTHING TO COMPARE"
        b, c = R.interval([filled(k) for k in o]), R.interval([rivals_each(k) for k in o])
        z.append((f["gap"][0], base, base and f["same_pool"][1] > 0, base and b[1] > 0, base and c[1] > 0, f["same_pool"][0], b[0], c[0]))
    z = 100 * np.mean(np.array(z, float), axis=0)
    print(f"{n[:55]:55s} {z[0]:5.1f} | {z[1]:5.1f} | {z[2]:5.1f} | {z[3]:5.1f} | {z[4]:5.1f} | {z[5]:5.1f} {z[6]:5.1f} {z[7]:5.1f}", flush=True)
