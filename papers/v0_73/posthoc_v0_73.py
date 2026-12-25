#!/usr/bin/env python3
"""Counts and checks of v0.73 made after the result was known (December 23, 2026). Post hoc: none carries a verdict and none was registered.
Reads the locked registry and the coded answers, uses the locked scorer's own functions, and writes posthoc_v0_73.json. No figure of sales for 2027 is
used, so the later test is untouched."""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE.parents[1] / "osf/v73/scripts")]
import numpy as np  # noqa: E402
from scipy.stats import norm, rankdata  # noqa: E402

import config_v0_73 as K  # noqa: E402
import outside_v0_73 as O  # noqa: E402
import score_v0_73 as S  # noqa: E402

SEEDS = 1000                                  # the starting numbers that follow the registered one
# How famous each brand is in the US, from 1 to 5. A separate session of the AI model (Claude) gave these scores from memory, as its own rough judgment and
# after it had seen the answers. They measure nothing. They show what fame could do to the result.
FAME = {"restaurants": "Starbucks 5|McDonald's 5|Chipotle 5|Texas Roadhouse 4|Chili's 4|Domino's 5|Cracker Barrel 4|Wendy's 5|Papa Johns 5|Dutch Bros 3|Krispy Kreme 5|Shake Shack 4|BJ's Restaurant 2|First Watch 2|Red Robin 4|Cava 3|Jack in the Box 4|Portillo's 2|Wingstop 4|Sweetgreen 3|Noodles & Company 2|El Pollo Loco 3|Kura Sushi 1|GEN Korean BBQ 1|Black Rock Coffee 1",
        "clothing": "Nike 5|lululemon 5|Ralph Lauren 5|Victoria's Secret 5|Levi's 5|Under Armour 5|Crocs 5|Columbia 4|Carter's 4|Boot Barn 3|Lands' End 4|Buckle 3|The Children's Place 3|Torrid 3|Zumiez 3|Citi Trends 1|FIGS 2|J.Jill 2|Duluth Trading 3|Tilly's 2|Vince 2|Vera Bradley 3",
        "stores": "Walmart 5|Costco 5|Target 5|Macy's 5|Dollar General 5|Ross 4|BJ's Wholesale 3|Kohl's 5|Burlington 4|Dollar Tree 5|Dillard's 3|Five Below 4|Ollie's 3",
        "furniture": "Wayfair 5|RH 4|La-Z-Boy 5|Arhaus 2|Havertys 2|Lovesac 2|Ethan Allen 4|Bassett 2|Sleep Number 4|Purple 4|Flexsteel 1",
        "airlines": "Delta 5|United 5|American Airlines 5|Southwest 5|Alaska Airlines 4|JetBlue 4|Frontier 4|Allegiant 3|Sun Country 2",
        "investing": "Charles Schwab 5|Edward Jones 4|Ameriprise 3|LPL Financial 2|Raymond James 3|T. Rowe Price 4|Stifel 1|Robinhood 5|Interactive Brokers 3|Webull 3|Wealthfront 2",
        "insurance": "Progressive 5|Allstate 5|Travelers 4|The Hartford 3|Mercury 2|Lemonade 3|Root 2|Kemper 1|Safety Insurance 1|Donegal 1",
        "supermarkets": "Publix 5|Sprouts 3|Ingles 1|Weis 1|Grocery Outlet 2|Natural Grocers 2"}
WORLDS = 100


def place(x, cat):
    """Place of an entry within its industry, from 0 (lowest) to 1."""
    out = np.zeros(len(x))
    for c in K.CATEGORIES:
        i = np.where(cat == c)[0]
        out[i] = ((x[i][:, None] > x[i][None]).sum(1) + ((x[i][:, None] == x[i][None]).sum(1) + 1) / 2 - .5) / len(i)
    return out


def lower_ends(cols, cat, draws, seeds):
    """The registered interval, computed faster: the same draws as the scorer's for the same starting number. cols: naming, outcome and at most one control."""
    groups, out = [np.where(cat == c)[0] for c in K.CATEGORIES], []
    groups = [g for g in groups if len(g)]
    for s in seeds:
        rng, z = np.random.default_rng(s), [[] for _ in cols]
        for g in groups:
            j = g[rng.integers(0, len(g), (draws, len(g)))]
            for q, v in zip(z, cols):
                r = rankdata(v[j], axis=1)
                q.append((r - r.mean(1, keepdims=True)) / len(g))
        z = [np.hstack(q) for q in z]
        c = lambda a, b: (a * b).sum(1) / np.sqrt((a * a).sum(1) * (b * b).sum(1) + 1e-15)      # noqa: E731
        v = c(z[0], z[1])
        if len(cols) == 3:
            b, d = c(z[0], z[2]), c(z[1], z[2])
            v = (v - b * d) / np.sqrt((1 - b * b) * (1 - d * d))
        out.append(v)
    return out


def made_up(cat, score, outside, rng):
    """Naming rates of a made-up model, 60 answers an industry, with the real share of names outside the list."""
    y = np.zeros(len(score))
    for c in K.CATEGORIES:
        i = np.where(cat == c)[0]
        lean = rng.normal(0, .3, (3, len(i)))
        for a in range(60):
            n = min(rng.binomial(K.ASK[c], 1 - outside[c]), len(i))
            y[i[np.argsort(-(1.6 * score[i] + lean[a % 3] + .5 * rng.gumbel(size=len(i))))[:n]]] += 1 / 60
    return y


def main():
    rows, B = S.coded(), O.brands()
    y, _ = S.rates(rows, B)
    cat, brand, sales, ads = B["category"], B["brand"], B["sales"], B["ads"]
    cut = lambda r: {k: round(r[k], 4) for k in ("value", "low", "high")} | {"brands": r["brands"]}      # noqa: E731
    out = {"what": "post hoc, December 23, 2026, after the result"}
    none = [r for r in rows if set(r["codes"].split("|")) <= {"OTHER", "NONE"}]
    out["answers_with_no_registry_brand"] = {"all": len(none), "by_industry": dict(Counter(r["category"] for r in none).most_common())}
    inds = {}
    for c in K.CATEGORIES:
        rc = [r for r in rows if r["category"] == c]
        z = [(k, ln) for r in rc for k, ln in zip(r["codes"].split("|"), r["lines"].split("|"))]
        i = np.where(cat == c)[0]
        top = i[np.argmax(sales[i])]
        inds[c] = {"names": len(z), "outside": sum(k == "OTHER" for k, _ in z), "outside_share": round(sum(k == "OTHER" for k, _ in z) / len(z), 4), "entries": len(i), "never_named": int((y[i] == 0).sum()), "largest": brand[top], "largest_named_in": int(round(60 * y[top])),
                   "sales_share_of_never_named": round(float(sales[i][y[i] == 0].sum() / sales[i].sum()), 4), "outside_names": dict(Counter(ln for k, ln in z if k == "OTHER").most_common(10))}
    out["industries"] = inds
    tot = sum(x["names"] for x in inds.values())
    out["names"] = {"all": tot, "outside": sum(x["outside"] for x in inds.values()), "outside_share": round(sum(x["outside"] for x in inds.values()) / tot, 4)}
    # does a label hang on the seed of the draws?
    t = K.TESTS["H_AdMoney"]["also"][0]
    also = K.also_mask(B, t)
    has = np.isfinite(ads) & np.isin(cat, [c for c in K.CATEGORIES if np.isfinite(ads[cat == c]).sum() >= K.MIN_IN_CATEGORY])
    two = has & also
    two &= np.isin(cat, [c for c in K.CATEGORIES if two[cat == c].sum() >= K.MIN_IN_CATEGORY])
    low = lambda v: float(np.nanpercentile(v, 2.5))      # noqa: E731
    sal = lambda d, q: [low(v) for v in lower_ends([y, sales], cat, d, q)]      # noqa: E731
    adv = lambda m, q: [low(v) for v in lower_ends([y[m], ads[m], sales[m]], cat[m], K.DRAWS, q)]      # noqa: E731
    v73 = json.loads((K.DATA / "v73_verdicts.json").read_text())["tests"]
    assert abs(sal(K.DRAWS, [K.SEED_BOOT])[0] - v73["H_Sales"]["main"]["low"]) < 1e-9 and abs(adv(has, [K.SEED_BOOT])[0] - v73["H_AdMoney"]["main"]["low"]) < 1e-6 and abs(adv(two, [K.SEED_BOOT])[0] - v73["H_AdMoney"]["second_condition"]["low"]) < 1e-6
    near = range(K.SEED_BOOT + 1, K.SEED_BOOT + 1 + SEEDS)
    a, b, c2 = np.array(sal(K.DRAWS, near)), np.array(adv(has, near)), np.array(adv(two, near))
    out["other_seeds"] = {"seeds": SEEDS, "first": near[0], "draws": K.DRAWS, "H_Sales": {"confirmed": int((a > .3).sum()), "smallest": round(a.min(), 4), "largest": round(a.max(), 4)},
                          "H_AdMoney": {"confirmed": int(((b > 0) & (c2 > 0)).sum()), "smallest": round(b.min(), 4), "largest": round(b.max(), 4)}}
    long = sal(10 * K.DRAWS, range(20))
    out["ten_times_the_draws"] = {"seeds": len(long), "draws": 10 * K.DRAWS, "lower_end_above_the_bar": int(sum(v > .3 for v in long)), "smallest": round(min(long), 4), "largest": round(max(long), 4)}
    # one company out at a time, 100,000 draws for each: two blocks of 50,000, starting numbers 70 and 71, as in the separate check
    lows = {}
    for n in range(len(y)):
        m = np.arange(len(y)) != n
        lows[brand[n]] = low(np.concatenate(lower_ends([y[m], sales[m]], cat[m], 50000, (70, 71))))
    out["one_company_out"] = {"companies": len(lows), "draws": 100000, "lower_end_at_or_below_the_bar": int(sum(v <= .3 for v in lows.values())), "lowest": min(lows, key=lows.get), "lowest_end": round(min(lows.values()), 4), "highest_end": round(max(lows.values()), 4)}
    # fame, by the scores of the separate session
    F = {(c, x.rsplit(" ", 1)[0]): float(x.rsplit(" ", 1)[1]) for c, t2 in FAME.items() for x in t2.split("|")}
    assert set(F) == set(zip(cat, brand))
    fame = np.array([F[k] for k in zip(cat, brand)])
    K.TESTS["_fame"], K.TESTS["_sales"] = {**K.TESTS["H_Sales"], "controls": ["fame"]}, {**K.TESTS["H_Sales"], "outcome": "fame", "controls": []}
    B2 = {**B, "fame": fame}
    out["fame"] = {"naming_and_sales_given_fame": cut(S.h_rank(y, B2, "_fame")), "naming_and_fame": cut(S.h_rank(y, B2, "_sales"))}
    keep_named = y > 0
    K.TESTS["_named"] = {**K.TESTS["H_Sales"], "min_brands": 20}
    out["among_named_only"] = cut(S.h_rank(y, B, "_named", keep_named))
    z = np.zeros(len(y))
    for c in K.CATEGORIES:
        i = np.where(cat == c)[0]
        q = norm.ppf((rankdata(fame[i]) - .5) / len(i))
        z[i] = q / q.std()
    outside, models = {c: x["outside_share"] for c, x in inds.items()}, {}
    for n, f in (("fame only", lambda g: z), ("fame and chance opinions", lambda g: .7 * z + .7 * g.normal(size=len(z))), ("any well-known brand, with equal chance opinions", lambda g: np.where(fame >= 4, 2, -2) + g.normal(size=len(z)))):
        r = []
        for w in range(WORLDS):
            g = np.random.default_rng([730320, w])
            u = made_up(cat, f(g), outside, g)
            r.append((S.h_rank(u, B, "H_Sales", draws=1000, seed=w), S.h_rank(u, B, "H_AdMoney", draws=1000, seed=w), S.h_rank(u, B, "H_AdMoney", also, draws=1000, seed=w)))
        models[n] = {"H_Sales": {"mean": round(float(np.mean([x[0]["value"] for x in r])), 4), "confirmed": round(float(np.mean([x[0]["low"] > .3 for x in r])), 4)},
                     "H_AdMoney": {"mean": round(float(np.mean([x[1]["value"] for x in r])), 4), "confirmed": round(float(np.mean([x[1]["low"] > 0 and x[2]["low"] > 0 for x in r])), 4)}}
    out["made_up_models"] = {"worlds": WORLDS, "models": models}
    for k in ("_fame", "_sales", "_named"):
        K.TESTS.pop(k)
    base, ways = S.rank, {}
    for n, f in (("scorer", base), ("centered ranks as they are", lambda x: base(x) * x.shape[-1]), ("standardized ranks", lambda x: base(x) / np.maximum(base(x).std(-1, keepdims=True), 1e-12))):
        S.rank = f
        a, b = S.h_rank(y, B, "H_AdMoney"), S.h_rank(y, B, "H_AdMoney", also)
        r = S.h_rank(y, B, "H_Sales")
        ways[n] = {"H_Sales": {**cut(r), "label": S.side(r, "H_Sales")}, "H_AdMoney": {**cut(a), "label": S.label(a, b, "H_AdMoney")[0]}}
    S.rank = base
    out["pooling"] = ways
    # reach of the figure for H1
    best = y.copy()
    for c in K.CATEGORIES:
        i = np.where(cat == c)[0]
        best[i[np.argsort(sales[i])]] = np.sort(y[i])
    out["highest_possible_with_these_rates"] = round(S.h_rank(best, B, "H_Sales", draws=50)["value"], 4)
    out["named_or_not_against_sales"] = cut(S.h_rank((y > 0) * 1.0, B, "H_Sales"))
    w = [0, 0, 0]
    for c in K.CATEGORIES:
        i = np.where(cat == c)[0]
        for a in range(len(i)):
            for b in range(a + 1, len(i)):
                d = np.sign(y[i[a]] - y[i[b]]) * np.sign(sales[i[a]] - sales[i[b]])
                w = [w[0] + int(d > 0), w[1] + int(d != 0), w[2] + 1]
    out["pairs"] = {"seller_of_more_named_more": w[0], "untied": w[1], "all": w[2], "of_untied": round(w[0] / w[1], 4)}
    p, rec = place(sales, cat), S.rates(rows, B, question="recommend")[0]
    out["sales_thirds"] = []
    for n, a, b in (("lowest", 0, 1 / 3), ("middle", 1 / 3, 2 / 3), ("highest", 2 / 3, 1.01)):
        m = (p >= a) & (p < b)
        out["sales_thirds"].append({"third": n, "entries": int(m.sum()), "ever_named": int((y[m] > 0).sum()), "mean_naming_rate": round(float(y[m].mean()), 4), "best_first_question": round(float(rec[m].mean()), 4)})
    small = dict(K.TESTS)
    K.TESTS["_one"] = {**K.TESTS["H_Sales"], "min_brands": 5}
    out["each_industry_alone"] = {c: cut(S.h_rank(y, B, "_one", cat == c)) for c in K.CATEGORIES}
    K.TESTS.clear()
    K.TESTS.update(small)
    v, more = json.loads((K.DATA / "v73_verdicts.json").read_text())["descriptives"], {}
    for t in ("H_Sales", "H_AdMoney"):
        for q in K.QUESTIONS:
            more[f"{t}_by_question_{q}"] = S.h_rank(S.rates(rows, B, question=q)[0], B, t)
        for mo in K.MODELS:
            more[f"{t}_by_model_{mo}"] = S.h_rank(S.rates(rows, B, model=mo)[0], B, t)
        for c in K.CATEGORIES:
            more[f"{t}_without_{c}"] = S.h_rank(y, B, t, cat != c)
    more["H_Sales_with_advertising_in_its_place"] = S.h_rank(y, {**B, "sales": ads}, "H_Sales")
    assert all(abs(more[k]["value"] - v[k]["value"]) < 1e-9 for k in more)
    edge = lambda k: K.TESTS["H_Sales" if k.startswith("H_Sales") else "H_AdMoney"]["bar"]      # noqa: E731
    out["draws"] = {"largest_move_of_an_end": round(max(abs(more[k][e] - v[k][e]) for k in more for e in ("low", "high")), 4), "ends_that_cross_the_bar": {f"{k}.{e}": [round(v[k][e], 4), round(more[k][e], 4)] for k in more for e in ("low", "high") if (v[k][e] > edge(k)) != (more[k][e] > edge(k))}}
    cell = defaultdict(list)
    for r in rows:
        cell[r["model"], r["question"], r["category"]].append(frozenset(r["lines"].split("|")))
    out["repeats"] = {"sets_of_five": len(cell), "same_names_every_time": sum(len(set(x)) == 1 for x in cell.values()), "different_sets_on_average": round(float(np.mean([len(set(x)) for x in cell.values()])), 2)}
    text = [(r["category"], r["lines"].split("|")) for r in rows]
    out["parents_and_other_industries"] = {f"{n} in {c}": sum(cc == c and any(ln == n or ln.startswith(n + " ") for ln in v) for cc, v in text) for n, c in (("Sam's Club", "stores"), ("Hawaiian Airlines", "airlines"), ("Costco", "furniture"), ("Costco", "supermarkets"), ("Target", "clothing"))}
    (HERE / "posthoc_v0_73.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    main()
