#!/usr/bin/env python3
"""recompute_v0_87.py -- the figures of v0.87 worked out again, with code of its own, from data/v87_flags.json and the two label files.

It imports no script of the study. It stops if a registered figure differs from data/v87_verdicts.json, and writes recompute_v0_87.json, the source of
the numbers in the paper, the report and the site entry. What it adds to the registered output is a description, worked out after the result.
"""
import csv
import json
import statistics as st
from pathlib import Path

from scipy.stats import t as student

HERE = Path(__file__).resolve().parent
S = HERE.parents[1] / "osf/v87"
FLAGS = json.loads((S / "data/v87_flags.json").read_text())
V = json.loads((S / "data/v87_verdicts.json").read_text())
E = 1e-9


def labels(name):
    return {(r["category"], r["brand"]): r["type"] if r["in_test"] == "1" else None for r in csv.DictReader((S / "prereg" / name).open(encoding="utf-8"))}


def finds(kind, cut=.5):
    """One row a find: a brand and a situation picked by two AIs and judged by the third."""
    out = []
    for c, d in FLAGS.items():
        k, brands, n = d["runs_named"], d["brands"], len(d["situations"])

        def share(a, b, s):
            return k[a][b][s] / 3                                                             # noqa: B023

        def up(a, b, s):
            return share(a, b, s) - (sum(k[a][b]) - k[a][b][s]) / 3 / (n - 1)                 # noqa: B023
        for b, name in enumerate(brands):
            t = kind[c, name]
            rivals = [r for r, m in enumerate(brands) if t and r != b and kind[c, m] == t]
            if len(rivals) < 2:
                continue
            for judge in range(3):
                two = [a for a in range(3) if a != judge]
                for s in range(n):
                    if sum(up(a, b, s) for a in two) / 2 < cut - E:
                        continue
                    lifts = {r: sum(up(a, r, s) for a in two) / 2 for r in rivals}
                    names = {r: sum(share(a, r, s) for a in two) / 2 for r in rivals}
                    near = [r for r in rivals if lifts[r] >= max(lifts.values()) - E]
                    top = [r for r in rivals if names[r] >= max(names.values()) - E]
                    rival, most = st.mean(up(judge, r, s) for r in near), st.mean(share(judge, r, s) for r in top)
                    out.append({"c": c, "brand": name, "size": len(rivals) + 1, "judge": judge, "s": d["situations"][s], "own": up(judge, b, s), "rival": rival,
                                "gap": up(judge, b, s) - rival, "named": share(judge, b, s), "most": most, "plain": share(judge, b, s) - most})
    return out


def interval(rows, key="gap"):
    v = [st.mean(r[key] for r in rows if r["c"] == c) for c in FLAGS if sum(r["c"] == c for r in rows) >= 3]
    m, h = st.mean(v), float(student.ppf(.975, len(v) - 1)) * st.stdev(v) / len(v) ** .5
    return {"mean": m, "low": m - h, "high": m + h, "categories": len(v), "finds": len(rows)}


def same(a, b):
    return all(abs(a[k] - b[k]) < 1e-9 for k in ("mean", "low", "high"))


def main():
    out, beside = {}, V["beside"]
    for tag, name in (("first", "types_v0_87.csv"), ("second", "types_second_v0_87.csv")):
        kind = labels(name)
        R, by = finds(kind), {}
        for c in FLAGS:
            x = [r for r in R if r["c"] == c]
            by[c] = {"finds": len(x), **{k: st.mean(r[k] for r in x) for k in ("own", "rival", "gap", "named", "most", "plain")}}
        product = [r for r in R if r["c"].startswith("v0")]
        m = {**{k: interval(R, k) for k in ("gap", "own", "rival", "named", "most", "plain")}, "by_category": by,
             "median_category": st.median(x["gap"] for x in by.values()), "categories_at_10_or_more": sum(x["gap"] >= .1 for x in by.values()),
             "small": interval([r for r in R if r["size"] <= 4]), "large": interval([r for r in R if r["size"] > 4]),
             "products": interval(product), "services": interval([r for r in R if not r["c"].startswith("v0")]),
             "without_cars": interval([r for r in R if r["c"] != "v0.22"]), "without_headphones": interval([r for r in R if r["c"] != "v0.19"]),
             "without_both": interval([r for r in R if r["c"] not in ("v0.19", "v0.22")]),
             "cut_40": interval(finds(kind, .4)), "cut_60": interval(finds(kind, .6)),
             "pairs": len({(r["c"], r["brand"], r["s"]) for r in R}), "brands": len({(r["c"], r["brand"]) for r in R}), "brands_in_test": sum(1 for t in kind.values() if t),
             "types": len({(c, t) for (c, _), t in kind.items() if t}),
             "named_more": sum(r["plain"] > E for r in R), "named_level": sum(abs(r["plain"]) <= E for r in R), "named_less": sum(r["plain"] < -E for r in R),
             "gap_10_or_more": sum(r["gap"] >= .1 - E for r in R), "gap_below_zero": sum(r["gap"] < -E for r in R)}
        s = V["main" if tag == "first" else "second_labels"]
        assert same(m["gap"], s["closest"]) and same(m["own"], s["held"]) and same(m["plain"], s["plain"])
        assert {c: x["finds"] for c, x in by.items()} == s["finds"] and all(abs(by[c]["gap"] - s["by_category"][c]["closest"]) < 1e-9 for c in FLAGS)
        if tag == "first":
            for a, b in (("small", beside["types_of_3_or_4_brands"]), ("large", beside["larger_types"]), ("products", beside["products"]), ("services", beside["services"]),
                         ("without_cars", beside["without"]["v0.22"]), ("without_headphones", beside["without"]["v0.19"]), ("cut_40", beside["cut_40"]), ("cut_60", beside["cut_60"])):
                assert same(m[a], b), a
        if tag == "first":
            m["too_often"] = sum(sum(map(sum, (k[b] for k in FLAGS[c]["runs_named"]))) / 9 / len(FLAGS[c]["situations"]) > .5 for c in FLAGS for b, n in enumerate(FLAGS[c]["brands"]) if kind[c, n])
            assert m["too_often"] == beside["brands_named_too_often_to_be_picked"]
        lo, hi = m["gap"]["low"], m["gap"]["high"]
        m["word"] = "LIFTED ALONE" if lo >= .1 else "NOT LIFTED ALONE" if hi < .1 else "UNDETERMINED"
        out[tag] = m
    assert out["first"]["word"] == out["second"]["word"] == V["verdict"] == "UNDETERMINED"
    a = [(float(r["named_share"]), float(r["most_named_rival_share"])) for r in csv.DictReader((S / "data/v87_owners.csv").open(encoding="utf-8"))]
    out["pairs_in_all_three"] = {"pairs": len(a), "named_more_than_any_rival": sum(x > y for x, y in a), "level": sum(x == y for x, y in a), "less": sum(x < y for x, y in a)}
    assert len(a) == beside["pairs_in_all_three_AIs"]["found"]
    (HERE / "recompute_v0_87.json").write_text(json.dumps(out, indent=1) + "\n")
    print("same as the scorer:", V["verdict"], {k: round(100 * out["first"]["gap"][k], 2) for k in ("mean", "low", "high")}, out["pairs_in_all_three"], {k: out["first"][k] for k in ("pairs", "brands", "brands_in_test", "types")}, out["second"]["types"], out["second"]["brands_in_test"])


if __name__ == "__main__":
    main()
