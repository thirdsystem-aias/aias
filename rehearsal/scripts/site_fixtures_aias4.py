"""Rehearsal: the mechanical site fixture edits for AIAS 4.0 wired as study 58 on origin/main bcc78dc (on the real
day AIAS 3.0 ships first, ~Tue 12/15, so AIAS 4.0 is study 59 and every count below is one higher)."""
import sys
from pathlib import Path

W = Path(sys.argv[1])


def sub(rel, old, new, count=1):
    p = W / rel
    t = p.read_text(encoding="utf-8")
    n = t.count(old)
    if n != count:
        raise SystemExit(f"{rel}: {n} matches for {old[:80]!r}")
    p.write_text(t.replace(old, new), encoding="utf-8")
    print("ok", rel, old[:60])


sub("tests/unit/pages-nov9.test.ts", "expect(studies).toHaveLength(57);", "expect(studies).toHaveLength(58);")
sub("tests/unit/plain.test.ts", "expect(studies).toHaveLength(57);", "expect(studies).toHaveLength(58);")
sub("tests/unit/plain.test.ts", "toEqual(['AIAS 2.0', 'v0.23',", "toEqual(['AIAS 2.0', 'AIAS 4.0', 'v0.23',")
sub("tests/unit/tools.test.ts", "expect(v.rows).toHaveLength(57);", "expect(v.rows).toHaveLength(58);")
sub("tests/unit/tools.test.ts", "'Showing 57 of 57, newest first'", "'Showing 58 of 58, newest first'")
sub("tests/unit/tools.test.ts", "of 57, newest first`", "of 58, newest first`")
sub("tests/unit/methodology.test.ts", "['Coverage', 'Planned', true], ['Grounding', 'Planned', true],",
    "['Coverage', 'Planned', true], ['Grounding', 'Published', true],")
sub("tests/unit/methodology.test.ts", "['Coverage', ''], ['Grounding', ''],", "['Coverage', ''], ['Grounding', 'AIAS 4.0'],")
sub("tests/unit/methodology.test.ts",
    "toEqual(['Planned', [['v1.13', '/studies/v1-13/', 'key']]]);",
    "toEqual(['Published', [['AIAS 4.0', '/studies/aias-4-0/', 'key'], ['v1.13', '/studies/v1-13/', 'key']]]);")
e2e = "tests/e2e/site.spec.ts"
sub(e2e, "expect(hrefs.length).toBe(105);   // 96 reports and papers + 9 two-page briefs",
    "expect(hrefs.length).toBe(107);   // 98 reports and papers + 9 two-page briefs")
for a, b in [
    ("toHaveText('Showing 57 of 57, newest first');", "toHaveText('Showing 58 of 58, newest first');"),
    ("toHaveText('Showing 20 of 57, newest first');", "toHaveText('Showing 20 of 58, newest first');"),
    ("toHaveText('Showing 10 of 57, newest first');", "toHaveText('Showing 10 of 58, newest first');"),
    ("    await expect(rows).toHaveCount(57);\n    for (let i = 0; i < 57;", "    await expect(rows).toHaveCount(58);\n    for (let i = 0; i < 58;"),
    ("page.getByText('Showing 12 of 57, newest first')", "page.getByText('Showing 13 of 58, newest first')"),
    ("expect((xml.match(/<item>/g) || []).length).toBe(57);", "expect((xml.match(/<item>/g) || []).length).toBe(58);"),
    ("await expect(page.locator('.st-card')).toHaveCount(57);", "await expect(page.locator('.st-card')).toHaveCount(58);"),
    ("// the search reads each study's plain summary and industries too: twelve studies cover spirits (v0.46 added)\n    await expect(page.getByText(/^Showing 12 of",
     "// the search reads each study's plain summary and industries too: thirteen studies cover spirits (v0.46, AIAS 4.0 added)\n    await expect(page.getByText(/^Showing 13 of"),
]:
    sub(e2e, a, b)

# found by the first Playwright run (the Spirits filter row count beside its "Showing" line)
sub(e2e, "    await page.getByLabel('Industry').selectOption('Spirits');\n    await expect(rows).toHaveCount(12);",
    "    await page.getByLabel('Industry').selectOption('Spirits');\n    await expect(rows).toHaveCount(13);")
