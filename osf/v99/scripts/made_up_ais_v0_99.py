#!/usr/bin/env python3
"""made_up_ais_v0_99.py -- made-up AIs answer the study's sets; the study's own rules read them. Usage: made_up_ais_v0_99.py [worlds] [--write]
All rates and gaps are invented. How much a brand moves from question to question is v0.75's (0.616 of p(1 - p) with one run), 0.70 for people's words
by a guess. A search and its twin share the need: their question effects correlate at 0.7, also a guess. No label of the study uses a random draw."""
import json
import sys

import numpy as np
from scipy import stats

import config_v0_99 as K
import rules_v0_99 as R

ALL, KP, KO, PAIR = 40, 0.70, 0.616, 0.7
lg = lambda x: 1 / (1 + np.exp(-x))      # noqa: E731
SD = {}


def base(rng):
    """40 brands, of which five are named in an average answer."""
    x = np.sort(rng.normal(0, 1.6, ALL))[::-1]
    lo, hi = -9, 9
    for _ in range(40):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if lg(x + m).sum() < 5 else (lo, m)
    return x + lo


def push(s):
    """The size of a shift, in logits, that gives two sets a gap of s."""
    if s and s not in SD:
        g = np.random.default_rng(5)
        b = np.concatenate([base(g) for _ in range(40)])
        z, lo, hi = g.normal(size=(300, len(b))), 0, 12
        for _ in range(30):
            m = (lo + hi) / 2
            p = lg(b)
            q = lg(b + m * z)
            v = (((q - p) ** 2) / 2).sum(1).mean() / ((q + p) / 2 * (1 - (q + p) / 2)).sum(1).mean()
            lo, hi = (m, hi) if v < s else (lo, m)
        SD[s] = lo
    return SD.get(s, 0)


def ask(l, u, k):
    p, c = np.clip(lg(l), .002, .998), 1 / k - 1
    return stats.beta.ppf(np.clip(stats.norm.cdf(u), 1e-9, 1 - 1e-9), (p * c)[:, None], ((1 - p) * c)[:, None])


def world(rng, kind=0.0, writer=0.0, mode="", cats=8, old=(.15, .15, .15, .15), old_only=False):
    S, near = {}, {s: [] for s in K.OLD_SETS}
    for c in range(cats):
        b = base(rng)
        w, k = push(writer) * rng.normal(size=ALL), push(kind) * rng.normal(size=ALL)
        lt, lo, lp = b, b + k, b + w      # twins are the point of departure: writer on one side, kind on the other
        if mode == "shuffled":
            lo = rng.permutation(b)
        if mode == "giants":
            lo = np.concatenate([b[:3], rng.permutation(b[3:])])
        if mode == "leader":
            lt = lo = lp = np.concatenate([b[:1] + 3, b[1:]])
        if mode == "other brands":      # three little-known brands of ours are as strong as the ten best known for shoppers' words
            i, lp = rng.choice(np.arange(22, ALL), 3, replace=False), lp.copy()
            lp[i] = rng.choice(b[:10], 3)
        z = lambda n: rng.normal(size=(ALL, n))      # noqa: E731
        u = z(K.N_PEOPLE)
        v = PAIR * u[:, :K.N_TWINS] + np.sqrt(1 - PAIR ** 2) * z(K.N_TWINS)
        P, T, O = ask(lp, u, KP), ask(lt, v, KO), ask(lo, z(24), KO)
        if mode == "same":
            P = T = O = np.repeat(lg(b)[:, None] > .2, 48, 1).astype(float)
            T, O = P[:, :24], P[:, :24]
        top = lambda x: set(np.argsort(-x, kind="stable")[:K.N_BRANDS].tolist())      # noqa: E731
        old_list = top(ask(lo, z(48), KO).mean(1))      # from other questions of our own kind
        L = sorted(old_list if old_only else old_list | {i for i in top(P.mean(1)) if P[i].any()})
        S[c] = {"people": P[L], "matched": P[L][:, :K.N_TWINS], "twins": T[L], "ours": O[L]}
        for s, g in zip(K.OLD_SETS, old):
            near[s].append(R.gap(P[L], ask(lp + push(g) * rng.normal(size=ALL), z(12), KO)[L]))
    return S, near


WORLDS = [("answers both kinds and both writers alike", {}), ("names the same few brands whatever is asked", dict(mode="same")), ("names the leader most, the rest by the question", dict(mode="leader")),
          ("a small gap (0.03), mostly by kind", dict(kind=.02, writer=.01)), ("a gap of 0.05, mostly by kind", dict(kind=.04, writer=.01)), ("a gap of 0.05, by writer only", dict(writer=.05)),
          ("a gap of 0.10, mostly by kind", dict(kind=.08, writer=.02)), ("a gap of 0.10, half and half", dict(kind=.05, writer=.05)), ("a gap as in v0.75 (0.15), mostly by kind", dict(kind=.13, writer=.02)),
          ("a gap as in v0.75 (0.15), mostly by writer", dict(kind=.02, writer=.13)), ("three famous brands always first, the rest reshuffled", dict(mode="giants")), ("brands reshuffled for our questions", dict(mode="shuffled")), ("shoppers' words bring up three brands that ours don't", dict(mode="other brands"))]
NEAR = [("four sets equally far (0.15)", (.15, .15, .15, .15)), ("one near (0.05), three far (0.15)", (.05, .15, .15, .15)), ("in steps (0.05, 0.10, 0.15, 0.20)", (.05, .10, .15, .20))]


def rows(n, cats=8, old_only=False):
    out = []
    for i, (name, kw) in enumerate(WORLDS):
        rng, got = np.random.default_rng(990 + i), []
        for _ in range(n):
            got.append(R.study(world(rng, cats=cats, old_only=old_only, **kw)[0]))
        sh = lambda k, v: round(100 * float(np.mean([g[k] == v for g in got])), 1)      # noqa: E731
        out.append({"made_up_ai": name, "order": round(float(np.mean([g["order"][0] for g in got])), 2), "move": round(100 * float(np.mean([g["move"][0] for g in got])), 1), "yes": sh("label", "YES"), "no": sh("label", "NO"), "cant_tell": sh("label", "CAN'T TELL"),
                    "kind": sh("kind_or_writer", "KIND"), "writer": sh("kind_or_writer", "WRITER")})
        print(out[-1], flush=True)
    return out


def near(n, cats=8):
    out = []
    for i, (name, old) in enumerate(NEAR):
        rng, got = np.random.default_rng(1990 + i), []
        for _ in range(n):
            got.append(R.closest(world(rng, old=old, cats=cats)[1])["label"])
        out.append({"sets": name, "named_right": round(100 * float(np.mean([g == "grid" for g in got])), 1), "named_another": round(100 * float(np.mean([g not in ("grid", "CAN'T TELL") for g in got])), 1)})
        print(out[-1], flush=True)
    return out


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x.isdigit()]
    n = int(a[0]) if a else 200
    d = {"worlds": n, "rows": rows(n), "near": near(n), "rows_with_six_categories": rows(n, 6), "rows_with_v0_80_s_24_alone": rows(n, old_only=True)}
    if "--write" in sys.argv:
        (K.DESIGN / "made_up_ais_v0_99.json").write_text(json.dumps(d, indent=1) + "\n", encoding="utf-8")
