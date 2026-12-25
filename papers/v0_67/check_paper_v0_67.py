#!/usr/bin/env python3
"""Checks every number of the v0.67 paper against its source, with its own rounding. Reads the finished text, never the script that wrote it.
check_paper_v0_67.py PAPER.md STUDY_FOLDER --cars-wave4 F --cars-wave5 F --chains F --v043 VERDICTS.json --v075 VERDICTS.json
Each claim below is a sentence part with the value worked out here. A number of the paper that no claim covers is printed, and the check fails."""
import argparse
import csv
import json
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

a = argparse.ArgumentParser()
a.add_argument("paper", type=Path), a.add_argument("folder", type=Path)
for k in ("--cars-wave4", "--cars-wave5", "--chains", "--v043", "--v075"):
    a.add_argument(k, required=True)
a = a.parse_args()
S = a.folder
J = lambda p: json.loads(Path(p).read_text())      # noqa: E731
r, w, riv, terms = J(S / "v67_results.json"), J(S / "v67_reading_without_13.json"), J(S / "postlock/rivals.json"), J(S / "data/terms.json")
here = Path(__file__).resolve().parent
p1, bm, mc = J(here / "posthoc_without_pull_1.json"), J(here / "posthoc_by_model.json"), J(a.v043)["manipulation_checks"]["MC_Concurrent"]
old = [q for q in J(a.v043)["unit_table"] if q["sub"] == "v0.22"]
reg = {q["unit_id"]: q for f in ("cars", "fast_food_chains") for q in csv.DictReader(open(S / f"registries/{f}.csv", encoding="utf-8"))}
sec, al, q1, q2 = r["secondary"], r["all_units"], r["question_1_cars"], r["question_2_all"]
U = [u for u in r["unit_table"] if u["search_4w"] is not None and u["search_52w"] is not None]
cat = lambda c: [u for u in U if u["category"] == c]      # noqa: E731

R = lambda x, d: str(Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)).replace("-", "−")      # noqa: E731
f2 = lambda x: R(x, 2)      # noqa: E731
P = lambda x: R(100 * x, 0) + "%"      # noqa: E731
CI = lambda c: f"{f2(c[0])} to {f2(c[1])}"      # noqa: E731
near = lambda x: R(x, 3) if abs(x - .2) < .005 or abs(x) < .005 else f2(x)      # noqa: E731


def corr(x, y):
    """Rank correlation inside each category, pooled, worked out here from the unit table."""
    A, B = [], []
    for c in ("CAR", "QSR"):
        rows = cat(c)
        for z, k in ((A, x), (B, y)):
            v = rankdata([round(u[k], 10) for u in rows])
            z.extend(v - v.mean())
    return float(np.dot(A, B) / np.sqrt(np.dot(A, A) * np.dot(B, B)))


ns, nz, zs = corr("inc_all", "search_4w"), corr("inc_all", "size"), corr("search_4w", "size")
bad = [k for k, x, y in (("naming and search", ns, al["search_and_inclusion"]), ("naming and sales", nz, al["size"]["rho"]), ("search and sales", zs, al["search_and_size"]),
                         ("partial", (ns - nz * zs) / ((1 - nz ** 2) * (1 - zs ** 2)) ** .5, q2["uncorrected"]["partial"])) if abs(x - y) > 1e-9]
t = a.paper.read_text(encoding="utf-8").split("\\end{titlepage}")[1]
seen, claims = [False] * len(t), 0


def say(s, n=1):
    """The text s stands in the paper at least n times; its numbers are then covered."""
    global claims
    claims += 1
    at = [m.start() for m in re.finditer(re.escape(s) + r"(?![\d.]*\d)", t)]
    if len(at) < n:
        bad.append(f"expected {n}, found {len(at)}: {s}")
    for i in at:
        seen[i:i + len(s)] = [True] * len(s)


nC, nQ, n = len(cat("CAR")), len(cat("QSR")), len(U)
zero = {c: sum(u["inc_all"] == 0 for u in cat(c)) for c in ("CAR", "QSR")}
grid = q2["by_reliability_of_size"]
unc = q2["uncorrected"]
sh = lambda z, k="0.72": z["share_of_rank_variance"][k]      # noqa: E731
kinds = [terms[u["unit_id"]]["kind"] for u in U]
span = lambda kind: "{} to {}".format(*[round(1000 * f(q["inconclusive"] for q in riv if q["kind"] == kind and "shift" not in q)) for f in (min, max)])      # noqa: E731
# results
say(f"for {nC} car makes and {nQ} fast-food chains"), say(f"The analysis covers {nC} makes and {nQ} chains")
say(f"is {f2(q1['rho'])} (95% interval {CI(q1['ci95'])})"), say(f"is {f2(q1['rho'])} (95% interval {CI(q1['ci95'])}, {nC} makes)")
say(f"rank the {n} brands almost alike (rank correlation {f2(zs)})"), say(f"correlate at {f2(zs)} over the {n} brands")
say(f"partial correlation is {near(unc['partial'])} ({CI(unc['ci95'])})"), say(f"partial is {near(unc['partial'])} (95% interval {CI(unc['ci95'])}; one-sided permutation p = {R(q2['p_one_sided_uncorrected'], 4)})")
say(f"are named more ({f2(nz)}, {CI(al['size']['ci95'])})"), say(f"the correlation is {f2(nz)} ({CI(al['size']['ci95'])}, {n} brands)"), say(f"correlate at {f2(ns)}, and naming and sales at {f2(nz)} ({CI(al['size']['ci95'])})")
say(f"({f2(sec['chains_only']['size']['rho'])}, {CI(sec['chains_only']['size']['ci95'])})")
s1, sa = sh(q1), sh(al["size"])
say(f"estimated {P(s1['estimate_if_sales_are_size'])} of the order of naming (interval {P(s1['interval'][0])} to {P(s1['interval'][1])})")
rel = J(here / "posthoc_reliability.json")
own, w4, link = rel["this study"]["cars"], rel["v0.42, fourth wave"], rel["earlier link with search"]
top = lambda z: q1["ci95"][1] ** 2 / (z * .8)      # noqa: E731
say(f"on the {nC} makes and their {own['answers']} answers gives {f2(own['coefficient'])} ({CI(own['ci95'])}) for naming, where the interval of the share reaches {P(top(own['coefficient']))}")
say(f"The registration takes {f2(w4['pooled'])} for that reliability"), say(f"as the average over {w4['n']} brands in five categories"), say("reliability of naming of about 0.70 or more"), say("at every reliability of naming from 0.60 to 0.90"), say("the fourth wave of the program (v0.42)"), say(f"The {f2(own['coefficient'])} and the figures by model")
if not (top(own["coefficient"]) > .5 and top(.69) > .5 > top(.70)) or any(al["size"]["ci95"][0] ** 2 / z > .5 or al["size"]["ci95"][1] ** 2 / z / .8 < .5 for z in (.6, .9)):
    bad.append("the reading of the share at other reliabilities")
say(f"At 0.70 for sales, the value of the firm grade, it reaches {P(q1['ci95'][1] ** 2 / .72 / .7)}")
rk = {q["brand"]: -int(q["size_rank"]) for q in reg.values() if q["category"] == "CAR" and q["scored_before"] == "1"}
pair = [(q["L"], rk[q["unit"]]) for q in old if q["unit"] in rk]
say(f"In the four weeks to June 6, 2026, they correlate with sales at {f2(np.corrcoef(*(rankdata(z) for z in zip(*pair)))[0, 1])}"), say(f"over {nC} of the {sum(q['category'] == 'CAR' for q in reg.values())} makes")
byq = J(here / "posthoc_by_question.json")
sd = byq["first_test_share_upper_end_over_200_other_seeds"]
say(f"over 200 other seeds the upper end ran from {100 * sd['min']:.1f}% to {100 * sd['max']:.1f}%")
B3 = lambda c, k: f"{f2(byq[c][k]['rho'])} ({CI(byq[c][k]['ci95'])})"      # noqa: E731
say(f"most reliable makes, the correlation is {B3('cars', 'questions 1 to 3')}"), say(f"iconic identity it is {B3('cars', 'questions 4 to 6')}"), say(f"the same halves give {B3('chains', 'questions 1 to 3')} and {B3('chains', 'questions 4 to 6')}")
say(f"popular chains give {f2(byq['chains']['without question 4']['rho'])}"), say("both categories together (Table 4)")
for k, lab in (("inc_standing", "questions 1 to 3"), ("inc_other", "questions 4 to 6")):      # worked out again from the committed unit table
    for c, n_ in (("CAR", "cars"), ("QSR", "chains")):
        z = np.corrcoef(rankdata([round(u[k], 10) for u in cat(c)]), rankdata([u["size"] for u in cat(c)]))[0, 1]
        if abs(z - byq[n_][lab]["rho"]) > 1e-9:
            bad.append(f"{n_}, {lab}: {z}")
say("two assumed reliabilities, 0.72 for naming and 0.80 for sales"), say("at the registered reliability of 0.80")
say(f"Over all {n} brands sales account for an estimated {P(sa['estimate_if_sales_are_size'])} of the order (interval {P(sa['interval'][0])} to {P(sa['interval'][1])})")
say(f"{f2(bm['cars']['anthropic'])} for Claude Fable 5.2, {f2(bm['cars']['openai'])} for GPT-6 Astra and {f2(bm['cars']['google'])} for Gemini 4 Argon")
say(f"reliability above {f2(zs ** 2)}, the square"), say(f"fails in {P(grid['0.8']['undefined_draws'] / 10000)} of the draws")
say(f"at {f2(.8 ** .5)} at most with a reliability of 0.80")
u1 = p1["uncorrected"]
say(f"the second test is {near(u1['partial'])} ({CI(u1['ci95'])})")
say(f"No answer names {P(zero['CAR'] / nC)} of the makes and {P(zero['QSR'] / nQ)} of the chains"), say(f"No answer names {zero['CAR']} of the makes and {zero['QSR']} of the chains")
nb = sec["units_never_scored_before"]
say(f"For the {nb['n']} brands never scored before the corrected partial is {f2(nb['beyond_size']['partial'])}, without an interval, because {P(nb['beyond_size']['by_reliability_of_size']['0.8']['undefined_draws'] / 10000)} of its draws")
say(f"({sec['without_agency_ties']['n']} and {w['n']} brands)"), say(f"drop {n - sec['without_agency_ties']['n']} and {n - w['n']}.")
o = sec["other_three_questions"]["beyond_size"]["uncorrected"]
say(f"({near(o['partial'])}, {CI(o['ci95'])})")
say(f"follow only size gave it in {span('size')} of 1,000 samples"), say(f"know only fame in {span('fame')}.")
say(f"stand for {kinds.count('topic')} of the brands, and the plain name for five")
say(f"({f2(link['naming rate'])} over {mc['n']} brands, and {f2(mc['rho'])} for the averaged score")
Z = [q for q in J(a.v043)["unit_table"] if q["L"] is not None]      # both links worked out again from the file of v0.43
for key, val in (("P", mc["rho"]), ("pi", link["naming rate"])):
    X, Y = (np.concatenate([(lambda v: v - v.mean())(rankdata([round(q[k], 9) for q in Z if q["sub"] == c])) for c in sorted({q["sub"] for q in Z})]) for k in (key, "L"))
    if len(Z) != mc["n"] or abs(X @ Y / ((X @ X) * (Y @ Y)) ** .5 - val) > 1e-9:
        bad.append(f"earlier link with search, {key}")
if sum(kinds.count(k) for k in ("topic", "plain")) != n or kinds.count("plain") != 5:
    bad.append("kinds of search terms")
if sum(u["estimate"] for u in U) != 25 or t.count("Twenty-five sales figures") != 1:
    bad.append("estimated sales figures")
if r["leave_one_out_partial"] is not None or r["low_search_index"] != {"CAR": [], "QSR": []}:
    bad.append("leave-one-out or few searches")
five = 0
for c in ("CAR", "QSR"):
    for part in np.array_split(sorted(cat(c), key=lambda u: -u["size"]), 3):
        m = np.median([u["search_4w"] for u in part])
        five += np.mean([u["size"] for u in part if u["search_4w"] > m]) > np.mean([u["size"] for u in part if u["search_4w"] <= m])
if five != 5:
    bad.append(f"the chart: {five} of six groups")
# section 3.4: worked out here from the results file of v0.75 and the unit table, with a root search in place of the formula of the margin
v75 = J(a.v075)
n75 = 1 / (v75["R_Kappa"]["value"] / 6 + v75["R_Style_in_the_printed_margins"])


def ends(p):
    """The shares q whose test against p gives exactly 1.959964 standard errors: Wilson's interval, found by halving."""
    out = []
    for end in (0.0, 1.0):
        lo, hi = p, end
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if abs(p - m) <= 1.959964 * (m * (1 - m) / n75) ** .5 else (lo, m)
        out.append(lo)
    return out


half = " to ".join(P(z) for z in ends(.5))
say(f"in half of the answers runs from {half} with other questions"), say(f"the 95% margin of a brand named in half of the answers to six questions runs from {half}, and that of a brand that no answer names reaches {P(ends(0.0)[1])}")
say(f"unless they are {R(100 * 1.959964 * (.5 / n75) ** .5, 0)} points apart")
held = v75["H_Transfer"]
say(f"held for {P(held['held'])} of 68 brands when two other AI models")
apart, moves = {}, {}
for c in ("CAR", "QSR"):
    x_ = [(u["inc_all"], v_["inc_all"]) for i, u in enumerate(cat(c)) for v_ in cat(c)[i + 1:] if u["inc_all"] or v_["inc_all"]]
    apart[c] = np.mean([(p_ - q_) ** 2 * n75 > 1.959964 ** 2 * (p_ * (1 - p_) + q_ * (1 - q_)) for p_, q_ in x_])
    d_ = [abs(u["inc_standing"] - u["inc_other"]) for u in cat(c) if u["inc_all"] >= .1]
    moves[c] = (len(d_), R(100 * np.median(d_), 0))
say(f"would set apart {P(apart['CAR'])} for makes and {P(apart['QSR'])} for chains")
say(f"For the {moves['CAR'][0]} makes named in 10% of answers or more, the median difference between the halves is {moves['CAR'][1]} points, and for the {moves['QSR'][0]} such chains it is {moves['QSR'][1]}.")
ty = next(u for u in U if reg[u["unit_id"]]["brand"] == "Toyota")
say(f"and in {P(ty['inc_other'])} of the answers to the other three")
if ty["inc_standing"] != 1 or max(apart.values()) >= .5:
    bad.append("section 3.4: Toyota, or most pairs level")
say(f"with a reliability of {f2(v75['H_Six']['value'])} ({f2(v75['H_Six']['lo'])} to {f2(v75['H_Six']['hi'])}) against other questions of that kind")
# tables
name = {"1.0": "1.00", "0.95": "0.95", "0.9": "0.90", "0.85": "0.85", "0.8": "0.80", "0.75": "0.75", "0.7": "0.70", "0.65": "0.65", "0.6": "0.60", "0.55": "0.55", "0.5": "0.50"}
for k, g in grid.items():
    say(f"| {name[k]} | {'no value' if g['partial'] is None else near(g['partial'])} | {'no value' if g['ci95'][0] is None else CI(g['ci95'])} | {g['undefined_draws']:,} |")
for z, lab in ((.6, "0.60"), (own["coefficient"], f"{f2(own['coefficient'])} (worked out for these makes)"), (.72, "0.72 (registered value)"), (.8, "0.80"), (.9, "0.90"), (1.0, "1.00")):
    say(f"| {lab} | {P(q1['rho'] ** 2 / z)} | {P(max(q1['ci95'][0], 0) ** 2 / z)} to {P(top(z))} |")
for k in ("0.72", "0.6", "1.0"):      # the scorer gives these three
    if abs(sh(q1, k)["interval"][1] - top(float(k))) > 1e-9:
        bad.append(f"share at {k}")
say("The rows for 0.60, 0.72 and 1.00 are registered")
for lab, z in (("All brands, both categories", al), ("Brands never scored before", nb), ("Car makes alone", sec["cars_only"]), ("Fast-food chains alone", sec["chains_only"]), ("The three standing questions", sec["standing_questions"]),
               ("The three other questions", sec["other_three_questions"]), ("Searches over 52 weeks", sec["search_over_52_weeks"]), ("Without estimated sales figures", sec["without_estimated_sales"]),
               ("Without the 11 marked brands", sec["without_agency_ties"]), ("Without brands with few searches", sec["without_low_search_index"])):
    b = z["beyond_size"]["uncorrected"]
    say(f"| {lab} | {z['n']} | {f2(z['size']['rho'])} ({CI(z['size']['ci95'])}) | {near(b['partial'])} ({CI(b['ci95'])}) |")
b = w["question_2"]["uncorrected"]
say(f"| Without 13 brands (declared later) | {w['n']} | not declared | {near(b['partial'])} ({CI(b['ci95'])}) |")
k3 = lambda x: f"{round(1000 * x):,}"      # noqa: E731
for lab, sel in (("Names brands at random", lambda q: q["kind"] == "none"), ("Follows true size; reliability of sales 0.80 or more", lambda q: q["kind"] == "size" and q["rel"] >= .8), ("Follows true size; reliability of sales 0.70", lambda q: q["kind"] == "size" and q["rel"] == .7),
                 ("Follows true size; reliability of sales 0.62", lambda q: q["kind"] == "size" and q["rel"] == .62), *((f"Knows only fame, which follows size at {z:.2f}", lambda q, z=z: q["kind"] == "fame" and q["fs"] == z and "shift" not in q) for z in (.9, .75, .6)),
                 ("Never names little-known brands (a cutoff on fame)", lambda q: q["kind"] == "cutoff"), ("Never names small brands; reliability of sales 0.80 or more", lambda q: q["kind"] == "cutoff_size" and q["rel"] >= .8),
                 ("Never names small brands; reliability of sales 0.70", lambda q: q["kind"] == "cutoff_size" and q["rel"] == .7), ("Follows sales in dollars; unit sales of cars measure them badly", lambda q: q["kind"] == "price"),
                 ("For comparison: follows search itself, beyond size", lambda q: q["kind"] == "real")):
    X = [q for q in riv if sel(q)]
    c = [k3(X[0][k]) if len(X) == 1 else f"{k3(min(q[k] for q in X))} to {k3(max(q[k] for q in X))}" for k in ("passed", "firm")]
    say(f"| {lab} | {c[0]} | {c[1]} |")
for c, m in (("CAR", 108), ("QSR", 54)):
    for u in cat(c):
        g = reg[u["unit_id"]]
        say(f"{g['brand'].replace(chr(39), '’')} & {g['size_rank']} & {round(u['inc_all'] * m)} of {m} \\\\")
if len(re.findall(r"^.+ & \d+ & \d+ of \d+ \\\\$", t, re.M)) != n:
    bad.append("rows of the appendix")
# questions and counts of answers, from the archived answers themselves
got = {}
for c, files, sub in (("CAR", (a.cars_wave4, a.cars_wave5), "v22"), ("QSR", (a.chains,), "QSR")):
    got[c] = {}
    for f in files:
        for line in open(f, encoding="utf-8"):
            q = json.loads(line)
            if q["substrate"] == sub and q["phase"] == "B" and q["condition"] == "S0" and q["status"] == "ok":
                got[c].setdefault((q["frame_id"], q["prompt"]), {})[(f, q["call_id"])] = q["started_utc"][:10]
    for i, (fr, pr) in enumerate(sorted(got[c]), 1):
        say(f'{i}. "{pr}"')
    k = sum(len(z) for z in got[c].values())
    if k != {"CAR": 108, "QSR": 54}[c] or len(got[c]) != 6:
        bad.append(f"{c}: {k} answers, {len(got[c])} questions")
    print(c, k, "answers; days (UTC):", sorted({d for z in got[c].values() for d in z.values()}))
# fixed by the registration, the entries or the cited works; each was read at its source and has no figure to work out
FIXED = ["the order agreed at 0.57, a figure worked out there after the result", "The bar was 80%", "the 95% margin of a brand","(section 3.4)", "of section 3.4", "Section 3.4 says", "Section 3.4 and the sentences that rest on it were added on December 25, 2026", "(Entry 10)", "(Entry 6 of the", "González Castro, 2026c", "marks eleven of the brands", "folders v42, v44 and v45", "TS-BR-v0.67-r1", "since December 25, 2026, at thirdsystem.ai/studies/v0-67/",
         "asked for 0.40 with an interval above zero", "failed below 0.20", "for 21 of them", "Monaco et al. (2026)", "1,176 brands", "about 0.9 more mentions per 100 answers, with web search off (0.87) or on (0.89)", "Malthouse et al. (2026)", "BrandRank.AI (2026)", "the same 150 questions to six assistants every day in October 2026", "earned 10.8% of the points and had 38.5% of US sales in 2025", "4.49 times its share", "Across 102 models", "in 16 of 42 categories (Parikh, 2026)",
         "González Castro, 2026a", "González Castro, 2026b", "in 2025 for 46 makes", "Data Center, 2026)", "in 2024 for 50 chains (Klein, 2025)", "Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon answered", "November 11 and December 3, 2026 (108 answers)",
         "November 24, 2026 (54 answers)", "November 8 to December 5, 2026", "the 52 weeks to the", "at least 24 hours", "index is 3 or lower", "Entry 2 of", "at 0.40 or more", "fails below 0.20", "Westfall & Yarkoni, 2016", "sales of 0.80",
         "of 0.20 or more", "end is below 0.20", "than 5 percent", "reliability of 0.70", "10,000 draws", "95% interval lies", "for 18 of the makes and 21 of the chains", "tier (0.48)", "sales table (0.57)", "the 18 makes", "of May 2026 with 2025 sales for 11", "1,000 samples for each",
         "of 1,000)", "bars of 0.40 and 0.20", "reliability of 0.80", "larger than 1,", "of 0.4 to 0.8 between", "Table 3 gives", "1.00, 0.95 and 0.90", "zero and 0.20", "below 0.05", "marks 11 brands", "without 13 brands", "value is 0.80", "at 0.70.", "Figure 1", "95% intervals",
         "without 11 and", "are for 2024", "the 50th chain", "note on 11", "section 2.5", "section 10", "Entries 0, 4 and 6", "in December 2026", "Claude Opus 5.6", "Entry 8 of", "Table 4 and parts of sections 3 to 5 (Entry 9)", "(Table 1)", "v0_67/after_v0_67", "Claude Fable 5.2, from",
         "folder osf/v67", "folder v67", "osf.io/ec6wh", "with a reliability of 0.80", "Search data for 18 of the makes", "| 95% interval |"]
for s in FIXED:
    say(s)
body = t.split("# References")[0] + "# References" + t.split("# References")[1].split("\\clearpage", 1)[1]
off = len(t.split("# References")[0])
refs = (off, t.index("\\clearpage", off))
left = []
for m in re.finditer(r"\d[\d,.]*\d|\d", t):
    i = m.start()
    if seen[i] or refs[0] <= i < refs[1]:
        continue
    line = t[t.rfind("\n", 0, i) + 1:t.find("\n", i)]
    if line.startswith("#") or line.startswith("\\") or re.match(r"\d+\. ", line) and i == t.rfind("\n", 0, i) + 1 or "JEL" in line or line.startswith("!["):
        continue
    left.append(t[max(0, i - 40):i + 20].replace("\n", " "))
print(f"claims checked: {claims}; numbers without a source: {len(left)}")
for x in left:
    print("  LEFT", x)
for x in bad:
    print("  BAD", x)
sys.exit(bool(bad or left))
