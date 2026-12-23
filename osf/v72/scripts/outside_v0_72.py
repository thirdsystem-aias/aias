#!/usr/bin/env python3
"""outside_v0_72.py -- the outside measure: every order of spirits by Iowa's stores, added up by brand and period. No store is kept."""
import csv
import gzip
import hashlib
import io
import re
import zipfile
from collections import defaultdict
from pathlib import Path

import numpy as np

import config_v0_72 as K

KIND = {c: k for k, cs in K.CODES.items() for c in cs}
MARKS = re.compile(r"^(?:SOOH|HA|BP)\s+")               # the state's marks for special orders, limited releases and barrel programs


def rows_of(name):
    return list(csv.DictReader(io.StringIO(gzip.decompress((K.INPUTS / name).read_bytes()).decode("utf-8"))))


def rules():
    out = defaultdict(list)
    for r in csv.DictReader((K.INPUTS / "brand_rules_v0_72.csv").read_text(encoding="utf-8").splitlines()):
        for p in r["descriptions_begin_with"].split("|"):
            out[r["kind"]].append((len(p), re.compile(re.escape(p) + r"(?:'?S)?(?![A-Z0-9])"), r["brand"]))
    return {k: sorted(v, key=lambda z: -z[0]) for k, v in out.items()}


RULES = rules()


def brand(description, kind):
    """The brand whose rule opens the product's description, the longest rule first."""
    d = MARKS.sub("", description.upper().strip())
    for x in (d, re.sub(r"^THE\s+", "", d)):
        for _, rx, b in RULES[kind]:
            if rx.match(x):
                return b
    return None


def months(a, b):
    y, m = map(int, a.split("-"))
    while f"{y}-{m:02d}" <= b:
        yield f"{y}-{m:02d}"
        y, m = (y, m + 1) if m < 12 else (y + 1, 1)


def sums(orders, span):
    """orders: (kind, brand or None, month, bottles, liters, dollars, stores) -> liters by (kind, brand), and liters of each whole kind"""
    use, one, all_ = set(months(*span)), defaultdict(float), defaultdict(float)
    for k, b, m, _, l, _, _ in orders:
        if m in use:
            all_[k] += l
            if b:
                one[k, b] += l
    return one, all_


def frozen():
    kind = {r["item_no"]: (r["kind"], brand(r["im_desc"], r["kind"])) for r in rows_of("iowa_products_v0_72.csv.gz")}
    return [(*kind[r["item_no"]], r["month"], int(r["bottles"]), float(r["liters"]), float(r["dollars"]), int(r["stores"])) for r in rows_of("iowa_months_v0_72.csv.gz")]


def change(a, b, k):
    """Change in the share of the kind, on a log scale. A brand with nothing left takes the lowest place."""
    (s1, t1), (s0, t0) = a, b
    if s0.get(k, 0) <= 0:
        return np.nan
    return float(np.log(s1[k] / t1[k[0]]) - np.log(s0[k] / t0[k[0]])) if s1.get(k, 0) > 0 else -99.0


def brands():
    r = list(csv.DictReader((K.PREREG / "brands_v0_72.csv").read_text(encoding="utf-8").splitlines()))
    B = {c: np.array([x[c] for x in r]) for c in ("category", "brand", "tie")}
    for c in ("liters", "dollars", "stores", "price", "level", "past", "past2", "recent", "recent_before", "iowa", "store_brand"):
        B[c] = np.array([float(x[c]) if x[c] != "" else np.nan for x in r])
    return B


def read_zip(p):
    """The state's yearly file as it is downloaded: a zip of CSV parts. {item: [liters by month, liters by kind, description, maker]}; a product keeps all its rows, whatever category each one carries."""
    out = {}
    with zipfile.ZipFile(p) as z:
        for n in z.namelist():
            for r in csv.DictReader(io.TextIOWrapper(z.open(n), encoding="utf-8-sig", newline="")):
                x = out.setdefault(r["item_no"], [defaultdict(float), defaultdict(float), "", ""])
                l = float(r["sales_bottles"] or 0) * float(r["bottle_volume_ml"] or 0) / 1000
                x[0][r["ordered_on"][:7]] += l
                if r["category_code"] in KIND:
                    x[1][KIND[r["category_code"]]] += l
                x[2], x[3] = r["im_desc"].strip(), r["vendor_name"].strip()
    return out


def later_orders(new, reading):
    """A product known before the lock keeps the kind and the brand it had then, so that both periods are added up alike. The others are read by eye first: reading = {item: (kind, brand)}."""
    known = {r["item_no"]: (r["kind"], brand(r["im_desc"], r["kind"])) for r in rows_of("iowa_products_v0_72.csv.gz")}
    return [(*({**known, **reading}[i]), m, 0, l, 0.0, 0) for i, x in new.items() if i in known or i in reading for m, l in x[0].items()]


def to_read(new):
    """Products to be read by eye before the result: new ones in the eight kinds, and known ones whose description now opens with another brand."""
    old = {r["item_no"]: r for r in rows_of("iowa_products_v0_72.csv.gz")}
    span, out = set(months(*K.NEXT)), []
    for i, x in sorted(new.items()):
        l = sum(v for m, v in x[0].items() if m in span)
        k = old[i]["kind"] if i in old else max(x[1], key=x[1].get) if x[1] else None
        if k is None or l <= 0:
            continue
        b, was = brand(x[2], k), brand(old[i]["im_desc"], k) if i in old else ""
        if i not in old or b != was:
            out.append({"item_no": i, "kind": k, "description": x[2], "maker": x[3], "liters": round(l, 1), "description_before": old[i]["im_desc"] if i in old else "", "brand_by_rule": b or "none", "brand_read": ""})
    return out


def forward(B, args):
    """args: the yearly file that holds February to July 2027. The base stays as frozen. The first run writes the list of products to read by eye and stops."""
    if len(args) != 1:
        raise SystemExit("--forward needs one file: the state's zip for 2027")
    new = read_zip(args[0])
    have = {m for x in new.values() for m in x[0]}
    if not set(months(*K.NEXT)) <= have or not any(m > K.NEXT[1] for m in have):
        raise SystemExit("REFUSED: the file doesn't hold all of February to July 2027 and a later month")
    todo, p = to_read(new), K.DATA / "later_names_v0_72.csv"
    if todo:
        if not p.exists():
            p.parent.mkdir(exist_ok=True)
            with open(p, "w", encoding="utf-8", newline="") as f:
                w = csv.DictWriter(f, list(todo[0]), lineterminator="\n")
                w.writeheader()
                w.writerows(todo)
            raise SystemExit(f"STOP: {len(todo)} products to read. Fill the column brand_read of {p.name} with a brand of the registry or none, then run this again")
        read = {r["item_no"]: r for r in csv.DictReader(p.read_text(encoding="utf-8").splitlines())}
        ok = {"none"} | set(B["brand"])
        bad = [r["item_no"] for r in todo if r["item_no"] not in read or read[r["item_no"]]["brand_read"] not in ok or read[r["item_no"]]["description"] != r["description"]]
        if bad:
            raise SystemExit(f"STOP: not read by eye: {bad[:10]}")
        reading = {r["item_no"]: (r["kind"], None if read[r["item_no"]]["brand_read"] == "none" else read[r["item_no"]]["brand_read"]) for r in todo}
    else:
        reading = {}
    a, b = sums(later_orders(new, reading), K.NEXT), sums(frozen(), K.BASE)
    keys = list(zip(B["category"], B["brand"]))
    nxt = np.array([change(a, b, k) for k in keys])
    there = nxt[np.isfinite(nxt) & (nxt > -90)]
    return {**B, "next": nxt, "gone": (nxt < -90).astype(float)}, {"file_sha256": hashlib.sha256(Path(args[0]).read_bytes()).hexdigest(), "products_read_by_eye": len(reading), "brands_gone": [f"{k[1]} ({k[0]})" for k, v in zip(keys, nxt) if v < -90],
                                                                   "median_change_in_share": float(np.median(there)) if len(there) else None}
