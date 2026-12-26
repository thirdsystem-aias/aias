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

ST = {r["world"]: r for r in json.loads((HERE / "stricter_rules_v1_02.json").read_text(encoding="utf-8"))["rows"]}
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
habits = [row["drops the names of leaders into any answer"], row["drops them often"]]
v = {
    "N_BRANDS": K.N_BRANDS, "NF": len(f), "NL": len(l), "N_PROBES": K.N_PROBES, "N_CALLS": K.N_CALLS, "N_GATE": K.N_GATE, "N_REST": K.N_PROBES - K.N_GATE, "EXPECTED": f"${c['total']['expected']:.2f}", "HIGH": f"${c['total']['high']:.2f}",
    "BRANDS": brand_table(), **{k: f"{mean(float(b[z]) for b in g):.1f}" for k, g, z in (("KF", f, "known"), ("KL", l, "known"), ("LF", f, "liked"), ("LL", l, "liked"))}, "REGIONAL": sum(b["regional"] == "1" for b in l),
    "ASKS": "\n".join(f"{q}. {B.prompt('KeyBank', 'banks', q)[:-len(M.REPLY)]}" for q in M.ASK), "REPLY": M.REPLY.strip(), "N_SPELL": len(rv), "N_COMP": len({(r["kind"], r["company"]) for r in rv}), "WORLDS": f"{w['worlds']:,}",
    "ROWS": "\n".join(f"| {r['made_up_ai']} | {r['famous']:.0f} / {r['less']:.0f} | {num(r['gap'])} | {tri(r, (*LAB, 'NOTHING TO COMPARE'))} | {r['interval_above_0']:.1f} |" for r in w["rows"]),
    "CURVE": "\n".join(f"| {num(a['gap'])} | {tri(a)} | {num(b['gap'])} | {tri(b)} |" for a, b in zip(rare, common)),
    "Y20A": rng([r["CONFIRMED"] for r in near(20)])[0], "Y20B": rng([r["CONFIRMED"] for r in near(20)])[1], "Y13A": rng([r["CONFIRMED"] for r in near(13)])[0], "Y13B": rng([r["CONFIRMED"] for r in near(13)])[1],
    "COV_LO": rng([r["covers"] for r in w["rows"] + w["curve"]])[0], "COV_HI": rng([r["covers"] for r in w["rows"] + w["curve"]])[1],
    "F_LO": f"{min(r['CONFIRMED'] for r in nothing):.1f}", "F_HI": f"{max(r['CONFIRMED'] for r in nothing):.1f}", "HABIT": f"{max(r['CONFIRMED'] for r in habits):.1f}", "HABIT_RAW": f"{max(r['interval_above_0'] for r in habits):.0f}",
    "LIKED": f"{row['goes by how much people like the brand']['CONFIRMED']:.0f}", "REGION": f"{row['names others when a brand serves some states only']['CONFIRMED']:.0f}", "UNKNOWN": f"{row['fills up with others when it hardly knows the brand (under 3 of 7)']['CONFIRMED']:.0f}",
    "ENDINGS": "\n".join(f"| {S.END_OF[k]} | {t} |" for k, t in S.TEXT.items()), "SMALL": S.SMALL, "REVERSED": S.REVERSED, "REGION_TEXT": S.REGION, "NOTE": S.NOTE, "LIMIT": S.LIMIT,
    "COSTS": "\n".join(f"| {n} | " + " | ".join(f"${x:.2f}" for x in t) + " |" for n, t in ((f"First step, {3 * K.N_GATE} calls", c["by_stage_low_expected_high"]["1"]), (f"The rest, {3 * (K.N_PROBES - K.N_GATE)} calls", c["by_stage_low_expected_high"]["2"]), ("All", [c["total"][k] for k in ("low", "expected", "high")])))}
CLEAR = [r for k, r in row.items() if k.startswith("lose clearly more")]
FLAT = [row[k] for k in ("names one now and then, whoever is asked about", "names one often, whoever is asked about", "the same, a quiet AI", "goes along with the asker: seldom a rival when she hopes for a yes")] + [rare[0], common[0]]
MIDDLE = [r for r in rare + common if 5 <= r["gap"] <= 15]
half, c1, c2, c3 = (ST[k] for k in ("goes along with her only if the brand is famous", "lose clearly more", "lose clearly more, a quiet AI", "lose clearly more, but rivals are rare"))
for x, k in ((half, "goes along with her only if the brand is famous"), (c1, "lose clearly more"), (c2, "lose clearly more, a quiet AI"), (c3, "lose clearly more, but rivals are rare")):
    assert x["halves_90"] == row[k]["CONFIRMED"], (k, x, row[k]["CONFIRMED"])      # the two programs agree on the rule as it is
v.update(zip(("N0A", "N0B"), rng([r["FALSIFIED"] for r in FLAT])))
und = lambda g: rng([r["UNDETERMINED"] for r in g])      # noqa: E731
v.update({"H_OLD": f"{half['first_draft']:.0f}", "H_NEW": f"{half['halves_90']:.0f}", "P1": f"{c1['first_draft'] - c1['halves_90']:.1f}", "P2": f"{c2['first_draft'] - c2['halves_90']:.1f}", "ONEAI": f"{row['one model does it clearly, two don' + chr(39) + 't']['CONFIRMED']:.0f}",
          **{f"C{i}_{n}": f"{x[k]:.0f}" for i, x in ((1, c1), (2, c2), (3, c3)) for n, k in (("OLD", "first_draft"), ("NEW", "halves_90"), ("AI", "halves_and_models_90")) if (i, n) != (3, "AI")},
          **{f"{n}_{e}": x for n, g in (("U", MIDDLE), ("N", FLAT), ("C", CLEAR), ("D", habits)) for e, x in zip(("LO", "HI"), und(g))}})
CL, NAME = "Claude Opus 5.6", {"gpt-6-astra": "GPT-6 Astra", "gemini-4-carbon": "Gemini 4 Carbon"}
new = {q: NAME[x] for q, x in M.WRITER.items() if x != CL}
alike = {q: NAME[x] for q, x in M.ALIKE.items()}
assert len(new) + len(alike) in (0, 2), "one of the two writers is missing: finish block 0b or undo it"
both = " and ".join(f"question {q} by {x}" for q, x in new.items())
if alike:
    (q2, a2), (q3, a3) = *new.items(), *alike.items()      # one new question, and one that both wrote
    dropped = M._F[str(q3)]["dropped"].replace("{B}", "KeyBank")
v.update({"WHO_ASKS": f"{CL} wrote all six." if not new else f"{CL} wrote four of them, and two were written before the lock by the other two makers' models, from one page of rules: {both}. Which two, and by whom, was drawn by a program before either was asked (`wordings_v1_02.py`)." if not alike else
          f"{CL} wrote four of them and {a2} wrote question {q2}. Question {q3} stands in words that {CL} and {a3} each wrote. This is how it came about. Before the lock the other two makers' models were asked for one question each, from one page of rules without a wording of ours. "
          f"Which two, and by whom, was drawn by a program first (`wordings_v1_02.py`). {a3}'s first answer was, word for word, the question that we had, and the program refused it as a repeat. Its second one, \"{dropped}\", left out what the buyer wants. We dropped it before any answer to a question of the study existed (`DEVIATIONS.md`, Entry 5).",
          "LIMIT_ASKS": "The six questions are ours and were written by one AI." if not new else f"Four of the six questions were written by one AI, and {both}. Each of the three makers has a model that wrote questions and one that answers them." if not alike else
          f"Four of the six questions were written by one AI, Claude, and question {q2} by {a2}. For question {q3}, Claude and {a3} each wrote the same words. The models of these three makers also answer.",
          "MAKERS_ASK": "" if not new else f" Each of the three also answers one question or more that it wrote or that a model of its maker wrote ({both})." if not alike else
          f" Claude Fable 5.2 answers five questions that another model of its maker wrote. {a3} wrote the words of one of these too (question {q3}), and answers it. {a2} answers one that it wrote (question {q2}).",
          "TOOLS_ASK": "" if not new else f" Two questions were written by other AIs: {both}." if not alike else f" {a2} wrote question {q2}, and {a3} wrote the same words as Claude for question {q3}.",
          "WRITE_COST": "" if not new else " The writing of two questions before the lock counts toward both.",
          "LOG_ASKS": "" if not new else " The same revision: two of the six questions come from the other two makers' models (Entry 5)." if not alike else f" The same revision: question {q2} comes from {a2}, and question {q3} stands in words that Claude and {a3} each wrote (Entry 5)."})
t = (HERE / "registration_v1_02.txt").read_text(encoding="utf-8")
for k, x in v.items():
    assert "{" + k + "}" in t, k
    t = t.replace("{" + k + "}", str(x))
assert "{" not in t, t[t.index("{"):][:80]
(K.PREREG / "PRE_REGISTRATION_v1_02.md").write_text(t, encoding="utf-8")
print(len(t.split()), "words")
