#!/usr/bin/env python3
"""Post hoc, 23 December 2026, after the result: a corrected copy of the table of v0.69, and the two tests under later choices.

The table as scored stays as it is in data/. This script changes no registered result. It
  1. joins three pairs of outside names that the locked rule left apart: two spellings of one chain ("Jersey Mike's" and
     "Jersey Mike's Subs"; "Pei Wei" and "Pei Wei Asian Kitchen"), and a brand and its own bottle ("Don Julio" and "Don Julio 1942");
  2. counts, per brand, the answers that decline to choose and then list several brands. The locked rule gives them to the
     first listed name. They stay counted that way, and the table says which clear heirs fall below the bar without them;
  3. marks brands of one company, from sources read on 23 December 2026 (OWNERS).
Writes who_gets_the_buyer_v0_69_corrected.csv and posthoc_v0_69.json here. Usage: python3 osf/v69/posthoc/corrected_table_v0_69.py"""
import csv
import json
import os
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
os.environ["AIAS_ROOT"] = str(ROOT)
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "osf/v69/scripts"))
import numpy as np  # noqa: E402

import config_v0_69 as K  # noqa: E402
import score_v0_69 as S  # noqa: E402

SPELLINGS = {("QSR", "jersey mikes subs"): "Jersey Mike's", ("QSR", "pei wei asian kitchen"): "Pei Wei"}
JOIN = {**SPELLINGS, ("v0.23", "don julio 1942"): "Don Julio"}
# (category, brand, brand): the company, and where it was read
OWNERS = {
    ("v0.22", "Hyundai", "Kia"): ("Hyundai Motor holds 35.17% of Kia", "https://worldwide.kia.com/int/company/ir/info/shareholders"),
    ("v0.20", "La Roche-Posay", "CeraVe"): ("L'Oréal", "https://loreal-finance.com/en/annual-report-2022/global-brands"),
    ("v0.20", "SkinCeuticals", "La Roche-Posay"): ("L'Oréal", "https://loreal-finance.com/en/annual-report-2022/global-brands"),
    ("v0.21", "L'Oréal Paris", "Maybelline"): ("L'Oréal", "https://loreal-finance.com/en/annual-report-2022/global-brands"),
    ("v0.23", "Redbreast", "Green Spot"): ("Pernod Ricard", "https://pernod-ricard.com/en/brands/green-spot"),
    ("v0.23", "Del Maguey", "Monkey 47"): ("Pernod Ricard", "https://pernod-ricard.com/en/brands/del-maguey"),
    ("GRO", "Albertsons", "Safeway"): ("Albertsons Companies", "https://www.albertsonscompanies.com/newsroom/press-releases/news-details/2026/Albertsons-Companies-Advances-the-ACI-Edge-with-New-Regional-Operating-Model-and-Merch-United/default.aspx"),
    ("QSR", "Popeyes", "Burger King"): ("Restaurant Brands International", "https://www.newswire.ca/news-releases/restaurant-brands-international-inc-reports-third-quarter-2026-results-844957387.html"),
    ("APR", "T.J. Maxx", "Marshalls"): ("TJX Companies", "https://tjx.com/company"),
    ("APR", "Gap", "Old Navy"): ("Gap Inc.", "https://www.sec.gov/Archives/edgar/data/39911/000162828026018573/gap-20260131.htm"),
    ("APR", "Saks Fifth Avenue", "Neiman Marcus"): ("Exemplar Luxury Group, formerly Saks Global", "https://www.fox4news.com/news/saks-global-comes-out-bankruptcy-new-name-fewer-stores.amp"),
    ("FAS", "Cartier", "Van Cleef & Arpels"): ("Richemont", "https://www.richemont.com/our-maisons/"),
    ("FAS", "Louis Vuitton", "Dior"): ("LVMH", "https://www.lvmh.com/houses/fashion-leather-goods/"),
    ("FAS", "Prada", "Miu Miu"): ("1913 Group, formerly Prada Group", "https://www.marketing-interactive.com/prada-owner-rebrands-as-1913-group"),
}
SAME = {(c, *p) for c, a, b in OWNERS for p in ((a, b), (b, a))}


def corrected(join=JOIN):
    """The coded answers with the outside names joined and a flag on each answer that declines to choose."""
    raw = {}
    for r in map(json.loads, open(K.DATA / "v69_raw.jsonl", encoding="utf-8")):
        if r.get("status") == "ok":
            raw[r["call_id"]] = r["text"]
    rows = S.read(K.DATA / "v69_coded.csv")
    for r in rows:
        r["declined"] = len(raw[r["call_id"]].split()) > 6                 # the plan's own bar for an answer that is no name
        if r["offered"] == "OTHER" and (r["category"], S.tidy(r["text"])) in join:
            r["text"] = join[(r["category"], S.tidy(r["text"]))]
    return rows


def main():
    pred = S.read(K.PREREG / "predictions_v0_69.csv")
    names = {(r["category"], r["unit"]): r["brand"] for r in S.read(K.PREREG / "names_v0_69.csv")}
    rows = corrected()
    none = [{**r, "offered": "NONE"} if r["declined"] else r for r in rows]
    scored, table, strict = S.read(K.DATA / "who_gets_the_buyer_v0_69.csv"), S.who_gets(rows, pred, names), S.who_gets(none, pred, names)
    lists = Counter((r["category"], r["unit"]) for r in rows if r["declined"])
    changed = []
    for p, a, b, q in zip(pred, scored, table, strict):
        assert a["brand"] == b["brand"] == p["brand"] == q["brand"]
        if a["clear_heir"] != b["clear_heir"] or a["first_named"] != b["first_named"]:
            changed.append(p["brand"])
        shown = [x for k in ("first_named", "second_named", "third_named") for x in b[k].split(" = ")] + [b["predicted_rival"]] + [x.rsplit(" (", 1)[0] for x in b["receives_from"].split("; ")]
        b["answers_that_decline_to_choose"] = lists[(p["category"], p["unit"])]
        b["clear_heir_without_those"] = q["clear_heir"]
        b["same_company"] = "; ".join(dict.fromkeys(x for x in shown if (p["category"], p["brand"], x) in SAME))
    with open(HERE / "who_gets_the_buyer_v0_69_corrected.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(table[0]))
        w.writeheader()
        w.writerows(table)

    # the two tests under later choices, with the locked functions
    def tests(rr, keep=lambda u: True):
        us = [u for u in S.units(pred, S.shares(rr)) if keep(u)]
        r = S.intervals(us)
        return {"brands": len(us), "share_rival": r["share_rival"], "share_rival_elsewhere": r["share_rival_elsewhere"], "share_biggest": r["share_biggest"], "lift": r["lift"], "rival_minus_biggest": r["rival_minus_biggest"],
                "reads_as": [S.label_rival(r), S.label_versus(r["rival_minus_biggest"])]}
    us = S.units(pred, S.shares(rows))
    link = {(u["category"], u["unit"]): (u["category"], u["rival"]) for u in us}
    groups = defaultdict(list)
    for u in us:
        k = (u["category"], u["unit"])
        groups[tuple(sorted((k, link[k]))) if link.get(link[k]) == k else (k,)].append((u["hit"] - u["general"], u["hit"] - u["big"]))
    g, rng = [np.array(x) for x in groups.values()], np.random.default_rng(690011)
    bs = np.array([np.concatenate([g[i] for i in rng.integers(0, len(g), len(g))]).mean(0) for _ in range(K.DRAWS)])
    lo, hi = np.percentile(bs, [2.5, 97.5], axis=0)
    hits = [round(12 * u["hit"]) for u in us]

    def spread(k):
        """How unevenly a guess works: brands where no answer names it, and the brands where it has two thirds or more."""
        h = [round(12 * u[k]) for u in us]
        return {"answers": sum(h), "brands_never": h.count(0), "brands_with_8_or_more": sum(x >= 8 for x in h), "answers_from_those": sum(x for x in h if x >= 8)}
    d, cat = np.array([u["next"] - u["big"] for u in us]), np.array([u["category"] for u in us])
    idx, rng2 = [np.where(cat == c)[0] for c in np.unique(cat)], np.random.default_rng(690012)
    bb = np.percentile([d[np.concatenate([rng2.choice(q, len(q)) for q in idx])].mean() for _ in range(K.DRAWS)], [2.5, 97.5])
    heir_of = {(p["category"], p["unit"]): a["clear_heir"] for p, a in zip(pred, scored)}
    rival_heir = [u for u in us if heir_of[(u["category"], u["unit"])] == names[(u["category"], u["rival"])]]
    top = Counter((a["category"], a["clear_heir"]) for a in scored if a["clear_heir"]).most_common(3)
    out = {"note": "Post hoc, 23 December 2026. No registered result changes.",
           "heirs": {"as_scored": sum(bool(a["clear_heir"]) for a in scored), "spellings_joined": sum(bool(b["clear_heir"]) for b in S.who_gets(corrected(SPELLINGS), pred, names)), "all_joined": sum(bool(b["clear_heir"]) for b in table), "as_scored_without_declined": sum(bool(a["clear_heir"]) and bool(q["clear_heir"]) for a, q in zip(scored, strict)),
                     "joined_without_declined": sum(bool(q["clear_heir"]) for q in strict), "rows_changed_by_joining": changed, "rows_that_need_declined_answers": [b["brand"] for b in table if b["clear_heir"] and not b["clear_heir_without_those"]]},
           "declined": {"answers": sum(r["declined"] for r in rows), "by_model": Counter(r["model"] for r in rows if r["declined"]), "by_category": Counter(K.CATEGORIES[r["category"]][0] for r in rows if r["declined"])},
           "rival_hits": {"answers_naming_the_rival": sum(hits), "brands_never": hits.count(0), "brands_where_the_rival_is_the_clear_heir": len(rival_heir), "their_answers": sum(round(12 * u["hit"]) for u in rival_heir),
                          "pairs": [f"{u['brand']} to {names[(u['category'], u['rival'])]}" for u in rival_heir]},
           "guesses": {"predicted_rival": spread("hit"), "most_named": spread("big"), "beside": spread("next"), "beside_is_most_named": sum(u["beside"] == u["biggest"] for u in us),
                       "beside_minus_most_named": {"est": float(d.mean()), "lo": float(bb[0]), "hi": float(bb[1])}},
           "most_common_heirs": [[c, n, k] for (c, n), k in top],
           "declined_as_no_brand": tests(none), "without_the_six_brands_where_both_guesses_agree": tests(rows, lambda u: u["rival"] != u["biggest"]),
           "mutual_pairs_resampled_together": {"groups": len(g), "lift": [float(lo[0]), float(hi[0])], "rival_minus_biggest": [float(lo[1]), float(hi[1])]},
           "owners": {f"{a} and {b}": {"company": o, "source": s} for (_, a, b), (o, s) in OWNERS.items()}}
    (HERE / "posthoc_v0_69.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "owners"}, ensure_ascii=False))
    print("same-company rows:", [(b["brand"], b["same_company"]) for b in table if b["same_company"]])


if __name__ == "__main__":
    main()
