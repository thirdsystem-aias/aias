#!/usr/bin/env python3
"""
site_fixtures_t5.py -- the site's unit-test fixtures that count studies, PDFs, ledger tests and explorers, moved by one
study (v0.45) for the website hand-off; ledger counts come from the verdict file's own words (CLASS of
methodology_data.py), never typed. Also adds v0.45 to the explorer tests (IDS, scoped list) with the shape the paper's
§2.1 states (five categories of 16, 24, 24, 24 and 24 brands, six open questions each).

  python3 rehearsal/scripts/site_fixtures_t5.py SITE VERDICTS_JSON [--base-studies 58 --base-tests 165 --base-ledger-studies 34
          --base-counts 71,23,32,39]

The base numbers are origin/main's on Mon 11/30 (1677e79); on the day re-read them from the failing test output
(another study may ship first) and pass them.
"""
import argparse
import json
import re
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("site", type=Path)
ap.add_argument("verdicts", type=Path)
ap.add_argument("--base-studies", type=int, default=58)
ap.add_argument("--base-tests", type=int, default=165)
ap.add_argument("--base-ledger-studies", type=int, default=34)
ap.add_argument("--base-counts", default="71,23,32,39")
a = ap.parse_args()
U = a.site / "tests/unit"
V = json.loads(a.verdicts.read_text(encoding="utf-8"))
cls = {"CONFIRMED": "held", "PARTIAL": "part", "FALSIFIED": "fail", "UNDETERMINED": "none"}
held, part, fail, none = map(int, a.base_counts.split(","))
c = {"held": held, "part": part, "fail": fail, "none": none}
for k in ("H_Stab_Presence", "H_Stab_Consistency", "H_Stab_Drift", "H_Stab_Search_Presence"):
    c[cls[V["verdicts"][k]["verdict"]]] += 1
n_tests, n_led, n_st = a.base_tests + 4, a.base_ledger_studies + 1, a.base_studies + 1
old_c = f"{{ held: {held}, part: {part}, fail: {fail}, none: {none} }}"
new_c = f"{{ held: {c['held']}, part: {c['part']}, fail: {c['fail']}, none: {c['none']} }}"


def edit(path, pairs):
    t = path.read_text(encoding="utf-8")
    for old, new in pairs:
        if t.count(old) < 1:
            raise SystemExit(f"{path.name}: {old[:70]!r} not found")
        t = t.replace(old, new)
    path.write_text(t, encoding="utf-8")


edit(U / "methodology.test.ts", [
    (f"counts {a.base_tests} tests in {a.base_ledger_studies} studies", f"counts {n_tests} tests in {n_led} studies"),
    (f"toEqual([{a.base_tests}, {a.base_ledger_studies}])", f"toEqual([{n_tests}, {n_led}])"),
    (f"toEqual({old_c})", f"toEqual({new_c})")])
edit(U / "study-notes.test.ts", [(f"toEqual([{a.base_tests}, {old_c}])", f"toEqual([{n_tests}, {new_c}])")])
edit(U / "pages-nov9.test.ts", [(f"toHaveLength({a.base_studies})", f"toHaveLength({n_st})")])
edit(U / "plain.test.ts", [(f"toHaveLength({a.base_studies})", f"toHaveLength({n_st})"),
                           ("'v0.42', 'v0.43', 'v0.46', 'v0.62']", "'v0.42', 'v0.43', 'v0.45', 'v0.46', 'v0.62']")])
edit(U / "tools.test.ts", [(f"toHaveLength({a.base_studies})", f"toHaveLength({n_st})"),
                           (f"Showing {a.base_studies} of {a.base_studies},", f"Showing {n_st} of {n_st},"),
                           (f"of {a.base_studies}, newest first`", f"of {n_st}, newest first`")])
ex = U / "explorers.test.ts"
t = ex.read_text(encoding="utf-8")
if "'v0.45'" not in t:
    t = t.replace("const IDS = ['v0.18', 'v0.19', 'v0.20', 'v0.21', 'v0.22', 'v0.24', 'v0.42', 'v0.44'];",
                  "const IDS = ['v0.18', 'v0.19', 'v0.20', 'v0.21', 'v0.22', 'v0.24', 'v0.42', 'v0.45', 'v0.44'];", 1)
    t = t.replace("toEqual(['v0.42', 'v0.44', 'v0.62', 'v0.40']);", "toEqual(['v0.42', 'v0.45', 'v0.44', 'v0.62', 'v0.40']);", 1)
    shape = ("  it('v0.42, paper section 2.1, p. 4: five categories of 16, 24, 24, 24 and 24 brands, six open questions each', () => {")
    add = ("  it('v0.45 (t5), paper section 2.1: the same 112 brands and 30 open questions as v0.42, five categories of 16, 24, 24, 24 and 24', () => {\n"
           "    const f = fx('v0.45');\n"
           "    const sizes = ['headphones', 'skincare', 'cosmetics', 'cars', 'spirits'].map((c) => f.brands.filter(([n]) => catOf(n) === c).length);\n"
           "    expect(sizes).toEqual([16, 24, 24, 24, 24]);\n"
           "    expect(f.questions).toEqual(fx('v0.42').questions);\n"
           "    expect(f.brands).toEqual(fx('v0.42').brands);\n"
           "  });\n\n")
    if t.count(shape) != 1:
        raise SystemExit("explorers.test.ts: v0.42 shape test anchor")
    t = t.replace(shape, add + shape, 1)
    ex.write_text(t, encoding="utf-8")
print(f"fixtures: studies {a.base_studies}->{n_st}; ledger tests {a.base_tests}->{n_tests} in {n_led} studies; counts {new_c}")
