from pathlib import Path
p = Path("/Users/pablou/aias/_worktrees/rehearsal-site-aias-3.0/scripts/methodology_data.py")
t = p.read_text(encoding="utf-8")
a = "'v1.12': 'coverage', 'v1.19': 'coverage',"
b = "    ('coverage', 'Coverage', '', 'Planned', 'For how many buying needs is it named?'),"
assert t.count(a) == 1 and t.count(b) == 1
t = t.replace(a, "'v1.12': 'coverage', 'v1.19': 'coverage', 'AIAS 3.0': 'coverage',")
t = t.replace(b, "    ('coverage', 'Coverage', 'AIAS 3.0', 'Published', 'For how many buying needs is it named?'),")
p.write_text(t, encoding="utf-8")
print("ok: PART_BY_ID 'AIAS 3.0' and the Coverage row (Published, AIAS 3.0)")
