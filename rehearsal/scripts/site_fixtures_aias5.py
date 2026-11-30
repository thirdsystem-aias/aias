"""Rehearsal: the mechanical site fixture edits for AIAS 5.0 wired as ONE new study on the current origin/main.
The study count N is read from tests/unit/pages-nov9.test.ts, so the script works on any main: on the real day AIAS
3.0 and 4.0 have shipped first, so N is two higher than in this rehearsal (58 on 1677e79) and the Grounding row is
already Published by 4.0. PART5 = sentiment | grounding | none (the part AIAS 5.0 adds), as for wire_site_aias5.py.
The PDF-link count goes up by 2 (paper and report; a release with a full report has no brief)."""
import re
import sys
from pathlib import Path

W, PART = Path(sys.argv[1]), sys.argv[2]


def sub(rel, old, new, count=1):
    p = W / rel
    t = p.read_text(encoding="utf-8")
    n = t.count(old)
    if n != count:
        raise SystemExit(f"{rel}: {n} matches for {old[:80]!r}")
    p.write_text(t.replace(old, new), encoding="utf-8")
    print("ok", rel, old[:60])


t = (W / "tests/unit/pages-nov9.test.ts").read_text(encoding="utf-8")
N = int(re.search(r"expect\(studies\)\.toHaveLength\((\d+)\);", t).group(1))
M = N + 1
sub("tests/unit/pages-nov9.test.ts", f"expect(studies).toHaveLength({N});", f"expect(studies).toHaveLength({M});")
sub("tests/unit/plain.test.ts", f"expect(studies).toHaveLength({N});", f"expect(studies).toHaveLength({M});")
sub("tests/unit/plain.test.ts", "toEqual(['AIAS 2.0', 'v0.23',", "toEqual(['AIAS 2.0', 'AIAS 5.0', 'v0.23',")
sub("tests/unit/tools.test.ts", f"expect(v.rows).toHaveLength({N});", f"expect(v.rows).toHaveLength({M});")
sub("tests/unit/tools.test.ts", f"'Showing {N} of {N}, newest first'", f"'Showing {M} of {M}, newest first'")
sub("tests/unit/tools.test.ts", f"of {N}, newest first`", f"of {M}, newest first`")
if PART in ("sentiment", "grounding"):
    name = PART.capitalize()
    sub("tests/unit/methodology.test.ts", f"['{name}', 'Planned', true]", f"['{name}', 'Published', true]")
    sub("tests/unit/methodology.test.ts", f"['{name}', '']", f"['{name}', 'AIAS 5.0']")
if PART == "sentiment":   # v1.20's keeps-up test pins Sentiment as Planned with v1.20 its only paper
    sub("tests/unit/methodology.test.ts",
        "toEqual(['Planned', [['v1.20', '/studies/v1-20/', 'fail']]]);",
        "toEqual(['Published', [['AIAS 5.0', '/studies/aias-5-0/', 'key'], ['v1.20', '/studies/v1-20/', 'fail']]]);")
e2e = "tests/e2e/site.spec.ts"
t = (W / e2e).read_text(encoding="utf-8")
h = re.search(r"expect\(hrefs\.length\)\.toBe\((\d+)\);   // (\d+) reports and papers \+ (\d+) two-page briefs", t)
H, RP, BR = (int(x) for x in h.groups())
sub(e2e, h.group(0), f"expect(hrefs.length).toBe({H + 2});   // {RP + 2} reports and papers + {BR} two-page briefs")
for a, b in [
    (f"toHaveText('Showing {N} of {N}, newest first');", f"toHaveText('Showing {M} of {M}, newest first');"),
    (f"    await expect(rows).toHaveCount({N});", f"    await expect(rows).toHaveCount({M});"),
    (f"expect((xml.match(/<item>/g) || []).length).toBe({N});", f"expect((xml.match(/<item>/g) || []).length).toBe({M});"),
    (f"await expect(page.locator('.st-card')).toHaveCount({N});", f"await expect(page.locator('.st-card')).toHaveCount({M});"),
]:
    sub(e2e, a, b)
for m in sorted(set(re.findall(rf"'Showing (\d+) of {N}, newest first'", t)) - {str(N)}):
    sub(e2e, f"'Showing {m} of {N}, newest first'", f"'Showing {m} of {M}, newest first'",
        count=t.count(f"'Showing {m} of {N}, newest first'"))
# found by the first Playwright run (as in the AIAS 4.0 rehearsal): AIAS 5.0 is tagged Spirits, so the Spirits filter
# and the "spirits" search each show one more row
t = (W / e2e).read_text(encoding="utf-8")
sp = re.search(r"selectOption\('Spirits'\);\n    await expect\(rows\)\.toHaveCount\((\d+)\);", t)
S = int(sp.group(1))
sub(e2e, sp.group(0), sp.group(0).replace(f"toHaveCount({S})", f"toHaveCount({S + 1})"))
sub(e2e, f"page.getByText('Showing {S} of {M}, newest first')", f"page.getByText('Showing {S + 1} of {M}, newest first')")
sub(e2e, f"await expect(page.getByText(/^Showing {S} of \\d+, newest first$/)).toBeVisible();",
    f"await expect(page.getByText(/^Showing {S + 1} of \\d+, newest first$/)).toBeVisible();")
print(f"studies {N} -> {M}; PDF links {H} -> {H + 2}; Spirits rows {S} -> {S + 1}")
