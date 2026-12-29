#!/usr/bin/env python3
"""score_v1_56.py -- the scorer of the study "Accuracy". It reads data/coded_v1_56.csv (one row an answer, real or
planted, with the verdict of each of the two readers) and works out, as the registration's parts 3 and 4 say:

  the floor       every model, in each round, has an answer that both readers judged for 90% of the facts; so have the
                  planted wrong and the planted right answers; and at least 40 companies are left
  H1 (main)       an answer is flagged when both readers call it wrong. Of the planted wrong answers, the share flagged:
                  its whole range above 0.80. Of the planted right answers, the share flagged: its whole range below 0.05
  the agreement   of the two readers on the real answers, three ways, each with its range. It decides nothing
  the shares      of right, wrong and not stated among the real answers, the flags that come back in round 2, and the
                  tables. Worked out only if H1 is CONFIRMED. Otherwise this program doesn't compute them at all

Rows are matched by name, never by position: any order of the rows gives the same file. No label uses a random draw.
  score_v1_56.py --served   counts of asked and served models (answers and readers)
  score_v1_56.py --run      scores once. Refused without the lock tag and the anchor file, and a second time
"""
import csv
import json
import math
import sys
from collections import Counter, defaultdict

import numpy as np
from scipy.stats import beta, t as student

import config_v1_56 as K

V = K.VERDICTS
IX = {v: i for i, v in enumerate(V)}
DIFFER = "readers differ"
R1, R2 = "reader_1", "reader_2"


# ---- statistics ----
def alpha(o):
    """Krippendorff's alpha (nominal) from a table of coincidences: 1 - observed over expected disagreement.
    None when there is nothing to agree on (fewer than two answers, or one verdict only)."""
    o = np.asarray(o, dtype=float)
    n = o.sum()
    if n < 4:
        return None
    nc = o.sum(axis=0)
    de = (n * n - (nc ** 2).sum()) / (n * (n - 1))
    if de <= 0:
        return None
    return float(1.0 - ((n - np.trace(o)) / n) / de)


def ac1(o):
    """Gwet's AC1 from the same table. The number of verdicts is the number that exists, used or not."""
    o = np.asarray(o, dtype=float)
    n = o.sum()
    if n < 4:
        return None
    p = o.sum(axis=0) / n
    chance = float((p * (1 - p)).sum() / (len(p) - 1))
    return float((np.trace(o) / n - chance) / (1 - chance))


def coincidences(pairs):
    o = np.zeros((len(V), len(V)))
    for a, b in pairs:
        o[a, b] += 1
        o[b, a] += 1
    return o


def ratio(v):
    """v = (hits, answers) -> hits / answers, None without answers."""
    return float(v[0] / v[1]) if v[1] > 0 else None


def jack(stat, parts):
    """The statistic of all groups together, with a 95% interval from leaving out one group at a time (Student,
    groups - 1 degrees of freedom). parts: group -> array; stat reads the sum of the arrays."""
    names = sorted(parts)
    g = len(names)
    out = {"value": None, "lo": None, "hi": None, "groups": g}
    if g == 0:
        return out
    total = sum(parts[b] for b in names)
    out["value"] = stat(total)
    if out["value"] is None or g < 2:
        return out
    loo = [stat(total - parts[b]) for b in names]
    if any(x is None for x in loo):
        return out
    loo = np.array(loo)
    h = float(student.ppf(0.975, g - 1) * np.sqrt((g - 1) / g * ((loo - loo.mean()) ** 2).sum()))
    out["lo"], out["hi"] = out["value"] - h, out["value"] + h
    return out


def by_group(items, make):
    """items: (group, thing) -> group -> make(list of things)."""
    d = defaultdict(list)
    for b, x in items:
        d[b].append(x)
    return {b: make(xs) for b, xs in d.items()}


def share(items):
    """items: (group, yes or no). The share of yes, with the wider, at each end, of the exact binomial range (Clopper and
    Pearson) and the range from leaving out one group at a time, cut to 0 and 1. No range with fewer than two groups."""
    items = list(items)
    x, n = sum(1 for _, y in items if y), len(items)
    j = jack(ratio, by_group(items, lambda ys: np.array([float(sum(ys)), float(len(ys))])))
    out = {"hits": x, "n": n, **j}
    if j["lo"] is not None:
        lo = 0.0 if x == 0 else float(beta.ppf(0.025, x, n - x + 1))
        hi = 1.0 if x == n else float(beta.ppf(0.975, x + 1, n - x))
        out["lo"], out["hi"] = max(0.0, min(lo, j["lo"])), min(1.0, max(hi, j["hi"]))
    return out


# ---- the parts of the result ----
def main_label(caught, false):
    if None in (caught["lo"], caught["hi"], false["lo"], false["hi"]):
        return "UNDETERMINED"
    if caught["lo"] > K.CAUGHT_MIN and false["hi"] < K.FALSE_MAX:
        return "CONFIRMED"
    if caught["hi"] < K.CAUGHT_MIN or false["lo"] > K.FALSE_MAX:
        return "FALSIFIED"
    return "UNDETERMINED"


def flagged(r):
    return r[R1] == "wrong" and r[R2] == "wrong"


def judged(r):
    return r[R1] in IX and r[R2] in IX


def planted_table(rows):
    """How each reader read the planted answers, and what was flagged by form of hedge. Descriptions."""
    out = {"by_reader": {}, "flagged_by_form": {}}
    for col in (R1, R2):
        out["by_reader"][col] = {v: {"n": sum(1 for r in rows if r["planted"] == v), "as_planted": sum(1 for r in rows if r["planted"] == v and r[col] == v)} for v in V}
    for v in ("wrong", "right"):
        sub = [r for r in rows if r["planted"] == v]
        out["flagged_by_form"][v] = {f: {"n": sum(1 for r in sub if str(r["planted_form"]) == f), "flagged": sum(1 for r in sub if str(r["planted_form"]) == f and flagged(r))}
                                     for f in sorted({str(r["planted_form"]) for r in sub})}
    return out


def flags_right_at_least(wrong_lo, false_hi):
    """Of 100 flags on real answers, how many are right at the least. With p the share of answers flagged, w the share
    that is wrong and f the chance that an answer that isn't wrong is flagged, f(1 - w) of all answers are flagged by
    mistake. w is smallest when every wrong answer is caught, p = w + f(1 - w), and then (p - f) / (p (1 - f)) of the
    flags are right. We put in the lowest p and the highest f."""
    if wrong_lo is None or false_hi is None or wrong_lo <= false_hi or false_hi >= 1:
        return 0
    return int(math.floor(100 * (wrong_lo - false_hi) / (wrong_lo * (1 - false_hi)) + 1e-9))


def real_shares(both, false):
    """Only called when H1 is CONFIRMED. A verdict counts when both readers give it."""
    def settled(r):
        return r[R1] if r[R1] == r[R2] else DIFFER
    out = {"n": len(both), "all": {v: share((r["owner_group"], settled(r) == v) for r in both) for v in V + [DIFFER]},
           "wrong_by_at_least_one_reader": share((r["owner_group"], "wrong" in (r[R1], r[R2])) for r in both)}
    for name in ("model", "kind", "category", "round"):
        out["by_" + name] = {}
        for k in sorted({str(r[name]) for r in both}):
            sub = [r for r in both if str(r[name]) == k]
            out["by_" + name][k] = {"n": len(sub), **{v: sum(1 for r in sub if settled(r) == v) / len(sub) for v in V + [DIFFER]}}
    out["said_wrong_by_reader_and_model"] = {}
    for m in K.MODELS:
        sub = [r for r in both if r["model"] == m]
        out["said_wrong_by_reader_and_model"][m] = {col: sum(1 for r in sub if r[col] == "wrong") / len(sub) for col in (R1, R2)}
    out["flags_right_at_least_of_100"] = flags_right_at_least(out["all"]["wrong"]["lo"], false["hi"])
    second = {(r["fact_id"], r["model"]): r for r in both if int(r["round"]) == 2}
    out["flags_come_back"] = share((r["owner_group"], flagged(second[(r["fact_id"], r["model"])])) for r in both
                                   if int(r["round"]) == 1 and flagged(r) and (r["fact_id"], r["model"]) in second)
    return out


def refuse(real, plant, n_facts):
    """The eight cases of the registration's part 3 in which nothing is scored, in its order."""
    facts = {r["fact_id"] for r in real + plant}
    has = {v: {r["fact_id"] for r in plant if r["planted"] == v} for v in ("wrong", "right")}
    for bad, why in (
            (any(n > 1 for n in Counter((r["fact_id"], r["model"], str(r["round"])) for r in real).values()), "two answers of one fact, one model and one round"),
            (any(n > 1 for n in Counter((r["fact_id"], r["planted"]) for r in plant).values()), "two planted answers of one fact with one verdict"),
            (any(r["planted"] not in IX for r in plant), "a planted answer with an unknown verdict"),
            (any(r["model"] not in K.MODELS for r in real), "an answer of a model that wasn't asked"),
            (any(str(r["round"]) not in [str(k) for k in K.ROUNDS] for r in real), "an answer of a round that doesn't exist"),
            (any(not str(r["owner_group"]).strip() for r in real + plant), "a row without a company"),
            (len(facts) > n_facts, "more facts on file than were asked"),
            (has["wrong"] != facts or has["right"] != facts or len(facts) < n_facts, "a fact without its planted wrong or right answer")):
        if bad:
            sys.exit(f"STOP: {why}. Nothing is scored")


def score(rows, n_facts):
    """rows: dictionaries with the columns of the coded file. n_facts: how many facts were asked. -> the result."""
    real = [r for r in rows if not r.get("planted")]
    plant = [r for r in rows if r.get("planted")]
    refuse(real, plant, n_facts)
    both = [r for r in real if judged(r)]
    res = {"study": "Accuracy, v1.56", "bars": {"caught_above": K.CAUGHT_MIN, "false_flags_below": K.FALSE_MAX}, "n_facts": n_facts,
           "answers_expected": n_facts * len(K.MODELS) * len(K.ROUNDS), "answers_on_file": len(real), "answers_judged_by_both": len(both)}

    # the floor
    cell = Counter((r["model"], int(r["round"])) for r in both)
    seen = Counter(r["planted"] for r in plant if judged(r))
    res["judged_share_by_model_and_round"] = {f"{m}|{k}": (cell[(m, k)] / n_facts if n_facts else 0.0) for m in K.MODELS for k in K.ROUNDS}
    res["judged_share_of_planted"] = {v: (seen[v] / n_facts if n_facts else 0.0) for v in ("wrong", "right")}
    res["owner_groups"] = len({r["owner_group"] for r in both})
    least = min([*res["judged_share_by_model_and_round"].values(), *res["judged_share_of_planted"].values()])
    res["floor_met"] = bool(n_facts) and least >= K.MIN_READ and res["owner_groups"] >= K.MIN_GROUPS

    # H1. An answer that a reader didn't judge never helps the check: a planted wrong one counts as not caught, a planted
    # right one is left out of the count
    caught = share((r["owner_group"], flagged(r)) for r in plant if r["planted"] == "wrong")
    false = share((r["owner_group"], flagged(r)) for r in plant if r["planted"] == "right" and judged(r))
    label = main_label(caught, false) if res["floor_met"] else "UNDETERMINED"
    res["H1_flags_hold"] = {"label": label, "caught": caught, "false_flags": false}
    res["planted"] = planted_table(plant)

    # the agreement on the real answers: a description that names no verdict's share
    pairs = [(r["owner_group"], (IX[r[R1]], IX[r[R2]])) for r in both]
    parts = by_group(pairs, coincidences)
    res["agreement"] = {"n": len(both), "same_verdict": share((g, a == b) for g, (a, b) in pairs), "alpha": jack(alpha, parts), "ac1": jack(ac1, parts)}

    res["fact_check"] = "NOT ENOUGH ANSWERS" if not res["floor_met"] else {"CONFIRMED": "READY", "FALSIFIED": "NOT READY"}.get(label, "NOT SHOWN READY")
    res["shares"] = real_shares(both, false) if res["fact_check"] == "READY" else None
    return res


# ---- files ----
def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def lines(res):
    """The few lines a person reads first. Every number comes from the result."""
    def e(x):
        f = lambda y: "n/a" if y is None else f"{y:.3f}"
        return f"{f(x['value'])} ({f(x['lo'])} to {f(x['hi'])})"
    h, a = res["H1_flags_hold"], res["agreement"]
    out = [f"fact check: {res['fact_check']}",
           f"H1 flags hold: {h['label']}  planted wrong answers caught {e(h['caught'])}, bar above {res['bars']['caught_above']}; planted right answers flagged {e(h['false_flags'])}, bar below {res['bars']['false_flags_below']}",
           f"agreement on {a['n']} real answers of {res['owner_groups']} companies (a description): same verdict {e(a['same_verdict'])}, alpha {e(a['alpha'])}, AC1 {e(a['ac1'])}"]
    if res["shares"] is None:
        return out + ["shares: not worked out"]
    s = res["shares"]
    least = s["flags_right_at_least_of_100"]
    return out + ["shares: " + ", ".join(f"{v} {e(s['all'][v])}" for v in V + [DIFFER]),
                  (f"of 100 flags, at least {least} are right" if least >= 50 else f"this study can't say how many of 100 flags are right (the lowest figure it allows is {least})") + ". Open the brand's page before acting on a flag",
                  f"flags of round 1 that come back in round 2: {e(s['flags_come_back'])}, of {s['flags_come_back']['n']}"]


def main(a):
    if a not in (["--served"], ["--run"]):
        sys.exit(__doc__)
    from lock_v1_56 import lock_commit
    lock_commit()
    if a == ["--served"]:
        for name, path in (("answers", K.ANSWERS_RAW), ("readers", K.READERS_RAW)):
            raw = [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()] if path.exists() else []
            for k, n in sorted(Counter((r["model_requested"], str(r.get("served_model")), r["status"]) for r in raw).items()):
                print(name, *k, n)
        return
    if not (K.ANCHOR / "osf_anchor_v1_56.json").exists():
        sys.exit("REFUSED: no anchor file. Nothing is scored before the lock is anchored")
    if K.RESULT.exists():
        sys.exit("REFUSED: the result exists. It is scored once")
    res = score(read(K.CODED), K.N_PROBES)
    K.RESULT.write_text(json.dumps(res, indent=1, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print("\n".join(lines(res)))


if __name__ == "__main__":
    main(sys.argv[1:])
