#!/usr/bin/env python3
"""gate_worlds_v0_79.py -- the gate on made-up search numbers: how often it says GO when familiarity and searches are tied 0.5 to 0.95.
The whole path runs: volumes, Google's 0 to 100 scale, bundles, joins, three pulls, the rules. No request is sent.
python gate_worlds_v0_79.py WORLDS [--write]"""
import contextlib
import io
import json
import sys
import tempfile
from pathlib import Path

import numpy as np
from scipy.stats import norm, rankdata, spearmanr

import config_v0_79 as K
import score_v0_79 as S
import searches_v0_79 as G


def normal(v, g):
    o = np.zeros(len(v))
    for c in dict.fromkeys(g):
        m = g == c
        r = norm.ppf((rankdata(v[m]) - .5) / m.sum())
        o[m] = (r - r.mean()) / r.std()
    return o


def world(seed, tie, spread=1.4, noise=0.15, fail=0):
    """Volumes tied to true familiarity at `tie`; the survey is a 0.92-reliable sign of it. -> the gate's file and the match of the order found with the true one."""
    rng, B = np.random.default_rng([K.SEED_POWER, 5, seed]), S.brands()
    g, U = B["category"], {u["brand"]: u for u in G.units()}
    fame = np.sqrt(.92) * normal(B["known"], g) + np.sqrt(.08) * rng.normal(size=len(g))
    x = tie * fame + np.sqrt(1 - tie ** 2) * rng.normal(size=len(g))
    v = np.exp(spread * x + rng.normal(0, 1, len(K.CATEGORIES))[[K.CATEGORIES.index(c) for c in g]])
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / "net").mkdir()
        vol = {U[b]["term"]: float(a) for b, a in zip(B["brand"], v)}
        (d / "net/sim.json").write_text(json.dumps({"volume": vol, "noise": noise, "seed": seed}))
        run = lambda *c: G.main([*c, "--mock", str(d / "net"), "--data", str(d / "data"), "--sleep", "0"])      # noqa: E731
        with contextlib.redirect_stdout(io.StringIO()):
            assert run("size", "--now", "2027-01-04T12:00:00+00:00") == 0
            for n in range(1, K.PULLS + 1):
                assert run("pull", "--n", str(n), "--now", f"2027-01-0{4 + n}T12:00:00+00:00") == 0
            run("gate", "--now", "2027-01-08T12:00:00+00:00")
        r = json.loads((d / "data/v79_gate.json").read_text())
        s = {x["brand"]: x["searched"] for x in __import__("csv").DictReader(open(d / "data/v79_searched.csv", encoding="utf-8"))}
    got = np.array([float(s[b]) if s[b] else np.nan for b in B["brand"]])
    m = np.isfinite(got)
    r["order"] = float(np.mean([spearmanr(got[m & (g == c)], v[m & (g == c)])[0] for c in K.CATEGORIES]))
    return r


def main(n, write=False):
    out = {"worlds_a_row": n, "rows": []}
    for name, kw in [(f"tied {t}", {"tie": t}) for t in (.5, .6, .7, .75, .8, .85, .9, .95)] + [("tied 0.7, noisy counts (0.4)", {"tie": .7, "noise": .4}), ("tied 0.7, sizes far apart (2.5)", {"tie": .7, "spread": 2.5})]:
        R = [world(i, **kw) for i in range(n)]
        mean = lambda k: round(float(np.mean([k(r) for r in R])), 3)      # noqa: E731
        d = {"world": name, "GO": mean(lambda r: r["result"] == "GO"), "too_close": mean(lambda r: r["result"].endswith("APART")), "not_steady": mean(lambda r: r["result"].endswith("STEADY")), "too_few": mean(lambda r: r["result"].endswith("TERMS")),
             "corrected_link": mean(lambda r: (r.get("corrected") or [np.nan])[0]), "agreement": mean(lambda r: r["agreement_of_the_pulls"]), "order_found_against_true": mean(lambda r: r["order"]), "requests": mean(lambda r: r["requests"]), "most_requests": max(r["requests"] for r in R)}
        out["rows"].append(d)
        print(d, flush=True)
    if write:
        (K.PREREG / "gate_worlds_v0_79.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 5, "--write" in sys.argv)
