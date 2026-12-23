#!/usr/bin/env python3
"""power_v0_71.py -- made-up answers on the real map of branches, through the locked statistics. No AI answer is used.
A model gives every bank a liking: national fame (rising with US deposits), plus `local` times the log of the bank's share in the city
(against its own average), plus noise shared by the models and noise of its own. A bank without an office in the metropolitan area is held
back by `map`, and by half of it if its offices are elsewhere in the area. Local banks outside the panel fill `other` places. Three different names are drawn an answer.
  --write  worlds table        --forward  what next year's deposits could show, with the real movement of June 2025 to June 2026"""
import json
import sys

import numpy as np

import config_v0_71 as K
import score_v0_71 as S

BASE = {"local": 0.0, "map": 3.0, "home": 0.0, "lead": 0.0, "other": 2.0, "near": 0.0, "steady": 1.0, "crowd": 0.0}
WORLDS = {      # (has a real link to local share?, what differs from BASE)
    "ignores the city": (False, {"map": 0.0}),
    "knows which banks are there and ignores their size": (False, {}),
    "the same, with steadier answers": (False, {"steady": 0.4}),
    "knows who is there; local names crowd big markets": (False, {"crowd": 1.0, "steady": 0.5}),
    "favors banks in their heartland": (False, {"home": 1.5}),
    "favors the heartland strongly, steadier answers": (False, {"home": 3.0, "steady": 0.4}),
    "favors the heartland very strongly, steadier answers": (False, {"home": 5.0, "steady": 0.4}),
    "names by nearness to the head office": (False, {"near": 0.6}),
    "nearness to the head office, strongly": (False, {"near": 1.0}),
    "nearness to the head office, steadier answers": (False, {"near": 0.6, "steady": 0.4}),
    "follows local share weakly": (True, {"local": 0.20}),
    "follows local share weakly, steadier answers": (True, {"local": 0.20, "steady": 0.4}),
    "follows local share a little": (True, {"local": 0.35, "lead": 0.3}),
    "follows it a little, and nearness as much": (True, {"local": 0.35, "lead": 0.3, "near": 0.35}),
    "follows it a little, and favors the heartland": (True, {"local": 0.35, "lead": 0.3, "home": 1.5}),
    "follows local share": (True, {"local": 0.8, "lead": 0.8}),
    "follows local share closely": (True, {"local": 1.5, "map": 4.0, "lead": 1.5}),
    "follows local share, half the map wrong": (True, {"local": 0.8, "map": 1.0, "lead": 0.8})}


def draw(mp, rng, **change):
    local, mapk, home, lead, other, near, steady, crowd = {**BASE, **change}.values()
    noise = 0.6 * steady
    n, m = len(mp.banks), len(mp.cities)
    fame = 0.9 * (np.log([float(b["us_deposits_k"]) for b in mp.banks]) - np.log(3e8)) + rng.normal(0, 0.7, n)
    ls = np.where(mp.here, np.log(np.maximum(mp.share, 1e-4)), np.nan)
    ls = np.nan_to_num(ls - np.nanmean(ls, 1)[:, None])
    base = fame[:, None] + np.where(mp.here, local * ls, np.where(mp.town, -mapk / 2, -mapk)) + home * (mp.here & mp.home) + near * closeness(mp) + rng.normal(0, noise, (n, m))
    loc_names = [r["leader"] for r in mp.leaders if r["leader"] not in mp.bi]
    ids = [b["bank"] for b in mp.banks] + sorted(set(loc_names)) + ["OTHER", "UNION"]
    L = np.full((len(ids), m), -9.0)
    L[:n] = base
    for r in mp.leaders:
        j, k = int(r["city"]), ids.index(r["leader"])
        if k >= n:
            L[k, j] = -0.5 + rng.normal(0, 0.7)
        L[k, j] += lead
    many = np.log([float(c["banks"]) for c in mp.cities])
    L[-2:] = np.log(other) + rng.normal(0, 0.5, (2, m)) - 0.5 + crowd * (many - many.mean())
    rows = []
    for mod in K.MODELS:
        own = L + rng.normal(0, noise, L.shape)
        for q in K.QUESTIONS:
            qq = own + rng.normal(0, noise / 2, L.shape)
            for run in range(1, K.RUNS + 1):
                top = np.argsort(-(qq + rng.gumbel(0, 0.6 * steady, L.shape)), 0)[:3]
                rows += [{"model": mod, "question": q, "city": j, "run": run, "codes": "|".join(ids[x] for x in top[:, j])} for j in range(m)]
        rows += [{"model": mod, "question": q, "city": "", "run": run, "codes": "Chase"} for q in K.QUESTIONS for run in range(1, K.RUNS + 1)]
    return rows


def closeness(mp):
    """Minus the log of the miles to the head office, against the bank's own average over the cities where it is."""
    c = np.where(mp.here, -np.log(np.maximum(mp.miles, 25)), np.nan)
    return np.nan_to_num(c - np.nanmean(c, 1)[:, None])


def table(reps=100, draws=200, only=None):
    mp, out = S.Map(), []
    for wi, (name, (real, w)) in enumerate(WORLDS.items()):
        if only is not None and wi % only[1] != only[0]:
            continue
        res = [S.analyse(draw(mp, np.random.default_rng([K.SEED_POWER, wi, i]), **w), mp, draws, full=False) for i in range(reps)]
        r = {"world": name, "order": wi, "real_link": real, "differs": w, "worlds": reps}
        lab = lambda f: round(float(np.mean([f(x) == "CONFIRMED" for x in res])), 2)      # noqa: E731
        r["confirmed_without_the_farther_city_test"] = lab(lambda x: S.side(x["H_Local"], K.LOCAL_BAR, "CONFIRMED", "F") if S.side(x["H_Local_outside_heartland"], K.LOCAL_BAR, "CONFIRMED", "F") == "CONFIRMED" else "")
        r["confirmed_without_the_equal_rivals_test"] = lab(lambda x: S.label_local(x["H_Local"], x["H_Local_outside_heartland"], x["H_Local_farther_city"], {"value": 1.0, "low": 1.0, "high": 1.0}))
        r["confirmed_on_the_main_interval_alone"] = lab(lambda x: S.side(x["H_Local"], K.LOCAL_BAR, "CONFIRMED", "F"))
        for h in ("H_Local", "H_Hometown", "H_Map"):
            v = [x[h]["value"] for x in res if x[h]["value"] is not None]
            r[h] = {"mean": round(float(np.mean(v)), 3), "sd": round(float(np.std(v)), 3), **{k: round(float(np.mean([x["verdicts"][h] == k for x in res])), 2) for k in ("CONFIRMED", "UNDETERMINED", "FALSIFIED")}}
        r["wrong_town_rate"] = round(float(np.mean([x["H_Map"]["wrong_town_rate"] for x in res])), 3)
        r["H_Local_outside"] = round(float(np.mean([x["H_Local_outside_heartland"]["value"] for x in res if x["H_Local_outside_heartland"]["value"] is not None])), 3)
        fc = [x["H_Local_farther_city"] for x in res]
        r["H_Local_farther"] = round(float(np.mean([x["value"] for x in fc if x["value"] is not None])), 3)
        rv = [x["H_Local_equal_rivals"] for x in res]
        r["H_Local_rivals"] = round(float(np.mean([x["value"] for x in rv if x["value"] is not None])), 3)
        r["rivals_banks"], r["rivals_too_few"] = round(float(np.mean([x["banks"] for x in rv])), 1), round(float(np.mean([x["value"] is None for x in rv])), 2)
        r["farther_banks"] = round(float(np.mean([x["banks"] for x in fc])), 1)
        r["banks"] = round(float(np.mean([x["H_Local"]["banks"] for x in res])), 1)
        out.append(r)
        print(json.dumps(r), flush=True)
    return out


def forward(reps=100, draws=200):
    """Real movements of June 2025 to June 2026 (offices still open, county of 2026), shuffled across cells and tied to the made-up naming by a known strength."""
    import build_registry_v0_71 as B
    mp = S.Map()
    s0 = S.shares(B.offices(2025), mp)
    ok = (s0 > 0) & (mp.share > 0)
    g = np.log(mp.share[ok] / s0[ok])
    g = np.clip(g, *np.percentile(g, [2.5, 97.5]))
    print("bank-city cells", ok.sum(), "sd of yearly log change", g.std().round(3))
    out = []
    for true in (0.0, 0.1, 0.2, 0.3, 0.4):
        lab, vals = [], []
        for i in range(reps):
            rng = np.random.default_rng([K.SEED_POWER, 99, int(true * 100), i])
            rows = draw(mp, rng, local=0.8, lead=0.8)
            y = S.counts(rows, mp)[0]
            use = (mp.share > 0) & (np.nan_to_num(y) > 0).any(1)[:, None]
            ry = S.two_way(np.nan_to_num(y), use)
            l0 = S.two_way(np.where(use, np.log(np.maximum(mp.share, 1e-9)), 0), use)
            ry = ry - (ry * l0).sum() / (l0 * l0).sum() * l0
            e = rng.choice(g, mp.share.shape)
            d = np.where(use, true * g.std() * ry / ry[use].std() + np.sqrt(1 - true ** 2) * e, 0)
            r = S.h_forward(y, mp.share, mp.share * np.exp(d), draws)
            lab.append(S.label_forward(r)); vals.append(r["value"])
        out.append({"true": true, "mean": round(float(np.mean(vals)), 3), **{k: round(lab.count(k) / reps, 2) for k in ("CONFIRMED", "UNDETERMINED", "FALSIFIED")}})
        print(out[-1], flush=True)
    return {"cells": int(ok.sum()), "sd_log_change_2025_2026": round(float(g.std()), 3), "rows": out}


if __name__ == "__main__":
    a = sys.argv[1:]
    out = K.PREREG / "power_v0_71.json"
    if len(a) == 3 and a[0] == "--part":                                       # --part 0 2 and --part 1 2, then --join 2 (the same numbers as --write)
        k, n = int(a[1]), int(a[2])
        d = {"worlds": table(only=(k, n)), "forward": forward() if k == 0 else None}
        (K.PREREG / f"power_part_{k}.json").write_text(json.dumps(d), encoding="utf-8")
    elif len(a) == 2 and a[0] == "--join":
        ps = [K.PREREG / f"power_part_{k}.json" for k in range(int(a[1]))]
        ds = [json.loads(p.read_text(encoding="utf-8")) for p in ps]
        out.write_text(json.dumps({"worlds": sorted((w for d in ds for w in d["worlds"]), key=lambda w: w["order"]), "forward": ds[0]["forward"]}, indent=1) + "\n", encoding="utf-8")
        for p in ps:
            p.unlink()
    elif a == ["--write"]:
        out.write_text(json.dumps({"worlds": table(), "forward": forward()}, indent=1) + "\n", encoding="utf-8")
    elif a == ["--quick"]:
        table(3, 100)
    else:
        sys.exit(__doc__)
