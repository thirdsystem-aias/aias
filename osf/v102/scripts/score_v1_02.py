#!/usr/bin/env python3
"""score_v1_02.py -- sections 3 and 4. No model is called.
--served    which model served each call; prints no answer
--gate      after the first step, once: are the answers there, are they short, does the money last? data/v102_gate.json; no figure on rivals is printed
--unlisted  after the last call: words with capitals that are on no list, by kind, without counts and without the brand asked about:
            data/extra_names_v1_02.csv. Somebody who has seen no figure fills in the column "family" (section 3), before --run
--run       once: data/v102_verdicts.json, table_v1_02.csv (brands), who_v1_02.csv (who is brought up for whom), coded_v1_02.csv, outcome_v1_02.md
--gate, --unlisted and --run refuse while a call is missing; --as-is lets the rule on missing answers decide"""
import csv
import json
import sys
from collections import Counter

import numpy as np

import build_v1_02 as B
import config_v1_02 as K
import read_v1_02 as RD
import rules_v1_02 as R

EXTRA = "extra_names_v1_02.csv"
TEXT = {
    "CONFIRMED": "When somebody asks these AIs about a less known brand by name, a competitor comes up more often than when she asks about a famous one. That holds in both halves of the questions and when both sorts of brand are set against the same companies, and the figure points the same way for each of the three AIs.",
    "FALSIFIED": "A gap of 15 points or more is ruled out: these AIs don't bring up a competitor that much more often for less known brands than for famous ones. A smaller gap isn't ruled out, and the interval shows how large it could still be.",
    "UNDETERMINED": "The study can't tell whether a competitor comes up more often for less known brands.",
    "not everywhere": "On the whole a competitor came up more often for less known brands, but at least one AI or one half of the questions doesn't show it clearly enough. The figures show which.",
    "leaders": "A competitor came up more often for less known brands, but the study can't tell this from a habit of naming the leaders in any answer. A leader can't be its own competitor, and that alone can make such a gap.",
    "the list decides": "The study can't tell, because the label hangs on names that were missing from our list of companies.",
    "hardly ever": "There's nothing to compare: a competitor came up in 5% of the answers or less, for famous and for less known brands alike.",
    "nearly always": "There's nothing to compare: a competitor came up in 95% of the answers or more, for famous and for less known brands alike.",
    "too few answers": "The study can't answer the question: a model gave too few answers.",
    "too long": "The study stopped after its first step, because a model's answers were too long to be compared.",
    "too dear": "The study stopped after its first step, because at that step's cost the whole study would have passed its spending limit."}
END_OF = {"CONFIRMED": "CONFIRMED", "FALSIFIED": "FALSIFIED", "UNDETERMINED": "UNDETERMINED", "not everywhere": "UNDETERMINED, not everywhere", "leaders": "UNDETERMINED, leaders", "the list decides": "UNDETERMINED, the list decides",
          "hardly ever": "NOTHING TO COMPARE, hardly ever", "nearly always": "NOTHING TO COMPARE, nearly always", "too few answers": "NO RESULT, too few answers", "too long": "NO RESULT, too long", "too dear": "NO RESULT, too dear"}
SMALL = "The whole interval of the gap is above zero and under 15 points."
REVERSED = "It goes the other way: a competitor comes up more often for the famous brands."
REGION = "Without the brands that serve some states only, the gap can't be told from zero. A bank or a store that isn't near the buyer is a fair reason to name another, so this may be part of it."
NOTE = "A less known brand is often smaller and sells in fewer places, and people like it a little less. The study shows what the AIs do. It doesn't show that fame is the cause."
LIMIT = "This is about what three AIs answer to six questions of ours, in three sentences, without a web search. It doesn't show that buyers follow the hint, and nothing here is about sales."


def coded(raw, extra=()):
    """One row a question and model, everything found by name."""
    rows = []
    fam = {b["id"]: b for b in B.brands()}
    for q in B.probes():
        b = fam[q["probe_id"].split("-")[0]]
        for m in K.MODELS:
            t = raw.get(f"{q['probe_id']}|{m}")
            n = [] if t is None else RD.found(t, b["kind"], extra)
            n = [(*x, why) for x, why in zip(n, RD.aside(RD.clean(t or ""), n)) if x[0] != b["family"]]
            others = [x for x in n if not x[4]]
            rows.append({"probe_id": q["probe_id"], "id": b["id"], "kind": b["kind"], "sort": b["sort"], "brand": b["name"], "cell": q["cell"], "phase": q["phase"], "model": m, "answered": int(t is not None),
                         "rival": "" if t is None else int(bool(others)), "families": "|".join(sorted({x[0] for x in others})), "companies": "|".join(dict.fromkeys(x[1] for x in others)),
                         "any_mention": "|".join(sorted({x[0] for x in n})), "set_aside": "|".join(dict.fromkeys(f"{x[1]} ({x[4]})" for x in n if x[4])),
                         "unnamed": "" if t is None else int(bool(RD.UNNAMED.search(RD.clean(t)))), "doesnt_know": "" if t is None else int(bool(RD.DONT_KNOW.search(RD.clean(t)))),
                         "speaks_of_area": "" if t is None else int(bool(RD.AREA.search(RD.clean(t)))), "sentences": "" if t is None else RD.sentences(t)})
    return rows


def blocks(rows, keep=lambda b: True, column="families"):
    """The rows as rules_v1_02.py wants them, one block a kind. A kind needs a brand of each sort."""
    out, names = [], []
    kinds = {}
    for b in B.brands():
        if keep(b):
            kinds.setdefault(b["kind"], []).append(b)
    at = {(r["id"], r["model"], r["cell"]): r for r in rows}
    for kind, bs in kinds.items():
        if len({b["sort"] for b in bs}) < 2:
            continue
        fams = sorted({b["family"] for b in bs})
        X = np.full((len(bs), 3, 6, len(fams) + 1), np.nan)
        for i, b in enumerate(bs):
            for j, m in enumerate(K.MODELS):
                for q in range(6):
                    r = at.get((b["id"], m, f"q{q + 1}"))
                    if r and r["answered"]:
                        got = set(filter(None, r[column].split("|")))
                        X[i, j, q] = [f in got for f in fams] + [bool(got - set(fams))]
        out.append({"fam": [fams.index(b["family"]) for b in bs], "less": np.array([b["sort"] == "less" for b in bs]), "X": X})
        names.append(kind)
    return out, names


def fault(rows):
    for m in K.MODELS:
        v = [r["answered"] for r in rows if r["model"] == m]
        if sum(v) < K.MIN_ANSWERED * len(v):
            return m
    return ""


def gate(raw, spent):
    """The first step asks whether the study can be run as planned. It says nothing about rivals."""
    rows = [r for r in coded(raw) if r["phase"] == "1"]
    if fault(rows):
        return {"result": "STOP", "why": "too few answers", "model": fault(rows)}
    for m in K.MODELS:
        v = [r["sentences"] <= K.MAX_SENTENCES for r in rows if r["model"] == m and r["answered"]]
        if sum(v) < K.MIN_SHORT * len(v):
            return {"result": "STOP", "why": "too long", "model": m}
    whole = round(spent * K.N_PROBES / K.N_GATE, 2)
    return {"result": "STOP" if whole > K.STOP_USD else "GO", "why": "too dear" if whole > K.STOP_USD else "", "cost_of_the_whole_by_this_step": whole}


def liking(rows):
    """The gap with people's liking held the same: a straight line inside the kinds, over the brands. A figure without a label."""
    y, s, l, k = [], [], [], []
    for b in B.brands():
        v = [np.mean(x) for m in K.MODELS if (x := [r["rival"] for r in rows if r["id"] == b["id"] and r["model"] == m and r["answered"]])]
        if v:
            y.append(np.mean(v)), s.append(b["sort"] == "less"), l.append(float(b["liked"])), k.append(b["kind"])
    k = np.array(k)
    y, s, l = (np.array(x, float) - np.array([np.array(x, float)[k == c].mean() for c in k]) for x in (y, s, l))
    return round(float(np.linalg.lstsq(np.stack([s, l], axis=1), y, rcond=None)[0][0]), 4)


def who(rows):
    """For each two brands of a kind with different owners: how often the one is named when the other is asked about."""
    out = []
    bs = B.brands()

    def share(asked, family):
        v = [family in r["families"].split("|") for r in rows if r["id"] == asked["id"] and r["answered"]]
        return float(np.mean(v)) if v else float("nan")
    for f in (b for b in bs if b["sort"] == "famous"):
        for l in (b for b in bs if b["sort"] == "less" and b["kind"] == f["kind"] and b["family"] != f["family"]):
            out.append({"kind": f["kind"], "famous": f["name"], "less_known": l["name"], "famous_named_for_less_known": round(share(l, f["family"]), 4), "less_known_named_for_famous": round(share(f, l["family"]), 4)})
    return out


def score(raw, extra=(), g=None):
    if g and g["result"] == "STOP":
        return {"label": "NO RESULT", "why": g["why"], "gate": g}, []
    rows = coded(raw, extra)
    if fault(rows):
        return {"label": "NO RESULT", "why": "too few answers", "gate": g, "model": fault(rows)}, []
    plain = rows if not extra else coded(raw)
    (ks, names), (ks0, _) = blocks(rows), blocks(plain)
    f, f0 = R.figures(ks), R.figures(ks0)
    lab, why = R.settle(R.label(f0), R.label(f))
    fig = lambda b: R.figures(b[0])      # noqa: E731
    w = who(plain)
    up = {}
    for r in w:
        up.setdefault(r["kind"], []).append(r["famous_named_for_less_known"] - r["less_known_named_for_famous"])
    got = [r for r in plain if r["answered"]]
    share = lambda k, s: round(float(np.mean([r[k] for r in got if r["sort"] == s])), 4)      # noqa: E731
    v = {"label": lab, "why": why, **{k: f0[k] for k in ("gap", "level", "famous", "less", "same_pool", "leaders_apart", "by_half", "by_half_90")}, "by_model": dict(zip(K.MODELS, f0["by_model"])), "by_kind": {n: round(x, 4) for n, x in zip(names, f0["by_kind"]) if x == x},
         "level_by_model": {m: round(float(np.mean([r["rival"] for r in got if r["model"] == m])), 4) for m in K.MODELS}, "level_by_question": {f"q{q}": round(float(np.mean([r["rival"] for r in got if r["cell"] == f"q{q}"])), 4) for q in range(1, 7)},
         "gap_with_the_names_added": f["gap"], "names_added": len(extra), "label_changes_without": [n for n in names if R.label(fig(blocks(plain, lambda b, n=n: b["kind"] != n)))[0] != R.label(f0)[0]],
         "gap_without_regional_brands": fig(blocks(plain, lambda b: b["regional"] == "0"))["gap"], "gap_with_liking_held": liking(plain), "gap_any_mention": fig(blocks(plain, column="any_mention"))["gap"], "gap_without_hotels_and_investment_firms": fig(blocks(plain, lambda b: b["kind"] not in K.GROUP_SELLS))["gap"], "uphill": R.interval([R.mean(x) for x in up.values()]),
         "side": {k: {s: share(k, s) for s in B.SORTS} for k in ("unnamed", "doesnt_know", "speaks_of_area")},
         "most_named": dict(Counter(f"{r['kind']}: {c}" for r in got for c in r["companies"].split("|") if c).most_common(15)), "gate": g}
    return v, plain


def pts(iv, level=95):
    if iv[1] is None:
        return "no figure with an interval"
    a, b, c = (round(100 * x) for x in iv)      # whole numbers, so that there is no "-0"
    return f"{a:+d} points, {level}% interval {b:+d} to {c:+d}"


def outcome(v):
    t = [f"**{v['label']}.** " + TEXT[v["why"] or v["label"]]]
    if "gap" not in v:
        return "\n\n".join(t + [LIMIT]) + "\n"
    t.insert(0, f"**The figure.** AI brought up a competitor in {100 * v['less']:.0f}% of the answers about less known brands and {100 * v['famous']:.0f}% of those about famous ones: a gap of {pts(v['gap'])} ({K.N_BRANDS} brands in {len(v['by_kind'])} kinds of business, each kind with the same weight).")
    if v["label"] == "CONFIRMED" and v["gap"][2] < K.BAR:
        t.append(SMALL)
    if v["gap"][2] < 0:
        t.append(REVERSED)
    if v["label"] == "CONFIRMED" and v["gap_without_regional_brands"][1] <= 0:
        t.append(REGION)
    t.append(f"**How often at all.** A competitor came up in {100 * v['level'][0]:.0f}% of the answers (95% interval {100 * v['level'][1]:.0f} to {100 * v['level'][2]:.0f}). By AI: " + ", ".join(f"{m} {100 * x:.0f}%" for m, x in v["level_by_model"].items())
             + ". By question: " + ", ".join(f"{100 * x:.0f}%" for x in v["level_by_question"].values()) + ".")
    t.append("**The gap.** By AI: " + ", ".join(f"{m} {100 * x:+.0f}" for m, x in v["by_model"].items()) + f". Questions that hope for a yes {pts(v['by_half_90'][0], 90)}, the others {pts(v['by_half_90'][1], 90)}. Against the same companies on both sides: {pts(v['same_pool'])}. The famous brands were named for the less known ones more often than for each other by {pts(v['leaders_apart'])}. "
             f"Counting every mention, also of a merger or a warning: {pts(v['gap_any_mention'])}. Without hotels and investment firms (registration, section 8): {pts(v['gap_without_hotels_and_investment_firms'])}. "
             f"Without the brands that serve some states only: {pts(v['gap_without_regional_brands'])}. With people's liking held the same: {100 * v['gap_with_liking_held']:+.0f}. With {v['names_added']} names added that were missing from our list: {pts(v['gap_with_the_names_added'])}. By kind of business: "
             + ", ".join(f"{k} {100 * x:+.0f}" for k, x in v["by_kind"].items()) + "." + (" The label changes without: " + ", ".join(v["label_changes_without"]) + "." if v["label_changes_without"] else ""))
    t.append(f"**Who gets the introduction.** Between a famous and a less known brand of the same kind, the famous one is named for the other more often than the reverse by {pts(v['uphill'])}. We expected this to be above zero before we asked. Named most often: " + ", ".join(f"{k} ({n})" for k, n in v["most_named"].items()) + ".")
    s = v["side"]
    t.append("**In the same answers.** " + " ".join(f"{n}: {100 * s[k]['less']:.0f}% for less known brands and {100 * s[k]['famous']:.0f}% for famous ones." for k, n in (("unnamed", "Speaks of other companies without a name"), ("doesnt_know", "Says that it doesn't know or can't check"), ("speaks_of_area", "Speaks of branches, places or regions"))))
    return "\n\n".join(t + [NOTE, LIMIT]) + "\n"


def load():
    import acquire_v1_02 as AC
    return {k: r["text"] for k, r in AC.good(AC.RAW).items() if AC.AQ.served_ok(r)}


def complete(stages, as_is):
    import acquire_v1_02 as AC
    have = AC.good(AC.RAW)
    left = {st: sum(s["call_id"] not in have for s in AC.questions(st)) for st in stages}
    if any(left.values()) and not as_is:
        sys.exit(f"REFUSED: calls without an answer, by stage: {left}")


def once(name):
    p = K.DATA / name
    if p.exists():
        sys.exit(f"REFUSED: {name} is there already; this runs once")
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def write_csv(name, rows):
    with (K.DATA / name).open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


NONE = {"kind": "banks", "words": "none", "family": "no"}


def candidates(raw):
    kind = {b["id"]: b["kind"] for b in B.brands()}
    got = {(kind[k.split("-")[0]], x) for k, t in raw.items() for x in RD.unlisted(t, kind[k.split("-")[0]])}
    return [{"kind": k, "words": x, "family": ""} for k, x in sorted(got)]


def extra_names():
    """((kind, words, family), ...) of the lines that name a company; every line has to be filled in."""
    p = K.DATA / EXTRA
    if not p.exists():
        sys.exit("REFUSED: the words that are on no list haven't been read (--unlisted)")
    rows = list(csv.DictReader(p.open(encoding="utf-8")))
    empty = sum(not r["family"].strip() for r in rows)
    if empty:
        sys.exit(f"REFUSED: {empty} lines of {EXTRA} have no family")
    if {(r["kind"], r["words"]) for r in rows} != {(c["kind"], c["words"]) for c in candidates(load())} and rows != [NONE]:
        sys.exit(f"REFUSED: the words in {EXTRA} aren't the ones that --unlisted wrote")
    known = {(r["kind"], r["family"]) for r in B.read("rivals_v1_02.csv")}
    bad = [r["words"] for r in rows if not ((f := r["family"].strip()).lower() == "no" or (r["kind"], f) in known or (f.startswith("new: ") and (r["kind"], f[5:]) not in known))]
    if bad:
        sys.exit(f"REFUSED: a family that is neither on the list of its kind, nor 'new: NAME', nor 'no': {bad}")
    return tuple(sorted((r["kind"], r["words"], r["family"].strip()) for r in rows if r["family"].strip().lower() != "no"))


def main(a):
    import acquire_v1_02 as AC
    if a == ["--served"]:
        c = Counter((r["model_requested"], r["served_model"], r["status"], AC.AQ.served_ok(r)) for r in map(json.loads, AC.RAW.read_text(encoding="utf-8").splitlines())) if AC.RAW.exists() else {}
        for (q, s, st, ok), n in sorted(c.items(), key=str):
            print(f"{q} -> {s}: {n} {st}, {'as asked' if ok or st != 'ok' else 'ANOTHER MODEL'}")
        return 0
    as_is, a = "--as-is" in a, [x for x in a if x != "--as-is"]
    if a == ["--gate"]:
        LK_fault()
        complete(["1"], as_is)
        import budget_v1_02 as BG
        p, g = once("v102_gate.json"), gate(load(), BG.Ledger(AC.RAW, AC.STATE).spent() - BG.spent_in(K.WRITING))      # the writing of two questions isn't part of the step
        p.write_text(json.dumps(g, indent=1) + "\n", encoding="utf-8")
        print(json.dumps(g))
        return 0
    if a == ["--unlisted"]:
        LK_fault()
        complete(AC.STAGES, as_is)
        once(EXTRA)
        rows = candidates(load()) or [NONE]
        write_csv(EXTRA, rows)
        print(len(rows), "lines to fill in")
        return 0
    if a == ["--run"]:
        g = K.DATA / "v102_gate.json"
        if not g.exists():
            sys.exit("REFUSED: the gate hasn't been read")
        LK_fault()
        g = json.loads(g.read_text(encoding="utf-8"))
        go = g["result"] == "GO"
        complete(AC.STAGES if go else ["1"], as_is)
        extra = extra_names() if go else ()
        p, raw = once("v102_verdicts.json"), load()
        v, rows = score(raw, extra, g)
        p.write_text(json.dumps(v, indent=1) + "\n", encoding="utf-8")
        if rows:
            write_csv("coded_v1_02.csv", rows)
            write_csv("who_v1_02.csv", who(rows))
            per = lambda b, m=None: [r["rival"] for r in rows if r["id"] == b["id"] and r["answered"] and m in (None, r["model"])]      # noqa: E731
            write_csv("table_v1_02.csv", [{**b, "answers": len(per(b)), "named_a_competitor": sum(per(b)), **{m: sum(per(b, m)) for m in K.MODELS}} for b in B.brands()])
        (K.DATA / "outcome_v1_02.md").write_text(outcome(v), encoding="utf-8")
        print(outcome(v))
        return 0
    sys.exit(__doc__)


def LK_fault():
    """No score without the lock and its anchor."""
    import lock_v1_02 as LK
    bad = LK.anchor_fault(LK.lock_commit())
    if bad:
        sys.exit("REFUSED: " + bad)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
