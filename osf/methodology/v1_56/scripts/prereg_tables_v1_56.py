#!/usr/bin/env python3
"""prereg_tables_v1_56.py -- writes the tables of the registration from their files, so that no figure in them is typed:
the list of facts and its counts, the made-up worlds of that list (design/made_up_v1_56_list.csv), the sizes of the list
(against the two plans, r1 and r2) and the cost (prereg/cost_estimate_v1_56.json). It replaces only the text between the
markers and the counts in the row "Design". It stops if the made-up worlds were run on another list.
"""
import csv
import json
import re
from collections import Counter

import config_v1_56 as K
import facts_v1_56 as F
import made_up_v1_56 as M

TEXT = K.PREREG / "PRE_REGISTRATION_v1_56.md"
DESIGN = K.STUDY / "design"


def rows(size):
    with open(DESIGN / f"made_up_v1_56_{size}.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def pct(x, n=0):
    return f"{100 * float(x):.{n}f}%"


def span(rs, col):
    v = sorted(int(r[col]) for r in rs)
    return f"{v[0]}%" if v[0] == v[-1] else f"{v[0]}% to {v[-1]}%"


def made_up():
    rs = rows("list")
    if rs[0]["list_sha256"] != M.list_sum():
        raise SystemExit("STOP: the made-up worlds were run on another list of facts. Run made_up_v1_56.py list again")
    out = ("| Made-up world | Wrong answers | Planted wrong ones caught | Planted right ones flagged | READY / not shown / NOT READY / too few, % | Printed share of wrong minus the true one, points | "
           "Of 100 flags right: true, printed at least | Same verdict, alpha, AC1 |\n|---|---|---|---|---|---|---|---|\n")
    for r in rs:
        printed = r["wrong_printed_minus_true"] != ""
        gap = f"{100 * float(r['wrong_printed_minus_true']):.1f}" if printed else "none printed"
        flags = f"{float(r['flags_right_of_100_true']):.0f}, {float(r['flags_right_at_least_mean']):.0f}" if printed else "none printed"
        out += (f"| {r['world']} | {pct(r['wrong_true'])} | {pct(r['caught_mean'])} | {pct(r['false_mean'], 1)} | {r['READY']} / {r['NOT_SHOWN_READY']} / {r['NOT_READY']} / {r['NOT_ENOUGH']} | "
                f"{gap} | {flags} | {r['same_verdict_mean']}, {r['alpha_mean'] or 'none'}, {r['ac1_mean']} |\n")
    unseen = next(r for r in rs if "didn't plant" in r["world"])
    others = [r for r in rs if r["wrong_range_holds_pct"] and r is not unseen]
    return (f"{rs[0]['runs']} made-up studies a row, each with {rs[0]['brands']} brands of {rs[0]['companies']} companies and {float(rs[0]['facts_mean']):.0f} facts, as in the list.\n\n" + out + f"\nBy row, the range held the true caught share in {span(rs, 'caught_range_holds_pct')} of the made-up studies and the true share of wrong flags in {span(rs, 'false_range_holds_pct')}. "
            f"(It should be at least near 95; {rs[0]['runs']} studies a row leave a few points of noise.) The range printed around the share of wrong answers held the true share in {span(others, 'wrong_range_holds_pct')}, "
            f"and in {unseen['wrong_range_holds_pct']}% in the row with a style we didn't plant. The printed \"at least\" was never above the true figure in {span([r for r in rs if r['flags_right_at_least_holds_pct']], 'flags_right_at_least_holds_pct')} of the studies.")


def size():
    d = [("first plan: 60 brands, 5 facts each", rows("r1")), ("second plan: 56 brands, 2 or 3 facts each", rows("r2"))]
    now = rows("list")
    d.append((f"the list as it is: {now[0]['brands']} brands of {now[0]['companies']} companies", now))
    out = "| Made-up world | List | Facts | Studies that say READY, % | Range around the share of wrong answers, points either way | Of 100 flags right, printed at least |\n|---|---|---|---|---|---|\n"
    wider = []
    for w in ("AIs right 50%, readers agree well", "AIs right 80%, readers agree well", "AIs right 95%, readers agree well", "AIs right 80%, readers agree fairly"):
        rs = [(name, next(r for r in x if r["world"] == w)) for name, x in d]
        for name, r in rs:
            half = f"{100 * float(r['wrong_half_width']):.1f}" if r["wrong_half_width"] else "none printed"
            out += f"| {w} | {name} | {float(r['facts_mean']):.0f} | {r['READY']} | {half} | {float(r['flags_right_at_least_mean'] or 0):.0f} |\n"
        if rs[0][1]["wrong_half_width"] and rs[2][1]["wrong_half_width"]:
            wider.append(float(rs[2][1]["wrong_half_width"]) / float(rs[0][1]["wrong_half_width"]) - 1)
    return out + f"\nAgainst the first plan, the range around the share of wrong answers changes by {100 * min(wider):+.0f}% to {100 * max(wider):+.0f}% in these rows."


def the_list():
    fs = F.load()
    kinds, cats = Counter(r["kind"] for r in fs), Counter(c for c, _ in {(r["category"], r["brand"]) for r in fs})
    named = {"program": "program", "alliance": "alliance", "warranty": "warranty", "returns": "returns", "made": "made", "owner": "owner", "founded": "founded", "home": "home", "founder": "founder"}
    out = "| Kind | Facts |\n|---|---|\n" + "".join(f"| {named[k]} | {kinds[k]} |\n" for k in K.KINDS if kinds[k])
    top = kinds.most_common(3)
    return (out + f"\nThe list holds {counts(fs)}. Brands by category: " + ", ".join(f"{c} {cats[c]}" for c in K.CATEGORIES) +
            f". The three largest kinds ({', '.join(k for k, _ in top)}) are {100 * sum(n for _, n in top) / len(fs):.0f}% of the facts.")


def counts(fs):
    b = {(r["category"], r["brand"]) for r in fs}
    return f"{len(fs)} facts of {len(b)} brands ({len({r['owner_group'] for r in fs})} companies) in {len({c for c, _ in b})} categories"


def cost():
    e = json.loads((K.PREREG / "cost_estimate_v1_56.json").read_text(encoding="utf-8"))
    out = "| Model | Role | Calls | Low | Expected | High |\n|---|---|---|---|---|---|\n"
    for r in e["rows"]:
        out += f"| {r['model']} | {r['role']} | {r['calls']} | ${r['usd']['low']:.2f} | ${r['usd']['expected']:.2f} | ${r['usd']['high']:.2f} |\n"
    out += f"| **Total** | | | **${e['total']['low']:.2f}** | **${e['total']['expected']:.2f}** | **${e['total']['high']:.2f}** |\n"
    out += f"| of which Google | | | ${e['google']['low']:.2f} | ${e['google']['expected']:.2f} | ${e['google']['high']:.2f} |\n"
    return out + f"\nFor {e['facts']} facts. The scripts pause at ${e['pause_usd']:.0f} and never send a request that could take spend past ${e['hard_stop_usd']:.0f}."


if __name__ == "__main__":
    t = TEXT.read_text(encoding="utf-8")
    for name, make in (("list", the_list), ("made_up", made_up), ("size", size), ("cost", cost)):
        pat = re.compile(rf"(<!-- TABLE:{name} -->\n).*?(<!-- /TABLE -->)", re.S)
        if len(pat.findall(t)) != 1:
            raise SystemExit(f"STOP: marker {name} not found once")
        t = pat.sub(lambda m: m.group(1) + make() + "\n" + m.group(2), t)
    t, n = re.subn(r"(\| Design \| )[^,|]*? in \d+ categories", lambda m: m.group(1) + counts(F.load()), t)
    if n != 1:
        raise SystemExit("STOP: the row Design not found once")
    TEXT.write_text(t, encoding="utf-8")
    print("four tables written into", TEXT.name)
