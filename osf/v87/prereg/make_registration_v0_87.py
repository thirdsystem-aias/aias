"""make_registration_v0_87.py -- writes the power table into the registration from power_v0_87.json (between the two marks)."""
import json
from pathlib import Path

P = Path(__file__).parent
d = json.loads((P / "power_v0_87.json").read_text())
t = ["| Made-up AIs | Finds | Average gap, points | Lifted alone | of these, named most too | Undetermined | Not lifted alone |", "|---|---|---|---|---|---|---|"]
for k, r in d["chances"].items():
    t.append(f"| {k[0].upper() + k[1:]} | {r['finds']} | {100 * r['gap']:.0f} | {100 * r['LIFTED ALONE']:.0f} | {100 * r['LIFTED ALONE and named most']:.0f} | {100 * r['UNDETERMINED']:.0f} | {100 * r['NOT LIFTED ALONE']:.0f} |")
f = P / "PRE_REGISTRATION_v0_87.md"
s = f.read_text()
a, b = "<!-- power -->\n", "<!-- end power -->"
f.write_text(s[:s.index(a) + len(a)] + "\n".join(t).replace("| -0 |", "| 0 |") + "\n" + s[s.index(b):])
