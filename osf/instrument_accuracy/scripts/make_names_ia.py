#!/usr/bin/env python3
"""make_names_ia.py -- invented brand names by rule (pre-registration section 3.1). No network, no model.

--candidates  writes prereg/name_candidates_ia.csv: OVERSAMPLE x the names needed, in screening order.
--finalize SCREEN.csv  (lock day) takes the web screen's results and keeps the first names that pass, per category and
              form, in candidate order. Refuses if a candidate above the cut has no recorded result.
--order-obscure LIST.csv  (lock day) puts a sourced list (columns substrate,name,...) in its random drawing order.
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
        "v21": ["Cosmetics", "Beauty", "Makeup"], "v22": ["Motors", "Automotive", "Motor Cars"],
        "v23": ["Distillery", "Spirits", "Reserve"]}
FIELDS = ["order", "substrate", "category", "form", "name", "core"]
SCREEN_FIELDS = ["name", "result", "reason", "url", "searches_run", "checked_by", "checked_utc"]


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
    rng = random.Random(K.SEED_NAMES)
    terms, words, used, rows = registry_terms(), dictionary(), set(), []
    for sub in K.SUBS:
        need = K.N_INVENTED[sub] * K.OVERSAMPLE
        made = 0
        while made < need:
            core = rng.choice(ONSET) + rng.choice(VOWEL) + rng.choice(MID) + rng.choice(END)
            if not 6 <= len(core) <= 10 or re.search(r"[^aeiou]{3}", core[2:]) or near_word(core, words):
                continue
            if any(edit_distance(core, t) < 3 for t in terms) or any(edit_distance(core, u) < 3 for u in used):
                continue
            used.add(core)
            form = "bare" if made % 2 == 0 else "cue"
            name = core.capitalize() + ("" if form == "bare" else " " + rng.choice(CUES[sub]))
            made += 1
            rows.append({"order": made, "substrate": sub, "category": K.CATEGORY[sub], "form": form, "name": name,
                         "core": core})
    return rows


def write_csv(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def read_csv(path):
    return list(csv.DictReader(open(path, newline="", encoding="utf-8")))


def finalize(cands, screen):
    """First passing names per category and form, in candidate order."""
    res = {}
    for r in screen:
        if r["result"] not in ("pass", "reject"):
            raise ValueError(f"screen result must be pass or reject: {r}")
        res[r["name"]] = r["result"]
    out = []
    for sub in K.SUBS:
        for form in ("bare", "cue"):
            need, got = K.N_INVENTED[sub] // 2, 0
            for c in cands:
                if c["substrate"] != sub or c["form"] != form or got == need:
                    continue
                if c["name"] not in res:
                    raise ValueError(f"not screened: {c['name']} ({sub}, {form}, order {c['order']})")
                if res[c["name"]] == "pass":
                    out.append(c)
                    got += 1
            if got < need:
                raise ValueError(f"{sub} {form}: {got} of {need} names passed; add candidates (new seed, logged) before the lock")
    return out


def obscure_order(rows):
    """Drawing order within each category; sorted first, so the order of the source file plays no part."""
    out = []
    for s in K.SUBS:
        mine = sorted((r for r in rows if r["substrate"] == s), key=lambda r: r["name"])
        random.Random(f"{K.SEED_OBSCURE}|{s}").shuffle(mine)
        out += mine
    return out


if __name__ == "__main__":
    K.PREREG.mkdir(parents=True, exist_ok=True)
    if sys.argv[1:] == ["--candidates"]:
        rows = candidates()
        write_csv(K.PREREG / "name_candidates_ia.csv", rows, FIELDS)
        write_csv(K.PREREG / "screen_template_ia.csv", [{"name": r["name"]} for r in rows], SCREEN_FIELDS)
        print(len(rows), "candidates")
    elif len(sys.argv) == 3 and sys.argv[1] == "--finalize":
        out = finalize(read_csv(K.PREREG / "name_candidates_ia.csv"), read_csv(sys.argv[2]))
        write_csv(K.PREREG / "names_final_ia.csv", out, FIELDS)
        print(len(out), "names kept")
    elif len(sys.argv) == 3 and sys.argv[1] == "--order-obscure":
        rows = obscure_order(read_csv(sys.argv[2]))
        write_csv(K.PREREG / "obscure_order_ia.csv", rows, list(rows[0]))
        print(len(rows), "names in drawing order")
    else:
        sys.exit(__doc__)
