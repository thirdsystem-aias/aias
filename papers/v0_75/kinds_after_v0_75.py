#!/usr/bin/env python3
"""v0.75, worked out after the result (Entry 12 of DEVIATIONS.md). No test of the registration, no verdict.

How far does a brand's rate move between two kinds of question of the bank, and between the two other AI writers? Every kind in the bank is compared
(5 parts, 16 levels, 18 pairs of levels of one part), so that no pair is picked, and the chance level is corrected for looking at 18.

  kinds_after_v0_75.py --study osf/v75 [--out FILE]

Reads the registered questions and brands, the codes and the registered file with the other writers' questions. Skincare, makeup and premium spirits,
as in Section 3.8 of the paper; the five categories together as a check."""
import argparse
import csv
import json
from itertools import combinations
from pathlib import Path

import numpy as np

CONSUMER, ALL = ("v0.20", "v0.21", "v0.23"), ("v0.20", "v0.21", "v0.23", "HOT", "INS")
CATS = {"v0.20": "Skincare", "v0.21": "Makeup", "v0.23": "Premium spirits", "HOT": "Hotels", "INS": "Car insurance"}
LEVELS = {"need": ["quality", "a name to trust", "found in any state", "not what everybody picks"],
          "occasion": ["this week", "no hurry", "the last one let me down"],
          "budget": ["low cost", "middle price", "ready to pay more"],
          "buyer": ["knows little", "thirties", "sixties"],
          "form": ["which would you recommend", "what are the best for me", "which should I look at first"]}
PAIRS = [(p, i, j) for p, l_ in LEVELS.items() for i, j in combinations(range(len(l_)), 2)]
DEALS, DRAWS, SEED, CUT = 10000, 4000, 644, 0.10


def load(study):
    read = lambda p: list(csv.DictReader(open(study / p, encoding="utf-8", newline="")))      # noqa: E731
    rows = [b for b in read("prereg/brands_v0_75.csv") if b["judged"] == "1"]
    units, brand = {c: [b["unit"] for b in rows if b["category"] == c] for c in ALL}, {(b["category"], b["unit"]): b["brand"] for b in rows}
    level = {}
    for line in open(study / "prereg/probes_v0_75.jsonl", encoding="utf-8"):
        p = json.loads(line)
        if p.get("levels"):
            level.setdefault(p["substrate"], {})[p["probe_id"]] = [p["levels"][k] for k in LEVELS]
    hits, single = {}, {}
    for r in read("data/v75_coded.csv"):
        if r["kind"] == "bank":
            single.setdefault(r["model"], {}).setdefault((r["category"], r["question"]), []).append(set(r["named"].split("|")))
            hits.setdefault((r["category"], r["question"]), []).append(set(r["named"].split("|")))
    assert {len(v) for v in hits.values()} == {9} and len(hits) == 180
    table = lambda h: {c: np.array([[np.mean([u in s for s in h[c, q]]) for q in sorted(level[c])] for u in units[c]]) for c in ALL}      # noqa: E731
    bank, single = table(hits), {m: table(h) for m, h in sorted(single.items())}
    levels = {c: np.array([level[c][q] for q in sorted(level[c])]) for c in ALL}
    o = {}
    for r in read("prereg/other_questions_v0_75.csv"):
        if r["category"] in CONSUMER:
            o.setdefault((r["category"], r["question"].startswith("P0-"), r["question"]), {}).setdefault(r["unit"], []).append(float(r["rate"]))
    writer = {}
    for c in CONSUMER:
        for w in (True, False):
            qs = sorted((k[2] for k in o if k[:2] == (c, w)), key=lambda q: q.split("-")[-2:])      # same order of subjects for both writers
            assert len(qs) == 14
            writer[c, w] = np.array([[np.mean(o[c, w, q][u]) for q in qs] for u in units[c]])
    return units, brand, bank, single, levels, writer


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--study", type=Path, required=True), a.add_argument("--out", type=Path)
    a = a.parse_args()
    units, brand, bank, single, levels, writer = load(a.study)
    rng, R = np.random.default_rng(SEED), {}
    med = lambda d: float(np.median(100 * np.abs(d)))      # noqa: E731
    cat = lambda T: np.concatenate(T)      # noqa: E731
    both = {c: np.hstack([writer[c, True], writer[c, False]]) for c in CONSUMER}
    keep = {c: (bank[c].mean(1) + both[c].mean(1)) / 2 >= CUT for c in CONSUMER}                     # the 38 brands of Section 3.8
    keep_bank = {c: bank[c].mean(1) >= CUT for c in ALL}                                             # a set that uses the bank only
    k38 = cat([keep[c] for c in CONSUMER])
    R["brands"] = int(k38.sum())

    def gaps(B, L, k, cs, pairs=PAIRS):
        """signed difference between two levels for each kept brand, one row a pair"""
        P = list(LEVELS)
        return np.array([np.concatenate([(B[c][:, L[c][:, P.index(p)] == j].mean(1) - B[c][:, L[c][:, P.index(p)] == i].mean(1))[k[c]] for c in cs]) for p, i, j in pairs])

    def chance(k, cs, n=DEALS):
        """the 36 questions of a category keep their answers and get another question's five levels at random. All 18 moves are worked out on each deal"""
        out = []
        for _ in range(n):
            L = {c: levels[c][rng.permutation(36)] for c in cs}
            out.append(np.median(100 * np.abs(gaps(bank, L, k, cs)), axis=1))
        return np.array(out)

    def pairs_table(k, cs, n=DEALS):
        d = gaps(bank, levels, k, cs)
        obs, null = np.median(100 * np.abs(d), axis=1), chance(k, cs, n)
        # one common yardstick, because a need has 9 questions a category and every other level 12: how far above its own chance level, in its own spread
        mu, sd = null.mean(0), null.std(0)
        z, zmax = (obs - mu) / sd, ((null - mu) / sd).max(1)
        rows = []
        for i, (p, x, y) in enumerate(PAIRS):
            rows.append({"part": p, "a": LEVELS[p][x], "b": LEVELS[p][y], "move": round(float(obs[i]), 1),
                         "chance": [round(float(v), 1) for v in np.percentile(null[:, i], [50, 2.5, 97.5])],
                         "bar_for_18": round(float(mu[i] + sd[i] * np.quantile(zmax, .95)), 1),
                         "p": (1 + int((null[:, i] >= obs[i] - 1e-9).sum())) / (n + 1), "p_18": (1 + int((zmax >= z[i] - 1e-9).sum())) / (n + 1)})
        top = null.max(1)
        return rows, {"largest_of_18": round(float(obs.max()), 1), "chance_for_the_largest_of_18": [round(float(v), 1) for v in np.percentile(top, [50, 2.5, 97.5, 100])],
                      "p_largest": (1 + int((top >= obs.max()).sum())) / (n + 1), "median_of_18": round(float(np.median(obs)), 1),
                      "chance_for_the_median_of_18": [round(float(v), 1) for v in np.percentile(np.median(null, 1), [50, 2.5, 97.5])]}
    R["pairs"], R["largest"] = pairs_table(keep, CONSUMER)
    R["pairs_by_category"] = {}
    for c in ALL:
        k = keep if c in CONSUMER else keep_bank
        rows, top = pairs_table(k, (c,), 4000)
        R["pairs_by_category"][CATS[c]] = {"brands": int(k[c].sum()), **top, "moves": {f"{r['part']}: {r['a']} / {r['b']}": [r["move"], r["bar_for_18"], round(r["p_18"], 4)] for r in rows}}
    rows, top = pairs_table(keep_bank, ALL, 4000)
    R["five_categories_brands_at_10_percent_in_the_bank"] = {"brands": int(sum(keep_bank[c].sum() for c in ALL)), **top, "moves": {f"{r['part']}: {r['a']} / {r['b']}": [r["move"], r["bar_for_18"], round(r["p_18"], 4)] for r in rows}}

    # with the budget's share taken out of every question, do the smaller parts show above chance?
    def without(B, L, part):
        i, out = list(LEVELS).index(part), {}
        for c in B:
            m = B[c].copy()
            for v in range(len(LEVELS[part])):
                w = L[c][:, i] == v
                m[:, w] -= m[:, w].mean(1, keepdims=True)
            out[c] = m
        return out
    B2 = without(without(bank, levels, "budget"), levels, "need")
    rest = [i for i, p in enumerate(PAIRS) if p[0] not in ("budget", "need")]
    obs = np.median(100 * np.abs(gaps(B2, levels, keep, CONSUMER)), axis=1)[rest]
    null = np.array([np.median(100 * np.abs(gaps(B2, {c: levels[c][rng.permutation(36)] for c in CONSUMER}, keep, CONSUMER)), axis=1)[rest] for _ in range(4000)])
    null *= np.sqrt(35 / 30)                       # five means were taken out of the 36 questions, so what is left varies too little
    mu, sd = null.mean(0), null.std(0)
    zm = ((null - mu) / sd).max(1)
    R["other_three_parts_with_budget_and_need_taken_out"] = {f"{PAIRS[i][0]}: {LEVELS[PAIRS[i][0]][PAIRS[i][1]]} / {LEVELS[PAIRS[i][0]][PAIRS[i][2]]}":
                                                           [round(float(obs[n]), 1), round(float(np.median(null[:, n])), 1), round((1 + int((zm >= (obs[n] - mu[n]) / sd[n]).sum())) / 4001, 4)] for n, i in enumerate(rest)}

    # low cost against ready to pay more, looked at in other ways
    lo, hi = LEVELS["budget"].index("low cost"), LEVELS["budget"].index("ready to pay more")
    one = [("budget", lo, hi)]
    d = gaps(bank, levels, keep, CONSUMER, one)[0]
    lab = np.concatenate([[CATS[c]] * int(keep[c].sum()) for c in CONSUMER])
    names = [brand[c, u] for c in CONSUMER for u, x in zip(units[c], keep[c]) if x]
    lev = d - np.array([d[lab == x].mean() for x in lab])
    cuts = {}
    for q in (.05, .10, .20, .30):
        k = {c: (bank[c].mean(1) + both[c].mean(1)) / 2 >= q for c in CONSUMER}
        cuts[str(q)] = [int(sum(v.sum() for v in k.values())), round(med(gaps(bank, levels, k, CONSUMER, one)), 1)]
    needs = {}
    for v, n in enumerate(LEVELS["need"]):
        s = {c: levels[c][:, 0] == v for c in CONSUMER}
        needs[n] = round(med(np.concatenate([(bank[c][:, s[c] & (levels[c][:, 2] == hi)].mean(1) - bank[c][:, s[c] & (levels[c][:, 2] == lo)].mean(1))[keep[c]] for c in CONSUMER])), 1)
    order = np.argsort(d)
    rate = lambda v: np.concatenate([bank[c][:, levels[c][:, 2] == v].mean(1)[keep[c]] for c in CONSUMER])      # noqa: E731
    r3, r28 = [rate(v) for v in range(3)], np.concatenate([both[c].mean(1)[keep[c]] for c in CONSUMER])
    R["each_budget_against_the_other_writers_28"] = {n: round(med(r3[v] - r28), 1) for v, n in enumerate(LEVELS["budget"])}
    R["low_cost_against_ready_to_pay_more"] = {
        "move": round(med(d), 1), "without_the_shift_of_the_whole_list": round(med(lev), 1), "by_cut": cuts, "by_model": {m: round(med(gaps(T, levels, keep, CONSUMER, one)), 1) for m, T in single.items()}, "inside_each_need_3_against_3_questions": needs,
        "own_cut_of_these_24_questions": None, "brands_more_than_20_points_up_when_paying_more": int((d > .20).sum()), "brands_more_than_20_points_down": int((d < -.20).sum()),
        "largest": round(100 * float(np.abs(d).max()), 1), "down_most": [[names[i], round(100 * float(r3[lo][i])), round(100 * float(r3[hi][i]))] for i in order[:5]], "up_most": [[names[i], round(100 * float(r3[lo][i])), round(100 * float(r3[hi][i]))] for i in order[::-1][:5]]}
    k = {c: (bank[c][:, levels[c][:, 2] == lo].mean(1) + bank[c][:, levels[c][:, 2] == hi].mean(1)) / 2 >= CUT for c in CONSUMER}
    R["low_cost_against_ready_to_pay_more"]["own_cut_of_these_24_questions"] = [int(sum(v.sum() for v in k.values())), round(med(gaps(bank, levels, k, CONSUMER, one)), 1)]

    # the two writers. Both wrote two questions on each of the same seven subjects, so chance is dealt in two ways
    W = lambda w: cat([writer[c, w].mean(1) for c in CONSUMER])      # noqa: E731
    dw, free, tied = (W(True) - W(False))[k38], [], []
    for _ in range(DEALS):
        x, y = [], []
        for c in CONSUMER:
            p = rng.permutation(28)
            x.append(both[c][:, p[:14]].mean(1) - both[c][:, p[14:]].mean(1))
            t, sel = both[c].reshape(-1, 2, 7, 2), np.zeros((2, 7, 2), bool)                          # writer, subject, question
            for s in range(7):
                f = rng.permutation(4)[:2]
                sel[f // 2, s, f % 2] = True
            y.append(t[:, sel].mean(1) - t[:, ~sel].mean(1))
        free.append(med(cat(x)[k38])), tied.append(med(cat(y)[k38]))
    ci = lambda v: [round(float(x), 1) for x in np.percentile(v, [50, 2.5, 97.5])]      # noqa: E731
    cw = {}
    for q in (.05, .10, .20, .30):
        kk = cat([(bank[c].mean(1) + both[c].mean(1)) / 2 >= q for c in CONSUMER])
        cw[str(q)] = [int(kk.sum()), round(med((W(True) - W(False))[kk]), 1)]
    levw = dw - np.array([dw[lab == x].mean() for x in lab])
    R["two_writers"] = {"move": round(med(dw), 1), "chance_dealt_freely": ci(free), "p_free": (1 + sum(v >= med(dw) - 1e-9 for v in free)) / (DEALS + 1),
                        "chance_dealt_within_subject": ci(tied), "p_within_subject": (1 + sum(v >= med(dw) - 1e-9 for v in tied)) / (DEALS + 1), "by_cut": cw,
                        "without_the_shift_of_the_whole_list": round(med(levw), 1), "by_category": {n: round(med(dw[lab == n]), 1) for n in (CATS[c] for c in CONSUMER)}}

    # both moves with chance taken out: root of the mean squared difference, less the part that the spread between questions explains
    def rms(X, Y, k):
        z = [(x.mean(1) - y.mean(1))[k[c]] ** 2 - (x.var(1, ddof=1) / x.shape[1] + y.var(1, ddof=1) / y.shape[1])[k[c]] for c, x, y in zip(CONSUMER, X, Y)]
        return 100 * float(np.sqrt(max(0, np.concatenate(z).mean())))
    lvl = lambda v: [bank[c][:, levels[c][:, 2] == v] for c in CONSUMER]      # noqa: E731
    w1, w2 = ([writer[c, w] for c in CONSUMER] for w in (True, False))
    R["typical_size_with_chance_taken_out"] = {"low cost / ready to pay more": round(rms(lvl(lo), lvl(hi), keep), 1), "two writers": round(rms(w1, w2, keep), 1), "bank / the 28": round(rms([bank[c] for c in CONSUMER], [both[c] for c in CONSUMER], keep), 1)}
    boot = []
    for _ in range(DRAWS):                         # brands and questions are drawn again, within category, kind and writer
        a_, b_ = [], []
        for j, c in enumerate(CONSUMER):
            u = np.flatnonzero(keep[c])
            u = rng.choice(u, len(u))
            g = lambda T: T[u][:, rng.integers(0, T.shape[1], T.shape[1])].mean(1)      # noqa: E731,B023
            a_.append(g(lvl(hi)[j]) - g(lvl(lo)[j])), b_.append(g(w1[j]) - g(w2[j]))
        boot.append((med(cat(a_)), med(cat(b_))))
    boot = np.array(boot)
    R["interval_brands_and_questions_drawn_again"] = {"low cost / ready to pay more": ci(boot[:, 0]), "two writers": ci(boot[:, 1]), "difference": ci(boot[:, 0] - boot[:, 1])}
    R["note"] = "Worked out after the result. No verdict. Moves are medians over brands, in points."
    s = json.dumps(R, indent=1, ensure_ascii=False)
    if a.out:
        a.out.write_text(s + "\n", encoding="utf-8")
    print(s)


if __name__ == "__main__":
    main()
