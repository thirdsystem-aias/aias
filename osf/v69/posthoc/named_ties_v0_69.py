#!/usr/bin/env python3
"""Post hoc, 23 December 2026, after the result (deviation entry 3): both comparisons of v0.69 without every brand that the Declarations
tie by name to the author's employer or its group.

The registered run without tied brands knew of agency work only. This one takes any tie of any kind that section 7 of the
registration or entry 3 attaches to one of the 115 brands, retail channels included, as in v0.70's declared run. It was chosen
after the result was known and carries no verdict: the label says how the same rule would read. It uses the functions of the
locked scorer and changes nothing in it. Writes named_ties_v0_69.json here. Usage: python3 osf/v69/posthoc/named_ties_v0_69.py"""
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
os.environ["AIAS_ROOT"] = str(ROOT)
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "osf/v69/scripts"))
import config_v0_69 as K  # noqa: E402
import score_v0_69 as S  # noqa: E402

NAMED = {"BMW", "Ford", "Hyundai", "Mercedes-Benz", "Toyota", "Eucerin", "Nationwide", "Choice Hotels", "IHG", "Marriott", "Hilton", "Kroger", "Starbucks", "Dunkin'", "Burger King", "Subway", "Popeyes",
         "McDonald's", "Macy's", "Kroger Pharmacy", "CVS Pharmacy", "Express Scripts", "Walmart Pharmacy", "Costco Pharmacy", "Walgreens"}


def main():
    pred, rows = S.read(K.PREREG / "predictions_v0_69.csv"), S.read(K.DATA / "v69_coded.csv")
    free = [p for p in pred if p["brand"] not in NAMED]          # they leave as missing brands, as rivals and as the most-named brand, as in the registered run
    assert len(pred) - len(free) == len(NAMED), "a named brand is missing from the 115"
    ok = {(p["category"], p["unit"]) for p in free}
    biggest = lambda p: min((q for q in free if q["category"] == p["category"] and q["unit"] != p["unit"]), key=lambda q: (-float(q["naming_rate"]), q["unit"]))["unit"]      # noqa: E731
    left = [{**p, "rival": p["rival"] if (p["category"], p["rival"]) in ok else "", "biggest": biggest(p)} for p in free if sum(q["category"] == p["category"] for q in free) > 1]
    us = S.units(left, S.shares(rows))
    r = S.intervals(us)
    out = {"note": "Post hoc, 23 December 2026. No registered result changes.", "brands_left_out": sorted(NAMED), "brands": len(us), "share_rival": r["share_rival"], "share_rival_elsewhere": r["share_rival_elsewhere"],
           "share_biggest": r["share_biggest"], "lift": r["lift"], "rival_minus_biggest": r["rival_minus_biggest"], "reads_as": [S.label_rival(r), S.label_versus(r["rival_minus_biggest"])]}
    (HERE / "named_ties_v0_69.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    main()
