#!/usr/bin/env python3
"""inputs_v1_02.py -- writes prereg/inputs/ratings_v1_02.csv from v0.79's public brand list (branch v0.79, commit 96d85e29), each figure by the NAME
of its column. Run once, before the lock; the file it writes is what counts."""
import csv
import io
import subprocess

import config_v1_02 as K
import materials_v1_02 as M

COLS = ["kind", "brand", "name", "known", "known_raters", "liked", "liked_raters", "regional", "use", "why_not"]


def main():
    t = subprocess.run(["git", "show", "96d85e29:osf/v79/prereg/brands_v0_79.csv"], cwd=K.ROOT, capture_output=True, text=True, check=True).stdout
    src = list(csv.DictReader(io.StringIO(t)))
    s = io.StringIO()
    w = csv.DictWriter(s, COLS, lineterminator="\n")
    w.writeheader()
    for kind, (cat, only, *_) in M.KINDS.items():
        for r in src:
            b = r["brand"]
            if r["category"] == cat and (only is None or b in only):
                w.writerow({"kind": kind, "brand": b, "name": M.SHOWN.get(b, b), **{k: r[k] for k in COLS[3:7]}, "regional": int(b in M.REGIONAL), "use": "no" if b in M.NOT_ASKED else "yes", "why_not": M.NOT_ASKED.get(b, "")})
    (K.PREREG / "inputs" / "ratings_v1_02.csv").write_text(s.getvalue(), encoding="utf-8")
    print(s.getvalue().count("\n") - 1, "brands")


if __name__ == "__main__":
    main()
