#!/usr/bin/env python3
"""score_v0_69.py -- codes the one-name answers and scores the study once, by the rules of the pre-registration.

--code   data/v69_raw.jsonl -> data/v69_coded.csv
--run    data/v69_coded.csv -> data/v69_verdicts.json, data/v69_brands.csv, and who gets each brand's buyer:
         data/who_gets_the_buyer_v0_69.csv and .md; refuses twice
--served counts the raw file's lines by requested model, served model and status; it shows no answer
--code and --run need the lock tag on origin. No model is called.
"""
import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict

import numpy as np

import config_v0_69 as K
from lock_v0_69 import lock_commit

PLAIN = {**dict.fromkeys(map(ord, "\u2010\u2011\u2012\u2013\u2014\u2015\u2212"), "-"), **dict.fromkeys(map(ord, "\u00a0\u2007\u2009\u200a\u202f"), " "),
         **dict.fromkeys(map(ord, "\u2018\u2019\u201b\u02bc\u2032\u0060\u00b4"), "'"), **dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u2060\ufeff"), None)}


NO_BRAND = re.compile(r"\b(can't|cannot|can not|unable|sorry|depends|not sure|don't know|do not know|need (your|more|to know)|without knowing|no single|none|unknown|n/a|not applicable)\b|\?")
ENDINGS = {"market", "markets", "stores", "store", "inc", "cosmetics", "beauty", "insurance"}


def fold(s):
    s = unicodedata.normalize("NFKD", (s or "").translate(PLAIN))
    return "".join(c for c in s if not unicodedata.combining(c)).translate(PLAIN).lower()


def read(p):
    return list(csv.DictReader(open(p, encoding="utf-8")))


def patterns():
    """{category: [(unit, regex)]} from the frozen list of names; any run of spaces, dashes, dots or middle dots may stand between words."""
    out = defaultdict(list)
    for r in read(K.PREREG / "names_v0_69.csv"):
        w = re.findall(r"[a-z0-9&+']+", fold(r["name"]))
        out[r["category"]].append((r["unit"], re.compile(r"(?<![a-z0-9])" + r"[\s\-._*/\u00b7\u2022\u2219]*".join(map(re.escape, w)) + r"(?![a-z0-9])")))
    return out


def pick(text, category, focal, pats):
    """The registry brand an answer offers: the first one named that isn't the brand asked about; the longer name wins a tie.
    'SAME' if it names only that brand. With no listed brand: 'NONE' if it names no brand at all (words of refusal or doubt, or
    more than six words), else 'OTHER', a brand outside the lists. A name that the answer rejects still counts if it comes
    first; with one-name answers that is rare."""
    t, hits, same = fold(text), [], False
    for u, rx in pats[category]:
        for m in rx.finditer(t):
            same |= u == focal
            hits.append((m.start(), -len(m.group()), u))
    # a name inside a longer name of another brand doesn't count ("Kroger" in "Kroger Pharmacy" is one brand)
    keep = [h for h in hits if not any(o != h and o[0] <= h[0] and h[0] - h[1] <= o[0] - o[1] and o[1] < h[1] for o in hits)]
    keep = [h for h in keep if h[2] != focal]
    if keep:
        return min(keep)[2]
    if same:
        return "SAME"
    return "NONE" if NO_BRAND.search(t) or len(t.split()) > 6 else "OTHER"


def code(records, probes):
    from acquire_v0_69 import served_ok
    pm, best, pats, out, wrong = {p["probe_id"]: p for p in probes}, {}, patterns(), [], []
    for r in records:
        if r.get("status") == "ok" and (r.get("text") or "").strip() and not r.get("error"):
            best[r["call_id"]] = r
    for c, r in sorted(best.items()):
        if not served_ok(r):
            wrong.append(c)
            continue
        p = pm[r["probe_id"]]
        out.append({"call_id": c, "category": p["substrate"], "unit": p["brand_id"], "wording": p["frame_id"], "model": r["model_requested"], "run": r["run"],
                    "offered": pick(r["text"], p["substrate"], p["brand_id"], pats), "text": " ".join(r["text"].split())[:120]})
    return out, wrong


# ---------------------------------------------------------------- who gets the buyer (descriptive, every brand)
def tidy(text):
    """One key for one outside brand: no apostrophes, no leading "the", no generic last word."""
    w = re.sub(r"[^a-z0-9& ]+", " ", fold(text).replace("'", "")).split()
    w = w[1:] if len(w) > 1 and w[0] == "the" else w
    while len(w) > 1 and w[-1] in ENDINGS:
        w.pop()
    return " ".join(w)


def outside(rows):
    """{(category, key): the spelling most used} and the outside names that were written in more than one way."""
    seen = defaultdict(Counter)
    for r in rows:
        if r["offered"] == "OTHER":
            seen[(r["category"], tidy(r["text"]))][r["text"].strip(" .*\"")] += 1
    return {k: min(c, key=lambda x: (-c[x], x)) for k, c in seen.items()}, {f"{k[0]}: {k[1]}": sorted(c) for k, c in seen.items() if len(c) > 1}


NOBODY = "(no other brand)"


def who_gets(rows, pred, names):
    """One row per brand, in counts of answers: the brands its buyers are sent to most, ties shown as ties; a clear heir if
    one brand has two thirds of the answers and eight at least, from two models and both situations; how often the predicted
    rival was named; and the brands whose buyers it receives, from three answers on."""
    shown, _ = outside(rows)
    to, by, ways = defaultdict(Counter), defaultdict(set), defaultdict(set)
    for r in rows:
        k = (r["category"], r["unit"])
        who = NOBODY if r["offered"] in ("SAME", "NONE") else shown[(r["category"], tidy(r["text"]))] if r["offered"] == "OTHER" else names[(r["category"], r["offered"])]
        to[k][who] += 1
        by[(*k, who)].add(r["model"])
        ways[(*k, who)].add(r["wording"])
    tied, out = {names[(p["category"], p["unit"])] for p in pred if p["tied"] == "1"}, []
    for p in pred:
        k = (p["category"], p["unit"])
        if k not in to:
            continue
        n, steps = sum(to[k].values()), defaultdict(list)
        for w, v in to[k].items():
            steps[v].append(w)
        rank = [(sorted(steps[v]), v) for v in sorted(steps, reverse=True)][:3]
        first, v = rank[0]
        heir = first[0] if len(first) == 1 and first[0] != NOBODY and v >= max(K.CLEAR_MIN, K.CLEAR * n - 1e-9) and len(by[(*k, first[0])]) >= 2 and len(ways[(*k, first[0])]) == 2 else ""
        sends = sorted(((c[p["brand"]], names[q], sum(c.values())) for q, c in to.items() if q[0] == k[0] and q != k and c[p["brand"]] >= K.RECEIVES), key=lambda x: (-x[0], x[1]))
        rival = names.get((k[0], p["rival"]), "")
        out.append({"category": K.CATEGORIES[k[0]][0], "brand": p["brand"], "declared_tie": int(p["tied"]), "answers": n, "clear_heir": heir,
                    **{f"{x}_{y}": z for x, i in (("first", 0), ("second", 1), ("third", 2)) for y, z in
                       (("named", " = ".join(rank[i][0]) if len(rank) > i else ""), ("answers", rank[i][1] if len(rank) > i else ""),
                        ("models", " = ".join(str(len(by[(*k, w)])) for w in rank[i][0]) if len(rank) > i else ""))},
                    "predicted_rival": rival, "answers_naming_the_rival": to[k][rival] if rival else "", "most_named_in_v1_37": names[(k[0], p["biggest"])],
                    "answers_outside_the_lists": sum(x["offered"] == "OTHER" for x in rows if (x["category"], x["unit"]) == k), "answers_with_no_brand": to[k][NOBODY],
                    "receives_from": "; ".join(f"{b} ({v} of {m})" for v, b, m in sends[:3]), "tied_brands_in_row": "; ".join(sorted(b for b in tied if b in [w for ws, _ in rank for w in ws] + [rival, p["brand"]] + [x[1] for x in sends[:3]]))})
    return out


def markdown(table):
    tied = {r["brand"] for r in table if r["declared_tie"]}
    mark = lambda s: " and ".join(x + ("\u2020" if x in tied else "") for x in s.split(" = "))      # noqa: E731
    L = ["# Who gets the buyer when your brand isn't available", "",
         "Twelve answers from three AI models. A repeat could change any row that isn't marked as a clear heir, and some that are.", "",
         "A clear heir has at least 8 of 12 answers, from at least two models and in both situations. \"(no other brand)\" counts answers that named none. "
         "The table describes what the models said. It is no statement about any company's competitors, products or quality.", "",
         "Third System sells brand diagnostics. The author works for Samsung Electronics America, whose affiliated agencies have worked for the brands marked \u2020.", ""]
    for c in dict.fromkeys(r["category"] for r in table):
        L += [f"## {c[0].upper() + c[1:]}", "", "| If this brand isn't available | The buyer is sent to | Then to | Clear heir | Rival predicted before | Answers naming that rival | It receives buyers of |", "|---|---|---|---|---|---|---|"]
        cell = lambda r, n: f"{mark(r[n + '_named'])} ({r[n + '_answers']} of {r['answers']}{' each' if ' = ' in r[n + '_named'] else ''})" if r[n + "_named"] else ""      # noqa: E731
        recv = lambda s: "; ".join(mark(x.rsplit(" (", 1)[0]) + " (" + x.rsplit(" (", 1)[1] for x in s.split("; ")) if s else ""      # noqa: E731
        L += [f"| {mark(r['brand'])} | {cell(r, 'first')} | {cell(r, 'second')} | {mark(r['clear_heir']) or 'no clear heir'} | {mark(r['predicted_rival']) or 'none'} | "
              f"{str(r['answers_naming_the_rival']) + ' of ' + str(r['answers']) if r['predicted_rival'] else ''} | {recv(r['receives_from'])} |" for r in table if r["category"] == c] + [""]
    return "\n".join(L)


# ---------------------------------------------------------------- statistics
def shares(rows):
    """{(category, brand asked about): {brand offered: share of its answers}}"""
    n = defaultdict(Counter)
    for r in rows:
        n[(r["category"], r["unit"])][r["offered"]] += 1
    return {k: {u: v / sum(c.values()) for u, v in c.items()} for k, c in n.items()}


def units(pred, sh, target="rival"):
    """Per brand with a prediction: how often the predicted brand is offered, how often the same brand is offered when
    other brands of the category are sold out (its general pull), how often the listed brand AI named most in v1.37 is offered,
    and how often the usual substitute is: the brand offered most when the category's other brands are missing."""
    out = []
    for p in pred:
        k, t = (p["category"], p["unit"]), p[target]
        if not t or k not in sh:
            continue
        other = [sh[(q["category"], q["unit"])].get(t, 0) for q in pred if q["category"] == p["category"] and q["unit"] not in (p["unit"], t) and (q["category"], q["unit"]) in sh]
        pool = [sh[(q["category"], q["unit"])] for q in pred if q["category"] == p["category"] and q["unit"] != p["unit"] and (q["category"], q["unit"]) in sh]
        usual = max(sorted({u for s in pool for u in s} - {"OTHER", "SAME", "NONE", p["unit"]}), key=lambda u: sum(s.get(u, 0) for s in pool), default="")
        out.append({**p, "usual_substitute": usual, "usual": sh[k].get(usual, 0), "hit": sh[k].get(t, 0), "general": float(np.mean(other)), "big": sh[k].get(p["biggest"], 0), "next": sh[k].get(p["beside"], 0),
                    "any3": sum(sh[k].get(u, 0) for u in p["rivals3"].split("|") if u), "bigthree": sum(sh[k].get(u, 0) for u in p["big3"].split("|"))})
    return out


def intervals(us, seed=K.SEED_BOOT, draws=K.DRAWS, clusters=False):
    """95% percentile intervals; brands are resampled within category, or whole categories if clusters."""
    a = np.array([[u["hit"], u["general"], u["big"], u["any3"], u["bigthree"], u["next"], u["usual"]] for u in us])
    g = np.array([u["category"] for u in us])
    idx, rng = [np.where(g == c)[0] for c in np.unique(g)], np.random.default_rng(seed)
    f = lambda m: [m[0] - m[1], m[0] - m[2], m[3] - m[4], m[0] / m[1] if m[1] > 0 else np.inf, m[0] - m[5], m[0] - m[6]]      # noqa: E731
    bs = [f(a[np.concatenate([idx[i] for i in rng.integers(0, len(idx), len(idx))] if clusters else [rng.choice(q, len(q)) for q in idx])].mean(0)) for _ in range(draws)]
    lo, hi = np.percentile(np.array(bs), [2.5, 97.5], axis=0)
    est, m = f(a.mean(0)), a.mean(0)
    name = ("lift", "rival_minus_biggest", "three_rivals_minus_three_biggest", "ratio", "rival_minus_beside", "rival_minus_usual_substitute")
    num = lambda v: float(v) if np.isfinite(v) else None      # noqa: E731
    return {"brands": len(us), "share_rival": float(m[0]), "share_rival_elsewhere": float(m[1]), "share_biggest": float(m[2]), "share_three_rivals": float(m[3]),
            "share_three_biggest": float(m[4]), "share_beside": float(m[5]), "share_usual_substitute": float(m[6]), **{n: {"est": num(e), "lo": num(x), "hi": num(y)} for n, e, x, y in zip(name, est, lo, hi)}}


def label_rival(r):
    """The ratio is read on the point estimate. A gain above zero that ends below 3 points is real and very small: no pass."""
    if r["lift"]["lo"] > 0 and r["lift"]["hi"] < K.SMALL:
        return "UNDETERMINED"
    if r["lift"]["lo"] > 0 and (r["ratio"]["est"] is None or r["ratio"]["est"] >= K.RATIO_BAR):
        return "CONFIRMED"
    return "FALSIFIED" if r["lift"]["hi"] < K.SMALL else "UNDETERMINED"


def label_versus(x):
    return "CONFIRMED" if x["lo"] > 0 else "FALSIFIED" if x["hi"] < 0 else "UNDETERMINED"


def score(rows, pred, draws=K.DRAWS, full=True):
    need = K.N_PROBES * K.RUNS * K.MIN_ANSWERED
    n = Counter(r["model"] for r in rows)
    res = {"answers": {m: n[m] for m in K.MODELS}}
    if any(n[m] < need for m in K.MODELS):
        for h in ("H_Rival", "H_Rival_Beats_Biggest"):
            res[h] = {"verdict": "UNDETERMINED", "why": "a model answered under 90% of its questions"}
        return res, []
    us = units(pred, shares(rows))
    r = intervals(us, draws=draws)
    away = {"answers_outside_the_lists": sum(x["offered"] == "OTHER" for x in rows) / len(rows), "answers_with_no_brand": sum(x["offered"] in ("SAME", "NONE") for x in rows) / len(rows)}
    res["H_Rival"] = {"verdict": label_rival(r), **{k: r[k] for k in ("brands", "share_rival", "share_rival_elsewhere", "lift", "ratio")}, **away}
    res["H_Rival_Beats_Biggest"] = {"verdict": label_versus(r["rival_minus_biggest"]), "share_rival": r["share_rival"], "share_biggest": r["share_biggest"], **r["rival_minus_biggest"], **away}
    if not full:
        return res, us
    res["D_Lists_of_three"] = {k: r[k] for k in ("share_three_rivals", "share_three_biggest", "three_rivals_minus_three_biggest")}
    res["D_Usual_substitute"] = {k: r[k] for k in ("share_usual_substitute", "rival_minus_usual_substitute")}
    res["D_Beside"] = {k: r[k] for k in ("share_beside", "rival_minus_beside")}
    kinds = Counter("registry" if x["offered"] not in ("OTHER", "SAME", "NONE") else x["offered"] for x in rows)
    res["D_Where_answers_go"] = {k: v / len(rows) for k, v in kinds.items()}
    shown, merged = outside(rows)
    res["D_Outside_names"] = Counter(f"{x['category']}: {shown[(x['category'], tidy(x['text']))]}" for x in rows if x["offered"] == "OTHER").most_common(60)
    res["D_Outside_names_merged"] = merged
    d = max(1, draws // 5)

    def sub(rr, pp=pred):
        q = intervals(units(pp, shares(rr)), draws=d)
        return {"H_Rival": label_rival(q), "H_Rival_Beats_Biggest": label_versus(q["rival_minus_biggest"]), "brands": q["brands"], "share_rival": q["share_rival"],
                "share_rival_elsewhere": q["share_rival_elsewhere"], "share_biggest": q["share_biggest"], "lift": q["lift"], "rival_minus_biggest": q["rival_minus_biggest"]}
    res["S_By_model"] = {m: sub([x for x in rows if x["model"] == m]) for m in K.MODELS}
    res["S_By_wording"] = {w: sub([x for x in rows if x["wording"] == w]) for w in ("w1", "w2")}
    res["S_By_category"] = {K.CATEGORIES[c][0]: sub(rows, [p for p in pred if p["category"] == c]) for c in K.CATEGORIES}
    res["S_Without_category"] = {K.CATEGORIES[c][0]: sub(rows, [p for p in pred if p["category"] != c]) for c in K.CATEGORIES}
    free = [p for p in pred if p["tied"] != "1"]                    # tied brands leave as missing brands, as rivals and as the most-named brand
    ok = {(p["category"], p["unit"]) for p in free}
    res["S_Without_tied_brands"] = sub(rows, [{**p, "rival": p["rival"] if (p["category"], p["rival"]) in ok else "", "biggest": min((q for q in free if q["category"] == p["category"] and q["unit"] != p["unit"]),
                                                                                                                        key=lambda q: (-float(q["naming_rate"]), q["unit"]))["unit"]} for p in free])
    q = intervals(us, draws=d, clusters=True)
    res["S_Categories_resampled"] = {"lift": q["lift"], "rival_minus_biggest": q["rival_minus_biggest"]}
    return res, us


def main():
    a = sys.argv[1:]
    if a == ["--served"]:
        n = Counter((r["model_requested"], r.get("served_model"), r.get("status")) for r in map(json.loads, open(K.DATA / "v69_raw.jsonl", encoding="utf-8")))
        for k, v in sorted(n.items(), key=str):
            print(*k, v)
        return
    if a not in (["--code"], ["--run"]):
        sys.exit(__doc__)
    lock_commit()
    coded, out = K.DATA / "v69_coded.csv", K.DATA / "v69_verdicts.json"
    target = coded if a == ["--code"] else out
    if target.exists():
        sys.exit(f"REFUSED: {target} exists")

    def write(path, rows):
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    if a == ["--code"]:
        L = lambda p: [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]      # noqa: E731
        rows, wrong = code(L(K.DATA / "v69_raw.jsonl"), L(K.PREREG / "probes_v0_69.jsonl"))
        write(coded, rows)
        print(len(rows), "answers coded;", len(wrong), "left out because another model answered")
        return
    res, us = score(read(coded), read(K.PREREG / "predictions_v0_69.csv"))
    if us:
        write(K.DATA / "v69_brands.csv", us)
    names = {(r["category"], r["unit"]): r["brand"] for r in read(K.PREREG / "names_v0_69.csv")}
    table = who_gets(read(coded), read(K.PREREG / "predictions_v0_69.csv"), names)
    write(K.DATA / "who_gets_the_buyer_v0_69.csv", table)
    (K.DATA / "who_gets_the_buyer_v0_69.md").write_text(markdown(table), encoding="utf-8")
    out.write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")      # last, so that a failed table can be run again
    for h in ("H_Rival", "H_Rival_Beats_Biggest"):
        r = res[h]
        print(h, r["verdict"], "" if "share_rival" not in r else f"| the predicted rival gets {r['share_rival']:.0%} of answers; {r['answers_outside_the_lists']:.0%} name a brand outside the lists")
    print("clear heir:", sum(bool(r["clear_heir"]) for r in table), "of", len(table), "brands")


if __name__ == "__main__":
    main()
