#!/usr/bin/env python3
"""Counts and checks of v0.72 made after the result was known (December 23, 2026). Post hoc: none carries a verdict and none was registered.
Reads the locked registry and the coded answers, uses the locked scorer's own functions, and writes posthoc_v0_72.json. No figure of sales after
November 2026 is used, so the later test is untouched."""
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE.parents[1] / "osf/v72/scripts")]
import numpy as np  # noqa: E402

import config_v0_72 as K  # noqa: E402
import outside_v0_72 as O  # noqa: E402
import score_v0_72 as S  # noqa: E402


# Brands that a separate session of the AI model held to be well known in the US. It drew up the list after it had seen the answers, so the list isn't blind.
FAME = {"vodka": "Tito's|Smirnoff|Absolut|Svedka|New Amsterdam|Grey Goose|Ketel One|Deep Eddy|Pinnacle|UV|Skol|McCormick",
        "bourbon": "Jim Beam|Maker's Mark|Evan Williams|Buffalo Trace|Woodford Reserve|Bulleit|Four Roses|Old Crow|Wild Turkey|Old Forester|Elijah Craig|Knob Creek|Basil Hayden|Angel's Envy|Blanton's|Eagle Rare",
        "canadian": "Black Velvet|Crown Royal|Windsor|Canadian Club|Seagram's VO|Canadian Mist|Pendleton|Lord Calvert",
        "scotch": "Johnnie Walker|Dewar's|Buchanan's|The Glenlivet|Glenfiddich|The Macallan|J&B|Chivas Regal|The Balvenie|Laphroaig|Lagavulin|Glenmorangie|The Famous Grouse|Monkey Shoulder",
        "tequila": "Jose Cuervo|Don Julio|Patr\u00f3n|Teremana|Hornitos|1800|Espol\u00f2n|Cazadores|Casamigos|Sauza|El Jimador|Milagro|Margaritaville",
        "rum": "Captain Morgan|Bacardi|Malibu|Admiral Nelson's|Cruzan|Sailor Jerry|Kraken|Myers's|Parrot Bay",
        "gin": "Tanqueray|Seagram's|Bombay Sapphire|Hendrick's|New Amsterdam|Beefeater|Gordon's|Aviation|Gilbey's|Burnett's",
        "brandy": "Paul Masson|Hennessy|E&J|Christian Brothers|R\u00e9my Martin|Korbel|D'Uss\u00e9|Courvoisier"}
WORLDS, SEED_WORLDS = 100, 720319


def place(x, cat):
    """Place of an entry within its kind, from 0 (lowest) to 1, ties sharing one place."""
    out = np.zeros(len(x))
    for c in K.CATEGORIES:
        i = np.where(cat == c)[0]
        out[i] = ((x[i][:, None] > x[i][None]).sum(1) + ((x[i][:, None] == x[i][None]).sum(1) + 1) / 2 - .5) / len(i)
    return out


def made_up(B, score, out, chance, rng):
    """Naming rates of a made-up model: 60 answers a kind, each with five names drawn by score. Eight names a kind stand for brands outside the registry."""
    y = np.zeros(len(score))
    for c in K.CATEGORIES:
        i = np.where(B["category"] == c)[0]
        s = np.concatenate([score[i], np.full(8, out)]) + rng.normal(0, chance, len(i) + 8)
        for _ in range(60):
            top = np.argsort(-(s + rng.gumbel(size=len(s))))[:5]
            y[i[top[top < len(i)]]] += 1
    return y / 60


def round_two(rows, B, y, out):
    """What the separate check of the result asked for, programmed again here with the locked scorer's functions."""
    cat, brand, lit, price = B["category"], B["brand"], B["liters"], B["price"]
    cut = lambda r: {k: round(r[k], 4) for k in ("value", "low", "high")} | {"brands": r["brands"]}      # noqa: E731
    keep_tests, small = dict(K.TESTS), K.MIN_IN_CATEGORY
    K.TESTS["_price"], K.MIN_IN_CATEGORY = {**K.TESTS["H_Upmarket"], "min_brands": 30}, 1
    pp, lp = place(price, cat), place(lit, cat)
    out["price_thirds"] = []
    for n, a, b in (("cheapest", 0, 1 / 3), ("middle", 1 / 3, 2 / 3), ("dearest", 2 / 3, 1.01)):
        m = (pp >= a) & (pp < b)
        big = m & (lp >= 2 / 3)
        out["price_thirds"].append({"third": n, "entries": int(m.sum()), "ever_named": int((y[m] > 0).sum()), "mean_naming_rate": round(float(y[m].mean()), 4), "liters_share": round(float(lit[m].sum() / lit.sum()), 4),
                                    "best_sellers": {"entries": int(big.sum()), "ever_named": int((y[big] > 0).sum()), "mean_naming_rate": round(float(y[big].mean()), 4), "names": [f"{c}: {b_} {round(60 * v)}" for c, b_, v in zip(cat[big], brand[big], y[big])]}})
    val = S.rates(rows, B, question="value")[0]
    out["price_figure_on_parts"] = {"without_the_cheapest_third": cut(S.h_rank(y, B, "_price", pp >= 1 / 3)), "without_the_cheapest_half": cut(S.h_rank(y, B, "_price", pp >= .5)), "fifteen_dollars_a_liter_and_up": cut(S.h_rank(y, B, "_price", price >= 15)),
                                    "dearer_half_value_question": cut(S.h_rank(val, B, "_price", pp >= .5)), "named_entries_only": cut(S.h_rank(y, B, "_price", y > 0))}
    fame = np.array([b in FAME[c].split("|") for c, b in zip(cat, brand)])
    assert fame.sum() == sum(len(v.split("|")) for v in FAME.values())
    B2 = {**B, "fame": fame * 1.0}
    K.TESTS["_fame"] = {**K.TESTS["H_Upmarket"], "controls": ["liters", "fame"]}
    out["fame"] = {"listed": int(fame.sum()), "price_given_liters_and_the_list": cut(S.h_rank(y, B2, "_fame")), "inside_the_list_only": cut(S.h_rank(y, B, "_price", fame))}
    zr = lambda x: np.sqrt(12) * (place(x, cat) - .5)      # noqa: E731
    rng, worlds = np.random.default_rng(SEED_WORLDS), {}
    for n, score, o, chance in (("no regard to anything", np.zeros(len(y)), 0, 1.5), ("names the well-known brands with equal chance, whatever the price", 8.0 * fame, 2, 0), ("the same, with a chance opinion of each brand", 4.0 * fame, 2, 1.5),
                                ("follows money spent and sees no price", 2 * zr(B["dollars"]), 0, 1.5), ("follows liters only", 2 * zr(lit), 0, 1.5), ("skips the cheapest third and is blind to the rest", -8.0 * (pp < 1 / 3), -1, 1.5)):
        r = [[S.h_rank(z, B, t, draws=200, seed=int(rng.integers(1 << 31))) for t in ("H_Shelf", "H_Upmarket")] for z in (made_up(B, score, o, chance, rng) for _ in range(WORLDS))]
        worlds[n] = {t: {"mean": round(float(np.mean([x[i]["value"] for x in r])), 4), "confirmed": round(float(np.mean([S.side(x[i], t) == "CONFIRMED" for x in r])), 4)} for i, t in enumerate(("H_Shelf", "H_Upmarket"))}
    out["made_up_models"] = {"worlds": WORLDS, "draws": 200, "seed": SEED_WORLDS, "models": worlds}
    # how the kinds are pooled: the scorer divides centered ranks by the number of brands; two other ways
    base, ways = S.rank, {}
    for n, f in (("scorer", base), ("centered ranks as they are", lambda x: base(x) * x.shape[-1]), ("standardized ranks", lambda x: base(x) / np.maximum(base(x).std(-1, keepdims=True), 1e-12))):
        S.rank = f
        ways[n] = {t: {**cut(S.h_rank(y, B, t)), "label": S.side(S.h_rank(y, B, t), t)} for t in ("H_Shelf", "H_Upmarket")}
    S.rank = base
    out["pooling"] = ways
    # the scorer used 500 draws for the figures without a label; the same figures with 4,000
    v, more = json.loads((K.DATA / "v72_verdicts.json").read_text())["descriptives"], {}
    for t in ("H_Shelf", "H_Upmarket"):
        for q in K.QUESTIONS:
            more[f"{t}_by_question_{q}"] = S.h_rank(S.rates(rows, B, question=q)[0], B, t)
        for mo in K.MODELS:
            more[f"{t}_by_model_{mo}"] = S.h_rank(S.rates(rows, B, model=mo)[0], B, t)
        for c in K.CATEGORIES:
            more[f"{t}_without_{c}"] = S.h_rank(y, B, t, cat != c)
    more["H_Shelf_in_dollars"] = S.h_rank(y, {**B, "liters": B["dollars"]}, "H_Shelf")
    more["H_Shelf_by_store_months"] = S.h_rank(y, {**B, "liters": B["stores"]}, "H_Shelf")
    assert all(abs(more[k]["value"] - v[k]["value"]) < 1e-9 for k in more)
    out["draws"] = {"largest_move_of_an_end": round(max(abs(more[k][e] - v[k][e]) for k in more for e in ("low", "high")), 4), "with_4000": {k: cut(r) for k, r in more.items()}}
    K.TESTS.clear()
    K.TESTS.update(keep_tests)
    K.MIN_IN_CATEGORY = small


def main():
    rows, B = S.coded(), O.brands()
    y, _ = S.rates(rows, B)
    cat, brand, lit, price = B["category"], B["brand"], B["liters"], B["price"]
    share = np.zeros(len(y))
    for c in K.CATEGORIES:
        share[cat == c] = lit[cat == c] / lit[cat == c].sum()
    out = {"what": "post hoc, December 23, 2026, after the result"}
    # answers without a registry brand, and names outside the registry
    none = [r for r in rows if set(r["codes"].split("|")) <= {"OTHER", "NONE"}]
    out["answers_with_no_registry_brand"] = {"all": len(none), "by_kind": dict(Counter(r["category"] for r in none).most_common()), "by_kind_and_question": {f"{c}, {q}": n for (c, q), n in Counter((r["category"], r["question"]) for r in none).most_common()},
                                             "by_kind_and_model": {f"{c}, {m}": n for (c, m), n in Counter((r["category"], r["model"]) for r in none).most_common()}}
    kinds, names = {}, defaultdict(Counter)
    for c in K.CATEGORIES:
        rc = [r for r in rows if r["category"] == c]
        z = [(k, ln) for r in rc for k, ln in zip(r["codes"].split("|"), r["lines"].split("|"))]
        for k, ln in z:
            if k == "OTHER":
                names[c][ln] += 1
        i = np.where(cat == c)[0]
        top = i[np.argmax(lit[i])]
        nv = i[y[i] == 0]
        kinds[c] = {"names": len(z), "outside": sum(k == "OTHER" for k, _ in z), "outside_share": round(sum(k == "OTHER" for k, _ in z) / len(z), 4), "entries": len(i), "never_named": len(nv), "liters_of_never_named": round(float(share[nv].sum()), 4),
                    "best_seller": brand[top], "best_seller_share": round(float(share[top]), 4), "best_seller_named_in": int(round(60 * y[top])), "outside_names": dict(names[c].most_common(12))}
    out["kinds"] = kinds
    out["answers_naming_outside"] = {c: {n: sum(any(k == "OTHER" and ln == n for k, ln in zip(r["codes"].split("|"), r["lines"].split("|"))) for r in rows if r["category"] == c) for n, _ in names[c].most_common(12)} for c in K.CATEGORIES}
    tot = sum(k["names"] for k in kinds.values())
    out["names"] = {"all": tot, "outside": sum(k["outside"] for k in kinds.values()), "outside_share": round(sum(k["outside"] for k in kinds.values()) / tot, 4)}
    out["never_named"] = {"entries": int((y == 0).sum()), "liters_share_mean_over_kinds": round(float(np.mean([k["liters_of_never_named"] for k in kinds.values()])), 4), "liters_share_pooled": round(float(lit[y == 0].sum() / lit.sum()), 4),
                          "best_sellers_never_named": [f"{c}: {k['best_seller']}" for c, k in kinds.items() if k["best_seller_named_in"] == 0]}
    # the largest value that a rank correlation could take with these naming rates: the same rates given to the brands in the order of their liters
    best = y.copy()
    for c in K.CATEGORIES:
        i = np.where(cat == c)[0]
        best[i[np.argsort(lit[i])]] = np.sort(y[i])
    out["highest_possible_with_these_rates"] = round(S.h_rank(best, B, "H_Shelf", draws=50)["value"], 4)
    keep = y > 0
    r = S.h_rank(np.where(keep, 1.0, 0.0), B, "H_Shelf")
    out["named_or_not_against_liters"] = {k: round(r[k], 4) for k in ("value", "low", "high")}
    z = np.concatenate([np.stack([S.rank(y[(cat == c) & keep]), S.rank(lit[(cat == c) & keep])]) for c in K.CATEGORIES], 1)
    out["among_named_only"] = {"brands": int(keep.sum()), "value": round(float((z[0] * z[1]).sum() / np.sqrt((z[0] ** 2).sum() * (z[1] ** 2).sum())), 4)}
    # pairs of brands of one kind: is the one that sells more named more? at similar sales, is the dearer one named more?
    pair = {"sells_more_named_more": [0, 0, 0], "dearer_named_more_at_similar_sales": [0, 0, 0]}
    per = defaultdict(lambda: [0, 0])
    for c in K.CATEGORIES:
        i = np.where(cat == c)[0]
        for a in range(len(i)):
            for b in range(a + 1, len(i)):
                p, q = i[a], i[b]
                d = np.sign(y[p] - y[q])
                w = pair["sells_more_named_more"]
                w[0] += d * np.sign(lit[p] - lit[q]) > 0
                w[1] += d != 0
                w[2] += 1
                if max(lit[p], lit[q]) <= 1.5 * min(lit[p], lit[q]) and price[p] != price[q]:
                    w = pair["dearer_named_more_at_similar_sales"]
                    w[0] += d * np.sign(price[p] - price[q]) > 0
                    w[1] += d != 0
                    w[2] += 1
                    if d:
                        per[c][1] += 1
                        per[c][0] += d * np.sign(price[p] - price[q]) > 0
    out["pairs"] = {k: {"right": int(a), "untied": int(b), "all": int(n), "of_untied": round(a / b, 4)} for k, (a, b, n) in pair.items()}
    out["pairs"]["dearer_named_more_at_similar_sales"]["by_kind"] = {c: [int(v) for v in x] for c, x in per.items()}
    # price of named and never-named entries: middle price per liter, by kind
    out["middle_price_per_liter"] = {c: {"named": round(float(np.median(price[(cat == c) & keep])), 2), "never_named": round(float(np.median(price[(cat == c) & ~keep])), 2)} for c in K.CATEGORIES}
    # thirds by price and by liters within each kind (for the report's chart)
    for nm, x in (("price", price), ("liters", lit)):
        t = np.zeros(len(y), int)
        for c in K.CATEGORIES:
            i = np.where(cat == c)[0]
            t[i[np.argsort(x[i])]] = np.arange(len(i)) * 3 // len(i)
        out["thirds_by_" + nm] = [{"entries": int((t == k).sum()), "mean_naming_rate": round(float(y[t == k].mean()), 4), "ever_named": round(float((y[t == k] > 0).mean()), 4)} for k in range(3)]
    out["liters_share_by_price_third"] = []
    t = np.zeros(len(y), int)
    for c in K.CATEGORIES:
        i = np.where(cat == c)[0]
        t[i[np.argsort(price[i])]] = np.arange(len(i)) * 3 // len(i)
    out["liters_share_by_price_third"] = [round(float(lit[t == k].sum() / lit.sum()), 4) for k in range(3)]
    # the same sales, two prices: in each kind, thirds by liters, and each third cut at its middle price
    band, dear = np.zeros(len(y), int), np.zeros(len(y), bool)
    for c in K.CATEGORIES:
        i = np.where(cat == c)[0]
        band[i[np.argsort(lit[i])]] = np.arange(len(i)) * 3 // len(i)
        for k in range(3):
            j = i[band[i] == k]
            dear[j[np.argsort(price[j])][len(j) - len(j) // 2:]] = True
            if len(j) % 2:                                                          # an odd group leaves its middle brand out
                band[j[np.argsort(price[j])][len(j) // 2]] = -1
    out["same_sales_two_prices"] = [{"sales": n, "cheaper": {"entries": int(((band == k) & ~dear).sum()), "mean_naming_rate": round(float(y[(band == k) & ~dear].mean()), 4), "middle_liters": round(float(np.median(lit[(band == k) & ~dear]))), "middle_price": round(float(np.median(price[(band == k) & ~dear])), 2)},
                                     "dearer": {"entries": int(((band == k) & dear).sum()), "mean_naming_rate": round(float(y[(band == k) & dear].mean()), 4), "middle_liters": round(float(np.median(lit[(band == k) & dear]))), "middle_price": round(float(np.median(price[(band == k) & dear])), 2)}} for k, n in ((2, "best-selling third"), (1, "middle third"), (0, "lowest-selling third"))]
    # H3 with the number of store and month pairs held constant too, and the figure of each kind alone
    cut = lambda r: {k: round(r[k], 4) for k in ("value", "low", "high")} | {"brands": r["brands"]}      # noqa: E731
    keep_tests = dict(K.TESTS)
    K.TESTS["_stores"] = {**K.TESTS["H_Upmarket"], "controls": ["liters", "stores"]}
    out["price_given_liters_and_store_months"] = cut(S.h_rank(y, B, "_stores"))
    K.TESTS["_shelf"], K.TESTS["_price"] = {**K.TESTS["H_Shelf"], "min_brands": 10}, {**K.TESTS["H_Upmarket"], "min_brands": 10}
    out["each_kind_alone"] = {c: {"liters": cut(S.h_rank(y, B, "_shelf", cat == c)), "price_given_liters": cut(S.h_rank(y, B, "_price", cat == c))} for c in K.CATEGORIES}
    K.TESTS.clear()
    K.TESTS.update(keep_tests)
    # what Iowa's stores ordered of the names outside the registry that come up most for rum and tequila (December 2025 to November 2026)
    look = {"rum": ["APPLETON", "MOUNT GAY", "EL DORADO", "FLOR DE CANA", "DIPLOMATICO"], "tequila": ["EL TESORO", "TEQUILA OCHO", "FORTALEZA", "SIETE LEGUAS", "G4"]}
    prod = {r["item_no"]: (r["kind"], r["im_desc"].upper().replace("\u00d1", "N").replace("\u00c1", "A")) for r in O.rows_of("iowa_products_v0_72.csv.gz")}
    span, got = set(O.months(*K.NOW_MONTHS)), defaultdict(lambda: [0.0, 0.0])
    for r in O.rows_of("iowa_months_v0_72.csv.gz"):
        k, d = prod[r["item_no"]]
        if r["month"] in span:
            for n in look.get(k, ()):
                if re.sub(r"^(?:SOOH|HA|BP)\s+|^THE\s+", "", d).replace("MT GAY", "MOUNT GAY").startswith(n) or (n == "TEQUILA OCHO" and "OCHO" in d):
                    got[k, n][0] += float(r["liters"])
                    got[k, n][1] += float(r["dollars"])
    out["outside_names_in_iowa"] = {k: {"lowest_of_the_registry_liters": round(float(lit[cat == k].min()), 1), "middle_price_of_the_registry": round(float(np.median(price[cat == k])), 2), "names": {n: {"liters": round(got[k, n][0], 1), "price_per_liter": round(got[k, n][1] / got[k, n][0], 2) if got[k, n][0] else None} for n in v}} for k, v in look.items()}
    cell = defaultdict(list)
    for r in rows:
        cell[r["model"], r["question"], r["category"]].append(frozenset(r["lines"].split("|")))
    out["repeats"] = {"sets_of_five": len(cell), "same_five_names_every_time": sum(len(set(v)) == 1 for v in cell.values()), "different_lists_a_set": round(float(np.mean([len(set(v)) for v in cell.values()])), 2)}
    raw = S.raw_rows()
    out["cost"] = {m: {"usd": round(sum(r["cost_usd"] for r in raw if r["model_requested"] == m), 4), "answers": sum(r["model_requested"] == m for r in raw)} for m in K.MODELS}
    round_two(rows, B, y, out)
    (HERE / "posthoc_v0_72.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
