"""v1.9 statistics on the three rank bases named in the v1.9 erratum (plain, percentile, centred), per variant."""
import sys, os, json
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
import numpy as np
import score_v41 as S
import score_v1_9 as V19
import score_v0_31 as S31
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
t1 = S.load_wave(S.LAYOUT["t1"]); t2 = S.load_wave(S.LAYOUT["t2"])
GATES = {"P4": {"passed": True}}
S.run_gates = lambda *a, **k: (GATES, t1, t2)
lay3 = S._layout(S.DATA3, S.DATA3 / "v23")
comp = S.mc_completeness(lay3["base"], lay3["v23"])
keep = [i for i, m in enumerate(S31.PANEL) if m not in comp["unavailable_models"]]
t3 = S.load_wave(lay3)
w2, w3 = S.wave_metrics(t2, keep), S.wave_metrics(t3, keep)
spec = V19.SELECTED_SPEC
r2, r3 = V19.unit_table(w2, spec), V19.unit_table(w3, spec)

def three(x, y, g):
    x, y, g = np.asarray(x, float), np.asarray(y, float), np.asarray(g)
    rx, ry = S.within_ranks(x, g), S.within_ranks(y, g)
    plain = S._pearson(rx, ry)
    pct = S._pearson(S.within_pct(x, g), S.within_pct(y, g))
    cx, cy = rx.copy(), ry.copy()
    for s in dict.fromkeys(g):
        i = g == s
        cx[i] -= (i.sum() + 1) / 2.0; cy[i] -= (i.sum() + 1) / 2.0
    cen = float((cx * cy).sum() / np.sqrt((cx * cx).sum() * (cy * cy).sum()))
    return {"plain": plain, "percentile": pct, "centred": cen, "n": int(len(x))}

res = {}
rr = [r for r in r3 if r["C"] is not None and r["P"] is not None]
res["H_Dissociation_t3"] = three([r["C"] for r in rr], [r["P"] for r in rr], [r["s"] for r in rr])
k3 = {(x["s"], x["b"]): x for x in r3}
for field in ("C", "P"):
    pairs = [(a, k3[(a["s"], a["b"])]) for a in r2 if (a["s"], a["b"]) in k3 and a[field] is not None and k3[(a["s"], a["b"])][field] is not None]
    res[f"retest_{field}_5mo"] = three([a[field] for a, b in pairs], [b[field] for a, b in pairs], [a["s"] for a, b in pairs])
json.dump(C.clean(res), open(out / "v19alt.json", "w"), indent=1)
print(json.dumps(C.clean(res)))
