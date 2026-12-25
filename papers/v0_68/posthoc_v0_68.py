#!/usr/bin/env python3
"""Post hoc figures of the v0.68 paper, planned after the result and prompted by an independent check that a separate session of
Claude made (December 23, 2026). No verdict. Written anew here with the locked scorer's functions, so that anyone can run it.

1. Coding: "MAC" and "L'Oreal" alone counted, Henry Ford and "patron" as a noun taken out. MAC's corrected row.
2. Only the first five (and four) registry names of each answer.
3. The gap between the questions-only figure and the observed one when the brands are drawn again.
4. The order by inclusion rate without brands that no model of either generation named.
Usage: posthoc_v0_68.py --released     writes posthoc_v0_68.json"""
import csv
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
os.environ["AIAS_ROOT"] = str(ROOT)
sys.dont_write_bytecode = True
sys.path[:0] = [str(ROOT / "osf/v68/scripts"), str(HERE)]
import numpy as np  # noqa: E402

import code_v0_68 as C  # noqa: E402
import config_v0_68 as K  # noqa: E402
import score_v0_68 as S  # noqa: E402
import stats_v0_68 as T  # noqa: E402

OLD, NEW = [s[0] for s in K.OLD_SEATS], [s[0] for s in K.NEW_SEATS]
MAC, LOREAL, FORD, PATRON = ("v21", "MAC Cosmetics"), ("v21", "L'Oréal Paris"), ("v22", "Ford"), ("v23", "S04")


def drop(rows, fn=T.score, draws=K.DRAWS, keep=None):
    c = S.cubes(rows)
    v = S.values(c, OLD, fn) + S.values(c, NEW, fn)
    v = v if keep is None else [np.where(keep, x, np.nan) for x in v]
    x = T.analyse(v, S.G, K.SEED_BOOT, draws)
    return {"brands": x["n"], "across": x["across"]["est"], "again": T.again(x["old_again"]["est"], x["new_again"]["est"]), "drop": x["drop"]["est"], "lo": x["drop"]["lo"], "hi": x["drop"]["hi"]}, v


def main():
    rows = list(csv.DictReader(open(K.DATA / "v68_coded.csv", encoding="utf-8")))
    raw = {r["call_id"]: r for r in map(json.loads, open(K.DATA / "v68_raw.jsonl", encoding="utf-8")) if r["status"] == "ok"}
    out = {"label": "post hoc, no verdict", "prompted_by": "independent check by a separate session of Claude (Opus 5.6), December 23, 2026; no person took part"}
    # 1. coding
    text = {k: re.sub(r"\s+", " ", C.fold(C.C.strip_urls(r["text"]).translate(C.MARKS), lower=False)) for k, r in raw.items()}
    change, count = {}, {n: {"older": 0, "newest": 0, "stand_in": 0} for n in ("MAC alone, not counted", "L'Oreal alone, not counted", "Henry Ford counted as Ford", "patron as a noun counted as Patron")}
    for r in rows:
        k, t, hit = (r["substrate"], r["brand"]), text[r["call_id"]], r["mentioned"] == "1"
        n = None
        if k == MAC and not hit and re.search(r"\bM\.?A\.?C\b", t):
            n = "MAC alone, not counted"
        elif k == LOREAL and not hit and re.search(r"\bL'?Oreal\b", t, re.I):
            n = "L'Oreal alone, not counted"
        elif k == FORD and hit and "Henry Ford" in t and not re.search(r"(?<!Henry )\bFord\b", t):
            n = "Henry Ford counted as Ford"
        elif k == PATRON and hit and not re.search(r"\bPatron\b|\bPATRON\b", t):
            n = "patron as a noun counted as Patron"
        if n:
            change[(r["call_id"], r["brand"])] = str(int(not hit))
            count[n]["older" if r["model"] in OLD else "newest" if r["model"] in NEW else "stand_in"] += 1
    fixed = [{**r, "mentioned": change.get((r["call_id"], r["brand"]), r["mentioned"])} for r in rows]
    a, _ = drop(rows)
    b, vb = drop(fixed)
    res = json.loads((K.DATA / "v68_verdicts.json").read_text())["H_Model_Change"]
    assert abs(a["drop"] - res["drop"]["est"]) < 1e-12 and abs(a["lo"] - res["drop"]["lo"]) < 1e-12
    out["coding"] = {"answers": count, "as_registered": a, "all_four_corrected": b}
    ci, cc = S.cubes(rows), S.cubes(fixed)
    inc = [np.mean([S.values(c, g, T.inclusion) for c in [x]], 0).mean(0) for x in (ci, cc) for g in (OLD, NEW)]
    i = S.KEYS.index(MAC)
    out["mac_row_corrected"] = {g: {"score": float(np.mean([v[i] for v in w])), "lowest": float(min(v[i] for v in w)), "highest": float(max(v[i] for v in w)), "inclusion": float(q[i])} for g, w, q in (("older", vb[:4], inc[2]), ("newest", vb[4:], inc[3]))}
    out["other_rows_largest_change_in_inclusion"] = {S.NAME[k]: float(max(abs(inc[2][j] - inc[0][j]), abs(inc[3][j] - inc[1][j]))) for k in (LOREAL, FORD, PATRON) for j in [S.KEYS.index(k)]}
    # 2. first names of each answer
    rx, by = C.rules(), {}
    low = {k: C.fold(C.C.strip_urls(r["text"]).translate(C.MARKS)) for k, r in raw.items()}
    lost = 0
    for r in rows:
        if r["mentioned"] == "1":
            p = [m.start() for x in rx[(r["substrate"], r["brand"])] for m in [x.search(low[r["call_id"]])] if m]
            lost += not p
            by.setdefault(r["call_id"], []).append((min(p) if p else 10 ** 9, r["brand"]))
    out["names_without_a_position"] = lost
    for n in (5, 4):
        first = {(c, b_) for c, x in by.items() for _, b_ in sorted(x)[:n]}
        d, v = drop([{**r, "mentioned": str(int((r["call_id"], r["brand"]) in first))} for r in rows])
        same, _ = drop(rows, keep=np.all([np.isfinite(x) for x in v], 0))
        out[f"first_{n}_names"] = {**d, "same_brands_with_all_names": same}
    # 3. the questions-only figure, brands drawn again
    o, X = S.values(ci, OLD, T.score), np.stack([ci[m] for m in NEW], 1)
    nw = S.values(ci, NEW, T.score)
    ok = np.all([np.isfinite(x) for x in o + nw], 0)
    g, rng = S.G[ok], np.random.default_rng(680030)
    idx = {s: np.where(g == s)[0] for s in np.unique(g)}
    draw = {s: np.vstack([q, q[rng.integers(0, len(q), (2000, len(q)))]]) for s, q in idx.items()}      # row 0: the brands as they are
    across = lambda w: T._pairs([x[ok] for x in o] + [x[ok] for x in w], draw)[0]      # noqa: E731
    deals = []
    for _ in range(200):
        Y = X.copy()
        for s in K.SUBS:
            j = np.where(S.G == s)[0]
            for r in range(K.RUNS):
                for f in range(T.F):
                    Y[j, :, r, f] = X[j][:, rng.permutation(T.M), r, f]
        w = [S.by_category(T.score, Y[:, :, [q - 1 for q in rd]]) for rd in S.ROUNDS]
        if all(np.isfinite(x[ok]).all() for x in w):
            deals.append(across(w))
    gap = np.mean(deals, 0) - across(nw)
    out["questions_only"] = {"deals": len(deals), "mean": float(np.mean([d[0] for d in deals])), "observed": float(across(nw)[0]), "gap": float(gap[0]), "lo": float(np.percentile(gap[1:], 2.5)), "hi": float(np.percentile(gap[1:], 97.5)), "draws_of_brands": 2000, "seed": 680030}
    # 4. inclusion without brands that nobody named
    named = (inc[0] > 0) | (inc[1] > 0)
    x, _ = drop(rows, T.inclusion, 2000, named)
    out["inclusion_named_brands_only"] = {k: x[k] for k in ("brands", "across", "again")}
    (HERE / "posthoc_v0_68.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    if sys.argv[1:] != ["--released"]:
        sys.exit(__doc__)
    main()
