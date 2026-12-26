"""facts_v1_09.py: the figures of the design that the registration quotes, worked out from the pinned public files. No figure of the study.

python3 facts_v1_09.py OUT.json

From the lists and size files it takes the numbers of brands and what part of a market each list holds. From the answer files it reads the
columns of the design alone (which model, question, run, category or city an answer belongs to). It never reads which brand an answer names.
"""
import csv
import hashlib
import io
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

import config_v1_09 as K
import inputs_v1_09 as I

DESIGN = {"v40_answers": ("call_id", "slot", "condition", "run", "kind", "category", "probe_id"), "v44_phase_b": ("call_id", "substrate", "model", "condition", "run", "frame_id"),
          "v71_coded": ("call_id", "model", "question", "city", "run"), "v72_coded": ("call_id", "category", "question", "model", "run"), "v73_coded": ("call_id", "category", "question", "model", "run")}


def table(text):
    return list(csv.DictReader(io.StringIO(text)))


def design(key):
    """The design columns of an answer file, and nothing else of it."""
    p = json.loads(K.INPUTS.read_text())["files"][key]
    r = subprocess.run(["git", "show", f"{p['commit']}:{p['path']}"], cwd=K.ROOT, capture_output=True)
    if r.returncode or hashlib.sha256(r.stdout).hexdigest() != p["sha256"]:
        sys.exit(f"REFUSED: {key} is not the pinned file")
    return [{c: row[c] for c in DESIGN[key]} for row in csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))]


def shape(rows, model="model", question="question"):
    ids = {r["call_id"] for r in rows}
    return {"answers": len(ids), "models": len({r[model] for r in rows}), "questions": len({r[question] for r in rows}), "runs_of_a_model": len({(r[model], r["run"]) for r in rows})}


def facts():
    f = {}
    air = [r for r in table(I.public("v40_airlines")) if r["in_registry"] == "True"]
    codes = {r["code"] for r in air}
    units = {(r["holder"] if r["holder"] in codes else r["code"]): float(r["holder_share_pct"]) for r in air if (r["holder"] if r["holder"] in codes else r["code"]) == r["code"]}
    banks = {r["HOLDER"]: float(r["share_pct"]) for r in table(I.public("v40_banks")) if r["in_registry"] == "True"}
    f["airlines"] = {"brands": len(units), "list_part_of_market": sum(units.values()) / 100, "largest_part_of_list": max(units.values()) / sum(units.values()), "three_part_of_list": sum(sorted(units.values())[-3:]) / sum(units.values())}
    f["airlines"]["lead_points"] = sorted(units.values())[-1] - sorted(units.values())[-2]
    f["banks"] = {"brands": len(banks), "list_part_of_market": sum(banks.values()) / 100, "largest_part_of_list": max(banks.values()) / sum(banks.values()), "three_part_of_list": sum(sorted(banks.values())[-3:]) / sum(banks.values())}
    a = [r for r in design("v40_answers") if r["kind"] == "recommendation" and r["condition"] == "S0" and r["slot"] in K.V40_SLOTS]
    for cat in ("airline", "bank"):
        f[cat + "s"].update(shape([r for r in a if r["category"] == cat], "slot", "probe_id"))
    miles = {r["code"]: float(r["brand_share_pct"]) for r in table(I.public("v40_airlines"))}
    again = [miles[c] for c in K.AIRLINES_AGAIN.values()]
    f["airlines_december"] = dict(shape([r for r in design("v73_coded") if r["category"] == "airlines"]), brands=len(again), list_part_of_market=sum(again) / 100)
    # cities
    place = {r["city"]: r["place"] for r in table(I.public("v71_cities"))}
    size, part, largest = {c: {} for c in place}, {c: 0.0 for c in place}, {c: 0.0 for c in place}
    for r in table(I.public("v71_pairs")):
        zz = float(r["share"])
        if zz > 0:
            part[r["city"]] += zz
            largest[r["city"]] = max(largest[r["city"]], zz)
            if r["name_clash"] == "0":
                size[r["city"]][r["bank"]] = zz
    enough = [c for c in place if len(size[c]) >= K.MIN_BRANDS]
    used = [c for c in enough if sum(size[c].values()) >= K.CITY_LIST_PART]
    sure = [c for c in used if largest[c] >= 1 - part[c] and largest[c] == max(size[c].values())]
    per_city = Counter(r["city"] for r in design("v71_coded") if r["city"])
    parts = sorted(sum(size[c].values()) for c in used)
    f["cities"] = {"cities": len(place), "panel_banks": len({r["bank"] for r in table(I.public("v71_pairs"))}), "with_enough_listed_banks": len(enough), "used": len(used), "used_at_50": sum(1 for c in enough if sum(size[c].values()) >= 0.50), "used_at_70": sum(1 for c in enough if sum(size[c].values()) >= 0.70), "largest_bank_surely_listed": len(sure), "answers_a_city": sorted(set(per_city.values())),
                   "listed_banks_in_a_used_city": [min(len(size[c]) for c in used), max(len(size[c]) for c in used)], "list_part_lowest": parts[0], "list_part_middle": parts[len(parts) // 2], "list_part_highest": parts[-1]}
    # groups with rough size figures
    rough = {}
    for key, col, kinds in (("v72", "liters", K.V72_KINDS), ("v73", "sales", K.V73_KINDS)):
        d = design(key + "_coded")
        for kind in kinds:
            rough[kind] = dict(shape([r for r in d if r["category"] == kind]), brands=sum(1 for r in table(I.public(key + "_brands")) if r["category"] == kind and float(r[col]) > 0), study="v0." + key[1:])
    d = [r for r in design("v44_phase_b") if r["condition"] == "S0"]
    for kind, (_, unit) in sorted(K.V44_KINDS.items()):
        rough[kind] = dict(shape([r for r in d if r["substrate"] == kind], question="frame_id"), brands=sum(1 for r in table(I.public("v44_" + kind)) if r["tier"] != "G" and r["metric_unit"].startswith(unit)), study="v0.44")
    f["rough"] = {"groups": len(rough), "used": sum(1 for v in rough.values() if v["brands"] >= K.MIN_BRANDS), "brands": [min(v["brands"] for v in rough.values()), max(v["brands"] for v in rough.values())], "by_group": rough}
    f["inputs"] = {"files": len(json.loads(K.INPUTS.read_text())["files"]), "answer_files": len(I.ANSWERS)}
    return f


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    Path(sys.argv[1]).write_text(json.dumps(facts(), indent=1, sort_keys=True) + "\n")
    print("written:", sys.argv[1])
