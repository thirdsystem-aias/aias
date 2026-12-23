#!/usr/bin/env python3
"""archive_look_v0_75.py -- what archived answers already say, worked out before the lock with this study's own functions. No model is called.

Reads with git, at fixed commits: the fifth wave (v0.45, December 3, 2026) and v0.44 (November 24) for the six questions in use, and v1.29
(December 19) for 28 situation questions a category, written by AI models, in skincare, makeup and premium spirits; and v1.28 (December 6) for
14 a category in hotels and car insurance. Writes
  prereg/reader_check_v0_75.json   this study's reader against the published coded tables, brand by brand
  prereg/other_questions_v0_75.csv the share of answers that name each brand, by question and model, for v1.29's 28 situations (H_Transfer)
  prereg/archive_look_v0_75.json   the three results and the registered numbers on those answers (exploratory: seen before the lock)
"""
import csv
import io
import json
import subprocess
from collections import Counter

import numpy as np

import config_v0_75 as K
import score_v0_75 as S

T5, V44, V129, V128 = "f6827c7133c93acabc9494a278f553feff0d04aa", "0af9cb91", "add3dac2", "d76496b2"
SUB = {"v20": "v0.20", "v21": "v0.21", "v23": "v0.23"}
OLD, NEW = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"], K.MODELS


def show(ref, path):
    return subprocess.run(["git", "show", f"{ref}:{path}"], cwd=K.ROOT, capture_output=True, check=True).stdout.decode("utf-8")


def answers(ref, path):
    out = {}
    for r in map(json.loads, filter(str.strip, show(ref, path).splitlines())):
        c = SUB.get(r["substrate"], r["substrate"])
        if c in K.CATEGORIES and r.get("status") == "ok" and (r.get("text") or "").strip() and r["condition"] == "S0" and r.get("phase") != "A":
            out[r["call_id"]] = {"category": c, "arm": r.get("arm"), "question": r["probe_id"], "model": r["model_requested"], "run": int(r["run"]), "text": r["text"]}
    return out


def main():
    pats, brands = S.patterns(), S.read(K.PREREG / "brands_v0_75.csv")
    unit, name = {(b["category"], b["brand"]): b["unit"] for b in brands}, {(b["category"], b["unit"]): b["brand"] for b in brands}
    t5, v44, v129 = answers(T5, "osf/v45/data/t5_raw.jsonl"), answers(V44, "osf/v44/data/v44_raw.jsonl"), answers(V129, "osf/methodology/v1_29/data/v129_raw.jsonl")
    tables = [("fifth wave", t5, T5, f"osf/v45/sensitivity/out/coded_t5/{v}_phase_b.csv") for v in SUB] + [("v0.44", v44, V44, "osf/v44/data/coded/v44_phase_b.csv"),
              ("v1.29", v129, V129, "osf/methodology/v1_29/data/coded_SQ/v112_mentions.csv")]
    check = {}
    for tag, ans, ref, path in tables:
        for r in csv.DictReader(io.StringIO(show(ref, path))):
            a = ans.get(r["call_id"])
            c = SUB.get(r["substrate"], r["substrate"])
            if a is None or c not in K.CATEGORIES:
                continue
            u = unit.get((c, r["brand"]), r["brand"])
            a.setdefault("units", set(S.named(a["text"], c, pats)))
            d = check.setdefault(f"{tag}, {K.CATEGORIES[c][0]}", {"cells": 0, "same": 0, "read_here_only": Counter(), "read_there_only": Counter()})
            here, there = u in a["units"], r["mentioned"] == "1"
            d["cells"] += 1
            d["same"] += here == there
            if here != there:
                d["read_here_only" if here else "read_there_only"][name[(c, u)]] += 1
    (K.PREREG / "reader_check_v0_75.json").write_text(json.dumps(check, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for k, d in check.items():
        print(k, d["cells"], "cells,", d["cells"] - d["same"], "differ", dict(d["read_here_only"]), dict(d["read_there_only"]))

    def cube(ans, c, models, arms=("P0", "P1", None)):
        us = [b["unit"] for b in brands if b["category"] == c and b["judged"] == "1"]
        d = {(a["question"], a["model"], a["run"]): set(S.named(a["text"], c, pats)) for a in ans.values() if a["category"] == c and a["arm"] in arms}
        return np.array([[[[float(u in d[(q, m, r)]) for r in (1, 2, 3)] for m in models] for q in sorted({k[0] for k in d})] for u in us])
    cons = [c for c in K.CATEGORIES if c.startswith("v0")]
    six = {c: cube(t5 if c in cons else v44, c, OLD) for c in K.CATEGORIES}
    sit = [cube(v129, c, NEW) for c in cons]
    one, two = [cube(v129, c, NEW, ("P0",)) for c in cons], [cube(v129, c, NEW, ("P1",)) for c in cons]
    with open(K.PREREG / "other_questions_v0_75.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["category", "unit", "question", "model", "rate"])
        for c, a in zip(cons, sit):
            qs = sorted({x["question"] for x in v129.values() if x["category"] == c and x["arm"] in ("P0", "P1")})
            for i, u in enumerate(b["unit"] for b in brands if b["category"] == c and b["judged"] == "1"):
                w.writerows([c, u, q, m, round(float(a[i, j, h].mean()), 6)] for j, q in enumerate(qs) for h, m in enumerate(NEW))
        v128 = {k: a for k, a in answers(V128, "osf/methodology/v1_28/data/v128_raw.jsonl").items() if not a["question"].endswith("-C0")}
        srv = {c: cube(v128, c, OLD) for c in K.SERVICES}
        for c, a in srv.items():
            qs = sorted({x["question"] for x in v128.values() if x["category"] == c})
            for i, u in enumerate(b["unit"] for b in brands if b["category"] == c and b["judged"] == "1"):
                w.writerows([c, u, q, m, round(float(a[i, j, h].mean()), 6)] for j, q in enumerate(qs) for h, m in enumerate(OLD[:2]))
    est, sp = S.with_intervals(sit), [S.spread(a) for a in sit]
    s3, lab = [six[c] for c in cons], [K.CATEGORIES[c][0] for c in cons]
    other = [sum(s[0] for j, s in enumerate(sp) if j != i) / sum(s[1] for j, s in enumerate(sp) if j != i) for i in range(3)]
    out = {"note": "Exploratory. Seen before the lock. 28 AI-written situation questions, three categories, 72 brands; the six in use were asked 16 days earlier, of Gemini 4 Argon in place of Carbon.",
           "situation_questions": est, "reliability_by_category": {x: {str(q): S.reliability(S.components(a), q) for q in K.SIZES} for x, a in zip(lab, sit)}, "kappa_by_category": {x: s[0] / s[1] for x, s in zip(lab, sp)},
           "reliability_of_the_six_by_their_own_spread": {K.CATEGORIES[c][0]: S.reliability(S.components(a), 6) for c, a in six.items()}, "kappa_of_the_six": sum(S.spread(a)[0] for a in six.values()) / sum(S.spread(a)[1] for a in six.values()),
           "hotels_and_car_insurance": {"reliability_6": {K.CATEGORIES[c][0]: S.reliability(S.components(a), 6) for c, a in srv.items()}, "kappa": S.pooled([S.summary(a) for a in srv.values()])["kappa"],
               "six_against_situations": S.six_against_bank([six[c] for c in srv], list(srv.values()), K.DRAWS), "by_category": {K.CATEGORIES[c][0]: S.six_against_bank([six[c]], [a], 1000) for c, a in srv.items()}},
           "by_set": {n: {"reliability_6": float(np.mean([S.reliability(S.components(a), 6) for a in x])), "kappa": S.pooled([S.summary(a) for a in x])["kappa"]} for n, x in (("first_author", one), ("second_author", two))},
           "transfer": {"first_against_second_author": S.transfer([a.mean((2, 3)) for a in one], [a.mean((2, 3)) for a in two], est["kappa"]["value"]), "six_against_all_situations": S.transfer([a.mean((2, 3)) for a in s3], [a.mean((2, 3)) for a in sit], est["kappa"]["value"])},
           "six_against_situations": S.six_against_bank(s3, sit, K.DRAWS), "six_against_situations_without_gemini": S.six_against_bank([a[:, :, :2] for a in s3], [a[:, :, :2] for a in sit], K.DRAWS),
           "six_against_situations_by_category": {x: S.six_against_bank([a], [b], 1000) for x, a, b in zip(lab, s3, sit)},
           "coverage_6": {x: S.coverage(a.mean((2, 3)), k, 6, 1000, np.random.default_rng([K.SEED_COVER, i]))[0] for i, (x, a, k) in enumerate(zip(lab, sit, other))}}
    (K.PREREG / "archive_look_v0_75.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    r3 = lambda d: {k: round(v, 3) if isinstance(v, float) else v for k, v in d.items()}      # noqa: E731
    print("reliability", {q: r3(est[f"reliability_{q}"]) for q in K.SIZES}, "kappa", r3(est["kappa"]))
    print("six", r3(out["reliability_of_the_six_by_their_own_spread"]), round(out["kappa_of_the_six"], 3))
    print("against", r3(out["six_against_situations"]), r3(out["six_against_situations_without_gemini"]), "coverage", r3(out["coverage_6"]))
    print(out["by_set"], out["transfer"], out["hotels_and_car_insurance"])
    print({x: r3(v) for x, v in out["six_against_situations_by_category"].items()})


if __name__ == "__main__":
    main()
