#!/usr/bin/env python3
"""build_probes_v0_69.py -- writes the 232 questions from the frozen list of brands and the wording in config_v0_69.py.
--write   prereg/probes_v0_69.jsonl      --names V137_FOLDER   prereg/names_v0_69.csv, from v1.37's pinned registries"""
import csv
import json
import sys

import config_v0_69 as K


EXTRA = [("CVF", "CVF12", "Pilot"), ("PHA", "PHA04", "Optum"), ("v0.21", "L'Oréal Paris", "Loreal"), ("QSR", "QSR01", "Mc Donald's")]


def build():
    out = []
    for p in csv.DictReader(open(K.PREREG / "predictions_v0_69.csv", encoding="utf-8")):
        _, kind, first = K.CATEGORIES[p["category"]]
        for w, t in (("w1", first + K.ASK), ("w2", K.SECOND)):
            out.append({"substrate": p["category"], "phase": "B", "probe_id": f"{p['category']}-{p['unit']}-{w}", "brand_id": p["unit"], "brand": p["brand"],
                        "frame_id": w, "system": None, "prompt": t.format(b=p["brand"], kind=kind)})
    if len(out) != K.N_PROBES or len({p["prompt"] for p in out}) != len(out):
        sys.exit("wrong number of questions, or a repeated one")
    return out


def names(folder):
    """Every registry brand of the twelve categories with its accepted names. In the answers of this study a short name can
    only mean the brand, so v1.36's ambiguous forms ("MAC", "L'Oreal") are accepted too."""
    sys.dont_write_bytecode = True
    sys.path.insert(0, folder.rstrip("/") + "/scripts")
    import archive_inputs as I
    rows = []
    for c, us in I.product_registry().items():
        if c in K.CATEGORIES:
            extra = [r for r in csv.DictReader(open(I.FORMS_FILE, encoding="utf-8")) if "v0." + r["substrate"][1:] == c]
            for u, d in us.items():
                for n in dict.fromkeys([d["name"], *d["aliases"], *[r["form"] for r in extra if r["brand"] == d["name"]]]):
                    rows.append({"category": c, "unit": u, "brand": d["name"], "name": n})
    for c, us in I.service_coder()[1].items():
        for x in us:
            for n in dict.fromkeys([x["brand"], *x["aliases"]]):
                rows.append({"category": c, "unit": x["unit_id"], "brand": x["brand"], "name": n})
    for c, u, n in EXTRA:                                           # everyday spellings found missing in the review before the lock
        rows.append({"category": c, "unit": u, "brand": next(r["brand"] for r in rows if (r["category"], r["unit"]) == (c, u)), "name": n})
    return rows


if __name__ == "__main__":
    if sys.argv[1:] == ["--write"]:
        q = build()
        (K.PREREG / "probes_v0_69.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in q), encoding="utf-8")
        print(len(q), "questions")
    elif len(sys.argv) == 3 and sys.argv[1] == "--names":
        r = names(sys.argv[2])
        with open(K.PREREG / "names_v0_69.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(r[0]))
            w.writeheader()
            w.writerows(r)
        print(len(r), "names of", len({(x["category"], x["unit"]) for x in r}), "brands")
    else:
        sys.exit(__doc__)
