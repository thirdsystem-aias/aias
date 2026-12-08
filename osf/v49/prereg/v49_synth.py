"""Synthetic data for the v0.49 kit tests and the full dry run. Nothing here reads a real answer, BRAND value, PA count or
registry value beyond the unit list and aliases of the frozen registry. No network, no model call."""
import csv
import gzip
import io
import json
import math
import re
import zipfile
from pathlib import Path

import numpy as np

import v49_coding as C

MODELS = ["claude-fable-5-2", "gpt-6.2-astra", "gemini-4-carbon"]


def sigmoid(x):
    return 1.0 / (1.0 + math.exp(-x))


class World:
    """A synthetic world: each unit has a size z (bigger = named more often, earlier); each (model, unit) a small offset.
    A persona effect (optional) moves challengers' naming probability on the logit scale, by condition and unit."""

    def __init__(self, seed=1, persona_sd=0.0, slope=1.6):
        self.coder = C.get_coder()
        rng = np.random.default_rng(seed)
        self.units = [u["id"] for u in self.coder.units]
        self.cat = {u["id"]: u["category"] for u in self.coder.units}
        order = {c: [u["id"] for u in sorted([x for x in self.coder.units if x["category"] == c], key=lambda x: -x["share"])]
                 for c in ("airline", "bank")}
        self.z = {}
        for c, ids in order.items():
            n = len(ids)
            for i, uid in enumerate(ids):
                self.z[uid] = (n - i) / n * 3.0 - 1.0 + 0.3 * rng.standard_normal()
        self.off = {(m, u): 0.35 * rng.standard_normal() for m in MODELS for u in self.units}
        self.pers = {(q, u): persona_sd * rng.standard_normal() for q in ("Q1", "Q2", "Q3", "Q4") for u in self.units}
        self.slope = slope
        self.leaders = {"AA", "DL", "UA", "1039502", "1073757", "1120754", "1951350"}

    def p_named(self, model, unit, cond):
        th = self.slope * self.z[unit] - 0.8 + self.off[(model, unit)]
        if cond in ("Q1", "Q2", "Q3", "Q4") and unit not in self.leaders:
            th += self.pers[(cond, unit)]
        return sigmoid(th)

    def text(self, model, row, rng):
        """An answer to a prompt row (category, cond): the named units in order of size plus noise."""
        cat, cond = row["category"], row["cond"]
        named = []
        for uid in self.units:
            if self.cat[uid] == cat and rng.random() < self.p_named(model, uid, cond):
                named.append((self.z[uid] + 0.8 * rng.standard_normal(), uid))
        named.sort(reverse=True)
        if not named:
            return "I would need to know more about what matters to you before suggesting any particular option."
        lines = []
        for k, (_, uid) in enumerate(named, start=1):
            al = self.coder.unit_of[uid]["aliases"]
            name = al[0]
            if len(al) > 1 and rng.random() < 0.3 and al[1] != name:
                name = al[1]
            lines.append(f"{k}. {name}: a solid choice for many travellers and customers.")
        return "Here are some options to consider:\n" + "\n".join(lines) + "\nThe best fit depends on your needs."


# ------------------------------------------------------------------------------------------------ minimal xlsx writer
def _col_index(col):
    n = 0
    for ch in col:
        n = n * 26 + ord(ch) - 64
    return n


def write_xlsx(path, cells):
    """cells: {(row, 'COL'): value}; str -> inline string, float/int -> number, None skipped. One sheet, no styles."""
    by_row = {}
    for (r, col), v in cells.items():
        if v is not None:
            by_row.setdefault(r, []).append((_col_index(col), col, v))
    rows = []
    for r in sorted(by_row):
        cs = []
        for _, col, v in sorted(by_row[r]):
            ref = f"{col}{r}"
            if isinstance(v, str):
                t = v.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                cs.append(f'<c r="{ref}" t="inlineStr"><is><t>{t}</t></is></c>')
            else:
                cs.append(f'<c r="{ref}"><v>{v}</v></c>')
        rows.append(f'<row r="{r}">{"".join(cs)}</row>')
    sheet = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
             '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>'
             + "".join(rows) + "</sheetData></worksheet>")
    wb = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="http://schemas.openxmlformats.org/'
          'spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
          '<sheets><sheet name="Sheet1" sheetId="1" r:id="rId1"/></sheets></workbook>')
    rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/'
            'package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/'
            'relationships/worksheet" Target="worksheets/sheet1.xml"/></Relationships>')
    root = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/'
            'package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/'
            'relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>')
    ct = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/'
          '2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
          '<Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/'
          'vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" '
          'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/></Types>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", ct)
        z.writestr("_rels/.rels", root)
        z.writestr("xl/workbook.xml", wb)
        z.writestr("xl/_rels/workbook.xml.rels", rels)
        z.writestr("xl/worksheets/sheet1.xml", sheet)


def synth_brand_xlsx(path, join_rows, world, seed=3, extra_rows=40):
    """A BRAND-like workbook (header rows as the real file: G1 'BRAND 2020', G2 'Brand Familiarity', H3 'M', Y3 "d'", ...)
    with synthetic familiarity and d' values correlated with the unit's synthetic size. Truist and Ally get blank values,
    as the v0.28 join recorded. Returns {unit_id: (fam, dprime)} (the truth the test can check)."""
    rng = np.random.default_rng(seed)
    cells = {(3, "A"): "Brand Number", (3, "B"): "Brand Name", (3, "C"): "Category", (1, "G"): "BRAND 2020",
             (2, "G"): "Brand Familiarity", (3, "G"): "n", (3, "H"): "M", (3, "I"): "SD", (1, "AI"): "BRAND 2024",
             (3, "AJ"): "M", (3, "Y"): "d'", (2, "S"): "Brand Memory"}
    truth = {}
    rows = [r for r in join_rows if r["status"] == "matched"]
    for r in rows:
        row = int(r["brand_row"])
        uid = r["unit_id"]
        cells[(row, "B")] = r["name_in_brand_file"]
        cells[(row, "C")] = r["category_in_brand_file"]
        if uid in ("1074156", "1562859"):
            truth[uid] = (None, None)
            continue
        fam = float(np.clip(4.0 + 0.9 * world.z[uid] + 0.4 * rng.standard_normal(), 1, 7))
        dp = float(1.0 + 0.5 * world.z[uid] + 0.5 * rng.standard_normal())
        cells[(row, "H")] = fam
        cells[(row, "AJ")] = float(np.clip(fam + 0.1 * rng.standard_normal(), 1, 7))
        cells[(row, "Y")] = dp
        truth[uid] = (fam, dp)
    used = {int(r["brand_row"]) for r in rows}
    k = 0
    for row in range(4, 700):
        if row in used or k >= extra_rows:
            continue
        cells[(row, "B")] = f"Filler brand {row}"
        cells[(row, "C")] = "Other"
        cells[(row, "H")] = 3.0
        cells[(row, "Y")] = 0.5
        k += 1
    write_xlsx(path, cells)
    return truth


# ------------------------------------------------------------------------------------------------ synthetic PA inputs
def synth_ontime(out_dir, months, coder, seed=5):
    """One zip per month, a CSV with the 4 columns the builder reads. Each airline unit gets airports with random counts of
    scheduled departures (some below 52). Returns {unit_id: (airports_at_or_above_52, departures)} summed over the months."""
    rng = np.random.default_rng(seed)
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    airports = [f"A{i:02d}" for i in range(30)]
    per = {}
    for u in coder.units:
        if u["category"] != "airline":
            continue
        k = int(rng.integers(3, 25))
        per[u["id"]] = {a: int(rng.integers(1, 40)) for a in airports[:k]}   # departures per airport per month
    truth = {}
    for u in coder.units:
        if u["category"] == "airline":
            tot = {a: n * len(months) for a, n in per[u["id"]].items()}
            truth[u["id"]] = (sum(1 for v in tot.values() if v >= 52), sum(tot.values()))
    for ym in months:
        y, m = ym.split("-")
        buf = io.StringIO()
        w = csv.writer(buf, lineterminator="\n")
        w.writerow(["Year", "Month", "Marketing_Airline_Network", "Origin", "Cancelled"])
        for u in coder.units:
            if u["category"] != "airline":
                continue
            for a, n in per[u["id"]].items():
                code = u["brands"][int(rng.integers(0, len(u["brands"])))]
                for _ in range(n):
                    w.writerow([int(y), int(m), code, a, 0])
        # a brand that is not a unit (Spirit): ignored by the builder
        for _ in range(60):
            w.writerow([int(y), int(m), "NK", "A00", 0])
        with zipfile.ZipFile(out_dir / f"On_Time_Marketing_Carrier_On_Time_Performance_Beginning_January_2018_{int(y)}_{int(m)}.zip", "w") as z:
            z.writestr(f"On_Time_{y}_{m}.csv", buf.getvalue())
    return truth


def synth_sod(out_dir, coder, seed=7):
    """SOD-like main file (gz) and county file (gz). Each bank unit gets n offices spread over counties. Returns truth
    {unit_id: (counties, offices)} and writes registry-like office counts."""
    rng = np.random.default_rng(seed)
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    main = io.StringIO()
    cty = io.StringIO()
    wm, wc = csv.writer(main, lineterminator="\n"), csv.writer(cty, lineterminator="\n")
    wm.writerow(["STALPBR", "NAMEHCR", "YEAR", "BKCLASS", "DEPSUMBR", "RSSDHCR", "UNINUMBR", "RSSDID", "NAMEFULL", "BRSERTYP", "CERT", "ID"])
    wc.writerow(["ID", "STCNTYBR"])
    truth = {}
    uni = 1
    for u in coder.units:
        if u["category"] != "bank":
            continue
        n_off = int(rng.integers(1, 60))
        counties = set()
        offs = set()
        for _ in range(n_off):
            cid = f"2026_{u['id']}_{uni}"
            county = f"{int(rng.integers(1, 6)):02d}{int(rng.integers(1, 40)):03d}"
            wm.writerow(["NJ", "HC", 2026, "N", 100, u["id"], uni, u["id"], "BANK", 11, 1, cid])
            wc.writerow([cid, county])
            counties.add(county)
            offs.add(uni)
            uni += 1
        truth[u["id"]] = (len(counties), len(offs))
    # a bank with no holding company: own RSSDID is the holder
    wm.writerow(["NJ", "", 2026, "N", 100, 0, uni, 999999, "SOLO", 11, 2, f"2026_2_{uni}"])
    wc.writerow([f"2026_2_{uni}", "34001"])
    main_path, cty_path = out_dir / "sod_2026.csv.gz", out_dir / "sod_2026_county.csv.gz"
    for p, buf in ((main_path, main), (cty_path, cty)):
        with gzip.open(p, "wt", encoding="utf-8", newline="") as f:
            f.write(buf.getvalue())
    return truth, main_path, cty_path
