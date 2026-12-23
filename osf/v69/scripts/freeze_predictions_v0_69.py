#!/usr/bin/env python3
"""freeze_predictions_v0_69.py -- writes down, before any answer exists, who should get the sale of each brand.

From study v1.37's locked result and its pinned archive (12 categories; headphones are left out, see the pre-registration):
  rival    v1.37's first "closer than size" brand (its published rival table), blank where that table lists none
  rivals3  all of that table's brands (up to three)
  biggest  the remaining brand named most often in v1.37's answers; big3 the three most named
  beside   the brand most often named in the same answer
Rite Aid closed its last stores in October 2025. It is left out as a missing brand and as a rival; the next brand on
v1.37's list, if any, takes its place. Run inside a checkout of branch v1.37 at commit b76531ab.  Usage: freeze_predictions_v0_69.py V137_FOLDER OUT.csv
"""
import csv
import json
import sys

sys.dont_write_bytecode = True
D = sys.argv[1].rstrip("/") + "/"
sys.path.insert(0, D + "scripts")
import archive_inputs as I   # noqa: E402
import numpy as np   # noqa: E402
import score_v1_37 as S   # noqa: E402

CLOSED = {"Rite Aid"}
table = json.load(open(D + "outputs/v137_results.json", encoding="utf-8"))["rivals"]
data, reg = I.naming(), I.product_registry()
name = {(c, u): d["name"] for c, us in reg.items() for u, d in us.items()}
name.update({(c, x["unit_id"]): x["brand"] for c, us in I.service_coder()[1].items() for x in us})
tied, out = I.coi_units(reg), []
for c, ans in data.items():
    if c == "v0.19":
        continue
    br = [b for b in S.rated(ans, both=True) if name[c, b] not in CLOSED]
    Y = S.matrix(ans, br)[0]
    O, size, ids = Y.T @ Y, Y.mean(0), {name[c, b]: b for b in br}
    for i, b in enumerate(br):
        rest = [j for j in range(len(br)) if j != i]
        big = sorted(rest, key=lambda j: (-size[j], br[j]))
        near = [ids[x[1]] for x in table[c][name[c, b]]["closer_than_size"] if x[1] not in CLOSED]
        out.append({"category": c, "unit": b, "brand": name[c, b], "naming_rate": round(float(size[i]), 6), "tied": int((c, b) in tied),
                    "rival": near[0] if near else "", "rivals3": "|".join(near), "biggest": br[big[0]], "big3": "|".join(br[j] for j in big[:3]),
                    "beside": br[min(rest, key=lambda j: (-O[i, j], br[j]))]})
with open(sys.argv[2], "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]))
    w.writeheader()
    w.writerows(out)
print(len(out), "brands,", sum(bool(r["rival"]) for r in out), "with a predicted rival,", sum(r["rival"] == r["biggest"] for r in out), "where it is the biggest,",
      sum(r["beside"] == r["biggest"] for r in out), "where beside is the biggest")
