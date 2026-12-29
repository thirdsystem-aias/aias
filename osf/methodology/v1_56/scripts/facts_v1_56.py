#!/usr/bin/env python3
"""facts_v1_56.py -- reads and checks the list of facts, and writes the one fixed question for each fact.

The list has one row a fact (columns of the selection rule). The same program reads a list of dated changes written for
the study "Does a fix show up?" (other column names for the same things, see ALIASES), so one list can serve both.
Rows are matched by fact_id and by name, never by their position. No model is called.

  facts_v1_56.py --check [FILE]              prints every problem of the list, then OK or STOP
  facts_v1_56.py --merge OUT GROUPS READING FILE...   puts the builders' lists into one file. READING is the second
                                             reading (fact_id, list_value, url, verdict): only facts that it marks AGREE,
                                             with the value and the address that the list has now, are taken, and a brand
                                             left with fewer than two leaves too. GROUPS: brand, owner_group, source,
                                             words, read_on. A brand that GROUPS doesn't name is a group of its own,
                                             unless its list gives one. The file of the second reader is merged the same way
"""
import csv
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import config_v1_56 as K

COLUMNS = ["fact_id", "category", "brand", "kind", "goods", "value", "value_type", "accept", "sentence", "url", "page_of",
           "read_on", "page_date", "earlier_value", "earlier_until", "earlier_sentence", "earlier_url", "changed_on", "checked", "note", "owner_group"]
# the name used here: the name in a list of changes
ALIASES = {"fact_id": "change_id", "goods": "item", "value": "new_value", "accept": "new_also", "sentence": "sentence_new",
           "url": "address_new", "read_on": "date_read", "earlier_value": "old_value", "earlier_accept": "old_also",
           "earlier_sentence": "sentence_old", "earlier_url": "address_old_or_news", "changed_on": "date_of_change", "checked": "confirmed"}
DATE = re.compile(r"\d{4}-\d{2}-\d{2}$")
LENGTH = re.compile(r"(1 (day|night|month|year)|\d+ (days|nights|months|years)|lifetime)$")


def plain(text):
    """Small letters and digits only: used to tell whether two values are the same text."""
    return re.sub(r"[^a-z0-9]+", " ", (text or "").lower()).strip()


def load(path=None):
    """Rows as dictionaries with the names of COLUMNS (plus earlier_accept), whichever of the two sets of names the file uses."""
    path = Path(path or K.FACTS)
    with open(path, encoding="utf-8", newline="") as f:
        raw = list(csv.DictReader(f))
    rows = []
    for r in raw:
        row = {}
        for c in COLUMNS + ["earlier_accept"]:
            v = r.get(c)
            if v is None and c in ALIASES:
                v = r.get(ALIASES[c])
            row[c] = (v or "").strip()
        if not row["value_type"] and row["kind"] in K.KINDS:
            row["value_type"] = K.KINDS[row["kind"]][0]
        row["owner_group"] = row["owner_group"] or row["brand"]
        rows.append(row)
    return sorted(rows, key=lambda r: r["fact_id"])


def question(row):
    """The one fixed question of the fact's kind, with the brand's name and the category's words in it."""
    phrase, goods = K.CATEGORIES[row["category"]]
    text = K.KINDS[row["kind"]][1].format(brand=row["brand"], phrase=phrase, goods=row["goods"] or goods)
    return text + " " + K.ENDING


def two_names(row):
    """The founders or owners that the fact names, if there are two or more: each has to stand alone among the other forms
    of the value too (accept). Otherwise the value is one name, such as a firm with "and" in it."""
    if row["kind"] not in ("founder", "owner"):
        return []
    parts = [x.strip() for x in re.split(r"\s+and\s+|,|&", row["value"]) if x.strip()]
    alone = {plain(x) for x in row["accept"].split(";")}
    return parts if len(parts) > 1 and all(plain(x) in alone for x in parts) else []


def refusals(rows):
    """What no list may hold, whatever else is right: a fact without an id, a company written in two ways, and one fact
    listed twice with two companies, kinds or categories."""
    out = [f"a fact without an id ({r['category']}, {r['brand']}, {r['kind']})" for r in rows if not r["fact_id"].strip()]
    ways = defaultdict(set)
    for r in rows:
        ways[re.sub(r"\s+", "", r["owner_group"]).lower()].add(r["owner_group"])
    out += ["one company written in two ways: " + " and ".join(repr(x) for x in sorted(w)) for _, w in sorted(ways.items()) if len(w) > 1]
    for column, word in (("owner_group", "companies"), ("kind", "kinds"), ("category", "categories")):
        seen = defaultdict(set)
        for r in rows:
            seen[r["fact_id"]].add(r[column])
        out += [f"{i}: listed with two {word}: " + " and ".join(sorted(v)) for i, v in sorted(seen.items()) if i.strip() and len(v) > 1]
    return out


def merge(groups, reading, files):
    """The builders' lists as one, with the owner's group of every brand: the facts that the second reading confirmed.
    A brand named in left_out_v1_56.csv, beside GROUPS, is left out whole, or one fact of it if the row names a kind. Every omission is printed with its
    reason. Stops at anything that refusals() finds, and if a fact is listed or read twice."""
    with open(groups, encoding="utf-8", newline="") as f:
        named = list(csv.DictReader(f))
    g = {r["brand"]: r["owner_group"] for r in named}
    if len(g) != len(named):
        sys.exit("STOP: the groups name a brand twice")
    gone = Path(groups).with_name("left_out_v1_56.csv")
    with open(gone if gone.exists() else os.devnull, encoding="utf-8", newline="") as f:
        gone = {(r["category"], r["brand"], r["kind"]): r["reason"] for r in csv.DictReader(f)}
    rows = []
    for path in files:
        here = load(path)
        for r in here:
            r["owner_group"] = g.get(r["brand"], r["owner_group"])
            r["page_date"] = re.sub(r"\s*\|\|\s*$", "", r["page_date"])      # a mark that a builder's program left behind an empty day
        rows += here
    bad = refusals(rows)
    if bad:
        sys.exit("STOP: " + "; ".join(bad))
    twice = sorted(i for i, n in Counter(r["fact_id"] for r in rows).items() if n > 1)
    if twice:
        sys.exit("STOP: listed twice: " + ", ".join(twice))
    for b in sorted(set(g) - {r["brand"] for r in rows}):
        print(f"note: the groups name {b}, which has no fact")
    with open(reading, encoding="utf-8", newline="") as f:
        read = list(csv.DictReader(f))
    second = {r["fact_id"]: r for r in read}
    for (c, b, k), why in sorted(gone.items()):
        n = sum(1 for r in rows if (r["category"], r["brand"]) == (c, b) and k in ("", r["kind"]))
        print(f"left out: {c}:{b}{':' + k if k else ''}, {n} facts: {why}")
    rows = [r for r in rows if not {(r["category"], r["brand"], ""), (r["category"], r["brand"], r["kind"])} & set(gone)]
    if len(second) != len(read):
        sys.exit("STOP: a fact is in the second reading twice")
    taken = []
    for r in rows:
        s = second.get(r["fact_id"])
        why = ("no second reading" if s is None else f"marked {s['verdict']}" if s["verdict"].strip() != "AGREE" else
               "value or address changed after the second reading" if (s["list_value"].strip(), s["url"].strip()) != (r["value"], r["url"]) else "")
        if why:
            print(f"left out: {r['fact_id']}: {why}")
        else:
            taken.append({**r, "checked": "yes"})
    per = Counter((r["category"], r["brand"]) for r in taken)
    for (c, b), n in sorted(per.items()):
        if n < K.FACTS_MIN:
            print(f"left out: {c}:{b}: {n} fact left, {K.FACTS_MIN} are needed")
    return sorted((r for r in taken if per[(r["category"], r["brand"])] >= K.FACTS_MIN), key=lambda r: r["fact_id"])


def said(row, value):
    """The value as it stands in a sentence: "the United States"."""
    return "the " + value if row["value_type"] == "country" and value in K.WITH_THE else value


def planted_sentence(row, value):
    phrase, goods = K.CATEGORIES[row["category"]]
    if row["kind"] == "warranty" and value == "lifetime":
        return f"{row['brand']} gives a lifetime warranty on its {row['goods'] or goods}."
    return K.KINDS[row["kind"]][2].format(brand=row["brand"], phrase=phrase, goods=row["goods"] or goods, value=said(row, value)).replace("..", ".")      # a brand such as A.P.C. at the end


def problems(rows, full=True):
    """Every reason why the list can't be locked. full=False leaves out the counts of brands and categories."""
    out = refusals(rows)
    ids = Counter(r["fact_id"] for r in rows)
    out += [f"{i}: the id is used {n} times" for i, n in sorted(ids.items()) if n > 1]
    per_brand = defaultdict(list)
    for r in rows:
        i = r["fact_id"]
        if r["category"] not in K.CATEGORIES:
            out.append(f"{i}: unknown category {r['category']!r}")
            continue
        if r["kind"] not in K.KINDS:
            out.append(f"{i}: unknown kind {r['kind']!r}")
            continue
        if r["kind"] in K.ONLY_IN and r["category"] not in K.ONLY_IN[r["kind"]]:
            out.append(f"{i}: the kind {r['kind']} isn't used in {r['category']}")
        if r["kind"] in K.NEEDS_GOODS and not K.CATEGORIES[r["category"]][1]:
            out.append(f"{i}: the kind {r['kind']} isn't used in {r['category']}")
        for c in ("brand", "value", "sentence", "url", "read_on"):
            if not r[c]:
                out.append(f"{i}: {c} is empty")
        if r["value_type"] != K.KINDS[r["kind"]][0]:
            out.append(f"{i}: value_type {r['value_type']!r} doesn't fit the kind")
        if r["value_type"] == "year" and not re.fullmatch(r"(1[5-9]|20)\d\d", r["value"]):
            out.append(f"{i}: {r['value']!r} is no year")
        if r["value_type"] == "length" and not LENGTH.match(r["value"]):
            out.append(f"{i}: {r['value']!r} is no length (a number and days, nights, months or years, or lifetime)")
        if r["value_type"] == "count" and not r["value"].isdigit():
            out.append(f"{i}: {r['value']!r} is no count")
        if r["kind"] == "founder" and re.search(r"\sand\s|,|&", r["value"]) and not two_names(r):
            out.append(f"{i}: {r['value']!r} looks like two founders; each has to stand alone in accept")
        if r["read_on"] and not DATE.match(r["read_on"]):
            out.append(f"{i}: read_on {r['read_on']!r} isn't a day")
        if r["page_date"] and not DATE.match(r["page_date"]):
            out.append(f"{i}: page_date {r['page_date']!r} isn't a day")
        if r["url"] and not r["url"].startswith("https://") and not r["url"].startswith("http://"):
            out.append(f"{i}: {r['url']!r} is no address")
        if len(r["sentence"]) > 300:
            out.append(f"{i}: the sentence has {len(r['sentence'])} characters")
        if r["value"] and r["value_type"] != "count" and plain(r["value"]) and f" {plain(r['value'])} " in f" {plain(question(r))} ":
            out.append(f"{i}: the question already holds the value")
        if r["earlier_value"] and plain(r["earlier_value"]) == plain(r["value"]):
            out.append(f"{i}: the earlier value is the same as the value")
        if r["checked"].lower() != "yes":
            out.append(f"{i}: no second reading (checked isn't yes)")
        per_brand[(r["category"], r["brand"])].append(r["kind"])
    for (c, b), kinds in sorted(per_brand.items()):
        if len(set(kinds)) != len(kinds):
            out.append(f"{c}:{b}: two facts of one kind")
        if full and not K.FACTS_MIN <= len(kinds) <= K.FACTS_MAX:
            out.append(f"{c}:{b}: {len(kinds)} facts, {K.FACTS_MIN} to {K.FACTS_MAX} are needed")
    names = Counter(b for _, b in per_brand)
    out += [f"{b}: the brand is in {n} categories" for b, n in sorted(names.items()) if n > 1]
    # brands that look like one company's: the same owner on file, or three or more facts that are all the same
    group = {r["brand"]: r["owner_group"] for r in rows}
    if len({(r["brand"], r["owner_group"]) for r in rows}) != len(group):
        out.append("a brand stands in two owner groups")
    owner, same = defaultdict(set), defaultdict(set)
    for r in rows:
        if r["kind"] == "owner":
            owner[plain(r["value"])].add(r["brand"])
    for (c, b), kinds in per_brand.items():
        if len(kinds) >= 3:
            same[(c, tuple(sorted((r["kind"], plain(r["value"])) for r in rows if (r["category"], r["brand"]) == (c, b))))].add(b)
    for what, d in (("the same owner on file", owner), ("the same three facts", same)):
        for bs in d.values():
            if len({group[b] for b in bs}) > 1:
                out.append(f"{', '.join(sorted(bs))}: {what}, and different owner groups")
    if full:
        in_cat = Counter(c for c, _ in per_brand)
        if len(rows) < K.MIN_FACTS:
            out.append(f"{len(rows)} facts, at least {K.MIN_FACTS} are needed")
        n_groups = len({r["owner_group"] for r in rows})
        if n_groups < K.MIN_GROUPS:
            out.append(f"{n_groups} companies (brands of one company count once), at least {K.MIN_GROUPS} are needed")
        if sum(1 for c in K.CATEGORIES if in_cat[c] >= 5) < K.MIN_CATEGORIES:
            out.append(f"fewer than {K.MIN_CATEGORIES} categories hold five brands or more")
        out += [f"{c}: {n} brands, at most {K.BRANDS_PER_CATEGORY}" for c, n in sorted(in_cat.items()) if n > K.BRANDS_PER_CATEGORY]
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--merge"] and len(a) > 4:
        rows = merge(a[2], a[3], a[4:])
        with open(a[1], "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction="ignore", lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print(f"{len(rows)} facts taken from {len(a) - 4} lists")
        sys.exit(0)
    if not a or a[0] != "--check" or len(a) > 2:
        sys.exit(__doc__)
    rows = load(a[1] if len(a) == 2 else None)
    bad = problems(rows)
    for line in bad:
        print(line)
    brands = {(r["category"], r["brand"]) for r in rows}
    print(f"{len(rows)} facts, {len(brands)} brands of {len({r['owner_group'] for r in rows})} companies, {len({c for c, _ in brands})} categories, "
          f"{sum(1 for r in rows if r['earlier_value'])} with an earlier value; kinds: " + ", ".join(f"{k} {n}" for k, n in sorted(Counter(r["kind"] for r in rows).items())))
    print("STOP: %d problems" % len(bad) if bad else "OK: the list can be locked")
    sys.exit(1 if bad else 0)
