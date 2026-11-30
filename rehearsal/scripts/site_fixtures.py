"""Rehearsal: the mechanical site edits the first check run asked for (AIAS 3.0 wired as study 58)."""
import json
import subprocess
from pathlib import Path

W = Path("/Users/pablou/aias/_worktrees/rehearsal-site-aias-3.0")


def sub(rel, old, new, count=1):
    p = W / rel
    t = p.read_text(encoding="utf-8")
    n = t.count(old)
    if n != count:
        raise SystemExit(f"{rel}: {n} matches for {old[:80]!r}")
    p.write_text(t.replace(old, new), encoding="utf-8")
    print("ok", rel, old[:60])


# 1. abstracts.py regenerates every abstract and damages eight of them: keep HEAD's, add only AIAS 3.0
old = json.loads(subprocess.run(["git", "-C", str(W), "show", "HEAD:content/abstracts.json"], capture_output=True,
                                text=True).stdout)
new = json.loads((W / "content/abstracts.json").read_text(encoding="utf-8"))
old["abstracts"] = {"AIAS 3.0": new["abstracts"]["AIAS 3.0"], **old["abstracts"]}
raw = subprocess.run(["git", "-C", str(W), "show", "HEAD:content/abstracts.json"], capture_output=True, text=True).stdout
indent = 1 if raw.startswith('{\n "') else 2
(W / "content/abstracts.json").write_text(json.dumps(old, ensure_ascii=False, indent=indent) + "\n", encoding="utf-8")
print("abstracts.json: HEAD + AIAS 3.0 only")

# 2. the slug also lives in convert-boards.mjs (the hand-off note names only the Studies board's SLUGS)
sub("scripts/convert-boards.mjs", "'AIAS 2.0': 'aias-2-0', 'v0.27 + v0.28'", "'AIAS 2.0': 'aias-2-0', 'AIAS 3.0': 'aias-3-0', 'v0.27 + v0.28'")

# 3. counts and the release flip
sub("tests/unit/pages-nov9.test.ts", "expect(studies).toHaveLength(57);", "expect(studies).toHaveLength(58);")
sub("tests/unit/plain.test.ts", "expect(studies).toHaveLength(57);", "expect(studies).toHaveLength(58);")
sub("tests/unit/plain.test.ts", "toEqual(['AIAS 2.0', 'v0.23',", "toEqual(['AIAS 2.0', 'AIAS 3.0', 'v0.23',")
sub("tests/unit/tools.test.ts", "expect(v.rows).toHaveLength(57);", "expect(v.rows).toHaveLength(58);")
sub("tests/unit/tools.test.ts", "'Showing 57 of 57, newest first'", "'Showing 58 of 58, newest first'")
sub("tests/unit/tools.test.ts", "of 57, newest first`", "of 58, newest first`")
sub("tests/e2e/site.spec.ts", "expect(hrefs.length).toBe(105);   // 96 reports and papers + 9 two-page briefs",
    "expect(hrefs.length).toBe(107);   // 98 reports and papers + 9 two-page briefs")
sub("tests/unit/methodology.test.ts", "['Sentiment', 'Planned', true], ['Coverage', 'Planned', true],",
    "['Sentiment', 'Planned', true], ['Coverage', 'Published', true],")
sub("tests/unit/methodology.test.ts", "['Sentiment', ''], ['Coverage', ''], ['Grounding', ''],",
    "['Sentiment', ''], ['Coverage', 'AIAS 3.0'], ['Grounding', ''],")
sub("tests/unit/methodology.test.ts",
    "toEqual(['Planned', [['v1.19', '/studies/v1-19/'], ['v1.12', '/studies/v1-12/']]]);",
    "toEqual(['Published', [['AIAS 3.0', '/studies/aias-3-0/'], ['v1.19', '/studies/v1-19/'], ['v1.12', '/studies/v1-12/']]]);")
sub("tests/unit/methodology.test.ts", "    const c = M.score.parts.find((p: any) => p.id === 'coverage');\n    expect(c.status).toBe('Planned');",
    "    const c = M.score.parts.find((p: any) => p.id === 'coverage');\n    expect(c.status).toBe('Published');")

# 4. SYNTHETIC rehearsal only: the plain 'short' drafted in the pending file has six sentences (the test allows
#    two to four); the real one is written from the published abstract at the hand-off. Here: its first paragraph.
b = W / "boards/Studies.dc.html"
pj = json.loads((W / "content/plain.json").read_text(encoding="utf-8"))
first = ("AIAS 3.0 adds a third score, Coverage: whether AI answers name a brand across the buying situations of its "
         "category or only in a few, read against how often the brand is named at all.")
s_old = pj["studies"]["AIAS 3.0"]["short"]
assert s_old.startswith(first)
cut = s_old.index("One combined score")
s_new = s_old[:cut].strip()
pj["studies"]["AIAS 3.0"]["short"] = s_new
(W / "content/plain.json").write_text(json.dumps(pj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
t = b.read_text(encoding="utf-8")
enc = json.dumps(s_old, ensure_ascii=False)[1:-1]
assert t.count(enc) == 1, t.count(enc)
b.write_text(t.replace(enc, json.dumps(s_new, ensure_ascii=False)[1:-1]), encoding="utf-8")
print("plain short (rehearsal):", s_new)
