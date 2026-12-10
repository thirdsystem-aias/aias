#!/usr/bin/env python3
"""power_onechooser_v0_64.py -- AIAS v0.64 (r2): H_Muse_Presence_Choice_List power with ONE chooser.
Adopted from the W36 reviewer's run: v0.46's locked power_analysis_v0_46_stage1.py and precision_sim_v0_46.py (extracted
unchanged with `git show 0f63f07b:osf/v46/scripts/...` into a temp folder) with MODELS = 1, the Fisker-in-Cell-D unit set
(18 cars, 90 units), 180 LIST choices and the one-model minimum count 150. Synthetic data only; no network, no model call.
The PRECISION quoted for the design is the simulation SD of U (sd_U), never a bootstrap interval.
Usage: python3 power_onechooser_v0_64.py [sims=400] [draws=1000] [--out FILE]   (seed 64046)"""
import json, subprocess, sys, tempfile, time
from pathlib import Path
import numpy as np
from scipy.stats import rankdata

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
_tmp = tempfile.mkdtemp(prefix="v64_power_")
for _f in ("precision_sim_v0_46.py", "power_analysis_v0_46_stage1.py"):
    Path(_tmp, _f).write_bytes(subprocess.run(["git", "-C", str(REPO), "show", f"0f63f07b:osf/v46/scripts/{_f}"],
                                              check=True, capture_output=True).stdout)
sys.path.insert(0, _tmp)
import precision_sim_v0_46 as P0            # noqa: E402
import power_analysis_v0_46_stage1 as PA    # noqa: E402

# Fisker-in-Cell-D unit set (v0.46 r2 rule): cars order BMW, Bentley, Cadillac, Chevrolet, Fisker, ...
assert P0.PI["cars"][4] == 0.00 and len(P0.PI["cars"]) == 19
keep = [i for i in range(19) if i != 4]
pi = np.asarray(P0.PI["cars"])[keep]
P0.PI["cars"] = list(pi)
P0.U["cars"] = (rankdata(pi) - 0.5) / len(pi)
P0.Z["cars"] = (pi - np.mean(pi)) / np.std(pi)
PA.L["cars"] = len(pi)
assert sum(PA.L.values()) == 90, PA.L

PA.MODELS = 1
N_MIN = 150
_a = [x for x in sys.argv[1:] if not x.startswith("--out")]
OUT = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else str(HERE.parent / "prereg" / "power_onechooser_out_v0_64.json")
if "--out" in sys.argv:
    _a.remove(OUT)
sims = int(_a[0]) if len(_a) > 0 else 400
draws = int(_a[1]) if len(_a) > 1 else 1000
rng = np.random.default_rng(64046)
out, t0 = {}, time.time()
for scale in (2.0, 0.7):
    for r in (1.0, 0.81):
        for target in (0.5, 0.6, 0.65, 0.7, 0.75, 0.8):
            npm = {c: 2 * PA.L[c] for c in PA.CATS}          # two squares: 180 LIST choices for one model
            beta = 0.0 if target == 0.5 else PA.calibrate(target, scale, r, rng, npm)
            rows, top3 = [], []
            for _ in range(sims):
                m = PA.measured(rng, r)
                cnt = PA.choose_counts(rng, beta, scale, npm)
                u, p = PA.perm_p(cnt, {c: PA.pct(m[c]) for c in PA.CATS}, rng, draws)
                n = sum(cnt[c].sum() for c in PA.CATS)
                rows.append((u, p, PA.verdict(u, p, n, N_MIN)))
                top3.append(np.mean([np.sort(cnt[c])[::-1][:3].sum() / cnt[c].sum() for c in PA.CATS]))
            key = f"H1 one chooser scale={scale} r={r} target={target} N=180"
            res = {"beta": round(beta, 3), **PA.summarise(rows), "mean_top3_share": round(float(np.mean(top3)), 3)}
            u = np.array([x[0] for x in rows])
            res["U_p05_p95"] = [round(float(np.percentile(u, 5)), 3), round(float(np.percentile(u, 95)), 3)]
            out[key] = res
            print(key, res, flush=True)
out["_meta"] = {"sims": sims, "draws": draws, "seed": 64046, "seconds": round(time.time() - t0, 1),
                "units": dict(PA.L), "models": PA.MODELS, "n_min": N_MIN}
Path(OUT).write_text(json.dumps(out, indent=1) + "\n")
print("done", out["_meta"])
