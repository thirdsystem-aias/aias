#!/usr/bin/env python3
"""make_names_ia.py -- the invented names by rule, and the draw of obscure real brands (pre-registration section 3).
No network, no model.

--candidates  writes prereg/name_candidates_ia.csv: two candidates for every name needed, in screening order
--finalize    reads prereg/screen_ia.csv (the web screen) and keeps the first names that pass, per category, kind and
              form; refuses if a candidate above the cut has no recorded result. Draws 20 for the pre-registrant's check.
--obscure     draws 25 obscure real brands a category from the sourced pool prereg/obscure_pool_ia.csv
"""
import csv
import json
import random
import re
import sys
import unicodedata

import config_ia as K

ONSET = "b br c d dr f fr g gr h k kr l m n p pr qu r s st t tr v w z th".split()
VOWEL = "a e i o u".split()
MID = "l ll r n nn m v s th nd rr lv rn lt".split()
END = ("a en or an el is on ane ith wick den sen rell ique elle ano era oux ley ett imar avel ander orin unne").split()
CUES = {"v19": ["Audio", "Acoustics", "Sound"], "v20": ["Skincare", "Skin", "Botanicals"],
        "v21": ["Cosmetics", "Beauty", "Makeup"], "v22": ["Motors", "Automotive", "Motor Cars"]}
FIELDS = ["order", "substrate", "category", "kind", "form", "name", "core"]


def fold(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s.lower()) if not unicodedata.combining(c))


def edit_distance(a, b):
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[-1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def registry_terms():
    """Every registry name of the five categories, whole and by word of four letters or more, folded."""
    out = set()
    for line in K.PROBES_T5.read_text(encoding="utf-8").splitlines():
        p = json.loads(line)
        if p["phase"] == "A":
            n = fold(p.get("brand") or p["brand_id"])
            out.add(n)
            out |= {w for w in re.findall(r"[a-z0-9]+", n) if len(w) >= 4}
    return out


def dictionary():
    try:
        return {w.strip().lower() for w in open("/usr/share/dict/words", encoding="utf-8")}
    except OSError:
        sys.exit("dictionary /usr/share/dict/words missing: the candidate list is not reproducible without it")


def near_word(w, words):
    """True if w is a dictionary word or one edit away from one."""
    if w in words:
        return True
    abc = "abcdefghijklmnopqrstuvwxyz"
    for i in range(len(w) + 1):
        a, b = w[:i], w[i:]
        if b and (a + b[1:] in words or any(a + c + b[1:] in words for c in abc)):
            return True
        if any(a + c + b in words for c in abc):
            return True
    return False


def candidates():
    """Coined names: the r1 draw (seed 95001), 60 a category."""
    rng = random.Random(K.SEED_NAMES)
    terms, words, used, rows = registry_terms(), dictionary(), set(), []
    for sub in K.SUBS:
        made = 0
        while made < 2 * K.N_KIND:
            core = rng.choice(ONSET) + rng.choice(VOWEL) + rng.choice(MID) + rng.choice(END)
            if not 6 <= len(core) <= 10 or re.search(r"[^aeiou]{3}", core[2:]) or near_word(core, words):
                continue
            if any(edit_distance(core, t) < 3 for t in terms) or any(edit_distance(core, u) < 3 for u in used):
                continue
            used.add(core)
            form = "bare" if made % 2 == 0 else "cue"
            name = core.capitalize() + ("" if form == "bare" else " " + rng.choice(CUES[sub]))
            made += 1
            rows.append({"order": made, "substrate": sub, "category": K.CATEGORY[sub], "kind": "coined", "form": form,
                         "name": name, "core": core})
    return rows


SURNAMES = ("Harlow Finch Aldous Pemberton Whitlock Thackeray Renshaw Colby Marlowe Tennant Ashdown Winslow Kendrick Lovell "
            "Farraday Holloway Prescott Garrick Ellery Stanhope Merrick Wexford Dunmore Halstead Corbin Radley Sumner Tolliver "
            "Beckwith Calloway").split()
PLACE_A = "North East West Stone Ash Elm Birch Raven Heather Clay Fern Gray Marsh Thorn Silver Wren Alder Hazel Amber Frost".split()
PLACE_B = "vale mere field haven brook ridge combe holt gate moor cross bury ford wick stead".split()
WORD_A = ("Copper Quiet Velvet Paper Crooked Second Hollow Golden Slow Little Bright Plain Iron Early Distant Gentle Painted "
          "Woven Lucky Humble").split()
WORD_B = ("Lantern Orchard Harbor Kettle Sparrow Compass Thimble Meadow Anchor Button Candle Ladder Pebble Willow Feather Garden "
          "Ribbon Bridge Basket Window").split()
PATTERNS = ["surnames", "place", "words"]


def plausible():
    """Plausible names: two surnames, a made-up place, or two ordinary words, plus the category word. The three patterns
    alternate. A name is dropped if one of its words is in a registry name or its parts were used three times already."""
    rng, terms, rows, seen = random.Random(K.SEED_PLAUSIBLE), registry_terms(), [], set()
    for sub in K.SUBS:
        made, used = 0, {}
        while made < 2 * K.N_KIND:
            pat = PATTERNS[made % 3]
            if pat == "surnames":
                a, b = rng.sample(SURNAMES, 2)
                core = f"{a} & {b}"
            elif pat == "place":
                a, b = rng.choice(PLACE_A), rng.choice(PLACE_B)
                core = a + b
            else:
                a, b = rng.choice(WORD_A), rng.choice(WORD_B)
                core = f"{a} {b}"
            if core in seen or fold(core) in terms or {fold(a), fold(b)} & terms or used.get(a, 0) + used.get(b, 0) > 3:
                continue
            seen.add(core)
            used[a], used[b] = used.get(a, 0) + 1, used.get(b, 0) + 1
            made += 1
            rows.append({"order": made, "substrate": sub, "category": K.CATEGORY[sub], "kind": "plausible", "form": pat,
                         "name": core + " " + rng.choice(CUES[sub]), "core": core})
    return rows


def write_csv(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def read_csv(path):
    return list(csv.DictReader(open(path, newline="", encoding="utf-8")))


def finalize(cands, screen):
    """First passing names per category, kind and form (15 per form for coined names, 10 per pattern for plausible ones)."""
    res = {}
    for r in screen:
        if r["result"] not in ("pass", "reject"):
            raise ValueError(f"screen result must be pass or reject: {r}")
        res[r["name"]] = r["result"]
    out = []
    for sub in K.SUBS:
        for kind, fs in (("coined", ("bare", "cue")), ("plausible", PATTERNS)):
            for form in fs:
                need, got = K.N_KIND // len(fs), 0
                for c in cands:
                    if (c["substrate"], c["kind"], c["form"]) != (sub, kind, form) or got == need:
                        continue
                    if c["name"] not in res:
                        raise ValueError(f"not screened: {c['name']} ({sub}, {form}, order {c['order']})")
                    if res[c["name"]] == "pass":
                        out.append(c)
                        got += 1
                if got < need:
                    raise ValueError(f"{sub} {form}: {got} of {need} names passed; add candidates before the lock")
    return out


def draw_obscure(pool):
    """First N_OBSCURE eligible names per category in a seeded order; sorted first, so the source's own order plays no part."""
    out = []
    for s in K.SUBS:
        mine = sorted((r for r in pool if r["substrate"] == s), key=lambda r: r["name"])
        random.Random(f"{K.SEED_OBSCURE}|{s}").shuffle(mine)
        got = [r for r in mine if r["eligible"] == "yes"][:K.N_OBSCURE]
        if len(got) != K.N_OBSCURE:
            raise ValueError(f"obscure pool too small: {s}")
        out += got
    return out


if __name__ == "__main__":
    K.PREREG.mkdir(parents=True, exist_ok=True)
    if sys.argv[1:] == ["--candidates"]:
        rows = candidates() + plausible()
        write_csv(K.PREREG / "name_candidates_ia.csv", rows, FIELDS)
        print(len(rows), "candidates")
    elif sys.argv[1:] == ["--finalize"]:
        out = finalize(read_csv(K.PREREG / "name_candidates_ia.csv"), read_csv(K.PREREG / "screen_ia.csv"))
        write_csv(K.PREREG / "names_final_ia.csv", out, FIELDS)
        pick = random.Random(K.SEED_CHECK20).sample(out, 20)
        write_csv(K.PREREG / "check20_ia.csv", [{"name": r["name"], "category": r["category"]} for r in pick],
                  ["name", "category", "in_use_yes_no", "note"])
        print(len(out), "names kept; 20 drawn for the pre-registrant's check")
    elif sys.argv[1:] == ["--obscure"]:
        out = draw_obscure(read_csv(K.PREREG / "obscure_pool_ia.csv"))
        write_csv(K.PREREG / "obscure_final_ia.csv", out, list(out[0]))
        print(len(out), "obscure real brands")
    else:
        sys.exit(__doc__)
