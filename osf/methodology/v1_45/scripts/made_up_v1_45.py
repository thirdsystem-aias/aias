"""made_up_v1_45.py -- power. Made-up AIs name the five brands they like most; liking = fame + model + writer + question + chance.
Writes prereg/power_v1_45.json. Opens no answer."""
import json

import numpy as np

import config_v1_45 as K
import stats_v1_45 as S

WORLDS = 400


def category(r, writer, question, fame=1.6, brands=30, model=0.5, chance=1.0, kinds=False, narrow=0.0, own=0.0):
    b = r.normal(0, fame, brands)
    mo = r.normal(0, model, (3, brands))
    out = {}
    for j, s in enumerate(K.SETS):
        w = r.normal(0, writer, brands)
        if kinds and j == 1:
            w = out["w"]                     # two sets by the same maker lean the same way
        out["w"] = w
        q = r.normal(0, question, (K.PER_SET, brands))
        if narrow and j >= 2:
            q = q * narrow                   # outside writers whose questions are all alike
        u = b + w + q[:, None, :] + mo[None] + r.gumbel(0, chance, (K.PER_SET, 3, brands))
        if own:                              # each model leans its own way on the questions of its maker (the first two sets share one)
            u[:, max(j - 1, 0), :] += r.normal(0, own, brands)
        top = np.argsort(-u, axis=2)[:, :, :5]
        y = np.zeros((K.PER_SET, 3, brands))
        np.put_along_axis(y, top, 1.0, axis=2)
        out[s] = y.mean(axis=1).T
    del out["w"]
    return out


WORLD = {"Writers don't differ (fame and chance alone)": dict(writer=0, question=0), "Writers don't differ, questions do": dict(writer=0, question=1.2),
         "Writers differ a little": dict(writer=0.35, question=1.2), "Writers differ exactly at the bar": dict(writer=0.485, question=1.2),
         "Writers differ somewhat": dict(writer=0.7, question=1.2), "Writers differ about as in the archive": dict(writer=1.0, question=1.2),
         "Writers differ far more": dict(writer=1.6, question=1.2),
         "As in the archive, two sets by one maker lean alike": dict(writer=1.0, question=1.2, kinds=True),
         "Writers don't differ, two write narrow sets": dict(writer=0, question=1.2, narrow=0.3),
         "Writers differ in 8 of 16 categories": dict(writer=1.0, question=1.2, half=True),
         "Writers don't differ, each model leans its own way on its maker's questions": dict(writer=0, question=1.2, own=1.0)}


def world(r, a):
    a, cats = dict(a), {}
    half = a.pop("half", False)
    for i, c in enumerate(K.CATEGORIES):
        b = {**a, "writer": 0} if half and i % 2 else a
        cats[c] = category(r, fame=r.uniform(0.9, 2.0), brands=int(r.integers(18, 45)), **b)
    return cats


def main(n=WORLDS):
    r, out = np.random.default_rng(1450001), {}
    for name, a in WORLD.items():
        L, z, val, ends = [], [], [], []
        for _ in range(n):
            cats = world(r, a)
            t = S.tests(cats)
            z.append(S.sizes(list(cats.values())))
            val.append([*(t[h]["value"] for h in K.NUMBERS), t["points"]["one"], t["points"]["mix12"], t["points"]["mix6"], t["brands"] / 16])
            ends.append((t["H_Writers"]["low"], t["H_Writers"]["high"]))
            L.append(t["H_Writers"]["label"])
        st, ka = np.mean(z, axis=0)
        v = np.mean(val, axis=0)
        out[name] = {"style": round(st, 3), "kappa": round(ka, 2), "value": {h: round(x, 3) for h, x in zip(K.NUMBERS, v)}, "points": [round(x, 1) for x in v[3:6]], "brands": round(v[6], 1), "interval holds the mean": round(100 * float(np.mean([a <= v[0] <= b for a, b in ends]))),
                     "H_Writers": [round(100 * np.mean(np.array(L) == x)) for x in ("CONFIRMED", "UNDETERMINED", "FALSIFIED")]}
        print(name, flush=True)
    out = json.loads(json.dumps(out, default=float))
    (K.PREREG / "power_v1_45.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
