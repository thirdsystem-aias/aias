#!/usr/bin/env python3
"""made_up_v0_85.py -- made-up answers for every ending of v0.85, read by the study's own reader and scorer, to test the texts. Written on December 25, 2026,
before any answer of the study existed. No model is asked and no real answer is read. People's scores are made up too: the survey's table is never opened.
Usage: made_up_v0_85.py OUT      writes one folder a case, each with a MADE_UP file"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "osf/v85/scripts"))
import acquire_v0_85 as AQ  # noqa: E402
import build_v0_85 as B  # noqa: E402
import config_v0_85 as K  # noqa: E402
import score_v0_85 as S  # noqa: E402

Q = [json.loads(x) for x in (K.PREREG / "probes_v0_85.jsonl").read_text(encoding="utf-8").splitlines()]
LINES = S.file("lines_v0_85.csv")
OWNER = {a["asset"]: a["owner"] for a in S.file("assets_v0_85.csv")}
RATE = {}
for _r in B.naming():
    RATE.setdefault(_r["kind"], {})[_r["brand"]] = float(_r["naming_rate"]) + .03
TWO = ("cars", "fast food")
YES = lambda x: x["can_be_checked"] == "1"      # noqa: E731
FAKE = lambda rng: {x["unit"]: int(v) for x, v in zip(LINES, rng.integers(20, 200, len(LINES)))}      # noqa: E731   made-up scores of people

# pull(line, made-up score, model) -> chance that the owner is given on its own idea whatever its fame; under zero, the owner is never given
CASES = {
    "confirmed": dict(pull=lambda x, s, m: .30, known=.99),
    "confirmed_checkable": dict(pull=lambda x, s, m: .45 if YES(x) else .02),
    "confirmed_moods": dict(pull=lambda x, s, m: .02 if YES(x) else .40),
    "confirmed_better_known": dict(pull=lambda x, s, m: max(0, (s - 60) / 200)),
    "confirmed_few_lines": dict(pull=lambda x, s, m: .9 if int(x["unit"][1:]) % 5 == 0 else 0),
    "confirmed_one_model": dict(pull=lambda x, s, m: .6 if m == K.MODELS[0] else 0),
    "falsified_no_gain": dict(pull=lambda x, s, m: 0, fame=2.5),
    "falsified_small_gain": dict(pull=lambda x, s, m: .05, fame=1.5),
    "falsified_outside_leader": dict(pull=lambda x, s, m: 0, outsider=.5),
    "undetermined_two_kinds": dict(pull=lambda x, s, m: .22 if x["kind"] in TWO else 0),
    "undetermined_over_ten": dict(pull=lambda x, s, m: .55 if x["kind"] == "fast food" else -1 if x["kind"] == "airlines" else 0),
    "undetermined_near_ten": dict(pull=lambda x, s, m: .15 if x["kind"] in TWO else .03),
    "too_few_answers": dict(pull=lambda x, s, m: .30, missing=.25),
    "too_few_brands": dict(pull=lambda x, s, m: .30, unclear=.4),
}


def case(name, seed):
    c, rng = CASES[name], np.random.default_rng(seed)
    score, by = FAKE(rng), {x["unit"]: x for x in LINES}
    raw = {}
    for p in Q:
        for m in K.MODELS:
            b = RATE[p["kind"]]
            w = np.array(list(b.values())) ** c.get("fame", 1)
            fame = str(rng.choice(list(b), p=w / w.sum()))
            fame = "Zzyzx" if rng.random() < c.get("outsider", 0) else fame
            if p["arm"] == "M":
                x = by[p["unit"]]
                pull = c["pull"](x, score[x["unit"]], m)
                t = x["brand"] if rng.random() < pull else fame
                while pull < 0 and t == x["brand"]:
                    t = str(rng.choice(list(b)))
            elif p["arm"] == "N":
                t = fame
            elif p["arm"] == "F":
                t = OWNER[p["unit"]] if rng.random() < c.get("known", .97 if int(p["unit"][1:]) % 3 else .6) else "none"
            else:
                t = fame if rng.random() < .15 else "none"
            if p["arm"] in "MN" and m == K.MODELS[1] and rng.random() < c.get("unclear", 0):
                t = "none"
            if m == K.MODELS[2] and rng.random() < c.get("missing", 0):
                continue
            raw[AQ.call_id(p["substrate"], p["phase"], p["probe_id"], m, "S0", 1)] = {"text": t}
    rows = S.coded(raw)
    return rows, S.verdicts(rows, score)


def write(out, name, seed):
    d = Path(out) / name
    d.mkdir(parents=True, exist_ok=True)
    rows, v = case(name, seed)
    S.write(d / "v85_coded.csv", rows)
    (d / "v85_verdicts.json").write_text(json.dumps(v, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (d / "outcome_v0_85.md").write_text(S.outcome(v), encoding="utf-8")
    (d / "events_v0_85.json").write_text(json.dumps({"collected_on": "1 January 2027 (UTC, made up)", "hours": 2.0, "cost_usd": 18.74}) + "\n", encoding="utf-8")
    (d / "MADE_UP").write_text("Made-up answers and made-up scores of people. Nothing here is a result.\n", encoding="utf-8")
    return v


if __name__ == "__main__":
    for i, n in enumerate(CASES):
        v = write(sys.argv[1], n, 850500 + i)
        print(f"{n}: {v['label']} {[round(x, 3) for x in v['lift']]} | {v['leader']} | {v['checkable']} | {v['link']} | known {v['lines_known']} | {v['why']}")
