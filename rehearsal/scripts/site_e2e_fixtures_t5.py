#!/usr/bin/env python3
"""
site_e2e_fixtures_t5.py -- the Playwright (tests/e2e) counts that one more public study (v0.45: type Consistency,
Interactive, Spirits among its industries, paper + 2-page brief) moves. Ledger counts from the verdict file, as in
site_fixtures_t5.py. Base numbers are origin/main's on Mon 11/30 (1677e79); pass others if a study ships first.

  python3 rehearsal/scripts/site_e2e_fixtures_t5.py SITE VERDICTS_JSON [--base-studies 58 --base-pdfs 107
          --base-interactive 11 --base-spirits 12 --base-tests 165 --base-counts 71,23,32,39]
"""
import argparse
import json
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("site", type=Path)
ap.add_argument("verdicts", type=Path)
ap.add_argument("--base-studies", type=int, default=58)
ap.add_argument("--base-pdfs", type=int, default=107)
ap.add_argument("--base-interactive", type=int, default=11)
ap.add_argument("--base-spirits", type=int, default=12)
ap.add_argument("--base-tests", type=int, default=165)
ap.add_argument("--base-counts", default="71,23,32,39")
ap.add_argument("--base-briefs", type=int, default=9)
ap.add_argument("--base-ledger-studies", type=int, default=34)
ap.add_argument("--only-new", action="store_true", help="apply only the brief, ledger-row and Interactive-card counts")
a = ap.parse_args()
V = json.loads(a.verdicts.read_text(encoding="utf-8"))
cls = {"CONFIRMED": "held", "PARTIAL": "part", "FALSIFIED": "fail", "UNDETERMINED": "none"}
h, p, f, n = map(int, a.base_counts.split(","))
c = {"held": h, "part": p, "fail": f, "none": n}
for k in ("H_Stab_Presence", "H_Stab_Consistency", "H_Stab_Drift", "H_Stab_Search_Presence"):
    c[cls[V["verdicts"][k]["verdict"]]] += 1
S, S1 = a.base_studies, a.base_studies + 1
I, I1 = a.base_interactive, a.base_interactive + 1
SP, SP1 = a.base_spirits, a.base_spirits + 1
old_l = f"{a.base_tests} tests: {h} held, {p} partly held, {f} did not hold, {n} no verdict."
new_l = (f"{a.base_tests + 4} tests: {c['held']} held, {c['part']} partly held, {c['fail']} did not hold, "
         f"{c['none']} no verdict.")


def edit(path, pairs):
    t = path.read_text(encoding="utf-8")
    for old, new in pairs:
        if old not in t:
            raise SystemExit(f"{path.name}: {old[:80]!r} not found")
        t = t.replace(old, new)
    path.write_text(t, encoding="utf-8")


E = a.site / "tests/e2e"
PAIRS = [
    (f"'Showing {S} of {S}, newest first'", f"'Showing {S1} of {S1}, newest first'"),
    (f"'Showing 21 of {S}, newest first'", f"'Showing 21 of {S1}, newest first'"),
    (f"'Showing {I} of {S}, newest first'", f"'Showing {I1} of {S1}, newest first'"),
    ("expect(meta).toEqual(['v0.62', ", "expect(meta).toEqual(['v0.45', 'v0.62', "),
    (f"expect(hrefs.length).toBe({a.base_pdfs});", f"expect(hrefs.length).toBe({a.base_pdfs + 2});   // + v0.45 paper and brief"),
    (old_l, new_l),
    (f"/^Showing {SP} of \\d+, newest first$/", f"/^Showing {SP1} of \\d+, newest first$/"),
    (f"await expect(rows).toHaveCount({S});", f"await expect(rows).toHaveCount({S1});"),
    (f"for (let i = 0; i < {S}; i += 7)", f"for (let i = 0; i < {S1}; i += 7)"),
    (f"await expect(rows).toHaveCount({SP});", f"await expect(rows).toHaveCount({SP1});"),
    (f"'Showing {SP} of {S}, newest first'", f"'Showing {SP1} of {S1}, newest first'"),
    (f"expect((xml.match(/<item>/g) || []).length).toBe({S});", f"expect((xml.match(/<item>/g) || []).length).toBe({S1});"),
    (f"await expect(page.locator('.st-card')).toHaveCount({S});", f"await expect(page.locator('.st-card')).toHaveCount({S1});"),
    (f"expect(briefs.length).toBe({a.base_briefs});", f"expect(briefs.length).toBe({a.base_briefs + 1});"),
    (f"await expect(sec.locator('button.mi-row')).toHaveCount({a.base_ledger_studies});",
     f"await expect(sec.locator('button.mi-row')).toHaveCount({a.base_ledger_studies + 1});"),
    (f"await page.getByRole('button', {{ name: /^Interactive/ }}).click();\n    await expect(page.locator('.st-card')).toHaveCount({I});",
     f"await page.getByRole('button', {{ name: /^Interactive/ }}).click();\n    await expect(page.locator('.st-card')).toHaveCount({I1});"),
]
edit(E / "site.spec.ts", PAIRS[-3:] if a.only_new else PAIRS)
if not a.only_new:
    edit(E / "study-notes.spec.ts", [(old_l, new_l)])
print("e2e fixtures:", new_l)
