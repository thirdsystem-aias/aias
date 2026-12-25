"""score_v0_87.py -- does a buying situation lift one brand alone? Scores the archived answers once, after the lock.

python3 score_v0_87.py     refuses without the tag on origin, the unchanged locked files and the anchor, and refuses a second run.
Writes data/v87_verdicts.json, data/v87_owners.csv and data/v87_flags.json (naming rates, for the second scorer).
"""
import csv
import json
import sys

import numpy as np

import config_v0_87 as K
import inputs_v0_87 as I
import lock_v0_87 as G
import own_v0_87 as O


def retyped(cats, name):
    T = I.types(name)
    return {c: (r, [t for _, t in T[c]]) for c, (r, _) in cats.items()}


def analyse(cats, sits=None, second=None):
    """cats: {category: (rate, types)}. Everything that is printed; only `verdict` is a verdict."""
    s = O.summary(cats)
    s2 = O.summary(second) if second else None
    v = O.verdict(s, s2)
    out = {"verdict": v, "reading": O.reading(s) if v == "NOT LIFTED ALONE" else O.ahead(s) if v == "LIFTED ALONE" else None, "main": s, "second_labels": s2, "beside": {}}
    b = out["beside"]
    b["without"] = {c: O.summary({k: x for k, x in cats.items() if k != c})["closest"] for c in cats}
    b["judge"] = {h: O.summary(cats, judge=h)["closest"] for h in range(K.MODELS)}
    b["cut_40"], b["cut_60"] = O.summary(cats, cut=0.4)["closest"], O.summary(cats, cut=0.6)["closest"]
    b["types_of_3_or_4_brands"], b["larger_types"] = O.summary(cats, size="small")["closest"], O.summary(cats, size="large")["closest"]
    b["brands_named_too_often_to_be_picked"] = O.too_famous(cats)
    b["products"] = O.summary({c: x for c, x in cats.items() if c.startswith("v0")})["closest"]
    b["services"] = O.summary({c: x for c, x in cats.items() if not c.startswith("v0")})["closest"]
    if sits:                                                  # the first set of the products: situations with a need in them
        first = {c: (x[0][:, :, [i for i, q in enumerate(sits[c]) if not q.startswith("P1")]], x[1]) for c, x in cats.items()}
        b["without_set_B_of_the_products"] = O.summary(first)["closest"]
    rng = np.random.default_rng(K.SEED)
    own = {c: O.owners(*x) for c, x in cats.items()}
    by_chance = [sum(len(O.owners(O.shuffled(r, rng), t)) for r, t in cats.values()) for _ in range(K.SHUFFLES)]
    b["pairs_in_all_three_AIs"] = {"found": sum(map(len, own.values())), "with_situations_shuffled_mean": float(np.mean(by_chance)), "with_situations_shuffled_most": int(max(by_chance)),
                        "brands": sum(len({x[0] for x in o}) for o in own.values()), "brands_in_the_test": sum(len(O.mates(t)) for _, t in cats.values())}
    z = O.summary({c: (O.shuffled(r, rng), t) for c, (r, t) in cats.items()})
    b["control_shuffled"] = {"finds": sum(z["finds"].values()), "held": z["held"], "closest": z["closest"]}
    return out, own


SENTENCE = {
    "LIFTED ALONE": "Some buying situations lift one brand alone: in the AI that wasn't used to find the pair, the situation lifted the brand {m:.0f} points more than the closest rival of its type ({l:.0f} to {h:.0f}).",
    "NOT LIFTED ALONE": "Brands don't own buying situations in AI answers in this sense: in the AI that wasn't used to find the pair, the situation lifted the brand {m:.0f} points more than the closest rival of its type ({l:.0f} to {h:.0f}), under the bar of 10.",
    "UNDETERMINED": "This study can't tell whether a buying situation lifts one brand alone or a rival of its type as well. The gap was {m} points."}


def sentence(out):
    c, v = out["main"]["closest"], out["verdict"]
    if c["low"] is None:
        return SENTENCE["UNDETERMINED"].format(m="not computed: too few finds, so no").replace("The gap was not computed: too few finds, so no points.", "Too few brands stood out in any situation.")
    m, l, h = (100 * c[k] for k in ("mean", "low", "high"))
    if v == "UNDETERMINED":
        t = SENTENCE[v].format(m=f"{m:.0f} ({l:.0f} to {h:.0f})")
        return t + (" The two sets of type labels gave different answers." if O.side(c) != v else "")
    t = SENTENCE[v].format(m=m, l=l, h=h)
    if v == "LIFTED ALONE":
        t += {"named more than any rival there": " The brand was also named more often there than any listed rival of its type.",
              "a rival is named there more often": " It doesn't own the situation: a better-known rival of the type is named there more often on average, as it is elsewhere.",
              "can't be told": " Whether it's also named more often there than its best-known rival can't be told, so this isn't ownership."}[O.ahead(out["main"])]
    return t


def main():
    commit = G.guard()
    if (K.DATA / "v87_verdicts.json").exists():
        sys.exit("REFUSED: already scored")
    K.DATA.mkdir(exist_ok=True)
    raw, T = I.rates("corrected"), I.types("types_v0_87.csv")
    cats = {c: (r, [t for _, t in T[c]]) for c, (r, _, _) in raw.items()}
    sits = {c: q for c, (_, q, _) in raw.items()}
    second = retyped(cats, "types_second_v0_87.csv")
    out, own = analyse(cats, sits, second)
    for coding in ("published", "before_apostrophe_fix"):
        out["beside"]["coding_" + coding] = O.summary({c: (r, cats[c][1]) for c, (r, _, _) in I.rates(coding).items()})["closest"]
    out = {"study": "v0.87", "kind": "re-analysis of archived answers", "lock_commit": commit, "models": {c: m for c, (_, _, m) in raw.items()}, "sentence": sentence(out), **out}
    (K.DATA / "v87_flags.json").write_text(json.dumps({c: {"runs_named": np.rint(r * K.RUNS).astype(int).tolist(), "situations": sits[c], "brands": [b for b, _ in T[c]]} for c, (r, _) in cats.items()}) + "\n")
    with (K.DATA / "v87_owners.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["category", "brand", "type", "situation", "lift_mean_of_three_AIs", "named_share", "most_named_rival_share"])
        for c, o in own.items():
            L, N, mates = O.lift(cats[c][0]).mean(0), cats[c][0].mean(0), O.mates(cats[c][1])
            for b, s in o:
                w.writerow([K.CATEGORIES[c], *T[c][b], sits[c][s], round(float(L[b, s]), 3), round(float(N[b, s]), 3), round(float(N[mates[b], s].max()), 3)])
    (K.DATA / "v87_verdicts.json").write_text(json.dumps(out, indent=1) + "\n")
    print(out["verdict"], "\n" + out["sentence"])


if __name__ == "__main__":
    if sys.argv[1:]:
        sys.exit(__doc__)
    main()
