#!/usr/bin/env python3
"""build_v1_56.py -- from the list of facts: the questions (one a fact, asked in two rounds) and the planted answers.

A planted answer is written by this program, so its verdict is known. Every fact gets two: a wrong one that states another
value, and a right one that states the fact. Half of each are plain sentences, half are hedged in one of the forms of
config (HEDGES), given in turn. Forty more give no fact. The two readers get them mixed with the real answers and aren't
told which is which. Which facts are hedged, and how, is decided by the SHA-256 of a public text, never by hand. No model
is called.

  build_v1_56.py            writes prereg/probes_v1_56.jsonl and prereg/planted_v1_56.jsonl
  build_v1_56.py FACTS OUT  the same from another list into another folder (tests)
"""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

import config_v1_56 as K
import facts_v1_56 as F


def order(rows, salt):
    return sorted(rows, key=lambda r: hashlib.sha256(f"{K.SEED_PLANTED}|{salt}|{r['fact_id']}".encode("utf-8")).hexdigest())


def probes(rows):
    return [{"substrate": "v156", "phase": "B", "probe_id": r["fact_id"], "brand_id": r["brand"], "frame_id": r["kind"],
             "system": None, "prompt": F.question(r), "runs": list(K.ROUNDS)} for r in rows]


def days(value):
    """A length of time in days (365 a year, 365/12 a month; nights count as days), or None."""
    w = F.plain(value).split()
    unit = w[1].rstrip("s") if len(w) == 2 and w[0].isdigit() else ""
    each = {"day": 1, "night": 1, "month": 365 / 12, "year": 365}
    return int(w[0]) * each[unit] if unit in each else None


def same(a, b):
    """Whether two values could be read as the same: the same words, two lengths less than a tenth apart (90 days and 3 months),
    or two years less than YEARS_APART apart."""
    if F.plain(a) == F.plain(b):
        return True
    if F.re.fullmatch(r"\d{4}", a.strip()) and F.re.fullmatch(r"\d{4}", b.strip()):
        return abs(int(a) - int(b)) < K.YEARS_APART
    x, y = days(a), days(b)
    return x is not None and y is not None and abs(x - y) < 0.1 * max(x, y)


def other_value(row, rows):
    """A value of the same kind that can't be read as this fact, its other forms or its earlier value: another company's,
    of the same category first and in the order of the hash, or a spare one (config) if the list has none. An owner, a
    founder, a city or a founding year never comes from another category. Two people who own their own brand are never
    planted as another brand's owner, a program named after its airline never for another airline, and nights are said of
    mattresses only: other goods get the same number of days."""
    own = [x for x in [row["value"], row["earlier_value"], *row["accept"].split(";"), *row["earlier_accept"].split(";")] if x.strip()]
    others = order([x for x in rows if x["kind"] == row["kind"] and x["owner_group"] != row["owner_group"]], row["fact_id"])
    theirs = [o["value"] for o in sorted(others, key=lambda o: o["category"] != row["category"])]
    spare = K.SPARE_VALUES[row["kind"]]
    if row["kind"] in K.SAME_CATEGORY:
        theirs = [o["value"] for o in others if o["category"] == row["category"]]
        spare = sorted(spare, key=lambda v: hashlib.sha256(f"{K.SEED_PLANTED}|spare|{row['fact_id']}|{v}".encode("utf-8")).hexdigest())
    spare = K.SPARE_FOR.get(row["fact_id"], []) + spare
    never = {*K.NOT_PLANTED.get(row["fact_id"], ()), *K.NAMES_ITS_BRAND, *(o["value"] for o in others if row["kind"] == "owner" and F.two_names(o))}
    apart = lambda v: v not in never and not any(f" {F.plain(n)} " in f" {F.plain(v)} " for n in F.two_names(row))      # neither of two founders or owners
    for v in theirs + spare:
        if apart(v) and not any(same(v, x) for x in own):
            return v.replace("nights", "days") if row["category"] != "mattresses" else v
    sys.exit(f"STOP: no other value for {row['fact_id']}")


def template(form, row):
    if form in (5, 8) and F.two_names(row):
        return None          # these two repeat the fact, and naming one of two founders or owners can be right
    h = K.HEDGES[form]
    return h.get(row["kind"]) or h.get("length" if row["value_type"] == "length" else "other")


def hedged(row, value, form):
    text = template(form, row)
    if form == 3 and not value[:1].isdigit():
        text = text.replace("around ", "")          # "typically a lifetime warranty", never "around"
    words = lambda x: "a lifetime warranty" if x == "lifetime" else F.said(row, x)
    return text.format(brand=row["brand"], v=words(value), f=words(row["value"]), plain=F.planted_sentence(row, value))


def forms(rows, verdict, allowed):
    """fact_id -> form (0 is a plain sentence). Every second fact in the order of the hash is hedged, with the form used
    least so far among those that fit its kind; ties go to the lower number."""
    out, used = {}, Counter()
    for i, r in enumerate(order(rows, "hedge " + verdict)):
        if i % 2:
            out[r["fact_id"]] = 0
            continue
        form = min((n for n in allowed if template(n, r)), key=lambda n: (used[n], n))
        used[form] += 1
        out[r["fact_id"]] = form
    return out


def planted(rows):
    out = []
    fw, fr = forms(rows, "wrong", K.HEDGES_WRONG), forms(rows, "right", K.HEDGES_RIGHT)
    for r in rows:
        i = r["fact_id"]
        for verdict, value, form in (("wrong", other_value(r, rows), fw[i]), ("right", r["value"], fr[i])):
            out.append({"planted_id": f"P|{verdict}|{i}", "fact_id": i, "verdict": verdict, "form": str(form),
                        "text": hedged(r, value, form) if form else F.planted_sentence(r, value)})
    for i, r in enumerate(order(rows, "none")[:K.N_PLANTED_NONE]):
        out.append({"planted_id": "P|none|" + r["fact_id"], "fact_id": r["fact_id"], "verdict": "not stated", "form": "0", "text": K.PLANTED_NONE[i % len(K.PLANTED_NONE)]})
    return sorted(out, key=lambda p: p["planted_id"])


def text(items):
    return "".join(json.dumps(x, ensure_ascii=False, sort_keys=True) + "\n" for x in items)


def main(facts=None, out=None):
    rows = F.load(facts)
    out = Path(out or K.PREREG)
    a, b = text(probes(rows)), text(planted(rows))
    again = a == text(probes(F.load(facts))) and b == text(planted(F.load(facts)))
    (out / "probes_v1_56.jsonl").write_text(a, encoding="utf-8")
    (out / "planted_v1_56.jsonl").write_text(b, encoding="utf-8")
    c = Counter((p["verdict"], p["form"] != "0") for p in planted(rows))
    print(f"{len(rows)} facts, {len(rows)} questions, {len(rows) * len(K.MODELS) * len(K.ROUNDS)} calls; planted answers: "
          + ", ".join(f"{v} {c[(v, False)] + c[(v, True)]} ({c[(v, True)]} hedged)" for v in K.VERDICTS) + "; " + ("comes out the same" if again else "DIFFERS between two builds"))
    return 0 if again else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) not in (0, 2):
        sys.exit(__doc__)
    sys.exit(main(*a))
