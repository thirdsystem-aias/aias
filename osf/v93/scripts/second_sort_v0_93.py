"""second_sort_v0_93.py -- the check of our sorting by a separate session that hasn't opened others_v0_93.csv or not_brands_v0_93.csv.

  --sample    writes prereg/second_sort_v0_93.csv: 330 strings (30 a category, seed 930002) from strings_v0_93.csv, with an empty column `brand`.
              The reviewer writes the brand a string names, or "no" if it names none, by section 3 of the registration
  --compare   how often both say "brand" or both say "no", kappa, and the strings on which they differ
"""
import csv
import random
import sys

import config_v0_93 as K
import read_v0_93 as R

F = K.PREREG / "second_sort_v0_93.csv"


def read(p):
    return list(csv.DictReader(p.read_text(encoding="utf-8").splitlines()))


def main():
    if sys.argv[1:] == ["--sample"]:
        if F.exists():
            sys.exit("REFUSED: the sample exists")
        rng, S = random.Random(930002), read(K.PREREG / "strings_v0_93.csv")
        rows = [(c, s) for c in K.CATEGORIES for s in sorted(rng.sample([r["string"] for r in S if r["category"] == c], 30))]
        with open(F, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["category", "string", "brand"])
            w.writerows((c, s, "") for c, s in rows)
        return print(len(rows), "strings")
    rows, nm = read(F), R.load(K.PREREG, K.CATEGORIES)
    if any(not r["brand"].strip() for r in rows):
        sys.exit("REFUSED: some strings aren't sorted yet")
    pairs = [(r, isinstance(nm[r["category"]].one(r["string"]), tuple), r["brand"].strip().lower() != "no") for r in rows]
    n, same = len(pairs), sum(a == b for _, a, b in pairs)
    a, b = sum(x for _, x, _ in pairs) / n, sum(x for _, _, x in pairs) / n
    chance = a * b + (1 - a) * (1 - b)
    print(f"same {same} of {n}; kappa {(same / n - chance) / (1 - chance):.2f}")
    print(sum(nm[r["category"]].one(r["string"]) is None for r in rows), "of them are in none of the files and count here as no brand")
    for r, x, y in pairs:
        if x != y:
            print(r["category"], "|", r["string"], "| ours:", "brand" if x else "no", "| second:", r["brand"])


if __name__ == "__main__":
    main()
