#!/usr/bin/env python3
"""v0.49 MA2 join table (section 3.5): unit -> BRAND row, by NAME ONLY. Reads the brand-name and category columns
(B, C) of BRAND_dataset.xlsx and never a familiarity or d' value. The frozen output is frozen/ma2_join_v0_49.csv; the
scorer reads the values by (row, column) inside the one scoring run (section 9.3).

Columns used by the scorer (header rows read, values not):
  H   BRAND 2020, Brand Familiarity, M      (primary familiarity; the column v0.28 used)
  AJ  BRAND 2024, Brand Familiarity, M      (sensitivity S-Fam24)
  Y   BRAND 2020, Brand Memory, d'          (recognition d'; exists in the 2020 wave only)

Usage: python3 build_ma2_join_v0_49.py --brand-xlsx PATH [--out frozen/ma2_join_v0_49.csv]   (writes)
       python3 build_ma2_join_v0_49.py --brand-xlsx PATH --verify                           (checks the frozen file)
"""
import argparse
import csv
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import v49_xlsx as X  # noqa: E402

BRAND_SHA256 = "1a440ceeb74920f776e54d0c053d9e5c5f1149b6d9d3f66568cd312bb39a7ce5"
FAM_COL, FAM24_COL, DPRIME_COL = "H", "AJ", "Y"
HEADER_EXPECT = {("G", 2): "Brand Familiarity", ("H", 3): "M", ("AJ", 3): "M", ("Y", 3): "d'", ("B", 3): "Brand Name",
                 ("C", 3): "Category", ("G", 1): "BRAND 2020", ("AI", 1): "BRAND 2024"}
# unit id -> exact brand name in column B of the BRAND file (Entry 0 Part D: 25 of 35 units appear by name).
# "Chase" is the row of Chase; "JP Morgan" and "Discover" are alias rows and add no unit.
NAME_IN_BRAND = {
    "AA": "American Airlines", "DL": "Delta", "UA": "United Airlines", "WN": "Southwest Airlines",
    "AS": "Alaska Airlines", "B6": "Jetblue Airways",
    "1039502": "Chase", "1073757": "Bank of America", "1120754": "Wells Fargo", "1951350": "Citi",
    "1119794": "U.S. Bank", "2277860": "Capital One", "2162966": "Morgan Stanley", "2380443": "Goldman Sachs",
    "1069778": "PNC", "1074156": "Truist", "1026632": "Charles Schwab", "1070345": "Fifth Third Bank",
    "1068191": "Huntington", "1132449": "Citizens", "1037003": "M&T Bank", "1275216": "American Express",
    "1068025": "KeyBank", "1562859": "Ally", "3242838": "Regions Financial Corporation",
}
ABSENT = {"F9": "Frontier Airlines (the file has only 'Frontier Communication', a telecom)", "G4": "Allegiant Air",
          "MX": "Breeze Airways", "SY": "Sun Country Airlines", "1238565": "TD Bank", "1231333": "BMO",
          "1075612": "First Citizens", "1857108": "HSBC", "4795461": "UBS", "6073350": "Pinnacle"}
FIELDS = ["unit_id", "unit_brand", "category", "status", "brand_row", "name_in_brand_file", "category_in_brand_file",
          "fam_col", "fam24_col", "dprime_col"]


def sha256_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def read_names(path):
    """Header rows 1 to 3 and columns B, C only (names and categories); no other column is kept."""
    if sha256_file(path) != BRAND_SHA256:
        raise SystemExit("REFUSED: BRAND file does not match its pinned SHA-256")
    cells = X.read_cells(path)
    keep = {k: v for k, v in cells.items() if k[1] in ("B", "C") or k[0] <= 3}
    return keep


def build_rows(units, names):
    """units: list of dicts (id, brand, category) from the frozen registry; names: output of read_names."""
    for (col, row), want in HEADER_EXPECT.items():
        got = names.get((row, col))
        if got is None or str(got).strip() != want:
            raise SystemExit(f"REFUSED: BRAND header {col}{row} is {got!r}, expected {want!r}")
    by_name = {}
    for (row, col), v in names.items():
        if col == "B" and row >= 4 and isinstance(v, str):
            by_name.setdefault(v, []).append(row)
    out = []
    for u in units:
        uid = u["id"]
        if uid in NAME_IN_BRAND:
            nm = NAME_IN_BRAND[uid]
            rows = by_name.get(nm, [])
            if len(rows) != 1:
                raise SystemExit(f"REFUSED: {nm!r} found {len(rows)} times in column B")
            r = rows[0]
            out.append({"unit_id": uid, "unit_brand": u["brand"], "category": u["category"], "status": "matched",
                        "brand_row": r, "name_in_brand_file": nm, "category_in_brand_file": names.get((r, "C")),
                        "fam_col": FAM_COL, "fam24_col": FAM24_COL, "dprime_col": DPRIME_COL})
        elif uid in ABSENT:
            out.append({"unit_id": uid, "unit_brand": u["brand"], "category": u["category"], "status": "absent_by_name",
                        "brand_row": "", "name_in_brand_file": "", "category_in_brand_file": "",
                        "fam_col": "", "fam24_col": "", "dprime_col": ""})
        else:
            raise SystemExit(f"REFUSED: unit {uid} is in neither NAME_IN_BRAND nor ABSENT")
    return out


def write_csv(rows, path):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def read_join(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--brand-xlsx", required=True)
    ap.add_argument("--out", default=str(HERE / "frozen" / "ma2_join_v0_49.csv"))
    ap.add_argument("--verify", action="store_true")
    a = ap.parse_args(argv)
    import v49_coding as C
    units = [{"id": u["id"], "brand": u["brand"], "category": u["category"]} for u in C.get_coder().units]
    rows = build_rows(units, read_names(a.brand_xlsx))
    if a.verify:
        frozen = read_join(a.out)
        mine = [{k: str(v) for k, v in r.items()} for r in rows]
        if frozen != mine:
            print("MISMATCH between the frozen join and the BRAND file", file=sys.stderr)
            return 1
        print(f"OK: {len(rows)} units, {sum(r['status'] == 'matched' for r in rows)} matched; sha256 {sha256_file(a.out)}")
        return 0
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    write_csv(rows, a.out)
    print(f"wrote {a.out}: {len(rows)} units, {sum(r['status'] == 'matched' for r in rows)} matched by name; sha256 {sha256_file(a.out)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
