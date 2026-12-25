"""score_v0_95.py -- pools the studies by the registered rule. Runs once, after the lock: data/v95_verdicts.json and data/sets_v0_95.csv."""
import csv
import itertools
import json
import sys
from collections import defaultdict

import numpy as np

import config_v0_95 as K
import pool_v0_95 as P


def read():
    b = defaultdict(list)
    for r in csv.DictReader((K.INPUTS / "brands_v0_95.csv").open(encoding="utf-8")):
        b[r["set"]].append((float(r["named"]), float(r["size"])))
    pr = {r["set"]: (float(r["rho"]), int(r["brands"]), int(r["ever_named"])) for r in csv.DictReader((K.INPUTS / "printed_v0_95.csv").open(encoding="utf-8"))}
    return b, pr


def sets(b, pr):
    """One row a set: correlation, brands, brands ever named, and the most that the ties at zero allow."""
    out = {}
    gone = [s for s in K.SETS if s not in pr and not b.get(s)]
    if gone:
        sys.exit(f"REFUSED: no rows for {', '.join(gone)}")
    for s, (study, family, kind, reach, measure, part) in K.SETS.items():
        if s in pr:
            r, n, y = pr[s]
            named = [0] * (n - y) + list(range(1, y + 1))
        else:
            named, size = zip(*b[s])
            r, n, y = P.rho(named, size), len(named), sum(v > 0 for v in named)
        out[s] = {"study": study, "family": family, "kind": kind, "reach": reach, "measure": measure, "part": part, "rho": r, "brands": n, "ever_named": y,
                  "counts": n >= K.MIN_BRANDS and y >= K.MIN_NAMED and r is not None, "most_possible": P.rho(sorted(named), range(n))}
    return out


def both(S, names):
    r, n, g = zip(*((S[s]["rho"], S[s]["brands"], S[s]["study"]) for s in names))
    a, c = P.pool(r, n), P.pool(r, n, g)
    one, two = P.reading(a, c)
    return {"sets_alone": a, "sets_in_studies": c, "average_reading": one, "next_reading": two}


def analyse(S):
    main = [s for s in S if S[s]["part"] == "main" and S[s]["counts"]]
    out = {"left_out_too_few": [s for s in S if not S[s]["counts"]], "result": both(S, main)}
    out["verdict"] = None                     # none is registered
    # repeats: figures and readings are printed, and none changes the result
    d = {"without v0.26 (Amazon ranks)": [s for s in main if S[s]["study"] != "v0.26"],
         "with hotels, convenience stores and fashion": main + [s for s in S if S[s]["part"] == "wide" and S[s]["counts"]],
         "the four newest studies alone": [s for s in main if S[s]["study"] not in ("v0.26", "v0.40")],
         **{f"without {g}": [s for s in main if S[s]["study"] != g] for g in ("v0.40", "v0.44", "v0.67", "v0.72", "v0.73")}}
    out["repeats"] = {k: both(S, v) for k, v in d.items()}
    for w in ("average_reading", "next_reading"):                       # four studies: figures without a reading
        out["repeats"]["the four newest studies alone"][w] = None
    # every way of choosing among studies of the same brands
    fam = {f: sorted({S[s]["study"] for s in S if S[s]["family"] == f and S[s]["counts"] and S[s]["part"] != "wide"}) for f in {S[s]["family"] for s in main}}
    many = sorted(f for f in fam if len(fam[f]) > 1)
    rest = [s for s in main if S[s]["family"] not in many]
    w = []
    for pick in itertools.product(*(fam[f] for f in many)):
        x = both(S, rest + [s for f, g in zip(many, pick) for s in S if S[s]["family"] == f and S[s]["study"] == g and S[s]["counts"]])
        w.append((x["sets_in_studies"]["average"], x["sets_in_studies"]["low"], x["sets_alone"]["next_low"], x["average_reading"], x["next_reading"]))
    out["other_choices"] = {"families": many, "ways": len(w), "average": [min(v[0] for v in w), max(v[0] for v in w)], "low": [min(v[1] for v in w), max(v[1] for v in w)],
                            "next_low_sets_alone": [min(v[2] for v in w), max(v[2] for v in w)], "readings": sorted({f"{v[3]} / {v[4]}" for v in w})}
    one = [both(S, [t for t in main if t != s])["sets_in_studies"]["average"] for s in main]
    out["one_set_out"] = {"lowest": min(one), "without": main[int(np.argmin(one))], "highest": max(one), "without_": main[int(np.argmax(one))]}
    r, n = [S[s]["rho"] for s in main], [S[s]["brands"] for s in main]
    # what might explain the spread: descriptions
    out["explain"] = {"services against goods": P.slope(r, n, [S[s]["kind"] == "service" for s in main]),
                      "size measured in one state or one shop against wider": P.slope(r, n, [S[s]["reach"] in ("one state", "one shop") for s in main]),
                      "share of the brands ever named": P.slope(r, n, [S[s]["ever_named"] / S[s]["brands"] for s in main])}
    out["by_study"] = {}
    for g in sorted({S[s]["study"] for s in main}):
        i = [s for s in main if S[s]["study"] == g]
        x = P.pool([S[s]["rho"] for s in i], [S[s]["brands"] for s in i]) if len(i) > 2 else None
        out["by_study"][g] = x or {"rho": {s: S[s]["rho"] for s in i}}
    # selective reporting
    out["small_sets"] = P.slope(r, n, 1 / np.sqrt(np.array(n) - 3.0))
    m = 0
    half = out["result"]["sets_alone"]["average"] / 2
    while m < 300 and P.pool(r + [0.0] * m, n + [20] * m)["average"] > half:
        m += 1
    out["unseen_sets_at_zero_to_halve_the_average"] = m
    # the study scored last, against the range that the others give
    old = [s for s in main if S[s]["study"] != "v0.67"]
    q = P.pool([S[s]["rho"] for s in old], [S[s]["brands"] for s in old])
    out["v0.67_against_the_others"] = {"range": [q["next_low"], q["next_high"]], **{s: S[s]["rho"] for s in ("car makes", "fast food")}}
    # the ceiling
    a = out["result"]["sets_in_studies"]["average"]
    c = lambda x, y: float(np.sqrt(x * y))      # noqa: E731
    out["ceiling"] = {"assumed": c(K.REL_NAMING, K.REL_SIZE), "average_over_it": a / c(K.REL_NAMING, K.REL_SIZE), "over_other_ceilings": {f"{x:.2f} and {y:.2f}": a / c(x, y) for x in (0.6, 0.72, 0.9) for y in (0.7, 0.8, 0.9, 1.0)},
                      "average_most_the_ties_allow": float(np.mean([S[s]["most_possible"] for s in main]))}
    return out


def main():
    import lock_v0_95 as L
    L.guard()
    p = K.DATA / "v95_verdicts.json"
    if p.exists():
        sys.exit(f"REFUSED: {p.name} exists")
    S = sets(*read())
    out = analyse(S)
    K.DATA.mkdir(exist_ok=True)
    p.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    with (K.DATA / "sets_v0_95.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, ["set", *next(iter(S.values()))], lineterminator="\n")
        w.writeheader()
        w.writerows({"set": s, **v} for s, v in S.items())
    print("no verdict; average:", out["result"]["average_reading"], "/ next category:", out["result"]["next_reading"])
    for k in ("sets_alone", "sets_in_studies"):
        x = out["result"][k]
        print(f"{k}: {x['average']:.2f} ({x['low']:.2f} to {x['high']:.2f}); next category {x['next_low']:.2f} to {x['next_high']:.2f}; {x['sets']} sets")


if __name__ == "__main__":
    main()
