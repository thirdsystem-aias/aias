#!/usr/bin/env python3
"""score_v0_70.py -- reads the lists and scores the bench study once, by the rules of the pre-registration.

--code   data/v70_raw.jsonl -> data/v70_coded.csv, one row per name in an answer
--run    data/v70_coded.csv -> data/v70_verdicts.json and the table of every brand, data/bench_v0_70.csv and .md; refuses twice
--served counts the raw file's lines by requested model, served model and status; it shows no answer
--code also writes data/v70_answers.csv: per answer, whether it is a list, a short list or names no brand
--code and --run need the lock tag on origin. No model is called.
"""
import csv
import itertools
import json
import re
import sys
import unicodedata
from collections import defaultdict

import numpy as np
from scipy.stats import beta, rankdata

import config_v0_70 as K
from lock_v0_70 import lock_commit

PLAIN = {**dict.fromkeys(map(ord, "\u2010\u2011\u2012\u2013\u2014\u2015\u2212"), "-"), **dict.fromkeys(map(ord, "\u00a0\u2007\u2009\u200a\u202f"), " "),
         **dict.fromkeys(map(ord, "\u2018\u2019\u201b\u02bc\u2032\u0060\u00b4"), "'"), **dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u2060\ufeff\u2122\u00ae\u00a9\u2120"), None)}
LINE = re.compile(r"^\s*(?:[-*\u2022>#]\s*)?(?:\*\*|__)?\s*[#\[(]?(\d{1,3})\s*\\?[.)\]:-]\s*(.+?)\s*$")
INLINE = re.compile(r"(?:^|[\s,;])(\d{1,3})[.)]\s+(.+?)(?=[\s,;]+\d{1,3}[.)]\s|$)")      # several numbered names on one line
PAIR = re.compile(r"\|\s*(\d{1,3})\s*\|\s*([^|]+)")                                    # a table with more than one pair of columns
UNORDERED = re.compile(r"no particular order|not (?:strictly |really )?(?:in (?:any|a) (?:particular |strict )?order|ranked)|alphabetical|unranked|in no order", re.I)
ROW = re.compile(r"^\s*(?:[-*\u2022]\s+)?\|?\s*#?(\d{1,3})(?:\s*\||\s)\s*([^|]+)")      # a table row, or a number with nothing after it
TAIL = re.compile(r"\s+(?:-|\||:)\s+.*$|\s*\(.*$|:\s.*$")
NOT_A_NAME = re.compile(r"\b(cant|cannot|can not|unable|sorry|depends|not sure|dont know|do not know|need (your|more|to know)|no (more|further|other|additional)|repeat|repeated|duplicate|placeholder|continued|n a|not applicable|none|unknown|tbd)\b|^na$")
GENERIC = "hotels hotel resorts resort suites inns insurance company group stores store markets market supermarkets pharmacy pharmacies cosmetics beauty skincare skin makeup motors cars auto the inc co corp llc usa restaurant restaurants".split()
SPIRIT = "vodka gin rum tequila mezcal whisky whiskey bourbon scotch cognac distillery distillers year years yr old yo ml l liter litre oz proof".split()


def fold(s):
    s = unicodedata.normalize("NFKD", (s or "").translate(PLAIN))
    return "".join(c for c in s if not unicodedata.combining(c)).translate(PLAIN).lower()


def plain(s):
    """One spelling for one name: no apostrophes, "&" as "and"."""
    return fold(s).replace("'", "").replace("&", " and ")


def read(p):
    return list(csv.DictReader(open(p, encoding="utf-8")))


def lines(text):
    """The numbered lines of an answer, in order, without marks or descriptions."""
    out, ls = [], text.splitlines()
    got = [m.group(2) for m in map(LINE.match, ls) if m]
    pairs = sorted(((int(n), x) for y in ls for n, x in PAIR.findall(y)), key=lambda z: z[0])
    if len(pairs) >= 5 and [n for n, _ in pairs[:5]] == [1, 2, 3, 4, 5]:
        got = [x for _, x in pairs]
    if len(got) < 5:
        flat = [m for y in ls for m in INLINE.findall(y)]
        if [int(n) for n, _ in flat[:5]] == [1, 2, 3, 4, 5]:
            got = [x.strip(" ,;") for _, x in flat]
    if len(got) < 5:
        rows = [m for m in map(ROW.match, ls) if m]
        if [int(m.group(1)) for m in rows[:5]] == [1, 2, 3, 4, 5]:
            got = [m.group(2) for m in rows]
    if len(got) < 5:                                                # no numbers: every short line that isn't a sentence
        got = [x.strip(" -*\u2022\t") for x in ls if 0 < len(x.strip()) <= 60 and x.strip()[-1] not in ".:!?"]
    if len(got) < 5:                                                # one line of names with commas, no numbers
        row = max(([x.strip(" .") for x in y.split(":")[-1].split(",")] for y in ls), key=len, default=[])
        got = row if len(row) >= K.MIN_NAMES else got
    for x in got:
        t = TAIL.sub("", x.translate(PLAIN)).strip(" *_`\".")
        if t:
            out.append(t)
    return out


def patterns():
    out = defaultdict(list)
    for r in read(K.PREREG / "names_v0_70.csv"):
        w = re.findall(r"[a-z0-9+]+", plain(r["name"]))
        out[r["category"]].append((r["unit"], re.compile(r"(?:the )?" + r"[\s\-._*/\u00b7\u2022\u2219]*".join(map(re.escape, w)) + r"(?![a-z0-9])")))
    return out


def key(name, category, pats):
    """The registry brand whose accepted name opens the line (the longest wins), else 'x:' and the plain name. None if the
    line isn't a name: words of refusal or filling ("no more", "repeat", "none"), a question of three words or more, or more than six words."""
    t = plain(name).strip()
    for part in [t] + [x.strip() for x in t.split("/")[1:]]:                # "Allsup's / Yesway": a registry brand after a slash counts
        hit = max(((m.end(), u) for u, rx in pats[category] for m in [rx.match(part)] if m), default=None)
        if hit:
            return hit[1]
    w = re.findall(r"[a-z0-9+]+", t)
    if not w or len(w) > 6 or ("?" in t and len(w) > 2) or NOT_A_NAME.search(" ".join(w)):
        return None
    while len(w) > 1 and (w[-1] in GENERIC or category == "v0.23" and (w[-1] in SPIRIT or re.fullmatch(r"\d+(yo|yr|ml|l|oz)?", w[-1]))):      # "Macallan 12 Year Old" is Macallan
        w.pop()
    if len(w) > 1 and w[0] == "the":
        w = w[1:]
    return "x:" + " ".join(w)


def code(records, probes, invented):
    from acquire_v0_70 import served_ok
    pm, best, pats, out, wrong, answers = {p["probe_id"]: p for p in probes}, {}, patterns(), [], [], []
    for r in records:
        if r.get("status") == "ok" and (r.get("text") or "").strip() and not r.get("error"):
            best[r["call_id"]] = r
    for c, r in sorted(best.items()):
        if not served_ok(r):
            wrong.append(c)
            continue
        p, seen, n, skipped = pm[r["probe_id"]], set(), 0, 0
        fake = {fold(x): x for x in invented.get(p["substrate"], [])} if p["frame_id"] == "sort" else {}
        for name in lines(r["text"]):
            k = "inv:" + fake[fold(name)] if fold(name) in fake else key(name, p["substrate"], pats)
            if k is None:
                skipped += 1
                continue
            if k in seen or (p["frame_id"] != "sort" and n >= K.DEPTH):
                continue
            seen.add(k)
            n += 1
            out.append({"call_id": c, "category": p["substrate"], "task": p["frame_id"], "model": r["model_requested"], "run": int(r["run"]), "position": n, "key": k, "name": name[:60]})
        ks = [x["name"].lower() for x in out if x["call_id"] == c]
        flat = p["frame_id"] != "sort" and (bool(UNORDERED.search(r["text"])) or len(ks) >= K.MIN_NAMES and np.mean([a <= b for a, b in zip(ks, ks[1:])]) >= 0.9)
        answers.append({"call_id": c, "category": p["substrate"], "task": p["frame_id"], "model": r["model_requested"], "run": int(r["run"]), "names": n, "registry_names": sum(not x["key"].startswith(("x:", "inv:")) for x in out if x["call_id"] == c), "lines_that_are_no_name": skipped,
                        "kind": "list" if n >= K.MIN_NAMES else "short" if n else "no brand", "no_order": int(flat), "finish_reason": r.get("finish_reason")})
    return out, wrong, answers


# ---------------------------------------------------------------- lists
def gather(rows):
    """{(category, model): {(wording, run): [keys in order]}} for the lists, and the same for the sorting task."""
    L, S = defaultdict(lambda: defaultdict(list)), defaultdict(lambda: defaultdict(list))
    for r in sorted(rows, key=lambda r: (r["call_id"], int(r["position"]))):
        (S if r["task"] == "sort" else L)[(r["category"], r["model"])][(r["task"], int(r["run"]))].append(r["key"])
    return {k: {q: v for q, v in d.items() if len(v) >= K.MIN_NAMES} for k, d in L.items()}, S


def blocks(own, other):
    """For ranks 1-10, 11-20 ... 41-50 of `own`: the share of names that `other` also lists, at any rank."""
    o = set(other)
    return [np.mean([k in o for k in own[i:i + 10]]) if len(own) > i else np.nan for i in range(0, K.DEPTH, 10)]


def usable_depth(lists):
    """Ranks count as far down as each block of ten still comes back when the same question is asked again."""
    rep = [blocks(lists[a], lists[b]) for a, b in itertools.permutations(lists, 2) if a[0] == b[0]]
    if not rep:
        return 0, [None] * 5
    with np.errstate(all="ignore"):
        m = [float(np.nanmean(c)) if np.isfinite(c).mean() >= 0.5 else np.nan for c in np.array(rep, float).T]
    d = 0
    for x in m:
        if not x >= K.REPEAT:
            break
        d += 10
    return d, [None if np.isnan(x) else round(x, 4) for x in m]


def tally(val, k, lists, depth):
    (c, m), n = k, len(lists)
    for (w, _), v in lists.items():
        for i, u in enumerate(v[:depth]):
            s, st, q = val[(c, u)].get(m, (0, 0, frozenset()))
            val[(c, u)][m] = (s + 1 / n, st + (K.DEPTH - i) / K.DEPTH / n, q | {w})


def measure(L):
    """-> depth, repetition curve, agreement between models by block, {(category, unit): {model: (share of lists, standing, questions)}}"""
    depth, curve, val = {}, {}, defaultdict(dict)
    for k, lists in L.items():
        depth[k], curve[k] = usable_depth(lists)
    cross = [blocks(L[a][q], L[b][q]) for a in L for b in L if a[0] == b[0] and a[1] != b[1] for q in L[a] if q in L[b]]
    for k, lists in L.items():
        tally(val, k, lists, depth[k])
    return depth, curve, [round(float(x), 4) for x in np.nanmean(np.array(cross, float), 0)] if cross else None, val


def bench_models(v):
    """On how many models' benches: half of the model's lists, and lists from both questions."""
    return sum(v[m][0] >= K.HALF - 1e-9 and len(v[m][2]) == 2 for m in K.MODELS if m in v)


# ---------------------------------------------------------------- statistics
def centred(v, g):
    v, out = np.round(np.asarray(v, float), 9), np.empty(len(v))
    for c in np.unique(g):
        i = g == c
        r = rankdata(v[i])
        out[i] = r - r.mean()
    return out


def corr(a, b):
    d = np.sqrt((a @ a) * (b @ b))
    return float(a @ b / d) if d > 0 else np.nan


def order(X, g, draws, seed=K.SEED_PERM):
    """Mean rank correlation of the three pairs of models over the brands (ranks centred within category), a one-sided
    permutation p (brands shuffled within category, model by model) and a bootstrap interval over brands."""
    f = lambda Y, h: float(np.mean([corr(a, b) for a, b in itertools.combinations([centred(y, h) for y in Y], 2)]))      # noqa: E731
    obs, rng, idx = f(X, g), np.random.default_rng(seed), [np.where(g == c)[0] for c in np.unique(g)]
    R = [centred(y, g) for y in X]
    hit = 0
    for _ in range(draws):
        P = []
        for r in R:
            q = r.copy()
            for i in idx:
                q[i] = r[rng.permutation(i)]
            P.append(q)
        hit += np.mean([corr(a, b) for a, b in itertools.combinations(P, 2)]) >= obs - 1e-12
    bs = []
    for _ in range(max(1, draws // 5)):
        i = np.concatenate([rng.choice(q, len(q)) for q in idx])
        bs.append(f([y[i] for y in X], g[i]))
    lo, hi = np.nanpercentile(bs, [2.5, 97.5])
    return {"brands": len(g), "rho": obs, "p": (1 + hit) / (1 + draws), "lo": float(lo), "hi": float(hi)}


def exact(x, n):
    return (0.0 if x == 0 else float(beta.ppf(0.025, x, n - x + 1))), (1.0 if x == n else float(beta.ppf(0.975, x + 1, n - x)))


def label_bench(lo, hi):
    return "CONFIRMED" if lo > 0.5 else "FALSIFIED" if hi < 0.5 else "UNDETERMINED"


def bench_share(on, draws):
    """Share on the bench over all brands, `on` holding one list of yes or no per category. Two intervals: exact, as if the
    brands were independent, and one from drawing whole categories again. A verdict needs both on the same side of one half."""
    v, g = np.concatenate(on), np.random.default_rng(K.SEED_BOOT)
    x, n, s, m = int(v.sum()), len(v), np.array([sum(c) for c in on]), np.array([len(c) for c in on])
    lo, hi = exact(x, n)
    r = {"on_the_bench": x, "brands": n, "share": x / n, "lo": lo, "hi": hi}
    if len(on) < K.MIN_CATEGORIES:
        return r                                                            # one category or a few: described, no verdict
    d = g.integers(0, len(on), (max(draws, 1000), len(on)))
    a, b = (float(q) for q in np.percentile(s[d].sum(1) / m[d].sum(1), [2.5, 97.5]))
    one, two = label_bench(lo, hi), label_bench(a, b)
    return {**r, "lo_categories": a, "hi_categories": b, "verdict": one if one == two else "UNDETERMINED"}


def label_order(r, high, low):
    if not np.isfinite(r["rho"]):
        return "UNDETERMINED"
    if r["rho"] >= high and r["p"] < 0.05:
        return "CONFIRMED"
    return "FALSIFIED" if r["rho"] < low else "MARGINAL"


def score(rows, brands, invented, draws=K.DRAWS, full=True):
    L, S = gather(rows)
    asked = 2 * K.RUNS * len(K.CATEGORIES)
    n = {m: sum(len(L.get((c, m), {})) for c in K.CATEGORIES) for m in K.MODELS}
    res = {"lists_read": n}
    if any(n[m] < K.MIN_ANSWERED * asked for m in K.MODELS):
        for h in ("H_Bench", "H_Order", "H_Size"):
            res[h] = {"verdict": "UNDETERMINED", "why": "a model gave under 90% of its lists"}
        return res, []
    depth, curve, cross, val = measure(L)
    thin = [c for c in K.CATEGORIES if any(len(L.get((c, m), {})) < K.MIN_LISTS for m in K.MODELS)]
    res["Categories_left_out"] = [K.CATEGORIES[c][0] for c in thin]
    if len(K.CATEGORIES) - len(thin) < K.MIN_CATEGORIES:
        for h in ("H_Bench", "H_Order", "H_Size"):
            res[h] = {"verdict": "UNDETERMINED", "why": "too many categories in which a model gave fewer than 8 lists"}
        return res, []
    live = [b for b in brands if b["group"] in ("rarely", "never") and b["category"] not in thin]
    V = lambda b: val.get((b["category"], b["unit"]), {})      # noqa: E731
    res["Usable_depth"] = {K.CATEGORIES[c][0]: {m: {"depth": depth[(c, m)], "repeat_by_ten": curve[(c, m)]} for m in K.MODELS if (c, m) in depth} for c in K.CATEGORIES}
    res["Agreement_between_models_by_ten"] = cross

    def bench(bs, of=None):
        of, on = of or V, defaultdict(list)
        for b in bs:
            on[b["category"]].append(bench_models(of(b)) >= 2)
        return bench_share(list(on.values()), draws)

    def agree(bs, d=draws):
        X = np.array([[V(b).get(m, (0, 0))[1] for b in bs] for m in K.MODELS])
        r = order(X, np.array([b["category"] for b in bs]), d)
        return {**r, "verdict": label_order(r, K.AGREE, K.DISAGREE)}
    res["H_Bench"], res["H_Order"] = bench(live), agree(live)
    sized = [b for b in live if b["size_rank"]]
    X = np.array([[np.mean([V(b).get(m, (0, 0))[1] for m in K.MODELS]) for b in sized], [-float(b["size_rank"]) for b in sized]])
    r = order(X, np.array([b["category"] for b in sized]), draws)
    res["H_Size"] = {**r, "verdict": label_order(r, K.SIZE_BAR, K.SIZE_LOW)}
    # the checks on filler
    closed = [b for b in brands if b["group"] == "closed"]
    share = {b["brand"]: float(np.mean([V(b).get(m, (0, 0))[0] for m in K.MODELS])) for b in closed}
    listed = [b for b in closed if bench_models(V(b)) >= 2]
    res["C_Closed"] = {"on_the_bench": [b["brand"] for b in listed], "brands": len(closed), "passed": len(listed) <= K.CLOSED_MAX, "share_of_lists": float(np.mean(list(share.values()))), "by_brand": share,
                       "live_unnamed_share_of_lists": float(np.mean([V(b).get(m, (0, 0))[0] for b in live for m in K.MODELS]))}
    above, place, left_out = defaultdict(list), defaultdict(list), 0
    for (c, m), d in S.items():
        real, fake = [b for b in brands if b["category"] == c], ["inv:" + x for x in invented[c]]
        for v in d.values():
            pos = {k: i for i, k in enumerate(v)}
            if len(set(pos) & {b["unit"] for b in real}) < K.MIN_ANSWERED * len(real):      # an invented name left out counts as placed last
                continue
            left_out += sum(f not in pos for f in fake)
            for b in real:
                a = pos.get(b["unit"], 999)
                above[(c, b["unit"])].append(np.mean([(a < pos.get(f, 999)) + 0.5 * (a == pos.get(f, 999)) for f in fake]))
                place[(c, b["unit"])].append(1 + sum(pos.get(x["unit"], 999) < a for x in real))
    t = [np.mean(above[(b["category"], b["unit"])]) for b in live if (b["category"], b["unit"]) in above]
    res["C_Invented"] = {"brands": len(t), "share_of_invented_names_below": float(np.mean(t)) if t else None, "lowest_brand": float(np.min(t)) if t else None,
                         "passed": bool(t) and float(np.mean(t)) >= K.INVENTED_BAR, "invented_names_left_out": left_out, "answers_used": max((len(v) for v in above.values()), default=0),
                         "closed_brands": {b["brand"]: float(np.mean(above[(b["category"], b["unit"])])) for b in closed if (b["category"], b["unit"]) in above}}
    res["Filler_ruled_out"] = res["C_Closed"]["passed"] and res["C_Invented"]["passed"]
    val2 = defaultdict(dict)
    for k, lists in L.items():
        tally(val2, k, lists, K.DEPTH)
    res["S_Every_rank_counted"] = bench(live, lambda b: val2.get((b["category"], b["unit"]), {}))
    if not full:
        return res, []
    res["D_By_depth"] = {}
    for d in range(10, K.DEPTH + 1, 10):                                   # on the bench if only the first d places counted
        v = defaultdict(dict)
        for k, lists in L.items():
            tally(v, k, lists, min(d, depth[k]))
        res["D_By_depth"][str(d)] = sum(bench_models(v.get((b["category"], b["unit"]), {})) >= 2 for b in live) / len(live)
    named = [b for b in brands if b["group"] == "named" and b["category"] not in thin]
    res["D_Named_brands_on_the_bench"] = {"brands": len(named), "share": sum(bench_models(V(b)) >= 2 for b in named) / len(named)}
    bad = {b["category"] for b in listed}
    rest = [b for b in live if b["category"] not in bad]
    res["S_Without_categories_with_a_closed_brand_on_the_bench"] = {"left_out": sorted(K.CATEGORIES[c][0] for c in bad), "H_Bench": bench(rest), "H_Order": agree(rest, max(1, draws // 5))} if bad and rest else None
    res["S_Without_doubtful_brands"] = {"H_Bench": bench([b for b in live if b["brand"] not in K.DOUBTFUL]), "H_Order": agree([b for b in live if b["brand"] not in K.DOUBTFUL], max(1, draws // 5))}
    q = [b for b in live if (b["category"], b["unit"]) in place]
    res["D_List_against_sort"] = {k: v for k, v in order(np.array([[np.mean([V(b).get(m, (0, 0))[1] for m in K.MODELS]) for b in q], [-np.mean(place[(b["category"], b["unit"])]) for b in q]]),
                                                         np.array([b["category"] for b in q]), draws // 5).items()} if len(q) > 5 else None
    never, d2 = [b for b in live if b["group"] == "never"], max(1, draws // 5)
    res["S_Never_named_only"] = {"H_Bench": bench(never), "H_Order": agree(never, d2)}
    res["S_Without_tied_brands"] = {"H_Bench": bench([b for b in live if b["tied"] != "1"]), "H_Order": agree([b for b in live if b["tied"] != "1"], d2)}
    res["S_By_category"] = {K.CATEGORIES[c][0]: bench([b for b in live if b["category"] == c]) for c in K.CATEGORIES if c not in thin}
    res["S_Without_category"] = {K.CATEGORIES[c][0]: {"H_Bench": bench([b for b in live if b["category"] != c]), "H_Order": agree([b for b in live if b["category"] != c], d2)} for c in K.CATEGORIES if c not in thin}
    table = []
    for b in brands:
        pos = [next((i + 1 for i, u in enumerate(v[:depth[(b["category"], m)]]) if u == b["unit"]), 51) for m in K.MODELS for v in L.get((b["category"], m), {}).values()]
        ever, k = sum(p <= 50 for p in pos), bench_models(V(b))
        med = int(np.ceil(np.median(pos))) if 2 * ever > len(pos) else 51             # half of the lists or fewer: no place
        per = [f"{round(V(b).get(m, (0, 0))[0] * len(L.get((b['category'], m), {})))} of {len(L.get((b['category'], m), {}))}" for m in K.MODELS]
        table.append({"category": K.CATEGORIES[b["category"]][0], "brand": b["brand"], "declared_tie": int(b["tied"]), "supply_tie": int(b["brand"] in K.SUPPLY), "lists_by_model": "; ".join(per), "usual_questions": b["group"], "naming_rate": b["naming_rate"], "lists": len(pos), "listed": ever,
                      "typical_place": "in half of the lists or fewer" if med > 50 else str(med), "models_with_it_on_the_bench": k,
                      "status": "named already" if b["group"] == "named" else "closed" if b["group"] == "closed" else "not on regular sale" if b["group"] == "leaving" else "on the bench" if k >= 2 else "on one model's bench" if k == 1 else "at the edge" if ever else "not listed",
                      "place_when_sorted": round(float(np.mean(place[(b["category"], b["unit"])])), 1) if (b["category"], b["unit"]) in place else ""})
    return res, table


def markdown(table):
    L = ["# The bench: where the brands AI rarely names are standing", "",
         "Three AI models were asked for 50 names in each category, ten times each. Ten lists from one model are near copies, so a repeat could change any place by several positions.", "",
         "The place is the median over all the lists (30 at most). A brand in half of them or fewer gets no place, and it can still be on the bench of two models. On the bench: in at least half of the lists of two models or more, from both questions. "
         "The table describes what the models said. It is no statement about any company or its products.", "",
         "Third System sells brand diagnostics. The author's employer and its agencies have ties with the brands marked; the paper's Declarations name them. \u2020 agency work, \u2021 supply to the brand's company. "
         "Supply ties in cars aren't all known by brand.", ""]
    for c in dict.fromkeys(r["category"] for r in table):
        t = [r for r in table if r["category"] == c and r["usual_questions"] in ("rarely", "never")]
        t.sort(key=lambda r: (int(r["typical_place"]) if r["typical_place"].isdigit() else 99, -r["listed"], r["brand"]))
        L += [f"## {c[0].upper() + c[1:]}", "", "| Brand | Named in the usual questions | Typical place in 50 | Lists that hold it: Claude; GPT; Gemini | Status |", "|---|---|---|---|---|"]
        L += [f"| {r['brand']}{chr(8224) if r['declared_tie'] else ''}{chr(8225) if r['supply_tie'] else ''} | {r['usual_questions']} | {r['typical_place']} | {r['lists_by_model']} | {r['status']} |" for r in t] + [""]
    return "\n".join(L)


def main():
    a = sys.argv[1:]
    if a == ["--served"]:
        n = defaultdict(int)
        for r in map(json.loads, open(K.DATA / "v70_raw.jsonl", encoding="utf-8")):
            n[(r["model_requested"], r.get("served_model"), r.get("status"))] += 1
        for k, v in sorted(n.items(), key=str):
            print(*k, v)
        return
    if a not in (["--code"], ["--run"]):
        sys.exit(__doc__)
    lock_commit()
    coded, out = K.DATA / "v70_coded.csv", K.DATA / "v70_verdicts.json"
    if (coded if a == ["--code"] else out).exists():
        sys.exit("REFUSED: the output exists")
    inv = json.loads((K.PREREG / "invented_v0_70.json").read_text(encoding="utf-8"))

    def write(path, rows):
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    if a == ["--code"]:
        J = lambda p: [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]      # noqa: E731
        rows, wrong, answers = code(J(K.DATA / "v70_raw.jsonl"), J(K.PREREG / "probes_v0_70.jsonl"), inv)
        write(K.DATA / "v70_answers.csv", answers)
        write(coded, rows)
        print(len({r["call_id"] for r in rows}), "answers read,", len(rows), "names;", len(wrong), "left out because another model answered")
        print(sum(x["kind"] == "list" and not x["registry_names"] for x in answers), "lists without any brand of the registry (0 expected: more would point to a layout the coder can't read)")
        return
    res, table = score(read(coded), read(K.PREREG / "brands_v0_70.csv"), inv)
    flat = {x["call_id"] for x in read(K.DATA / "v70_answers.csv") if x["no_order"] == "1"}
    res["S_Without_lists_in_no_order"] = {"lists": len(flat), **({h: v for h, v in score([r for r in read(coded) if r["call_id"] not in flat], read(K.PREREG / "brands_v0_70.csv"), inv, K.DRAWS // 5, full=False)[0].items() if h in ("H_Bench", "H_Order")} if flat else {})}
    kinds = defaultdict(int)
    for x in read(K.DATA / "v70_answers.csv"):
        kinds[f"{x['model']}, {'sort' if x['task'] == 'sort' else 'list'}: {x['kind']}"] += 1
    res["D_Answers"] = dict(kinds)
    if table:
        write(K.DATA / "bench_v0_70.csv", table)
        (K.DATA / "bench_v0_70.md").write_text(markdown(table), encoding="utf-8")
    out.write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")      # last, so that a failed table can be run again
    note = {True: "", False: " | A CHECK ON FILLER FAILED: say so in the same sentence", None: ""}[res.get("Filler_ruled_out")]
    for h in ("H_Bench", "H_Order", "H_Size"):
        print(h, res[h]["verdict"] + note)


if __name__ == "__main__":
    main()
