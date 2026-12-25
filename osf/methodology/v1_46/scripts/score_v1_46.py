"""score_v1_46.py -- the test of v1.46: does the share of mentions move less between question sets than the plain share? Once, after the lock. No random number."""
import json
import sys

import numpy as np
from scipy.stats import t as student

import config_v1_46 as K
import measures_v1_46 as M


def category(brands, sets, floor=K.FLOOR, measures=("share", "mentions")):
    return from_tables([M.table(s, brands) for s in sets], floor, measures)


def from_tables(T, floor=K.FLOOR, measures=("share", "mentions")):
    keep = M.kept(T, floor)
    if keep.sum() < K.MIN_BRANDS:
        return None
    return {"brands": int(keep.sum()), "questions": [len(t[1]) for t in T], "listed_brands_an_answer": [float(t[1].mean()) for t in T],
            "their_standard_error": [float(t[1].std(ddof=1) / np.sqrt(len(t[1]))) for t in T],
            "move": {k: M.move(T, k, keep) for k in measures}, "separates": {k: M.separates(T, k, keep) for k in measures}}


def interval(x):
    x = np.asarray(x, float)
    h = student.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
    return float(x.mean()), float(x.mean() - h), float(x.mean() + h)


def word(ratio, lo, hi, loss, n):
    """ratio, lo, hi: the move of the share of mentions divided by that of the plain share. loss: pairs told apart, plain share less share of mentions."""
    if n < K.MIN_CATEGORIES:
        return "UNDETERMINED"
    if ratio <= K.GAIN and hi < 1 and loss <= K.SEPARATION_LOSS + 1e-12:
        return "CONFIRMED"
    return "FALSIFIED" if lo > K.GAIN else "UNDETERMINED"


def result(rows):
    rows = {c: r for c, r in rows.items() if r}
    if len(rows) < 2:
        return {"categories": len(rows), "word": "UNDETERMINED"}
    m, lo, hi = interval([np.log(r["move"]["mentions"] / r["move"]["share"]) for r in rows.values()])
    a = {k: float(np.mean([r["separates"][k] for r in rows.values()])) for k in ("share", "mentions")}
    ratio, lo, hi = (float(np.exp(x)) for x in (m, lo, hi))
    return {"categories": len(rows), "ratio": ratio, "low": lo, "high": hi, "separates": a, "word": word(ratio, lo, hi, a["share"] - a["mentions"], len(rows))}


def everything(data):
    rows = {c: category(*d) for c, d in data.items()}
    out = {"main": result(rows), "by_category": rows, "beside": {}}
    for c in data:
        out["beside"][f"without {c}"] = result({k: r for k, r in rows.items() if k != c})
    out["beside"]["without headphones and cars"] = result({k: r for k, r in rows.items() if k not in K.TIED})
    for f in (0.0, 0.10):
        out["beside"][f"brands from {f:.0%}"] = result({c: category(*d, floor=f) for c, d in data.items()})
    r = {c: category(*d, measures=("share", "peranswer")) for c, d in data.items()}      # the way that ran level with the winner, by the same steps, with no word
    r = {c: x for c, x in r.items() if x}
    if len(r) > 1:
        out["share_within_each_answer"] = {"categories": len(r), **dict(zip(("ratio", "low", "high"), (float(np.exp(x)) for x in interval([np.log(x["move"]["peranswer"] / x["move"]["share"]) for x in r.values()])))),
                                           "separates": {k: float(np.mean([x["separates"][k] for x in r.values()])) for k in ("share", "peranswer")}}
    s = {c: category(*d, measures=K.MEASURES) for c, d in data.items() if c in K.SERVICES}
    s = {c: r for c, r in s.items() if r}
    out["all_seven_in_the_services"] = {k: {"move_against_plain_share": float(np.exp(np.mean([np.log(r["move"][k] / r["move"]["share"]) for r in s.values()]))),
                                            "separates": float(np.mean([r["separates"][k] for r in s.values()]))} for k in K.MEASURES} if s else {}
    return out


if __name__ == "__main__":
    from inputs_v1_46 import load
    from lock_v1_46 import guard
    commit, OUT = guard(), K.DATA / "v146_verdict.json"
    if OUT.exists():
        sys.exit("REFUSED: the result exists. It is scored once")
    v = {"study": "v1.46", "commit": commit, **everything(load()[0])}
    K.DATA.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(v, indent=1) + "\n")
    print(v["main"])
