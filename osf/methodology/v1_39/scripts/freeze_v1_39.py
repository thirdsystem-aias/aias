#!/usr/bin/env python3
"""freeze_v1_39.py -- writes the inputs that exist before v0.68's first answer. No answer of v0.68 is read, no model is called.

--freeze   prereg/brands_v1_39.csv   112 brands: how many archived answers named each, by date and model; in the test or not; tie
           prereg/models_v1_39.csv   for each model and date: the name asked for, the names that answered, and the answers
           prereg/names_v1_39.csv    every spelling that v0.68's coder accepts for each brand
           prereg/lines_v1_39.csv    one answer line for each brand, date and generation that was counted for it
           prereg/archive_v1_39.json what the two archived bridges say about each other
--check    exit 1 if a file differs from what the archive gives now

All four archived rounds are coded by v0.68's locked coder. For the newest models it must give v1.36's corrected rates, and for
the older models of December the codes that v0.68 froze.
"""
import csv
import hashlib
import io
import json
import re
import sys
from collections import Counter, defaultdict

import numpy as np

import config_v1_39 as K
import stats_v1_39 as T

sys.path.insert(0, str(K.ROOT / "osf/v68/scripts"))
import code_v0_68 as C68   # noqa: E402
from lock_v0_68 import git_bytes   # noqa: E402

FILES = {n: K.PREREG / f"{n}_v1_39.{e}" for n, e in (("brands", "csv"), ("models", "csv"), ("names", "csv"), ("lines", "csv"), ("archive", "json"))}
OLDER = K.OLD + [K.STAND_IN]


def table(ref, path):
    csv.field_size_limit(10 ** 8)
    return list(csv.DictReader(io.StringIO(git_bytes(ref, path).decode("utf-8"))))


def older(ref, folder):
    """Records of one round of the older models, read by v0.68's own reader of such files."""
    keep, C68.K.L5 = C68.K.L5, (ref, folder)
    try:
        return [r for r in C68.december() if r["model_requested"] in OLDER]
    finally:
        C68.K.L5 = keep


def newest(ref, path, sha):
    b = git_bytes(ref, path)
    if hashlib.sha256(b).hexdigest() != sha:
        sys.exit(f"{path} differs from its pin")
    return [r for r in (json.loads(x) for x in b.decode("utf-8").splitlines() if x.strip()) if r.get("condition") == "S0" and r["phase"] == "B" and C68.C.is_answered(r)]


def counts(rows):
    k, n = Counter(), defaultdict(set)
    for r in rows:
        n[(r["substrate"], r["model"])].add(r["call_id"])
        k[(r["substrate"], r["brand"], r["model"])] += int(r["mentioned"])
    return k, {q: len(v) for q, v in n.items()}


def rates(table_, date, models):
    n = K.QUESTIONS * (1 if models[0] in OLDER else 3)
    return np.array([[int(b[f"{date}|{m}"]) / n for m in models] for b in table_])


def archive(table_, openai_old=None):
    """-> older and newest archived rates (mean of both dates), brands x seats"""
    old = [K.OLD[0], openai_old or K.OLD[1], K.OLD[2]]
    return [np.mean([rates(table_, d, m) for d in K.OLD_ROUNDS], 0) for m in (old, K.NEW_PAST)]


def describe(live):
    """The two bridges against each other: known before the lock, printed in section 2."""
    g = np.array([b["substrate"] for b in live])
    (o1, n1), (o2, n2) = ((rates(live, d, K.OLD), rates(live, d, K.NEW_PAST)) for d in K.OLD_ROUNDS)
    t = T.test(o1, n1, o2, n2, g, draws=2000)
    a, b, x, y = T.jumps(o1, n1, o2, n2)
    miss = defaultdict(list)
    for c in np.unique(g):
        i = g == c
        for lab, (p, q) in {"line_from_november": (x, x + a), "line_from_december_itself": (y, y + b)}.items():
            s, u = np.polyfit(p[i], q[i], 1)
            miss[lab] += list(np.abs(y[i] + b[i] - u - s * y[i]))
    base = t["H_Own_Jump_Helps"]["miss_with_the_category_mean"]
    k, n = counts(C68.code(newest(*K.CARBON)))                          # what Google's new model already said, in four categories
    i = g != "v19"
    c46 = np.array([k[(z["substrate"], z["key"], "gemini-4-carbon")] / n[(z["substrate"], "gemini-4-carbon")] for z, w in zip(live, i) if w])
    ahead = T.test(o1[i], n1[i], o2[i], np.c_[n2[i][:, :2], c46], g[i], draws=2000)
    return {"look_ahead_with_gemini_4_carbon": {"brands": int(i.sum()), "r": round(ahead["H_Jump_Travels"]["r"], 4), "checks": {k_: round(v, 4) for k_, v in ahead["H_Jump_Travels"]["checks"].items()},
                                                "gain": round(ahead["H_Own_Jump_Helps"]["gain"], 4), "verdicts_by_the_rules": [ahead[h]["verdict"] for h in ahead]},
            "miss_with_the_newest_rate_of_november_as_it_is": round(float(np.abs(n2.mean(1) - n1.mean(1)).mean()), 4), "miss_with_the_brands_own_jump": round(t["H_Own_Jump_Helps"]["miss_with_the_brands_own_jump"], 4),
            "jump_november_with_jump_december": round(t["H_Jump_Travels"]["r"], 4), "checks": {k: round(v, 4) for k, v in t["H_Jump_Travels"]["checks"].items()},
            "gain_of_the_brands_own_jump": round(t["H_Own_Jump_Helps"]["gain"], 4), "miss_with_the_category_mean": round(base, 4),
            **{"gain_of_a_" + k: round(1 - float(np.mean(v)) / base, 4) for k, v in miss.items()},
            "mean_jump": {"november": round(float(a.mean()), 4), "december": round(float(b.mean()), 4)}}


def build():
    names = {(s, k): n for s, bl in C68.brands().items() for k, n in bl}
    got, recs, models = {}, {}, []
    for d in K.OLD_ROUNDS:
        for gen, r in (("older", older(*K.OLD_ROUNDS[d])), ("newest", newest(*K.NEW_ROUNDS[d]))):
            rows = C68.code(r)
            got[(d, gen)], recs[(d, gen)] = counts(rows), (rows, {x["call_id"]: x["text"] for x in r})
            if (d, gen) == ("december", "older"):
                frozen = {(x["call_id"], x["brand"]): x["mentioned"] for x in csv.DictReader(open(C68.K.PREREG / "december_older_v0_68.csv", encoding="utf-8"))}
                if frozen != {(x["call_id"], x["brand"]): str(x["mentioned"]) for x in rows}:
                    sys.exit("MISMATCH: the older models' December codes differ from the ones v0.68 froze")
            served = defaultdict(Counter)
            if gen == "older":
                v = K.OLD_ROUNDS[d][1].split("/")[1]
                for x in table(K.OLD_ROUNDS[d][0], f"osf/{v}/data/{v}_provenance.csv"):
                    if x["phase"] == "B":
                        served[x["alias"].replace("models/", "")][x["returned_model_id"]] += 1
            else:
                for x in r:
                    served[x["model_requested"]][str(x.get("served_model"))] += 1
            for m in (OLDER if gen == "older" else K.NEW_PAST):
                models.append({"date": d, "generation": gen, "asked_for": m, "answered_as": "; ".join(f"{a} ({c})" for a, c in sorted(served[m].items())), "answers_used": sum(c for (_, q), c in got[(d, gen)][1].items() if q == m)})
                if any(re.sub(r"^models/|-\d{8}$|-\d{4}-\d{2}-\d{2}$", "", a) != m for a in served[m]):
                    sys.exit(f"MISMATCH: {m} was answered by {dict(served[m])}")
    v136 = {(r["wave"], r["substrate"], r["brand"]): float(r["after"]) for r in table(*K.V136)}
    out, lines, spell = [], [], []
    forms = list(csv.DictReader(open(C68.K.PREREG / "forms_v1_36.csv", encoding="utf-8")))
    low, rx = (lambda y: C68.fold(y.translate(C68.MARKS))), C68.rules()
    for (s, k), n in names.items():
        row = {"substrate": s, "category": K.CATEGORY[s], "key": k, "brand": n, "tie": int(n in K.TIED[s])}
        for (d, gen), (c, a) in got.items():
            for m in (OLDER if gen == "older" else K.NEW_PAST):
                if a[(s, m)] != K.QUESTIONS * (1 if gen == "older" else 3):
                    sys.exit(f"MISMATCH: {m} has {a[(s, m)]} answers in {s}, {d}")
                row[f"{d}|{m}"] = c[(s, k, m)]
        for d, w in (("november", "t4"), ("december", "t5")):
            if abs(sum(row[f"{d}|{m}"] for m in K.NEW_PAST) / 54 - v136[(w, s, n)]) > 1e-9:
                sys.exit(f"MISMATCH: {n} {w} differs from v1.36")
        row["in_the_test"] = int(sum(row[f"{d}|{m}"] for d in K.OLD_ROUNDS for m in K.OLD + K.NEW_PAST) > 0 and (s, n) not in K.WRONG_HIT)
        out.append(row)
        spell.append({"substrate": s, "key": k, "brand": n, "accepted": " | ".join(dict.fromkeys([n] + [f["form"] for f in forms if (f["substrate"], f["brand"], f["class"]) == (s, n, "2")])),
                      "not_accepted_alone": " | ".join(f["form"] for f in forms if (f["substrate"], f["brand"], f["class"]) == (s, n, "3"))})
        for (d, gen), (rows, text) in recs.items():
            hit = sorted((r["call_id"] for r in rows if r["substrate"] == s and r["brand"] == k and int(r["mentioned"])), key=lambda c: hashlib.sha256(c.encode()).hexdigest())
            for c in hit[:1]:
                ln = next((y for y in C68.C.strip_urls(text[c]).splitlines() if any(z.search(low(y)) for z in rx[(s, k)])), "")
                ln = re.sub(r"\s+", " ", ln).strip()
                at = min((z.search(low(ln)).start() for z in rx[(s, k)] if z.search(low(ln))), default=0)
                lines.append({"substrate": s, "key": k, "brand": n, "date": d, "generation": gen, "answer": c, "line": ln[max(0, at - 30):at + 80]})
    live = [b for b in out if b["in_the_test"]]
    if len(out) != K.N_REGISTRY or len(live) != K.N_LIVE or sum(b["tie"] for b in out) != 25:
        sys.exit(f"MISMATCH: {len(out)} brands, {len(live)} in the test, {sum(b['tie'] for b in out)} with a tie")
    return {"brands": out, "models": models, "names": spell, "lines": lines, "archive": describe(live)}


def text_of(rows):
    if isinstance(rows, dict):
        return json.dumps(rows, indent=1) + "\n"
    f = io.StringIO()
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return f.getvalue()


if __name__ == "__main__":
    if sys.argv[1:] not in (["--freeze"], ["--check"]):
        sys.exit(__doc__)
    b = {n: text_of(r) for n, r in build().items()}
    if sys.argv[1:] == ["--freeze"]:
        for n, t in b.items():
            FILES[n].write_text(t, encoding="utf-8")
            print(FILES[n].name, t.count("\n"), "lines")
    else:
        bad = [n for n, t in b.items() if not FILES[n].exists() or FILES[n].read_text(encoding="utf-8") != t]
        print("inputs as frozen" if not bad else f"DIFFERS: {bad}")
        sys.exit(1 if bad else 0)
