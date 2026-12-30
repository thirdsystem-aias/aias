"""Non-registered, descriptive: each labeller's ordinal alpha with J1 (registered v1.11 outcomes) and judge-free
attention markers (guide-rule breaks; share of the most common answer on questions 2 and 3).
Usage: python3 per_rater_v1_11_paperB.py LABELS ITEM_KEY PACKETS_ALL JUDGE_RAW OUT_JSON"""
import csv, json, sys, collections
import judge_select_v1_11 as J
from alpha_v1_11_paperB import alpha
TONE = {"+2 · Strongly favorable": 2, "+1 · Favorable": 1, "0 · Neutral or balanced": 0,
        "−1 · Unfavorable": -1, "−2 · Strongly unfavorable": -2}
lab, keyp, pkp, rawp, outp = sys.argv[1:6]
PK = {(r["student_id"], r["position"]): r["item_id"] for r in csv.DictReader(open(pkp))}
key = {r["item_id"]: r["unit_id"] for r in csv.DictReader(open(keyp))}
oc = J.outcomes([json.loads(l) for l in open(rawp)], {"J1": "claude-opus-5-5", "J2": "gpt-6.1-sol"})
per = collections.defaultdict(list)
for r in csv.DictReader(open(lab)):
    per[r["student_id"]].append(r)
out = {}
for c, R in sorted(per.items()):
    pairs = {}
    for r in R:
        u = key[PK[(r["student_id"], r["position"])]]
        o = oc.get(("J1", u, "main"))
        if r["tone"] in TONE and o and o["status"] == J.VALID and o["out"]["refers_to_brand"]:
            pairs[u] = [o["out"]["valence"], TONE[r["tone"]]]
    n = len(R)
    out[c] = {"type": "student" if int(c[1:]) <= 8 else "prolific", "labels": n, "pairs_with_J1": len(pairs),
              "alpha_with_J1": round(alpha(pairs, "ordinal"), 3),
              "exact_with_J1": round(sum(a == b for a, b in pairs.values()) / len(pairs), 3),
              "rule_breaks": round(sum(r["source"] == "No judgment" and r["tone"] not in
                                       ("0 · Neutral or balanced", "Not about this brand") for r in R) / n, 3),
              "q2_top_share": round(collections.Counter(r["both"] for r in R).most_common(1)[0][1] / n, 3),
              "q3_top_share": round(collections.Counter(r["source"] for r in R).most_common(1)[0][1] / n, 3)}
json.dump(out, open(outp, "w"), indent=1)
for c, v in out.items():
    print(c, v["type"][:3], v["pairs_with_J1"], v["alpha_with_J1"], v["rule_breaks"], v["q2_top_share"], v["q3_top_share"])
