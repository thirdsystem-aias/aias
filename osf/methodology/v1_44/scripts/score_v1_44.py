#!/usr/bin/env python3
"""score_v1_44.py -- reads which brands each answer names and scores the study once, by the rules of the pre-registration.

--code   data/v144_raw.jsonl -> data/v144_coded.csv, one row an answer with the registry brands it names
--run    data/v144_coded.csv and prereg/six_v1_44.csv -> data/v144_verdicts.json and the table of every brand, data/jumps_v1_44.csv; refuses twice
--later REF   after --run, and once v0.75 is scored at REF (a branch or tag): what the newest models' answers of v0.75 to the same questions would have given.
         Descriptives only -> data/v144_later.json. Refuses if v0.75 has no verdicts at REF
--served counts the raw file's lines by requested model, served model and status; it shows no answer
--code and --run need the lock tag on origin. No model is called. v0.75's answers aren't read before v0.75 is scored.
"""
import csv
import json
import re
import sys
from collections import Counter

import numpy as np

import config_v1_44 as K
import reader_v1_44 as RD
import stats_v1_44 as T

HYPOTHESES = ("H_Same_Jump", "H_Bridge_24", "H_Old_Bridge_Helps")


def read(p):
    return list(csv.DictReader(open(p, encoding="utf-8")))


def registry():
    """{category: [unit, ...]}, the brands that count in v0.75's tests, in file order"""
    out = {c: [] for c in K.CATEGORY}
    for b in read(K.PREREG / "brands_v1_44.csv"):
        if b["judged"] == "1":
            out[b["category"]].append(b["unit"])
    return out


def pairs(rows, seats_old, seats_new, units, categories, need=1):
    """One (older, newest) pair a category: brand x question x seat, the share of a seat's answers to a question that name the brand.
    A question counts if every seat answered it `need` times or more. -> pairs, {category: questions that count}"""
    got = {}
    for r in rows:
        got.setdefault((r["category"], r["question"], r["model"]), []).append(set(r["named"].split("|")))
    out, qs = [], {}
    for c in categories:
        q = sorted({k[1] for k in got if k[0] == c})
        qs[c] = [x for x in q if all(len(got.get((c, x, m), ())) >= need for m in seats_old + seats_new)]
        side = lambda ms: np.array([[[np.mean([u in a for a in got[(c, x, m)]]) for m in ms] for x in qs[c]] for u in units[c]]).reshape(len(units[c]), len(qs[c]), len(ms))      # noqa: E731
        out.append((side(seats_old), side(seats_new)))
    return out, qs


def six_set(old=None):
    units = registry()
    return pairs(read(K.PREREG / "six_v1_44.csv"), old or [s[0] for s in K.OLD_SEATS], [s[0] for s in K.NEW_SEATS], units, K.TESTED)[0], units


def code(records, probes):
    pm, best, pats, out, wrong = {p["probe_id"]: p for p in probes}, {}, RD.patterns(), [], []
    for r in records:
        if r.get("status") == "ok" and (r.get("text") or "").strip() and not r.get("error"):
            best[r["call_id"]] = r
    for c, r in sorted(best.items()):
        if not RD.served_ok(r):
            wrong.append(c)
            continue
        p = pm[r["probe_id"]]
        out.append({"call_id": c, "category": p["substrate"], "question": p["probe_id"], "model": r["model_requested"], "run": int(r["run"]), "started_utc": r.get("started_utc"),
                    "words": len(r["text"].split()), "declines": int(bool(RD.DECLINES.search(RD.bare(r["text"])))), "cut_short": int(bool(re.search("max_tokens|incomplete|MAX_TOKENS", str(r.get("finish_reason"))))),
                    "named": "|".join(RD.named(r["text"], p["substrate"], pats))})
    return out, wrong


def brand_names():
    """{(category, unit): the brand's name}; some units are codes (S03 is Jack Daniel's)"""
    return {(b["category"], b["unit"]): b["brand"] for b in read(K.PREREG / "brands_v1_44.csv")}


def tied(name):
    return name in K.AGENCY | K.SUPPLY | K.PAST


def score(rows, six, units=None):
    units, name = units or registry(), brand_names()
    kind = lambda r: "six" if "-six-" in r["question"] else "bank"      # noqa: E731
    day, rows = [r for r in rows if kind(r) == "six"], [r for r in rows if kind(r) == "bank"]
    side = lambda m: "old" if m in K.OLD else "new"      # noqa: E731
    n = Counter(r["model"] for r in rows if r["category"] in K.TESTED and int(r["run"]) <= K.SEAT_RUNS[side(r["model"])])
    full = {m: len(K.TESTED) * K.N_BANK * K.SEAT_RUNS[side(m)] for m in K.OLD + K.NEW}
    good = [m for m in full if n[m] >= K.MIN_ANSWERED * full[m]]
    old, new = [K.seat(s, good) for s in K.OLD_SEATS], [K.seat(s, good) for s in K.NEW_SEATS]
    res = {"answered": {m: n[m] / full[m] for m in full}, "older_seats": old, "newest_seats": new}
    stop = "a seat is empty" if None in old + new else None
    if not stop:
        Y, qs = pairs(rows, old, new, units, K.TESTED)
        X, _ = pairs(six, old, new, units, K.TESTED)
        J, jq = pairs(day, old, new, units, K.TESTED)
        res["questions_of_the_six_on_the_day"] = {K.CATEGORY[c]: len(q) for c, q in jq.items()}
        if min(len(q) for q in jq.values()) < K.MIN_SIX:
            J = None
        ok = [i for i, c in enumerate(K.TESTED) if len(qs[c]) >= K.MIN_QUESTIONS]
        res["questions_that_count"] = {K.CATEGORY[c]: len(q) for c, q in qs.items()}
        if len(ok) < len(K.TESTED):
            stop = "a category has fewer than 20 questions with an answer in every seat"
    if stop:
        return {**res, **{h: {"verdict": "UNDETERMINED", "why": stop} for h in HYPOTHESES}}, []
    names = [K.CATEGORY[c] for c in K.TESTED]
    res.update(T.test(X, Y, names, J))
    ix = T.keep(X, Y)
    kx, ky = T.cut(X, ix), T.cut(Y, ix)
    a, b = T.means(kx), T.means(ky)
    res["D_Reliability_of_a_jump"] = {"other_questions": {str(q): T.pooled_reliability(ky, q) for q in K.SIZES}, "six_in_use": {str(q): T.pooled_reliability(kx, q) for q in K.SIZES}}
    if J is not None:
        kj = T.cut(J, ix)
        res["D_The_day"] = {"six in December with six on the day": T.corr(a, T.means(kj)), "six on the day with the 24": T.corr(T.means(kj), b), "six in December with the 24": T.corr(a, b)}
        res["D_The_day"].update({f"{lab} models' rates on the six, December with the day": T.corr([p[s].mean((1, 2)) for p in kx], [p[s].mean((1, 2)) for p in kj]) for lab, s in (("older", 0), ("newest", 1))})
    r6, r24 = T.pooled_reliability(kx, 6), T.pooled_reliability(ky, 24)
    res["D_Highest_correlation_to_expect"] = float(np.sqrt(max(r6, 0) * max(r24, 0)))      # if both sets draw on one and the same jump
    res["D_By_category"] = {n_: {"brands": len(x), "r": T.corr([x], [y]), "size": T.size([x], [y]), "reliability_24": T.reliability(T.jump(p), 24)[2], "mean_jump_six": float(x.mean()), "mean_jump_24": float(y.mean())}
                            for n_, x, y, p in zip(names, a, b, ky)}
    res["D_By_vendor"] = {v: T.corr(*(T.means([tuple(t[:, :, [s]] for t in p) for p in q]) for q in (kx, ky))) for s, v in enumerate(K.VENDORS)}
    from scipy.stats import rankdata
    res["D_Ranks"] = T.corr([rankdata(np.round(x, 9)) for x in a], [rankdata(np.round(y, 9)) for y in b])
    big = np.concatenate([np.abs(x) for x in a]) >= 0.10
    sa, sb = np.concatenate(a), np.concatenate(b)
    res["D_Jumps_of_ten_points_or_more_under_the_six"] = {"brands": int(big.sum()), "same_direction": int((np.sign(sa[big]) == np.sign(sb[big])).sum()), "same_direction_and_ten_points": int(((np.sign(sa[big]) == np.sign(sb[big])) & (np.abs(sb[big]) >= 0.10)).sum())}
    diff = sb - sa
    res["D_Difference_between_the_two_jumps_in_points"] = {"mean_absolute": float(100 * np.abs(diff).mean()), "median_absolute": float(100 * np.median(np.abs(diff))), "largest": float(100 * np.abs(diff).max())}
    res["D_Levels"] = {k: T.corr([p[s].mean((1, 2)) for p in kx], [p[s].mean((1, 2)) for p in ky]) for k, s in (("older", 0), ("newest", 1))}

    def again(f):
        k = [np.array([bool(f(c, u, i)) for i, u in enumerate(units[c])]) & j for c, j in zip(K.TESTED, ix)]
        p, q = T.cut(X, k), T.cut(Y, k)
        return {"brands": int(sum(i.sum() for i in k)), **T.three(p, q)}
    res["S_Without_brands_with_a_tie"] = again(lambda c, u, i: not tied(name[(c, u)]))
    top = {(c, units[c][i]) for c, x, j in zip(K.TESTED, X, ix) for i in np.where(j)[0] if abs(T.jump(x).mean(1)[i]) >= np.sort(np.abs(sa))[-10]}
    res["S_Without_the_ten_largest_jumps_under_the_six"] = again(lambda c, u, i: (c, u) not in top)
    if old[1] == "gpt-4o" and "gpt-4o-mini" in good:
        alt = [old[0], "gpt-4o-mini", old[2]]
        res["S_With_GPT_4o_mini_in_OpenAIs_seat"] = T.test(pairs(six, alt, new, units, K.TESTED)[0], pairs(rows, alt, new, units, K.TESTED)[0], names)
        for v in res["S_With_GPT_4o_mini_in_OpenAIs_seat"].values():
            v.pop("verdict")
            v.pop("note", None)
    table = []
    for c, x, y, j in zip(K.TESTED, X, Y, ix):
        for i, u in enumerate(units[c]):
            row = {"category": K.CATEGORY[c], "brand": name[(c, u)], "tie": int(tied(name[(c, u)])), "tie_note": K.TIE_NOTE.get(name[(c, u)], ""), "in_the_tests": int(j[i])}
            for lab, p in (("six", x), ("other_24", y)):
                o, w = 100 * p[0][i].mean(), 100 * p[1][i].mean()
                row.update({f"older_{lab}": round(o, 1), f"newest_{lab}": round(w, 1), f"jump_{lab}": round(w - o, 1)})
            table.append(row)
    return res, table


def later(rows, v75, units=None):
    """The cheaper route, looked at afterwards: the newest side from v0.75 (asked in December) in place of the same-day answers. And, for hotels and car
    insurance, the only jumps there are: older answers of this study, newest answers of v0.75."""
    units, name = units or registry(), brand_names()
    rows = [r for r in rows if "-six-" not in r["question"]]
    mine = {r["question"] for r in rows}
    v75 = [r for r in v75 if r["question"] in mine and r["model"] in K.NEW]
    n = Counter(r["model"] for r in rows if int(r["run"]) <= 2)
    whole = K.N_BANK * (2 * len(K.TESTED) + len(K.KEPT) * K.RUNS_KEPT)
    old, new = [next(m for m in s if n[m] >= K.MIN_ANSWERED * whole) for s in K.OLD_SEATS], [s[0] for s in K.NEW_SEATS]
    mix = [r for r in rows if r["model"] in K.OLD] + v75
    same, _ = pairs(rows, old, new, units, K.TESTED)
    december, _ = pairs(mix, old, new, units, tuple(K.CATEGORY))
    ix = T.keep(same, december[:len(K.TESTED)])
    s, d = T.cut(same, ix), T.cut(december[:len(K.TESTED)], ix)
    a, b = T.means(s), T.means(d)
    out = {"jumps_same_day_with_jumps_using_v0_75": T.corr(a, b), "mean_absolute_difference_in_points": float(100 * np.abs(np.concatenate(a) - np.concatenate(b)).mean()),
           "reliability_24": {"same day": T.pooled_reliability(s, 24), "newest side from v0.75": T.pooled_reliability(d, 24)}}
    for c, p in zip(K.CATEGORY, december):
        k = (p[0].sum((1, 2)) + p[1].sum((1, 2))) > 0
        q = tuple(x[k] for x in p)
        out[K.CATEGORY[c]] = {"brands": int(k.sum()), "questions": q[0].shape[1], "reliability_24_with_v0_75": T.reliability(T.jump(q), 24)[2],
                              "jumps_in_points": {name[(c, u)]: round(100 * float(v), 1) for u, v in zip(np.array(units[c])[k], T.jump(q).mean(1))}}
    return out


def main():
    a, raw = sys.argv[1:], K.DATA / "v144_raw.jsonl"
    if a == ["--served"]:
        for x, n in sorted(Counter((r["model_requested"], r.get("served_model"), r.get("status"), r.get("run")) for r in map(json.loads, open(raw, encoding="utf-8"))).items(), key=str):
            print(*x, n)
        return
    if len(a) == 2 and a[0] == "--later":
        import subprocess
        show = lambda p: subprocess.run(["git", "show", f"{a[1]}:osf/v75/data/{p}"], cwd=K.ROOT, capture_output=True)      # noqa: E731
        if not (K.DATA / "v144_verdicts.json").exists() or show("v75_verdicts.json").returncode:
            sys.exit("REFUSED: this study or v0.75 isn't scored yet")
        v75 = list(csv.DictReader(show("v75_coded.csv").stdout.decode("utf-8").splitlines()))
        (K.DATA / "v144_later.json").write_text(json.dumps(later(read(K.DATA / "v144_coded.csv"), v75), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print("written: data/v144_later.json")
        return
    if a not in (["--code"], ["--run"]):
        sys.exit(__doc__)
    from lock_v1_44 import lock_commit
    lock_commit()
    coded, out = K.DATA / "v144_coded.csv", K.DATA / "v144_verdicts.json"
    if (coded if a == ["--code"] else out).exists():
        sys.exit("REFUSED: the output exists")
    lines = lambda p: [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]      # noqa: E731

    def write(path, rows):
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    if a == ["--code"]:
        rows, wrong = code(lines(raw), lines(K.PREREG / "probes_v1_44.jsonl"))
        write(coded, rows)
        print(len(rows), "answers read;", len(wrong), "left out because another model answered")
        for c, label in K.CATEGORY.items():
            t = [r for r in rows if r["category"] == c]
            print(f"{label}: {len(t)} answers, {sum(not r['named'] for r in t)} name no registry brand, {sum(r['declines'] for r in t)} decline, {sum(r['cut_short'] for r in t)} cut short")
        return
    rows = read(coded)
    res, table = score(rows, read(K.PREREG / "six_v1_44.csv"))
    t = sorted(r["started_utc"] for r in rows)
    res["D_Answers"] = {"first_request_utc": t[0], "last_request_utc": t[-1], **{f"{m}: {x}": sum(int(r[x]) for r in rows if r["model"] == m) for m in K.OLD + K.NEW for x in ("declines", "cut_short")},
                        **{f"{m}: names no registry brand": sum(not r["named"] for r in rows if r["model"] == m) for m in K.OLD + K.NEW}}
    if table:
        write(K.DATA / "jumps_v1_44.csv", table)
    out.write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")      # last, so that a failed table can be run again
    for h in HYPOTHESES:
        print(h, res[h]["verdict"], res[h].get("note") or "")


if __name__ == "__main__":
    main()
