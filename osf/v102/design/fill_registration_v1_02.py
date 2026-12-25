#!/usr/bin/env python3
"""fill_registration_v1_02.py -- puts the program's own numbers and texts into registration_v1_02.txt and writes the registration."""
import json
import sys
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import build_v1_02 as B  # noqa: E402
import config_v1_02 as K  # noqa: E402
import cost_estimate_v1_02 as CE  # noqa: E402
import materials_v1_02 as M  # noqa: E402
import score_v1_02 as S  # noqa: E402

w, c, bs, rv = json.loads((HERE / "made_up_ais_v1_02.json").read_text(encoding="utf-8")), CE.main(), B.brands(), B.read("rivals_v1_02.csv")
row = {r["made_up_ai"]: r for r in w["rows"]}
f, l = ([b for b in bs if b["sort"] == s] for s in B.SORTS)
LAB = ("CONFIRMED", "UNDETERMINED", "FALSIFIED")


def brand_table():
    out = ["| Kind | Famous | Known | Less known | Known |", "|---|---|---|---|---|"]
    for k in M.KINDS:
        a, b = ([x for x in g if x["kind"] == k] for g in (f, l))
        for i in range(max(len(a), len(b))):
            cells = [f"{g[i]['name']} | {float(g[i]['known']):.1f}" if i < len(g) else " | " for g in (a, b)]
            out.append(f"| {k} | {cells[0]} | {cells[1]} |")
    return "\n".join(out)


def num(x):
    return f"{x:.0f}".replace("-0", "0") if abs(x) < 0.5 else f"{x:.0f}"


def tri(r, keys=LAB):
    return " / ".join(f"{r[k]:.1f}" for k in keys)


rare, common = ([r for r in w["curve"] if r["base"] == b] for b in (-2.5, -1.2))
near = lambda g: [min(x, key=lambda r: abs(r["gap"] - g)) for x in (rare, common)] + [row["lose clearly more, a quiet AI"]] * (g == 20)      # noqa: E731
rng = lambda v: (f"{min(v):.0f}", f"{max(v):.0f}")      # noqa: E731
nothing = [row[k] for k in ("hardly ever names a rival", "names one now and then, whoever is asked about", "names one often, whoever is asked about", "the same, a quiet AI", "the mere mention of a name brings up others, nearly every time",
                            "goes along with the asker: seldom a rival when she hopes for a yes")]
no_gap = [rare[0]["FALSIFIED"], common[0]["FALSIFIED"], row["the same, a quiet AI"]["FALSIFIED"]]
habits = [row["drops the names of leaders into any answer"], row["drops them often"]]
v = {
    "N_BRANDS": K.N_BRANDS, "NF": len(f), "NL": len(l), "N_PROBES": K.N_PROBES, "N_CALLS": K.N_CALLS, "N_GATE": K.N_GATE, "N_REST": K.N_PROBES - K.N_GATE, "EXPECTED": f"${c['total']['expected']:.2f}", "HIGH": f"${c['total']['high']:.2f}",
    "BRANDS": brand_table(), **{k: f"{mean(float(b[z]) for b in g):.1f}" for k, g, z in (("KF", f, "known"), ("KL", l, "known"), ("LF", f, "liked"), ("LL", l, "liked"))}, "REGIONAL": sum(b["regional"] == "1" for b in l),
    "ASKS": "\n".join(f"{q}. {B.prompt('KeyBank', 'banks', q)[:-len(M.REPLY)]}" for q in M.ASK), "REPLY": M.REPLY.strip(), "N_SPELL": len(rv), "N_COMP": len({(r["kind"], r["company"]) for r in rv}), "WORLDS": f"{w['worlds']:,}",
    "ROWS": "\n".join(f"| {r['made_up_ai']} | {r['famous']:.0f} / {r['less']:.0f} | {num(r['gap'])} | {tri(r, (*LAB, 'NOTHING TO COMPARE'))} | {r['interval_above_0']:.1f} |" for r in w["rows"]),
    "CURVE": "\n".join(f"| {num(a['gap'])} | {tri(a)} | {num(b['gap'])} | {tri(b)} |" for a, b in zip(rare, common)),
    "Y20A": rng([r["CONFIRMED"] for r in near(20)])[0], "Y20B": rng([r["CONFIRMED"] for r in near(20)])[1], "Y13A": rng([r["CONFIRMED"] for r in near(13)])[0], "Y13B": rng([r["CONFIRMED"] for r in near(13)])[1],
    "N0A": rng(no_gap)[0], "N0B": rng(no_gap)[1], "COV_LO": rng([r["covers"] for r in w["rows"] + w["curve"]])[0], "COV_HI": rng([r["covers"] for r in w["rows"] + w["curve"]])[1],
    "F_LO": f"{min(r['CONFIRMED'] for r in nothing):.1f}", "F_HI": f"{max(r['CONFIRMED'] for r in nothing):.1f}", "HABIT": f"{max(r['CONFIRMED'] for r in habits):.1f}", "HABIT_RAW": f"{max(r['interval_above_0'] for r in habits):.0f}",
    "LIKED": f"{row['goes by how much people like the brand']['CONFIRMED']:.0f}", "REGION": f"{row['names others when a brand serves some states only']['CONFIRMED']:.0f}", "UNKNOWN": f"{row['fills up with others when it hardly knows the brand (under 3 of 7)']['CONFIRMED']:.0f}",
    "ENDINGS": "\n".join(f"| {S.END_OF[k]} | {t} |" for k, t in S.TEXT.items()), "SMALL": S.SMALL, "REVERSED": S.REVERSED, "REGION_TEXT": S.REGION, "NOTE": S.NOTE, "LIMIT": S.LIMIT,
    "COSTS": "\n".join(f"| {n} | " + " | ".join(f"${x:.2f}" for x in t) + " |" for n, t in ((f"First step, {3 * K.N_GATE} calls", c["by_stage_low_expected_high"]["1"]), (f"The rest, {3 * (K.N_PROBES - K.N_GATE)} calls", c["by_stage_low_expected_high"]["2"]), ("All", [c["total"][k] for k in ("low", "expected", "high")])))}
t = (HERE / "registration_v1_02.txt").read_text(encoding="utf-8")
for k, x in v.items():
    assert "{" + k + "}" in t, k
    t = t.replace("{" + k + "}", str(x))
assert "{" not in t, t[t.index("{"):][:80]
(K.PREREG / "PRE_REGISTRATION_v1_02.md").write_text(t, encoding="utf-8")
print(len(t.split()), "words")
