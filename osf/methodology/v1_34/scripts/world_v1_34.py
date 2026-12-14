#!/usr/bin/env python3
"""world_v1_34.py -- AIAS(TM) v1.34: synthetic worlds for the dry run and the tests (pre-registration section 9.5).

A world is a pair of synthetic raw-record sets (t5 for Stage 0, t6 for Stage 1) on the real design (the 112 v1.13 units with their
D_b status, five categories of six questions, three runs, two models of the Anthropic and OpenAI providers plus a Google model),
written as the raw records the scorer reads, so that the whole path (provider filter, source parsing, classes, G*_cite, per-model
counts, the gates) runs on them. No answer text, source record or statistic of any real wave is read. Google records carry a
search field that RAISES when read: a world that completes has zero reads of Google source fields. No network, no key, no model.

The comparators P and C* are computed by the scorer from synthetic coded tables (one mention row per brand and call, one recognition
row per brand and model), by v0.42's own pi_hat and phi_panel; the Coverage map is a synthetic map written beside the records.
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
CARBON, GPT63 = "gemini-4-carbon", "gpt-6.3-astra"
PROVIDER = {FABLE: "anthropic", GPT6: "openai", GPT63: "openai", ARGON: "google", CARBON: "google"}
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
            share6={}, arm=False, cov_rho=0.0, n_cov=60, pop_a6=None, boost_top=0.0, pi_noise=0.2, c_scale=1.3, c_slope=1.6)


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))


def _urls(rng, own_urls, n_other):
    others = [f"https://www.src{int(rng.integers(0, 600))}.example/a{int(rng.integers(0, 9))}" for _ in range(n_other)]
    return others + own_urls


def gen_records(rng, units, keys, idx, pi, q, models, google, share, wave, clump_mult=None, arm_runs=None, comparators=None):
    """Raw records and coded rows of one wave. S1 Phase B calls (Anthropic, OpenAI) carry the cited and retrieved lists; arm_runs:
    the S1 runs t6 left unsent, which the P6 arm sends (they go to the arm lists). comparators (t6 only): search-off Phase B calls,
    the search-off Phase A recognition calls, and a mention row for every brand of every coded call, as the coded tables carry them;
    sd (per unit) sets how far a brand's mention rate moves between model-runs (low sd reads as consistent, a high C*)."""
    recs, coded, arm_recs, arm_coded = [], [], [], []
    coded_a = []
    by_sub = {s: [k for k in keys if k[0] == s] for s in SUBS}
    started = f"{'2026-12-01' if wave == 't5' else '2027-02-13'}T12:00:00Z"
    sd = comparators["sd"] if comparators else None
    for model in tuple(models) + (google,):
        prov = PROVIDER[model]
        # each model's own tilt on each brand's mention rate: small where the brand is consistent across models (high C*)
        tilt = (np.exp(sd * rng.normal(size=len(keys)) - 0.5 * sd ** 2) if comparators else None)
        for cond in (("S0", "S1") if comparators else ("S1",)):
            for run in RUNS:
                for s in SUBS:
                    for j in range(QUESTIONS_PER_SUB):
                        cid = f"{wave}|{s}|Q{j}|{model}|{cond}|{run}"
                        base = {"call_id": cid, "substrate": s, "phase": "B", "probe_id": f"Q{j}", "model_requested": model,
                                "provider": prov, "served_model": model, "condition": cond, "run": run,
                                "text": "synthetic answer", "status": "ok", "error": None, "started_utc": started}
                        if cond == "S0":
                            recs.append(base)
                        elif prov == "google":
                            recs.append(GoogleRecord(dict(base, search={"sources": [{"url": "https://never.example/x"}],
                                                                           "citations": [{"url": "https://never.example/x"}]})))
                        if cond == "S0" or prov == "google":
                            if cond == "S0":
                                rows = _mention_rows(rng, units, by_sub[s], idx, pi, tilt, cid, s, model, cond, run)
                                coded.extend(rows)
                            continue
                        named = []
                        if comparators:
                            rows = _mention_rows(rng, units, by_sub[s], idx, pi, tilt, cid, s, model, cond, run)
                            named = [k for k, r in zip(by_sub[s], rows) if r["mentioned"] == 1]
                        else:
                            named = [k for k in by_sub[s] if rng.random() < pi[idx[k]]]
                            rows = [{"call_id": cid, "substrate": A.CODER_SUB[s], "brand": units[k]["coder_key"], "mentioned": 1,
                                     "condition": "S1", "model": model, "run": run} for k in named]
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
                        to_arm = bool(arm_runs) and run in arm_runs
                        (arm_recs if to_arm else recs).append(dict(rec, _source="P6") if to_arm else rec)
                        (arm_coded if to_arm else coded).extend(rows)
        if comparators:                                     # Phase A: search-off recognition, one run, one call per brand
            for k in keys:
                cid = f"{wave}|A|{k[0]}|{units[k]['coder_key']}|{model}|S0|1"
                recs.append({"call_id": cid, "substrate": k[0], "phase": "A", "probe_id": "A", "model_requested": model,
                             "provider": prov, "served_model": model, "condition": "S0", "run": 1, "text": "synthetic answer",
                             "status": "ok", "error": None, "started_utc": started})
                coded_a.append({"call_id": cid, "substrate": A.CODER_SUB[k[0]], "brand": units[k]["coder_key"], "model": model,
                                "condition": A.RECOGNITION_CONDITION, "run": 1,
                                "recognized": int(rng.random() < comparators["rec"][idx[k]])})
    return recs, coded, arm_recs, arm_coded, coded_a


def _mention_rows(rng, units, sub_keys, idx, pi, tilt, cid, s, model, cond, run):
    """One coded row per brand of the substrate for one answered call; the brand's rate is pi times the model's tilt on the brand."""
    rows = []
    for k in sub_keys:
        p = pi[idx[k]]
        if tilt is not None:
            p = min(1.0, p * float(tilt[idx[k]]))
        rows.append({"call_id": cid, "substrate": A.CODER_SUB[s], "brand": units[k]["coder_key"],
                     "mentioned": int(rng.random() < p), "condition": cond, "model": model, "run": run})
    return rows


def make_world(units, seed, **kw):
    """Returns (inp, meta): inp as evaluate() reads it; meta has the Stage 0 file content and the world's parameters."""
    cfg = dict(BASE, **kw)
    rng = np.random.default_rng(seed)
    keys = sorted(units)
    idx = {k: i for i, k in enumerate(keys)}
    n = len(keys)
    zP, zC, e, e2 = (rng.normal(size=n) for _ in range(4))
    pi5 = sigmoid(cfg["pop_a"] + cfg["pop_b"] * zP + cfg["pi_noise"] * rng.normal(size=n))
    pi6 = sigmoid((cfg["pop_a"] if cfg["pop_a6"] is None else cfg["pop_a6"]) + cfg["pop_b"] * zP + cfg["pi_noise"] * rng.normal(size=n))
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
    r5, c5, _, _, _ = gen_records(rng, units, keys, idx, pi5, q5, cfg["models5"], cfg["google5"], share5, "t5")
    cmp6 = {"sd": cfg["c_scale"] * sigmoid(-cfg["c_slope"] * zC), "rec": sigmoid(2.0 + 1.1 * zP)}
    arm_runs = (2, 3) if cfg["arm"] else None
    r6, c6, ra, ca, a6 = gen_records(rng, units, keys, idx, pi6, q6, cfg["models6"], cfg["google6"], share6, "t6", clump_mult,
                                     arm_runs, cmp6)
    classes = A.load_classes()
    w5, counts5, _ = SC.t5_values(r5, c5, units, classes)
    if cfg["arm"]:                       # t6 left runs 2 and 3 of the search-on calls unsent; the arm sent them
        t6, noarm = SC._t6_from(r6 + ra, a6, c6 + ca, units, classes, None, arm_used=True), SC._t6_from(r6, a6, c6, units, classes)
    else:
        t6, noarm = SC._t6_from(r6, a6, c6, units, classes), None
    cov = None
    if cfg["n_cov"]:
        pool = [k for k in keys if units[k]["status"] == "RESOLVED"]
        pick = [pool[i] for i in rng.permutation(len(pool))[:cfg["n_cov"]]]
        cov = {k: float(100 * sigmoid(cfg["cov_rho"] * 2.2 * lat(u6)[idx[k]] + (1 - cfg["cov_rho"]) * rng.normal() * 1.2))
               for k in pick}
    inp = {"units": units, "t6": t6, "t5": SC.t5_bundle(w5, counts5), "cov": cov, "t6_noarm": noarm}
    return inp, {"cfg": {k: (list(v) if isinstance(v, tuple) else v) for k, v in cfg.items()}, "seed": seed,
                 "google_reads": GoogleRecord.reads}


# ---------------------------------------------------------------------------- the thirteen worlds (pre-registration 9.5)
WORLD_PARAMS = {
    "null": {},
    "tied_to_presence": dict(rho_gp=0.97),
    "tied_to_consistency": dict(rho_gc=0.99, c_scale=2.0, c_slope=2.0),
    "weak_retest": dict(retest=0.15),
    "retest_040": dict(retest=0.50),
    "fewer_than_30_rated": dict(pop_a=-2.6),
    "mq5_fails": dict(own_center=-8.0, boost_top=0.10),
    "gemini_4_carbon_slot": dict(google6=CARBON),
    "openai_slot_replaced": dict(models6=(FABLE, GPT63)),
    "one_provider": dict(share6={GPT6: 0.05}, pop_a=0.3),
    "p6_arm": dict(arm=True),
    "hg4_falsified": dict(cov_rho=0.95, n_cov=100),
    "hg3b_falsified": dict(clump=True, own_cap=0.5, pop_a=0.8),
}
