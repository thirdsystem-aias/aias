#!/usr/bin/env python3
"""score_v0_68.py -- scores the study once, by the rules of the pre-registration (sections 3 and 5). No model is called.

--run   data/v68_coded.csv -> data/v68_verdicts.json and data/v68_brands.csv. Needs the lock tag on origin; refuses twice.
"""
import csv
import itertools
import json
import re
import sys

import numpy as np

import config_v0_68 as K
import extra_v0_68 as E
import stats_v0_68 as T
from code_v0_68 import brands
from lock_v0_68 import lock_commit

KEYS = [(s, k) for s in K.SUBS for k, _ in brands()[s]]
NAME = {(s, k): n for s in K.SUBS for k, n in brands()[s]}
G = np.array([s for s, _ in KEYS])
FRAMES = {s: sorted({p["frame_id"] for p in map(json.loads, (K.PREREG / "probes_v0_68.jsonl").read_text(encoding="utf-8").splitlines()) if p["substrate"] == s}) for s in K.SUBS}
HYP = ("H_Model_Change", "H_Carry", "H_Model_Change_Ratio", "H_Model_Change_Item", "H_Inclusion_Carry")
ROUNDS = tuple(tuple(range(r, r + 3)) for r in range(1, K.RUNS + 1, 3))
STATS = {"score": T.score, "ratio": T.ratio, "inclusion": T.inclusion, "kappa": T.kappa}


FIRST = [int(np.where(G == s)[0][0]) for s in K.SUBS]


def cut_at_limit(raw):
    """call_ids of answers that stopped at the output limit (each vendor's own word for it)."""
    return {r["call_id"] for r in raw if r.get("status") == "ok" and re.search(r"max_(output_)?tokens", str(r.get("finish_reason") or ""), re.I)}


def cubes(rows, column="mentioned", runs=range(1, K.RUNS + 1)):
    """{model: brand x run x question}, -1 where the answer is missing. The six questions of a category are in sorted order."""
    idx = {k: i for i, k in enumerate(KEYS)}
    fr = FRAMES
    if any(len(v) != T.F for v in fr.values()):
        raise ValueError(f"questions a category: { {s: len(v) for s, v in fr.items()} }")
    runs = list(runs)
    out = {m: np.full((len(KEYS), len(runs), T.F), -1) for m in {r["model"] for r in rows}}
    for r in rows:
        out[r["model"]][idx[(r["substrate"], r["brand"])], runs.index(int(r["run"])), fr[r["substrate"]].index(r["frame_id"])] = int(r[column])
    return out


def answered(c, rounds=ROUNDS):
    """Share of the planned answers of one model that exist, in these rounds."""
    return float((c[FIRST][:, [r - 1 for rd in rounds for r in rd]] >= 0).mean())


def by_category(fn, X):
    """A statistic category by category, since a missing answer belongs to one category."""
    out = np.full(len(G), np.nan)
    for s in K.SUBS:
        out[G == s] = fn(X[G == s])
    return out


def values(c, models, fn, rounds=ROUNDS):
    X = np.stack([c[m] for m in models], 1)                                   # brand x model x run x question
    return [by_category(fn, X[:, :, [r - 1 for r in rd]]) for rd in rounds]


def primary_label(lo, hi, again=1.0, small=K.SMALL):
    """Drop in order across models beyond re-asking. Read on the whole 95% interval. One interval gives one word: an interval
    above zero that ends below the bar would meet CONFIRMED and FALSIFIED at once, so it has its own."""
    if lo is None or not np.isfinite([lo, hi, again]).all():
        return "UNDETERMINED"
    if lo > K.ZERO:
        return "SMALL CHANGE" if hi < small else "CONFIRMED"
    return "FALSIFIED" if hi < small and again >= K.MIN_AGAIN else "UNDETERMINED"


def level_label(x, high, low, n=K.MIN_BRANDS):
    return "UNDETERMINED" if n < K.MIN_BRANDS or x is None or not np.isfinite(x) else "CONFIRMED" if x >= high else "FALSIFIED" if x < low else "MARGINAL"


def null_across(c, old, new, fn, seed, draws, rounds=ROUNDS):
    """Reference for the order across generations when only the questions are shared: in the newest models' answers the
    three model names are dealt out again at random for every category, run and question."""
    o = values(c, old, fn, rounds)
    X = np.stack([c[m] for m in new], 1)
    rng, out = np.random.default_rng(seed), []
    for _ in range(draws):
        Y = X.copy()
        for s in K.SUBS:
            i = np.where(G == s)[0]
            for r in range(K.RUNS):
                for f in range(T.F):
                    Y[i, :, r, f] = X[i][:, rng.permutation(T.M), r, f]
        n = [by_category(fn, Y[:, :, [r - 1 for r in rd]]) for rd in rounds]
        ok = np.all([np.isfinite(v) for v in o + n], 0)
        out.append(T.four(*[v[ok] for v in o + n], G[ok])[0])
    return np.array(out)


def score_all(rows, december, draws=K.DRAWS, null_draws=K.NULL_DRAWS, cut_ids=()):
    c = cubes(rows)
    # A round counts if every seat has a model with 90% of its answers there; then a model needs 90% over the rounds that count.
    rounds = tuple(rd for rd in ROUNDS if not K.blocking([m for m in c if answered(c[m], (rd,)) >= K.MIN_ANSWERED]))
    good = [m for m in c if rounds and answered(c[m], rounds) >= K.MIN_ANSWERED]
    old, new = ([K.seat(s, good) for s in seats] for seats in (K.OLD_SEATS, K.NEW_SEATS))
    res = {"answered": {m: round(answered(c[m]), 4) for m in sorted(c)}, "old_seats": old, "new_seats": new, "rounds_used": [list(r) for r in rounds]}
    if None in old + new or len(rounds) < K.MIN_ROUNDS:
        for h in HYP:
            res[h] = {"verdict": "UNDETERMINED", "why": "a seat is empty or fewer than two rounds are complete"}
        return res, []
    run = lambda name, mask=None, cube=c, seed=K.SEED_BOOT, o=old, d=draws: T.analyse(      # noqa: E731
        [np.where(mask, v, np.nan) if mask is not None else v for v in values(cube, o, STATS[name], rounds) + values(cube, new, STATS[name], rounds)], G, seed, d)
    main = {k: run(k) for k in STATS}
    s, r, p = main["score"], main["ratio"], main["inclusion"]
    short = max(1, draws // 5)
    ag = lambda x: None if x["old_again"]["est"] is None else T.again(x["old_again"]["est"], x["new_again"]["est"])      # noqa: E731
    lab = lambda x, small=K.SMALL: "UNDETERMINED" if ag(x) is None or x["n"] < K.MIN_BRANDS else primary_label(x["drop"]["lo"], x["drop"]["hi"], ag(x), small)      # noqa: E731
    res["H_Model_Change"] = {"verdict": lab(s), "again": ag(s), **s}
    res["H_Carry"] = {"verdict": level_label(s["across"]["est"], K.CARRY, K.LOST, s["n"]), "across": s["across"]}
    res["H_Model_Change_Ratio"] = {"verdict": lab(r), "again": ag(r), "level": level_label(r["across"]["est"], K.CARRY, K.LOST, r["n"]), **r}
    res["H_Inclusion_Carry"] = {"verdict": level_label(p["across"]["est"], K.INCL_BAR, 0.50, p["n"]), **p}
    q = main["kappa"]
    res["H_Model_Change_Item"] = {"verdict": lab(q, K.ITEM_SMALL), "again": ag(q), **q}
    if null_draws:
        nl = null_across(c, old, new, T.score, K.SEED_NULL, null_draws, rounds)
        res["D_Null_questions_only"] = {"across": s["across"]["est"], "mean": float(nl.mean()), "p95": float(np.percentile(nl, 95)),
                                        "p": float((1 + (nl >= s["across"]["est"] - 1e-12).sum()) / (1 + len(nl)))}
    hit = {}
    for x in rows:
        q = (x["model"], (x["substrate"], x["frame_id"], int(x["run"])))
        hit[q] = max(hit.get(q, 0), int(x["mentioned"]))
    res["D_Answers_that_name_no_listed_brand"] = {m: sum(v == 0 for (a, _), v in hit.items() if a == m) for m in sorted(c)}
    pub = cubes(rows, "published")
    tie = np.array([k not in K.TIED for k in KEYS])
    X = [np.stack([c[m] for m in g], 1)[:, :, [r - 1 for r in rd]] for g in (old, new) for rd in rounds]
    res["D_Extra"] = E.extra(X, G, K.SEED_BOOT, draws, max(20, min(K.Q_DRAWS, draws)))
    res["D_Names_per_answer"] = {m: [round(float((np.maximum(c[m][:, [r - 1 for r in rd]], 0)).sum() / max(1, (c[m][FIRST][:, [r - 1 for r in rd]] >= 0).sum())), 3) for rd in rounds] for m in old + new}
    res["D_Cut_at_limit"] = {m: len({r["call_id"] for r in rows if r["model"] == m and r.get("call_id") in cut_ids}) for m in sorted(c)}
    res["S_Floor_nine"] = T.analyse([v for g in (old, new) for v in values(c, g, lambda X: T.score(X, 9), rounds)], G, K.SEED_BOOT, short)
    if cut_ids:
        keep = cubes([r for r in rows if r["call_id"] not in cut_ids])
        res["S_Without_cut_answers"] = {"left_out": len(cut_ids), **{k: run(k, cube={m: keep.get(m, np.full_like(c[m], -1)) for m in c}, d=short) for k in ("score", "kappa")}}
    res["S_Published_coding"] = {k: run(k, cube=pub, d=short) for k in ("score", "ratio")}
    res["S_Without_tied_brands"] = run("score", mask=tie, d=short)
    res["S_Leave_category_out"] = {K.CATEGORY[s]: run("score", mask=G != s, d=short) for s in K.SUBS}
    lq = []
    for f in range(T.F):
        cut = {m: np.delete(v, f, 2) for m, v in c.items()}
        lq.append(run("score", cube=cut, d=short))
    res["S_Leave_question_out"] = lq
    sets = [list(x) for x in itertools.product(*[[m for m in seat if m in good] for seat in K.OLD_SEATS])]
    res["D_Other_older_sets"] = [{"older": x, **{k: run(k, o=x, d=short) for k in ("score", "ratio")}} for x in sets]
    res["D_Settings"] = settings(c, old, december)
    rows_out = []
    V = {k: values(c, old, f, rounds) + values(c, new, f, rounds) for k, f in STATS.items()}
    for i, k in enumerate(KEYS):
        rows_out.append({"category": K.CATEGORY[k[0]], "brand": NAME[k], "declared_tie": int(k in K.TIED), **{f"{st}_{w}": round(float(V[st][j][i]), 6) if np.isfinite(V[st][j][i]) else ""
                         for st in STATS for j, w in enumerate([f"{g}_{i + 1}" for g in ("old", "new") for i in range(len(rounds))])}})
    return res, rows_out


def settings(c, old, december):
    """The older models' December 3 answers (one run, earlier settings) against single runs of the same models now, beside
    single runs now against each other. Same ratio, same brands. No verdict."""
    d = cubes(december, runs=[1])
    one = lambda X: by_category(lambda Y: T.ratio(np.repeat(Y, 2, 2)), X)      # noqa: E731  (a single run, counted once)
    if any(m not in d for m in old):
        return {"note": "a model of the older set has no December answers"}
    now = [one(np.stack([c[m][:, [r]] for m in old], 1)) for r in range(K.RUNS)]
    dec = one(np.stack([d[m] for m in old], 1))
    ok = np.all([np.isfinite(v) for v in now + [dec]], 0)
    g, now, dec = G[ok], [v[ok] for v in now], dec[ok]
    return {"brands": int(ok.sum()), "december_with_now": float(np.mean([T.corr(dec, v, g) for v in now])) if ok.sum() >= 10 else None,
            "now_with_now": float(np.mean([T.corr(a, b, g) for a, b in itertools.combinations(now, 2)])) if ok.sum() >= 10 else None}


def main():
    if sys.argv[1:] != ["--run"]:
        sys.exit(__doc__)
    lock_commit()
    out = K.DATA / "v68_verdicts.json"
    if out.exists():
        sys.exit(f"REFUSED: {out} exists (scored once)")
    rd = lambda p: list(csv.DictReader(open(p, encoding="utf-8")))      # noqa: E731
    res, table = score_all(rd(K.DATA / "v68_coded.csv"), rd(K.PREREG / "december_older_v0_68.csv"),
                           cut_ids=cut_at_limit([json.loads(x) for x in open(K.DATA / "v68_raw.jsonl", encoding="utf-8") if x.strip()]))
    text = json.dumps(res, indent=1, ensure_ascii=False) + "\n"
    if table:
        with open(K.DATA / "v68_brands.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(table[0]))
            w.writeheader()
            w.writerows(table)
    out.write_text(text, encoding="utf-8")                                    # last: a crash above leaves the study unscored
    for h in HYP:
        print(h, res[h]["verdict"])


if __name__ == "__main__":
    main()
