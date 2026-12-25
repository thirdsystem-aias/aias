"""made_up_v1_47.py -- made-up AIs answer the 48 real questions of v0.80 (their traits only) and the study's own rules read them.
Writes prereg/power_v1_47.json. Usage: made_up_v1_47.py [worlds a row]

An AI gives each brand a score on each question and names the five highest: fame + the AI's own taste + what the question's traits do to the brand
+ what this question alone does to the brand + chance. All sizes are assumed; the row "like the archive" is set so that the spreads look like those of the older answers."""
import csv
import json
import sys

import numpy as np

import config_v1_47 as K
import model_v1_47 as M

BRANDS = 40
BASE = dict(fame=1.6, taste=0.7, price=1.5, need=1.2, age=0.5, own=0.9, outside=1.0, writer=0.6, use=0.0)
WORLDS = {
    "fame alone": dict(price=0, need=0, age=0, own=0, writer=0),
    "fame, and each question has its own answer": dict(price=0, need=0, age=0, own=2.0),
    "each writer moves the brands, price does nothing": dict(price=0, need=0, age=0, writer=1.5),
    "price counts only in our own wording": dict(outside=0.0),
    "price counts a third as much for other writers": dict(outside=0.33),
    "price counts half as much for other writers": dict(outside=0.5),
    "like the archive": dict(),
    "like the archive, the others' questions are about a use": dict(use=1.5),
    "price counts half as much everywhere": dict(price=0.75),
    "price counts more": dict(price=2.3),
    "price decides only what the famous get": dict(price=0.0, tier=1.5),
    "price counts, and little else": dict(price=2.0, need=0.3, age=0, own=0.1, writer=0, taste=0.1, use=0),
    "one AI of three follows the price": dict(only_one=1),
    "price counts in every second category only": dict(half=1),
    "names at random": dict(fame=0, taste=0, price=0, need=0, age=0, own=0, writer=0),
}


def load():
    R = list(csv.DictReader((K.PREREG / "traits_v1_47.csv").read_text(encoding="utf-8").splitlines()))
    return {c: [(r["set"], [float(r[t]) for t in K.TRAITS]) for r in R if r["category"] == c] for c in dict.fromkeys(r["category"] for r in R)}


def answers(qs, w, rng):
    """-> x, y, z, t of one category"""
    sets, X = np.array([s for s, _ in qs]), np.array([v for _, v in qs])
    out = ~np.isin(sets, K.OURS)
    fame = rng.normal(0, 1, BRANDS)
    cheap = rng.normal(0, 1, BRANDS)                                             # who gains when money is tight loses when money is no matter, mostly
    price = np.stack([cheap, -0.7 * cheap + 0.7 * rng.normal(0, 1, BRANDS)]) * w["price"]
    if w.get("tier"):
        price = np.stack([-fame, fame]) * w["tier"] * 0.5
    rest = np.concatenate([rng.normal(0, w["need"], (3, BRANDS)), rng.normal(0, w["age"], (1, BRANDS))])
    pull = np.where(out[:, None], w["outside"], 1.0)
    pp, rr = X[:, :2] @ price * pull, X[:, 2:] @ rest
    u = w["fame"] * fame + rr + rng.normal(0, w["own"], (len(qs), BRANDS)) + np.where(out[:, None], rng.normal(0, w["use"], (len(qs), BRANDS)), 0)
    for s in set(sets):
        u += np.where((sets == s)[:, None], rng.normal(0, w["writer"], BRANDS), 0)
    y = np.zeros((len(qs), BRANDS))
    for m in range(3):
        v = u + (pp if not w.get("only_one") or m == 0 else 0) + rng.normal(0, w["taste"], BRANDS) + rng.gumbel(0, 0.5, u.shape)
        y += v >= np.sort(v, 1)[:, [-5]]
    y /= 3
    return X[~out], y[~out], X[out], y[out]


def main(n):
    D, res = load(), {}
    print("%-58s %-17s %-17s %-17s  misses: model average category same kind | cut | inside | needed" % ("", "same price", "model adds", "margin holds"))
    for i, (name, ch) in enumerate(WORLDS.items()):
        w, V, rng = BASE | ch, [], np.random.default_rng([1470002, i])
        for _ in range(n):
            V.append(M.verdicts({c: M.category(*answers(q, w | (dict(price=0) if w.get("half") and j % 2 else {}), rng)) for j, (c, q) in enumerate(D.items())}))
        share = {h: [round(100 * float(np.mean([v[h] == s for v in V])), 1) for s in ("CONFIRMED", "UNDETERMINED", "FALSIFIED")] for h in ("H_Same_Price", "H_Model_Adds", "H_Margin")}
        ms = {k: round(float(np.mean([v["miss_points"][k] for v in V])), 1) for k in V[0]["miss_points"]}
        res[name] = share | {"miss_points": ms, "cut": round(float(np.mean([v["cut_against"]["same_kind, against average"]["value"] for v in V])), 3), "inside": round(float(np.mean([v["inside_margin"]["value"] for v in V])), 3),
                             "needed": round(float(np.mean([v["needed_for_90_points"] for v in V])), 1)}
        mean = float(np.mean([v["cut_against"]["same_kind, against average"]["value"] for v in V]))
        res[name]["interval_holds_the_mean_cut"] = round(100 * float(np.mean([v["cut_against"]["same_kind, against average"]["low"] <= mean <= v["cut_against"]["same_kind, against average"]["high"] for v in V])), 1)
        r = res[name]
        print("%-58s %-17s %-17s %-17s  %s | %.2f | %.2f | %.0f | %.0f" % (name, *["/".join("%.0f" % a for a in share[h]) for h in share], " ".join("%.1f" % a for a in ms.values()), r["cut"], r["inside"], r["needed"], r["interval_holds_the_mean_cut"]), flush=True)
    (K.PREREG / "power_v1_47.json").write_text(json.dumps({"worlds_a_row": n, "order": "CONFIRMED, UNDETERMINED, FALSIFIED, in %", "rows": res}, indent=1) + "\n")


if __name__ == "__main__":
    main(int(sys.argv[1]) if sys.argv[1:] else 200)
