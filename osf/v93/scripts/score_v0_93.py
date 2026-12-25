"""score_v0_93.py -- how much of what AI recommends is on our lists? One run after the lock. No random draw.

  python3 score_v0_93.py             reads the pinned answers, writes data/v93_coded.csv, data/v93_verdicts.json and data/v93_brands.csv
  python3 score_v0_93.py --strings   before the lock: prereg/strings_v0_93.csv, every string that opens an entry and holds no listed name, in
                                     alphabetical order, without counts, places or answers
  python3 score_v0_93.py --unsorted  before the lock: how many of them are in none of the three files (a number, no name)
"""
import csv
import json
import math
import subprocess
import sys
from collections import Counter, defaultdict

from scipy.stats import t as student

import config_v0_93 as K
import read_v0_93 as R


def raw():
    """[(study, category, question, model, run, text)] of every usable answer to an open question, in a fixed order"""
    out = []
    for study, (commit, path) in K.RAW.items():
        b = subprocess.run(["git", "-C", str(K.ROOT), "show", f"{commit}:{path}"], capture_output=True, check=True).stdout
        best = {}
        for x in b.decode("utf-8").splitlines():
            r = json.loads(x)
            if r["substrate"] in K.CATEGORIES and r["status"] == "ok" and (r.get("text") or "").strip():
                best[r["call_id"]] = r
        out += [(study, r["substrate"], r["probe_id"], r["model_requested"], r["run"], r["text"]) for _, r in sorted(best.items())]
    return out


def part(study):
    return "main" if study in ("v0.75", "v1.28") else "later"


def cover(rows, key="unlisted"):
    """rows: [{question, listed: [..], unlisted: [..]}] -> share of the recommendations that go to listed brands, with a 95% interval over questions"""
    L, N = Counter(), Counter()
    for r in rows:
        L[r["question"]] += len(r["listed"]) + (len(r["unlisted"]) - len(r[key]) if key != "unlisted" else 0)
        N[r["question"]] += len(r["listed"]) + len(r["unlisted"])
    n, q = sum(N.values()), len(N)
    if not n or q < 2:
        return {"cover": None, "low": None, "high": None, "names": n, "questions": q}
    c = sum(L.values()) / n
    se = math.sqrt(q / (q - 1) * math.fsum((L[k] - c * N[k]) ** 2 for k in sorted(N))) / n
    h = student.ppf(0.5 + K.LEVEL / 2, q - 1) * se
    return {"cover": c, "low": c - h, "high": c + h, "names": n, "questions": q}


def word(x, unknown=0.0):
    if x["cover"] is None or unknown > K.MAX_UNKNOWN:
        return "CAN'T TELL"
    return "COVERS" if x["low"] >= K.BAR else "MISSES" if x["high"] < K.BAR else "CAN'T TELL"


def verdict(words):
    n = Counter(words)
    return "CONFIRMED" if n["COVERS"] >= K.CONFIRM_AT else "FALSIFIED" if n["MISSES"] >= K.FALSIFY_AT else "UNDETERMINED"


def places(rows):
    """Shares of answers, and the place of each listed brand among the listed and among all. Level brands share the better place."""
    n, on, off = len(rows), Counter(), Counter()
    for r in rows:
        on.update(r["listed"])
        off.update(r["unlisted"])
    out = []
    for b, k in on.items():
        a = 1 + sum(v > k for v in on.values())
        out.append({"brand": b, "listed": 1, "share": k / n, "place_on_list": a, "place_open": a + sum(v > k for v in off.values())})
    out += [{"brand": b, "listed": 0, "share": k / n, "place_on_list": "", "place_open": 1 + sum(v > k for v in on.values()) + sum(v > k for v in off.values())} for b, k in off.items()]
    return sorted(out, key=lambda x: (x["place_open"], x["brand"]))


def median(v):
    v = sorted(v)
    return None if not v else (v[(len(v) - 1) // 2] + v[len(v) // 2]) / 2


def one_category(rows, owned):
    """Everything about one category. owned: {unlisted brand: the listed company it belongs to}"""
    rows = [dict(r, stranger=[b for b in r["unlisted"] if b not in owned]) for r in rows]
    main = [r for r in rows if r["part"] == "main"]
    names, unk = sum(len(r["listed"]) + len(r["unlisted"]) for r in main), sum(len(r["unknown"]) for r in main)
    share = unk / (names + unk) if names + unk else 1.0
    x, P = cover(main), places(main)
    top = [p for p in P if p["listed"] and p["place_on_list"] <= 10]
    return {**x, "word": word(x, share), "answers": len(main), "unknown_share": share,
            "answers_without_a_listed_brand": sum(not r["listed"] for r in main) / len(main) if main else None,
            "unlisted_brands": sum(not p["listed"] for p in P), "unlisted_in_open_top_5": sum(not p["listed"] and p["place_open"] <= 5 for p in P),
            "unlisted_in_open_top_10": sum(not p["listed"] and p["place_open"] <= 10 for p in P),
            "places_lost_by_listed_top_10_median": median([p["place_open"] - p["place_on_list"] for p in top]),
            "unknown_counted_as_unlisted": cover([dict(r, unlisted=r["unlisted"] + r["unknown"]) for r in main]),
            "with_the_owners_smaller_brands": cover(main, "stranger"),
            "by_ai": {m: cover([r for r in main if r["model"] == m]) for m in sorted({r["model"] for r in main})},
            "by_study": {s: cover([r for r in main if r["study"] == s]) for s in sorted({r["study"] for r in main})},
            "v1.44_by_ai": {m: cover([r for r in rows if r["part"] == "later" and r["model"] == m]) for m in sorted({r["model"] for r in rows if r["part"] == "later"})},
            "read_as": dict(Counter(r["how"] for r in main))}, P


def score(rows, owned):
    out, tables = {}, {}
    for c in K.CATEGORIES:
        out[c], tables[c] = one_category([r for r in rows if r["category"] == c], owned.get(c, {}))
    words = [v["word"] for c, v in out.items() if c not in K.SEEN]
    side = {c: word(v["with_the_owners_smaller_brands"], v["unknown_share"]) for c, v in out.items()}
    return {"study": "v0.93", "verdict": verdict(words), "words_that_count": dict(Counter(words)),
            "verdict_with_the_owners_smaller_brands": verdict([w for c, w in side.items() if c not in K.SEEN]),
            "words_with_the_owners_smaller_brands": side, "categories": out}, tables


def owners():
    out = defaultdict(dict)
    for r in csv.DictReader((K.PREREG / "others_v0_93.csv").read_text(encoding="utf-8").splitlines()):
        if r["owner"]:
            out[r["category"]][r["brand"]] = r["owner"]
    return out


def coded(nm):
    rows = []
    for s, c, q, m, run, text in raw():
        L, U, X, how = R.recommended(text, nm[c])
        rows.append({"study": s, "part": part(s), "category": c, "question": q, "model": m, "run": run, "how": how, "listed": L, "unlisted": U, "unknown": X})
    return rows


def main():
    import lock_v0_93
    if sys.argv[1:] == ["--unsorted"]:
        return print(len({(r["category"], R.key(x)) for r in coded(R.load(K.PREREG, K.CATEGORIES)) for x in r["unknown"]}), "strings unsorted")
    if sys.argv[1:] == ["--strings"]:
        seen, only = defaultdict(dict), R.load(K.PREREG, K.CATEGORIES)
        for n in only.values():
            n.forget()
        for r in coded(only):
            for x in r["unknown"]:
                k = R.key(x)
                seen[r["category"]][k] = min(x, seen[r["category"]].get(k, x))
        with open(K.PREREG / "strings_v0_93.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["category", "string"])
            w.writerows((c, seen[c][k]) for c in K.CATEGORIES for k in sorted(seen[c]))
        return print({c: len(v) for c, v in seen.items()})
    commit = lock_v0_93.guard()
    if (K.DATA / "v93_verdicts.json").exists():
        sys.exit("REFUSED: scored already")
    rows = coded(R.load(K.PREREG, K.CATEGORIES))
    res, tables = score(rows, owners())
    K.DATA.mkdir(exist_ok=True)
    with open(K.DATA / "v93_coded.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows({k: "|".join(v) if isinstance(v, list) else v for k, v in r.items()} for r in rows)
    with open(K.DATA / "v93_brands.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["category", "brand", "listed", "share", "place_on_list", "place_open"], lineterminator="\n")
        w.writeheader()
        w.writerows({"category": c, **p, "share": round(p["share"], 4)} for c, P in tables.items() for p in P)
    (K.DATA / "v93_verdicts.json").write_text(json.dumps({**res, "lock_commit": commit}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(res["verdict"], res["words_that_count"])
    for c, v in res["categories"].items():
        if v["cover"] is None:
            print(f"{K.CATEGORIES[c]}: no answers")
            continue
        print(f"{K.CATEGORIES[c]}{' (seen before)' if c in K.SEEN else ''}: {v['word']} {100 * v['cover']:.1f}% ({100 * v['low']:.1f} to {100 * v['high']:.1f})")


if __name__ == "__main__":
    main()
