"""Reads the scorer's output of v0.67 and refuses anything missing, altered or made up. Written on December 24, 2026, before the scoring.

A file is accepted as REAL only with --released and the study folder, and only if
  - it carries no MADE_UP mark, and it is the file committed in that folder's repository, byte for byte;
  - the scorer in that folder is the locked one (lock manifest);
  - the search values in its unit table are those of the folder's data/search_interest.csv.
Every file, real or made up, must also
  - be complete, with finite numbers and all 96 units of the locked registries;
  - be reproduced, figure by figure, by the locked scorer from its own unit table (so a number typed by hand is refused).
A made-up file must say so in the key MADE_UP; everything built from it is watermarked."""
import csv
import hashlib
import json
import math
import subprocess
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
STUDY = ROOT / "osf/v67"
sys.dont_write_bytecode = True
sys.path.insert(0, str(STUDY / "scripts"))
import score_brand_size as S  # noqa: E402

FIVE_OUT = {"CAR24", "CAR32", "CHN19", "CHN47", "CHN48"}          # left before any search volume (DEVIATIONS.md, Entry 2)
ANSWERS = {"CAR": 108, "QSR": 54}
BARS = (0.0, 0.2, 0.4)
SECONDARY = ("units_never_scored_before", "cars_only", "chains_only", "standing_questions", "other_three_questions", "search_over_52_weeks",
             "without_estimated_sales", "without_low_search_index", "without_agency_ties")
GRID = ("1.0", "0.95", "0.9", "0.85", "0.8", "0.75", "0.7", "0.65", "0.6", "0.55", "0.5")
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()      # noqa: E731


class Refused(SystemExit):
    def __init__(self, why):
        super().__init__("REFUSED: " + why)


def need(ok, why):
    if not ok:
        raise Refused(why)


def read(path):
    """JSON without NaN or Infinity, and without a key given twice."""
    def bad(x):
        raise Refused(f"{Path(path).name} holds {x}")

    def once(pairs):
        need(len({k for k, _ in pairs}) == len(pairs), f"{Path(path).name} gives a key twice")
        return dict(pairs)
    need(Path(path).exists(), f"{path} does not exist")
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"), parse_constant=bad, object_pairs_hook=once)
    except json.JSONDecodeError as e:
        raise Refused(f"{Path(path).name} is not complete JSON ({e})") from None


def registry():
    out = {}
    for f in ("cars", "fast_food_chains"):
        with open(STUDY / f"registries/{f}.csv", encoding="utf-8", newline="") as fh:
            out.update({r["unit_id"]: r for r in csv.DictReader(fh)})
    return out


REG = registry()
NAME = {k: v["brand"].replace("'", "\u2019") for k, v in REG.items()}


def check_table(rows):
    need(isinstance(rows, list) and len(rows) == 96, "the unit table does not hold 96 units")
    need({r.get("unit_id") for r in rows} == set(REG), "the unit table is not the locked registry")
    for r in rows:
        g, u = REG[r["unit_id"]], r["unit_id"]
        need(r["category"] == g["category"] and r["size"] == -float(g["size_rank"]), f"{u}: category or sales rank is not the registry's")
        need([r["estimate"], r["scored_before"], r["agency_tie"]] == [g[k] == "1" for k in ("estimate", "scored_before", "agency_tie")], f"{u}: marks are not the registry's")
        for k in ("inc_all", "inc_standing", "inc_other"):
            x = r.get(k)
            need(isinstance(x, (int, float)) and math.isfinite(x) and 0 <= x <= 1, f"{u}: {k} is missing or out of range")
        n = r["inc_all"] * ANSWERS[r["category"]]
        need(abs(n - round(n)) < 1e-6, f"{u}: the naming rate is not a count out of {ANSWERS[r['category']]} answers")
        need(abs(r["inc_all"] - (r["inc_standing"] + r["inc_other"]) / 2) < 1e-9, f"{u}: the naming rate is not the mean of its two halves")
        for k in ("search_4w", "search_52w", "index_4w"):
            need(k in r and (r[k] is None or math.isfinite(r[k])), f"{u}: {k} is missing")


def reproduce(res, rows):
    """The whole result from the unit table, with the locked scorer."""
    again = json.loads(json.dumps(S.score(rows)))
    given = {k: v for k, v in res.items() if k not in ("unit_table", "MADE_UP")}
    need(set(given) == set(again), "the result file has other parts than the scorer writes: " + ", ".join(sorted(set(given) ^ set(again))))
    for k in again:
        need(again[k] == given[k], f"'{k}' is not what the locked scorer gives from the unit table")


def check_13(w, res, rows):
    for k in ("units_named", "n", "question_2", "would_read", "registered_result", "points_another_way"):
        need(k in w, f"the reading without 13 brands has no '{k}'")
    out = {r["unit_id"] for r in rows if r["agency_tie"]} | {"CHN06", "CHN09"}
    keep = [r for r in S.complete(rows) if r["unit_id"] not in out]
    b = json.loads(json.dumps(S.analyze(keep)["beyond_size"]))
    need(w["n"] == len(keep) and w["question_2"] == b, "the reading without 13 brands is not reproduced from the unit table")
    q = res["question_2_all"]
    need(w["would_read"] == b["result"] and w["registered_result"] == q["result"] and w["points_another_way"] == ((b["result"], b["grade"]) != (q["result"], q["grade"])),
         "the labels of the reading without 13 brands do not fit its figures")


def check_released(path, w13, folder, rows):
    folder = Path(folder).resolve()
    need(Path(path).resolve() == folder / "v67_results.json" and Path(w13).resolve() == folder / "v67_reading_without_13.json", "a released build reads the two files in the study folder itself")
    listed = dict(reversed(x.split(maxsplit=1)) for x in (STUDY / "prereg/LOCK_MANIFEST.sha256").read_text().splitlines())
    for base in (folder, STUDY):
        need(sha(base / "scripts/score_brand_size.py") == listed["scripts/score_brand_size.py"], "the scorer is not the locked one")
    for f in (path, w13):
        g = subprocess.run(["git", "-C", str(folder), "show", f"HEAD:./{Path(f).name}"], capture_output=True)
        need(g.returncode == 0 and g.stdout == Path(f).read_bytes(), f"{Path(f).name} is not committed in the study's repository as it stands")
    with open(folder / "data/search_interest.csv", encoding="utf-8", newline="") as fh:
        search = {r["unit_id"]: r for r in csv.DictReader(fh)}
    for r in rows:
        for k in ("search_52w", "search_4w", "index_4w"):
            v = search.get(r["unit_id"], {}).get(k)
            need((float(v) if v not in ("", None) else None) == r[k], f"{r['unit_id']}: {k} is not the collected value")


def num(x, bars=BARS):
    """Two decimals, half up from full precision; more when rounding would hide the side of a bar."""
    need(x is not None and math.isfinite(x), "a figure is missing")
    for d in range(2, 6):
        s = Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
        if all((float(s) > b) == (x > b) and (float(s) < b) == (x < b) for b in bars):
            break
    return str(abs(s)) if s == 0 else str(s).replace("-", "\u2212")


def pct(x):
    need(x is not None and math.isfinite(x), "a share is missing")
    return f"{Decimal(repr(100 * float(x))).quantize(Decimal(1), rounding=ROUND_HALF_UP)}%"


def ci(c, bars=(0.0, 0.2)):
    return None if c[0] is None else f"{num(c[0], bars)} to {num(c[1], bars)}"


def code(b):
    """firm, weak, ruled out or inconclusive, from the scorer's words."""
    if b["result"] == "passed":
        return {"firm": "firm", "holds only if sales measure size well": "weak"}[b["grade"]]
    return {"ruled out at 0.20": "ruled out", "inconclusive": "inconclusive"}[b["result"]]


def groups(rows):
    """The chart, designed before the scoring: each category in three by sales, each third in two by searches; the average share of answers that name a brand."""
    out = []
    parts = {c: np.array_split(sorted((r for r in rows if r["category"] == c), key=lambda r: -r["size"]), 3) for c in ("CAR", "QSR")}
    for i, name in enumerate(("Highest sales", "Middle", "Lowest sales")):
        more, fewer = [], []
        for c in parts:
            third = list(parts[c][i])
            m = float(np.median([r["search_4w"] for r in third]))
            for r in third:
                (more if r["search_4w"] > m else fewer).append(r["inc_all"])
        for lab, x in (("more searches", more), ("fewer searches", fewer)):
            out.append({"sales": name, "searches": lab, "brands": len(x), "mean": float(np.mean(x)) if x else None})
    return out


class Result:
    def __init__(self, results, w13, released=False, folder=None, fast=False):
        r, w = read(results), read(w13)
        for k in ("question_1_cars", "question_2_all", "all_units", "secondary", "low_search_index", "leave_one_out_partial", "dropped_units", "unit_table"):
            need(k in r, f"the result has no '{k}'")
        self.madeup = "MADE_UP" in r
        need(not (released and self.madeup), "this file is marked MADE_UP")
        need(released or self.madeup, "an unmarked file is read only with --released and the study folder")
        need(not (released and fast), "a released build repeats the scoring")
        rows = r["unit_table"]
        check_table(rows)
        if released:
            need(folder is not None, "--released needs the study folder")
            check_released(results, w13, folder, rows)
        if not fast:
            reproduce(r, rows)
            check_13(w, r, rows)
        self.r, self.w, self.sha = r, w, {"results": sha(results), "without_13": sha(w13)}
        self.rows = S.complete(rows)
        self._values()

    def _values(self):
        r, w = self.r, self.w
        a, b, s, u = r["question_1_cars"], r["question_2_all"], r["secondary"], r["all_units"]
        need(set(s) == set(SECONDARY) and all(s[k] for k in SECONDARY), "a registered secondary reading is missing")
        w52, t11, t13, nb = s["search_over_52_weeks"]["beyond_size"], s["without_agency_ties"], w["question_2"], s["units_never_scored_before"]
        sh = a["share_of_rank_variance"]["0.72"]
        zero = {c: sum(x["inc_all"] == 0 for x in self.rows if x["category"] == c) for c in ("CAR", "QSR")}
        f = b["above_zero_down_to_reliability"]
        self.q1, self.q2, self.share = a["result"], code(b), a["share_result"]
        self.exp1, self.exp2 = a["label"] != "registered test", b["label"] != "registered test"
        self.w52, self.t11, self.t13 = code(w52), code(t11["beyond_size"]), code(t13)
        self.differ = self.w52 != self.q2
        need(FIVE_OUT <= set(r["dropped_units"]), "the five units of Entry 2 have not left the analysis")
        self.lost = [NAME[x] for x in sorted(set(r["dropped_units"]) - FIVE_OUT)]
        self.low = {c: [NAME[x] for x in r["low_search_index"][c]] for c in ("CAR", "QSR")}
        self.flip = f if self.q2 in ("firm", "weak") else None
        self.no_ci = b["ci95"][0] is None
        self.neg1, self.neg2 = a["ci95"][1] < 0, not self.no_ci and b["ci95"][1] < 0
        self.loo = r["leave_one_out_partial"]
        self.nc = b["partial"] is None                                          # Entry 8: the corrected partial has no value at 0.80
        need(self.nc or self.loo is not None, "the leave-one-out range is missing")
        need(not self.nc or (self.q2 == self.w52 == self.t11 == self.t13 == "inconclusive" and not self.exp1 and not self.exp2 and self.q1 == "between" and self.loo is None
                             and all(z["partial"] is None for z in (w52, t11["beyond_size"], t13))), "this mix of values without a figure has no text: write it by hand")
        need(a["ci95"][0] is not None, "the first interval is missing")
        self.groups = groups(self.rows)
        g70 = b["by_reliability_of_size"]["0.7"]
        est = lambda x: "no value" if x["partial"] is None else num(x["partial"], (0.0,))      # noqa: E731
        rng = lambda x: ci(x["ci95"]) or "that could not be computed"      # noqa: E731
        self.v = dict(
            n1=str(a["n"]), n2=str(b["n"]), nq=str(u["n_by_category"]["QSR"]), rho=num(a["rho"]), rho_ci=ci(a["ci95"], (0.0,)),
            sh=pct(sh["estimate_if_sales_are_size"]), sh_lo=pct(sh["interval"][0]), sh_hi=pct(sh["interval"][1]),
            p=est(b), p_ci=rng(b), u=est(b["uncorrected"]), u_ci=rng(b["uncorrected"]), p70=est(g70), p70_ci=rng(g70), pval=f"{b['p_one_sided_uncorrected']:.4f}",
            flip=None if f is None else f"{f:.2f}", w52=est(w52), w52_ci=rng(w52), t11=est(t11["beyond_size"]), t11_ci=rng(t11["beyond_size"]), t11_n=str(t11["n"]),
            t13=est(t13), t13_ci=rng(t13), t13_n=str(w["n"]), zero=str(sum(zero.values())), zero_car=str(zero["CAR"]), zero_qsr=str(zero["QSR"]),
            pz_car=pct(u["share_at_zero"]["CAR"]), pz_qsr=pct(u["share_at_zero"]["QSR"]), ns=num(u["search_and_size"], (0.0,)), nx=num(u["search_and_inclusion"], (0.0,)),
            new_n=str(nb["n"]), new=est(nb["beyond_size"]), new_ci=rng(nb["beyond_size"]))
        c = s["chains_only"]["size"]
        self.v.update(all=num(u["size"]["rho"], (0.0,)), all_ci=ci(u["size"]["ci95"], (0.0,)), ch=num(c["rho"], (0.0,)), ch_ci=ci(c["ci95"], (0.0,)),
                      nb=num(nb["size"]["rho"], (0.0,)), nb_ci=ci(nb["size"]["ci95"], (0.0,)))
        if self.nc:
            self.v["sh60"] = pct(a["share_of_rank_variance"]["0.6"]["interval"][1])
            nu = nb["beyond_size"]
            self.v.update(nu=num(nu["uncorrected"]["partial"], (0.0,)), nu_ci=ci(nu["uncorrected"]["ci95"], (0.0,)), nu_bad=pct(nu["by_reliability_of_size"]["0.8"]["undefined_draws"] / 10000))
            self.v["u"] = num(b["uncorrected"]["partial"], (0.0, 0.2))
        if self.nc:                                                             # what the texts of this case say about the data
            need(u["size"]["ci95"][0] > 0 and u["search_and_size"] > .8 ** .5, "the texts of Entry 8 do not fit these figures")
