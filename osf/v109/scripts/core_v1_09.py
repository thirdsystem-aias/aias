"""core_v1_09.py -- the arithmetic of v1.09. It opens no file.

The by-share AI. In an answer that names K brands of a list, it names brand i with the chance
1 - exp(-c * s_i ** theta). s_i is the brand's part of the list's sales, theta is 1, and c is set so that the
chances add up to K. With K = 0 it names nobody, with K = the whole list it names everybody.
The exponent of a group is the theta at which that AI would have named brands with the same sum of
log sales parts as the answers did. 1 is the by-share AI. Above 1 the names went to bigger brands than
a draw by share would pick, below 1 to smaller ones.
A group: {"brands": {name: size}, "answers": [{"id", "model", "question", "run", "named": set of names}], "questions": [ids in the order of the study's file]}.
Everything is matched by name and sorted by name or id first, so the order of rows in a file changes nothing.
"""
import math
from collections import Counter, defaultdict

import numpy as np

import config_v1_09 as K


def chances(w, ks):
    """Chance of each brand of being named when k of them are, for every k of ks at once. w: positive weights. One row for each k."""
    n = len(w)
    w = w / w.max()
    ks = np.asarray(ks, float)
    lo, hi = np.full(len(ks), -60.0), np.full(len(ks), 60.0)
    for _ in range(52):
        mid = (lo + hi) / 2
        under = (-np.expm1(-np.exp(mid)[:, None] * w[None, :])).sum(axis=1) < ks
        lo, hi = np.where(under, mid, lo), np.where(under, hi, mid)
    p = -np.expm1(-np.exp((lo + hi) / 2)[:, None] * w[None, :])
    p[ks <= 0] = 0.0
    p[ks >= n] = 1.0
    return p


def expected(s, kcount, theta=1.0):
    """Mentions that the made-up AI is expected to give each brand. kcount: names in an answer -> number of such answers."""
    ks = sorted(kcount)
    if not ks:
        return np.zeros(len(s))
    ls = np.log(s)
    return np.array([kcount[k] for k in ks], float) @ chances(np.exp(theta * (ls - ls.max())), ks)


def exponent(parts):
    """parts: [(s, m, kcount)] of one group or of several. Returns (theta, at_a_bound), or (None, False) if no answer can tell.
    An answer that names nobody, or every brand of the list, tells nothing about size: it weighs the same on both sides."""
    if not any(0 < k < len(s) for s, m, kc in parts for k in kc):
        return None, False
    told = sum(float(m @ np.log(s)) for s, m, kc in parts)

    def gap(t):
        return sum(float(expected(s, kc, t) @ np.log(s)) for s, m, kc in parts) - told
    lo, hi = K.THETA_LO, K.THETA_HI
    if gap(lo) >= 0:
        return lo, True
    if gap(hi) <= 0:
        return hi, True
    for _ in range(40):
        mid = (lo + hi) / 2
        if gap(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2, False


def tally(names, answers):
    """Mentions of each brand, in the order of names, and how many answers name k brands of the list."""
    keep, m, kc = set(names), Counter(), Counter()
    for a in answers:
        named = a["named"] & keep
        kc[len(named)] += 1
        m.update(named)
    return np.array([m[b] for b in names], float), dict(kc)


def ranks(x):
    order = sorted(range(len(x)), key=lambda i: x[i])
    r, i = [0.0] * len(x), 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and x[order[j + 1]] == x[order[i]]:
            j += 1
        for t in range(i, j + 1):
            r[order[t]] = (i + j) / 2 + 1
        i = j + 1
    return r


def pearson(x, y):
    n = len(x)
    if n < 3:
        return None
    mx, my = sum(x) / n, sum(y) / n
    sxx, syy = sum((a - mx) ** 2 for a in x), sum((b - my) ** 2 for b in y)
    if sxx <= 0 or syy <= 0:
        return None
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / math.sqrt(sxx * syy)


def spearman(x, y):
    return pearson(ranks(list(x)), ranks(list(y)))


def spread(p):
    """Largest part, the three largest parts together, and the sum of squared parts."""
    q = sorted((float(v) for v in p), reverse=True)
    return {"top": q[0], "three": sum(q[:3]), "index": sum(v * v for v in q)}


def steady(names, one, two):
    """How alike the parts of the mentions are in two sets of answers: rank correlation over the brands, and the points of mentions that would have to move."""
    a, b = tally(names, one)[0], tally(names, two)[0]
    if a.sum() == 0 or b.sum() == 0:
        return None
    a, b = a / a.sum(), b / b.sum()
    return {"rank": spearman(a, b), "moved_points": 50 * float(np.abs(a - b).sum())}


def average(v):
    v = [x for x in v if x is not None]
    return sum(v) / len(v) if v else None


def light(names, sizes, answers, with_exponent=True):
    """The figures that are worked out again when something is left out."""
    names = sorted(names)
    z = np.array([sizes[b] for b in names], float)
    s = z / z.sum()
    m, kc = tally(names, answers)
    if m.sum() == 0:
        return None
    e = expected(s, kc)
    three = sorted(range(len(names)), key=lambda i: (-z[i], names[i]))[:3]
    th, bound = exponent([(s, m, kc)]) if with_exponent else (0.0, False)
    return {"exponent": th, "at_a_bound": bound, "three_gap": 100 * float(m[three].sum() - e[three].sum()) / float(m.sum()),
            "best_gap": 100 * float(m[three[0]] - e[three[0]]) / len(answers), "part": (s, m, kc)}


def double_jeopardy(names, answers, m):
    """Each run of a model is a buyer. Reach: the part of the runs that name the brand at least once. Repeat: in how many of a run's answers, among the runs that name it.
    The curve: what one naming rate a brand, the same in every answer, gives by arithmetic."""
    runs = defaultdict(list)
    for a in answers:
        runs[(a["model"], a["run"])].append(a)
    sizes = [len(v) for v in runs.values()]
    if len(runs) < K.DJ_MIN_RUNS or min(sizes) < K.DJ_MIN_QUESTIONS:
        return {"skipped": f"too few runs: {len(runs)} runs with {min(sizes) if sizes else 0} answers or more each; the look needs {K.DJ_MIN_RUNS} runs and {K.DJ_MIN_QUESTIONS} answers a run"}
    rows = []
    for i, b in enumerate(names):
        p = m[i] / len(answers)
        hits = [sum(b in a["named"] for a in v) for v in runs.values()]
        reach = sum(h > 0 for h in hits) / len(runs)
        reach0 = sum(1 - (1 - p) ** n for n in sizes) / len(runs)
        rows.append({"brand": b, "reach": reach, "reach_curve": reach0, "repeat": (sum(hits) / sum(h > 0 for h in hits)) if any(hits) else None,
                     "repeat_curve": (p * sum(sizes) / (reach0 * len(runs))) if p > 0 else None})

    def fit(x, x0):
        mean = sum(x) / len(x)
        tot = sum((a - mean) ** 2 for a in x)
        return 1 - sum((a - b) ** 2 for a, b in zip(x, x0)) / tot if tot > 0 else None
    named = [r for r in rows if r["repeat"] is not None]
    return {"runs": len(runs), "answers_a_run": [min(sizes), max(sizes)],
            "reach_explained_by_the_curve": fit([r["reach"] for r in rows], [r["reach_curve"] for r in rows]),
            "repeat_explained_by_the_curve": fit([r["repeat"] for r in named], [r["repeat_curve"] for r in named]) if len(named) > 2 else None,
            "reach_with_repeat": pearson([r["reach"] for r in named], [r["repeat"] for r in named]),
            "reach_with_repeat_on_the_curve": pearson([r["reach_curve"] for r in named], [r["repeat_curve"] for r in named]),
            "brands_under_the_curve": sum(r["reach"] <= r["reach_curve"] - K.DJ_OFF for r in rows),
            "brands_over_the_curve": sum(r["reach"] >= r["reach_curve"] + K.DJ_OFF for r in rows), "rows": rows}


def figures(g, full=True):
    """Every figure of one group. full=False (made-up AIs only): the gaps with their leave-outs and the exponent, nothing else."""
    names = sorted(g["brands"])
    answers = sorted(g["answers"], key=lambda a: a["id"])
    out = {"brands": len(names), "answers": len(answers)}
    if not names or not answers:
        return dict(out, used=False, why="no brand or no answer on file")
    m, kc = tally(names, answers)
    out.update(brands_named=int((m > 0).sum()), mentions=int(m.sum()), answers_naming_none=int(kc.get(0, 0)), answers_naming_all=int(kc.get(len(names), 0)))
    if len(names) < K.MIN_BRANDS or (m > 0).sum() < K.MIN_NAMED:
        return dict(out, used=False, why=f"fewer than {K.MIN_BRANDS} brands with a size figure, or fewer than {K.MIN_NAMED} of them ever named")
    z = np.array([g["brands"][b] for b in names], float)
    s = z / z.sum()
    e = expected(s, kc)
    A, M = len(answers), float(m.sum())
    by_size = sorted(range(len(names)), key=lambda i: (-z[i], names[i]))
    top, three = by_size[0], by_size[:3]
    th, bound = exponent([(s, m, kc)])
    out.update(used=True, names_an_answer=M / A, exponent=th, exponent_at_a_bound=bound,
               best_seller={"sales_part": float(s[top]), "named_in": float(m[top]) / A, "by_share": float(e[top]) / A, "gap_points": 100 * float(m[top] - e[top]) / A},
               three_best_sellers={"sales_part": float(s[three].sum()), "part_of_mentions": float(m[three].sum()) / M, "by_share": float(e[three].sum()) / M,
                                   "gap_points": 100 * float(m[three].sum() - e[three].sum()) / M},
               concentration={"sales": spread(s), "by_share": spread(e / e.sum()), "answers": spread(m / M)})
    # how steady the parts are: halves of the questions, and pairs of models
    qs = list(g["questions"])
    odd, even = set(qs[0::2]), set(qs[1::2])
    models = sorted({a["model"] for a in answers})
    pairs = [] if not full else [steady(names, [a for a in answers if a["model"] == x], [a for a in answers if a["model"] == y]) for i, x in enumerate(models) for y in models[i + 1:]]
    pairs = [p for p in pairs if p]
    out["steadiness"] = {"halves_of_the_questions": steady(names, [a for a in answers if a["question"] in odd], [a for a in answers if a["question"] in even]),
                         "pairs_of_models": {"rank": average([p["rank"] for p in pairs]), "moved_points": average([p["moved_points"] for p in pairs]), "pairs": len(pairs)} if pairs else None}
    # the same figures with one brand, one question or one model left out
    left = {}
    for what, keys in (("brand", names), ("question", sorted(set(qs))), ("model", models)):
        got = []
        for k in keys:
            if what == "brand":
                r = light([b for b in names if b != k], g["brands"], answers, full) if len(names) > 3 else None
            else:
                r = light(names, g["brands"], [a for a in answers if a[what] != k], full)
            if r and r["exponent"] is not None:
                got.append(r)
        if got:
            left["each_" + what] = {"exponent": [min(r["exponent"] for r in got), max(r["exponent"] for r in got)],
                                    "three_gap_points": [min(r["three_gap"] for r in got), max(r["three_gap"] for r in got)],
                                    "best_gap_points": None if what == "brand" else [min(r["best_gap"] for r in got), max(r["best_gap"] for r in got)], "left_out": len(got)}
    out["without"] = left
    dj = double_jeopardy(names, answers, m) if full else {"skipped": "not worked out for made-up AIs"}
    rows = dj.pop("rows", None)
    out["double_jeopardy"] = dj
    out["_part"] = (s, m, kc)
    out["_rows"] = [{"brand": b, "sales_part": float(s[i]), "answers_naming": int(m[i]), "named_in": float(m[i]) / A, "by_share": float(e[i]) / A,
                     "reach": rows[i]["reach"] if rows else None, "reach_curve": rows[i]["reach_curve"] if rows else None} for i, b in enumerate(names)]
    return out


def t_quantile(df, level=K.LEVEL):
    from scipy import stats
    return float(stats.t.ppf(1 - (1 - level) / 2, df))


def mean_interval(v):
    n = len(v)
    mean = sum(v) / n
    sd = math.sqrt(sum((x - mean) ** 2 for x in v) / (n - 1))
    h = t_quantile(n - 1) * sd / math.sqrt(n)
    return {"average": mean, "low": mean - h, "high": mean + h}


def quartiles(v):
    v = sorted(v)

    def at(q):
        pos = (len(v) - 1) * q
        i = int(math.floor(pos))
        j = min(i + 1, len(v) - 1)
        return v[i] + (v[j] - v[i]) * (pos - i)
    return {"lowest": v[0], "quarter": at(0.25), "middle": at(0.5), "three_quarters": at(0.75), "highest": v[-1]}


def block(figs, full=True):
    """The figures of a block of groups. figs: the used groups' figures, by group id. full=False (made-up AIs only): no interval for the exponent."""
    ids = sorted(figs)
    out = {"groups": len(ids)}
    if len(ids) < K.MIN_GROUPS:
        return dict(out, average=None, why=f"fewer than {K.MIN_GROUPS} groups: the figures by group are printed and no average")
    parts = [figs[i]["_part"] for i in ids]
    th, bound = exponent(parts)
    drop = [exponent(parts[:j] + parts[j + 1:])[0] for j in range(len(parts))] if full else [th] * len(parts)
    mean = sum(drop) / len(drop)
    se = math.sqrt((len(drop) - 1) / len(drop) * sum((x - mean) ** 2 for x in drop))
    h = t_quantile(len(ids) - 1) * se
    ex = [figs[i]["exponent"] for i in ids]
    return dict(out, best_seller_gap_points=mean_interval([figs[i]["best_seller"]["gap_points"] for i in ids]),
                three_best_sellers_gap_points=mean_interval([figs[i]["three_best_sellers"]["gap_points"] for i in ids]),
                best_seller_named_in=sum(figs[i]["best_seller"]["named_in"] for i in ids) / len(ids), best_seller_by_share=sum(figs[i]["best_seller"]["by_share"] for i in ids) / len(ids),
                three_part_of_mentions=sum(figs[i]["three_best_sellers"]["part_of_mentions"] for i in ids) / len(ids), three_by_share=sum(figs[i]["three_best_sellers"]["by_share"] for i in ids) / len(ids),
                exponent={"together": th, "at_a_bound": bound, "low": th - h, "high": th + h}, exponent_by_group=quartiles(ex),
                groups_with_exponent_under_one=sum(x < 1 for x in ex), groups_with_best_seller_under_its_share=sum(figs[i]["best_seller"]["gap_points"] < 0 for i in ids),
                concentration={k: {q: sum(figs[i]["concentration"][k][q] for i in ids) / len(ids) for q in ("top", "three", "index")} for k in ("sales", "by_share", "answers")},
                steadiness={"halves_rank": average([(figs[i]["steadiness"]["halves_of_the_questions"] or {}).get("rank") for i in ids]),
                            "halves_moved_points": average([(figs[i]["steadiness"]["halves_of_the_questions"] or {}).get("moved_points") for i in ids]),
                            "models_rank": average([(figs[i]["steadiness"]["pairs_of_models"] or {}).get("rank") for i in ids]),
                            "models_moved_points": average([(figs[i]["steadiness"]["pairs_of_models"] or {}).get("moved_points") for i in ids])})
