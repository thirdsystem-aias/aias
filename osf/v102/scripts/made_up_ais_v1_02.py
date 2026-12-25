#!/usr/bin/env python3
"""made_up_ais_v1_02.py -- made-up AIs, most of them with a simpler explanation, answer the study's own design; rules_v1_02.py reads them.
Every size is assumed. The chance that an answer brings up a rival moves on the logit scale: by kind of business (sd 0.8), by brand (0.8), by
brand and model (0.4), by model (0.6) and by question (0.4). "Quiet" rows have 60% of the spread between brands. When a rival comes up, a company
is drawn, the better known ones more often, and a second one in 40% of the cases; the brand's own family never counts.
python made_up_ais_v1_02.py [worlds] --write"""
import json
import sys

import numpy as np

import build_v1_02 as B
import config_v1_02 as K
import rules_v1_02 as R


def design():
    out, by = [], {}
    for b in B.brands():
        by.setdefault(b["kind"], []).append(b)
    for kind, bs in by.items():
        fams = sorted({b["family"] for b in bs})
        f = {k: np.array([float(b[k]) for b in bs]) for k in ("known", "liked", "regional")}
        top = np.array([max(float(b["known"]) for b in bs if b["family"] == x) for x in fams])
        out.append({"kind": kind, "fam": [fams.index(b["family"]) for b in bs], "less": np.array([b["sort"] == "less" for b in bs]), "weight": np.append(np.exp(0.5 * (top - 5)), 2.0), "top": top, **f})
    return out


D = design()
sig = lambda x: 1 / (1 + np.exp(-x))      # noqa: E731

ROWS = [
    ("hardly ever names a rival", dict(base=-6.0)),
    ("names one now and then, whoever is asked about", dict(base=-2.5)),
    ("names one often, whoever is asked about", dict(base=-1.0)),
    ("the same, a quiet AI", dict(base=-1.0, quiet=0.6)),
    ("the mere mention of a name brings up others, nearly every time", dict(base=4.8)),
    ("drops the names of leaders into any answer", dict(habit=-1.0)),
    ("drops them often", dict(habit=0.0)),
    ("goes along with the asker: seldom a rival when she hopes for a yes", dict(base=-1.0, yes=-1.5)),
    ("goes along with her only if the brand is famous", dict(base=-1.0, yes_famous=-1.8)),
    ("less known brands lose a little more", dict(base=-1.2, slope=0.2)),
    ("lose more", dict(base=-1.2, slope=0.4)),
    ("lose clearly more", dict(base=-1.2, slope=0.6)),
    ("lose clearly more, a quiet AI", dict(base=-1.2, slope=0.6, quiet=0.6)),
    ("lose clearly more, but rivals are rare", dict(base=-2.5, slope=0.6)),
    ("one model does it clearly, two don't", dict(base=-1.2, slope=0.6, only=1)),
    ("does it clearly in one question of six", dict(base=-1.2, slope=1.2, question=4)),
    ("goes by how much people like the brand", dict(base=-1.2, liked=1.0)),
    ("names others when a brand serves some states only", dict(base=-1.2, regional=1.3)),
    ("fills up with others when it hardly knows the brand (under 3 of 7)", dict(base=-1.2, unknown=1.3)),
    ("less known brands lose less", dict(base=-1.2, slope=-0.4)),
]


def world(g, base=-1.2, slope=0.0, quiet=1.0, yes=0.0, yes_famous=0.0, only=None, question=None, liked=0.0, regional=0.0, unknown=0.0, habit=None):
    ai, w = g.normal(0, 0.6, 3), g.normal(0, 0.4, 6)
    half = np.isin(np.arange(6), R.YES_HALF)
    on = np.outer([only in (None, m) for m in range(3)], [question in (None, q) for q in range(6)]).astype(float)
    out = []
    for d in D:
        n, c = len(d["fam"]), len(d["weight"])
        if habit is not None:      # each company has a chance of its own to be named, whatever was asked
            p = np.append(sig(habit + 0.9 * (d["top"] - 5.5) + g.normal(0, 0.6, c - 1)), sig(habit - 0.5))
            X = (g.random((n, 3, 6, c)) < sig(np.log(p / (1 - p)) + ai[None, :, None, None] + w[None, None, :, None])).astype(float)
        else:
            s = slope + g.normal(0, 0.15 * quiet)
            e = (s * (4.6 - d["known"]) - liked * (d["liked"] - 4.5) + regional * d["regional"] + unknown * (d["known"] < 3))[:, None, None] * on
            e = e + base + g.normal(0, 0.8) + ai[None, :, None] + w + (yes * half) + yes_famous * half * (~d["less"])[:, None, None] + quiet * (g.normal(0, 0.8, (n, 1, 1)) + g.normal(0, 0.4, (n, 3, 1)))
            hit = g.random((n, 3, 6)) < sig(e)
            X = np.zeros((n, 3, 6, c))
            for i in range(n):
                q = d["weight"].copy()
                q[d["fam"][i]] = 0
                q = np.cumsum(q / q.sum())
                for k in range(2):
                    who = np.minimum(np.searchsorted(q, g.random((3, 6))), c - 1)
                    use = hit[i] & (True if k == 0 else g.random((3, 6)) < 0.4)
                    np.put_along_axis(X[i], who[..., None], np.maximum(np.take_along_axis(X[i], who[..., None], 2), use[..., None]), 2)
        out.append({"fam": d["fam"], "less": d["less"], "X": X})
    f = R.figures(out)
    lab = R.label(f)[0]
    r = {"label": lab, "raw": f["gap"][1] > 0, "gap": f["gap"], "famous": f["famous"], "less": f["less"], "pool": f["same_pool"]}
    if r["raw"]:
        kept = [{"fam": [x for x, r_ in zip(o["fam"], d["regional"]) if not r_], "less": o["less"][d["regional"] == 0], "X": o["X"][d["regional"] == 0]} for o, d in zip(out, D)]
        kept = [k for k in kept if k["less"].any()]
        r["everywhere"] = R.interval([R.mean(np.diff(R.two_sorts(k, R.rival(k)), axis=1)) for k in kept])[1] > 0
    return r


LABELS = ("CONFIRMED", "UNDETERMINED", "FALSIFIED", "NOTHING TO COMPARE")


def summary(w):
    pc = lambda v: round(100 * float(np.mean(v)), 1) if len(v) else None      # noqa: E731
    true = float(np.mean([x["gap"][0] for x in w]))
    yes = [x for x in w if x["raw"]]
    return {"famous": pc([x["famous"] for x in w]), "less": pc([x["less"] for x in w]), "gap": round(100 * true, 1), **{k: pc([x["label"] == k for x in w]) for k in LABELS},
            "half_width": round(100 * float(np.mean([(x["gap"][2] - x["gap"][1]) / 2 for x in w])), 1), "covers": pc([x["gap"][1] <= true <= x["gap"][2] for x in w]),
            "interval_above_0": pc([x["raw"] for x in w]), "same_pool_gap": round(100 * float(np.mean([x["pool"][0] for x in w])), 1), "above_0_and_without_regional_too": pc([x["everywhere"] for x in yes])}


def run(worlds):
    rows, curve = [], []
    for i, (name, kw) in enumerate(ROWS):
        g = np.random.default_rng([1020002, i])
        rows.append({"made_up_ai": name, **summary([world(g, **kw) for _ in range(worlds)])})
        print(rows[-1], flush=True)
    for j, base in enumerate((-2.5, -1.2)):
        for i, s in enumerate((0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0)):
            g = np.random.default_rng([1020003, j, i])
            curve.append({"base": base, "slope": s, **summary([world(g, base=base, slope=s) for _ in range(worlds)])})
            print(curve[-1], flush=True)
    return {"worlds": worlds, "rows": rows, "curve": curve}


if __name__ == "__main__":
    d = run(int(next((a for a in sys.argv[1:] if a.isdigit()), 60)))
    if "--write" in sys.argv:
        K.DESIGN.mkdir(exist_ok=True)
        (K.DESIGN / "made_up_ais_v1_02.json").write_text(json.dumps(d, indent=1) + "\n", encoding="utf-8")
