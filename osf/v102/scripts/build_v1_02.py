#!/usr/bin/env python3
"""build_v1_02.py -- the brands, by rule, from the survey ratings, and the 294 questions.
--write   prereg/brands_v1_02.csv and prereg/probes_v1_02.jsonl;  without it: says whether both come out the same."""
import csv
import io
import json
import sys

import config_v1_02 as K
import materials_v1_02 as M

SORTS = ("famous", "less")


def read(name):
    return list(csv.DictReader((K.PREREG / "inputs" / name).open(encoding="utf-8")))


def families():
    """(kind, brand's name in a question) -> its family, from the list of rivals; every brand asked about is on it."""
    return {(r["kind"], r["spelling"]): r["family"] for r in read("rivals_v1_02.csv")}


def brands():
    """Less known: under 5.0, the four least known. Famous: 5.0 or more, the four whose liking is closest to the mean of those four or fewer."""
    out, r, fam = [], [x for x in read("ratings_v1_02.csv") if x["use"] == "yes"], families()
    for kind in M.KINDS:
        b = [x for x in r if x["kind"] == kind]
        less = sorted((x for x in b if float(x["known"]) < K.FAMOUS_FROM), key=lambda x: (float(x["known"]), x["brand"]))[:K.MAX_A_SORT]
        mean = sum(float(x["liked"]) for x in less) / len(less)
        top = sorted((x for x in b if float(x["known"]) >= K.FAMOUS_FROM), key=lambda x: (round(abs(float(x["liked"]) - mean), 6), x["brand"]))[:K.MAX_A_SORT]
        for sort, group in zip(SORTS, (top, less)):
            for x in sorted(group, key=lambda x: (-float(x["known"]), x["brand"])):
                out.append({"id": f"b{len(out) + 1:02d}", "kind": kind, "sort": sort, "name": x["name"], "brand": x["brand"], "family": fam[kind, x["name"]], "known": x["known"], "liked": x["liked"], "regional": x["regional"]})
    return out


def prompt(name, kind, q):
    _, _, doing, for_, do, friend = M.KINDS[kind]
    return M.ASK[q].format(B=name, doing=doing.format(B=name), for_=for_, do=do, friend=friend.format(B=name)) + M.REPLY


def probes():
    """One line a question. Every brand of a kind gets the same six."""
    out, n = [], {}
    for b in brands():
        i = n[b["sort"]] = n.get(b["sort"], -1) + 1
        for q in M.ASK:      # the first step has one question a brand; the six take turns inside each sort
            out.append({"probe_id": f"{b['id']}-q{q}", "brand": b["name"], "kind": b["kind"], "cell": f"q{q}", "phase": "1" if q == i % 6 + 1 else "2", "substrate": b["kind"], "runs": [1], "prompt": prompt(b["name"], b["kind"], q)})
    return sorted(out, key=lambda x: x["phase"])


def files():
    s = io.StringIO()
    b = brands()
    w = csv.DictWriter(s, list(b[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(b)
    return {"brands_v1_02.csv": s.getvalue(), "probes_v1_02.jsonl": "".join(json.dumps(q, ensure_ascii=False) + "\n" for q in probes())}


if __name__ == "__main__":
    f = files()
    if "--write" in sys.argv:
        for n, t in f.items():
            (K.PREREG / n).write_text(t, encoding="utf-8")
    same = all((K.PREREG / n).exists() and (K.PREREG / n).read_text(encoding="utf-8") == t for n, t in f.items())
    print(f"{len(brands())} brands, {len(probes())} questions, {3 * len(probes())} calls; {'comes out the same' if same else 'DIFFERS'}")
    sys.exit(0 if same else 1)
