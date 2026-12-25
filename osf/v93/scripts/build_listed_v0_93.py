"""build_listed_v0_93.py -- prereg/listed_v0_93.csv: every name that the program's own readers accept for a listed brand.
v0.75's file for five categories, v0.44's registries for six more. Opens no answer."""
import csv
import io
import subprocess

import config_v0_93 as K


def show(ref):
    return subprocess.run(["git", "-C", str(K.ROOT), "show", ref], capture_output=True, check=True).stdout.decode("utf-8-sig")


def main():
    out = [(r["category"], r["brand"], r["name"], r["case"]) for r in csv.DictReader(io.StringIO(show(f"{K.C75}:osf/v75/prereg/names_v0_75.csv")))]
    for c, f in K.REGISTRY44.items():
        for r in csv.DictReader(io.StringIO(show(f"{K.C44}:osf/v44/registries/{f}"))):
            out += [(c, r["brand"], a.strip(), r["match_rule"].strip()) for a in r["aliases"].split("|") if a.strip()]
    with open(K.PREREG / "listed_v0_93.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["category", "brand", "name", "case"])
        w.writerows(out)
    print(len(out), "names", len({x[:2] for x in out}), "brands")


if __name__ == "__main__":
    main()
