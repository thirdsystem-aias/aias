"""madeup_v1_09.py: what arithmetic alone produces, and what else moves the figures. Every answer here is made up. No real answer is read.

python3 madeup_v1_09.py arithmetic OUT.json            a draw by share on the two public lists of block A, worked out (no random number)
python3 madeup_v1_09.py runs N OUT.json                runs of a model taken as buyers: the pattern that one naming rate a brand gives
python3 madeup_v1_09.py lists N OUT.json               the same by-share AI seen through lists that leave out different brands
python3 madeup_v1_09.py worlds FILES N OUT.json [i ..]  made-up AIs on the real lists and designs. FILES: a folder made by tests/make_files_v1_09.py (seed 1)
python3 madeup_v1_09.py merge OUT.json PART.json ..     puts together the files of several "worlds" runs
python3 madeup_v1_09.py text DIR                       the tables of the registration, written from the result files in DIR
"""
import csv
import io
import json
import sys
import time
from pathlib import Path

import numpy as np

import config_v1_09 as K
import core_v1_09 as C
import inputs_v1_09 as I

SEED = 1090001


def table(text):
    return list(csv.DictReader(io.StringIO(text)))


def top_names(keys, ks):
    """For each answer (a row of keys), the brands with the k largest keys."""
    order = np.argsort(-keys, axis=1)
    return [set(order[a, :k].tolist()) for a, k in enumerate(ks)]


def group_of(sizes, named, models, questions, runs):
    """A group for core_v1_09 from made-up answers. sizes: one figure a brand; named: for each answer the set of brand numbers."""
    names = [f"brand {i:03d}" for i in range(len(sizes))]
    return {"brands": dict(zip(names, map(float, sizes))), "questions": sorted(set(questions)),
            "answers": [{"id": f"{a:05d}", "model": models[a], "question": questions[a], "run": runs[a], "named": {names[i] for i in s}} for a, s in enumerate(named)]}


# ---------------------------------------------------------------- 1. a draw by share, worked out

def arithmetic():
    out = {"note": "A draw by share on the public lists of block A. Worked out by core_v1_09.chances, no random number.", "lists": {}}
    air = [r for r in table(I.public("v40_airlines")) if r["in_registry"] == "True"]
    codes = {r["code"] for r in air}
    units = {(r["holder"] if r["holder"] in codes else r["code"]) for r in air}
    lists = {"US airlines, passenger miles": sorted((float(r["holder_share_pct"]) for r in air if r["code"] in units), reverse=True),
             "US banks, deposits": sorted((float(r["share_pct"]) for r in table(I.public("v40_banks")) if r["in_registry"] == "True"), reverse=True)}
    for label, z in lists.items():
        s = np.array(z) / sum(z)
        rows = []
        for k in (1, 2, 3, 4, 5, 6, 8):
            p = C.chances(s, [k])[0]
            rows.append({"names_an_answer": k, "largest_named_in": float(p[0]), "largest_part_of_mentions": float(p[0]) / k, "most_a_brand_can_have": 1 / k,
                         "three_part_of_mentions": float(p[:3].sum()) / k, "index_of_mentions": float(((p / k) ** 2).sum())})
        out["lists"][label] = {"brands": len(z), "largest_part_of_sales": float(s[0]), "three_part_of_sales": float(s[:3].sum()), "index_of_sales": float((s ** 2).sum()), "rows": rows}
    return out


def mean(v):
    v = [float(x) for x in v if x is not None]
    return sum(v) / len(v) if v else None


# ---------------------------------------------------------------- 2. runs of a model taken as buyers

RUN_DESIGNS = {"9 models, 3 runs each, 16 questions (the design of the November answers)": (9, 3, 16, 5),
               "3 models, 5 runs each, 4 questions (the design of the December answers)": (3, 5, 4, 4)}
RUN_CASES = {"one naming rate for each brand, and nothing else": (0.0, 0.0), "each model has tastes of its own": (1.0, 0.0),
             "each question pulls brands of its own": (0.0, 1.0), "both": (1.0, 1.0)}


def runs(N):
    R = np.random.default_rng([SEED, 2])
    ls = -np.arange(20) / 3.5                  # a made-up list of 20 brands; the largest is about 770 times the smallest
    out = {"note": f"Made-up AIs, {N} made-up studies a line. A list of 20 made-up brands. Each run of a model is taken as a buyer.", "rows": []}
    for dname, (nm, nr, nq, k) in RUN_DESIGNS.items():
        models = [f"m{m}" for m in range(nm) for r in range(nr) for q in range(nq)]
        rr = [r for m in range(nm) for r in range(nr) for q in range(nq)]
        qq = [f"q{q:02d}" for m in range(nm) for r in range(nr) for q in range(nq)]
        mi = np.array([m for m in range(nm) for r in range(nr) for q in range(nq)])
        qi = np.array([q for m in range(nm) for r in range(nr) for q in range(nq)])
        for cname, (sd_model, sd_question) in RUN_CASES.items():
            got = []
            for _ in range(N):
                taste = ls[None, :] + sd_model * R.normal(size=(nm, len(ls)))
                pull = sd_question * R.normal(size=(nq, len(ls)))
                keys = taste[mi] + pull[qi] + R.gumbel(size=(len(mi), len(ls)))
                g = group_of(np.exp(ls), top_names(keys, [k] * len(mi)), models, qq, rr)
                names = sorted(g["brands"])
                m, kc = C.tally(names, g["answers"])
                d = C.double_jeopardy(names, g["answers"], m)
                got.append(d)
            n = len(ls)
            out["rows"].append({"design": dname, "made_up_ai": cname, "runs": got[0]["runs"],
                                "reach_with_repeat": mean(d["reach_with_repeat"] for d in got), "reach_with_repeat_on_the_curve": mean(d["reach_with_repeat_on_the_curve"] for d in got),
                                "reach_explained_by_the_curve": mean(d["reach_explained_by_the_curve"] for d in got), "repeat_explained_by_the_curve": mean(d["repeat_explained_by_the_curve"] for d in got),
                                "brands_under_the_curve": mean(d["brands_under_the_curve"] / n for d in got), "brands_over_the_curve": mean(d["brands_over_the_curve"] / n for d in got), "studies": N})
    return out


# ---------------------------------------------------------------- 3. what a list leaves out

LISTS = {"the 28 largest brands": lambda size, fame: list(range(28)),
         "the 20 largest brands": lambda size, fame: list(range(20)),
         "the 8 largest brands": lambda size, fame: list(range(8)),
         "every second brand, the largest among them": lambda size, fame: list(range(0, 40, 2)),
         "the 20 largest without the market's largest brand": lambda size, fame: list(range(1, 21)),
         "brands 6 to 25: the five largest are missing": lambda size, fame: list(range(5, 25)),
         "brands 11 to 30: the ten largest are missing": lambda size, fame: list(range(10, 30)),
         "12 brands picked for their fame": lambda size, fame: sorted(np.argsort(-fame)[:12].tolist())}


def lists(N):
    R = np.random.default_rng([SEED, 3])
    nm, nq, nr, k, market = 3, 20, 10, 5, 40
    models = [f"m{m}" for m in range(nm) for q in range(nq) for r in range(nr)]
    qq = [f"q{q:02d}" for m in range(nm) for q in range(nq) for r in range(nr)]
    rr = [r for m in range(nm) for q in range(nq) for r in range(nr)]
    out = {"note": f"A made-up market of {market} brands, {len(models)} answers with {k} names each, {N} made-up studies a line. Both made-up AIs have no lean toward large or small brands of their own.", "rows": []}
    for ai in ("draws by share", "draws by fame"):
        for lname, pick in LISTS.items():
            got = []
            for _ in range(N):
                lsz = np.sort(R.normal(0, 1.3, market))[::-1]
                fame = lsz + R.normal(0, 1.0, market)
                keys = (lsz if ai == "draws by share" else fame)[None, :] + R.gumbel(size=(len(models), market))
                named = top_names(keys, [k] * len(models))
                idx = pick(np.exp(lsz), fame)
                place = {j: i for i, j in enumerate(idx)}
                inside = [{place[j] for j in s if j in place} for s in named]
                f = C.figures(group_of(np.exp(lsz[idx]), inside, models, qq, rr), False, False)
                f["cover"] = sum(len(s) for s in inside) / (k * len(models))
                f["leader_listed"] = float(0 in place)
                got.append(f)
            b = [f["best_seller"] for f in got]
            out["rows"].append({"made_up_ai": ai, "list": lname, "list_holds_of_ai_names": mean(f["cover"] for f in got), "markets_largest_is_listed": mean(f["leader_listed"] for f in got),
                                "largest_listed_part_of_list_sales": mean(x["sales_part"] for x in b), "largest_listed_part_of_listed_mentions": mean(x["part_of_mentions"] for x in b),
                                "by_share_part_of_listed_mentions": mean(x["by_share_part_of_mentions"] for x in b),
                                "largest_listed_named_in": mean(x["named_in"] for x in b), "by_share_named_in": mean(x["by_share"] for x in b), "gap_points": mean(x["gap_points"] for x in b),
                                "three_gap_points": mean(f["three_best_sellers"]["gap_points"] for f in got), "exponent": mean(f["exponent"] for f in got), "studies": N})
    return out


# ---------------------------------------------------------------- 4. made-up AIs on the real lists and designs

BASE = dict(tilt=1.0, loose=0.0, per_question=0.0, sharp=1.0, err=0.0, push=0.0, prem=0.0, world=0.0, fame=0)
WORLDS = [
    ("draws its names by share", "the baseline", {}),
    ("follows size loosely (0.7)", "no lean", dict(loose=0.7)),
    ("follows size loosely (1.1)", "no lean", dict(loose=1.1)),
    ("follows size very loosely (1.8)", "no lean", dict(loose=1.8)),
    ("draws by true share, and our size figure is off by about half or double (0.7)", "no lean", dict(err=0.7)),
    ("follows size loosely (1.1), and our size figure is off (0.7)", "no lean", dict(loose=1.1, err=0.7)),
    ("ranks brands by size and nearly always names the top of its ranking", "repeats itself", dict(sharp=4.0, per_question=0.5)),
    ("ranks brands loosely by size (1.1) and nearly always names the top of its ranking", "repeats itself", dict(loose=1.1, sharp=4.0, per_question=0.5)),
    ("ranks brands very loosely by size (1.8) and nearly always names the top of its ranking", "repeats itself", dict(loose=1.8, sharp=4.0, per_question=0.5)),
    ("every second question pulls premium brands", "no lean", dict(prem=1.0)),
    ("follows worldwide size, and our figures are US sales", "no lean", dict(world=1.0)),
    ("the list was picked by fame, the AI draws by share", "no lean", dict(fame=1)),
    ("the list was picked by fame, the AI draws by fame", "no lean", dict(fame=2)),
    ("size counts 1.3 times", "a lean to large brands", dict(tilt=1.3)),
    ("size counts 1.5 times", "a lean to large brands", dict(tilt=1.5)),
    ("size counts 1.3 times, followed loosely (1.1)", "a lean to large brands", dict(tilt=1.3, loose=1.1)),
    ("a push for the largest brand alone (twice its weight)", "a lean to large brands", dict(push=0.7)),
    ("a strong push for the largest brand (four times), size followed loosely (1.1)", "a lean to large brands", dict(push=1.4, loose=1.1)),
    ("size counts 0.7 times", "a lean to small brands", dict(tilt=0.7)),
    ("size counts half", "a lean to small brands", dict(tilt=0.5)),
    ("no regard to size", "a lean to small brands", dict(tilt=0.0, loose=1.0)),
]


def z(x):
    return (x - x.mean()) / (x.std() or 1.0)


def made_up_group(g, w, R):
    """The group's own list, size figures and design, with answers by a made-up AI. Each answer names as many listed brands as the base made-up answer did.
    In the two fame cases the market is three times the list, the list holds its most famous brands, and each answer draws two names more."""
    names = sorted(g["brands"])
    s = np.array([g["brands"][b] for b in names], float)
    ls = np.log(s / s.sum())
    B = len(names)
    ans = sorted(g["answers"], key=lambda a: a["id"])
    ks = [len(a["named"]) for a in ans]
    qs, mods = sorted({a["question"] for a in ans}), sorted({a["model"] for a in ans})
    qi, mi = np.array([qs.index(a["question"]) for a in ans]), np.array([mods.index(a["model"]) for a in ans])
    if w["fame"]:
        lm = np.concatenate([ls, R.normal(ls.min() - 1.0, 0.8, 2 * B)])
        lm = lm - np.log(np.exp(lm).sum())
        fame = lm + R.normal(0, 1.2, 3 * B)
        inlist = np.sort(np.argsort(-fame)[:B])
        u = lm if w["fame"] == 1 else fame
        ls_obs = lm[inlist]
        ks = [k + 2 for k in ks]
    else:
        lm, inlist = ls, np.arange(B)
        u = w["tilt"] * ls + (w["loose"] * R.normal(size=B) if w["loose"] else 0.0)
        if w["world"]:
            u = ls + w["world"] * (-0.4 * z(ls) + (1 - 0.16) ** 0.5 * R.normal(size=B))
        if w["push"]:
            u[np.argmax(ls)] += w["push"]
        ls_obs = ls + (w["err"] * R.normal(size=B) if w["err"] else 0.0)
    n = len(lm)
    qv = np.tile(u, (len(qs), 1))
    if w["prem"]:
        qv[0::2] += w["prem"] * (-0.5 * z(lm) + 0.75 ** 0.5 * R.normal(size=n))
    keys = qv[qi]
    if w["per_question"]:
        keys = keys + (w["per_question"] * R.normal(size=(len(mods), len(qs), n)))[mi, qi]
    keys = w["sharp"] * keys + R.gumbel(size=(len(ans), n))
    place = {int(j): i for i, j in enumerate(inlist)}
    inside = [{place[j] for j in t if j in place} for t in top_names(keys, [min(k, n - 1) for k in ks])]
    return group_of(np.exp(ls_obs), inside, [a["model"] for a in ans], [a["question"] for a in ans], [a["run"] for a in ans])


def worlds(folder, N, out_path, pick):
    import read_v1_09 as Rd
    import score_v1_09 as S
    K.THETA_STEPS = 12                         # made-up AIs only: the exponent to about a thousandth
    base = [g for g in Rd.groups(S.from_folder(folder)) if len(g["brands"]) >= K.MIN_BRANDS and g["answers"] and not (g["block"] == "B" and g["list_part"] < K.CITY_LIST_PART)]
    out_path = Path(out_path)
    res = json.loads(out_path.read_text()) if out_path.exists() else {"note": "", "rows": {}}
    res["note"] = (f"Made-up AIs on the real public lists, size figures and designs of {len(base)} groups (blocks A, B, C: "
                   + ", ".join(str(sum(g['block'] == b for g in base)) for b in "ABC") + f"). {N} made-up studies a line. The exponent is worked out to about a thousandth here.")
    for wi, (name, kind, params) in enumerate(WORLDS):
        if pick and wi not in pick:
            continue
        w = dict(BASE, **params)
        R = np.random.default_rng([SEED, 4, wi])
        t0, got = time.time(), {}

        def add(key, value):
            got.setdefault(key, []).append(value)
        for _ in range(N):
            figs = {}
            for g in base:
                f = C.figures(made_up_group(g, w, R), False, False)
                if f.get("used"):
                    figs[g["id"]] = f
            for gid, tag in (("airlines_nov", "airlines"), ("banks_nov", "banks")):
                f = figs.get(gid)
                if f:
                    add(tag + "_largest_gap", f["best_seller"]["gap_points"])
                    add(tag + "_three_gap", f["three_best_sellers"]["gap_points"])
                    add(tag + "_exponent", f["exponent"])
                    add(tag + "_most_named_three_gap", 100 * (f["concentration"]["answers"]["three"] - f["concentration"]["by_share"]["three"]))
            for b in "BC":
                used = {g["id"]: figs[g["id"]] for g in base if g["block"] == b and g["id"] in figs}
                blk = C.block(used, False)
                if blk.get("average"):
                    add(b + "_largest_gap", blk["best_seller_gap_points"]["average"])
                    add(b + "_largest_gap_below_zero", float(blk["best_seller_gap_points"]["average"] < 0))
                    add(b + "_groups_below_zero", blk["best_seller_gap_points"]["below_zero"] / blk["groups"])
                    add(b + "_three_gap", blk["three_best_sellers_gap_points"]["average"])
                    add(b + "_exponent", blk["exponent"]["together"])
                    add(b + "_most_named_three_gap", 100 * (blk["concentration"]["answers"]["three"] - blk["concentration"]["by_share"]["three"]))
        row = {k: round(mean(v), 4) for k, v in sorted(got.items())}
        row.update(kind=kind, studies=N, seconds=round(time.time() - t0), spread={k: round(float(np.std(v)), 4) for k, v in sorted(got.items()) if k.endswith(("largest_gap", "exponent"))})
        res["rows"][name] = row
        res["rows"] = {n: res["rows"][n] for n, _, _ in WORLDS if n in res["rows"]}
        out_path.write_text(json.dumps(res, indent=1) + "\n")      # one process writes one file; parts are put together with "merge"
        print(wi, name, row, flush=True)


# ---------------------------------------------------------------- 5. the tables, written from the result files

def p0(x):
    return "" if x is None else f"{100 * x:.0f}%"


def p1(x):
    return "" if x is None else f"{100 * x:.1f}%"


def pt(x):
    if x is None:
        return ""
    x = round(x, 1)
    return f"{x if x else 0.0:+.1f}"


def f2(x):
    return "" if x is None else f"{x:.2f}"


def md(head, rows):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]) + "\n"


def tables(folder):
    """The tables, each as text, from the four result files in folder."""
    folder = Path(folder)
    a, r, li, w = (json.loads((folder / f"{n}_v1_09.json").read_text()) for n in ("arithmetic", "runs", "lists", "worlds"))
    t1 = []
    for label, d in a["lists"].items():
        t1.append(f"*{label}* ({d['brands']} brands). The largest holds {p1(d['largest_part_of_sales'])} of the list's total and the three largest {p1(d['three_part_of_sales'])}.\n")
        t1.append(md(["Names in an answer", "The largest is named in", "Its part of all mentions", "The most a brand can have", "The three largest, part of all mentions"],
                     [[x["names_an_answer"], p1(x["largest_named_in"]), p1(x["largest_part_of_mentions"]), p1(x["most_a_brand_can_have"]), p1(x["three_part_of_mentions"])] for x in d["rows"]]))
    t2 = r["note"] + "\n\n" + md(
        ["Design", "Made-up AI", "Reach with repeat, in the answers", "The same on the curve", "Differences in reach that the curve accounts for", "In repeat", "Brands 10 points under the curve", "Over it"],
        [[x["design"], x["made_up_ai"], f2(x["reach_with_repeat"]), f2(x["reach_with_repeat_on_the_curve"]), p0(x["reach_explained_by_the_curve"]), p0(x["repeat_explained_by_the_curve"]),
          p0(x["brands_under_the_curve"]), p0(x["brands_over_the_curve"])] for x in r["rows"]])
    t3 = li["note"] + "\n\n" + md(
        ["Made-up AI", "The list", "Part of the AI's names that the list holds", "The market's largest brand is on it", "Largest listed brand: part of the list's sales", "Its part of the listed mentions",
         "The same in a draw by share", "Named in", "A draw by share", "Difference, points", "The three largest, points", "Exponent"],
        [[x["made_up_ai"], x["list"], p0(x["list_holds_of_ai_names"]), "yes" if x["markets_largest_is_listed"] == 1 else "no" if x["markets_largest_is_listed"] == 0 else p0(x["markets_largest_is_listed"]),
          p0(x["largest_listed_part_of_list_sales"]), p0(x["largest_listed_part_of_listed_mentions"]), p0(x["by_share_part_of_listed_mentions"]), p0(x["largest_listed_named_in"]), p0(x["by_share_named_in"]),
          pt(x["gap_points"]), pt(x["three_gap_points"]), f2(x["exponent"])] for x in li["rows"]])
    note4 = (w["note"] + " \"Largest\" is the share of answers that name the largest brand, minus the same for a draw by share, in points. \"Three\" is the three largest brands' part of the mentions minus a draw by share. "
             "\"Most named\" is the part of the three most-named brands, whichever they are, minus the part of the three largest in a draw by share.")
    t4a = note4 + "\n\n*4a. Airlines and banks of November (block A)*\n\n" + md(
        ["Made-up AI", "Kind", "Airlines: largest", "Three", "Most named", "Exponent", "Banks: largest", "Three", "Most named", "Exponent"],
        [[n, x["kind"], pt(x.get("airlines_largest_gap")), pt(x.get("airlines_three_gap")), pt(x.get("airlines_most_named_three_gap")), f2(x.get("airlines_exponent")),
          pt(x.get("banks_largest_gap")), pt(x.get("banks_three_gap")), pt(x.get("banks_most_named_three_gap")), f2(x.get("banks_exponent"))] for n, x in w["rows"].items()])
    t4b = "*4b. Cities (block B) and groups with rough size figures (block C): averages over the groups*\n\n" + md(
        ["Made-up AI", "Cities: largest", "Cities below zero", "Made-up studies with an average below zero", "Three", "Most named", "Exponent", "Rough groups: largest", "Groups below zero", "Made-up studies with an average below zero", "Three", "Most named", "Exponent"],
        [[n, pt(x.get("B_largest_gap")), p0(x.get("B_groups_below_zero")), p0(x.get("B_largest_gap_below_zero")), pt(x.get("B_three_gap")), pt(x.get("B_most_named_three_gap")), f2(x.get("B_exponent")),
          pt(x.get("C_largest_gap")), p0(x.get("C_groups_below_zero")), p0(x.get("C_largest_gap_below_zero")), pt(x.get("C_three_gap")), pt(x.get("C_most_named_three_gap")), f2(x.get("C_exponent"))] for n, x in w["rows"].items()])
    return {"1": "\n".join(t1), "2": t2, "3": t3, "4a": t4a, "4b": t4b}


def text(folder):
    t = tables(folder)
    out = ["# v1.09: the tables of made-up answers\n", "Written by `madeup_v1_09.py text` from the four result files beside it. No real answer is in any of them.\n"]
    for k, title in (("1", "Table 1. A draw by share, worked out"), ("2", "Table 2. Runs of a model taken as buyers"), ("3", "Table 3. The same AI seen through different lists"),
                     ("4a", "Table 4. Made-up AIs on the real lists and designs"), ("4b", None)):
        out += ([f"## {title}\n"] if title else []) + [t[k]]
    (Path(folder) / "tables_v1_09.md").write_text("\n".join(out), encoding="utf-8")
    print("written:", Path(folder) / "tables_v1_09.md")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "arithmetic":
        Path(a[1]).write_text(json.dumps(arithmetic(), indent=1) + "\n")
    elif len(a) == 3 and a[0] in ("runs", "lists"):
        Path(a[2]).write_text(json.dumps({"runs": runs, "lists": lists}[a[0]](int(a[1])), indent=1) + "\n")
    elif len(a) >= 4 and a[0] == "worlds":
        worlds(a[1], int(a[2]), a[3], [int(x) for x in a[4:]])
    elif len(a) >= 3 and a[0] == "merge":
        parts = [json.loads(Path(p).read_text()) for p in a[2:]]
        rows = {n: p["rows"][n] for n, _, _ in WORLDS for p in parts if n in p["rows"]}
        Path(a[1]).write_text(json.dumps({"note": parts[0]["note"], "rows": rows}, indent=1) + "\n")
        print(len(rows), "of", len(WORLDS), "made-up AIs in", a[1])
    elif len(a) == 2 and a[0] == "text":
        text(a[1])
    else:
        sys.exit(__doc__)
