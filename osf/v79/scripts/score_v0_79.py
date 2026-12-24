#!/usr/bin/env python3
"""score_v0_79.py -- known by people, named by AI: codes the answers and applies the registered rules. No label uses a random number.

  --served   which model answered, before anything is coded
  --code     data/v79_coded.csv from the raw file
  --run      data/v79_verdicts.json, the table for readers and the registered text of the outcome (once)
"""
import csv
import json
import re
import sys
from collections import Counter

import numpy as np
from scipy.stats import rankdata, t as tdist

import config_v0_79 as K
import reader_v0_79 as RD

NUM = ["known", "liked", "since", "since_other", "price_step", "familiarity", "views_2024", "language_editions"]


def brands():
    r = list(csv.DictReader((K.PREREG / "brands_v0_79.csv").read_text(encoding="utf-8").splitlines()))
    B = {c: np.array([x[c] for x in r]) for c in ("category", "brand", "mark", "asked_before", "price_confirmed")}
    for c in NUM:
        B[c] = np.array([float(x[c]) if x[c] != "" else np.nan for x in r])
    return B


# ------------------------------------------------------------------------------------------------ statistics
def group_ranks(v, g):
    """Average ranks within a question, centered, over the number of brands in it."""
    o = np.zeros(len(v))
    for k in dict.fromkeys(g):
        m = g == k
        r = rankdata(v[m])
        o[m] = (r - r.mean()) / m.sum()
    return o


def stats(y, held, g, x=None):
    """x None: rank correlation of y with `held`. Otherwise the partial rank correlation of y with x given `held`, once for each reliability of `held`.
    The 95% interval leaves out one brand at a time (jackknife on Fisher's z, ranks kept). -> [(value, low, high)]"""
    a, b, n = group_ranks(y, g), group_ranks(held, g), len(y)
    c = None if x is None else group_ranks(x, g)
    size = Counter(g)
    q = tdist.ppf(.975, n - len(size) - (1 if x is None else 2))
    f = np.array([size[u] / (size[u] - 1) for u in g])      # without one brand, its question's mean moves

    def one(R, out=False):
        S = (lambda p, r: p @ r - f * p * r) if out else (lambda p, r: p @ r)
        if c is None:
            return S(a, b) / np.sqrt(S(a, a) * S(b, b))
        bb, ab, bc, ac = S(b, b) * R, S(a, b), S(b, c), S(a, c)
        return (ac - ab * bc / bb) / np.sqrt(np.maximum(S(a, a) - ab ** 2 / bb, 1e-9) * np.maximum(S(c, c) - bc ** 2 / bb, 1e-9))
    res = []
    for R in (K.RELS if c is not None else (1.0,)):
        r = float(np.clip(one(R), -.999, .999))
        j = np.arctanh(np.clip(one(R, True), -.999, .999))
        se, z = np.sqrt((n - 1) / n * ((j - j.mean()) ** 2).sum()), np.arctanh(r)
        res.append((r, float(np.tanh(z - q * se)), float(np.tanh(z + q * se))))
    return res


def closer(y, known, searched, g):
    """How much closer naming goes with known than with searched: r(naming, known) / sqrt(0.92) minus r(naming, searched) / sqrt(R), for each R.
    The same leave-one-brand-out interval, on the difference. -> [(value, low, high)]"""
    a, b, c, n = group_ranks(y, g), group_ranks(known, g), group_ranks(searched, g), len(y)
    size = Counter(g)
    f, q = np.array([size[u] / (size[u] - 1) for u in g]), tdist.ppf(.975, n - len(size) - 1)

    def one(R, out=False):
        S = (lambda p, r: p @ r - f * p * r) if out else (lambda p, r: p @ r)
        return S(a, b) / np.sqrt(S(a, a) * S(b, b) * K.RELIABILITY_KNOWN) - S(a, c) / np.sqrt(S(a, a) * S(c, c) * R)
    res = []
    for R in K.RELS:
        r, j = float(one(R)), one(R, True)
        se = np.sqrt((n - 1) / n * ((j - j.mean()) ** 2).sum())
        res.append((r, float(r - q * se), float(r + q * se)))
    return res


def label(I, bar, top, plain_only=False):
    """The whole interval, in every version: above the bar CONFIRMED, below the top FALSIFIED. CONFIRMED is read first.
    plain_only: FALSIFIED reads the first version alone. For H_Adds that is the careful one: noise in searches only pushes the figure up."""
    return "CONFIRMED" if all(lo > bar for _, lo, _ in I) else "FALSIFIED" if all(hi < top for _, _, hi in (I[:1] if plain_only else I)) else "UNDETERMINED"


def closer_label(I):
    return "KNOWN" if all(lo > 0 for _, lo, _ in I) else "SEARCHES" if all(hi < 0 for _, _, hi in I) else "UNDETERMINED"


SPEC = {"H_Adds": ("searched", "known"), "H_Closer": ("searched", "known"), "H_Cheap": ("known", "price_step"), "H_Liked": ("known", "liked"), "H_Old": ("known", "age"), "H_Searched": ("known", "searched"), "H_Known": ("known", None)}


def usable(y, B, t, keep):
    held, x = SPEC[t]
    m = keep & np.isfinite(y) & np.isfinite(B[held]) & (np.isfinite(B[x]) if x else True)
    few = [c for c, n in Counter(B["category"][m]).items() if n < K.MIN_IN_CATEGORY]
    return m & ~np.isin(B["category"], few)


def one_test(y, B, t, keep):
    held, x = SPEC[t]
    m = usable(y, B, t, keep)
    g = B["category"][m]
    if len(set(g)) < 2 or m.sum() < 20 or np.ptp(y[m]) == 0:
        return {"label": "UNDETERMINED", "brands": int(m.sum()), "questions": len(set(g)), "intervals": None, "note": "too few brands"}
    pack = lambda lab, I, note: {"label": lab, "brands": int(m.sum()), "questions": len(set(g)), "intervals": [[round(v, 4) for v in i] for i in I], "note": note}      # noqa: E731
    if t == "H_Closer":
        I = closer(y[m], B["known"][m], B["searched"][m], g)
        return pack(closer_label(I), I, "")
    f = lambda k: stats(y[k], B[held][k], B["category"][k], B[x][k] if x else None)      # noqa: E731
    I = f(m)
    top = K.KNOWN_BAR if t == "H_Known" else K.FLOOR[t]
    lab, note = label(I, K.KNOWN_BAR if t == "H_Known" else 0.0, top, t == "H_Adds"), ""
    if t == "H_Cheap" and lab == "CONFIRMED":
        bad = [c for c in dict.fromkeys(g) if label(f(m & (B["category"] != c)), 0.0, top) != "CONFIRMED"]
        if bad:
            lab, note = "UNDETERMINED", "it rests on one question: " + ", ".join(bad)
    if max(hi for _, _, hi in I) < 0:
        note = (note + "; " if note else "") + "the link runs the other way"
    return pack(lab, I, note)


def two_held(y, B, x, helds, keep):
    """A side figure: naming with x, two things held equal and taken as perfect. The interval leaves out one brand at a time, with ranks kept."""
    m = keep & np.all([np.isfinite(v) for v in (y, B[x], *(B[h] for h in helds))], 0)
    g = B["category"][m]
    V = np.array([group_ranks(v[m], g) for v in (y, B[x], *(B[h] for h in helds))])
    n, G = len(g), [g == c for c in dict.fromkeys(g)]

    def one(k):
        W = np.concatenate([V[:, k & c] - V[:, k & c].mean(1, keepdims=True) for c in G], 1)
        P = np.linalg.inv(W @ W.T)
        return -P[0, 1] / np.sqrt(P[0, 0] * P[1, 1])
    r, j = one(np.ones(n, bool)), np.arctanh([one(np.arange(n) != i) for i in range(n)])
    w = tdist.ppf(.975, n - len(G) - 1 - len(helds)) * np.sqrt((n - 1) / n * ((j - j.mean()) ** 2).sum())
    return {"brands": n, "questions": len(G), "intervals": [[round(float(v), 4) for v in (r, np.tanh(np.arctanh(r) - w), np.tanh(np.arctanh(r) + w))]]}


# ------------------------------------------------------------------------------------------------ answers
def rates(rows, B, questions=K.MAIN_QUESTIONS, **only):
    """Share of a question's answers that name each brand. NaN where a question has no answer."""
    tot, y = Counter(), Counter()
    for r in rows:
        if r["question"] in questions and all(r[k] == v for k, v in only.items()):
            tot[r["category"]] += 1
            for c in set(r["codes"].split("|")):
                y[r["category"], c] += 1
    return np.array([y[c, b] / tot[c] if tot[c] else np.nan for c, b in zip(B["category"], B["brand"])]), tot


def complete(rows):
    n = Counter(r["model"] for r in rows)
    return {m: n[m] / (K.N_CALLS / len(K.MODELS)) for m in K.MODELS}


def thin(rows):
    """Questions in which some model gives under 80% of its answers to the three wordings. They leave the tests: a missing answer isn't an absent brand."""
    n = Counter((r["category"], r["model"]) for r in rows if r["question"] in K.MAIN_QUESTIONS)
    return [c for c in K.CATEGORIES if any(n[c, m] < K.MIN_IN_CELL * len(K.MAIN_QUESTIONS) * K.RUNS for m in K.MODELS)]


def analyse(rows, B, full=True):
    """B holds `searched` (nan where a brand has no term)."""
    B = {**B, "age": -B["since"]}
    share, gone = complete(rows), thin(rows)
    y, _ = rates(rows, B)
    keep = ~np.isin(B["category"], gone)
    good = all(v >= K.MIN_ANSWERED for v in share.values())
    out = {"answered": share, "questions_left_out": gone, "tests": {t: one_test(y, B, t, keep) for t in SPEC}}
    out["verdicts"] = {t: v["label"] if good else "UNDETERMINED" for t, v in out["tests"].items()}
    if not full:
        return out
    short = lambda r: {k: r[k] for k in ("brands", "questions", "intervals")}      # no label: these runs decide nothing      # noqa: E731
    d = {}
    for t in SPEC:
        for m in K.MODELS:
            d[f"{t}, {m} alone"] = short(one_test(rates(rows, B, model=m)[0], B, t, keep))
        for q in K.MAIN_QUESTIONS:
            d[f"{t}, wording {q} alone"] = short(one_test(rates(rows, B, [q])[0], B, t, keep))
        for c in K.CATEGORIES:
            d[f"{t}, without {c}"] = short(one_test(y, B, t, keep & (B["category"] != c)))
        d[f"{t}, the kinds not asked about before"] = short(one_test(y, B, t, keep & ~np.isin(B["category"], list(K.ASKED_KINDS))))
        d[f"{t}, without the marked brands"] = short(one_test(y, B, t, keep & (B["mark"] == "")))
        d[f"{t}, without the brands asked about before"] = short(one_test(y, B, t, keep & (B["asked_before"] == "")))
        d[f"{t}, with the 2024 name rating alone"] = short(one_test(y, {**B, "known": B["familiarity"]}, t, keep))
    d["H_Cheap, price steps that a page confirms"] = short(one_test(y, B, "H_Cheap", keep & (B["price_confirmed"] == "yes")))
    d["H_Cheap, with searches held equal too"] = two_held(y, B, "price_step", ["known", "searched"], keep)
    d["H_Cheap, without fast food and dollar stores"] = short(one_test(y, B, "H_Cheap", keep & ~(np.isin(B["category"], ["restaurants", "stores"]) & (B["price_step"] == 1))))
    d["H_Old, with the other founding years"] = short(one_test(y, {**B, "age": -B["since_other"]}, "H_Old", keep))
    v = rates(rows, B, ["value"])[0]
    d["H_Cheap, the wording on value for the money"] = short(one_test(v, B, "H_Cheap", keep))
    p = keep & np.isfinite(B["price_step"])
    low = p & (B["price_step"] == 1)
    d["cheapest step, share of answers"] = {"three wordings": round(float(np.nanmean(y[low])), 4), "value for the money": round(float(np.nanmean(v[low])), 4), "brands": int(low.sum())}
    for m in K.MODELS:
        c = Counter(x for r in rows if r["model"] == m for x in r["codes"].split("|"))
        d["names given, " + m] = {"outside_the_list": round(c["OTHER"] / max(sum(c.values()), 1), 4), "answers_with_no_name": c["NONE"], "answers_cut_off": sum(int(r["cut_off"]) for r in rows if r["model"] == m)}
    out["beside"] = d
    return out


def table(rows, B):
    """Every brand's place in known and in naming within its question. No brand gets a label."""
    y, tot = rates(rows, B)
    v, tv = rates(rows, B, ["value"])
    out = []
    for c in K.CATEGORIES:
        i = np.where(B["category"] == c)[0]
        a, b = (len(i) + 1 - rankdata(B["known"][i]), len(i) + 1 - rankdata(np.nan_to_num(y[i])))
        for k in np.argsort(b, kind="stable"):
            j = i[k]
            out.append({"category": c, "brand": B["brand"][j], "mark": B["mark"][j], "answers": tot[c], "answers_naming": int(round(np.nan_to_num(y[j]) * tot[c])), "place_named": f"{b[k]:g}", "place_known": f"{a[k]:g}", "of": len(i),
                        "value_answers": tv[c], "value_naming": int(round(np.nan_to_num(v[j]) * tv[c]))})
    return out


def markdown(rows, B):
    T = table(rows, B)
    out = ["# Known by people, named by AI", "", "Twenty-seven answers a question, from three models, with web search off. Known is a survey of US members of an online panel, 2020 and 2024. A repeat could change many rows. "
           "A mark is a tie with the author's employer's group (\u2020 agency work, \u2021 supply or sale) or with a past employer of his (\u00a7).", ""]
    for c in K.CATEGORIES:
        v = [r for r in T if r["category"] == c]
        out += [f"## {K.WORD[c][0].upper() + K.WORD[c][1:]}", "", "| Brand | Answers that name it | Place named | Place known |", "|---|---|---|---|"]
        out += [f"| {r['brand']}{r['mark']} | {r['answers_naming']} of {r['answers']} | {r['place_named']} | {r['place_known']} |" for r in v] + [""]
    return "\n".join(out)


def write_csv(p, rows):
    with open(p, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def raw_rows():
    return [json.loads(x) for x in (K.DATA / "v79_raw.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]


def coded():
    return list(csv.DictReader((K.DATA / "v79_coded.csv").read_text(encoding="utf-8").splitlines()))


def with_searches(B):
    """The gate's file must be there and must say GO."""
    g = json.loads((K.DATA / "v79_gate.json").read_text(encoding="utf-8"))
    if g["result"] != "GO":
        sys.exit("REFUSED: the gate said " + g["result"])
    s = {(r["category"], r["brand"]): r["searched"] for r in csv.DictReader((K.DATA / "v79_searched.csv").read_text(encoding="utf-8").splitlines())}
    return {**B, "searched": np.array([float(s[c, b]) if s[c, b] != "" else np.nan for c, b in zip(B["category"], B["brand"])])}


def main(a):
    if a == ["--served"]:
        for (m, s, st), n in sorted(Counter((r["model_requested"], str(r.get("served_model")), r.get("status")) for r in raw_rows()).items()):
            print(m, s, st, "no answer" if st != "ok" else "as asked" if RD.served_ok({"served_model": s, "model_requested": m}) else "ANOTHER MODEL", n)
        return
    if a not in (["--code"], ["--run"]):
        sys.exit(__doc__)
    import lock_v0_79 as LK
    LK.lock_commit()
    if a == ["--code"]:
        probes = [json.loads(x) for x in (K.PREREG / "probes_v0_79.jsonl").read_text(encoding="utf-8").splitlines()]
        rows, wrong = RD.code_rows(raw_rows(), probes)
        write_csv(K.DATA / "v79_coded.csv", rows)
        zero = [r for r in rows if set(r["codes"].split("|")) <= {"OTHER", "NONE"}]
        print(f"{len(rows)} of {K.N_CALLS} answers coded; {len(wrong)} left out (another model answered); {sum(r['codes'] == 'NONE' for r in rows)} give no name; {len(zero)} hold no brand of the list; {sum(int(r['cut_off']) for r in rows)} cut off at the length limit")
        return
    p = K.DATA / "v79_verdicts.json"
    if p.exists():
        sys.exit(f"REFUSED: {p.name} exists; the study is scored once")
    import texts_v0_79 as TX
    B, rows = with_searches(brands()), coded()
    r = analyse(rows, B)
    p.write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8")
    write_csv(K.DATA / "table_v0_79.csv", table(rows, B))
    (K.DATA / "table_v0_79.md").write_text(markdown(rows, B) + "\n", encoding="utf-8")
    (K.DATA / "outcome_v0_79.md").write_text(TX.outcome(r) + "\n", encoding="utf-8")
    for t, v in r["verdicts"].items():
        print(t, v, r["tests"][t]["intervals"], r["tests"][t]["brands"], "brands", r["tests"][t]["note"])


if __name__ == "__main__":
    main(sys.argv[1:])
