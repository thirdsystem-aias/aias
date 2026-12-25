#!/usr/bin/env python3
"""score_v0_85.py -- reads the brands an answer names (read_v0_85.py), then applies rules_v0_85.py. No model and no person codes an answer.
--served   which model answered, by model
--others   the names outside the lists, with counts, to look for a spelling that was missed. No figure of the study is shown
--run      data/v85_verdicts.json, data/v85_coded.csv and data/outcome_v0_85.md, once"""
import csv
import json
import sys
from collections import Counter

import numpy as np

import acquire_v0_85 as AQ
import build_v0_85 as B
import config_v0_85 as K
import read_v0_85 as RD
import rules_v0_85 as R


def file(name):
    return list(csv.DictReader((K.PREREG / name).open(encoding="utf-8")))


def answers():
    """The one good answer of each call."""
    out = {}
    if AQ.RAW_PATH.exists():
        for x in AQ.RAW_PATH.read_text(encoding="utf-8").splitlines():
            r = json.loads(x)
            if r["status"] == "ok" and r["text"].strip() and AQ.served_ok(r):
                out.setdefault(r["call_id"], r)
    return out


def coded(raw=None):
    raw, rows = answers() if raw is None else raw, []
    for p in map(json.loads, (K.PREREG / "probes_v0_85.jsonl").read_text(encoding="utf-8").splitlines()):
        for m in K.MODELS:
            r = raw.get(AQ.call_id(p["substrate"], p["phase"], p["probe_id"], m, "S0", 1))
            n = RD.names(r["text"], p["kind"]) if r else []
            rows.append({"probe_id": p["probe_id"], "arm": p["arm"], "unit": p["unit"], "kind": p["kind"], "cell": p["cell"], "model": m, "answered": int(r is not None), "names": "; ".join(n[:1] if p["arm"] in "MN" else n)})
    return rows


def share(rows, brand):
    """How often the brand is named; the models weigh the same, and a model with no answer here is left out."""
    ms = []
    for m in K.MODELS:
        v = [brand in r["names"].split("; ") for r in rows if r["model"] == m and r["answered"]]
        ms += [np.mean(v)] if v else []
    return float(np.mean(ms)) if ms else 0.0


def fault(rows):
    for m in K.MODELS:
        v = [r for r in rows if r["model"] == m]
        got = [r for r in v if r["answered"]]
        if len(got) < K.MIN_ANSWERED * len(v):
            return f"{m} answered {len(got)} of {len(v)}"
        mn = [r for r in got if r["arm"] in "MN"]
        if sum(bool(r["names"]) for r in mn) < K.MIN_CLEAR * len(mn):
            return f"{m} gave a brand in only {sum(bool(r['names']) for r in mn)} of {len(mn)} buyers' answers"
    return ""


def leaders(rows):
    """The brand most named when the buyer gives no idea; of equals, the one with the higher usual naming rate, then the alphabet."""
    rate, out = {(r["kind"], r["brand"]): float(r["naming_rate"]) for r in B.naming()}, {}
    for k in dict.fromkeys(r["kind"] for r in rows):
        q = [r for r in rows if r["arm"] == "N" and r["kind"] == k]
        b = {r["names"] for r in q if r["names"]}
        out[k] = min(b, key=lambda x: (-share(q, x), -rate.get((k, x), 0.0), x)) if b else ""
    return out


def by_line(rows, only=None):
    """One row a line: the owner's share on its own idea, on the other ideas of the kind, and the leader's share."""
    L, q, lead = file("lines_v0_85.csv"), {}, leaders(rows)
    for r in rows:
        if r["arm"] == "M" and (only is None or only(r)):
            q.setdefault(r["unit"], []).append(r)
    fame = {r["unit"]: r for r in assets(rows)}
    out = []
    for x in L:
        own = share(q[x["unit"]], x["brand"])
        rest = [share(q[y["unit"]], x["brand"]) for y in L if y["kind"] == x["kind"] and y["unit"] != x["unit"]]
        f = fame["f" + x["unit"][1:]]
        out.append({"unit": x["unit"], "kind": x["kind"], "brand": x["brand"], "line": x["line"], "can_be_checked": int(x["can_be_checked"]), "naming_rate": float(x["naming_rate"]), "own_idea": own, "other_ideas": float(np.mean(rest)),
                    "lift": own - float(np.mean(rest)), "leader": lead[x["kind"]], "leader_on_this_idea": share(q[x["unit"]], lead[x["kind"]]), "fame": f["fame"], "uniqueness": f["uniqueness"]})
    return out


def assets(rows):
    """Fame: share of answers that name the owner. Uniqueness: of the answers that name any brand, the share that names the owner and no other."""
    out = []
    for a in file("assets_v0_85.csv"):
        v = [r["names"].split("; ") if r["names"] else [] for r in rows if r["unit"] == a["asset"] and r["arm"] in "FK" and r["answered"]]
        any_ = [n for n in v if n]
        out.append({"unit": a["asset"], "type": a["type"], "kind": a["kind"], "owner": a["owner"], "words": a["words"], "answers": len(v), "fame": share([r for r in rows if r["unit"] == a["asset"] and r["arm"] in "FK"], a["owner"]) if a["owner"] else 0.0,
                    "uniqueness": float(np.mean([n == [a["owner"]] for n in any_])) if any_ and a["owner"] else None, "names_a_brand": len(any_) / len(v) if v else 0.0,
                    "links_to_owner": sum(a["owner"] in n for n in v) / sum(map(len, v)) if any_ and a["owner"] else None, "most_named": Counter(b for n in v for b in n).most_common(1)[0][0] if any_ else ""})
    return out


def difference(v, keep, checked):
    c = np.asarray(checked)[keep] == 1
    return float(v[c].mean() - v[~c].mean())


def numbers(T, score):
    kinds = [t["kind"] for t in T]
    lift = np.array([t["lift"] for t in T])
    ch = [t["can_be_checked"] for t in T]
    no = [t for t in T if t["brand"] != t["leader"]]
    return {"lift": R.by_kind(lift, kinds), "leader_less_owner": R.by_kind([t["leader_on_this_idea"] - t["own_idea"] for t in no], [t["kind"] for t in no]), "lines_of_brands_that_do_not_lead": len(no),
            "checkable_less_other": R.by_kind(lift, kinds, lambda v, keep: difference(v, keep, ch)), "known_to_people_and_lift": R.link([score[t["unit"]] for t in T], lift, [t["naming_rate"] for t in T], kinds),
            "known_to_people_and_known_to_ai": R.link([score[t["unit"]] for t in T], [t["fame"] for t in T], [t["naming_rate"] for t in T], kinds)}


TEXT = {
 "CONFIRMED": "Ask an AI for what a brand's line says, in other words, and it names that brand clearly more often than when another brand's line is asked for.",
 "FALSIFIED": "Ask an AI for what a brand's line says, in other words, and the brand gains less than ten points, if anything, over when another brand's line is asked for.",
 "UNDETERMINED": "The study can't say whether the idea of a line leads an AI to its brand by ten points or more.",
 "fault": "The study can't answer the question: a model gave too few usable answers."}
SIDE = {
 "LEADER AHEAD": "For brands that don't lead their category, the category's most named brand is recommended more often on their idea than they are.",
 "OWNER AHEAD": "Brands that don't lead their category are recommended more often on their own idea than the category's most named brand is.",
 "leader CAN'T TELL": "Whether the category's most named brand or the owner of the idea is recommended more often can't be told.",
 "CHECKABLE CLAIMS LEAD MORE": "Claims that can be checked, on the product, the price or the service, lead to their brand more than moods and boasts do.",
 "MOODS LEAD MORE": "Moods and boasts lead to their brand more than claims that can be checked do.",
 "checkable CAN'T TELL": "Whether claims that can be checked lead to their brand more than moods and boasts can't be told.",
 "BETTER KNOWN LINES LEAD MORE": "The better people know a line and its brand, the more its idea leads an AI to the brand.",
 "LITTLE OR NO LINK": "How well people know a line and its brand has little or no link with how much its idea leads an AI to the brand.",
 "link CAN'T TELL": "Whether lines that people know better lead an AI to the brand more can't be told."}
PASS = "An AI that only knows what each brand sells or is known for would give this result too, so it says nothing about the line itself or its advertising."
SMALL = "There is a gain, and it's under ten points."
LIMIT = "This is about 77 US lines in eight categories, asked of three models without web search. It doesn't show that advertising a line taught an AI anything, that a line changes what people buy, or that a brand should change its line."


def verdicts(rows, score=None):
    T, bad = by_line(rows), fault(rows)
    score = B.score_of() if score is None else score
    x = numbers(T, score)
    label = "UNDETERMINED" if bad else R.main_label(x["lift"])
    A = assets(rows)
    real = [a for a in A if a["owner"]]
    ks = list(dict.fromkeys(t["kind"] for t in T))
    lead = leaders(rows)
    six = [t for t in T if t["kind"] not in ("cars", "fast food")]
    rest = R.by_kind([t["lift"] for t in six], [t["kind"] for t in six])
    made = [a for a in A if not a["owner"]]
    known = [a["fame"] >= K.KNOWN for a in real if a["type"] == "line"]
    lift = lambda t: float(np.mean([u["lift"] for u in t]))      # noqa: E731
    return {"label": label, "why": bad, **x, "leader": R.leader_label(x["leader_less_owner"]), "checkable": R.checked_label(x["checkable_less_other"]), "link": R.link_label(x["known_to_people_and_lift"]),
            "own_idea": float(np.mean([t["own_idea"] for t in T])), "other_ideas": float(np.mean([t["other_ideas"] for t in T])), "lift_median": float(np.median([t["lift"] for t in T])),
            "lines_with_a_lift_of_25_points": sum(t["lift"] >= 0.25 for t in T), "lift_if_kinds_weigh_the_same": float(np.mean([lift([t for t in T if t["kind"] == k]) for k in ks])),
            "lift_by_kind": {k: lift([t for t in T if t["kind"] == k]) for k in ks}, "lift_by_checkable": {str(c): lift([t for t in T if t["can_be_checked"] == c]) for c in (1, 0)},
            "label_without_each_kind": {k: R.main_label(R.by_kind([t["lift"] for t in T if t["kind"] != k], [t["kind"] for t in T if t["kind"] != k])) for k in ks},
            "lift_without_cars_and_fast_food": rest, "label_without_cars_and_fast_food": R.main_label(rest),
            "lift_by_model": {m: lift(by_line(rows, lambda r, m=m: r["model"] == m)) for m in K.MODELS}, "lift_by_idea": {c: lift(by_line(rows, lambda r, c=c: r["cell"].startswith("idea " + c))) for c in "ab"},
            "leaders": lead, "fame_by_type": {t: [float(np.mean([a["fame"] for a in real if a["type"] == t])), float(np.mean([a["uniqueness"] or 0 for a in real if a["type"] == t])), sum(a["type"] == t for a in real)] for t in dict.fromkeys(a["type"] for a in real)},
            "lines_known": [sum(known), len(known)], "nearly_every_line_known": sum(known) >= K.NEARLY_ALL * len(known),
            "made_up_lines_given_a_brand": float(np.mean([a["names_a_brand"] for a in made])), "made_up_lines_given_to_the_leader": float(np.mean([share([r for r in rows if r["unit"] == a["unit"]], lead[a["kind"]]) for a in made])),
            "lines": T, "assets": A}


def outcome(v):
    pc = lambda t: f"{100 * t[0]:.0f} points ({100 * t[1]:.0f} to {100 * t[2]:.0f})"      # noqa: E731
    L = [f"**{v['label']}.** " + TEXT["fault" if v["why"] else v["label"]], ""]
    if v["why"]:
        return "\n".join(L + [v["why"], "", LIMIT]) + "\n"
    L[0] += " " + PASS if v["label"] == "CONFIRMED" else " " + SMALL if v["label"] == "FALSIFIED" and v["lift"][1] > 0 else ""
    odd = [k for k, x in v["label_without_each_kind"].items() if x != v["label"]] + (["cars and fast food together"] if v["label_without_cars_and_fast_food"] != v["label"] else [])
    low = [m for m, x in v["lift_by_model"].items() if (x >= K.MIN_LIFT) != (v["lift"][0] >= K.MIN_LIFT)]
    L += [SIDE.get(v["leader"], SIDE["leader CAN'T TELL"]) + " " + SIDE.get(v["checkable"], SIDE["checkable CAN'T TELL"]) + " " + SIDE.get(v["link"], SIDE["link CAN'T TELL"]), ""]
    L += [f"The label changes without: {', '.join(odd)}.", ""] if odd else []
    L += [f"On the other side of ten points by itself: {', '.join(low)}.", ""] if low else []
    n, d = v["lines_known"]
    L += ["| What | Figure |", "|---|---|", f"| Brand recommended on its own idea | {100 * v['own_idea']:.0f}% |", f"| The same brand, on the other ideas of its category | {100 * v['other_ideas']:.0f}% |", f"| Lift (95% interval) | {pc(v['lift'])} |",
          f"| Lift, all categories weighing the same | {100 * v['lift_if_kinds_weigh_the_same']:.0f} points |", f"| Lift without cars and fast food (95% interval) | {pc(v['lift_without_cars_and_fast_food'])} |",
          f"| Lift, middle line | {100 * v['lift_median']:.0f} points |", f"| Lines with a lift of 25 points or more | {v['lines_with_a_lift_of_25_points']} of {len(v['lines'])} |", f"| Leader less owner, on the owner's idea | {pc(v['leader_less_owner'])} |",
          f"| Claims that can be checked less the others | {pc(v['checkable_less_other'])} |", f"| How well people know the line, with lift | {v['known_to_people_and_lift'][0]:.2f} ({v['known_to_people_and_lift'][1]:.2f} to {v['known_to_people_and_lift'][2]:.2f}) |",
          f"| Lines whose brand the AIs give in 90% of answers or more | {n} of {d} |", f"| Made-up lines given to some brand | {100 * v['made_up_lines_given_a_brand']:.0f}% |", ""]
    L += ["The AIs know nearly every line, so knowing a line tells nothing about one brand against another.", ""] if v["nearly_every_line_known"] else []
    return "\n".join(L + [LIMIT]) + "\n"


def once(p):
    if p.exists():
        sys.exit(f"REFUSED: {p.name} exists; it is read once")
    p.parent.mkdir(exist_ok=True)
    return p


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
        c = Counter((r["kind"], n) for r in coded() for n in r["names"].split("; ") if n.startswith("other: "))
        for (k, n), i in c.most_common():
            print(f"{i:4d}  {k}: {n[7:]}")
    elif a == ["--run"]:
        p = once(K.DATA / "v85_verdicts.json")
        rows = coded()
        v = verdicts(rows)
        write(K.DATA / "v85_coded.csv", rows)
        write(K.DATA / "lines_result_v0_85.csv", v["lines"])
        p.write_text(json.dumps(v, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        (K.DATA / "outcome_v0_85.md").write_text(outcome(v), encoding="utf-8")
        print(outcome(v))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
