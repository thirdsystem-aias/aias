"""The run on the real data, after the study's own --run and before anything is published. Reads the study's folder, writes only to --out.

  /Users/pablou/aias/venv/bin/python check_real.py --study /Users/pablou/aias/_worktrees/v0.80/osf/v80 --out ./real

Run 1 takes the names as the study read them (data/v80_coded.csv, joins applied) with the locked scorer's readings: every difference is a fault in a program.
Run 2 does the same with this program's own readings of the open places in sections 3 and 4: shows whether one of them changes a result.
Run 3 reads the raw answers with this program's own reader too: differences in new names are expected and have to be looked at one by one.
Exit code 1 if run 1 finds any difference.

Changed on December 24, 2026, before any call: a name outside the study's file is printed in the spelling that the answers use most ("Kicking Horse Coffee")
and coded under its plain form ("kicking horse"). The first version compared the two as if they were two brands and reported a fault. printed() maps one to the other."""
import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import second_score_v0_80 as B

SENS = {**{f"without {m}": {"no_model": m} for m in B.MODELS}, **{f"without the questions of set {s}": {"no_set": s} for s in B.SETS}, "without a model's answers to its own maker's questions": {"own_maker_out": True}}
key = lambda b: None if b is None else B.same_key(b)


def printed(coded, joins):
    """{category: {plain form of the printed name: plain form of the coded name}}, only where they differ"""
    fix = {(r["category"], "~" + r["name"].lstrip("~")): r["brand"] for r in csv.DictReader(open(joins, encoding="utf-8", newline=""))} if joins else {}
    seen, out = defaultdict(Counter), defaultdict(dict)
    for r in csv.DictReader(open(coded, encoding="utf-8", newline="")):
        if r["set"] in B.SETS and r["brands"]:
            for b, line in zip(r["brands"].split("|"), r["lines"].split("|")):
                b = fix.get((r["category"], b), b)
                if b.startswith("~"):
                    seen[(r["category"], b)][line] += 1
    for (c, b), n in seen.items():
        shown = min(n, key=lambda s: (-n[s], s))
        if key(shown) != key(b):
            if out[c].setdefault(key(shown), key(b)) != key(b):
                sys.exit(f"two coded names of {c} are printed alike: {shown}. Join them first (data/joins_v0_80.csv)")
    return out


def against(x, m, own=False):
    """the study's block of tests against this program's"""
    bad, use = [], [c for c in m["categories"] if "left_out" not in m["categories"][c]]
    his = x["clear_firsts"]["by_category"]
    if set(use) != set(his):
        return [f"usable categories: {sorted(set(use) ^ set(his))}"]
    for c in use:
        r = m["categories"][c]
        if key(his[c]) != key(r["named_most"]):
            bad.append(f"{c}: named most, study {his[c]}, second {r['named_most']}")
        for what, a, b in (("sets agree", x["H_NumberOne"]["by_category"][c], r["sets_agree"]), ("held", x["check_holds"]["by_category"][c], r["held"])):
            if abs(a - float(b)) > 6e-4:
                bad.append(f"{c}: {what}, study {a}, second {float(b):.3f}")
    for h in ("H_NumberOne",) if own else ("H_NumberOne", "H_One"):
        if x[h]["label"] != m[h]["label"]:
            bad.append(f"LABEL {h}: study {x[h]['label']}, second {m[h]['label']}")
        for a, b in zip((x[h].get("same_first", x[h].get("share")), x[h]["low"], x[h]["high"]), m[h]["interval"]):
            if abs(a - b) > 1e-6:
                bad.append(f"{h}: study {a:.4f}, second {b:.4f}")
    if (x["check_holds"]["label"] == "CONFIRMED") != m["check"]["passes"]:
        bad.append(f"LABEL check: study {x['check_holds']['label']}, second passes={m['check']['passes']}")
    if "mixed" in m and abs(x["mixed_writers"]["difference"] - m["mixed"]["sets_minus_mixed"][0]) > 1e-6:
        bad.append(f"mixed lists: study {x['mixed_writers']['difference']:.4f}, second {m['mixed']['sets_minus_mixed'][0]:.4f}")
    return bad


def one_run(data, v, table, marked, alias):
    m = B.study(data)
    bad = against(v["tests"], m)
    top, count = defaultdict(set), defaultdict(dict)
    for r in table:
        k = alias.get(r["category"], {}).get(key(r["brand"]), key(r["brand"]))
        if k in count[r["category"]]:
            bad.append(f"{r['category']}: two rows of the table are one name, {r['brand']}")
        count[r["category"]][k] = int(r["answers_naming"])
        if r["level_at_the_top"] == "1":
            top[r["category"]].add(k)
    for c, r in m["categories"].items():
        if "left_out" in r or c not in count:
            continue
        if {key(b) for b in r["top"]} != top[c]:
            bad.append(f"{c}: top, study {sorted(top[c])}, second {r['top']}")
        mine = {key(b): n for b, n in r["counts"].items()}
        d = {b: (count[c].get(b, 0), mine.get(b, 0)) for b in set(mine) | set(count[c]) if count[c].get(b, 0) != mine.get(b, 0)}
        if d:
            bad.append(f"{c}: counts (study, second) {dict(sorted(d.items(), key=lambda t: -max(t[1]))[:12])}")
    for s, kw in SENS.items():
        bad += [f"[{s}] {x}" for x in against(v["sensitivity"][s], B.study(data, **kw), "own_maker_out" in kw)]
    bad += [f"[without the marked brands] {x}" for x in against(v["sensitivity"]["without the marked brands"], B.study(data, no_brands=marked))]
    tw = B.study(data, writer=B.TWICE)["categories"]
    for c, g in v["sensitivity"]["first group if authors differ twice as much"].items():
        if {key(b) for b in g} != {key(b) for b in tw[c]["top"]}:
            bad.append(f"[0.125] {c}: top, study {g}, second {tw[c]['top']}")
    return m, bad


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--study", required=True)
    a.add_argument("--out", required=True)
    a = a.parse_args()
    S, O = Path(a.study), Path(a.out)
    O.mkdir(parents=True, exist_ok=True)
    raw, coded, names, joins = S / "data/v80_raw.jsonl", S / "data/v80_coded.csv", S / "prereg/names_v0_80.csv", S / "data/joins_v0_80.csv"
    joins = joins if joins.exists() else None
    v = json.loads((S / "data/v80_verdicts.json").read_text(encoding="utf-8"))
    table = list(csv.DictReader(open(S / "data/table_v0_80.csv", encoding="utf-8", newline="")))
    marked = {r["brand"] for r in csv.DictReader(open(S / "prereg/ties_v0_80.csv", encoding="utf-8", newline=""))}
    fault = 0
    for n, (title, read, locked) in enumerate((("the study's names, the locked readings", coded, True), ("the study's names, own readings", coded, False), ("own reader, the locked readings", None, True)), 1):
        B.READ.clear()
        B.READ.update(B.ALL_LOCKED if locked else ())
        data, _ = B.load(raw, names, joins, read)
        m, bad = one_run(data, v, table, marked, printed(coded, joins))
        fault = len(bad) if n == 1 else fault
        json.dump({"run": title, "differences": bad, "result": m}, open(O / f"run{n}.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False, default=lambda x: float(x) if isinstance(x, B.F) else str(x))
        print(f"Run {n} ({title}): {len(bad)} differences. H_NumberOne {m['H_NumberOne']['label']}, H_One {m['H_One']['label']}, check passes: {m['check']['passes']}")
        for x in bad if n == 1 else bad[:25]:
            print("   ", x)
    if v["tests"]["check_holds"]["label"] != "CONFIRMED" and any(r["level_at_the_top"] == "1" or r["named_most"] == "1" for r in table):
        print("NOTE: the check failed, but table_v0_80.csv still marks tops or a brand named most. Section 4 says that nothing is.")
    sys.exit(1 if fault else 0)


if __name__ == "__main__":
    main()
