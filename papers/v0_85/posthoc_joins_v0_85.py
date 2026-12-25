#!/usr/bin/env python3
"""posthoc_joins_v0_85.py -- a check made after the result of v0.85 (Entry 4), outside the registration. Which figures move if names that were left outside the list are
counted with their owner? The study's own scorer works out every figure again from changed codes. No file of the study is written or changed.
Usage: posthoc_joins_v0_85.py DATA      DATA holds v85_coded.csv and v85_verdicts.json; writes posthoc_joins_v0_85.json beside this file. The two rank correlations need
the survey's table, which isn't public, so they are left out."""
import csv
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "osf/v85/scripts"))
import score_v0_85 as S  # noqa: E402

TWO = {("hotels", "kimpton"): "IHG", ("hotels", "westin"): "Marriott"}
CARS = {("cars", x): "Volkswagen" for x in ("golf", "jetta", "passat", "new beetle")}
ALL = {**TWO, **CARS, ("hotels", "six senses"): "IHG", ("hotels", "miraval"): "Hyatt"}
KEEP = ("label", "lift", "own_idea", "other_ideas", "lift_median", "lines_with_a_lift_of_25_points", "lift_if_kinds_weigh_the_same", "lift_by_kind", "lift_by_model", "lift_by_idea", "leader", "leader_less_owner", "checkable", "checkable_less_other",
        "label_without_each_kind", "lift_without_cars_and_fast_food", "label_without_cars_and_fast_food", "lines_known", "fame_by_type", "leaders")
LABELS = ("label", "leader", "checkable", "label_without_each_kind", "label_without_cars_and_fast_food", "lines_known", "leaders")


def joined(rows, joins):
    out = []
    for r in rows:
        n = [joins.get((r["kind"], x[7:]), x) if x.startswith("other: ") else x for x in r["names"].split("; ")] if r["names"] else []
        out.append({**r, "answered": int(r["answered"]), "names": "; ".join(dict.fromkeys(n))})
    return out


def figures(rows):
    v = S.verdicts(rows, {x["unit"]: i for i, x in enumerate(S.file("lines_v0_85.csv"))})      # any numbers in place of people's scores; the figures that use them are dropped
    return {k: v[k] for k in KEEP}


def main(data):
    rows = list(csv.DictReader((data / "v85_coded.csv").open(encoding="utf-8", newline="")))
    real = json.loads((data / "v85_verdicts.json").read_text(encoding="utf-8"))
    f = {"as_scored": figures(joined(rows, {})), "two_hotels": figures(joined(rows, {**TWO, **CARS})), "all_joined": figures(joined(rows, ALL))}
    assert all(f["as_scored"][k] == real[k] for k in KEEP), "the scorer doesn't give the public figures again"
    names = {" / ".join(k): sum("other: " + k[1] in r["names"].split("; ") for r in rows if r["kind"] == k[0]) for k in ALL}
    same = all(x[k] == f["as_scored"][k] for x in f.values() for k in LABELS)
    out = {"what": "A check made after the result, outside the registration (DEVIATIONS.md, Entry 4).", "answers_with_the_name": names, "counted_with": {" / ".join(k): b for k, b in ALL.items()},
           "two_hotels_is": "Kimpton and Westin and the four Volkswagen models", "labels_the_same": same, **f}
    (HERE / "posthoc_joins_v0_85.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    p = lambda x: " ".join(f"{100 * y:.1f}" for y in x)      # noqa: E731
    print("labels the same:", same, names)
    for k, x in f.items():
        print(f"{k:11s} lift {p(x['lift'])} | hotels {100 * x['lift_by_kind']['hotels']:.1f} | leader less owner {p(x['leader_less_owner'])} | checkable less other {p(x['checkable_less_other'])} | alone {100 * x['fame_by_type']['line'][1]:.1f}")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
