#!/usr/bin/env python3
"""outside_v0_73.py -- the outside measure: sales and advertising that one-brand companies report to the SEC (XBRL frames of data.sec.gov)."""
import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

import config_v0_73 as K


def read(name, folder=K.INPUTS):
    return list(csv.DictReader((folder / name).read_text(encoding="utf-8").splitlines()))


def figures():
    """{company: {(tag, period): (dollars, entity name)}}"""
    out = defaultdict(dict)
    for r in read("sec_figures_2026-12-23.csv"):
        out[int(r["cik"])][r["tag"], r["frame"]] = (int(r["usd"]), r["entity"])
    return out


def sales_tag(f, period, industry):
    if industry == "investing" and (K.NET_TAG, period) in f:
        return K.NET_TAG
    have = [t for t in K.SALES_TAGS if (t, period) in f]
    return max(have, key=lambda t: (f[t, period][0], -K.SALES_TAGS.index(t))) if have else None


def growth(f, tag, year, quarters=K.QUARTERS):
    """Log change of the quarters that both years report under one tag: the tag of the yearly figure, or else the first other one that has them."""
    for t in [tag] + [x for x in K.SALES_TAGS if x != tag]:
        a = b = 0
        for q in quarters:
            n, o = f.get((t, f"CY{year}{q}")), f.get((t, f"CY{year - 1}{q}"))
            if n and o and n[0] > 0 and o[0] > 0:
                a, b = a + n[0], b + o[0]
        if b:
            return float(np.log(a / b))
    return np.nan


def brands():
    r = read("brands_v0_73.csv", K.PREREG)
    B = {c: np.array([x[c] for x in r]) for c in ("category", "brand", "tie", "cik", "sales_tag", "ads_tag", "entity")}
    for c in ("sales", "ads", "past", "past2", "franchised", "online"):
        B[c] = np.array([float(x[c]) if x[c] != "" else np.nan for x in r])
    return B


def forward(B, args):
    """args: a folder with the SEC's frames <tag>_CY2026Q1.json, Q2, Q3 and _CY2027Q1.json, Q2, Q3 for every sales tag, all saved on one day.
    A company whose name changed is read by eye first: the run writes the list and stops."""
    if len(args) != 1:
        raise SystemExit("--forward needs one folder of SEC frames")
    f, seen = defaultdict(dict), {}
    for t in K.SALES_TAGS + [K.NET_TAG]:
        for p in [f"CY{y}{q}" for y in (2026, 2027) for q in ("Q1",) + K.QUARTERS]:
            b = (Path(args[0]) / f"{t}_{p}.json").read_bytes()
            seen[f"{t}_{p}.json"] = hashlib.sha256(b).hexdigest()
            for r in json.loads(b)["data"]:
                f[int(r["cik"])][t, p] = (int(r["val"]), r["entityName"])
    plain = lambda s: "".join(c for c in s.lower().replace("\u2019", "'") if c.isalnum())      # noqa: E731
    now = {b: next((v[1] for (t, p), v in sorted(f[int(c)].items(), key=lambda z: z[0][1], reverse=True)), "") for b, c in zip(B["brand"], B["cik"])}
    new = [{"brand": b, "name_before": e, "name_now": now[b], "keep": ""} for b, e in zip(B["brand"], B["entity"]) if now[b] and plain(now[b]) != plain(e)]
    p, drop = K.DATA / "later_names_v0_73.csv", set()
    if new:
        if not p.exists():
            p.parent.mkdir(exist_ok=True)
            with open(p, "w", encoding="utf-8", newline="") as h:
                w = csv.DictWriter(h, list(new[0]), lineterminator="\n")
                w.writeheader()
                w.writerows(new)
            raise SystemExit(f"STOP: {len(new)} companies changed their name. Fill the column keep of {p.name} with yes or no, then run this again")
        r = {x["brand"]: x for x in csv.DictReader(p.read_text(encoding="utf-8").splitlines())}
        bad = [x["brand"] for x in new if r.get(x["brand"], {}).get("keep") not in ("yes", "no") or r[x["brand"]]["name_now"] != x["name_now"]]
        if bad:
            raise SystemExit(f"STOP: not read by eye: {bad}")
        drop = {x["brand"] for x in new if r[x["brand"]]["keep"] == "no"}
    get = lambda q: np.array([np.nan if b in drop else growth(f[int(c)], t, 2027, q) for b, c, t in zip(B["brand"], B["cik"], B["sales_tag"])])      # noqa: E731
    nxt, first = get(K.QUARTERS), get(("Q1",))
    return {**B, "next": nxt, "first": first}, {"files": seen, "companies_without_later_sales": [b for b, v in zip(B["brand"], nxt) if not np.isfinite(v)],
                                                "companies_without_a_first_quarter": [b for b, v in zip(B["brand"], first) if not np.isfinite(v)], "left_out_after_a_change_of_name": sorted(drop), "entities": now}
