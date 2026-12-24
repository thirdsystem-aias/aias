#!/usr/bin/env python3
"""power_v0_79.py -- made-up AIs answer the study's questions on the REAL list of 177 brands, scored by the study's own statistics.
Survey, page views, price steps and years are real. Sales, searches, chatter, press and regions are made up or set by the drafter. No AI is asked anything.
python power_v0_79.py WORLDS [--write] [--half 0|1]      (rows can be split over two processes; --join writes the file from both)"""
import json
import sys

import numpy as np
from scipy.stats import norm, rankdata

import config_v0_79 as K
import score_v0_79 as S

B = S.brands()
g, N = B["category"], K.N_BRANDS
IX = [np.where(g == c)[0] for c in K.CATEGORIES]
PRICED = np.isfinite(B["price_step"])
# chains and banks that serve a part of the country, by the drafter's knowledge; used only here
REGIONAL = {"Publix", "Safeway", "Food Lion", "Stop & Shop", "Food 4 Less", "PNC", "Citizens", "Fifth Third Bank", "Truist", "KeyBank", "Huntington", "M&T Bank", "Regions Financial Corporation", "Jack In The Box", "Dutch Bros", "Alaska Airlines", "Tractor Supply", "Cincinnati", "Northern Trust"}


def z(v):
    """Normal scores within question; an unknown value sits in the middle."""
    o = np.zeros(N)
    for i in IX:
        i = i[np.isfinite(v[i])]
        if len(i) > 1 and np.ptp(v[i]) > 0:
            r = norm.ppf((rankdata(v[i]) - .5) / len(i))
            o[i] = (r - r.mean()) / r.std()
    return o


READ = (S.group_ranks(B["views_2024"], g) + S.group_ranks(B["language_editions"], g)) / 2
Z = {"known": z(B["known"]), "liked": z(B["liked"]), "read": z(READ), "old": z(-B["since"]), "cheap": z(-B["price_step"])}
LOCAL = np.isin(B["brand"], list(REGIONAL)).astype(float)
# weights on true fame, sales, searches, chatter, press, liked, old, cheap; the rest is the made-up AI's own taste
WORLDS = {
    "random: its own taste only": {},
    "follows fame, loosely": {"fame": .5},
    "follows fame": {"fame": .7},
    "follows fame closely": {"fame": .9},
    "fame, and never names the little known": {"fame": .4, "floor": 1},
    "fame, and passes over regional names": {"fame": .6, "local": -1.0},
    "follows searches only (tied to fame 0.6)": {"srch": .8},
    "follows searches only (tied 0.8)": {"srch": .8, "tie": .8},
    "searches and fame in equal parts (tied 0.6)": {"srch": .45, "fame": .45},
    "searches and fame in equal parts (tied 0.8)": {"srch": .45, "fame": .45, "tie": .8},
    "follows fame (tied 0.8 to searches)": {"fame": .7, "tie": .8},
    "follows sales only": {"sales": .8},
    "follows sales only, cheap brands sell more": {"sales": .8, "cheapsell": .4},
    "follows web chatter only": {"chatter": .8},
    "follows premium press only": {"press": .8},
    "follows fame, survey poorer than thought (0.70)": {"fame": .8, "rel": .70},
    "fame, plus what people like, a little": {"fame": .6, "liked": .3},
    "fame, plus what people like": {"fame": .6, "liked": .5},
    "fame, and passes over cheap, a little": {"fame": .6, "cheap": -.3},
    "fame, and passes over cheap": {"fame": .6, "cheap": -.5},
    "fame, passes over cheap in shops only": {"fame": .6, "cheapshop": -.9},
    "fame, plus old, a little": {"fame": .6, "old": .3},
    "fame, plus old": {"fame": .6, "old": .5}}


def world(rng, w, sharp=3.0):
    """-> naming rate of each brand, and the noisy count of its searches"""
    e = lambda: rng.normal(size=N)      # noqa: E731
    R = w.get("rel", .92)
    fame = np.sqrt(R) * Z["known"] + np.sqrt(1 - R) * e()                      # what people truly know: the survey is a noisy sign of it
    sales = .6 * fame + .8 * e() + w.get("cheapsell", 0) * Z["cheap"]
    chatter = .75 * Z["read"] + np.sqrt(1 - .75 ** 2) * e()                    # page views are a noisy sign of chatter
    t = w.get("tie", .6)
    srch = t * fame + np.sqrt(1 - t * t) * e()
    seen = np.sqrt(.9) * srch + np.sqrt(.1) * e()
    press = np.where(PRICED, -.7 * Z["cheap"] + .7 * e(), e())
    part = {"fame": fame, "sales": sales / sales.std(), "chatter": chatter, "srch": srch, "press": press, "liked": Z["liked"], "old": Z["old"], "cheap": Z["cheap"], "cheapshop": np.where(np.isin(g, ("stores", "supermarkets")), Z["cheap"], 0), "local": LOCAL}
    u = sum(w.get(k, 0) * v for k, v in part.items())
    u = u + np.sqrt(max(1 - np.var(u), .15)) * e()
    if w.get("floor"):
        u = u - 3 * (fame < -.43)
    y = np.zeros(N)
    for c, i in zip(K.CATEGORIES, IX):
        n, k = len(i), K.ASK[c]
        base = np.concatenate([u[i], rng.normal(.2, 1, size=n + 4)])           # and brands the survey doesn't hold: private, foreign, new
        for _ in K.MODELS:
            um = base + .35 * rng.normal(size=len(base))                       # each model has its own view
            for _ in K.MAIN_QUESTIONS:
                ua = um + .25 * rng.normal(size=len(base))                     # each wording shifts it
                top = np.argpartition(-(sharp * ua + rng.gumbel(size=(K.RUNS, len(base)))), k - 1, 1)[:, :k]
                for r in top:
                    y[i[r[r < n]]] += 1
    return y / (len(K.MODELS) * len(K.MAIN_QUESTIONS) * K.RUNS), seen


def row(k, name, w, reps):
    lab, val = {t: [] for t in S.SPEC}, {t: [] for t in S.SPEC}
    keep = np.ones(N, bool)
    for i in range(reps):
        y, seen = world(np.random.default_rng([K.SEED_POWER, k, i]), w)
        b = {**B, "searched": seen, "age": -B["since"]}
        for t in S.SPEC:
            r = S.one_test(y, b, t, keep)
            lab[t].append(r["label"])
            val[t].append(r["intervals"][0][0])
    return {"world": name, **{t: {"mean": round(float(np.mean(val[t])), 2), **{x: round(100 * lab[t].count(x) / reps, 1) for x in ("CONFIRMED", "UNDETERMINED", "FALSIFIED")}} for t in S.SPEC}}


def main(reps, half=None):
    out = []
    for k, (name, w) in enumerate(WORLDS.items()):
        if half is None or k % 2 == half:
            out.append({"k": k, **row(k, name, w, reps)})
            print(name, {t: (v["mean"], v["CONFIRMED"], v["UNDETERMINED"], v["FALSIFIED"]) for t, v in out[-1].items() if t in S.SPEC}, flush=True)
    return out


def table(d):
    """The table of section 6."""
    T = list(S.SPEC)
    return "\n".join(["| Made-up AI | " + " | ".join(f"`{t}`" for t in T) + " |", "|---" * (len(T) + 1) + "|"] + [f"| {r['world']} | " + " | ".join(f"{r[t]['CONFIRMED']:.0f} / {r[t]['UNDETERMINED']:.0f} / {r[t]['FALSIFIED']:.0f}" for t in T) + " |" for r in d["rows"]])


if __name__ == "__main__":
    a = sys.argv[1:]
    n = int(a[0]) if a else 20
    h = int(a[a.index("--half") + 1]) if "--half" in a else None
    R = main(n, h)
    if "--write" in a:
        p = K.PREREG / "power_v0_79.json"
        q = p.with_suffix(".part")
        if h is not None and not q.exists():
            q.write_text(json.dumps(R))
        else:
            R = sorted(R + (json.loads(q.read_text()) if h is not None else []), key=lambda r: r["k"])
            p.write_text(json.dumps({"worlds_a_row": n, "rows": R}, indent=1) + "\n", encoding="utf-8")
            q.unlink(missing_ok=True)
