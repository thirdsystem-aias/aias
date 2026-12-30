"""v1.11 Paper B, Part 2 (AMENDMENT r2 section F): exploratory, no verdict.

Human identity score per brand = mean over labellers of (B + C) / 2, where B = "says something about
who I am" and C = "tells other people something about the buyer" (1-5), for labellers who know the
brand (A = Yes or Only the name). Brands rated by >= 3 labellers qualify. Spearman rho with the brand's
AI Identity Load from the locked v1.6 pathway (IL-Direct = R_cult_total - R_cat_total, as v0.37 reads
it from osf/methodology/v1_7/data/v1_7_cpc.csv; covers skincare v0.20, cosmetics v0.21, automotive v0.22),
permutation p (10,000 permutations, seed 111026, two-sided). Fewer than 10 brands: brand means only.
Same labeller exclusions as Part 1 (R04 after the cut-off).

Usage: python3 part2_v1_11_paperB.py IDENTITY_CSV V1_7_CPC_CSV SAMPLE_CSV OUT_JSON
"""
import csv, json, sys, random, hashlib
from collections import defaultdict
from statistics import mean

EXCLUDED = {"R04"}
STUDENTS = {f"R{i:02d}" for i in range(1, 9)}
SUB_OF_CAT = {"skincare": "v0.20", "cosmetics": "v0.21", "automotive": "v0.22"}
SEED, NPERM, MIN_RATERS, MIN_BRANDS = 111026, 10000, 3, 10


def ranks(x):
    o = sorted(range(len(x)), key=lambda i: x[i])
    r = [0.0] * len(x)
    i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and x[o[j + 1]] == x[o[i]]:
            j += 1
        for k in range(i, j + 1):
            r[o[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def pearson(a, b):
    ma, mb = mean(a), mean(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5
    return num / den if den else float("nan")


def spearman_perm(h, il):
    rh, ri = ranks(h), ranks(il)
    rho = pearson(rh, ri)
    rng = random.Random(SEED)
    ri2 = list(ri)
    hits = 0
    for _ in range(NPERM):
        rng.shuffle(ri2)
        if abs(pearson(rh, ri2)) >= abs(rho) - 1e-12:
            hits += 1
    return rho, (hits + 1) / (NPERM + 1)


def main(idp, ilp, samp, outp):
    rows = [r for r in csv.DictReader(open(idp)) if r["student_id"] not in EXCLUDED]
    # brand -> omnibus substrates it appears in within the Paper B sample (F block)
    subs = defaultdict(set)
    for r in csv.DictReader(open(samp)):
        s = SUB_OF_CAT.get(r["category_label"])
        if s and r["block"] == "F":
            subs[r["brand_display"]].add(s)
    il = {}
    for r in csv.DictReader(open(ilp)):
        il[(r["substrate"], r["brand"])] = float(r["R_cult_total"]) - float(r["R_cat_total"])

    def brand_scores(who):
        s = defaultdict(list)
        for r in rows:
            if r["skipped_part2"] == "TRUE" or not r["self"] or not r["others"] or not who(r["student_id"]):
                continue
            s[r["brand"]].append((int(r["self"]) + int(r["others"])) / 2)
        return s

    out = {"inputs": {"identity_sha256": hashlib.sha256(open(idp, "rb").read()).hexdigest(),
                      "v1_7_cpc_sha256": hashlib.sha256(open(ilp, "rb").read()).hexdigest()},
           "labellers_answering": sorted({r["student_id"] for r in rows if r["skipped_part2"] != "TRUE"}),
           "labellers_skipped": sorted({r["student_id"] for r in rows if r["skipped_part2"] == "TRUE"})}
    for name, who in [("pooled", lambda c: True), ("students", lambda c: c in STUDENTS),
                      ("prolific", lambda c: c not in STUDENTS)]:
        s = brand_scores(who)
        qual = {b: v for b, v in s.items() if len(v) >= MIN_RATERS}
        pairs = []
        for b, v in sorted(qual.items()):
            ss = sorted(subs.get(b, ()))
            vals = [il[(x, b)] for x in ss if (x, b) in il]
            if vals:
                pairs.append((b, mean(v), mean(vals), len(v), ss))
        res = {"brands_rated": len(s), "brands_qualifying": len(qual), "brands_with_IL": len(pairs),
               "brand_means": {b: {"human": round(mean(v), 3), "n": len(v)} for b, v in sorted(qual.items())},
               "pairs": [{"brand": b, "human": round(h, 3), "IL_direct": i, "n": n, "substrates": ss} for b, h, i, n, ss in pairs]}
        if len(pairs) >= MIN_BRANDS:
            rho, p = spearman_perm([p[1] for p in pairs], [p[2] for p in pairs])
            res["spearman_rho"], res["perm_p"] = round(rho, 4), round(p, 4)
        else:
            res["note"] = f"fewer than {MIN_BRANDS} brands with IL: brand means only"
        out[name] = res
    json.dump(out, open(outp, "w"), indent=1, ensure_ascii=False)
    for k in ("pooled", "students", "prolific"):
        print(k, {x: out[k].get(x) for x in ("brands_rated", "brands_qualifying", "brands_with_IL", "spearman_rho", "perm_p", "note")})


if __name__ == "__main__":
    main(*sys.argv[1:5])
