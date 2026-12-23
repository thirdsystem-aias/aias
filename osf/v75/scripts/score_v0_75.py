#!/usr/bin/env python3
"""score_v0_75.py -- reads which brands each answer names and scores the study once, by the rules of the pre-registration.

--code   data/v75_raw.jsonl -> data/v75_coded.csv, one row an answer with the registry brands it names
--run    data/v75_coded.csv -> data/v75_verdicts.json and the table of every brand, data/margins_v0_75.csv and .md; refuses twice
--served counts the raw file's lines by requested model, served model and status; it shows no answer
--code and --run need the lock tag on origin. No model is called.
"""
import csv
import html
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict

import numpy as np
from scipy.stats import rankdata

import config_v0_75 as K
from lock_v0_75 import lock_commit

# ---------------------------------------------------------------- reading
PLAIN = {**dict.fromkeys(map(ord, "\u2010\u2011\u2012\u2013\u2014\u2015\u2212"), "-"), **dict.fromkeys(map(ord, "\u00a0\u2007\u2009\u200a\u202f"), " "),
         **dict.fromkeys(map(ord, "\u2018\u2019\u201b\u02bc\u2032\u0060\u00b4"), "'"), **dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u2060\ufeff\u2122\u00ae\u00a9\u2120"), None)}
MD_LINK = re.compile(r"\[([^\]]*)\]\(\s*(?:<[^>]*>|(?:[^()\s]|\([^()\s]*\))+)(?:\s+(?:\"[^\"]*\"|'[^']*'))?\s*\)")
URL = re.compile(r"https?://[^\s<>\"'\])]+", re.I)
# a brand's name that is also something else when these words follow
NOT_BEFORE = {"AAA": r"(?!\s*-?\s*rat(?:ed|ing))", "Rhode": r"(?!\s+Island)", "Mercury": r"(?!\s+(?:Grand|Milan|Sable|Marquis))",
              "Nationwide": r"(?!\s+(?:availab|cover|network|presence|service|access|claims|reach|store|distribut|agent|support|footprint|carrier|insurer|option|compan|brand|chain|discount))"}
DECLINES = re.compile(r"\b(?:I can't|I cannot|I can not|I'm unable|I am unable|I won't)\s+(?:\w+\s+){0,2}(?:recommend|name|help|suggest|provide|list)", re.I)


def bare(s):
    """No addresses, accents, curly marks or trademark signs; capitals stay."""
    s = URL.sub(" ", MD_LINK.sub(r"\1", html.unescape(s or "").translate(PLAIN)))
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c)).translate(PLAIN)


def read(p):
    return list(csv.DictReader(open(p, encoding="utf-8")))


def pattern(name, case):
    """The name as a whole word. Spaces, dots, dashes, slashes and marks may stand between its parts; `cs` needs its capitals."""
    w = re.findall(r"[A-Za-z0-9+]+|&", bare(name).replace("'", ""))
    w = [r"(?:&|and)" if x == "&" else "'?".join(x) if "'" in bare(name) else re.escape(x) for x in w]
    return re.compile(r"(?<![A-Za-z0-9])" + r"[\s\-._*/\u00b7\u2022\u2219']*".join(w) + r"(?![A-Za-z0-9])" + NOT_BEFORE.get(name, ""), 0 if case == "cs" else re.I)


def patterns():
    out = defaultdict(list)
    for r in read(K.PREREG / "names_v0_75.csv"):
        out[r["category"]].append((r["unit"], pattern(r["name"], r["case"])))
        if r["case"] == "cs" and re.search("[a-z]{3}", bare(r["name"])):      # a heading in capitals: PROGRESSIVE, HYATT, THE ORDINARY
            out[r["category"]].append((r["unit"], pattern(r["name"].upper(), "cs")))
    return out


def named(text, category, pats):
    """The registry brands of the category that a text names, wherever and however it is laid out."""
    t = bare(text)
    return sorted({u for u, rx in pats[category] if rx.search(t)})


def code(records, probes):
    from acquire_v0_75 import served_ok
    pm, best, pats, out, wrong = {p["probe_id"]: p for p in probes}, {}, patterns(), [], []
    for r in records:
        if r.get("status") == "ok" and (r.get("text") or "").strip() and not r.get("error"):
            best[r["call_id"]] = r
    for c, r in sorted(best.items()):
        if not served_ok(r):
            wrong.append(c)
            continue
        p = pm[r["probe_id"]]
        out.append({"call_id": c, "category": p["substrate"], "kind": p["frame_id"], "question": p["probe_id"], "model": r["model_requested"], "run": int(r["run"]), "finished_utc": r.get("finished_utc"),
                    "words": len(r["text"].split()), "declines": int(bool(DECLINES.search(bare(r["text"])))), "cut_short": int(bool(re.search("max_tokens|incomplete|MAX_TOKENS", str(r.get("finish_reason"))))),
                    "named": "|".join(named(r["text"], p["substrate"], pats))})
    return out, wrong


# ---------------------------------------------------------------- arrays
def cubes(rows, brands):
    """{category: {"units", "bank", "six", "questions"}}: arrays of 0 and 1, brand x question x model x run. A question counts if every
    model answered it twice or more; one missing run is filled with the mean of the other two and counted."""
    got = {(r["question"], r["model"], int(r["run"])): set(r["named"].split("|")) for r in rows}
    kind, out, filled = {(r["category"], r["question"]): r["kind"] for r in rows}, {}, 0
    for c in K.CATEGORIES:
        units, d = [b["unit"] for b in brands if b["category"] == c and str(b["judged"]) == "1"], {"bank": [], "six": []}
        qs = {"bank": [], "six": []}
        for (cat, q), k in sorted(kind.items()):
            cell = [[got.get((q, m, r)) for r in range(1, K.RUNS + 1)] for m in K.MODELS]
            if cat != c or any(sum(x is not None for x in m) < K.MIN_RUNS for m in cell):
                continue
            a = np.array([[[np.nan if x is None else float(u in x) for x in m] for m in cell] for u in units])
            miss = np.isnan(a)
            filled += int(miss[0].sum())
            d[k].append(np.where(miss, np.nanmean(a, 2, keepdims=True), a))
            qs[k].append(q)
        out[c] = {"units": units, "questions": qs, **{k: np.stack(v, 1) if v else np.zeros((len(units), 0, len(K.MODELS), K.RUNS)) for k, v in d.items()}}
    return out, filled


# ---------------------------------------------------------------- variance components (expected mean squares)
def components(a):
    """Brand x question x model x run, runs being new answers to the same question. Not cut at zero."""
    B, Q, M, R = a.shape
    g, b, q, m, bq, bm, qm, c, ans = a.mean(), a.mean((1, 2, 3)), a.mean((0, 2, 3)), a.mean((0, 1, 3)), a.mean((2, 3)), a.mean((1, 3)), a.mean((0, 3)), a.mean(3), a.mean(0)
    ms_b = Q * M * R * ((b - g) ** 2).sum() / (B - 1)
    ms_bq = M * R * ((bq - b[:, None] - q + g) ** 2).sum() / ((B - 1) * (Q - 1))
    ms_bm = Q * R * ((bm - b[:, None] - m + g) ** 2).sum() / ((B - 1) * (M - 1))
    ms_bqm = R * ((c - bq[:, :, None] - bm[:, None, :] - qm[None] + b[:, None, None] + q[None, :, None] + m[None, None, :] - g) ** 2).sum() / ((B - 1) * (Q - 1) * (M - 1))
    ms_e = ((a - c[..., None] - ans[None] + qm[None, ..., None]) ** 2).sum() / ((B - 1) * Q * M * (R - 1))
    return {"brand": (ms_b - ms_bm - ms_bq + ms_bqm) / (Q * M * R), "brand x question": (ms_bq - ms_bqm) / (M * R), "brand x model": (ms_bm - ms_bqm) / (Q * R),
            "brand x question x model": (ms_bqm - ms_e) / R, "runs": ms_e}


def reliability(v, q, r=K.RUNS, models_fixed=True):
    """The generalizability coefficient of a brand's rate over q questions and r runs: how alike two sets of q questions would order the brands.
    The three models are the panel that the score names, so what a brand has with one of them belongs to its score."""
    M = len(K.MODELS)
    true = v["brand"] + (v["brand x model"] / M if models_fixed else 0)
    return true / (true + noise(v, q, r) + (0 if models_fixed else v["brand x model"] / M))


def noise(v, q, r=K.RUNS):
    M = len(K.MODELS)
    return v["brand x question"] / q + v["brand x question x model"] / (M * q) + v["runs"] / (M * q * r)


def spread(a):
    """Two sums over brands: how much a brand's rate moves from question to question, and p(1 - p), the most it could move at its rate p. And the
    same movement for new answers to the same questions, for one run."""
    y = a.mean((2, 3))
    Q, s, p = y.shape[1], y.var(1, ddof=1), y.mean(1)
    again = a.var(3, ddof=1).sum(2).mean(1) / a.shape[2] ** 2
    return float(s.sum()), float((p * (1 - p) + s / Q).sum()), float(again.sum())


def summary(a):
    v, (s, m, w) = components(a), spread(a)
    return {"v": v, "s": s, "m": m, "w": w, "B": a.shape[0]}


def pooled(ss):
    """Registered quantities from the categories' summaries. Reliability: the mean over categories, each worked out on its own.
    kappa and the average gap: all brands together."""
    w = np.array([x["B"] - 1 for x in ss], float)
    v = {k: float(sum(a * x["v"][k] for a, x in zip(w, ss)) / w.sum()) for k in ss[0]["v"]}
    out = {f"reliability_{q}": float(np.mean([reliability(x["v"], q) for x in ss])) for q in K.SIZES}
    out.update({"kappa": sum(x["s"] for x in ss) / sum(x["m"] for x in ss), "kappa_same_questions": sum(x["w"] for x in ss) / sum(x["m"] for x in ss)})
    out.update({f"average_gap_{q}": K.Z * float(np.sqrt(max(2 * noise(v, q), 0))) for q in K.SIZES})
    t = sum(max(x, 0) for x in v.values())
    out.update({"share " + k: max(x, 0) / t for k, x in v.items()})
    return out


def to_line(k, x):
    """Intervals are taken on a scale without ends: logit for reliabilities and shares, log for the rest."""
    x = np.asarray(x, float)
    if k.startswith(("reliability", "share")):
        x = np.clip(x, 1e-3, 1 - 1e-3)
        return np.log(x / (1 - x))
    return np.log(np.maximum(x, 1e-6))


def back(k, z):
    return float(1 / (1 + np.exp(-z)) if k.startswith(("reliability", "share")) else np.exp(z))


def with_intervals(arrays):
    """Leave out each question and each brand in turn (the delete-one jackknife) and add the two variances. Brands and questions both count as
    drawn from more, and nothing here depends on a seed."""
    ss = [summary(a) for a in arrays]
    point, var = pooled(ss), defaultdict(float)
    for i, a in enumerate(arrays):
        for axis in (0, 1):
            n = a.shape[axis]
            got = [pooled(ss[:i] + [summary(np.delete(a, j, axis))] + ss[i + 1:]) for j in range(n)]
            for k in point:
                z = to_line(k, [g[k] for g in got])
                var[k] += (n - 1) / n * float(((z - z.mean()) ** 2).sum())
    out = {}
    for k, x in point.items():
        z, se = float(to_line(k, x)), var[k] ** 0.5
        out[k] = {"value": float(x), "lo": back(k, z - K.Z * se), "hi": back(k, z + K.Z * se)}
    return out


# ---------------------------------------------------------------- margins
def margin(p, kappa, q, style=0.0):
    """Wilson's 95% interval for a rate p from q questions, each worth 1 / kappa independent answers. `style` is what more questions of one author don't take away."""
    n = 1 / (kappa / q + style)
    mid, half = (p + K.Z ** 2 / (2 * n)) / (1 + K.Z ** 2 / n), K.Z * np.sqrt(p * (1 - p) / n + K.Z ** 2 / (4 * n * n)) / (1 + K.Z ** 2 / n)
    return float(max(0, mid - half)), float(min(1, mid + half))


def gap(p1, p2, kappa, q, style=0.0):
    """The smallest difference between two brands with these rates that chance in the choice of questions would give in one case out of twenty."""
    return float(min(1.0, K.Z * np.sqrt((kappa / q + style) * (p1 * (1 - p1) + p2 * (1 - p2)))))


def coverage(y, kappa, q, draws, rng):
    """Two sets of questions without overlap, q and the rest: how often does the margin hold the difference between them? Brands named at least once."""
    y = y[(y.mean(1) > 0) & (y.mean(1) < 1)]
    p, Q, hit = y.mean(1), y.shape[1], []
    se = np.sqrt(kappa * p * (1 - p) * (1 / q + 1 / (Q - q)))
    for _ in range(draws):
        i = rng.permutation(Q)
        hit.append(np.abs(y[:, i[:q]].mean(1) - y[:, i[q:]].mean(1)) <= K.Z * se)
    return float(np.mean(hit)), len(p)


def printed_margin(y, kappa, q, draws, rng):
    """Does the margin as it is printed, from q questions' own share, hold the share of the others? One point of tolerance; widened for the error of the others. By size of brand."""
    y = y[(y.mean(1) > 0) & (y.mean(1) < 1)]
    p, Q, hit = y.mean(1), y.shape[1], []
    for _ in range(draws):
        i = rng.permutation(Q)
        m = np.array([margin(x, kappa * (1 + q / (Q - q)), q) for x in y[:, i[:q]].mean(1)])
        t = y[:, i[q:]].mean(1)
        hit.append((t >= m[:, 0] - K.POINT) & (t <= m[:, 1] + K.POINT))
    h = np.mean(hit, 0)
    return {n: (float(h[w].sum()), int(w.sum())) for n, w in (("all", p > 0), ("under 10%", p < 0.1), ("10 to 30%", (p >= 0.1) & (p < 0.3)), ("30 to 70%", (p >= 0.3) & (p < 0.7)), ("70% or more", p >= 0.7))}


# ---------------------------------------------------------------- questions written by somebody else
def other_questions():
    """{category: {unit: array question x model}}: v1.29's 28 situations a category by two AI authors, asked on December 19, 2026, coded before the lock. The first 14 questions are the first
    author's. For hotels and car insurance: v1.28's 14 situations of December 6, 2026, for the two models that both studies asked."""
    got = defaultdict(dict)
    for r in read(K.PREREG / "other_questions_v0_75.csv"):
        got[(r["category"], r["unit"])][(r["question"], r["model"])] = float(r["rate"])
    out = defaultdict(dict)
    for (c, u), d in got.items():
        out[c][u] = np.array([[d[(q, m)] for m in K.MODELS if any(x == m for _, x in d)] for q in sorted({q for q, _ in d})])
    return out


def transfer(bank, others, kappa):
    """The same brands under two sets of questions by different authors: how often does the margin hold the difference, and how much is left over?
    `bank`: brand x question; `others`: brand x question. Brands that both sets name never, or always, are left out."""
    hits, d2, pq, exp = [], 0.0, 0.0, 0.0
    for a, b in zip(bank, others):
        x, y, w = a.mean(1), b.mean(1), 1 / a.shape[1] + 1 / b.shape[1]
        p = (x * a.shape[1] + y * b.shape[1]) / (a.shape[1] + b.shape[1])
        i = (p > 0) & (p < 1)
        x, y, v = x[i], y[i], (p * (1 - p))[i]
        hits.append(np.abs(x - y) <= K.Z * np.sqrt(kappa * v * w) + 1e-12)
        d2, pq, exp = d2 + float(((x - y) ** 2).sum()), pq + float(v.sum()), exp + float((kappa * v * w).sum())
    h = np.concatenate(hits)
    return {"held": float(h.mean()), "brands": len(h), "by_category": [float(x.mean()) for x in hits], "difference_against_expected": d2 / exp, "style": max(0.0, (d2 - exp) / (2 * pq))}


# ---------------------------------------------------------------- the six questions in use
def centred(v):
    r = rankdata(np.round(v, 9))
    return r - r.mean()


def agree(P, Q):
    """Rank correlation of two sets of scores over all brands, ranks taken within category."""
    a, b = np.concatenate([centred(x) for x in P]), np.concatenate([centred(x) for x in Q])
    d = np.sqrt((a @ a) * (b @ b))
    return float(a @ b / d) if d > 0 else np.nan


def six_against_bank(six, bank, draws, seed=K.SEED_SIX):
    """Draw six questions of the bank and compare them with the other thirty; compare the current six with the same thirty; again and again."""
    rng, S, A, B = np.random.default_rng(seed), [x.mean((1, 2, 3)) for x in six], [], []
    Y = [x.mean((2, 3)) for x in bank]
    for _ in range(draws):
        ix = [rng.permutation(y.shape[1]) for y in Y]
        rest = [y[:, i[K.N_SIX:]].mean(1) for y, i in zip(Y, ix)]
        A.append(agree([y[:, i[:K.N_SIX]].mean(1) for y, i in zip(Y, ix)], rest))
        B.append(agree(S, rest))
    A, B = np.array(A), np.array(B)
    lo, hi = np.percentile(A, [2.5, 97.5])
    return {"brands": sum(map(len, S)), "current_six_with_bank": agree(S, [y.mean(1) for y in Y]), "current_six": float(np.median(B)), "random_six": float(np.median(A)), "random_six_lo": float(lo), "random_six_hi": float(hi),
            "loss": float(np.median(A) - np.median(B)), "p": float((A < B - 1e-12).mean() + 0.5 * (np.abs(A - B) <= 1e-12).mean())}


# ---------------------------------------------------------------- labels: the conditions of each row exclude one another
def label_six(x):
    if not np.isfinite(x["value"]):
        return "UNDETERMINED"
    if x["value"] >= K.RELIABLE and x["lo"] > K.UNRELIABLE:
        return "CONFIRMED"
    return "FALSIFIED" if x["hi"] < K.RELIABLE else "MARGINAL"


def label_typical(x):
    if not np.isfinite(x["loss"]):
        return "UNDETERMINED"
    if x["loss"] <= K.LOSS and x["p"] >= K.P_TYPICAL:
        return "CONFIRMED"
    return "FALSIFIED" if x["loss"] > K.LOSS and x["p"] < K.P_ODD else "MARGINAL"


def label_transfer(x):
    if not np.isfinite(x["held"]):
        return "UNDETERMINED"
    if x["held"] >= K.TRANSFER:
        return "CONFIRMED"
    return "FALSIFIED" if x["held"] < K.TRANSFER_LOW else "MARGINAL"


HYPOTHESES = ("H_Transfer", "H_Typical", "H_Six")


def by_part(a, levels):
    """Which part of the question moves the brands: the share of each part in the movement from question to question, runs taken out. The parts are balanced, so they add up."""
    y = a.mean((2, 3))
    y = y - y.mean(1, keepdims=True) - y.mean(0) + y.mean()
    B, Q = y.shape
    ss, df, var, rest, drawn = {}, {}, {}, y.copy(), 0.0
    for f in K.FACTORS:
        lv = np.array([x[f] for x in levels])
        m = np.stack([y[:, lv == i].mean(1) for i in range(len(K.GRID[f]))], 1)
        rest -= m[:, lv]
        ss[f], df[f] = Q / m.shape[1] * (m ** 2).sum(), (B - 1) * (m.shape[1] - 1)
    left = (rest ** 2).sum() / ((B - 1) * (Q - 1 - sum(len(K.GRID[f]) - 1 for f in K.FACTORS)))
    for f in K.FACTORS:
        k = len(K.GRID[f])
        s = max(0.0, (ss[f] / df[f] - left) * k / Q)
        var[f], drawn = s * (k - 1) / k, drawn + s / k
    # last: the error of the mean of all questions if the levels of the grid were a draw from more levels too, and as the margin has it
    return var, max(0.0, left - components(a)["runs"] / (len(K.MODELS) * K.RUNS)), (drawn + left / Q, (sum(var.values()) + left) / Q)


def days(bank):
    """Do two answers of different days differ more than two answers of one day? Shares of brand cells that differ, and the order of the brands by day."""
    same = [((a[..., 0] - a[..., 1]) ** 2).mean((0, 2)) for a in bank]
    across = [(((a[..., 0] - a[..., 2]) ** 2 + (a[..., 1] - a[..., 2]) ** 2) / 2).mean((0, 2)) for a in bank]
    w = np.array([a.shape[0] for a in bank], float) / sum(a.shape[0] for a in bank)
    d = [x - s for x, s in zip(across, same)]
    diff, se = sum(p * x.mean() for p, x in zip(w, d)), np.sqrt(sum(p * p * x.var(ddof=1) / len(x) for p, x in zip(w, d)))
    return {"differ_same_day": float(sum(p * x.mean() for p, x in zip(w, same))), "differ_across_days": float(sum(p * x.mean() for p, x in zip(w, across))), "difference": float(diff), "lo": float(diff - K.Z * se), "hi": float(diff + K.Z * se),
            "order_of_brands_day_one_with_day_two": agree([a[..., :2].mean((1, 2, 3)) for a in bank], [a[..., 2].mean((1, 2)) for a in bank]),
            "level_day_two_minus_day_one": float(sum(p * (a[..., 2].mean() - a[..., :2].mean()) for p, a in zip(w, bank)))}


def score(rows, brands, questions, other, draws=K.DRAWS, full=True):
    n = Counter(r["model"] for r in rows)
    res = {"answers_read": {m: n[m] for m in K.MODELS}}
    stop = "a model gave under 90% of its answers" if any(n[m] < K.MIN_ANSWERED * K.N_CALLS / len(K.MODELS) for m in K.MODELS) else None
    C, filled = cubes(rows, brands)
    use = [c for c in K.CATEGORIES if C[c]["bank"].shape[1] >= K.MIN_BANK and C[c]["six"].shape[1] == K.N_SIX]
    res["Categories_left_out"], res["Runs_filled"] = [K.CATEGORIES[c][0] for c in K.CATEGORIES if c not in use], filled
    if len(use) < K.MIN_CATEGORIES:
        stop = stop or "fewer than four categories with enough questions"
    if stop:
        return {**res, **{h: {"verdict": "UNDETERMINED", "why": stop} for h in HYPOTHESES}}, []
    bank, six, name = [C[c]["bank"] for c in use], [C[c]["six"] for c in use], [K.CATEGORIES[c][0] for c in use]
    est = with_intervals(bank)
    res["H_Six"] = {**est["reliability_6"], "by_category": {k: reliability(components(a), 6) for k, a in zip(name, bank)}}
    res["H_Six"]["verdict"] = label_six(res["H_Six"])
    new, old = [i for i, c in enumerate(use) if c in K.SERVICES], [i for i, c in enumerate(use) if c in K.CONSUMER]
    if len(new) == len(K.SERVICES):
        t = six_against_bank([six[i] for i in new], [bank[i] for i in new], draws)
        res["H_Typical"] = {**t, "verdict": label_typical(t)}
    else:
        res["H_Typical"] = {"verdict": "UNDETERMINED", "why": "hotels or car insurance left the tests"}
    k = est["kappa"]["value"]
    oth = {c: np.stack([other[c][u] for u in C[c]["units"]]) for c in use if c in K.CONSUMER}
    x = transfer([bank[i].mean((2, 3)) for i in old], [oth[use[i]].mean(2) for i in old], k)
    res["H_Transfer"] = {**x, "by_category": dict(zip([name[i] for i in old], x["by_category"])), "verdict": label_transfer(x)}
    style = 0.0 if res["H_Transfer"]["verdict"] == "CONFIRMED" else x["style"]      # goes into every printed margin unless the check passes
    sp, cov = [spread(a) for a in bank], {}
    others = [sum(s[0] for j, s in enumerate(sp) if j != i) / sum(s[1] for j, s in enumerate(sp) if j != i) for i in range(len(bank))]      # kappa of the other categories
    for q in K.SIZES:
        got = [coverage(a.mean((2, 3)), k, q, max(200, draws // 5), np.random.default_rng([K.SEED_COVER, q, i])) for i, (a, k) in enumerate(zip(bank, others))]
        cov[q] = {"coverage": sum(x * m for x, m in got) / sum(m for _, m in got), "brands": sum(m for _, m in got), "by_category": {k: x for k, (x, _) in zip(name, got)}}
    # the registered numbers
    res["R_Style_in_the_printed_margins"] = style
    res["R_Reliability"] = {str(q): est[f"reliability_{q}"] for q in K.SIZES}
    res["R_Kappa"], res["R_Kappa_same_questions"] = est["kappa"], est["kappa_same_questions"]
    res["R_Average_gap"] = {str(q): est[f"average_gap_{q}"] for q in K.SIZES}
    res["R_Widest_gap"] = {str(q): gap(0.5, 0.5, k, q, style) for q in (*K.SIZES, K.N_BANK)}
    res["R_Margin_by_rate"] = {str(q): {str(p): [round(x, 4) for x in margin(p, k, q, style)] for p in (0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9)} for q in (*K.SIZES, K.N_BANK)}
    res["R_Margin_same_questions_asked_again"] = {str(q): {str(p): round(K.Z * float(np.sqrt(est["kappa_same_questions"]["value"] * p * (1 - p) / (q * K.RUNS))), 4) for p in (0.1, 0.3, 0.5)} for q in K.SIZES}
    res["R_Smallest_change_between_two_waves"] = {q: {p: round(x * 2 ** 0.5, 4) for p, x in d.items()} for q, d in res["R_Margin_same_questions_asked_again"].items()}      # both waves have their own error
    res["R_Presence_points"] = {str(q): round(K.PRESENCE_POINTS * K.Z * float(np.sqrt((k / q + style) * 0.25)), 1) for q in K.SIZES}      # half width at a rate of one half
    res["R_Variance_shares"] = {x[6:]: v for x, v in est.items() if x.startswith("share ")}
    if not full:
        return res, []
    res["D_Reliability_by_category"] = {x: {str(q): reliability(components(a), q) for q in K.SIZES} for x, a in zip(name, bank)}
    res["D_Reliability_models_as_a_sample"] = {str(q): float(np.mean([reliability(components(a), q, models_fixed=False) for a in bank])) for q in K.SIZES}
    res["D_Reliability_one_run"] = {str(q): float(np.mean([reliability(components(a), q, r=1) for a in bank])) for q in K.SIZES}
    res["D_Reliability_of_the_current_six_by_their_own_spread"] = {x: reliability(components(a), 6) for x, a in zip(name, six)}
    res["D_Kappa_by_category"] = {x: s[0] / s[1] for x, s in zip(name, sp)}
    res["D_Kappa_current_six"] = sum(spread(a)[0] for a in six) / sum(spread(a)[1] for a in six)
    res["D_Coverage"] = {**{str(q): v for q, v in cov.items()}, "kappa_of_the_other_categories": dict(zip(name, others))}
    got = [printed_margin(a.mean((2, 3)), y, 6, max(100, draws // 20), np.random.default_rng([K.SEED_COVER, 99, i])) for i, (a, y) in enumerate(zip(bank, others))]
    res["D_Printed_margin_from_six"] = {b: {"held": sum(g[b][0] for g in got) / n, "brands": n} for b in got[0] for n in [sum(g[b][1] for g in got)] if n}
    res["D_Transfer_by_author"] = {n: transfer([bank[i].mean((2, 3)) for i in old], [oth[use[i]].mean(2)[:, s] for i in old], k) for n, s in (("first_author", slice(0, 14)), ("second_author", slice(14, None)))}
    if new and all(use[i] in other for i in new):      # two models on both sides, and kappa of those two
        two = [bank[i][:, :, :2] for i in new]
        sv = [spread(a) for a in two]
        res["D_Transfer_hotels_and_car_insurance"] = transfer([a.mean((2, 3)) for a in two], [np.stack([other[use[i]][u] for u in C[use[i]]["units"]]).mean(2) for i in new], sum(s[0] for s in sv) / sum(s[1] for s in sv))
    for x, ii in (("consumer_categories", old), ("all_five", range(len(use)))):
        res["D_Typical_" + x] = six_against_bank([six[i] for i in ii], [bank[i] for i in ii], max(200, draws // 5))
    res["D_Days"] = days(bank)
    lv = {q["probe_id"]: q["levels"] for q in questions}
    parts = [by_part(a, [lv[q] for q in C[c]["questions"]["bank"]]) for c, a in zip(use, bank) if a.shape[1] == K.N_BANK]
    if parts:
        tot = {**{f: float(np.mean([p[0][f] for p in parts])) for f in K.FACTORS}, "the wording as a whole": float(np.mean([p[1] for p in parts]))}
        res["D_Which_part_of_the_question"] = {f: v / sum(tot.values()) for f, v in tot.items()} if sum(tot.values()) > 0 else None
        res["D_Margin_if_the_levels_were_a_draw_too"] = {"times_as_wide": float(np.sqrt(sum(p[2][0] for p in parts) / sum(p[2][1] for p in parts)))}
    res["D_Six_by_category"] = {x: {a: b for a, b in six_against_bank([s], [y], max(200, draws // 5)).items()} for x, s, y in zip(name, six, bank)}
    res["D_Level"] = {x: {"current six": float(s.mean()), "bank": float(y.mean())} for x, s, y in zip(name, six, bank)}

    def again(keep_brand=None, models=None, categories=None):
        """The three results on a part of the data, without intervals."""
        bs, sx, cs, os_ = [], [], [], []
        for c, y, s in zip(use, bank, six):
            if categories and c not in categories:
                continue
            i = np.array([keep_brand(c, u) if keep_brand else True for u in C[c]["units"]])
            y, s = y[i], s[i]
            if models:
                y, s = y[:, :, models], s[:, :, models]
            bs.append(y)
            sx.append(s)
            cs.append(c)
            if c in K.CONSUMER:
                os_.append(oth[c][i][:, :, models or slice(None)].mean(2))
        out, sp_ = {"brands": sum(map(len, bs)), "reliability_6": float(np.mean([reliability_of(y, 6) for y in bs]))}, [spread(y) for y in bs]
        j = [i for i, c in enumerate(cs) if c in K.SERVICES]
        if j:
            z = six_against_bank([sx[i] for i in j], [bs[i] for i in j], max(200, draws // 5))
            out.update({"loss_hotels_and_car_insurance": z["loss"], "p": z["p"]})
        out["held_other_author"] = transfer([y.mean((2, 3)) for y, c in zip(bs, cs) if c in K.CONSUMER], os_, sum(s[0] for s in sp_) / sum(s[1] for s in sp_))["held"]
        return out
    info = {(b["category"], b["unit"]): b for b in brands}
    tied = lambda c, u: "1" in (str(info[(c, u)]["agency_tie"]), str(info[(c, u)]["supply_tie"]))      # noqa: E731
    res["S_Without_brands_with_a_tie"] = again(lambda c, u: not tied(c, u))
    ever = {(c, u) for c in use for u, x in zip(C[c]["units"], C[c]["bank"].mean((1, 2, 3))) if x > 0}
    res["S_Only_brands_the_bank_names"] = again(lambda c, u: (c, u) in ever)
    res["S_Without_each_model"] = {m: again(models=[i for i in range(len(K.MODELS)) if K.MODELS[i] != m]) for m in K.MODELS}
    res["S_Without_each_category"] = {x: again(categories=[y for y in use if y != c]) for c, x in zip(use, name)}
    table, inside = [], []
    for c in use:
        for u, y, s in zip(C[c]["units"], C[c]["bank"].mean((1, 2, 3)), C[c]["six"].mean((1, 2, 3))):
            b, m6, m36 = info[(c, u)], margin(s, k, 6, style), margin(y, k, K.N_BANK, style)
            p = (K.N_SIX * s + K.N_BANK * y) / (K.N_SIX + K.N_BANK)
            far = abs(s - y) > K.Z * np.sqrt(k * p * (1 - p) * (1 / K.N_SIX + 1 / K.N_BANK)) + 1e-12
            inside.append(not far)
            table.append({"category": K.CATEGORIES[c][0], "brand": b["brand"], "agency_tie": b["agency_tie"], "supply_tie": b["supply_tie"], "rate_36": round(100 * y, 1), "low_36": round(100 * m36[0], 1), "high_36": round(100 * m36[1], 1),
                          "rate_current_six": round(100 * s, 1), "low_6": round(100 * m6[0], 1), "high_6": round(100 * m6[1], 1), "current_six_differs": int(far)})
    res["D_Brands_whose_current_six_differ"] = {"brands": len(inside), "differ": int(len(inside) - sum(inside)), "share": 1 - float(np.mean(inside)), "expected_by_chance": 0.05}
    z = [(c, u) for c in use for u, s in zip(C[c]["units"], C[c]["six"].mean((1, 2, 3))) if s == 0]
    res["D_Brands_the_current_six_never_name"] = {"brands": len(z), "named_by_the_bank": sum(x in ever for x in z)}
    return res, table


def reliability_of(a, q):
    """Reliability for any number of models: brand by question on the panel's mean, with the runs as they are."""
    y = a.mean((2, 3))
    B, Q = y.shape
    e = ((y - y.mean(1, keepdims=True) - y.mean(0) + y.mean()) ** 2).sum() / ((B - 1) * (Q - 1))
    t = y.mean(1).var(ddof=1) - e / Q
    return float(t / (t + e / q))


def markdown(res, table):
    k, st, pc = res["R_Kappa"]["value"], res["R_Style_in_the_printed_margins"], lambda x: f"{100 * x:.0f}"      # noqa: E731
    L = ["# What a brand's share of answers is worth: every brand with its margin", "",
         "Three AI models answered 36 shopping questions a category, three times each, on two days. The share is the percentage of those answers that name the brand. The margin says how far the share would move with 36 other questions of the same kind. "
         "It says nothing about next month or other models. " + ("Questions that another writer had put to the same models agreed with these about as often as the margin says." if st == 0 else "Questions that another writer had put to the same models differed by more than chance, so every margin here has been widened for that."), "",
         "The last columns give the share from the six questions used until now. The table describes what the models said. It is no statement about any company or its products.", "",
         "Third System sells brand diagnostics. The author's employer and its agencies have ties with the brands marked; the paper's Declarations name them. \u2020 agency work, \u2021 use of the group's products or services.", "",
         f"**Reading two brands.** With 36 questions, two brands near 50 percent differ if they are more than {pc(gap(0.5, 0.5, k, 36, st))} points apart, and two brands near 10 percent if they are more than {pc(gap(0.1, 0.1, k, 36, st))} apart. "
         f"With six questions the figures are {pc(gap(0.5, 0.5, k, 6, st))} and {pc(gap(0.1, 0.1, k, 6, st))}. Of the pairs that are really level, about one in twenty passes the line by chance.", ""]
    for c in dict.fromkeys(r["category"] for r in table):
        t = sorted((r for r in table if r["category"] == c), key=lambda r: (-r["rate_36"], r["brand"]))
        L += [f"## {c[0].upper() + c[1:]}", "", "| Brand | Share of answers, 36 questions | Margin | Share, the six in use | Margin | Do they differ? |", "|---|---|---|---|---|---|"]
        L += [f"| {r['brand']}{chr(8224) if str(r['agency_tie']) == '1' else ''}{chr(8225) if str(r['supply_tie']) == '1' else ''} | {r['rate_36']:.0f}% | {r['low_36']:.0f} to {r['high_36']:.0f} | {r['rate_current_six']:.0f}% | {r['low_6']:.0f} to {r['high_6']:.0f} | {'yes' if r['current_six_differs'] else 'no'} |" for r in t] + [""]
    return "\n".join(L)


def main():
    a = sys.argv[1:]
    raw = K.DATA / "v75_raw.jsonl"
    if a == ["--served"]:
        for x, n in sorted(Counter((r["model_requested"], r.get("served_model"), r.get("status"), r.get("run")) for r in map(json.loads, open(raw, encoding="utf-8"))).items(), key=str):
            print(*x, n)
        return
    if a not in (["--code"], ["--run"]):
        sys.exit(__doc__)
    lock_commit()
    coded, out = K.DATA / "v75_coded.csv", K.DATA / "v75_verdicts.json"
    if (coded if a == ["--code"] else out).exists():
        sys.exit("REFUSED: the output exists")
    J = lambda p: [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]      # noqa: E731
    probes = J(K.PREREG / "probes_v0_75.jsonl")

    def write(path, rows):
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    if a == ["--code"]:
        rows, wrong = code(J(raw), probes)
        write(coded, rows)
        print(len(rows), "answers read;", len(wrong), "left out because another model answered")
        for c, (label, *_) in K.CATEGORIES.items():
            t = [r for r in rows if r["category"] == c]
            print(f"{label}: {len(t)} answers, {sum(not r['named'] for r in t)} name no registry brand, {sum(r['declines'] for r in t)} decline, {sum(r['cut_short'] for r in t)} cut short")
        return
    rows, brands = read(coded), read(K.PREREG / "brands_v0_75.csv")
    res, table = score(rows, brands, probes, other_questions())
    res["D_Answers"] = {f"{m}: {x}": sum(int(r[x]) for r in rows if r["model"] == m) for m in K.MODELS for x in ("declines", "cut_short")}
    res["D_Answers"].update({f"{m}: name no registry brand": sum(not r["named"] for r in rows if r["model"] == m) for m in K.MODELS})
    if table:
        write(K.DATA / "margins_v0_75.csv", table)
        (K.DATA / "margins_v0_75.md").write_text(markdown(res, table), encoding="utf-8")
    out.write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")      # last, so that a failed table can be run again
    for h in HYPOTHESES:
        print(h, res[h]["verdict"])


if __name__ == "__main__":
    main()
