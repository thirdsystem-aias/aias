#!/usr/bin/env python3
"""v0.49 Physical Availability builder (PRE_REGISTRATION section 3.4). Frozen before the lock; PA counts are produced
only inside the one scoring run (section 9.3): `score_v0_49.py --run` calls build() and nothing else does on real data.

PA_air  [r5 clarification of section 3.4]: the number of distinct US airports with at least 52 scheduled departures in the
        12-month window of flights sold under the unit's brand. Source: BTS On-Time Marketing Carrier file, one row per
        scheduled flight (cancelled flights included), brand = Marketing_Airline_Network, airport = Origin. The T-100
        files held locally carry no airport field, and the marketing-carrier file assigns regional flights to the
        marketing brand directly, so v0.40's flight-mile allocation is not needed. HA counts toward AS (v0.40 R8) through
        the registry's brand list. Secondary: departures (all airports).
PA_bank: the number of distinct US counties (FDIC STCNTYBR, 5-digit FIPS) with at least one office of the holder in
        the FDIC Summary of Deposits 2026 (v0.40's holder rule: RSSDHCR if present, else RSSDID). Secondary: offices.
        The county field is not in v0.40's local extract; frozen/sod_2026_county_v0_49.csv.gz holds (ID, STCNTYBR) from the
        FDIC API (same ID key). r6: the builder refuses unless at least 99.9% of the SOD rows join a county; the SOD extract is
        the file v0.40's registry was built from, pinned by SHA-256 in the window file. (A registry office-count check exists
        as an optional argument of pa_bank and is not used by the scoring run.)
The window is frozen/pa_window_v0_49.json {"months": ["YYYY-MM", ...12], "inputs_sha256": {...}} written at the lock
(--write-window, r6: the months and the SHA-256 of each of the 12 On-Time files and of the SOD extract).
Primary reading: the 28 units that are not branchless (the 10 airlines and 18 banks); all 35 is sensitivity S-All35.
"""
import argparse
import csv
import glob
import gzip
import hashlib
import io
import json
import sys
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True

MIN_DEPARTURES = 52
WINDOW_MONTHS = 12
BRANCHLESS = {"2162966": "Morgan Stanley", "2380443": "Goldman Sachs / Marcus", "1026632": "Charles Schwab",
              "1275216": "American Express", "1562859": "Ally", "1857108": "HSBC", "4795461": "UBS"}
SOD_API = "https://api.fdic.gov/banks/sod"
MIN_JOIN_SHARE = 0.999


def sha256_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ------------------------------------------------------------------------------------------------ window
def list_ontime_months(ontime_dir):
    """Months (YYYY-MM) with a file in the directory, from the file names *_YYYY_M.zip."""
    out = set()
    for p in glob.glob(str(Path(ontime_dir) / "*.zip")):
        stem = Path(p).stem.split("_")
        y, m = int(stem[-2]), int(stem[-1])
        out.add(f"{y}-{m:02d}")
    return sorted(out)


def ontime_files_by_month(ontime_dir):
    """{YYYY-MM: path} for the *_YYYY_M.zip files in the directory."""
    out = {}
    for p in glob.glob(str(Path(ontime_dir) / "*.zip")):
        stem = Path(p).stem.split("_")
        out[f"{int(stem[-2])}-{int(stem[-1]):02d}"] = Path(p)
    return out


def write_window(ontime_dir, path, sod_main=None):
    """Lock step: the latest 12 complete months present. The lock commit carries the file. r6: also the SHA-256 of each of the
    12 On-Time files and (when sod_main is given) of the SOD extract; the scoring run's inputs must show the same hashes."""
    months = list_ontime_months(ontime_dir)
    if len(months) < WINDOW_MONTHS:
        raise SystemExit(f"REFUSED: only {len(months)} months in {ontime_dir}")
    chosen = months[-WINDOW_MONTHS:]
    files = ontime_files_by_month(ontime_dir)
    w = {"months": chosen, "ontime_dir_files": len(months),
         "rule": "latest 12 complete months of the BTS On-Time Marketing Carrier file present at the lock; r6: with the SHA-256 "
                 "of each of the 12 files and of the SOD extract",
         "inputs_sha256": {"ontime": {files[m].name: sha256_file(files[m]) for m in chosen}}}
    if sod_main:
        w["inputs_sha256"]["sod_main"] = sha256_file(sod_main)
    Path(path).write_text(json.dumps(w, indent=2) + "\n", encoding="utf-8")
    return w


def check_window_inputs(window_path, ontime_dir, sod_main):
    """Scoring-run guard (r6, SF4): the files on disk are the files hashed at the lock. Returns the list of differences."""
    w = json.loads(Path(window_path).read_text(encoding="utf-8"))
    want = w.get("inputs_sha256")
    if not want or "ontime" not in want or "sod_main" not in want:
        return ["the window file carries no input hashes"]
    bad = []
    for name, h in want["ontime"].items():
        p = Path(ontime_dir) / name
        if not p.is_file():
            bad.append(f"missing On-Time file {name}")
        elif sha256_file(p) != h:
            bad.append(f"On-Time file {name} differs")
    if not Path(sod_main).is_file() or sha256_file(sod_main) != want["sod_main"]:
        bad.append("the SOD extract differs or is missing")
    months = {Path(n).stem.split("_")[-2] + "-" + Path(n).stem.split("_")[-1].zfill(2) for n in want["ontime"]}
    if months != set(w["months"]):
        bad.append("the hashed files do not cover the window months")
    return bad


def read_window(path):
    w = json.loads(Path(path).read_text(encoding="utf-8"))
    ms = w["months"]
    if len(ms) != WINDOW_MONTHS or len(set(ms)) != WINDOW_MONTHS:
        raise SystemExit("REFUSED: the PA window must list 12 distinct months")
    return ms


# ------------------------------------------------------------------------------------------------ airlines
def pa_air(ontime_dir, months, airline_units, min_dep=MIN_DEPARTURES):
    """airline_units: list of {"id", "brands": [codes]}. Returns {unit_id: (airports, departures)}."""
    want = set(months)
    parts = []
    for p in sorted(glob.glob(str(Path(ontime_dir) / "*.zip"))):
        stem = Path(p).stem.split("_")
        ym = f"{int(stem[-2])}-{int(stem[-1]):02d}"
        if ym not in want:
            continue
        with zipfile.ZipFile(p) as z:
            name = [n for n in z.namelist() if n.lower().endswith(".csv")][0]
            df = pd.read_csv(z.open(name), usecols=["Year", "Month", "Marketing_Airline_Network", "Origin"], low_memory=False)
        df["ym"] = df.Year.astype(int).astype(str) + "-" + df.Month.astype(int).astype(str).str.zfill(2)
        parts.append(df[df.ym.isin(want)])
    df = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame(columns=["ym", "Marketing_Airline_Network", "Origin"])
    present = set(df.ym.unique())
    missing = sorted(want - present)
    if missing:
        raise SystemExit(f"REFUSED: no On-Time rows for window months {missing}")
    code_to_unit = {c: u["id"] for u in airline_units for c in u["brands"]}
    df = df[df.Marketing_Airline_Network.isin(code_to_unit)].copy()
    df["unit"] = df.Marketing_Airline_Network.map(code_to_unit)
    per = df.groupby(["unit", "Origin"]).size().rename("dep").reset_index()
    out = {}
    for u in airline_units:
        s = per[per.unit == u["id"]]
        out[u["id"]] = (int((s.dep >= min_dep).sum()), int(s.dep.sum()))
    return out


# ------------------------------------------------------------------------------------------------ banks
def load_sod_main(path):
    df = pd.read_csv(path, low_memory=False)
    hc = pd.to_numeric(df["RSSDHCR"], errors="coerce").fillna(0).astype(int)
    own = pd.to_numeric(df["RSSDID"], errors="coerce").fillna(0).astype(int)
    df["HOLDER"] = hc.where(hc > 0, own).astype(str)
    return df


def load_county(path):
    with gzip.open(path, "rt", encoding="utf-8") as f:
        return pd.read_csv(f, dtype={"STCNTYBR": str})


def pa_bank(sod_main_path, county_path, bank_units, registry_offices=None):
    """bank_units: list of {"id"}. Returns {unit_id: (counties, offices)}. registry_offices: {unit_id: int} from
    banks_current.csv; when given, every unit's office count must equal it (same raw data, same holder rule)."""
    sod = load_sod_main(sod_main_path)
    cty = load_county(county_path)[["ID", "STCNTYBR"]].dropna()
    cty["STCNTYBR"] = cty.STCNTYBR.str.replace(r"\.0$", "", regex=True).str.zfill(5)
    m = sod.merge(cty, on="ID", how="left")
    share = float(m.STCNTYBR.notna().mean())
    if share < MIN_JOIN_SHARE:
        raise SystemExit(f"REFUSED: only {share:.4f} of SOD rows joined a county (need {MIN_JOIN_SHARE})")
    out = {}
    for u in bank_units:
        s = m[m.HOLDER == u["id"]]
        out[u["id"]] = (int(s.STCNTYBR.nunique()), int(s.UNINUMBR.nunique()))
    if registry_offices:
        bad = {k: (out[k][1], v) for k, v in registry_offices.items() if k in out and out[k][1] != v}
        if bad:
            raise SystemExit(f"REFUSED: office counts differ from the registry (built, registry): {bad}")
    return out


# ------------------------------------------------------------------------------------------------ build
def build(coder, ontime_dir, window_path, sod_main_path, county_path, registry_offices=None):
    """Rows for the 35 units: unit_id, category, brand, pa, pa_secondary, branchless, primary28."""
    months = read_window(window_path)
    air = [{"id": u["id"], "brands": u["brands"]} for u in coder.units if u["category"] == "airline"]
    bank = [{"id": u["id"]} for u in coder.units if u["category"] == "bank"]
    a = pa_air(ontime_dir, months, air)
    b = pa_bank(sod_main_path, county_path, bank, registry_offices)
    rows = []
    for u in coder.units:
        uid = u["id"]
        pa, sec = a[uid] if u["category"] == "airline" else b[uid]
        rows.append({"unit_id": uid, "category": u["category"], "brand": u["brand"], "pa": pa, "pa_secondary": sec,
                     "branchless": uid in BRANCHLESS, "primary28": uid not in BRANCHLESS})
    return rows


def write_rows(rows, path):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


# ------------------------------------------------------------------------------------------------ county fetch
def fetch_county(out_path, year=2026, page=10000, opener=urllib.request.urlopen):
    """Download (ID, STCNTYBR) for one SOD year from the FDIC API into a gzip CSV. Raw input only; computes no count."""
    rows, offset, total = [], 0, None
    while total is None or offset < total:
        q = urllib.parse.urlencode({"filters": f"YEAR:{year}", "fields": "ID,STCNTYBR", "limit": page, "offset": offset,
                                    "sort_by": "UNINUMBR", "sort_order": "ASC", "format": "json"})
        with opener(f"{SOD_API}?{q}", timeout=60) as r:
            d = json.loads(r.read().decode("utf-8"))
        total = d["meta"]["total"]
        got = [x["data"] for x in d["data"]]
        if not got:
            break
        rows += got
        offset += len(got)
    if total is None or len(rows) != total or len({x.get("ID") for x in rows}) != total:
        raise SystemExit(f"REFUSED: fetched {len(rows)} rows ({len({x.get('ID') for x in rows})} distinct ID) of {total}")
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["ID", "STCNTYBR"])
    for x in rows:
        w.writerow([x.get("ID"), x.get("STCNTYBR")])
    with open(out_path, "wb") as fh, gzip.GzipFile(filename="", fileobj=fh, mode="wb", mtime=0) as g:
        g.write(buf.getvalue().encode("utf-8"))
    return len(rows)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--fetch-county", metavar="OUT.csv.gz", help="download the raw county field (no PA count is computed)")
    g.add_argument("--write-window", metavar="OUT.json", help="lock step: write the 12-month window and the input hashes from --ontime-dir and --sod-main")
    g.add_argument("--build", metavar="OUT.csv", help="scoring step only: build PA for the 35 units")
    ap.add_argument("--ontime-dir")
    ap.add_argument("--window", default=str(HERE / "frozen" / "pa_window_v0_49.json"))
    ap.add_argument("--sod-main")
    ap.add_argument("--scoring-run", action="store_true", help="required by --build: PA counts are produced only in the scoring run")
    ap.add_argument("--county", default=str(HERE / "frozen" / "sod_2026_county_v0_49.csv.gz"))
    a = ap.parse_args(argv)
    if a.fetch_county:
        n = fetch_county(a.fetch_county)
        print(f"wrote {a.fetch_county}: {n} rows; sha256 {sha256_file(a.fetch_county)}")
        return 0
    if a.write_window:
        if not a.sod_main:
            raise SystemExit("REFUSED: --write-window needs --sod-main (the SOD extract is hashed in the window file)")
        print(json.dumps(write_window(a.ontime_dir, a.write_window, a.sod_main)))
        return 0
    if not a.scoring_run:
        raise SystemExit("REFUSED: --build is for the one scoring run (section 9.3); pass --scoring-run from score_v0_49 only")
    import v49_coding as C
    rows = build(C.get_coder(), a.ontime_dir, a.window, a.sod_main, a.county)
    write_rows(rows, a.build)
    print(f"wrote {a.build}: {len(rows)} units")
    return 0


if __name__ == "__main__":
    sys.exit(main())
