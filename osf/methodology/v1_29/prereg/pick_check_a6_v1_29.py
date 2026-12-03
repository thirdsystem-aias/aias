"""v1.29 (proposed) pick check for A6 (read-only; Presence data only). DRAFT r0.

Reads v0.40's published coded answers and mention rows (no search record, no
source, no citation field is opened) and counts, per registry entity, the
answered search-on (S1) recommendation answers of the current arm that name it
(m_b). g_b (grounded answers naming b) is at most m_b, so the counts give an
upper bound on how many units a floor on g_b can rate.

Usage: python3 -I pick_check_a6_v1_29.py <v40_coded_answers.csv> <v40_mentions.csv> > pick_check_a6_v1_29.json
Inputs used for r0: branch v0.40-report-r3, osf/v40/data/ (SHA-256 cd5bd026...9468 and 0a83b397...fffe).
"""
import csv
import json
import sys
from collections import defaultdict


def main(coded_path, mentions_path):
    answers = {}
    with open(coded_path, newline="") as fh:
        for r in csv.DictReader(fh):
            answers[r["call_id"]] = r
    s1_rec = {cid: r for cid, r in answers.items()
              if r["arm"] == "C" and r["condition"] == "S1" and r["kind"] == "recommendation"}
    s1_status = {cid: r for cid, r in answers.items()
                 if r["arm"] == "C" and r["condition"] == "S1" and r["kind"] == "status"}
    per_cat = defaultdict(int)
    per_cat_model = defaultdict(int)
    for r in s1_rec.values():
        per_cat[r["category"]] += 1
        per_cat_model[(r["category"], r["slot"])] += 1
    named = defaultdict(set)   # entity -> set of call_ids (non-ambiguous mentions)
    kinds = {}
    cats = {}
    with open(mentions_path, newline="") as fh:
        for m in csv.DictReader(fh):
            cid = m["call_id"]
            if cid not in s1_rec:
                continue
            if m["ambiguous"] == "True":
                continue
            named[m["entity"]].add(cid)
            kinds[m["entity"]] = m["kind"]
            cats[m["entity"]] = s1_rec[cid]["category"]
    rows = []
    for e, cids in named.items():
        models = {s1_rec[c]["slot"] for c in cids}
        rows.append({"entity": e, "kind": kinds[e], "category": cats[e],
                     "m_b": len(cids), "models_naming": len(models)})
    rows.sort(key=lambda x: (x["category"], -x["m_b"], x["entity"]))
    out = {"s1_recommendation_answers": len(s1_rec),
           "s1_status_answers": len(s1_status),
           "s1_recommendation_answers_per_category": dict(per_cat),
           "s1_recommendation_answers_per_category_model": {f"{k[0]}|{k[1]}": v for k, v in sorted(per_cat_model.items())},
           "entities_named": rows}
    for floor in (3, 6):
        for kind in ("current", "ghost"):
            for cat in sorted(per_cat):
                n = sum(1 for r in rows if r["kind"] == kind and r["category"] == cat
                        and r["m_b"] >= floor and r["models_naming"] >= 2)
                out[f"upper_bound_rated_{kind}_{cat}_floor{floor}_2models"] = n
    json.dump(out, sys.stdout, indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
