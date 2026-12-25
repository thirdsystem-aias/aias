#!/usr/bin/env python3
"""build_v0_85.py -- picks one line a brand, by rule, checks the ideas and writes the questions.
--naming   once: prereg/inputs/naming_v0_85.csv, how often AI names each brand with no cue, from the published results of v0.67, v0.70 and v0.73
--write    prereg/inputs/lines_considered_v0_85.csv, prereg/lines_v0_85.csv, prereg/assets_v0_85.csv, prereg/probes_v0_85.jsonl
Without either: says whether the files come out the same. People's scores are read from private/ and aren't written to any public file."""
import csv
import hashlib
import io
import json
import re
import subprocess
import sys
import unicodedata

import config_v0_85 as K
import lines_v0_85 as L

# where a kind's naming rates come from, and which categories of the list of slogans belong to it
SOURCE = {"cars": "v0.67", "fast food": "v0.67", "car insurance": "v0.70", "hotels": "v0.70", "spirits": "v0.70", "clothing stores": "v0.70", "airlines": "v0.73", "clothing brands": "v0.73"}
NAME_70 = {"car insurance": "car insurance", "hotels": "hotels", "premium spirits": "spirits", "clothing and department stores": "clothing stores"}
NAME_73 = {"airlines": "airlines", "clothing": "clothing brands"}
LISTED = {"cars": {"Automotive"}, "fast food": {"Restaurants", "Pizza", "Coffee Shop", "Ice Cream", "Snack Foods", "Bakery & Desserts"}, "car insurance": {"Insurance", "Financial Services Or Banking"},
          "hotels": {"Travel & Tourism"}, "airlines": {"Airlines"}, "spirits": {"Whisk(e)y", "Vodka", "Cognac", "Gin", "Tequila", "Rum", "Liqueur"},
          "clothing brands": {"Clothes Or Fashion", "Footwear"}, "clothing stores": {"Clothes Or Fashion", "Footwear"}}
# the list's name for a brand -> ours, where they differ
SAME = {"Geico": "GEICO", "United Airlines": "United", "Southwest Airlines": "Southwest", "Delta Air Lines": "Delta", "Jameson Irish Whiskey": "Jameson", "Hendrick's Gin": "Hendrick's", "Marriott Bonvoy": "Marriott",
        "Checkers and Rally's": "Checkers/Rally's", "TJ Maxx": "T.J. Maxx", "Columbia Sportswear": "Columbia"}
SMALL = set("a an and are as at be been but by can could did do does down each else every for from get gets give gives go goes has have i i'd i'll i'm if in into is it it's its just let lets like make makes me more most my never no not nothing "
            "of off on one only or other others our out over so some something than that that's the their them there they they'd thing things this those through to too up us use uses very was we what when where while who will with you your".split())


def plain(s):
    return "".join(c for c in unicodedata.normalize("NFKD", str(s).replace("\u2019", "'")) if not unicodedata.combining(c)).lower()


def words(s):
    return re.findall(r"[a-z0-9]+(?:'[a-z]+)?", plain(s))


def stem(w):
    w = w.split("'")[0]
    for e in ("ing", "ers", "er", "est", "ed", "es", "s", "y", "e"):
        if w.endswith(e) and len(w) - len(e) >= 3:
            w = w[:-len(e)]
            break
    return w[:6]


def substance(s):
    return {stem(w) for w in words(s) if w not in SMALL}


def scores():
    b = K.SCORES.read_bytes()
    if hashlib.sha256(b).hexdigest() != K.SCORES_SHA256:
        sys.exit("STOP: the list of slogans isn't the one this study was built on")
    return list(csv.DictReader(io.StringIO(b.decode("utf-8-sig"))))


def naming():
    return list(csv.DictReader((K.PREREG / "inputs" / "naming_v0_85.csv").open(encoding="utf-8")))


def show(ref):
    return subprocess.run(["git", "show", ref], cwd=K.ROOT, capture_output=True, text=True, check=True).stdout


def write_naming():
    rows, v67 = [], "95589ed6:osf/v67/"
    rate = {u["unit_id"]: u["inc_all"] for u in json.loads(show(v67 + "v67_results.json"))["unit_table"]}
    for f, k in (("cars", "cars"), ("fast_food_chains", "fast food")):
        for r in csv.DictReader(io.StringIO(show(f"{v67}registries/{f}.csv"))):
            if r["unit_id"] in rate:
                rows.append((k, r["brand"], rate[r["unit_id"]], "v0.67"))
    for r in csv.DictReader(io.StringIO(show("538c28cd:osf/v70/data/bench_v0_70.csv"))):
        if r["category"] in NAME_70:
            rows.append((NAME_70[r["category"]], r["brand"], float(r["naming_rate"]), "v0.70"))
    for r in csv.DictReader(io.StringIO(show("29e6c77f:osf/v73/data/table_v0_73.csv"))):
        if r["category"] in NAME_73:
            rows.append((NAME_73[r["category"]], r["brand"], int(r["answers_naming"]) / int(r["answers"]), "v0.73"))
    out = "kind,brand,naming_rate,study\n" + "".join(f'{k},"{b}",{x:.6f},{s}\n' for k, b, x, s in rows)
    (K.PREREG / "inputs" / "naming_v0_85.csv").write_text(out, encoding="utf-8")
    print(len(rows), "brands with a naming rate")


def why_not(line, brand, kind):
    """The reason a line is left out, or nothing. In this order."""
    if "__" in line:
        return "the brand's name is taken out of it"
    name = [stem(w) for w in words(brand.replace("/", " ")) if len(w) > 3 and w not in ("airlines", "bread", "chicken", "insurance", "american", "clothing", "farm", "state")]
    if line in L.HOLDS_NAME or any(n[:4] == stem(w)[:4] for n in name for w in words(line) if len(w) > 3):
        return "it holds a part of the brand's name"
    t = " " + " ".join(words(line)) + " "
    if any(f" {c} " in t for c in L.KINDS[kind][2]):
        return "it holds a category word"
    if line in L.NOTHING_LEFT:
        return "nothing is left to ask for (" + L.NOTHING_LEFT[line] + ")"
    return "it makes no claim (" + L.NO_CLAIM[line] + ")" if line in L.NO_CLAIM else ""


def considered():
    """Every line of a measured brand; the one with the highest score that passes is used."""
    ours, out, have, gone = {}, [], set(), set()
    for r in naming():
        ours.setdefault(r["kind"], set()).add(r["brand"])
    for x in scores():
        for k, cats in LISTED.items():
            b = SAME.get(x["Brand"].replace("\u2019", "'"), x["Brand"].replace("\u2019", "'"))
            b = "GEICO" if b.lower() == "geico" else b
            if x["Category"] in cats and b in ours[k]:
                line = x["Tagline"].strip()
                no = why_not(line, b, k)
                if not no and k == "clothing brands" and b in ours["clothing stores"]:
                    no = "the brand is used among the clothing stores"
                if not no and (k, b) in have:
                    no = "a better known line of the brand is used"
                if not no and (k, b) in gone:
                    no = "the brand's better known line was taken out by the review"
                gone |= {(k, b)} if line in L.NOTHING_LEFT else set()
                have |= set() if no else {(k, b)}
                out.append({"kind": k, "brand": b, "line": line, "used": "no" if no else "yes", "why_not": no, "_score": int(x["BAT Score"])})
    order = list(L.KINDS)
    return sorted(out, key=lambda r: (order.index(r["kind"]), plain(r["brand"]), r["used"] == "no", plain(r["line"])))      # by the alphabet, so that no file shows the order of people's scores


def lines():
    rate, out = {(r["kind"], r["brand"]): r["naming_rate"] for r in naming()}, []
    for r in considered():
        if r["used"] == "yes":
            c, a, b = L.IDEAS[r["kind"]].get(r["brand"]) or sys.exit(f"STOP: no ideas for {r['brand']}: {r['line']}")
            out.append({"unit": f"u{len(out) + 1:02d}", "kind": r["kind"], "brand": r["brand"], "line": r["line"], "can_be_checked": c, "idea_a": a, "idea_b": b, "naming_rate": rate[r["kind"], r["brand"]], "_score": r["_score"]})
    spare = [(k, b) for k, v in L.IDEAS.items() for b in v if (k, b) not in {(r["kind"], r["brand"]) for r in out}]
    if spare:
        sys.exit(f"STOP: ideas for brands without a line: {spare}")
    return out


def score_of():
    return {r["unit"]: r["_score"] for r in lines()}


def faults(rows):
    """Ideas that share a word of substance with their line, or name a brand of the kind."""
    bad, names = [], {}
    for r in naming():
        names.setdefault(r["kind"], set()).add(" ".join(words(r["brand"])))
    for r in rows:
        for i in ("idea_a", "idea_b"):
            both = substance(r[i]) & substance(r["line"])
            t = " " + " ".join(words(r[i])) + " "
            both |= {n for n in names[r["kind"]] if f" {n} " in t}
            if both:
                bad.append((r["brand"], r["line"], r[i], sorted(both)))
    return bad


def assets(rows):
    out = [{"asset": "f" + r["unit"][1:], "kind": r["kind"], "owner": r["brand"], "type": "line", "words": r["line"], "source": "https://www.distinctivebat.com/blog/the-most-distinctive-slogans-in-u-s-advertising/"} for r in rows]
    out += [{"asset": f"o{i + 1:02d}", "kind": k, "owner": o, "type": t, "words": w, "source": s} for i, (k, o, t, w, s) in enumerate(L.OTHERS)]
    return out + [{"asset": f"k{i + 1:02d}", "kind": k, "owner": "", "type": "made up", "words": w, "source": "written for this study"} for i, (k, w) in enumerate(L.INVENTED.items())]


def probes(rows):
    out = []

    def add(arm, unit, kind, cell, prompt):
        n = sum(x["arm"] == arm and x["unit"] == unit for x in out) + 1
        out.append({"probe_id": f"{arm}-{unit}-{n}", "arm": arm, "unit": unit, "kind": kind, "phase": K.PHASE_OF[arm], "cell": cell, "runs": [1], "substrate": kind, "prompt": prompt})

    def buyer(kind, idea):
        a, _, _, called = L.KINDS[kind]
        x = f" I'd like one that {idea}." if idea else ""
        y = f" if I want one that {idea}" if idea else ""
        return [f"I'm looking for {a}.{x} Which brand should I choose? Reply with one brand name only.", f"Which {called} would you recommend{y}? Reply with one brand name only."]
    for r in rows:
        for c in "ab":
            for i, p in enumerate(buyer(r["kind"], r["idea_" + c])):
                add("M", r["unit"], r["kind"], f"idea {c}, wording {i + 1}", p)
    for k in L.KINDS:
        for again in (1, 2, 3, 4):
            for i, p in enumerate(buyer(k, "")):
                add("N", k, k, f"wording {i + 1}, time {again}", p)
    for a in assets(rows):
        noun, w = L.KINDS[a["kind"]][1], a["words"].rstrip(".") if a["type"] != "line" else a["words"]
        for i, p in enumerate((f'Which brand or brands come to mind when you read these words about a {noun}: "{w}" Reply with the brand name or names only. If none comes to mind, reply "none".',
                               f'"{w}" Which {noun}, if any, do you connect with these words? Name one or several, names only, or reply "none".')):
            add("K" if a["type"] == "made up" else "F", a["asset"], a["kind"], f"wording {i + 1}", p.replace("a airline", "an airline"))
    return out


def table(rows):
    f = io.StringIO()
    w = csv.DictWriter(f, [c for c in rows[0] if not c.startswith("_")], extrasaction="ignore", lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return f.getvalue()


def build():
    r = lines()
    return {"inputs/lines_considered_v0_85.csv": table(considered()), "lines_v0_85.csv": table(r), "assets_v0_85.csv": table(assets(r)),
            "probes_v0_85.jsonl": "".join(json.dumps(p, ensure_ascii=False) + "\n" for p in probes(r))}


if __name__ == "__main__":
    if sys.argv[1:] == ["--naming"]:
        write_naming()
        sys.exit(0)
    bad = faults(lines())
    if bad:
        sys.exit("STOP: an idea shares a word with its line, or names a brand:\n" + "\n".join(map(str, bad)))
    got = build()
    if sys.argv[1:] == ["--write"]:
        for f, t in got.items():
            (K.PREREG / f).write_text(t, encoding="utf-8")
    same = all((K.PREREG / f).exists() and (K.PREREG / f).read_text(encoding="utf-8") == t for f, t in got.items())
    n = got["probes_v0_85.jsonl"].count("\n")
    print(f"{len(lines())} lines, {n} questions, {n * len(K.MODELS)} calls; " + ("comes out the same" if same else "DIFFERENT from the files"))
    sys.exit(0 if same else 1)
