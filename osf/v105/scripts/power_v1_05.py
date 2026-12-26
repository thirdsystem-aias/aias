"""power_v1_05.py -- made-up AIs that name five of 40 brands a question, in the 16 categories of v0.80 with the kinds of its questions, through the study's own functions.
Opens no answer.

An AI names the five brands with the highest: fame + what this question asks for (the same for the three AIs) + luck. By line, more is added:
special   questions with a special need ask for something more, and each for something else
writer    the two outside writers' questions pull toward brands of their own, whatever they ask
money     questions about money, with or without a special need, pull toward cheap brands
The truth of a line is the average over its studies; "covered" is how often the 95% interval holds it."""
import csv
import json
import sys
from collections import Counter

import numpy as np

import config_v1_05 as K
import door_v1_05 as D

BASE = {"fame": 1.5, "need": 0.4, "luck": 0.4, "special": 0, "writer": 0, "money": 0, "narrow": 0, "some": 1, "spread": 0}
WORLDS = [
    ("Only fame and luck", {}),
    ("Only fame, more luck", {"luck": 1.0}),
    ("Only fame, much more luck", {"luck": 2.0}),
    ("Every question asks for something of its own, the everyday ones too", {"need": 1.5}),
    ("Names at random", {"fame": 0, "need": 0}),
    ("One AI keeps to the famous, no needs", {"narrow": 1}),
    ("Only money moves the names", {"money": 1.5}),
    ("Only the writers differ, a little", {"writer": 1.0}),
    ("Only the writers differ, a lot", {"writer": 2.5}),
    ("Only the writers differ, enormously", {"writer": 4.0}),
    ("The writers differ a lot, and special needs are weak", {"writer": 2.5, "special": 0.7}),
    ("The writers differ a lot, and special needs are strong", {"writer": 2.5, "special": 2.5}),
    ("Special needs, weak", {"special": 0.7}),
    ("Special needs, weak to middling", {"special": 1.0}),
    ("Special needs, middling", {"special": 1.4}),
    ("Special needs, middling to strong", {"special": 1.8}),
    ("Special needs, strong", {"special": 2.5}),
    ("Special needs, very strong", {"special": 3.5}),
    ("Special needs, strong, and more luck", {"special": 2.5, "luck": 1.0}),
    ("Special needs, strong, and the writers differ a little", {"special": 2.5, "writer": 1.0}),
    ("Special needs, strong, and money moves the names", {"special": 2.5, "money": 1.5}),
    ("Special needs, strong on average, very unlike by category", {"special": 2.5, "spread": 1}),
    ("Special needs, very strong, in half of the categories", {"special": 3.5, "some": 2}),
    ("Special needs, very strong, in one category of four", {"special": 3.5, "some": 4})]
BRANDS = 40


def shape():
    """{category: [(kind, set)]} of the questions that the tests use, and which of them speak of money"""
    out = {}
    for r in csv.DictReader(open(K.KINDS, encoding="utf-8")):
        if r["kind"] in (K.EVERYDAY, K.SPECIAL, K.MONEY, K.OTHER):
            out.setdefault(r["category"], []).append((r["kind"], r["set"]))
    return out


def category(rng, qs, c=0, **w):
    w = {**BASE, **w}
    kinds, n = [k for k, _ in qs], len(qs)
    S, out = np.array([k == K.SPECIAL for k in kinds]), np.array([s != "claude" for _, s in qs])
    M = np.array([k == K.MONEY for k in kinds]) | (S & (rng.random(n) < 0.35))         # about a third of the special ones name a price too
    size = w["special"] * (c % w["some"] == 0) * (rng.uniform(0, 2) if w["spread"] else 1)
    f = rng.normal(0, 1, BRANDS) * w["fame"]
    own = {s: rng.normal(0, w["writer"], BRANDS) for s in ("openai", "google")}
    x = f[:, None] + rng.normal(0, w["need"], (BRANDS, n)) + rng.normal(0, 1, (BRANDS, n)) * size * S + np.outer(rng.normal(0, w["money"], BRANDS), M)
    x += np.stack([own[s] if o else np.zeros(BRANDS) for (_, s), o in zip(qs, out)], axis=1)
    x = np.repeat(x[:, :, None], 3, axis=2)
    x[:, :, 0] += w["narrow"] * f[:, None]
    x += rng.gumbel(0, w["luck"], x.shape)
    y = np.zeros(x.shape)
    np.put_along_axis(y, np.argsort(-x, axis=0)[:K.PLACES], 1, axis=0)
    return y, kinds


def main(n):
    qs, out = shape(), []
    for i, (name, w) in enumerate(WORLDS):
        rng, words, got, E, S, W = np.random.default_rng(1050001 + i), Counter(), [], [], [], []
        for _ in range(n):
            r, Z = D.study({c: category(rng, q, j, **w) for j, (c, q) in enumerate(qs.items())})
            words[r["word"]] += 1
            words["mark"] += r["may_be_the_writer"]
            got.append((r["door"], r["low"], r["high"]))
            E.append(np.mean([z["everyday"] for z in Z.values()]))
            S.append(np.mean([z["special"] for z in Z.values()]))
            W.append(r["same_writers"]["mean"])
        true = float(np.mean([g[0] for g in got]))
        out.append({"world": name, "everyday": round(float(np.mean(E)), 2), "special": round(float(np.mean(S)), 2), "door": round(true, 2), "same_writers": round(float(np.mean(W)), 2),
                    **{k: round(100 * words[k] / n) for k in ("THE DOOR OPENS", "CAN'T TELL", "THE DOOR STAYS NARROW")}, "blocked_may_be_the_writer": round(100 * words["mark"] / n),
                    "covered": round(100 * np.mean([lo <= true <= hi for _, lo, hi in got])), "half_width": round(float(np.mean([hi - m for m, _, hi in got])), 2)})
        print(*out[-1].values(), sep=" | ", flush=True)
    if n >= 200:
        (K.PREREG / "power_v1_05.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 200)
