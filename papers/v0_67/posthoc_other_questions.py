#!/usr/bin/env python3
"""v0.67, after the result (Entry 10): what the margins of v0.75 would mean for the shares of answers in this study. No test and no verdict.

v0.75 measured, in five other categories, how far a brand's share moves with other questions. Its two factors are applied here to the 44 car makes and the 47 chains,
which is an assumption: neither category was in v0.75, and one of the three models was another version there.

posthoc_other_questions.py .../osf/v67 --v075 .../osf/v75/data/v75_verdicts.json      (that file is in folder v75 of osf.io/ec6wh)"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

SHA = "83ba4d2b9fe4ac2c4c8dc244277479f1e9bceabafd1b1a1294c9b9f953bb70d1"      # the results file named on thirdsystem.ai/studies/v0-75
Z, Q = 1.959964, 6


def margin(p, n):
    """Wilson's 95% interval for a share p from n independent answers (the locked formula of v0.75)."""
    mid, half = (p + Z * Z / 2 / n) / (1 + Z * Z / n), Z * np.sqrt(p * (1 - p) / n + Z * Z / 4 / n / n) / (1 + Z * Z / n)
    return [round(float(max(0.0, mid - half)), 4), round(float(min(1.0, mid + half)), 4)]


def main():
    a = argparse.ArgumentParser()
    a.add_argument("folder", type=Path), a.add_argument("--v075", type=Path, required=True)
    a = a.parse_args()
    raw = a.v075.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SHA, "not the published results file of v0.75"
    v = json.loads(raw)
    k, author = v["R_Kappa"]["value"], v["R_Style_in_the_printed_margins"]
    n = 1 / (k / Q + author)
    assert all(abs(x - y) < 2e-4 for p in ("0.0", "0.1", "0.5", "0.9") for x, y in zip(margin(float(p), n), v["R_Margin_by_rate"]["6"][p])), "the margins are not those of v0.75"
    gap = lambda p, q: Z * np.sqrt((p * (1 - p) + q * (1 - q)) / n)      # noqa: E731
    assert abs(gap(.5, .5) - v["R_Widest_gap"]["6"]) < 1e-4
    units = [u for u in json.loads((a.folder / "v67_results.json").read_text())["unit_table"] if u["search_4w"] is not None and u["search_52w"] is not None]
    out = {"note": "Post hoc. No verdict. The factors come from five other categories.", "v0.75": {"results_sha256": SHA, "question_factor": k, "author_term": author, "answers_a_share_is_worth": round(n, 3),
           "share_of_brands_inside_the_margin": v["H_Transfer"].get("held"), "reliability_of_six": v["H_Six"]}, "margin_of_one_half": margin(.5, n), "margin_of_a_brand_never_named": margin(0.0, n), "widest_gap": round(gap(.5, .5), 4)}
    for c, name in (("CAR", "cars"), ("QSR", "chains")):
        r = [u["inc_all"] for u in units if u["category"] == c]
        d = [100 * abs(u["inc_standing"] - u["inc_other"]) for u in units if u["category"] == c and u["inc_all"] >= .10]
        pairs = [(p, q) for i, p in enumerate(r) for q in r[:i] if p + q > 0]
        out[name] = {"n": len(r), "pairs_with_a_named_brand": len(pairs), "pairs_apart": int(sum(abs(p - q) > gap(p, q) for p, q in pairs)), "never_named": sum(p == 0 for p in r),
                     "top": max(r), "margin_of_the_top": margin(max(r), n), "named_in_10_percent_or_more": len(d), "median_move_between_the_two_halves_of_the_questions": round(float(np.median(d)), 2)}
        out[name]["share_of_pairs_apart"] = round(out[name]["pairs_apart"] / len(pairs), 4)
    toyota = next(u for u in units if u["unit_id"] == "CAR01")
    out["example Toyota, by half of the questions"] = [toyota["inc_standing"], toyota["inc_other"]]
    Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
