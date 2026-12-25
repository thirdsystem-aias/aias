#!/usr/bin/env python3
"""second_scorer_v0_99.py -- the labels and main figures once more, from sections 3 and 4 of the registration, with none of the study's scripts and no
outside library. It was written by the session that wrote the first scorer, so it checks slips and not the reading of the text. A blind one,
blind_scorer_v0_99.py, comes from the separate review. Usage: second_scorer_v0_99.py STUDY_FOLDER [--raw FILE] [--compare]"""
import csv
import json
import math
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

MODELS = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon")
T = {5: 2.776445, 6: 2.570582, 7: 2.446912, 8: 2.364624}      # Student, 97.5%, by the number of categories


def table(p):
    return list(csv.DictReader(open(p, encoding="utf-8")))


def mean(v):
    v = list(v)
    return math.fsum(v) / len(v)


def tidy(s):
    s = s.replace("&amp;", "&")
    out = []
    for ch in unicodedata.normalize("NFKD", "".join({"\u00f8": "o", "\u00d8": "O", "\u00e6": "ae"}.get(c, "" if c in "\u2122\u00ae\u00a9\u2120\u00b9\u00b2\u00b3*_~\u00ad\u200b\u200c\u200d\u2060\ufeff" else c) for c in s)):
        if unicodedata.combining(ch):
            continue
        out.append("'" if ch in "\u2018\u2019\u201b\u02bb\u02bc\u02bd\u2032`\u00b4" else "-" if ch in "\u2010\u2011\u2012\u2013\u2014\u2015\u2212" else " " if ch in "\u00a0\u2007\u2009\u200a\u202f\t" else ch)
    return "".join(out)


def toks(s):
    w, cur = [], ""
    for ch in tidy(s).lower().replace("'", "").replace("&", " and ") + " ":
        if ch.isascii() and ch.isalnum():
            cur += ch
        elif cur:
            w.append(cur)
            cur = ""
    return w[1:] if len(w) > 1 and w[0] == "the" else w


STOP = set("is are was were has have they there here if you will would should because which depends sorry".split())


def cut_lines(text):
    text = tidy(re.sub(r"https?://\S+", " ", re.sub(r"\[([^\]\n]*)\]\([^)\n]*\)", r"\1", text)))
    ls = [x.strip() for x in text.splitlines() if any(c.isascii() and c.isalnum() for c in x)]
    if 0 < len(ls) <= 2:
        a = ls[0] if len(ls) == 1 or len(ls[0]) >= len(ls[1]) else ls[1]
        parts = re.split(r"(?:^|(?<=[\s,;]))\d{1,2}[.)]\s+", a)
        if len(parts) > 2:
            return [p for p in parts if p.strip(" ,;")]
        a = re.sub(r",(?=\d{3})", "", a)
        if a.count(",") >= 2:
            p = a[a.rfind(":") + 1:].split(",")
            z = p[-1].strip()
            return p[:-1] + ([z[4:]] if z.startswith("and ") else z.split(" and ", 1))
    return ls


def name(line, t):
    x = re.sub(r"^[\s>|#\u2022\u25cf\u00b7+\u2705-]*(\(?\d{1,2}\s?[.):|]\s*)?[\s\u2022\u00b7+-]*", "", line).strip()
    if x.endswith(":"):
        return None
    x = re.split(r"\s-+\s|\s-+$|[:(\[|]|\s=>|\s->|\s\u2192", x)[0].strip(" .,;\"\u201c\u201d'")
    tail, best = list(re.finditer(r"'[sS]\b", x)), (0, None)
    for y in [x] + ([x[:tail[-1].start()] + x[tail[-1].end():]] if tail else []):
        w = toks(y)
        for n in range(1, len(w) + 1 if len(w) <= 8 else 0):
            if "".join(w[:n]) == "it" and re.sub("^[Tt]he ", "", x)[:2] != "IT":      # "It needs a primer"
                continue
            if "".join(w[:n]) in t and not STOP.intersection(w[n:]) and n > best[0]:
                best = n, t["".join(w[:n])]
    if best[0]:
        return None if best[1] == "-" else best[1]
    w = toks(x)
    return "~" + "".join(w) if 0 < len(w) <= 8 and not STOP.intersection(w) else None


def named(text, t):
    return {b for b in (name(x, t) for x in cut_lines(text)) if b}


def served(r):
    s, m = (r.get("served_model") or "").removeprefix("models/"), r["model_requested"]
    return s == m or re.fullmatch(re.escape(m) + r"(-\d{8}|-\d{4}-\d\d-\d\d)", s) is not None


def var(v):
    m = mean(v)
    return math.fsum((x - m) ** 2 for x in v) / (len(v) - 1)


def places(v):
    v = [round(x, 9) for x in v]
    return [sum(y < x for y in v) + (sum(y == x for y in v) + 1) / 2 for x in v]


def order(x, y):
    a, b = places(x), places(y)
    ma, mb = mean(a), mean(b)
    p, q, r = (math.fsum((i - m) * (j - n) for i, j in zip(u, v)) for u, v, m, n in ((a, b, ma, mb), (a, a, ma, ma), (b, b, mb, mb)))
    return p / math.sqrt(q * r) if q * r > 0 else 0.0


def move(x, y):
    d = sorted(abs(a - b) for a, b in zip(x, y) if (a + b) / 2 >= 0.1 - 1e-9)
    n = len(d)
    return 0.0 if not n else d[n // 2] if n % 2 else (d[n // 2 - 1] + d[n // 2]) / 2


def gap(X, Y, pairs=False):
    top = low = 0.0
    for x, y in zip(X, Y):
        p, q = mean(x), mean(y)
        noise = var([a - b for a, b in zip(x, y)]) / len(x) if pairs else var(x) / len(x) + var(y) / len(y)
        top += (p - q) ** 2 - noise
        low += (p + q) * (1 - (p + q) / 2)
    return top / low if low else 0.0


def interval(v):
    h = T[len(v)] * math.sqrt(var(v) / len(v))
    return [mean(v), mean(v) - h, mean(v) + h]


def score(study, raw):
    P = [json.loads(x) for x in (study / "prereg/probes_v0_99.jsonl").read_text(encoding="utf-8").splitlines()]
    sp = defaultdict(dict)
    j = study / "data/joins_v0_99.csv"
    for r in table(study / "prereg/spellings_v0_99.csv"):
        sp[r["category"]]["".join(toks(r["spelling"]))] = r["brand"]
    for r in table(j) if j.exists() else []:
        t, b = sp[r["category"]], "".join(toks(r["brand"]))
        t["".join(toks(r["spelling"]))] = t.get(b, "~" + b) if b else "-"
    B = defaultdict(list)
    for r in table(study / "prereg/brands_v0_99.csv"):
        B[r["category"]].append(r["brand"])
    good = {}
    for r in raw:
        if r["status"] == "ok" and r["text"].strip() and served(r):
            good.setdefault((r["probe_id"], r["model_requested"]), r["text"])
    cats = []
    for c in B:
        q = [p["probe_id"] for p in P if p["substrate"] == c and p["frame_id"] in ("people", "twins", "ours")]
        if all(sum((i, m) in good for i in q) >= 0.9 * len(q) for m in MODELS):
            cats.append(c)
    if len(cats) < len(B) - {8: 2, 6: 1}[len(B)]:
        return {"label": "CAN'T TELL", "fault": True}
    A = defaultdict(dict)      # category, set -> number -> three sets of names
    for p in P:
        if all((p["probe_id"], m) in good for m in MODELS):
            A[p["substrate"], p["frame_id"]][int(p["probe_id"][-3:])] = [named(good[p["probe_id"], m], sp[p["substrate"]]) for m in MODELS]
    old = defaultdict(lambda: defaultdict(dict))
    for r in table(study / "prereg/inputs/v80_coded.csv"):
        old[r["category"], r["set"]][r["question"]][r["model"]] = named(r["lines"].replace("|", "\n"), sp[r["category"]])
    for c in cats:      # the 24 most named for the shoppers' words join v0.80's 24
        n = Counter(b for q in A[c, "people"].values() for s in q for b in s)
        B[c] = list(dict.fromkeys(B[c] + sorted(n, key=lambda b: (-n[b], "".join(toks(b)), b))[:24]))
    grid = lambda c, q: [[mean(b in s for s in q[n]) for n in sorted(q)] for b in B[c]]      # noqa: E731
    o, t, k, near, day = [], [], [], defaultdict(list), []
    for c in cats:
        X, Tw, O = (A[c, s] for s in ("people", "twins", "ours"))
        both = [n for n in Tw if n in X]
        px, po = [mean(v) for v in grid(c, X)], [mean(v) for v in grid(c, O)]
        o.append(order(px, po))
        t.append(move(px, po))
        k.append(gap(grid(c, {n: Tw[n] for n in both}), grid(c, O)) - gap(grid(c, {n: X[n] for n in both}), grid(c, {n: Tw[n] for n in both}), True))
        full = {s: {q: [a[m] for m in MODELS] for q, a in old[c, s].items() if len(a) == 3} for s in ("grid", "claude", "openai", "google")}
        for s, q in full.items():
            near[s].append(gap(grid(c, X), grid(c, q)))
        ref = {int(p["probe_id"][-3:]): p["ref"] for p in P if p["substrate"] == c and p["frame_id"] == "ours"}
        every = {q: a for s in full.values() for q, a in s.items()}
        same = [n for n in sorted(O) if ref[n] in every]
        day.append(move([mean(v) for v in grid(c, {n: O[n] for n in same})], [mean(v) for v in grid(c, {n: every[ref[n]] for n in same})]))
    o, t, k = interval(o), interval(t), interval(k)
    z = sorted(near, key=lambda s: (round(mean(near[s]), 9), s))
    lead = interval([b - a for a, b in zip(near[z[0]], near[z[1]])])
    return {"label": "YES" if round(o[0], 9) >= 0.7 and o[1] > 0.5 and round(t[0], 9) <= 0.15 else "NO" if o[2] < 0.7 or t[1] > 0.15 else "CAN'T TELL", "fault": False, "order": o, "move": t, "kind_less_writer": k,
            "kind_or_writer": "KIND" if k[1] > 0 else "WRITER" if k[2] < 0 else "CAN'T TELL", "closest": z[0] if lead[1] > 0 else "CAN'T TELL", "compared": mean(day) <= 0.05 + 1e-9, "lead": lead}


def differences(o, v):
    bad = [k for k in ("label", "fault") if o[k] != v[k]]
    if not bad and not o["fault"]:
        bad += [k for k in ("kind_or_writer",) if o[k] != v[k]] + ([] if (o["closest"], o["compared"]) == (v["closest"]["label"], v["closest"]["compared"]) else ["closest"])
        bad += [k for k in ("order", "move", "kind_less_writer") if max(abs(a - b) for a, b in zip(o[k], v[k])) > 1e-5]
        bad += ["lead"] if max(abs(a - b) for a, b in zip(o["lead"], v["closest"]["lead"])) > 1e-5 else []
    return bad


if __name__ == "__main__":
    st = Path(sys.argv[1])
    f = Path(sys.argv[sys.argv.index("--raw") + 1]) if "--raw" in sys.argv else st / "data/v99_raw.jsonl"
    o = score(st, [json.loads(x) for x in f.read_text(encoding="utf-8").splitlines()])
    print(o)
    if "--compare" in sys.argv:
        bad = differences(o, json.loads((st / "data/v99_verdicts.json").read_text(encoding="utf-8")))
        print("LABELS AND FIGURES: " + ("THE SAME" if not bad else f"DIFFERENT: {bad}"))
        sys.exit(1 if bad else 0)
