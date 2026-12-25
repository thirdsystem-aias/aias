"""Puts the tables of the registration in place, from the files. Run before the manifest."""
import csv, json, re
from collections import OrderedDict
from pathlib import Path
P = Path(__file__).resolve().parent; D = P / "PRE_REGISTRATION_v0_96.md"
t = D.read_text()
def put(name, body):
    global t
    t, n = re.subn(rf"(<!-- {name} -->\n).*?(<!-- end {name} -->)", lambda m: m.group(1) + body.strip() + "\n" + m.group(2), t, flags=re.S); assert n == 1, name
f = OrderedDict()
for r in csv.DictReader(open(P / "forecasts_v0_96.csv")): f.setdefault((r["study"], r["test"], r["counts"], r["figure_80_percent_range"], r["why"]), []).append(f"{r['label'].capitalize()} {r['chance']}")
for kind in ("test", "beside"):
    put("forecasts " + kind, "| Study | Test | Our chances, % | Figure we expect (80% range) | Why |\n|---|---|---|---|---|\n" + "\n".join(f"| {k[0]} | {k[1]} | {', '.join(v)} | {k[3] or '-'} | {k[4]} |" for k, v in f.items() if k[2] == kind))
m = json.load(open(P / "made_up_v0_96.json"))
trip = lambda v: f"{v['CONFIRMED']} / {v['UNDETERMINED']} / {v['FALSIFIED']}"
put("made up past", "| Made-up forecaster | Lead over always yes, points | Conf. / undet. / fals., % |\n|---|---|---|\n" + "\n".join(f"| {k} | {100 * v['difference']:.0f} | {trip(v)} |" for k, v in m["past"].items()))
put("made up next", "| Results come | Mean gain | Conf. / undet. / fals., % |\n|---|---|---|\n" + "\n".join(f"| {k} | {v['gain'] + 0:.2f} | {trip(v)} |".replace("| -0.00 |", "| 0.00 |") for k, v in m["next"].items()))
a1, a2 = json.load(open(P / "agreement_first_run_v0_96.json")), json.load(open(P / "agreement_v0_96.json"))
nm = {"scope": "Is it a test with an answer", "outcome": "What came out", "expected": "What was expected", "known": "Was the answer known", "kind": "Kind of claim"}
put("agreement", "| Field | Tests | Same, first run | Kappa | Same, second run | Kappa |\n|---|---|---|---|---|---|\n" + "\n".join(f"| {n} | {a2[k]['tests']} | {100 * a1[k]['share']:.0f}% | {a1[k]['kappa']:.2f} | {100 * a2[k]['share']:.0f}% | {a2[k]['kappa']:.2f} |" for k, n in nm.items()))
D.write_text(t); print("tables in place", a2["label_found"])
