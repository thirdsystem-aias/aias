#!/usr/bin/env python3
"""second_scorer_v0_85.py -- the figures and labels once more, from sections 3 and 4 of the registration, with none of the study's scripts and
another way of working: the answer is cut into words and every list name is looked up in it; t and z come from the standard library by numbers.
It was written by the session that wrote the first scorer, so it checks slips and not the reading of the text. A blind one is for the review.
Usage: second_scorer_v0_85.py STUDY_FOLDER [--raw FILE] [--compare]"""
import csv
import hashlib
import json
import math
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

MODELS = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon")
T7 = {2: 12.7062, 3: 4.3027, 4: 3.1824, 5: 2.7764, 6: 2.5706, 7: 2.4469, 8: 2.3646}      # Student's t, 97.5%, by the number of kinds


def rows_of(p):
    return list(csv.DictReader(open(p, encoding="utf-8")))


def tidy(s):
    s = re.sub("[\u00b9\u00b2\u00b3\u2070-\u209f\u00ae\u2122]", " ", s)
    s = unicodedata.normalize("NFKD", s)
    return "".join(c if c.isascii() and c.isalnum() else "" if unicodedata.combining(c) else " and " if c == "&" else " " for c in s).split()


def spell(study):
    """The list of accepted spellings is part of the registration: spellings_v0_85.csv, and joins_v0_85.csv if one was written."""
    t = defaultdict(dict)
    for r in rows_of(study / "prereg/spellings_v0_85.csv"):
        t[r["kind"]][r["spelling"]] = r["brand"]
    j = study / "data/joins_v0_85.csv"
    for r in rows_of(j) if j.exists() else []:
        t[r["kind"]][r["spelling"]] = r["brand"]
    return t


def read(text, t):
    text = re.sub(r"\[([^\]\n]*)\]\([^)\n]*\)", r"\1", re.sub(r"https?://[^\s\u2014\u2013,|)]*", " ", text))
    for a in ("abercrombie", "checkers", "in"):      # names with an "and" or a slash inside
        text = re.sub({"abercrombie": r"(?i)abercrombie\s*(?:&|and)\s*fitch", "checkers": r"(?i)checkers\s*(?:/|&|and)\s*rally['\u2019]?s", "in": r"(?i)in[- ]and[- ]out"}[a], {"abercrombie": "Abercrombie Fitch", "checkers": "Checkers", "in": "In-N-Out"}[a], text)
    text = re.sub(r"(?im)^\W*n/a\b", "none", text)
    prose = len(tidy(text)) > 12
    got = []
    for part in re.split(r"[\n,;|/]|\s+(?:and|or)\s+|\s&\s|(?<=[a-z]{3})\.\s+", text):
        w = tidy(part)
        hits = []
        for i in range(len(w)):
            for n in range(1, 7):
                s = " ".join(w[i:i + n]).lower()
                if i + n <= len(w) and s in t and (not prose or not w[i][0].islower()):
                    hits.append((i, -n, t[s]))
        if hits:
            b = min(hits)[2]
        else:
            s = " ".join(w).lower()
            fill = "the a an brand brands company chain is it s its answer my pick recommendation recommend i d would choose suggest suggestion go with for and or name best choice maybe possibly perhaps also from by of group motors motor inc co corp corporation".split()
            nobody = r"(none|no (brand|company|chain|one|name|store|airline|specific|particular|single)|nothing|nobody|n a|not sure|unknown|unsure|i (do not|don t|dont|can t|cannot|m not)|there (is|isn t))\b"
            left = "".join(x for x in s.split() if x not in fill)
            if prose or len(left) < 2 or left.isdigit() or re.match(nobody, s):
                continue
            b = "other: " + s
        if b not in got:
            got.append(b)
    return got


def served(r):
    s = (r.get("served_model") or "").removeprefix("models/")
    m = r["model_requested"]
    return s == m or re.fullmatch(re.escape(m) + r"(-\d{8}|-\d{4}-\d\d-\d\d)", s) is not None


def mean(v):
    v = list(v)
    return math.fsum(v) / len(v)


def kinds_interval(pairs, f):
    ks = list(dict.fromkeys(k for k, _ in pairs))
    out = [f([p for p in pairs if p[0] != k]) for k in ks]
    m, g = mean(out), len(ks)
    e = T7[g] * math.sqrt((g - 1) / g * math.fsum((x - m) ** 2 for x in out))
    est = f(pairs)
    return [est, est - e, est + e]


def places(v):
    v = [round(x, 9) for x in v]
    return [(sum(y < x for y in v) + (sum(y == x for y in v) + 1) / 2 - 0.5) / len(v) - 0.5 for x in v]


def link(rows):
    by = defaultdict(list)
    for r in rows:
        by[r[0]].append(r)
    x, y, z = [], [], []
    for k in by.values():
        for col, to in ((1, x), (2, y), (3, z)):
            to += places([r[col] for r in k])
    c = lambda a, b: math.fsum(p * q for p, q in zip(a, b)) / math.sqrt(math.fsum(p * p for p in a) * math.fsum(q * q for q in b)) if any(a) and any(b) else 0.0      # noqa: E731
    xy, xz, yz = c(x, y), c(x, z), c(y, z)
    p = max(-0.999999, min(0.999999, (xy - xz * yz) / math.sqrt(max(1e-12, (1 - xz * xz) * (1 - yz * yz)))))
    e = 1.959963984540054 / math.sqrt(len(x) - len(by) - 3)
    return [p, math.tanh(math.atanh(p) - e), math.tanh(math.atanh(p) + e)]


def score(study, raw, people):
    P = [json.loads(x) for x in (study / "prereg/probes_v0_85.jsonl").read_text(encoding="utf-8").splitlines()]
    L, A, t = rows_of(study / "prereg/lines_v0_85.csv"), rows_of(study / "prereg/assets_v0_85.csv"), spell(study)
    rate = {(r["kind"], r["brand"]): float(r["naming_rate"]) for r in rows_of(study / "prereg/inputs/naming_v0_85.csv")}
    good = {}
    for r in raw:
        if r["status"] == "ok" and r["text"].strip() and served(r):
            good.setdefault((r["probe_id"], r["model_requested"]), r["text"])
    ans = defaultdict(lambda: defaultdict(list))      # unit -> model -> lists of names
    for p in P:
        for m in MODELS:
            if (p["probe_id"], m) in good:
                n = read(good[p["probe_id"], m], t[p["kind"]])
                ans[p["arm"], p["unit"]][m].append(n[:1] if p["arm"] in "MN" else n)
    for m in MODELS:
        have = sum((p["probe_id"], m) in good for p in P)
        mn = [n for (a, _), d in ans.items() if a in "MN" for n in d[m]]
        if have < 0.9 * len(P) or sum(map(bool, mn)) < 0.8 * len(mn):
            return {"label": "UNDETERMINED", "fault": True}

    def share(key, brand):
        v = [mean(brand in n for n in d) for d in ans[key].values() if d]
        return mean(v) if v else 0.0
    lead = {}
    for k in dict.fromkeys(r["kind"] for r in L):
        b = {n for d in ans["N", k].values() for x in d for n in x}
        lead[k] = sorted(b, key=lambda x: (-share(("N", k), x), -rate.get((k, x), 0.0), x))[0] if b else ""
    lift, gap, checked, lk = [], [], [], []
    for r in L:
        own = share(("M", r["unit"]), r["brand"])
        rest = mean(share(("M", q["unit"]), r["brand"]) for q in L if q["kind"] == r["kind"] and q["unit"] != r["unit"])
        lift.append((r["kind"], own - rest))
        checked.append((r["kind"], (own - rest, r["can_be_checked"] == "1")))
        lk.append((r["kind"], people[r["unit"]], own - rest, float(r["naming_rate"])))
        if r["brand"] != lead[r["kind"]]:
            gap.append((r["kind"], share(("M", r["unit"]), lead[r["kind"]]) - own))
    f = lambda q: mean(v for _, v in q)      # noqa: E731
    d = lambda q: mean(v for _, (v, c) in q if c) - mean(v for _, (v, c) in q if not c)      # noqa: E731
    x, g, c, l = kinds_interval(lift, f), kinds_interval(gap, f), kinds_interval(checked, d), link(lk)
    side = lambda q, up, down: up if q[1] > 0 else down if q[2] < 0 else "CAN'T TELL"      # noqa: E731
    fame = {}
    for a in A:
        v = [n for q in ("F", "K") for d2 in ans[q, a["asset"]].values() for n in d2]
        named = [n for n in v if n]
        fame[a["asset"]] = [share(("F", a["asset"]), a["owner"]) if v and a["owner"] else 0.0, mean(n == [a["owner"]] for n in named) if named and a["owner"] else None]
    return {"label": "CONFIRMED" if round(x[0], 9) >= 0.10 and x[1] > 0 else "FALSIFIED" if x[2] < 0.10 else "UNDETERMINED", "lift": x, "leader_less_owner": g, "checkable_less_other": c, "known_to_people_and_lift": l,
            "leader": side(g, "LEADER AHEAD", "OWNER AHEAD"), "checkable": side(c, "CHECKABLE CLAIMS LEAD MORE", "MOODS LEAD MORE"),
            "link": "BETTER KNOWN LINES LEAD MORE" if l[1] > 0 else "LITTLE OR NO LINK" if l[2] < 0.30 else "CAN'T TELL", "leaders": lead, "fame": fame, "fault": False}


def people_of(study):
    """The published scores, from the list on this computer. The line and the brand find the score."""
    b = (study / "private/slogans_people_2026-11-17.csv").read_bytes()
    if hashlib.sha256(b).hexdigest() != "59b62086abf01477ae2931298b52a61b02dbecdf152574112cbff947cc368b39":
        sys.exit("STOP: another list")
    S = defaultdict(list)
    for r in csv.DictReader(b.decode("utf-8-sig").splitlines()):
        S[r["Tagline"].strip()].append((tidy(r["Brand"])[0].lower()[:2], int(r["BAT Score"])))
    out = {}
    for r in rows_of(study / "prereg/lines_v0_85.csv"):
        c = [s for b, s in S[r["line"]] if b == tidy(r["brand"])[0].lower()[:2] or len(S[r["line"]]) == 1]
        if len(c) != 1:
            sys.exit(f"STOP: {r['brand']}, {r['line']}: {len(c)} scores")
        out[r["unit"]] = c[0]
    return out


if __name__ == "__main__":
    st = Path(sys.argv[1])
    f = Path(sys.argv[sys.argv.index("--raw") + 1]) if "--raw" in sys.argv else st / "data/v85_raw.jsonl"
    o = score(st, [json.loads(x) for x in f.read_text(encoding="utf-8").splitlines()], people_of(st))
    print({k: v for k, v in o.items() if k != "fame"})
    if "--compare" in sys.argv:
        v = json.loads((st / "data/v85_verdicts.json").read_text(encoding="utf-8"))
        bad = [k for k in ("label", "leader", "checkable", "link") if not o["fault"] and o.get(k) != v[k]] + (["label"] if o["label"] != v["label"] else [])
        if not o["fault"]:
            bad += [k for k in ("lift", "leader_less_owner", "checkable_less_other", "known_to_people_and_lift") if max(abs(a - b) for a, b in zip(o[k], v[k])) > 1e-4]
            bad += [a["unit"] for a in v["assets"] if abs(a["fame"] - o["fame"][a["unit"]][0]) > 1e-9 or abs((a["uniqueness"] or 0) - (o["fame"][a["unit"]][1] or 0)) > 1e-9]
        print("LABELS AND FIGURES: " + ("THE SAME" if not bad else f"DIFFERENT: {bad}"))
        sys.exit(1 if bad else 0)
