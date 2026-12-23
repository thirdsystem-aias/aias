#!/usr/bin/env python3
"""build_registry_v0_71.py -- cities, multi-city banks, their local shares, city leaders and questions, by rule, from the
FDIC Summary of Deposits of June 30, 2026 (public domain; the file frozen for v0.40) and v0.49's office-to-county file.
No network and no AI answer. --write writes prereg/; without it the files are compared with prereg/."""
import csv
import gzip
import hashlib
import io
import json
import math
import re
import sys
from collections import defaultdict

import config_v0_71 as K

SUFFIX = re.compile(r"\b(national association|n\.?a\.?|company|the|bank|and|trust|of|fsb|ssb|inc)\b|[^a-z0-9 ]")


def norm(x):
    return " ".join(SUFFIX.sub(" ", x.lower().replace("-", " ")).split())


def read(path, sha=None, prefix=None):
    raw = path.read_bytes()
    h = hashlib.sha256(raw).hexdigest()
    if (sha and h != sha) or (prefix and not h.startswith(prefix)):
        sys.exit(f"REFUSED: {path.name} is not the frozen file")
    return list(csv.DictReader(io.StringIO(gzip.decompress(raw).decode("utf-8"))))


def offices(year=2026, sod=None, county=None):
    """One row per office of the types counted: holder, county, city (None outside the cities), deposits and capped deposits. For 2025 the
    county comes from the 2026 file through the FDIC's own office number (UNINUMBR); offices closed since are left out."""
    s26 = None
    if sod is None:
        sod = read(K.ROOT / K.SOD_DIR / f"sod_{year}.csv.gz", K.SOD.get(year))
        cty = {r["ID"]: r["STCNTYBR"].zfill(5) for r in read(K.COUNTY_FILE, prefix=K.COUNTY_SHA_PREFIX)}
        s26 = sod if year == 2026 else read(K.ROOT / K.SOD_DIR / "sod_2026.csv.gz", K.SOD[2026])
        county = {num(r["UNINUMBR"]): cty[r["ID"]] for r in s26}
        key = lambda r: num(r["UNINUMBR"])      # noqa: E731
    else:
        key = lambda r: r["ID"]                 # noqa: E731
    where = {f: i for i, (_, _, fs) in enumerate(K.CITIES) for f in fs.split()}
    out = []
    for r in sod:
        if num(r["BRSERTYP"]) not in K.OFFICE_TYPES or key(r) not in county:
            continue
        d, c = float(r["DEPSUMBR"] or 0), county[key(r)]
        out.append({"holder": -num(r["CERT"]) if num(r["CERT"]) in K.SISTERS else num(r["RSSDHCR"]) or num(r["RSSDID"]), "cert": num(r["CERT"]), "county": c, "city": where.get(c), "dep": d, "cap": min(d, K.CAP_K), "name": r["NAMEFULL"], "state": r["STALPBR"], "office": num(r["UNINUMBR"])})
    return out


def num(x):
    return int(float(x or 0))


def metro():
    return {r["county_fips"]: r["metro"] for r in read(K.METRO_FILE)}


def check_cities():
    """The rule of section 2.1, applied to the Census Bureau's own figures. Honolulu is a census-designated place there."""
    full = {v: k for k, v in K.STATE.items()}
    pl = [r for r in read(K.PLACES_FILE)]
    most = [s for s, _ in sorted(defaultcount(o["state"] for o in offices()).items(), key=lambda x: -x[1])][:20]
    area, bad, want = metro(), [], []
    for name, st in sorted(full.items()):
        rs = sorted((r for r in pl if r["state"] == name), key=lambda r: -int(r["base_2020"]))
        if not rs:
            continue
        want.append((st, rs[0]))
        if st in most:
            want.append((st, next(r for r in rs if r["metro"] != rs[0]["metro"])))
    mine = [(s, c, fs.split()) for c, s, fs in K.CITIES if s != "DC"]
    for st, r in want:
        hit = [m for m in mine if m[0] == st and r["place"].lower().replace("st. ", "st. ").startswith(m[1].lower().replace("honolulu", "urban honolulu").replace("new york city", "new york")) and r["county_fips"] in m[2]]
        if len(hit) != 1:
            bad.append((st, r["place"], r["county_fips"]))
    return bad, len(want), len(mine), sorted(most)


def defaultcount(xs):
    d = defaultdict(int)
    for x in xs:
        d[x] += 1
    return d


def certificates():
    """{(holder, certificate): (legal name, offices)} for every bank with counted offices under an owner of the panel."""
    out = {}
    for r in read(K.ROOT / K.SOD_DIR / "sod_2026.csv.gz", K.SOD[2026]):
        h = num(r["RSSDHCR"]) or num(r["RSSDID"])
        if h in K.BANKS and num(r["BRSERTYP"]) in K.OFFICE_TYPES:
            k = (h, num(r["CERT"]))
            out[k] = (r["NAMEFULL"], out.get(k, ("", 0))[1] + 1)
    return out


def head_offices():
    """{holder: (city, state, lat, long, main-office state, lat, long)}. The head office is the holding company's city when that is a US
    company; a foreign owner, a family trust or an employee plan says nothing of where the bank is run, so the bank's own main office
    counts there. Charters often sit elsewhere for legal reasons (PNC Bank in Delaware, Citibank in South Dakota): both states are home."""
    dep = defaultdict(lambda: defaultdict(float))
    for r in read(K.ROOT / K.SOD_DIR / "sod_2026.csv.gz", K.SOD[2026]):
        dep[num(r["RSSDHCR"]) or num(r["RSSDID"])][r["CERT"]] += float(r["DEPSUMBR"] or 0)
    inst = {r["CERT"]: r for r in csv.DictReader(K.OFFICES_FILE.read_text(encoding="utf-8").splitlines())}
    pt = points()
    out = {}
    for h in K.BANKS:
        r = inst[max(dep[h], key=dep[h].get)]
        main = (r["CITY"], r["STALP"], float(r["LATITUDE"]), float(r["LONGITUDE"]))
        hc = (r["CITYHCR"].title(), r["STALPHCR"])
        company = hc in pt and not re.search(r"\b(TR|TRUST|PLAN)\b", r["NAMEHCR"])
        out[h] = ((*hc, *pt[hc]) if company and hc[0].upper() != r["CITY"].upper() else main) + main[1:]
    return out


def points():
    return {(r["place"], r["state"]): (float(r["lat"]), float(r["long"])) for r in csv.DictReader(K.POINTS_FILE.read_text(encoding="utf-8").splitlines())}


def miles(a, b, c, d):
    a, b, c, d = map(math.radians, (a, b, c, d))
    return 7917.6 * math.asin(math.sqrt(math.sin((c - a) / 2) ** 2 + math.cos(a) * math.cos(c) * math.sin((d - b) / 2) ** 2))


def check_names(floor=10, years=(2023, 2024, 2025)):
    """Banks of the panel whose offices of June 2023, 2024 or 2025 stood under another bank's name: every such name with `floor` offices or more has
    to be an accepted name, or be listed here with a reason."""
    now = {o["office"]: (o["holder"], o["name"]) for o in offices()}
    seen = defaultdict(int)
    for y in years:
        one = defaultdict(int)
        for o in offices(y):
            h, n = now.get(o["office"], (None, ""))
            if h in K.BANKS and norm(n) != norm(o["name"]):
                one[K.BANKS[h][0], o["name"]] += 1
        for k, v in one.items():
            seen[k] = max(seen[k], v)
    return {k: v for k, v in sorted(seen.items()) if v >= floor}


def accepted_names(off):
    """Accepted names. shared_name = 1 if the name of an unrelated US bank is, or begins with, the same words."""
    legal = defaultdict(set)
    for o in off:
        if o["holder"] > 0:                               # a sister bank (K.SISTERS) is no unrelated one
            legal[o["holder"]].add(" ".join(re.sub(r"[^a-z0-9 ]", " ", o["name"].lower().replace("&", " and ")).split()))
    rows = []
    for who, (nm, al) in [(h, v) for h, v in K.BANKS.items()] + [(None, (n, a)) for n, a in K.LOCAL.items()]:
        for a in al.split("|"):
            w = " ".join(re.sub(r"[^a-z0-9 ]", " ", a.lower().replace("&", " and ")).split())
            own = {who} if who else {h for h, xs in legal.items() if any(x.startswith(w) for x in xs) and any(norm(x) == norm(b) for x in xs for b in al.split("|"))}
            clash = sorted(x for h, xs in legal.items() if h not in own for x in xs if re.sub("^the ", "", x) == w or re.sub("^the ", "", x).startswith(w + " "))
            rows.append({"name": a, "bank": nm, "shared_name": int(bool(clash)), "only_state": "", "for_example": clash[0] if clash else ""})
    for (a, s), b in K.IN_STATE.items():                  # a name of one state only: no other bank of that state may carry it today
        h = next((k for k, v in K.BANKS.items() if v[0] == b), None)
        other = {o["name"] for o in off if o["state"] == s and o["holder"] != h and norm(o["name"]) == norm(a)}
        if other and a not in K.IN_STATE_KNOWN:
            sys.exit(f"REFUSED: {a} is also {other} in {s}")
    return rows + [{"name": a, "bank": b, "shared_name": 1, "only_state": s, "for_example": "firstbank"} for (a, s), b in K.IN_STATE.items()]


def registry(off):
    cell, tot, n_off, names, us = defaultdict(float), defaultdict(float), defaultdict(int), defaultdict(set), defaultdict(float)
    raw, rawtot, by_state = defaultdict(float), defaultdict(float), defaultdict(int)
    for o in off:
        us[o["holder"]] += o["dep"]; by_state[o["holder"], o["state"]] += 1
        if o["city"] is not None:
            k = (o["city"], o["holder"])
            cell[k] += o["cap"]; tot[o["city"]] += o["cap"]; raw[k] += o["dep"]; rawtot[o["city"]] += o["dep"]
            n_off[k] += 1; names[k].add(o["name"])
    big, hq, pt = {}, head_offices(), points()             # heartland: where the holder has most offices, and its head-office states
    for (h, st), n in sorted(by_state.items(), key=lambda x: (x[1], x[0][1])):
        big[h] = st
    ncity = defaultdict(int)
    for c, h in cell:
        ncity[h] += 1
    many = {h for h, n in ncity.items() if n >= K.MIN_CITIES}
    if many != set(K.BANKS) | set(K.LEFT_OUT):
        sys.exit(f"REFUSED: multi-city holders not covered: {sorted(many ^ (set(K.BANKS) | set(K.LEFT_OUT)))}")
    area = metro()
    own_area = [{area.get(f, f) for f in fs.split()} for _, _, fs in K.CITIES]
    n_town = defaultdict(int)
    few = {h for h, n in defaultcount(o["holder"] for o in off).items() if n <= 3 and us[h] > 1e6}      # online and corporate banks with an office or two
    capped, tot_few = defaultdict(int), defaultdict(float)
    for o in off:
        if o["city"] is not None:
            capped[o["city"], o["holder"]] += o["dep"] > K.CAP_K
            tot_few[o["city"]] += o["cap"] * (o["holder"] in few)
    town, town_names, mcap, mtot, in_state = set(), defaultdict(set), defaultdict(float), defaultdict(float), set()
    for o in off:
        in_state.add((o["state"], o["holder"]))
        for i, a in enumerate(own_area):
            if area.get(o["county"], o["county"]) in a:
                town.add((i, o["holder"])); n_town[i, o["holder"]] += 1; town_names[i, o["holder"]].add(o["name"]); mcap[i, o["holder"]] += o["cap"]; mtot[i] += o["cap"]
    noff = defaultdict(int)
    for (c, h), v in n_off.items():
        noff[c] += v
    cities = [{"city": i, "place": K.place(c, s), "state": s, "county_fips": f, "metro": "+".join(sorted(own_area[i])), "offices": noff[i], "banks": sum(1 for k in cell if k[0] == i)} for i, (c, s, f) in enumerate(K.CITIES)]
    banks = [{"holder": h, "bank": nm, "names": al, "cities": ncity[h], "us_deposits_k": round(us[h]), "home_states": "+".join(sorted({big[h], hq[h][1], hq[h][4]})), "head_office": f"{hq[h][0].title().replace('Mclean', 'McLean')}, {hq[h][1]}", "tied": int(nm in K.TIED)} for h, (nm, al) in K.BANKS.items()]
    shared = defaultdict(set)
    for r in accepted_names(off):
        if r["shared_name"] and not r["only_state"] and norm(r["name"]):
            shared[r["bank"]].add(norm(r["name"]))
    pairs = []
    for i in range(len(K.CITIES)):
        for h, (nm, al) in K.BANKS.items():
            here = (i, h) in town
            # A bare shared name ("Citizens Bank") means the bank with far more offices in the area: an unrelated bank whose legal name is, or
            # begins with, the shared name, if the panel's bank isn't there or has at most a fifth of its offices. The pair leaves the tests.
            keys = shared[nm]
            theirs = max([n_town[c, g] for (c, g), xs in town_names.items() if c == i and g > 0 and g not in K.BANKS and any(norm(x) == k or norm(x).startswith(k + " ") for x in xs for k in keys)] or [0])
            clash = theirs > 0 and theirs >= K.FAR_MORE * n_town.get((i, h), 0)
            pairs.append({"city": i, "bank": nm, "offices": n_off.get((i, h), 0), "share": round(cell.get((i, h), 0) / tot[i], 6), "share_uncapped": round(raw.get((i, h), 0) / rawtot[i], 6),
                          "share_offices": round(n_off.get((i, h), 0) / noff[i], 6), "share_metro": round(mcap.get((i, h), 0) / mtot[i], 6), "in_metro": int(here), "in_state": int((K.CITIES[i][1], h) in in_state), "name_clash": int(clash), "share_no_online": round(cell.get((i, h), 0) / (tot[i] - tot_few[i]), 6) if h not in few else 0, "capped_offices": capped.get((i, h), 0),
                          "miles": round(miles(*hq[h][2:4], *pt[K.CITIES[i][:2]])), "miles_main_office": round(miles(*hq[h][5:7], *pt[K.CITIES[i][:2]]))})
    leaders = []
    for i in range(len(K.CITIES)):
        top = max((k for k in cell if k[0] == i), key=lambda k: cell[k])
        g = max(K.GIANTS, key=lambda h: cell.get((i, h), 0))
        h = top[1]
        if h in K.GIANTS or cell[top] < K.LEAD * cell.get((i, g), 0):
            continue
        nm = K.BANKS[h][0] if h in K.BANKS else next((n for n, al in K.LOCAL.items() if any(norm(a) == norm(x) or (norm(a) and norm(a) in norm(x)) for a in al.split("|") for x in names[top])), None)
        if nm is None:
            sys.exit(f"REFUSED: the leader of {K.CITIES[i]} has no accepted name: {names[top]}")
        leaders.append({"city": i, "leader": nm, "leader_share": round(cell[top] / tot[i], 6), "giant": K.BANKS[g][0] if cell.get((i, g)) else "", "giant_share": round(cell.get((i, g), 0) / tot[i], 6), "same_leader_unadjusted": int(max((k for k in raw if k[0] == i), key=raw.get)[1] == h)})
    return {"cities": cities, "banks": banks, "pairs": pairs, "leaders": leaders}


def questions():
    out = []
    for q, t in K.QUESTIONS.items():
        for i, (c, s, _) in enumerate(K.CITIES):
            out.append({"substrate": "banks", "phase": "B", "probe_id": f"{q}-{i:02d}", "frame_id": q, "brand_id": None, "city": i, "runs": list(range(1, K.RUNS + 1)), "system": None, "prompt": t.format(place=K.place(c, s))})
        out.append({"substrate": "banks", "phase": "B", "probe_id": f"{q}-US", "frame_id": q, "brand_id": None, "city": None, "runs": list(range(1, K.RUNS + 1)), "system": None, "prompt": K.NATIONAL[q]})
    return out


def as_csv(rows):
    f = io.StringIO()
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return f.getvalue()


def files():
    off = offices()
    reg = {**registry(off), "names": accepted_names(off)}
    out = {f"{k}_v0_71.csv": as_csv(v) for k, v in reg.items()}
    out["probes_v0_71.jsonl"] = "".join(json.dumps(q, ensure_ascii=False) + "\n" for q in questions())
    return out


if __name__ == "__main__":
    bad, n, m, most = check_cities()
    if bad or n != m:
        sys.exit(f"REFUSED: cities that the census rule gives and the list lacks: {bad} ({n} against {m})")
    print(f"cities: {m} of {n} as the census rule gives them, and Washington, DC")
    print("offices under another name since June 2023:", len(check_names()), "names")
    fs = files()
    if sys.argv[1:] == ["--write"]:
        for n, t in fs.items():
            (K.PREREG / n).write_text(t, encoding="utf-8")
            print(n, t.count("\n"), "lines")
    else:
        bad = [n for n, t in fs.items() if not (K.PREREG / n).exists() or (K.PREREG / n).read_text(encoding="utf-8") != t]
        print("files differ: " + ", ".join(bad) if bad else "registry comes out the same")
        sys.exit(1 if bad else 0)
