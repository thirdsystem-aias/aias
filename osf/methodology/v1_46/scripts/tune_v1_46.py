"""tune_v1_46.py -- how the winner was chosen, on answers that had been seen. Reads v0.75, v1.44 and v1.29 with git at fixed commits.
Writes prereg/tuning_v1_46.json. No answer of the test is opened.

The rule: among the ways that tell apart at least as many pairs of brands as the plain share, less three points, the one whose brands move least
between question sets (geometric mean over five categories, each with one vote). Ways within 5% of the best are level; of those, the one that tells
most pairs apart. The line on level ways was added after the first run (section 3 of the registration says why and what it changed).
"""
import io
import json
import re
import subprocess
import sys
import tarfile
import tempfile
from collections import defaultdict

import numpy as np
from scipy.stats import spearmanr

import config_v1_46 as K
import measures_v1_46 as M

C129RAW = "osf/methodology/v1_29/data/v129_raw.jsonl"
NEW, OLD = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"], ["claude-opus-4-5", "gpt-4o", "gemini-2.5-flash-lite"]
CONS = ["v0.20", "v0.21", "v0.23"]
NAMES = {"v0.20": "Skincare", "v0.21": "Makeup", "v0.23": "Premium spirits", "HOT": "Hotels", "INS": "Car insurance"}


def show(c, p):
    return subprocess.run(["git", "-C", str(K.ROOT), "show", f"{c}:{p}"], capture_output=True, check=True).stdout


def reader():
    """v0.75's reader and brands, unchanged, at its commit."""
    tmp = tempfile.mkdtemp(prefix="v146_")
    tarfile.open(fileobj=io.BytesIO(subprocess.run(["git", "-C", str(K.ROOT), "archive", K.C075, "osf/v75/scripts", "osf/v75/prereg", "osf/v45/scripts"], capture_output=True, check=True).stdout)).extractall(tmp, filter="data")
    sys.dont_write_bytecode = True
    sys.path.insert(0, tmp + "/osf/v75/scripts")
    import score_v0_75 as S
    return S


def items(text):
    """A rough count of all names an answer lists, listed brand or not: rows of a table, marked lines in bold, or else bold words."""
    ls = text.splitlines()
    rows = [x for x in ls if x.count("|") >= 2 and not re.fullmatch(r"[\s|:\-]+", x)]
    if len(rows) >= 4:
        return len(rows) - 1
    marked = [x for x in ls if re.match(r"\s*(?:#{2,4}\s*)?(?:[-*\u2022]|\d+[.)])\s*\*\*", x)]
    return len(marked) if len(marked) >= 2 else max(1, len(set(re.findall(r"\*\*(.+?)\*\*", text))))


def main():
    S = reader()
    pats, units = S.patterns(), defaultdict(list)
    for b in S.read(S.K.PREREG / "brands_v0_75.csv"):
        if b["judged"] == "1":
            units[b["category"]].append(b["unit"])
    got, length = defaultdict(lambda: defaultdict(list)), defaultdict(list)
    for study, c, p in (("v0.75", K.C075, "osf/v75/data/v75_raw.jsonl"), ("v1.29", K.C129, C129RAW), ("v1.44", K.C144, "osf/methodology/v1_44/data/v144_raw.jsonl")):
        for r in map(json.loads, filter(str.strip, show(c, p).decode("utf-8").splitlines())):
            cat, s = r["substrate"], r.get("arm") or r["frame_id"]
            if cat not in units or s == "C0" or r.get("status") != "ok" or r["condition"] != "S0" or not (r.get("text") or "").strip():
                continue
            t, at = S.bare(r["text"]), {}
            for u, rx in pats[cat]:
                m = rx.search(t) if u in units[cat] else None
                if m:
                    at[u] = min(at.get(u, 10 ** 9), m.start())
            got[(study, cat, s)][(r["probe_id"], r["model_requested"])].append(sorted(at, key=lambda u: (at[u], u)))
            length[(study, cat, s)].append((items(r["text"]), len(at)))

    def tab(cat, ais, *keys):
        cells = {k: v for x in keys for k, v in got[(x[0], cat, x[1])].items() if k[1] in ais}
        qs = sorted({q for q, _ in cells})
        return M.table([[cells[(q, m)] for m in ais] for q in qs], units[cat])

    def one(cat, a, b, ais=NEW):
        T = [tab(cat, ais, *a), tab(cat, ais, *b)]
        out = {}
        for f in (K.FLOOR, 0.0, 0.10):
            keep = M.kept(T, f)
            out[str(f)] = {"brands": int(keep.sum()), "move": {k: M.move(T, k, keep) for k in K.MEASURES}, "separates": {k: M.separates(T, k, keep) for k in K.MEASURES},
                           "same_order": {k: float(spearmanr(*[M.value(t, k)[keep] for t in T])[0]) for k in K.MEASURES}}
        return out
    bank, six, others = [("v0.75", "bank")], [("v0.75", "six")], [("v1.29", "P0"), ("v1.29", "P1")]
    C = {"36 against 28 by others": {c: one(c, bank, others) for c in CONS}, "36 against the six in use": {c: one(c, bank, six) for c in NAMES},
         "24 against the six, older AIs": {c: one(c, [("v1.44", "bank")], [("v1.44", "six")], OLD) for c in CONS},
         "24 against the six, newest AIs (not in the choice)": {c: one(c, [("v1.44", "bank")], [("v1.44", "six")]) for c in CONS}}

    def over(which, f=str(K.FLOOR), without=None):
        cats = [c for c in NAMES if c != without and any(c in C[w] for w in which)]
        mean = lambda g: float(np.mean([np.mean([g(C[w][c][f]) for w in which if c in C[w]]) for c in cats]))      # noqa: E731
        return {k: {"move_against_plain_share": float(np.exp(mean(lambda r: np.log(r["move"][k] / r["move"]["share"])))), "separates": mean(lambda r: r["separates"][k]), "same_order": mean(lambda r: r["same_order"][k])} for k in K.MEASURES}

    def winner(t, level=0.05):
        ok = [k for k in K.MEASURES if t[k]["separates"] >= t["share"]["separates"] - K.SEPARATION_LOSS]
        best = min(t[k]["move_against_plain_share"] for k in ok)
        return max([k for k in ok if t[k]["move_against_plain_share"] <= best * (1 + level)], key=lambda k: t[k]["separates"])
    choice = list(C)[:3]
    main_ = over(choice)

    def by_all_names(cat, a, b):
        """Rough: the plain share divided by all names an answer lists, listed brand or not, beside the share of mentions. Brands from 5%."""
        T = [tab(cat, NEW, *x) for x in (a, b)]
        keep, d = M.kept(T), [float(np.mean([n for x in ks for n, _ in length[(x[0], cat, x[1])]])) for ks in (a, b)]
        v = np.array([M.value(t, "share")[keep] / x for t, x in zip(T, d)])
        return {"by_all_names": float(np.sqrt(((v[0] - v[1]) ** 2).mean() / 2) / v.mean(0).std(ddof=1)), "share": M.move(T, "share", keep), "mentions": M.move(T, "mentions", keep)}
    rough = {**{f"{NAMES[c]}, 36 against 28": by_all_names(c, bank, others) for c in CONS}, **{f"{NAMES[c]}, 36 against six": by_all_names(c, bank, six) for c in NAMES}}
    out = {"choice": main_, "winner": winner(main_), "winner_without_the_line_on_level_ways": winner(main_, 0), "winner_if": {**{f"without {NAMES[c]}": winner(over(choice, without=c)) for c in NAMES}, **{f"only {w}": winner(over([w])) for w in C}, "every brand named": winner(over(choice, "0.0")), "brands from 10%": winner(over(choice, "0.1"))},
           "by_comparison": {w: over([w]) for w in C}, "mentions_by_category": {NAMES[c]: float(np.exp(np.mean([np.log(C[w][c]["0.05"]["move"]["mentions"] / C[w][c]["0.05"]["move"]["share"]) for w in choice if c in C[w]]))) for c in NAMES},
           "names_an_answer": {" ".join((s, NAMES[c], a)): {"all_names_rough": round(float(np.mean([x for x, _ in v])), 1), "listed_brands": round(float(np.mean([y for _, y in v])), 1)} for (s, c, a), v in sorted(length.items())}, "divided_by_all_names": rough, "cells": C}
    (K.PREREG / "tuning_v1_46.json").write_text(json.dumps(out, indent=1) + "\n")
    for k, r in main_.items():
        print(f"{K.LABELS[k]:26s} move x{r['move_against_plain_share']:.3f}  separates {r['separates']:.3f}  same order {r['same_order']:.3f}")
    print(out["winner"], out["winner_without_the_line_on_level_ways"], out["winner_if"], out["mentions_by_category"], out["names_an_answer"], rough, sep="\n")


if __name__ == "__main__":
    main()
