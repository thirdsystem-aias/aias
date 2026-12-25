#!/usr/bin/env python3
"""score2_v1_02.py -- a second scorer, written from sections 3 and 4 of the registration with the standard library only. It shares no code with
the first one and takes the brands, the questions and the companies from the locked files, each by name.
Usage: score2_v1_02.py RAW [--extra NAMES] [--compare VERDICTS]"""
import csv
import json
import math
import re
import sys
import unicodedata
from pathlib import Path

PRE = Path(__file__).resolve().parents[1] / "prereg"
AIS = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon")


def table(p):
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def avg(v):
    v = list(v)
    return sum(v) / len(v)


def tidy(text):
    t = re.sub(r"!?\[([^\]\n]*)\]\([^)\n]*\)", lambda m: m[1], text)
    t = re.sub(r"https?://\S+", " ", t)
    out = []
    for i, c in enumerate(t):
        if c in "\u00ad\u200b\u200c\u200d\u2060\ufeff\u2122\u00ae\u2120\ufe0f*_\"\u201c\u201d#>":
            continue
        if c in "\u2018\u2019\u201b\u02bb\u02bc\u02bd\u2032`\u00b4":
            c = "'"
        elif c in "\u2010\u2011\u2212":
            c = "-"
        elif c in "\u00b7\u2022" and re.match("[A-Za-z]", t[i + 1:i + 2] or " "):
            c = "."
        out.append(c)
    return "".join(c for c in unicodedata.normalize("NFKD", "".join(out)) if not unicodedata.combining(c))


def fits(t, i, s):
    """The place where spelling s ends if it starts at i, or None."""
    for c in s:
        if c in " -":
            i += t[i:i + 1] in (" ", "-") and t[i:i + 1] != ""
        elif c in ".'":
            i += t[i:i + 1] == c
        elif c == "&":
            step = 1 if t[i:i + 1] == "&" else 3 if t[i:i + 3] in ("and", "AND") else 0
            if not step:
                return None
            i += step
        elif t[i:i + 1] == c:
            i += 1
        else:
            return None
    for tail in ("'s", "s'", "s", "'", ""):
        if t.startswith(tail, i) and not re.match("[A-Za-z0-9]", t[i + len(tail):i + len(tail) + 1] or " "):
            return i + len(tail)
    return None


def meant(t, i, j):
    """An everyday word: is it the company here?"""
    word = t[i:j].lower()
    word = word[:-2] if word.endswith("'s") else word
    m = re.search("([A-Za-z]+) $", t[:i])
    before = m[1].lower() if m else ""
    m = re.match("[ -]([A-Za-z]+)", t[j:])
    after = m[1].lower() if m else ""
    if before == "the" or after in "states kingdom express travelers carriers cities consumers customers market date audience".split():
        return False
    if word == "alaska" and before in "in to from of across within around throughout near".split():
        return False
    if word == "american" and before in ("north", "south", "latin", "african"):
        return False
    lead = t[:i].rstrip(" \t\u2022-")
    opens = not lead or lead[-1] == "\n" or (lead[-1] in ".!?" and t[len(lead):len(lead) + 1] == " ") or re.search(r"(^|\n)\d+[.)] $", t[:i])
    return not opens or t[j:j + 1] == "," or t[i:j].endswith("'s") or after in "and or is has offers also would may might can".split()


def owners(text, names):
    """The owners of all companies that the answer names. names: [(spelling, owner, everyday word)], the longest spelling first."""
    t, i, got = tidy(text), 0, set()
    while i < len(t):
        if re.match("[A-Za-z0-9]", t[i]) and not (i and re.match("[A-Za-z0-9]", t[i - 1])):
            for s, owner, common in names:
                j = fits(t, i, s) or fits(t, i, s.upper())
                if j:
                    if not common or meant(t, i, j):
                        got.add(owner)
                    i = j - 1
                    break
        i += 1
    return got


def answers(path):
    got = {}
    for line in open(path, encoding="utf-8"):
        r = json.loads(line)
        if r["status"] == "ok" and r["text"].strip() and r["call_id"] not in got:
            asked, served = r["model_requested"], str(r.get("served_model") or "").removeprefix("models/")
            got[r["call_id"]] = (r["text"], served == asked or bool(served.startswith(asked) and re.fullmatch(r"-(\d{8}|\d{4}-\d\d-\d\d)", served[len(asked):])))
    return {k: t for k, (t, ok) in got.items() if ok}


def student(df, p=0.975):
    """Student's quantile, by bisection on a numeric integral."""
    c = math.gamma((df + 1) / 2) / math.gamma(df / 2) / math.sqrt(df * math.pi)

    def f(x):
        return c * (1 + x * x / df) ** (-(df + 1) / 2)
    lo, hi, k = 0.0, 50.0, 400
    for _ in range(60):
        mid = (lo + hi) / 2
        area = mid / k / 3 * (f(0) + f(mid) + sum((4 if i % 2 else 2) * f(mid * i / k) for i in range(1, k)))
        lo, hi = (mid, hi) if 0.5 + area < p else (lo, mid)
    return lo


def band(v):
    n, m = len(v), avg(v)
    h = student(n - 1) * math.sqrt(sum((x - m) ** 2 for x in v) / (n - 1) / n)
    return [round(m, 9), round(m - h, 9), round(m + h, 9)]


def say(f):
    low, high = f["gap"][1:]
    if f["famous"] <= 0.05 and f["less"] <= 0.05:
        return ["NOTHING TO COMPARE", "hardly ever"]
    if f["famous"] >= 0.95 and f["less"] >= 0.95:
        return ["NOTHING TO COMPARE", "nearly always"]
    if low > 0:
        if any(x <= 0 for x in f["by_model"] + f["by_half"]):
            return ["UNDETERMINED", "not everywhere"]
        return ["CONFIRMED", ""] if f["same_pool"][1] > 0 else ["UNDETERMINED", "leaders"]
    return ["FALSIFIED", ""] if high < 0.15 else ["UNDETERMINED", ""]


def figures(read, brands):
    """read: (brand's id, model, question) -> the owners named."""
    kinds = list(dict.fromkeys(b["kind"] for b in brands))

    def share(b, m, qs, out):
        """Of this model's answers about b: how many name an owner that isn't left out."""
        v = [bool(read[b["id"], m, q] - out) for q in qs if (b["id"], m, q) in read]
        return avg(v) if v else None

    def sides(kind, m, qs):
        got = []
        for sort in ("famous", "less"):
            v = [x for b in brands if b["kind"] == kind and b["sort"] == sort and (x := share(b, m, qs, {b["family"]})) is not None]
            if not v:
                return None
            got.append(avg(v))
        return got

    def gap(ms=AIS, qs=range(1, 7)):
        return [avg(x) for k in kinds if (x := [s[1] - s[0] for m in ms if (s := sides(k, m, qs))])]
    pool = []
    for k in kinds:
        each = []
        for m in AIS:
            d = []
            for l in brands:
                for f in brands:
                    if l["kind"] == f["kind"] == k and l["sort"] == "less" and f["sort"] == "famous":
                        a, b = (share(z, m, range(1, 7), {l["family"], f["family"]}) for z in (l, f))
                        if a is not None and b is not None:
                            d.append(a - b)
            if d:
                each.append(avg(d))
        if each:
            pool.append(avg(each))
    both = [[avg(z) for z in zip(*x)] for k in kinds if (x := [s for m in AIS if (s := sides(k, m, range(1, 7)))])]
    return {"gap": band(gap()), "level": band([avg(x) for x in both]), "famous": round(avg(x[0] for x in both), 9), "less": round(avg(x[1] for x in both), 9), "same_pool": band(pool),
            "by_model": [round(avg(gap((m,))), 9) for m in AIS], "by_half": [round(avg(gap(qs=h)), 9) for h in ((1, 2, 6), (3, 4, 5))]}


def score(raw_path, extra=()):
    raw, brands = answers(raw_path), table(PRE / "brands_v1_02.csv")
    asked = [json.loads(x)["probe_id"] for x in open(PRE / "probes_v1_02.jsonl", encoding="utf-8")]
    for m in AIS:
        if sum(f"{p}|{m}" in raw for p in asked) < 0.90 * len(asked):
            return {"label": "NO RESULT", "why": "too few answers"}
    kind = {b["id"]: b["kind"] for b in brands}
    lists = {k: [(tidy(r["spelling"]), r["family"], r["everyday_word"] == "1") for r in table(PRE / "inputs" / "rivals_v1_02.csv") if r["kind"] == k] for k in set(kind.values())}

    def read(more):
        out = {}
        long_first = {k: sorted(v + [(tidy(w), f, False) for kk, w, f in more if kk == k], key=lambda x: (-len(x[0]), x[0], x[1])) for k, v in lists.items()}
        for p in asked:
            b, q = p.split("-q")
            for m in AIS:
                if f"{p}|{m}" in raw:
                    out[b, m, int(q)] = owners(raw[f"{p}|{m}"], long_first[kind[b]])
        return out
    first = figures(read(()), brands)
    second = figures(read(extra), brands) if extra else first
    a, b = say(first), say(second)
    label, why = a if a == b else ["UNDETERMINED", "the list decides"]
    return {"label": label, "why": why, **first, "gap_with_the_names_added": second["gap"]}


def differences(mine, v):
    bad = [k for k in ("label", "why") if mine.get(k) != v.get(k)]
    for k in ("gap", "level", "famous", "less", "same_pool", "by_model", "by_half", "gap_with_the_names_added"):
        if (k in mine) != (k in v):
            bad.append(k)
        elif k in mine:
            a, b = ([x] if isinstance(x, float) else list(x.values()) if isinstance(x, dict) else list(x) for x in (mine[k], v[k]))
            if len(a) != len(b) or max(abs(x - y) for x, y in zip(a, b)) > 0.001:
                bad.append(k)
    return bad


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or len(a) % 2 == 0 or any(x not in ("--extra", "--compare") for x in a[1::2]):
        sys.exit(__doc__)
    opt = dict(zip(a[1::2], a[2::2]))
    more = tuple((r["kind"], r["words"], r["family"].strip()) for r in table(opt["--extra"]) if r["family"].strip().lower() != "no") if "--extra" in opt else ()
    result = score(a[0], more)
    print(json.dumps(result, indent=1))
    if "--compare" in opt:
        faults = differences(result, json.loads(Path(opt["--compare"]).read_text(encoding="utf-8")))
        print("STOP: the two scorers differ on " + ", ".join(faults) if faults else "the two scorers agree")
        sys.exit(1 if faults else 0)
