"""v0.41 + v1.9 + AIAS 2.0 builder values under one variant (TIES / NORM env switches).
Usage: run_core.py OUTDIR   (AIAS_ROOT, HOME shim, TIES, NORM set by the caller). No network, no model calls."""
import sys, os, json
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
import numpy as np
import score_v41 as S
import score_v1_9 as V19
import aias_2_0_synthesis_data as B

out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
V19.OUT = out / "v19"
(out / "v19").mkdir(exist_ok=True)

t1 = S.load_wave(S.LAYOUT["t1"]); t2 = S.load_wave(S.LAYOUT["t2"])
GATES = {"P1": {"passed": True}, "P2": {"passed": True}, "P3": {"passed": True}, "P4": {"passed": True}, "all_passed": True}
S.run_gates = lambda *a, **k: (GATES, t1, t2)
full = list(range(S.M))
w1, w2 = S.wave_metrics(t1, full), S.wave_metrics(t2, full)

res = {"variant": {"TIES": C.TIES, "NORM": C.NORM}}
# v0.41 verdicts
lay3 = S._layout(S.DATA3, S.DATA3 / "v23")
v41, waves = S.score(lay3, t1, t2, GATES)
res["v41"] = C.clean({"verdicts": v41["verdicts"], "panel_used": v41["panel_used"]})
S.write_outputs(v41, waves, out / "v41out")   # verdict file + three-wave table of this variant (v0.42 reads the t3 table)
# parity-gate style quantities (P2 pooled phi two-wave; P3 per-substrate CV-CPC two-wave = v0.34 values)
x, y, g, keys = S.pooled_phi_pairs(w1, w2)
res["P2_phi_t1_t2"] = {"rho": S.spearman(x, y), "n": len(x)}
v34 = json.load(open(S.V34_VERDICTS))
res["P3_cvcpc_t1_t2"] = C.clean(S.gate_p3(w1, w2, v34)["per_substrate"])
# v1.9
s1 = V19.stage1()
res["v19_stage1"] = C.clean(s1)
s2 = V19.stage2(lay3, out / "v19")
res["v19_stage2"] = C.clean(s2)
# AIAS 2.0 builder summaries
rows1, rows2 = B.wave_rows(w1), B.wave_rows(w2)
res["agg_summaries"] = {"t1": C.clean(B.summarize(rows1)), "t2": C.clean(B.summarize(rows2))}
import score_v0_31 as S31
used = s2["panel_used"]
keep = [i for i, m in enumerate(S31.PANEL) if m in used]
t3 = S.load_wave(lay3)
w2k, w3k = S.wave_metrics(t2, keep), S.wave_metrics(t3, keep)
rows2k, rows3 = B.wave_rows(w2k), B.wave_rows(w3k)
res["agg_summaries"]["t3"] = C.clean(B.summarize(rows3))
relC, nC = V19.retest(rows2k, rows3, "C"); relP, nP = V19.retest(rows2k, rows3, "P")
res["agg_descriptive_retest_t2_t3"] = {"C": [relC, nC], "P": [relP, nP]}
relC3, nC3 = V19.retest(rows1 if False else B.wave_rows(w1), rows2, "C")
res["agg_retest_t1_t2"] = {"C": [relC3, nC3], "P": [V19.retest(B.wave_rows(w1), rows2, "P")[0], V19.retest(B.wave_rows(w1), rows2, "P")[1]]}
# per-brand tables for downstream checks
def tab(w):
    return {s: {b: {k: m[k] for k in ("k", "pi_hat", "phi", "J", "C_P", "cv_cpc")} for b, m in w[s].items()} for s in w}
res["tables"] = C.clean({"t1": tab(w1), "t2": tab(w2), "t3": tab(w3k)})
json.dump(res, open(out / "core.json", "w"), indent=1, allow_nan=False)
json.dump(C.flat({k: v for k, v in res.items() if k != "tables"}), open(out / "core_flat.json", "w"), indent=0)
print("done", out)
