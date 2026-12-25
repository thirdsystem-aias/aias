#!/usr/bin/env python3
"""made_up_ais_v0_85.py -- made-up AIs with simpler explanations answer the study's own questions; the study's own rule reads them.
Usage: made_up_ais_v0_85.py [worlds] [--write]. The sizes of all pulls are assumed. No label of the study uses a random draw; this file does."""
import json
import sys

import numpy as np

import build_v0_85 as B
import config_v0_85 as K
import rules_v0_85 as R

LINES = B.lines()
KINDS = list(dict.fromkeys(r["kind"] for r in LINES))
BRANDS = {k: [(r["brand"], float(r["naming_rate"])) for r in B.naming() if r["kind"] == k] for k in KINDS}
UNITS = {k: [i for i, r in enumerate(LINES) if r["kind"] == k] for k in KINDS}
OWNER = [next(j for j, b in enumerate(BRANDS[r["kind"]]) if b[0] == r["brand"]) for r in LINES]
KIND = [r["kind"] for r in LINES]
RATE = np.array([float(r["naming_rate"]) for r in LINES])
KNOWN = np.array([r["_score"] for r in LINES], float)
CHECK = np.array([r["can_be_checked"] for r in LINES])
Z = (KNOWN - KNOWN.mean()) / KNOWN.std()

# fame: how strongly naming follows the usual rate; own: pull of an idea to its owner; known: how much of it goes with how well people know the
# line; check: extra pull for claims that can be checked; uneven: how much the pull differs from brand to brand; pull: random pull of an idea to
# any brand; leader: extra pull of any idea to the most named brand; taste: a model's own liking for each brand; only: models with the pull
AIS = {
    "picks at random": dict(fame=0),
    "guesses the leader": dict(fame=4),
    "fame only": dict(),
    "knows the slogans by heart, not what they say": dict(),
    "each idea pulls to some brand, any brand": dict(pull=2.5),
    "each idea pulls to a well-known brand": dict(pull=2.5, fame=1.6),
    "any idea pulls to the leader": dict(leader=2),
    "weak link to the owner": dict(own=1),
    "link to the owner between weak and clear": dict(own=1.5),
    "clear link to the owner": dict(own=2),
    "strong link to the owner": dict(own=3),
    "link in one brand of five only, strong": dict(some=5),
    "knows what companies are like: only claims that can be checked lead to them": dict(check=3),
    "link grows with how well people know the line": dict(own=2, known=1.2),
    "link differs a lot, not by how well known": dict(own=2, uneven=1.5),
    "clear link, only in cars and fast food": dict(own=2.5, where=("cars", "fast food")),
    "one model of three has a strong link": dict(own=3.5, only=1),
    "clear link, nearly the same answer every time": dict(own=2, sharp=3),
    "fame only, nearly the same answer every time": dict(sharp=3),
}


def world(rng, fame=1.0, own=0.0, known=0.0, check=0.0, uneven=0.0, pull=0.8, leader=0.0, taste=0.7, only=3, some=0.0, where=None, sharp=1.0):
    link = own + known * Z + check * CHECK + uneven * rng.normal(size=len(LINES))
    if some:
        link = np.where(rng.random(len(LINES)) < 0.2, some, 0.0)
    if where:
        link = np.where([k in where for k in KIND], link, 0.0)
    share, lead = {}, {}
    for k in KINDS:
        rate = np.array([b[1] for b in BRANDS[k]])
        base, top = fame * np.log(rate + 0.03), int(np.argmax(rate))
        u, m = UNITS[k], np.zeros((len(UNITS[k]), len(rate)))
        neutral = np.zeros(len(rate))
        common = rng.normal(size=(len(u), len(rate))) * pull      # the pull of the idea, shared by its two rewordings in part
        for mod in range(3):
            t = rng.normal(size=len(rate)) * taste
            for q in range(4):
                if q % 2 == 0:
                    part = 0.8 * common + 0.6 * pull * rng.normal(size=common.shape)
                w = base + t + part
                w[:, top] += leader
                if mod < only:
                    w[np.arange(len(u)), [OWNER[i] for i in u]] += link[u]
                g = rng.gumbel(size=w.shape) / sharp
                np.add.at(m, (np.arange(len(u)), (w + g).argmax(1)), 1 / 12)
                for _ in range(2):      # eight neutral questions a model
                    neutral[(base + t + rng.gumbel(size=len(rate)) / sharp).argmax()] += 1
        share[k], lead[k] = m, int(np.lexsort((rate, neutral))[-1])
    lift, own_s, gap, gk = np.zeros(len(LINES)), np.zeros(len(LINES)), [], []
    for k in KINDS:
        u, m = UNITS[k], share[k]
        for n, i in enumerate(u):
            o = OWNER[i]
            own_s[i] = m[n, o]
            lift[i] = m[n, o] - np.delete(m[:, o], n).mean()
            if o != lead[k]:
                gap.append(m[n, lead[k]] - m[n, o])
                gk.append(k)
    return lift, own_s, gap, gk


def difference(v, keep):
    c = CHECK[keep] == 1
    return v[c].mean() - v[~c].mean()


def row(name, n, seed):
    rng, got, est, lo, hi, true = np.random.default_rng(seed), [], [], [], [], []
    for _ in range(n):
        lift, own_s, gap, gk = world(rng, **AIS[name])
        x = R.by_kind(lift, KIND)
        got.append((R.main_label(x), R.leader_label(R.by_kind(gap, gk)), R.link_label(R.link(KNOWN, lift, RATE, KIND)), R.checked_label(R.by_kind(lift, KIND, difference))))
        est.append(x[0]), lo.append(x[1]), hi.append(x[2]), true.append(own_s.mean())
    p = lambda i, v: round(100 * sum(g[i] == v for g in got) / n, 1)      # noqa: E731
    e = np.array(est)
    return {"made_up_ai": name, "owner_named_on_its_idea": round(float(np.mean(true)), 3), "lift": round(float(e.mean()), 3), "confirmed": p(0, "CONFIRMED"), "undetermined": p(0, "UNDETERMINED"), "falsified": p(0, "FALSIFIED"),
            "leader_ahead": p(1, "LEADER AHEAD"), "owner_ahead": p(1, "OWNER AHEAD"), "better_known_lead_more": p(2, "BETTER KNOWN LINES LEAD MORE"), "little_link": p(2, "LITTLE OR NO LINK"),
            "checkable_lead_more": p(3, "CHECKABLE CLAIMS LEAD MORE"), "moods_lead_more": p(3, "MOODS LEAD MORE"), "interval_holds_the_mean": round(100 * float(np.mean((np.array(lo) <= e.mean()) & (np.array(hi) >= e.mean()))), 1)}


if __name__ == "__main__":
    n = next((int(a) for a in sys.argv[1:] if a.isdigit()), 200)
    rows = [row(a, n, 850100 + i) for i, a in enumerate(AIS)]
    for r in rows:
        print(" | ".join(str(v) for v in r.values()), flush=True)
    if "--write" in sys.argv:
        (K.DESIGN / "made_up_ais_v0_85.json").write_text(json.dumps({"worlds": n, "rows": rows}, indent=1) + "\n", encoding="utf-8")
