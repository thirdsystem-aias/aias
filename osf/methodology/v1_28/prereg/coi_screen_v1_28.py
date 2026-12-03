#!/usr/bin/env python3
"""v1.28: Samsung-group screen of the 159 v0.44 units (draft r1, lane C3b, Thu 2026-12-03). No model, no network.

Two parts. (1) The string screen of v0.62 (osf/v62/scripts/coi_screen_v0_62.py at tag v0.62-prereg-r1: its 70 terms,
whole-word and case-sensitive, unchanged) plus the Samsung-group names met in this screen, run on each unit's name,
aliases and source entity (the owner the registry source names). (2) The ties found in dated public sources (checks 1
to 4 of v0.62 DEVIATIONS Entry 0, Part F, plus supply and retail), held here as data keyed by v0.44's unit_id, with a
check that every key is a real unit_id of the registries (the v0.62 Entry 4 lesson: S-COI "ran on 107 units, not 106"
through a key mismatch). Sources, dates and quotes: anchor/DEVIATIONS.md, Entry 0 (draft).

    python3 osf/methodology/v1_28/prereg/coi_screen_v1_28.py   ->  coi_screen_v1_28.txt (next to this script)
"""
import csv
import hashlib
import io
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
TAG44, TAG62 = "v0.44-prereg-r1", "v0.62-prereg-r1"
FILES = ["ins_car_insurance", "hot_hotel_chains", "gro_grocery_chains", "qsr_fast_food_chains",
         "apr_clothing_department_stores", "pha_pharmacies", "cvf_convenience_fuel", "fas_fashion_luxury"]
SCREEN62_SHA = None   # recorded in the output (read by blob at TAG62)
NEW_TERMS = ["Samsung Fire", "Samsung Life", "Samsung C&T", "Samsung Bioepis", "Samsung Next", "Samsung Food", "Whisk",
             "Welstory", "Shilla Stay", "Cheil Worldwide", "Iris Worldwide", "Attention Arc", "CYLNDR", "Bravo Asia",
             "ColourData", "Beattie McGuinness Bungay", "Cordavis", "Quallent", "LYNK"]

# Ties found in sources (keys are v0.44 unit_ids). Handling proposed in Entry 0 (default pending Pablo's ok):
# agency ties -> S-COI (kept in every analysis, every test also reported without them, as v0.62 Part F option (b));
# supply/partnership ties -> disclosed, not in S-COI (D9; v0.62 Part F handling item 2); retail -> general disclosure.
AGENCY = {
    "INS13": "Nationwide: McKinney (Cheil-owned from 2012-08) creative agency 2009 to about 2016",
    "HOT03": "Choice Hotels: McKinney client 2018 to 2024 (A Stay for Any You, 2024-01)",
    "GRO01": "Kroger: McKinney client 2008 to present (agencycompile client list)",
    "PHA06": "Kroger Pharmacy: same company as GRO01 (McKinney client 2008 to present)",
    "QSR09": "Subway: McKinney client 2011 to 2012 (overlap with Cheil ownership from 2012-08 not established)",
    "HOT05": "IHG: Iris client 2008 to present; Winter Chalet activation, winter 2023-24",
    "QSR02": "Starbucks: Iris, EMEA creative agency from 2017-11; later replaced",
    "QSR06": "Dunkin': Cheil Worldwide, Dunkin' Donuts campaign in Korea, 2012",
    "QSR08": "Burger King: Cheil Worldwide Seoul, Burger King work in Korea, 2015 and 2017",
    "QSR10": "Domino's: Iris, Domino's UK agency before 2018 ('Dominos' former agency Iris London')",
    "QSR13": "Popeyes: McKinney, US creative agency of record 2023 to July 2026",
    "QSR14": "Pizza Hut: Iris London, Pizza Hut UK creative and strategic account from 2018",
}
SUPPLY = {
    "PHA01": "CVS Pharmacy: Samsung Bioepis biosimilar supplied to Cordavis (CVS Caremark) (v0.44 Entry 0, Part C)",
    "PHA03": "Express Scripts: Samsung Bioepis biosimilar supplied to Quallent (v0.44 Entry 0, Part C)",
    "PHA05": "Walmart Pharmacy: Samsung Electronics America Galaxy XCover Pro phones for 740,000 Walmart store associates (2021)",
    "GRO01": "Kroger: Whisk (acquired by Samsung Next in 2019; now Samsung Food) added The Kroger Co. to its ecosystem (2020)",
    "PHA06": "Kroger Pharmacy: same company as GRO01 (Whisk / Samsung Food partnership, 2020)",
    "HOT05": "IHG: 436 Samsung Hospitality TVs at voco Times Square Broadway, an IHG hotel (2026)",
}
RETAIL = {
    "FAS03": "Chanel: duplex boutique in The Shilla Duty Free (Hotel Shilla, a Samsung affiliate) at Incheon T2 (2025)",
}
S_COI_UNITS = tuple(sorted(AGENCY))


def blob(tag, path):
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"{tag}:{path}"], capture_output=True, timeout=60)
    if r.returncode != 0:
        raise SystemExit(f"git show {tag}:{path} failed")
    return r.stdout


def v62_terms():
    src = blob(TAG62, "osf/v62/scripts/coi_screen_v0_62.py")
    ns = {}
    for name in ("TERMS", "TERMS_R3"):
        m = re.search(name + r" = (\[.*?\])\n", src.decode("utf-8"), re.S)
        ns[name] = eval(m.group(1), {"__builtins__": {}})   # literal list in the locked file
    return ns["TERMS"] + ns["TERMS_R3"], hashlib.sha256(src).hexdigest()


def units():
    out = []
    for f in FILES:
        for r in csv.DictReader(io.StringIO(blob(TAG44, f"osf/v44/registries/{f}.csv").decode("utf-8"))):
            out.append(r)
    return out


def screen(rows, terms):
    hits = []
    for r in rows:
        fields = {"brand": r["brand"], "aliases": r["aliases"], "source_entity": r["source_entity"]}
        for k, v in fields.items():
            for t in terms:
                if re.search(r"(?<![A-Za-z])" + re.escape(t) + r"(?![A-Za-z])", v):
                    hits.append((r["unit_id"], r["brand"], k, t))
    return hits


def main():
    rows = units()
    ids = {r["unit_id"] for r in rows}
    t62, sha62 = v62_terms()
    terms = t62 + NEW_TERMS
    hits = screen(rows, terms)
    bad = sorted(k for d in (AGENCY, SUPPLY, RETAIL) for k in d if k not in ids)
    lines = [f"v1.28 Samsung-group screen (draft r1, 2026-12-03): {len(rows)} v0.44 units "
             f"(registries at {TAG44}) x {len(terms)} terms ({len(t62)} of v0.62's screen, script SHA-256 {sha62}, "
             f"+ {len(NEW_TERMS)} new)",
             "fields screened: brand, aliases, source_entity (whole word, case-sensitive)",
             "new terms: " + "; ".join(NEW_TERMS),
             f"string matches: {len(hits)}"] + [f"  {h[0]} {h[1]} ({h[2]}; term: {h[3]})" for h in hits]
    lines += [f"ties found in sources (Entry 0, draft): agency {len(AGENCY)}, supply or partnership {len(SUPPLY)}, "
              f"retail {len(RETAIL)}"]
    lines += [f"  agency  {k}: {v}" for k, v in sorted(AGENCY.items())]
    lines += [f"  supply  {k}: {v}" for k, v in sorted(SUPPLY.items())]
    lines += [f"  retail  {k}: {v}" for k, v in sorted(RETAIL.items())]
    lines += [f"S-COI units (proposed; agency ties): {', '.join(S_COI_UNITS)} ({len(S_COI_UNITS)} units)",
              f"keys checked against the registries' unit_id: {'all real' if not bad else 'NOT FOUND: ' + ', '.join(bad)}"]
    (HERE / "coi_screen_v1_28.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
