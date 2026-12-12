#!/usr/bin/env python3
"""world_v1_34.py -- AIAS(TM) v1.34: synthetic worlds for the dry run and the tests (pre-registration section 9.5).

A world is a pair of synthetic raw-record sets (t5 for Stage 0, t6 for Stage 1) on the real design (the 112 v1.13 units with their
D_b status, five categories of six questions, three runs, two models of the Anthropic and OpenAI providers plus a Google model),
written as the raw records the scorer reads, so that the whole path (provider filter, source parsing, classes, G*_cite, per-model
counts, the gates) runs on them. No answer text, source record or statistic of any real wave is read. Google records carry a
search field that RAISES when read: a world that completes has zero reads of Google source fields. No network, no key, no model.

The comparators P and C* and the Coverage map are synthetic maps written beside the records (the brand-table path is exercised
by the tests on the archived data, not here).
"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score_v1_34 as SC  # noqa: E402

A = SC.A
SUBS = A.SUBSTRATES
FABLE, GPT6, ARGON = "claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"
CARBON, GPT62 = "gemini-4-carbon", "gpt-6.2-astra"
PROVIDER = {FABLE: "anthropic", GPT6: "openai", GPT62: "openai", ARGON: "google", CARBON: "google"}
QUESTIONS_PER_SUB, RUNS = 6, (1, 2, 3)


class GoogleRecord(dict):
    """A Google record: any read of its search field is a failure of the study's rule (section 3.3)."""
    reads = 0

    def get(self, k, d=None):
        if k == "search":
            GoogleRecord.reads += 1
            raise AssertionError("a Google source field was read")
        return super().get(k, d)

    def __getitem__(self, k):
        if k == "search":
            GoogleRecord.reads += 1
            raise AssertionError("a Google source field was read")
        return super().__getitem__(k)


BASE = dict(rho_gp=0.0, rho_gc=0.0, retest=0.98, pop_a=-1.5, pop_b=1.0, share=0.93, own_center=-1.7, own_slope=2.4,
            own_cap=1.0, clump=False, models5=(FABLE, GPT6), models6=(FABLE, GPT6), google5=ARGON, google6=ARGON,
            share6={}, arm=False, cov_rho=0.0, n_cov=60, pop_a6=None, boost_top=0.0)


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))


def _urls(rng, own_urls, n_other):
    others = [f"https://www.src{int(rng.integers(0, 600))}.example/a{int(rng.integers(0, 9))}" for _ in range(n_other)]
    return others + own_urls


def gen_records(rng, units, keys, idx, pi, q, models, google, share, wave, clump_mult=None, truncate_run3=None):
    """Raw records and coded Phase B rows of one wave. truncate_run3: keep only this many run-3 calls per model."""
    recs, coded, arm_recs, arm_coded = [], [], [], []
    by_sub = {s: [k for k in keys if k[0] == s] for s in SUBS}
    for model in tuple(models) + (google,):
        for run in RUNS:
            n_in_run = 0
            for s in SUBS:
                for j in range(QUESTIONS_PER_SUB):
                    n_in_run += 1
                    cid = f"{wave}|{s}|Q{j}|{model}|S1|{run}"
                    base = {"call_id": cid, "substrate": s, "phase": "B", "probe_id": f"Q{j}", "model_requested": model,
                            "provider": PROVIDER[model], "served_model": model, "condition": "S1", "run": run,
                            "text": "synthetic answer", "status": "ok", "error": None}
                    if PROVIDER[model] == "google":
                        recs.append(GoogleRecord(dict(base, search={"sources": [{"url": "https://never.example/x"}],
                                                                       "citations": [{"url": "https://never.example/x"}]})))
                        continue
                    named = [k for k in by_sub[s] if rng.random() < pi[idx[k]]]
                    grounded = rng.random() < share.get(model, share.get("default", 0.93))
                    own, extra = [], []
                    if grounded:
                        for k in named:
                            if units[k]["status"] != "RESOLVED":
                                continue
                            p = q[idx[k]]
                            if clump_mult is not None:
                                p = min(p * clump_mult[(idx[k], run)], 1.0)
                            d = sorted(units[k]["domains"])[0]
                            if rng.random() < p:
                                own.append(f"https://www.{d}/p{int(rng.integers(0, 9))}")
                            elif rng.random() < 0.08:                  # retrieved but not cited
                                extra.append(f"https://www.{d}/r{int(rng.integers(0, 9))}")
                        cited = _urls(rng, own, 1 + int(rng.poisson(1.5)))
                        retrieved = cited + extra + [f"https://www.src{int(rng.integers(0, 600))}.example/z"]
                    else:
                        cited, retrieved = [], []
                    rec = dict(base, search={"sources": [{"url": u, "title": None} for u in retrieved],
                                             "citations": [{"url": u, "title": None} for u in cited]})
                    rows = [{"call_id": cid, "substrate": A.CODER_SUB[s], "brand": units[k]["coder_key"], "mentioned": 1,
                             "condition": "S1", "model": model, "run": run} for k in named]
                    to_arm = truncate_run3 is not None and run == 3 and n_in_run > truncate_run3
                    (arm_recs if to_arm else recs).append(rec)
                    (arm_coded if to_arm else coded).extend(rows)
    return recs, coded, arm_recs, arm_coded


def make_world(units, seed, **kw):
    """Returns (inp, meta): inp as evaluate() reads it; meta has the Stage 0 file content and the world's parameters."""
    cfg = dict(BASE, **kw)
    rng = np.random.default_rng(seed)
    keys = sorted(units)
    idx = {k: i for i, k in enumerate(keys)}
    n = len(keys)
    zP, zC, e, e2 = (rng.normal(size=n) for _ in range(4))
    pi5 = sigmoid(cfg["pop_a"] + cfg["pop_b"] * zP + 0.5 * rng.normal(size=n))
    pi6 = sigmoid((cfg["pop_a"] if cfg["pop_a6"] is None else cfg["pop_a6"]) + cfg["pop_b"] * zP + 0.5 * rng.normal(size=n))
    r = cfg["retest"]
    u5, u6 = e, r * e + math.sqrt(1 - r * r) * e2
    rest = math.sqrt(max(0.0, 1 - cfg["rho_gp"] ** 2 - cfg["rho_gc"] ** 2))

    def lat(u):
        return cfg["rho_gp"] * zP + cfg["rho_gc"] * zC + rest * u
    boost = np.zeros(n)
    if cfg["boost_top"]:                                   # a stable minority of units with real own-site citation
        boost[np.argsort(-e)[:int(round(cfg["boost_top"] * n))]] = 9.0
    q5 = cfg["own_cap"] * sigmoid(cfg["own_center"] + cfg["own_slope"] * lat(u5) + boost)
    q6 = cfg["own_cap"] * sigmoid(cfg["own_center"] + cfg["own_slope"] * lat(u6) + boost)
    clump_mult = None
    if cfg["clump"]:
        perm = [rng.permutation([2.0, 1.0, 0.0]) for _ in range(n)]
        clump_mult = {(i, run): float(perm[i][run - 1]) for i in range(n) for run in RUNS}
    share5 = {"default": cfg["share"]}
    share6 = dict(share5, **cfg["share6"])
    r5, c5, _, _ = gen_records(rng, units, keys, idx, pi5, q5, cfg["models5"], cfg["google5"], share5, "t5")
    r6, c6, ra, ca = gen_records(rng, units, keys, idx, pi6, q6, cfg["models6"], cfg["google6"], share6, "t6", clump_mult,
                                 truncate_run3=24 if cfg["arm"] else None)
    classes = A.load_classes()
    w5, counts5, _ = SC.t5_values(r5, c5, units, classes)
    P = {"S1": {k: float(100 * sigmoid(0.5 + 1.1 * zP[idx[k]] + 0.25 * rng.normal())) for k in keys},
         "S0": {k: float(100 * sigmoid(0.3 + 1.1 * zP[idx[k]] + 0.25 * rng.normal())) for k in keys}}
    Cm = {c: {k: float(np.clip(50 + 15 * zC[idx[k]] + 5 * rng.normal(), 0, 100)) for k in keys} for c in ("S0", "S1")}
    t6 = SC.t6_bundle(r6, c6, units, classes, P, Cm, panel_all=(*cfg["models6"], cfg["google6"]))
    arm = SC.load_arm_answers(ra, ca, units, classes, t6["kept"]) if cfg["arm"] else None
    cov = None
    if cfg["n_cov"]:
        pool = [k for k in keys if units[k]["status"] == "RESOLVED"]
        pick = [pool[i] for i in rng.permutation(len(pool))[:cfg["n_cov"]]]
        cov = {k: float(100 * sigmoid(cfg["cov_rho"] * 2.2 * lat(u6)[idx[k]] + (1 - cfg["cov_rho"]) * rng.normal() * 1.2))
               for k in pick}
    inp = {"units": units, "t6": t6, "t5": SC.t5_bundle(w5, counts5), "cov": cov, "arm": arm}
    return inp, {"cfg": {k: (list(v) if isinstance(v, tuple) else v) for k, v in cfg.items()}, "seed": seed,
                 "google_reads": GoogleRecord.reads}


# ---------------------------------------------------------------------------- the thirteen worlds (pre-registration 9.5)
WORLD_PARAMS = {
    "null": {},
    "tied_to_presence": dict(rho_gp=0.85),
    "tied_to_consistency": dict(rho_gc=0.85),
    "weak_retest": dict(retest=0.15),
    "retest_040": dict(retest=0.55),
    "fewer_than_30_rated": dict(pop_a=-2.6),
    "mq5_fails": dict(own_center=-8.0, boost_top=0.10),
    "gemini_4_carbon_slot": dict(google6=CARBON),
    "openai_slot_replaced": dict(models6=(FABLE, GPT62)),
    "one_provider": dict(share6={GPT6: 0.05}, pop_a=0.3),
    "p6_arm": dict(arm=True),
    "hg4_falsified": dict(cov_rho=0.95, n_cov=100),
    "hg3b_falsified": dict(clump=True, own_cap=0.5, pop_a=0.8),
}
