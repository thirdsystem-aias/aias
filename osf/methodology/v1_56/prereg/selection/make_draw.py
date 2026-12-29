#!/usr/bin/env python3
"""Draw order of the brands for the study "Accuracy".

Reads two files that were registered for v0.80 before any answer existed
(tag v0.80-prereg-r1): the list of brands and spellings, and the list of ties.
Writes DRAW_ORDER.csv: for each of the ten categories, every brand of the
registered list in a fixed order. The order is the SHA-256 of
"SEED|category|brand", so anybody can check it without our program.

No answer of any study is read. No model is called.

Use: python make_draw.py NAMES_CSV TIES_CSV OUT_CSV
"""
import csv
import hashlib
import sys

SEED = "accuracy-draw-2026-12-26"

SHA_NAMES = "7cd8590c554450916f1e5a8a1405ff285891c53993277095893560cd36f27d1f"
SHA_TIES = "ebeb2d8657e65f05c68e285947e1edcc751a03e1b9aeb315cb14a60aeff1b187"

# The ten categories, by their key in the registered list.
CATEGORIES = ["mattresses", "cookware", "luggage", "running", "jeans",
              "jackets", "dogfood", "chocolate", "airlines", "insurance"]

# Chocolate and packaged coffee have the same five kinds of fact, and one of
# them stays: the one with the lower SHA-256 of "SEED|category|NAME".
ONE_OF_TWO = ("chocolate", "coffee")

# Brands that v0.80's registration, part 8 ("Owners"), names as belonging to a
# company with a tie, and that company where the list holds it as a brand.
# Only those of the ten categories are listed.
OWNED_BY_TIED = {
    "American Tourister": "Samsonite", "TUMI": "Samsonite", "B\u00e9is": "Samsonite",
    "Purina": "Nestl\u00e9", "Purina Pro Plan": "Nestl\u00e9", "Purina ONE": "Nestl\u00e9",
    "Nestl\u00e9": "Nestl\u00e9",
}

# Smart beds, named in the instruction for this study.
SMART_BEDS = {"Sleep Number", "Eight Sleep"}

# The own labels of the three stores that carry a mark in the list of ties,
# where the registered list holds them in one of the ten categories.
RETAILER_LABELS = {
    "Kirkland Signature": "Costco", "Costco/CONNECT": "Costco",
    "Time and Tru": "Walmart", "Allswell": "Walmart",
}


def sha_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def key(category, brand):
    text = "%s|%s|%s" % (SEED, category, brand)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main(names_csv, ties_csv, out_csv):
    if sha_file(names_csv) != SHA_NAMES:
        sys.exit("STOP: the list of brands is not the registered file")
    if sha_file(ties_csv) != SHA_TIES:
        sys.exit("STOP: the list of ties is not the registered file")
    with open(ties_csv, encoding="utf-8", newline="") as f:
        tied = {r["brand"]: r["mark"] for r in csv.DictReader(f)}
    brands = {}
    with open(names_csv, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            brands.setdefault(r["category"], set()).add(r["brand"])
    keys = {c: hashlib.sha256(("%s|category|%s" % (SEED, c)).encode("utf-8")).hexdigest()
            for c in ONE_OF_TWO}
    kept = min(ONE_OF_TWO, key=lambda c: keys[c])
    if kept not in CATEGORIES or any(c in CATEGORIES for c in ONE_OF_TWO if c != kept):
        sys.exit("STOP: the list of categories does not match the hash rule")
    print("of %s and %s the hash keeps: %s" % (ONE_OF_TWO[0], ONE_OF_TWO[1], kept))
    rows = []
    for cat in CATEGORIES:
        if cat not in brands:
            sys.exit("STOP: category missing in the registered list: " + cat)
        ordered = sorted(brands[cat], key=lambda b: (key(cat, b), b))
        place = 0
        for b in ordered:
            if b in tied:
                status, why = "out", "mark %s in the registered list of ties" % tied[b]
            elif b in OWNED_BY_TIED:
                status, why = "out", "owner with a tie in v0.80, part 8: " + OWNED_BY_TIED[b]
            elif b in SMART_BEDS:
                status, why = "out", "smart bed"
            elif b in RETAILER_LABELS:
                status, why = "out", "own label of a retailer with a mark: " + RETAILER_LABELS[b]
            else:
                status, why = "candidate", ""
            if status == "candidate":
                place += 1
                rows.append([cat, place, b, status, why, key(cat, b)[:16]])
            else:
                rows.append([cat, "", b, status, why, key(cat, b)[:16]])
    with open(out_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["category", "place", "brand", "status", "reason", "key16"])
        w.writerows(rows)
    for cat in CATEGORIES:
        n_c = sum(1 for r in rows if r[0] == cat and r[3] == "candidate")
        n_o = sum(1 for r in rows if r[0] == cat and r[3] == "out")
        first = [r[2] for r in rows if r[0] == cat and r[3] == "candidate"][:8]
        print("%-11s candidates %2d, out %2d, first eight: %s" % (cat, n_c, n_o, "; ".join(first)))
    print("rows", len(rows), "sha256", sha_file(out_csv))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3])
