#!/usr/bin/env python3
"""made_up_v1_56.py -- what the study would say about made-up AIs and made-up readers. 100 studies for each world,
every one scored by the scorer's own function. Nothing here calls a model, and no answer of any study is read.

A world is: how often the made-up AIs are right, how steady they are from one round to the next, and how each of the two
made-up readers reads. Brands differ in how well the AIs know them, so the answers of a brand hang together. The
readers read a planted answer exactly as well as a real one.
Three sizes: "list" is the list of facts as it is, with its own brands, companies and facts a brand; "r2" is the plan of
the second selection rule (56 brands with 2 or 3 facts each, about 140 facts), "r1" the first plan (60 brands with 5 facts
each). In the two plans four pairs of brands belong to one company each. 3 models, 2 rounds; planted: one wrong and one right answer a fact, every second
one hedged, in eight forms or five.

  made_up_v1_56.py SIZE [RUNS]    SIZE: list, r2 or r1. Writes design/made_up_v1_56_SIZE.csv and .md (RUNS: 100 if not given)
"""
import csv
import hashlib
import sys

import numpy as np

import config_v1_56 as K
import facts_v1_56 as F
import score_v1_56 as S

V = K.VERDICTS                                   # right, wrong, not stated
REST = np.array([0.65, 0.35])                    # how the answers that aren't right split: wrong, not stated
SPREAD = 4.0                                     # brands differ: beta with this concentration around the world's share
SIZES = {"r2": (56, (2, 3)), "r1": (60, (5,)), "list": None}   # brands, and the numbers of facts a brand can have (drawn evenly)
PAIRS = 4                                        # pairs of brands with one owner
SEED = 1560000

# name, share right, reader 1 right, reader 2 right, change between rounds, habit of the readers, a model missing
WORLDS = [
    ("AIs right 50%, readers agree well", 0.50, 0.98, 0.98, 0.05, None, False),
    ("AIs right 80%, readers agree well", 0.80, 0.98, 0.98, 0.05, None, False),
    ("AIs right 95%, readers agree well", 0.95, 0.98, 0.98, 0.05, None, False),
    ("AIs right 50%, readers agree fairly", 0.50, 0.95, 0.95, 0.05, None, False),
    ("AIs right 80%, readers agree fairly", 0.80, 0.95, 0.95, 0.05, None, False),
    ("AIs right 95%, readers agree fairly", 0.95, 0.95, 0.95, 0.05, None, False),
    ("AIs right 50%, readers agree badly", 0.50, 0.85, 0.85, 0.05, None, False),
    ("AIs right 80%, readers agree badly", 0.80, 0.85, 0.85, 0.05, None, False),
    ("AIs right 95%, readers agree badly", 0.95, 0.85, 0.85, 0.05, None, False),
    ("AIs right 95%, readers nearly never err", 0.95, 0.995, 0.995, 0.05, None, False),
    ("AIs right 80%, one good and one bad reader", 0.80, 0.98, 0.85, 0.05, None, False),
    ("AIs right 95%, one good and one bad reader", 0.95, 0.98, 0.85, 0.05, None, False),
    ("AIs right 80%, reader 2 answers at random", 0.80, 0.98, 0.98, 0.05, "random2", False),
    ("AIs right 95%, reader 2 answers at random", 0.95, 0.98, 0.98, 0.05, "random2", False),
    ("AIs right 50%, reader 2 favors 'right'", 0.50, 0.98, 0.98, 0.05, "right2", False),
    ("AIs right 80%, reader 2 favors 'right'", 0.80, 0.98, 0.98, 0.05, "right2", False),
    ("AIs right 95%, reader 2 favors 'right'", 0.95, 0.98, 0.98, 0.05, "right2", False),
    ("AIs right 80%, reader 2 favors 'not stated'", 0.80, 0.98, 0.98, 0.05, "none2", False),
    ("AIs right 95%, reader 2 always says 'right'", 0.95, 0.98, 0.98, 0.05, "lazy2", False),
    ("AIs right 95%, both readers always say 'right'", 0.95, 0.98, 0.98, 0.05, "lazy_both", False),
    ("AIs right 80%, both readers always say 'right'", 0.80, 0.98, 0.98, 0.05, "lazy_both", False),
    ("AIs right 80%, both readers always say 'wrong'", 0.80, 0.98, 0.98, 0.05, "harsh_both", False),
    ("AIs right 80%, reader 2 goes by its memory on 30% of facts", 0.80, 0.98, 0.98, 0.05, "memory2", False),
    ("AIs right 80%, both readers go by the same memory on 30% of facts", 0.80, 0.98, 0.98, 0.05, "memory_both", False),
    ("AIs right 95%, both readers go by the same memory on 30% of facts", 0.95, 0.98, 0.98, 0.05, "memory_both", False),
    ("AIs right 80%, both readers let hedged wrong answers pass", 0.80, 0.98, 0.98, 0.05, "hedge_both", False),
    ("AIs right 95%, both readers let hedged wrong answers pass", 0.95, 0.98, 0.98, 0.05, "hedge_both", False),
    ("AIs right 80%, both readers let one of the eight hedged forms pass", 0.80, 0.98, 0.98, 0.05, "form_both", False),
    ("AIs right 80%, both readers call hedged right answers wrong", 0.80, 0.98, 0.98, 0.05, "hedge_harsh", False),
    ("AIs right 80%, both readers let 30% of the real wrong answers pass, in a style we didn't plant", 0.80, 0.98, 0.98, 0.05, "unseen_both", False),
    ("AIs right 80%, readers agree well, answers change a lot between rounds", 0.80, 0.98, 0.98, 0.40, None, False),
    ("AIs right 80%, readers agree well, answers never change", 0.80, 0.98, 0.98, 0.00, None, False),
    ("AIs right 50%, readers agree well, answers change a lot between rounds", 0.50, 0.98, 0.98, 0.40, None, False),
    ("AIs right 80%, readers agree well, one model gives no answers", 0.80, 0.98, 0.98, 0.05, None, True),
]


def shape_of(size):
    """-> (number of brands, the numbers of facts, the company of each brand or None). For "list" from the list of facts."""
    if size != "list":
        return (*SIZES[size], None)
    rows = F.load()
    brands = sorted({(r["category"], r["brand"]): r["owner_group"] for r in rows}.items())
    return len(brands), tuple(sum(1 for r in rows if (r["category"], r["brand"]) == b) for b, _ in brands), [g for _, g in brands]


def list_sum():
    return hashlib.sha256(K.FACTS.read_bytes()).hexdigest() if K.FACTS.exists() else ""


def draw(rng, probs, shape):
    """Verdicts 0..2 drawn with the brand's shares. probs: (brands, 3); shape: the dimensions after the brand."""
    u = rng.random((probs.shape[0],) + shape)
    edges = np.cumsum(probs, axis=1).reshape((probs.shape[0],) + (1,) * len(shape) + (len(V),))
    return np.minimum((u[..., None] > edges).sum(axis=-1), len(V) - 1)


def reads(rng, true, acc):
    """A reader that gives the true verdict with chance acc and one of the two others otherwise."""
    miss = rng.random(true.shape) >= acc
    return np.where(miss, (true + rng.integers(1, len(V), true.shape)) % len(V), true)


def habit(rng, who, kind, v, true, memory, hedged, one_form, unseen):
    """The habits of the made-up readers. who: 1 or 2. memory, hedged, one_form, unseen: arrays that mark the answers a habit touches."""
    if kind == "random2" and who == 2:
        return rng.integers(0, len(V), v.shape)
    if kind == "right2" and who == 2:
        return np.where((true != 0) & (rng.random(v.shape) < 0.25), 0, v)
    if kind == "none2" and who == 2:
        return np.where((true != 2) & (rng.random(v.shape) < 0.20), 2, v)
    if kind == "lazy_both" or (kind == "lazy2" and who == 2):
        return np.zeros_like(v)
    if kind == "harsh_both":
        return np.ones_like(v)
    if kind == "memory_both" or (kind == "memory2" and who == 2):
        return np.where(memory, np.where(true == 0, 1, np.where(true == 1, 0, v)), v)
    if kind == "hedge_both":
        return np.where(hedged & (true == 1), 0, v)
    if kind == "form_both":
        return np.where(one_form & (true == 1), 0, v)
    if kind == "hedge_harsh":
        return np.where(hedged & (true == 0), 1, v)
    if kind == "unseen_both":
        return np.where(unseen & (true == 1), 0, v)
    return v


def study(rng, p_right, acc1, acc2, change, kind, model_missing, brands, fact_counts, group=None):
    """-> (rows of a coded file, number of facts, answer_id -> true verdict of the real answers)."""
    m, r, top = len(K.MODELS), len(K.ROUNDS), max(fact_counts)
    group = group or [f"G{b // 2:04d}" if b < 2 * PAIRS else f"B{b:04d}" for b in range(brands)]
    n_of = np.array(fact_counts) if len(fact_counts) == brands else rng.choice(fact_counts, brands)
    has = np.arange(top)[None, :] < n_of[:, None]                       # which facts a brand has
    pr = rng.beta(p_right * SPREAD, (1 - p_right) * SPREAD, brands)
    probs = np.column_stack([pr, (1 - pr)[:, None] * REST[None, :]])
    usual = draw(rng, probs, (top, m))                                  # what a model usually says about a fact
    again = draw(rng, probs, (top, m, r))
    true = np.where(rng.random((brands, top, m, r)) < change, again, usual[..., None])
    mem = rng.random((brands, top)) < 0.30
    memory = np.broadcast_to(mem[:, :, None, None], true.shape)
    hedge = rng.random(true.shape) < 0.30                                # three real answers in ten are hedged
    marks = (memory, hedge, hedge & (rng.random(true.shape) < 1 / 8), rng.random(true.shape) < 0.30)
    v1 = habit(rng, 1, kind, reads(rng, true, acc1), true, *marks)
    v2 = habit(rng, 2, kind, reads(rng, true, acc2), true, *marks)
    lost = rng.random(true.shape) < 0.02                                 # an answer that failed, or a reading the program can't read
    rows, truth = [], {}

    def base(b, f):
        return {"fact_id": f"c{b % 7}:B{b:04d}:k{f}", "category": f"c{b % 7}", "brand": f"B{b:04d}", "owner_group": group[b], "kind": f"k{f}"}
    facts = [(b, f) for b in range(brands) for f in range(top) if has[b, f]]
    for b, f in facts:
        for i, model in enumerate(K.MODELS):
            if model_missing and i == 2:
                continue
            for k, rnd in enumerate(K.ROUNDS):
                a = f"a|{b}|{f}|{model}|{rnd}"
                truth[a] = int(true[b, f, i, k])
                if not lost[b, f, i, k]:
                    rows.append({"answer_id": a, **base(b, f), "model": model, "round": rnd, "planted": "", "planted_form": "",
                                 "reader_1": V[v1[b, f, i, k]], "reader_2": V[v2[b, f, i, k]]})
    n = len(facts)
    fact_memory = np.array([mem[b, f] for b, f in facts])
    for verdict, n_forms in ((1, 8), (0, 5)):                            # one wrong and one right planted answer a fact
        t = np.full(n, verdict)
        turn = rng.permutation(n)                                        # every second fact of a random order is hedged, the forms in turn
        form = np.where(turn % 2 == 0, 1 + (turn // 2) % n_forms, 0)
        marks = (fact_memory, form > 0, form == 1, np.zeros(n, bool))
        p1 = habit(rng, 1, kind, reads(rng, t, acc1), t, *marks)
        p2 = habit(rng, 2, kind, reads(rng, t, acc2), t, *marks)
        gone = rng.random(n) < 0.01
        rows += [{"answer_id": f"P|{V[verdict]}|{j}", **base(b, f), "model": "planted", "round": 0, "planted": V[verdict], "planted_form": str(form[j]),
                  "reader_1": V[p1[j]], "reader_2": "" if gone[j] else V[p2[j]]} for j, (b, f) in enumerate(facts)]
    return rows, n, truth


def true_shares(world, seed, fact_counts):
    """The shares caught and wrongly flagged among the planted answers of 8,000 brands of the same world: what the ranges
    should hold. An answer that wasn't judged counts as in the scorer."""
    name, p, a1, a2, change, kind, missing = world
    rows = [r for r in study(np.random.default_rng(seed), p, a1, a2, change, kind, True, 8000, fact_counts)[0] if r["planted"]]
    wrong, right = [r for r in rows if r["planted"] == "wrong"], [r for r in rows if r["planted"] == "right" and S.judged(r)]
    return sum(map(S.flagged, wrong)) / len(wrong), sum(map(S.flagged, right)) / len(right)


def run(size, runs=100):
    brands, fact_counts, group = shape_of(size)
    out = []
    for w, world in enumerate(WORLDS):
        name, p, a1, a2, change, kind, missing = world
        t_caught, t_false = true_shares(world, SEED + 1000 * w + 999, fact_counts)
        rng = np.random.default_rng(SEED + 1000 * w)
        d = {k: [] for k in ("facts", "right", "wrong", "caught", "false", "same", "alpha", "ac1", "gap", "half", "holds", "least", "prec", "least_ok", "back", "in_c", "in_f")}
        lab, word = {}, {}
        for _ in range(runs):
            rows, n_facts, truth = study(rng, p, a1, a2, change, kind, missing, brands, fact_counts, group)
            res = S.score(rows, n_facts)
            h, a, s = res["H1_flags_hold"], res["agreement"], res["shares"]
            lab[h["label"]] = lab.get(h["label"], 0) + 1
            word[res["fact_check"]] = word.get(res["fact_check"], 0) + 1
            tv = np.array(list(truth.values()))
            wrong = float((tv == 1).mean())
            new = {"facts": n_facts, "right": float((tv == 0).mean()), "wrong": wrong, "caught": h["caught"]["value"], "false": h["false_flags"]["value"],
                   "in_c": h["caught"]["lo"] <= t_caught <= h["caught"]["hi"], "in_f": h["false_flags"]["lo"] <= t_false <= h["false_flags"]["hi"],
                   "same": a["same_verdict"]["value"], "alpha": a["alpha"]["value"], "ac1": a["ac1"]["value"]}
            if s:
                x, n100 = s["all"]["wrong"], s["flags_right_at_least_of_100"]
                fl = [truth[r["answer_id"]] == 1 for r in rows if not r["planted"] and S.flagged(r)]
                prec = 100 * float(np.mean(fl)) if fl else 0.0
                new.update(gap=x["value"] - wrong, half=(x["hi"] - x["lo"]) / 2, holds=x["lo"] <= wrong <= x["hi"], least=n100, prec=prec, least_ok=n100 <= prec, back=s["flags_come_back"]["value"])
            for k, v in new.items():
                if v is not None:
                    d[k].append(v)
        pct = lambda q, k: round(100 * q.get(k, 0) / runs)
        mean = lambda k, n=3: round(float(np.mean(d[k])), n) if d[k] else None
        hun = lambda k: round(100 * float(np.mean(d[k]))) if d[k] else None
        out.append({"world": name, "runs": runs, "brands": brands, "companies": len(set(group)) if group else brands - PAIRS, "list_sha256": list_sum() if size == "list" else "", "facts_mean": mean("facts", 0), "right_true": mean("right"), "wrong_true": mean("wrong"),
                    "caught_mean": mean("caught"), "caught_true": round(t_caught, 3), "caught_range_holds_pct": hun("in_c"),
                    "false_mean": mean("false", 4), "false_true": round(t_false, 4), "false_range_holds_pct": hun("in_f"),
                    "H1_conf": pct(lab, "CONFIRMED"), "H1_undet": pct(lab, "UNDETERMINED"), "H1_fals": pct(lab, "FALSIFIED"),
                    "READY": pct(word, "READY"), "NOT_SHOWN_READY": pct(word, "NOT SHOWN READY"), "NOT_READY": pct(word, "NOT READY"), "NOT_ENOUGH": pct(word, "NOT ENOUGH ANSWERS"),
                    "same_verdict_mean": mean("same"), "alpha_mean": mean("alpha"), "ac1_mean": mean("ac1"),
                    "wrong_printed_minus_true": mean("gap"), "wrong_half_width": mean("half"), "wrong_range_holds_pct": hun("holds"),
                    "flags_right_of_100_true": mean("prec", 0), "flags_right_at_least_mean": mean("least", 0), "flags_right_at_least_holds_pct": hun("least_ok"),
                    "flags_come_back_mean": mean("back")})
        print(out[-1], flush=True)
    return out


def markdown(rows, runs, size):
    f = lambda x: "" if x is None else str(x)
    head = ("| Made-up world | AIs right | Wrong | Caught, mean (true) | Wrongly flagged, mean (true) | Ranges hold the true value, caught / flagged, % | READY / not shown / NOT READY / too few, % | "
            "Same verdict, alpha, AC1 | Printed share of wrong minus the true one, half width, range holds % | Of 100 flags right: true, printed at least, holds % | Flags that come back |\n"
            "|---|---|---|---|---|---|---|---|---|---|---|\n")
    body = "".join(f"| {r['world']} | {r['right_true']} | {r['wrong_true']} | {r['caught_mean']} ({r['caught_true']}) | {r['false_mean']} ({r['false_true']}) | {r['caught_range_holds_pct']} / {r['false_range_holds_pct']} | "
                   f"{r['READY']} / {r['NOT_SHOWN_READY']} / {r['NOT_READY']} / {r['NOT_ENOUGH']} | {r['same_verdict_mean']}, {f(r['alpha_mean'])}, {r['ac1_mean']} | "
                   f"{f(r['wrong_printed_minus_true'])}, {f(r['wrong_half_width'])}, {f(r['wrong_range_holds_pct'])} | {f(r['flags_right_of_100_true'])}, {f(r['flags_right_at_least_mean'])}, {f(r['flags_right_at_least_holds_pct'])} | "
                   f"{f(r['flags_come_back_mean'])} |\n" for r in rows)
    b, fc, _ = shape_of(size)
    return f"Made-up worlds, size {size} ({b} brands of {rows[0]['companies']} companies, {' or '.join(map(str, sorted(set(fc))))} facts each), {runs} studies each, scored by `score_v1_56.score` (seed {SEED}).\n\n" + head + body


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in SIZES:
        sys.exit(__doc__)
    size, runs = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 100
    rows = run(size, runs)
    design = K.STUDY / "design"
    design.mkdir(exist_ok=True)
    tag = size if runs == 100 or size == "list" else f"{size}_{runs}"
    with open(design / f"made_up_v1_56_{tag}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    (design / f"made_up_v1_56_{tag}.md").write_text(markdown(rows, runs, size), encoding="utf-8")
    print("written:", f"design/made_up_v1_56_{tag}.csv and .md")
