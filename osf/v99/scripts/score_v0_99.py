#!/usr/bin/env python3
"""score_v0_99.py -- reads which brands an answer names (read_v0_99.py), then applies rules_v0_99.py. No model and no person codes an answer.
--served   which model answered, by model
--others   the lines that no accepted spelling opens, in the order of the alphabet and without counts, to look for a missed spelling
--run      (only with the anchor of the lock) data/v99_verdicts.json, data/v99_coded.csv, data/brands_result_v0_99.csv and data/outcome_v0_99.md, once"""
import csv
import json
import sys
from collections import Counter

import numpy as np

import acquire_v0_99 as AQ
import build_v0_99 as B
import config_v0_99 as K
import lock_v0_99 as LK
import read_v0_99 as RD
import rules_v0_99 as R


def answers():
    """The one good answer of each call."""
    out = {}
    if AQ.RAW_PATH.exists():
        for x in AQ.RAW_PATH.read_text(encoding="utf-8").splitlines():
            r = json.loads(x)
            if r["status"] == "ok" and r["text"].strip() and AQ.served_ok(r):
                out.setdefault(r["call_id"], r)
    return out


def questions():
    return [json.loads(x) for x in (K.PREREG / "probes_v0_99.jsonl").read_text(encoding="utf-8").splitlines()]


def coded(raw=None):
    raw, rows = answers() if raw is None else raw, []
    for p in sorted(questions(), key=lambda p: p["probe_id"]):
        for m in K.MODELS:
            r = raw.get(AQ.call_id(p["substrate"], p["phase"], p["probe_id"], m, "S0", 1))
            rows.append({"category": p["substrate"], "set": p["frame_id"], "number": int(p["probe_id"].rsplit("-", 1)[1]), "ref": p["ref"], "model": m, "answered": int(r is not None), "names": "; ".join(RD.names(r["text"], p["substrate"])) if r else ""})
    return rows


def old():
    """v0.80's answers, read again by this study's reader from the lines that v0.80 kept."""
    out = []
    for r in B.rows("inputs/v80_coded.csv"):
        out.append({"category": r["category"], "set": r["set"], "number": int(r["question"].rsplit("-", 1)[1]), "ref": r["question"], "model": r["model"], "answered": 1, "names": "; ".join(RD.names(r["lines"].replace("|", "\n") + "\n\n", r["category"]))})
    return out


def brands():
    """v0.80's 24 brands a category -> {category: {brand: one of its three most named?}}"""
    out = {}
    for r in sorted(B.rows("brands_v0_99.csv"), key=lambda r: (r["category"], RD.key(r["brand"]), r["brand"])):
        out.setdefault(r["category"], {})[r["brand"]] = r["top_three"] == "1"
    return out


def shoppers(rows, category):
    """The 24 brands named most in the answers to the 48 searches; of equals, the first in the alphabet."""
    ok = Counter(r["number"] for r in rows if r["category"] == category and r["set"] == "people" and r["answered"])
    n = Counter(b for r in rows if r["category"] == category and r["set"] == "people" and ok[r["number"]] == len(K.MODELS) for b in r["names"].split("; ") if b)
    return sorted(n, key=lambda b: (-n[b], RD.key(b), b))[:K.N_BRANDS]


def both_lists(rows, first, cats):
    """Section 2.3: v0.80's 24 and the shoppers' 24, each brand once, in the order of the alphabet."""
    return {c: sorted({*first[c], *shoppers(rows, c)}, key=lambda b: (RD.key(b), b)) for c in cats}


def cube(rows, category, kind, listed, models=None):
    """-> brand x question, the numbers of the questions. A question counts if all three models answered it."""
    ms = models or K.MODELS
    got = {}
    for r in rows:
        if r["category"] == category and r["set"] == kind and r["answered"]:
            got.setdefault(r["number"], {})[r["model"]] = set(r["names"].split("; "))
    ns = [n for n in sorted(got) if all(m in got[n] for m in K.MODELS)]
    return np.array([[np.mean([b in got[n][m] for m in ms]) for n in ns] for b in listed]).reshape(len(listed), len(ns)), ns


def pick(X, ns, want):
    return X[:, [ns.index(n) for n in want]]


def sets(rows, listed, cats, models=None):
    S = {}
    for c in cats:
        P, p = cube(rows, c, "people", listed[c], models)
        T, t = cube(rows, c, "twins", listed[c], models)
        both = [n for n in t if n in p]
        S[c] = {"people": P, "matched": pick(P, p, both), "twins": pick(T, t, both), "ours": cube(rows, c, "ours", listed[c], models)[0]}
    return S


def usable(rows):
    """The categories in which every model answered 90% of the main questions."""
    n, a = Counter(), Counter()
    for r in rows:
        if r["set"] in ("people", "twins", "ours"):
            n[r["category"], r["model"]] += 1
            a[r["category"], r["model"]] += r["answered"]
    return [c for c in K.CATEGORIES if all(a[c, m] >= K.MIN_ANSWERED * n[c, m] for m in K.MODELS)]


def deal(S, cats, rng, times=200):
    """What chance alone leaves: people's questions and ours are mixed and dealt into two sets of the same sizes, again and again."""
    O, T = [], []
    for _ in range(times):
        o, t = [], []
        for c in cats:
            A = np.concatenate([S[c]["people"], S[c]["ours"]], 1)
            i = rng.permutation(A.shape[1])
            k = S[c]["people"].shape[1]
            x, y = A[:, i[:k]].mean(1), A[:, i[k:]].mean(1)
            o.append(R.order(x, y))
            t.append(R.move(x, y))
        O.append(np.mean(o))
        T.append(np.mean(t))
    return {"order": float(np.mean(O)), "move": float(np.mean(T))}


def margin(S, cats, rng, times=200):
    """v0.75's widened margin between people's words and ours: the share of brands inside it, and the share when the brands of our list are shuffled."""
    def held(x, y, a, b):
        p = (x * a + y * b) / (a + b)
        i = (p > 1e-9) & (p < 1 - 1e-9)
        return (np.abs(x - y) <= 1.959964 * np.sqrt(p * (1 - p) * (K.KAPPA * (1 / a + 1 / b) + 2 * K.STYLE)) + 1e-9)[i]
    L = [(S[c]["people"].mean(1), S[c]["ours"].mean(1), S[c]["people"].shape[1], S[c]["ours"].shape[1]) for c in cats]
    share = lambda v: float(v.mean()) if len(v) else 1.0      # noqa: E731
    return {"held": share(np.concatenate([held(*q) for q in L])), "held_when_shuffled": float(np.mean([share(np.concatenate([held(x, rng.permutation(y), a, b) for x, y, a, b in L])) for _ in range(times)]))}


def halves(rows, listed, cats):
    """The three categories with 100 searches: the first 50 of the draw against the other 50."""
    out = {}
    for c in [c for c in K.EXTRA if c in cats]:
        A, B_ = cube(rows, c, "people", listed[c]), cube(rows, c, "more", listed[c])
        X, n = np.concatenate([A[0], B_[0]], 1), A[1] + B_[1]
        if len(n) < 0.9 * (K.N_PEOPLE + K.N_MORE):
            continue
        a, b = (X[:, [i for i, k in enumerate(n) if (k <= 50) == first]] for first in (True, False))
        x, y, z = a.mean(1), b.mean(1), X.mean(1)
        ok = np.abs(x - y) <= 1.959964 * np.sqrt(a.var(1, ddof=1) / a.shape[1] + b.var(1, ddof=1) / b.shape[1]) + 1e-9
        i = [k for k in range(len(z)) if z[k] >= K.FLOOR - 1e-9]
        far = [abs(z[g] - z[h]) > 1.959964 * np.sqrt((X[g] - X[h]).var(ddof=1) / X.shape[1]) for g in i for h in i if h < g]
        out[c] = {"order": R.order(x, y), "move": R.move(x, y), "inside_the_range": float(ok[(x + y) > 0].mean()), "pairs_told_apart": float(np.mean(far)) if far else None}
    return out


def alike(rows, a, b, listed):
    """Of all listed brands that either of two answers names, the share that both name; same model, same need."""
    names = lambda r: {x for x in r["names"].split("; ") if x in listed.get(r["category"], ())}      # noqa: E731
    A = {(r["category"], r["number"], r["model"]): names(r) for r in rows if r["set"] == a and r["answered"]}
    v = [len(A[k] & q) / len(A[k] | q) for r in rows if r["set"] == b and r["answered"] for k in [(r["category"], r["number"], r["model"])] for q in [names(r)] if k in A and A[k] | q]
    return float(np.mean(v)) if v else None


def same_day(rows, before, listed, cats):
    """Our 24 questions now against the same 24 in v0.80: the typical move."""
    out = []
    for c in cats:
        X, n = cube(rows, c, "ours", listed[c])
        ref = {r["number"]: r["ref"] for r in rows if r["category"] == c and r["set"] == "ours"}
        O = {}
        for s in K.OURS:
            Y, k = cube(before, c, s, listed[c])
            O.update({f"{c}-{s}-{j:02d}": Y[:, i] for i, j in enumerate(k)})
        i = [j for j, q in enumerate(n) if ref[q] in O]
        out.append(R.move(X[:, i].mean(1), np.stack([O[ref[n[j]]] for j in i], 1).mean(1)))
    return float(np.mean(out))


TEXT = {
 "YES": "In these categories, the brands that three AI models name for our 24 questions come in roughly the same order as for the words that shoppers typed into Amazon's search box, and the typical brand's share moves by 15 points or less.",
 "NO": "In these categories, our 24 questions don't stand in for the words that shoppers typed into Amazon's search box:",
 "CAN'T TELL": "The study can't say whether our 24 questions stand in for the words that shoppers typed into Amazon's search box.",
 "fault": "The study can't answer the question: too few categories have enough answers from all three models."}
WHY = {"order": "the order of the brands isn't close enough.", "move": "the shares of the brands are too far apart.", "both": "the order of the brands isn't close enough, and their shares are too far apart."}
KIND = {
 "KIND": "Here, what is asked for moves the brands more than whether a shopper or an AI words it.",
 "WRITER": "Here, whether a shopper or an AI words the need moves the brands more than what is asked for.",
 "CAN'T TELL": "Whether what is asked for, or who words it, moves the brands more can't be told."}
WRITERS = {"grid": "the grid of needs, budgets and buyers", "claude": "Claude", "openai": "an OpenAI model", "google": "a Google model"}
NEAR = {"claim": "Of v0.80's four question sets, the one by {w} comes closest to the words of Amazon's shoppers.", "none": "Which of v0.80's four question sets comes closest to the words of Amazon's shoppers can't be told.",
        "moved": "v0.80's four question sets aren't compared, because the answers to our own questions moved too much between the two days."}
LIMIT = "The words are searches on Amazon by US shoppers, from a public file that Amazon put together, and nobody in it asked an AI. The study doesn't show what people type into an AI, that any set of questions is the true one, or that being named sells anything."


def verdicts(rows, before):
    first, cats = brands(), usable(rows)
    if len(cats) < len(K.CATEGORIES) - K.MISSING_CATEGORIES[len(K.CATEGORIES)]:
        return {"label": "CAN'T TELL", "fault": True, "categories": cats}
    listed = both_lists(rows, first, cats)
    S = sets(rows, listed, cats)
    v = {"fault": False, "categories": cats, **R.study(S)}
    P = {c: S[c]["people"] for c in cats}
    near = {s: [R.gap(P[c], cube(before, c, s, listed[c])[0]) for c in cats] for s in K.OLD_SETS}
    moved = same_day(rows, before, listed, cats)
    v["closest"] = {**R.closest(near), "gaps": {s: float(np.mean(x)) for s, x in near.items()}, "move_between_the_days": moved, "compared": moved <= K.SAME_DAY + 1e-9}
    rng = np.random.default_rng(K.SEED_SHOW)
    less = {c: {k: x[[i for i, b in enumerate(listed[c]) if not first[c].get(b)]] for k, x in S[c].items()} for c in cats}
    keep = lambda r: {k: r[k] for k in ("label", "order", "move")}      # noqa: E731
    out = lambda kind: float(np.mean([b not in first[r["category"]] for r in rows if r["set"] == kind and r["answered"] and r["category"] in cats for b in r["names"].split("; ") if b] or [0]))      # noqa: E731
    v["beside"] = {"with_v0_80_s_24_alone": keep(R.study(sets(rows, {c: list(first[c]) for c in cats}, cats))), "brands_added": {c: len(listed[c]) - len(first[c]) for c in cats}, "names_outside_v0_80_s_24": {k: out(k) for k in ("people", "ours")},
                   "chance_alone": deal(S, cats, rng), "margin_of_v0_75": margin(S, cats, rng), "without_the_three_most_named": keep(R.study(less)),
                   "without_a_model": {m: keep(R.study(sets(rows, listed, cats, [x for x in K.MODELS if x != m]))) for m in K.MODELS},
                   "one_category": {c: {"order": R.order(S[c]["people"].mean(1), S[c]["ours"].mean(1)), "move": R.move(S[c]["people"].mean(1), S[c]["ours"].mean(1)), "gap_by_kind": R.gap(S[c]["twins"], S[c]["ours"]), "gap_by_writer": R.gap(S[c]["matched"], S[c]["twins"], True)} for c in cats},
                   "same_names_search_and_sentence": alike(rows, "people", "twins", listed), "same_names_with_and_without_our_question": alike(rows, "people", "bare", listed), "halves_of_100": halves(rows, listed, cats),
                   "answers_without_a_listed_brand": {s: float(np.mean([not set(r["names"].split("; ")) & set(listed.get(r["category"], ())) for r in rows if r["set"] == s and r["answered"] and r["category"] in cats])) for s in ("people", "twins", "ours")}}
    v["brands"] = [{"category": c, "brand": b, "from_v0_80": int(b in first[c]), "top_three_in_v0_80": int(first[c].get(b, False)), **{k: round(100 * float(S[c][k].mean(1)[i]), 1) for k in ("people", "twins", "ours")}} for c in cats for i, b in enumerate(listed[c])]
    return v


def sentence(v):
    return TEXT["fault"] if v["fault"] else TEXT["NO"] + " " + WHY[v["why"]] if v["label"] == "NO" else TEXT[v["label"]]


def near_text(c):
    return NEAR["moved"] if not c["compared"] else NEAR["none"] if c["label"] == "CAN'T TELL" else NEAR["claim"].format(w=WRITERS[c["label"]])


def outcome(v):
    L = [f"**{v['label']}.** " + sentence(v), ""]
    if v["fault"]:
        return "\n".join(L + [LIMIT]) + "\n"
    two, pts = lambda x: f"{x[0]:.2f} ({x[1]:.2f} to {x[2]:.2f})", lambda x: f"{100 * x[0]:.0f} points ({100 * x[1]:.0f} to {100 * x[2]:.0f})"
    b = v["beside"]
    L += [KIND[v["kind_or_writer"]] + " " + near_text(v["closest"]), ""]
    odd = [m for m, x in b["without_a_model"].items() if x["label"] != v["label"]] + (["the three most named brands"] if b["without_the_three_most_named"]["label"] != v["label"] else []) + (["the brands that the shoppers' words added"] if b["with_v0_80_s_24_alone"]["label"] != v["label"] else [])
    L += [f"The answer changes without: {', '.join(odd)}.", ""] if odd else []
    L += ["| What | Figure |", "|---|---|", f"| Order, shoppers' words against our questions (95% interval) | {two(v['order'])} |", f"| Typical move | {pts(v['move'])} |",
          f"| The same two with chance alone | {b['chance_alone']['order']:.2f}, {100 * b['chance_alone']['move']:.0f} points |", f"| Gap by kind of question | {two(v['gap_by_kind'])} |", f"| Gap by writer | {two(v['gap_by_writer'])} |", f"| Kind less writer | {two(v['kind_less_writer'])} |",
          f"| Without the three most named brands | {two(b['without_the_three_most_named']['order'])}, {pts(b['without_the_three_most_named']['move'])} |",
          f"| With v0.80's 24 brands alone | {two(b['with_v0_80_s_24_alone']['order'])}, {pts(b['with_v0_80_s_24_alone']['move'])} |",
          f"| Names outside v0.80's 24 brands, for shoppers' words and for our questions | {100 * b['names_outside_v0_80_s_24']['people']:.0f}%, {100 * b['names_outside_v0_80_s_24']['ours']:.0f}% |",
          f"| Inside v0.75's widened margin, and with our brands shuffled | {100 * b['margin_of_v0_75']['held']:.0f}%, {100 * b['margin_of_v0_75']['held_when_shuffled']:.0f}% |", f"| Our questions, v0.80's day against this one | {100 * v['closest']['move_between_the_days']:.0f} points |", ""]
    return "\n".join(L + [LIMIT]) + "\n"


def write(p, rows):
    with p.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main(a):
    if a == ["--served"]:
        c = Counter((r["model_requested"], r["served_model"], r["status"], AQ.served_ok(r)) for r in map(json.loads, AQ.RAW_PATH.read_text(encoding="utf-8").splitlines()))
        for (m, s, st, ok), n in sorted(c.items(), key=str):
            print(f"{m}: {s} x {n}: {st}, {'as asked' if ok else 'ANOTHER MODEL' if st == 'ok' else 'no answer'}")
    elif a == ["--others"]:
        raw, seen = answers(), {}
        for p in questions():
            for m in K.MODELS:
                r = raw.get(AQ.call_id(p["substrate"], p["phase"], p["probe_id"], m, "S0", 1))
                for x in RD.others(r["text"], p["substrate"]) if r else []:
                    seen.setdefault(p["substrate"], {}).setdefault(RD.key(x), x)
        for c in K.CATEGORIES:
            print(f"[{c}]\n" + "\n".join(x for _, x in sorted(seen.get(c, {}).items())))
    elif a == ["--run"]:
        p = K.DATA / "v99_verdicts.json"
        if p.exists():
            sys.exit(f"REFUSED: {p.name} exists; it is read once")
        bad = LK.anchor_fault(LK.lock_commit())
        if bad:
            sys.exit("REFUSED: " + bad)
        p.parent.mkdir(exist_ok=True)
        rows = coded()
        v = verdicts(rows, old())
        write(K.DATA / "v99_coded.csv", rows)
        if not v["fault"]:
            write(K.DATA / "brands_result_v0_99.csv", v["brands"])
        p.write_text(json.dumps(v, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        (K.DATA / "outcome_v0_99.md").write_text(outcome(v), encoding="utf-8")
        print(outcome(v))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
