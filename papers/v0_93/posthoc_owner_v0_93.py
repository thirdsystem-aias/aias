#!/usr/bin/env python3
"""posthoc_owner_v0_93.py -- a check made after the count, outside the registration: how much hangs on the rule that a short entry with a listed name
counts for the listed brand alone ("Hampton by Hilton" for Hilton)?

  python3 posthoc_owner_v0_93.py        reads the pinned answers with the study's own reader, scorer and files of names, and writes posthoc_owner_v0_93.json

Four readings of a hotel's name. Nothing else changes, and the first has to give the published figures or the program stops.
  as counted                      the registered rule
  chain before "by" its owner     "Hampton by Hilton" is read as Hampton, "Courtyard by Marriott" as Courtyard
  chain with its owner, any form  the same for "Holiday Inn Express (IHG)", "Marriott Courtyard" and "JW Marriott"
  every chain apart               also chains whose own name holds the owner's: Hyatt Place, Hilton Garden Inn, Best Western Plus
In every category it also counts the entries that open with a brand outside the list and count for a listed one. In clothing it also counts
Nordstrom Rack and Saks OFF 5TH as stores of their own, since their names hold a listed one as Hyatt Place does."""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[1] / "osf/v93"
sys.dont_write_bytecode = True
sys.path.insert(0, str(STUDY / "scripts"))
import config_v0_93 as K  # noqa: E402
import read_v0_93 as R  # noqa: E402
import score_v0_93 as S  # noqa: E402

OWNER = r"(?:Hilton|Marriott|IHG|Wyndham|Hyatt|Choice(?: Hotels)?|Sonesta|Best Western)"
END = OWNER + r"(?: Hotels| International)?$"
BY = re.compile(r"^(.+?),?\s+by\s+" + END, re.I)
ANY = re.compile(r"^(.+?)\s*(?:,?\s+by\b|\u2014|\s-|,|/)\s*" + END, re.I)
FRONT = re.compile("^" + OWNER + r"(?:'s?)?\s+(.+)$", re.I)
APART = re.compile(r"\b(Hyatt Place|Hilton Garden Inn|Hyatt Regency|Best Western (?:Plus|Premier)|Park Hyatt|Hyatt House|Grand Hyatt|Hyatt Centric|Sonesta (?:Simply Suites|Select|ES))\b", re.I)
RACK = re.compile(r"\b(Nordstrom Rack|Saks OFF 5TH)\b", re.I)
READINGS = ("as counted", "chain before \"by\" its owner", "chain with its owner, any form", "every chain apart")
first = R.Names._one


class Reading:
    how, hotel, clothes = 0, None, None


def one(self, s):
    r = first(self, s)
    m = RACK.search(s) if self is Reading.clothes else None
    if m:
        return m.group(1).title(), False
    if not Reading.how or self is not Reading.hotel or not (isinstance(r, tuple) and r[1]) or R.key(s) in self.brand:
        return r
    m = (BY if Reading.how == 1 else ANY).match(s.strip()) or (FRONT.match(s.strip()) if Reading.how > 1 else None)
    x = first(self, m.group(1)) if m else None
    if isinstance(x, tuple) and not x[1]:
        return x
    if Reading.how > 1 and re.match(r"JW Marriott\b", s.strip(), re.I):
        return "JW", False
    m = APART.search(s) if Reading.how == 3 else None
    return (m.group(1).title(), False) if m else r


def opens(nm, s):
    """The brand outside the list that opens a string, found as the reader finds one"""
    w = R.words(s)
    w = w[1:] if w[:1] == ["the"] and len(w) > 1 else w
    for n in range(len(w), 0, -1):
        k = "".join(w[:n])
        if k in nm.brand and not nm.is_listed[k] and (k not in nm.exact or set(w[n:]) <= R.OWN | {"by"} | set(R.words("Hilton Marriott IHG Wyndham Hyatt"))):
            return nm.brand[k]
    return None


def main():
    R.Names._one = one
    raw, owned, out = [x for x in S.raw()], S.owners(), {}
    names = R.load(K.PREREG, K.CATEGORIES)
    both = {c: Counter() for c in K.CATEGORIES}
    entries = Counter()
    for s, c, q, m, run, text in raw:                                       # every category, by the registered rule
        if S.part(s) == "main":
            for p, r in R.entries(text, names[c])[0]:
                if isinstance(r, tuple):
                    entries[c] += 1
                    if r[1] and R.key(p) not in names[c].brand and opens(names[c], p):
                        both[c][opens(names[c], p)] += 1
    public = json.loads((STUDY / "data/v93_counts.json").read_text(encoding="utf-8"))["categories"]["HOT"]
    for i, title in enumerate(READINGS):
        Reading.how, Reading.hotel = i, (nm := R.load(K.PREREG, K.CATEGORIES)["HOT"])
        rows = []
        for s, c, q, m, run, text in raw:
            if c == "HOT":
                L, U, X, how = R.recommended(text, nm)
                rows.append({"study": s, "part": S.part(s), "category": c, "question": q, "model": m, "run": run, "how": how, "listed": L, "unlisted": U, "unknown": X})
        v, P = S.one_category(rows, owned["HOT"])
        if not i and any(abs(v[k] - public[k]) > 1e-12 for k in ("cover", "low", "high")):
            sys.exit("STOP: the registered rule doesn't give the published figure")
        five = sorted((p for p in P if not p["listed"]), key=lambda p: -p["share"])[:5]
        every = sum(p["share"] for p in P)
        out[title] = {**{k: v[k] for k in ("cover", "low", "high", "names", "unlisted_in_open_top_5", "unlisted_in_open_top_10", "places_lost_by_listed_top_10_median", "answers_without_a_listed_brand")},
                      "with_the_owners_smaller_brands": v["with_the_owners_smaller_brands"]["cover"], "by_ai": {m: x["cover"] for m, x in v["by_ai"].items()}, "by_study": {m: x["cover"] for m, x in v["by_study"].items()}, "v1.44_by_ai": {m: x["cover"] for m, x in v["v1.44_by_ai"].items()},
                      "cover_if_the_list_held_five_more": (sum(p["share"] for p in P if p["listed"]) + sum(p["share"] for p in five)) / every,
                      "first_ten": [[p["brand"], p["listed"], round(p["share"], 4)] for p in P if p["place_open"] <= 10]}
    Reading.how, Reading.clothes = 0, (nm := R.load(K.PREREG, K.CATEGORIES)["APR"])
    rows = []
    for s, c, q, m, run, text in raw:
        if c == "APR" and S.part(s) == "main":
            L, U, X, how = R.recommended(text, nm)
            rows.append({"study": s, "part": "main", "category": c, "question": q, "model": m, "run": run, "how": how, "listed": L, "unlisted": U, "unknown": X})
    apart = {k: S.one_category(rows, {})[0][k] for k in ("cover", "low", "high")}
    res = {"note": "Made after the count and outside the registration. The published figures are the first reading.", "hotels": out, "clothing_with_nordstrom_rack_and_saks_off_5th_apart": apart,
           "entries_that_open_with_a_brand_outside_the_list_and_count_for_a_listed_one": {K.CATEGORIES[c]: {"entries": sum(both[c].values()), "of": entries[c]} for c in K.CATEGORIES}}
    (HERE / "posthoc_owner_v0_93.json").write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for k, x in out.items():
        print(k, f"{100 * x['cover']:.1f} ({100 * x['low']:.1f} to {100 * x['high']:.1f})", {m: round(100 * y) for m, y in x["by_ai"].items()}, "five more", round(100 * x["cover_if_the_list_held_five_more"]), x["first_ten"][:6])
    print("clothing apart", apart)
    print(res["entries_that_open_with_a_brand_outside_the_list_and_count_for_a_listed_one"])


if __name__ == "__main__":
    main()
