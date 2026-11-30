from pathlib import Path
p = Path("/Users/pablou/aias/_worktrees/rehearsal-site-aias-3.0/tests/e2e/site.spec.ts")
t = p.read_text(encoding="utf-8")
pairs = [
    ("toHaveText('Showing 57 of 57, newest first');", "toHaveText('Showing 58 of 58, newest first');"),
    ("toHaveText('Showing 20 of 57, newest first');", "toHaveText('Showing 20 of 58, newest first');"),
    ("toHaveText('Showing 10 of 57, newest first');", "toHaveText('Showing 10 of 58, newest first');"),
    ("    await expect(rows).toHaveCount(57);\n    for (let i = 0; i < 57;", "    await expect(rows).toHaveCount(58);\n    for (let i = 0; i < 58;"),
    ("page.getByText('Showing 12 of 57, newest first')", "page.getByText('Showing 13 of 58, newest first')"),
    ("expect((xml.match(/<item>/g) || []).length).toBe(57);", "expect((xml.match(/<item>/g) || []).length).toBe(58);"),
    ("await expect(page.locator('.st-card')).toHaveCount(57);", "await expect(page.locator('.st-card')).toHaveCount(58);"),
    ("// the search reads each study's plain summary and industries too: twelve studies cover spirits (v0.46 added)\n    await expect(page.getByText(/^Showing 12 of",
     "// the search reads each study's plain summary and industries too: thirteen studies cover spirits (v0.46, AIAS 3.0 added)\n    await expect(page.getByText(/^Showing 13 of"),
]
for a, b in pairs:
    n = t.count(a)
    if n != 1:
        raise SystemExit(f"{n} matches: {a[:70]}")
    t = t.replace(a, b)
p.write_text(t, encoding="utf-8")
print("ok", len(pairs))
