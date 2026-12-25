#!/usr/bin/env python3
"""v0.75: what was added to the texts AFTER the result (Entry 10 of DEVIATIONS.md, a draft until the author approves it). It runs after after_fill_v0_75.py.

  after_score_v0_75.py --data DATA --out OUT [--chart FILE] [--released] [--final]

It adds descriptives that answer one plain question, how far a brand's rate moves, and it corrects declared sentences that the result made wrong or unclear,
or that a second session of the same model found wrong when it reviewed the texts (all listed in Entry 10). No verdict, bar or registered figure changes. Every figure below is worked out here from the codes and from the registered file with the other
authors' questions. Each passage goes to a place that must be there exactly once. The texts as after_fill left them stay in OUT/before_entry_10."""
import argparse
import csv
import json
import shutil
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE), str(ROOT / "reports"), str(ROOT / "scripts")]
import after_fill_v0_75 as A  # noqa: E402
import brief_v0_75_content as C  # noqa: E402
import build_brief_v0_75 as B  # noqa: E402
import fill_paper_v0_75 as FP  # noqa: E402
import values_v0_75 as V  # noqa: E402

CONSUMER, MODELS = ("v0.20", "v0.21", "v0.23"), ("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon")
CATS = {"v0.20": "Skincare", "v0.21": "Makeup", "v0.23": "Premium spirits", "HOT": "Hotels", "INS": "Car insurance"}
CUT = 0.10          # brands that the two sets name in 10% of answers or more, on average
swap, curly = A.swap, A.curly


def agree(P, Q):
    f = lambda v: rankdata(np.round(v, 9)) - (len(v) + 1) / 2      # noqa: E731
    a, b = np.concatenate([f(x) for x in P]), np.concatenate([f(x) for x in Q])
    return float(a @ b / np.sqrt((a @ a) * (b @ b)))


def figures(data, res):
    read = lambda p: list(csv.DictReader(open(p, encoding="utf-8", newline="")))      # noqa: E731
    rows, units = read(data / "v75_coded.csv"), defaultdict(list)
    for b in read(V.STUDY / "prereg/brands_v0_75.csv"):
        if b["judged"] == "1":
            units[b["category"]].append(b["unit"])
    got, qs = {(r["question"], r["model"], int(r["run"])): set(r["named"].split("|")) for r in rows}, defaultdict(set)
    for r in rows:
        qs[r["category"], r["kind"]].add(r["question"])
    cube = lambda c, k: np.array([[[[float(u in got[q, m, r]) for r in (1, 2, 3)] for m in MODELS] for q in sorted(qs[c, k])] for u in units[c]])      # noqa: E731
    bank, six = {c: cube(c, "bank") for c in CATS}, {c: cube(c, "six") for c in CATS}
    o = defaultdict(list)
    for r in read(V.STUDY / "prereg/other_questions_v0_75.csv"):
        o[r["category"], r["unit"]].append(float(r["rate"]))
    other = {c: np.array([np.mean(o[c, u]) for u in units[c]]) for c in CONSUMER}
    m = lambda a: a.mean((1, 2, 3))      # noqa: E731
    x, y = np.concatenate([m(bank[c]) for c in CONSUMER]), np.concatenate([other[c] for c in CONSUMER])
    i = (x + y) / 2 >= CUT
    move, d1 = 100 * np.abs(x - y)[i], np.concatenate([bank[c][..., :2].mean((1, 2, 3)) for c in CONSUMER])
    d2 = np.concatenate([bank[c][..., 2].mean((1, 2)) for c in CONSUMER])
    again = 100 * np.abs(d1 - d2)[i]
    rng, half, three = np.random.default_rng(480), [], {}
    for _ in range(2000):
        z = []
        for c in CONSUMER:
            w, p = bank[c].mean((2, 3)), rng.permutation(36)
            z.append(w[:, p[:18]].mean(1) - w[:, p[18:]].mean(1))
        half.append(np.median(100 * np.abs(np.concatenate(z))[i]))
    for c in CATS:
        w, k = bank[c].mean((2, 3)), []
        for _ in range(2000):
            p = rng.permutation(36)
            k.append(agree([w[:, p[:3]].mean(1)], [w[:, p[3:]].mean(1)]))
        three[c] = (agree([m(six[c][:, :3])], [m(bank[c])]), agree([m(six[c][:, 3:])], [m(bank[c])]), float(np.median(k)))
    s3 = [m(six[c]) for c in CONSUMER]
    pairs, kap, st, z = {}, res.v["R_Kappa"]["value"], res.v["R_Style_in_the_printed_margins"], 1.959964
    for c in CATS:
        v, far, n = m(six[c]), 0, 0
        for a in range(len(v)):
            for b in range(a):
                if v[a] + v[b] > 0:
                    n, far = n + 1, far + (abs(v[a] - v[b]) > z * np.sqrt((kap / 6 + st) * (v[a] * (1 - v[a]) + v[b] * (1 - v[b]))))
        pairs[c] = 100 * far / n
    diff = (y - x)[i]
    s1, s2 = (np.concatenate([f(six[c]) for c in CONSUMER]) for f in (lambda b: b[..., :2].mean((1, 2, 3)), lambda b: b[..., 2].mean((1, 2))))
    plain_need = {}                                 # the bank without its nine questions a category that ask for something other than what everybody else picks
    need = {p["probe_id"]: p["levels"]["need"] for p in map(json.loads, open(V.STUDY / "prereg/probes_v0_75.jsonl", encoding="utf-8")) if p.get("levels")}
    inside = total = 0
    for c in CONSUMER:
        j = [n for n, q in enumerate(sorted(qs[c, "bank"])) if need[q] != 3]
        assert len(j) == 27
        b = plain_need[c] = m(bank[c][:, j])
        g = (27 * b + 28 * other[c]) / 55
        ok = (g > 0) & (g < 1)
        inside, total = inside + int((np.abs(b - other[c]) <= 1.96 * np.sqrt(kap * g * (1 - g) * (1 / 27 + 1 / 28)) + 1e-12)[ok].sum()), total + int(ok.sum())
    out = [not a - .01 <= q <= b + .01 for q, (a, b) in ((q, V.margin(p, kap, 36, st)) for p, q in zip(x[i], y[i]))]
    exact = {(c, u): (float(m(bank[c])[n]), float(m(six[c])[n])) for c in CATS for n, u in enumerate(units[c])}
    sets = {CATS[c]: [agree([m(six[c])], [other[c]]), agree([m(bank[c])], [other[c]]), agree([m(six[c])], [m(bank[c])])] for c in CONSUMER}
    more = {"cuts": {k: float(np.median(100 * np.abs(x - y)[(x + y) / 2 >= k / 100])) for k in (5, 20, 30)}, "again_six": float(np.median(100 * np.abs(s1 - s2)[i])), "outside_printed": int(sum(out)), "sets": sets,
            "without_need": [inside, total, agree(s3, [plain_need[c] for c in CONSUMER])], "exact": exact}
    return {**more, "n": int(i.sum()), "move": float(np.median(move)), "up20": int((diff > .2).sum()), "down20": int((diff < -.2).sum()), "max": float(move.max()), "again": float(np.median(again)), "again_max": float(again.max()),
            "half": float(np.median(half)), "level_bank": 100 * x.mean(), "level_28": 100 * y.mean(), "six_28": agree(s3, [other[c] for c in CONSUMER]), "bank_28": agree([m(bank[c]) for c in CONSUMER], [other[c] for c in CONSUMER]),
            "six_bank": agree(s3, [m(bank[c]) for c in CONSUMER]), "three": three, "spirits3_28": agree([m(six["v0.23"][:, :3])], [other["v0.23"]]), "pairs": pairs}


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--data", type=Path, required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--chart", type=Path, required=True)
    a.add_argument("--released", action="store_true"), a.add_argument("--final", action="store_true")
    a = a.parse_args()
    a.data, a.out, a.chart = a.data.resolve(), a.out.resolve(), a.chart.resolve()
    res = V.Result(a.data, a.released)
    v = res.v = json.loads((a.data / "v75_verdicts.json").read_text(encoding="utf-8"))
    if [v[h]["verdict"] for h in ("H_Transfer", "H_Typical", "H_Six")] != ["FALSIFIED", "MARGINAL", "CONFIRMED"] or res.madeup:
        A.stop("these passages belong to the registered result only")
    keep = a.out / "before_entry_10"
    if not (a.out / "as_registered").exists() or keep.exists():
        A.stop("run after_fill_v0_75.py first, and this once")
    F, r = figures(a.data, res), lambda x, n=0: V.rnd(x, n)
    names = ("PAPER.md", "REPORT.md", "SITE_PAGE.md", "site_entries.json")
    unit = {(b["category"], b["brand"]): b["unit"] for b in csv.DictReader(open(V.STUDY / "prereg/brands_v0_75.csv", encoding="utf-8", newline=""))}
    code, before = {n.lower(): c for c, n in CATS.items()}, FP.appendix(res)
    for w in res.table:                             # the file has one decimal, and rounding it again moved 15 rows by a point: rounded once, from the answers
        b6 = F["exact"][code[w["category"]], unit[code[w["category"]], w["brand"]]]
        for share, q, k in ((b6[0], 36, ("rate_36", "low_36", "high_36")), (b6[1], 6, ("rate_current_six", "low_6", "high_6"))):
            for f, z in zip(k, (share, *V.margin(share, res.k, q, res.st))):
                assert abs(100 * z - float(w[f])) < .06, (w, f, z)
                w[f] = repr(round(100 * z, 9))
    after = FP.appendix(res)
    old = {n: (a.out / n).read_text(encoding="utf-8") for n in names}
    cat, wo, dif = v["D_Six_by_category"], v["S_Without_each_model"], v["D_Brands_whose_current_six_differ"]
    g2 = lambda x: r(x, 2).replace("-0.00", "0.00").replace("-", "\u2212")      # noqa: E731

    # ---- the paper
    t = old["PAPER.md"]
    p = lambda o, n: swap(t, o, n, "PAPER.md")      # noqa: E731
    t = p("The main test asked whether that margin holds for questions by other authors in the consumer categories, and it is falsified. For", "The main test asked whether that margin holds for questions that two other AI models had written, in the three consumer categories. It is falsified. For")
    t = p("differ by no more than the margin allows, below the bar of 80%. By a rule", f"differ by no more than the margin allows, below the bar of 80%. By a rule")
    t = p("Six questions of one kind order brands with a reliability of 0.74 (95% interval 0.66 to 0.80; confirmed, as expected).", f"Six questions of one kind order brands with a reliability of 0.74 (95% interval 0.66 to 0.80; confirmed, as expected). After the result it was also worked out how far a rate moves. Among the {F['n']} consumer brands named most often, the median move was {r(F['move'])} points from one set of questions to the other, and about {r(F['again'])} when the same 36 questions were asked again a day later.")
    t = p("Two AI models from different companies had written 14 each, and the second never saw the set of the first.", "Two AI models from different companies had written 14 each, and the second never saw the set of the first. One was a Claude model, from the maker of the model that wrote the bank, and the other came from OpenAI. In this paper an author of questions is always an AI model.")
    t = p("and they reach 5% or more of the answers of GPT-6 Astra. The result", f"and those of GPT-6 Astra are {r(100 * v['D_Answers']['gpt-6-astra: name no registry brand'] / v['answers_read']['gpt-6-astra'])}% of its answers. The result")
    t = p("Asking the same six questions again within days moves a brand near one half by at most 7 points in 95% of cases. A change between two waves carries the error of both, so it has to exceed 10 points.", "A margin for the same questions is much smaller. For a brand near one half, one reading of the same six questions lies within 7 points of the rate that many repeats of them would give, in 95% of cases. A change between two readings carries the error of both, so it has to exceed 10 points.")
    q_ = v["D_Which_part_of_the_question"]
    t = p("Among the five parts of a question, the budget moves brands most, with 30% of the movement between questions.", f"Among the five parts of a question, the budget and the need move brands most, with {r(100 * q_['budget'])}% and {r(100 * q_['need'])}% of the movement between questions.")
    t = p("In 1 answers one of them is written in another way and is not counted. With those answers counted,", "In 1 answer Rhode is written in another way and is not counted. With that answer counted,")
    t = p("was added after the coding and before the scoring. A script", "was added after the coding and before the scoring. Section 3.8, the two sentences of the abstract that rest on it, what Section 3.4 says about single models, skincare and makeup, and the paragraphs of Section 4 on the six questions and on earlier studies were written after the result. Another session of the same model then checked every number and corrected some sentences (`DEVIATIONS.md`, Entry 10). A script")
    lab = [wo[k] for k in ("gemini-4-carbon", "claude-fable-5-2", "gpt-6-astra")]
    assert lab[0]["loss_hotels_and_car_insurance"] > .05 and lab[0]["p"] < .025 and all(q["loss_hotels_and_car_insurance"] <= .05 and q["p"] >= .1 for q in lab[1:])
    t = p("The label does not hang on the random draw: 200 of 200 seeds give it.", "The label does not hang on the random draw: 200 of 200 seeds give it. It does hang on the models. Without Gemini 4 Carbon the loss is {} and P is {}, which the rule would call falsified. Without Claude Fable 5.2 the loss is {} and P is {}, and without GPT-6 Astra {} and {}, which it would call confirmed.".format(*(r(q[k], 2) for q in lab for k in ("loss_hotels_and_car_insurance", "p"))))
    t = p("The archive had shown the same misfit. These six questions ask", "The archive had shown a smaller misfit there (0.49, beside 0.93). These six questions ask")
    t = p("They were close to known before the study and carry no verdict.", f"They carry no verdict, and they were not all known before. In the archive the six had fitted in skincare and makeup (0.85 and 0.84). Here they agree with the bank at {g2(cat['skincare']['current_six'])} in skincare, beside {g2(cat['skincare']['random_six'])} for six drawn at random, and at {g2(cat['makeup']['current_six'])} in makeup, beside {g2(cat['makeup']['random_six'])}. A low figure says that two sets of questions differ. It does not say which of them is better. Section 3.8 looks at the reason.")
    T3 = F["three"]
    sec = f"""## 3.8 Added after the result: how far rates move, and which questions move them

Nothing in this section was registered, and no figure in it is a test. The registered figures say how many brands leave a margin. They do not say how far a brand moves. The table does, for the {F['n']} consumer brands that the two sets of questions name in 10% of answers or more on average.

Table: How far the rate of a brand moves in skincare, makeup and premium spirits. Post hoc, {F['n']} brands.

| What changes | Median move, points |
|:---------------------------------------------------------------|---:|
| The day: the same 36 questions, day one and day two | {r(F['again'])} |
| The questions, from one source: one half of the bank and the other | {r(F['half'])} |
| The source: this study's 36 questions and the other authors' 28 | {r(F['move'])} |

The cut of 10% was chosen after the result. With a cut of 5%, 20% or 30% the last figure is {r(F['cuts'][5])}, {r(F['cuts'][20])} or {r(F['cuts'][30])}. Of the {F['n']} brands, {F['up20']} are more than 20 points higher under the other authors' questions and {F['down20']} are more than 20 points lower. The largest move is {r(F['max'])} points. From one day to the next the largest is {r(F['again_max'])}. A part of the movement is a shift of the whole list, because the other authors' questions bring up the listed brands more often (an average rate of {r(F['level_28'])}%, beside {r(F['level_bank'])}% in the bank). The order changes as well: the two sets agree at {g2(F['bank_28'])}.

**How the figures fit together.** The 1 point and the 21 points are observed, typical moves of the same brands. The 7 points of Section 3.3 are something else. They are a calculated 95% margin, for six questions and for a brand near one half, where margins are widest. So they exceed a typical move: with the same six questions the median move of these {F['n']} brands from one day to the next was {r(F['again_six'])} points. The figure to set beside the 7 is the widened margin for six questions, 35 points to either side.

**The widened margin and this one other set.** The margin with 36 questions leaves out the rate under the other authors' questions for {F['outside_printed']} of the {F['n']} brands, with one point of tolerance. The registration had said that a single other author can differ by more than this margin, which describes the average over many. A reader who has one other set in mind needs a wider margin still.

**Three sets of questions.** The bank is one set among others and no measure of the truth. The table compares it with the six in use and with the 28 of the other authors.

Table: Rank agreement between three sets of questions. Post hoc.

| Category | Six in use, other authors | Bank, other authors | Six in use, bank |
|:------------------|---:|---:|---:|
""" + "".join(f"| {n} | {g2(a_)} | {g2(b_)} | {g2(c_)} |\n" for n, (a_, b_, c_) in F["sets"].items()) + f"""| Together | {g2(F['six_28'])} | {g2(F['bank_28'])} | {g2(F['six_bank'])} |

In skincare and makeup the six in use are closer to the other authors' questions than the bank is. In premium spirits the six and the bank are about equally far from them, and they disagree with each other. Nothing here says which of the three sets is nearest to what buyers ask.

One explanation is that half of the six ask about standing in the culture: what is popular, what celebrities and influencers use, what is viral or has a cult following (in the two services: what is popular, who has the most loyal customers, what is iconic). The other half ask for the best brands, for what experts recommend and for quality. The table sets each half beside the bank. Its last column gives three questions drawn from the bank, compared with the other 33.

Table: Rank agreement with the bank. Post hoc.

| Category | Best, experts, quality | Popular, cultural | Three of the bank |
|:------------------|---:|---:|---:|
""" + "".join(f"| {n} | {g2(T3[c][0])} | {g2(T3[c][1])} | {g2(T3[c][2])} |\n" for c, n in CATS.items()) + f"""
In skincare, makeup and car insurance the explanation fits. The first half agrees with the bank as closely as three of its own questions do, or nearly, and the second half agrees less. In hotels both halves agree with it. In premium spirits the explanation is not enough. There the first half, which asks about critics, competitions and bartenders, does not agree with the bank either, though it agrees with the other authors' questions at {g2(F['spirits3_28'])}. The bank names a budget in every question. None of the 18 questions in use in these three categories does, and only 3 of the other authors' 84. That could be a reason, and it was not tested. Another possible reason is that a quarter of the bank asks for something "that isn't what everybody else picks". It explains little. Without those nine questions a category, the margin holds for {r(100 * F['without_need'][0] / F['without_need'][1])}% of {F['without_need'][1]} brands, and the six agree with the rest of the bank at {g2(F['without_need'][2])}.

**Single brands.** For {dif['differ']} of the {dif['brands']} brands in the appendix, the rate under the six in use differs from the bank's by more than the choice of questions explains. Chance would give about {r(dif['brands'] * .05)}.

"""
    t = p("# 4. Discussion\n", sec + "# 4. Discussion\n")
    P_ = F["pairs"]
    t = p("A margin made from one author's questions does not cover another author's. More than four times as many brands fall outside it as a 95% margin allows.", f"In the three consumer categories, a margin made from one author's questions did not cover the questions of two others. More than {('eight',)[int((1 - v['H_Transfer']['held']) / .05) - 8]} times as many brands fall outside it as a 95% margin allows.")
    t = p("Averaging over a bank removes the variation of single questions, and it does not remove what the questions of one bank have in common.", "Averaging over a bank reduces the variation of single questions, and it leaves what the questions of one bank have in common.")
    sp = F["sets"]["Premium spirits"]
    t = p("In premium spirits they do not serve, in the archive and here. Scores in that category describe a taste for rare and praised bottles as much as a brand's place among buyers' questions.", f"In premium spirits they and the bank give unrelated orders ({g2(sp[2])}), and each agrees with the other authors' questions about as well as the other does ({g2(sp[0])} and {g2(sp[1])}). The study cannot say which set serves that category best. The six ask about critics, competitions and hidden gems, and their scores there describe that kind of question.")
    t = p("AI models wrote the grid, the six questions in use and both sets by other authors. Real buyers may ask about things that none of them contains.", "AI models wrote the grid, the six questions in use and both sets by other authors. Real buyers may ask about things that none of them contains. The bank is a balanced set and no sample of what buyers ask, so agreement with it is no proof of quality.")
    t = p("unchanged. They name studies by their version labels.", "unchanged. In them `H_Transfer` is H1 of this paper and `H_Six` is H3.")
    t = p("reviewed the registration and the code before the lock, and wrote this text.", "reviewed the registration and the code before the lock, and wrote this text. Another one checked the text and its numbers after the result.")
    t = p(before, after)
    t = p("work with many brands, and some may be in this study. My employer", "work with many brands, and some of those brands are in this study. My employer")
    t = p("This general statement was made public before the answers were coded (`DEVIATIONS.md`, Entry 6).", "A general statement with the words \"some may be in this study\" was made public before the answers were coded (`DEVIATIONS.md`, Entry 6). The words above are firmer, because the registration lists ties with seven of the brands.")
    t = p("The marks are left out here, because no such list can be complete (see the Declarations).", "The marks are left out here, because no such list can be complete (see the Declarations). That copy rounds some figures differently, by one point at most.")
    t = p("| Part of the data | Inside the margin | Loss | Reliability |", "| Part of the data | Inside the margin | Loss | Reliability |")
    for name, _, lost, _ in res.runs:               # two decimals hid on which side of 0.05 a loss is
        if lost is not None and lost == lost:
            row = next(x for x in t.splitlines() if x.startswith(f"| {name} |") and x.count("|") == 5)
            t = p(row, row.replace(f"| {V.safe(lost, 2)} |", f"| {V.safe(lost, 3)} |"))
    t = p("so small differences between brands in them should be read as level.", f"and they describe the six questions that were asked. With the widened margin, most differences between two brands in them should be read as level. In the answers to the six questions in this study, the share of pairs that the margin sets apart is {r(P_['v0.20'])}% in skincare, {r(P_['v0.21'])}% in makeup, {r(P_['v0.23'])}% in premium spirits, {r(P_['HOT'])}% in hotels and {r(P_['INS'])}% in car insurance (worked out after the result, over pairs with at least one brand named). Results that ask the same questions again, over weeks or on newer models, are not touched by this.")
    new = {"PAPER.md": t}

    # ---- the report: the registered programs build it again with these passages in the place of theirs
    def put(d, k, o, n):
        d[k] = swap(d[k], o, n, "the report")
    C.MAIN["F"] = f"**The margin fails when somebody else writes the questions.** This was the main test, in beauty and spirits. Two other AI models had written 28 questions a category. With those, only {{{{inside}}}} of {{{{n_t}}}} brands ({{{{held}}}}) kept a share inside our margin. We'd asked for at least 90%. After the result we also worked out how far brands move. Among the {F['n']} that came up most, the typical one moved by {r(F['move'])} points. With the same 36 questions a day later, by about {r(F['again'])}."
    put(vars(C), "ONE_AUTHOR", "One other set can still land outside it more often than one time in twenty. We worked it out from these same answers, so it still needs a test of its own.", f"One other set can still land outside it. Here that happened for {F['outside_printed']} of the {F['n']} brands. We worked the margin out from these same answers, so it still needs a test of its own.")
    C.SIX["M"] = "**We can't yet say whether our own six questions are typical in hotels and car insurance.** They match the larger set a little less closely than six picked at random, and {{n_y}} brands are too few to settle it."
    k_, m_, p_ = (F["sets"][x] for x in ("Skincare", "Makeup", "Premium spirits"))
    C.SPIRITS["misfit"] = f"In skincare and makeup they agree with the other models' questions ({r(k_[0], 2)} and {r(m_[0], 2)} out of 1) more than with our larger set ({r(k_[2], 2)} and {r(m_[2], 2)}). In spirits all three sets rank brands in their own way ({r(max(p_), 2)} at most). None of them is the true one."
    share = r(100 * v["D_Answers"]["gpt-6-astra: name no registry brand"] / v["answers_read"]["gpt-6-astra"])
    C.SILENT = f"One caution: {share}% of the answers of GPT-6 Astra named none of our brands."
    A.R_GAP = A.R_GAP.replace("Our reader", "The program that reads the answers")
    put(C.EARLIER, "F", "They were printed without this margin, so treat small gaps between brands in them as level.", "But they describe the six questions we asked, and they were printed without this margin. Most gaps between two brands in them should be read as level.")
    C.NUMBERS[:] = [("{{held}}", "Brands inside our first margin with somebody else's questions: {{inside}} of {{n_t}}. It should be 95%"), (f"{r(F['move'])} points", f"Typical move of a brand with somebody else's questions ({F['n']} brands in 10% of answers or more, worked out after the result). With the same 36 questions a day later: about {r(F['again'])}"),
                    ("{{mgap6}} points", "What must separate two brands near the middle with six questions, as most of our scores have today"), ("{{m6}}", "Margin of a brand in half of the answers with six questions. With 36 it's {{m36}}")]
    B.NUMBERS[1] = {"value": r(F['move']), "unit": "points", "label": "Typical move of a brand with somebody else’s questions", "source": f"{F['n']} brands, added later. Same questions: about {r(F['again'])}"}
    B.NUMBERS[2] = {**B.NUMBERS[2], "label": "Points that must separate two brands near the middle", "source": "With six questions, as most of our scores have"}
    C.DO["F"].insert(1, "Ask for the margin beside the score. With six questions it should be a wide one.")
    first = C.text

    def text(q):
        x = first(q)
        s = x["sections"]
        j = [h for h, _ in s].index("What to keep in mind")
        s[j] = (s[j][0], [*s[j][1], A.R_SPIRITS, A.R_GAP + A.GAP[res.spell]])
        return x
    C.text = text
    res.set("author_read", A.AUTHOR, A.R_WHEN + f"The {r(F['move'])} points, and the lines on skincare, makeup, spirits and earlier scores, were added after the result. " + A.AUTHOR, "Entries 9 and 10")

    put(vars(C), "DISCLOSURE", "work with many brands, and some may be in this study", "work with many brands, and some of those brands are in this study")
    # the three tests in plain words, and the three numbers that sound alike (page 4)
    y_ = v["H_Typical"]
    two = [f"Against the larger set our six score {r(y_['current_six'], 2)} out of 1, and six picked at random {r(y_['random_six'], 2)}. That's a gap of {{{{loss}}}}. Of the random sixes, {r(100 * y_['p'], 1)}% did worse than ours", "yes if the gap is 0.05 or less and at least 10% do worse. No if the gap is larger and under 2.5% do worse"]
    tests = ["**Does the margin hold when somebody else writes the questions?** This is the main test. {{inside}} of {{n_t}} brands, {{held}}: **no (falsified)**. Our rule: yes from 90%, no under 80%.",
             f"**Do our six questions rank hotels and car insurers like six picked at random?** {two[0]}: **open (marginal)**. Our rule: {two[1]}.",
             "**Do six questions rank a category reliably?** {{rel6}} out of 1 (95% interval {{rel6_lo}} to {{rel6_hi}}): **yes (confirmed)**. Our rule: yes from 0.70, if the lower end is above 0.50. No if the upper end is under 0.70.",
             "We expected yes on the second and third from older answers. On the first, older answers pointed to a miss."]
    alike = [f"**About {r(F['again'])} point** is what we saw when the same 36 questions were asked again a day later: the typical move of {F['n']} brands.",
             f"**{r(F['move'])} points** is what we saw for the same {F['n']} brands when two other AI models had written the questions.",
             "**About {{again6}} points** is a calculation. It says how exact one reading from six questions is for a brand in half of the answers, as long as nobody changes the questions. To compare two readings, use {{change6}}."]
    block = B.L._block

    def with_mine(c, make, x, y, w, low, what, **more):
        if what == "the three tests":
            say = lambda q: B.L.paragraph(B_T[0], B.html(V.fill(q, res)[0]), "body", space_after=5)      # noqa: E731
            head = lambda q: B.L.paragraph(B_T[0], q, "subheading", space_after=4)      # noqa: E731
            make = lambda: [head("The three tests"), *map(say, tests), head("Three numbers that sound alike"), *map(say, alike)]      # noqa: E731
        return block(c, make, x, y, w, low, what, **more)
    B_T = [B.L.Tokens(B.ROOT)]
    B.L._block = with_mine

    def report_md():
        x = C.report(res)
        f = lambda q: V.fill(q, res)[0]      # noqa: E731
        i, j = x.index("| Does the margin hold"), x.index("We expected yes on")
        rows = [("Does the margin hold when somebody else writes the questions? (main test)", "{{inside}} of {{n_t}} brands ({{held}}): **no (falsified)**", "Yes from 90%. No under 80%"),
                ("Do our six questions rank hotels and car insurers like six picked at random?", two[0] + ": **open (marginal)**", two[1][0].upper() + two[1][1:]),
                ("Do six questions rank a category reliably?", "{{rel6}} out of 1 ({{rel6_lo}} to {{rel6_hi}}): **yes (confirmed)**", "Yes from 0.70, if the lower end is above 0.50. No if the upper end is under 0.70")]
        x = x[:i] + "".join("| " + " | ".join(map(f, q)) + " |\n" for q in rows) + "\n" + x[j:]
        return swap(x, "\n\n36 questions a category", "\n\n## Three numbers that sound alike\n\n" + "\n".join("- " + f(q) for q in alike) + "\n\n36 questions a category", "REPORT.md")

    # ---- the site
    e = json.loads(old["site_entries.json"])
    pl, rs = e["plain.json"]["v0.75"], e["study-results.json"]["v0.75"]
    was, intro = pl["short"], rs["tableIntro"]
    spirits, order = "and in premium spirits they rank brands in a way of their own. ", "Six questions rank a category reliably against others of the same kind (0.74 out of 1). "
    s = swap(was, ", " + spirits, ". ", "the summary")
    s = swap(s, order, "", "the summary")
    s = swap(s, "By a rule fixed beforehand", curly(f"Among the {F['n']} brands that came up most, the typical one moved by {r(F['move'])} points, and by about {r(F['again'])} when I asked the same 36 questions again a day later. ") + "By a rule fixed beforehand", "the summary")
    s = swap(s, "Caution: 5% or more of the answers of GPT-6 Astra named none of my brands.", f"Caution: {share}% of the answers of GPT-6 Astra named none of my brands.", "the summary")
    if not A.fits(s):
        A.stop(f"the site's summary is too long: {len(s.split())} words, {len(A.parts(s))} sentences")
    more = curly(f"{order}In skincare and makeup my own six agree with the other authors' questions ({r(k_[0], 2)} and {r(m_[0], 2)} out of 1) more than with my larger set ({r(k_[2], 2)} and {r(m_[2], 2)}). In premium spirits all three sets rank brands in their own way ({r(max(p_), 2)} at most). None of the sets is the true one. "
                 f"The {r(F['move'])} points are the middle value for {F['n']} brands that came up in 10% of answers or more. For one reading of the same six questions, the margin of a brand in half of the answers is about {res.val['again6']} points, and to compare two readings it's {res.val['change6']}. I worked out the {r(F['move'])} points and the comparison of the sets after the result, and they aren't tests.")
    e["Studies list"]["type"] = "Validity"          # the site has no "Reliability", and its filters would leave the study out
    rows = rs["rows"]
    rows[1]["value"] = f"{r(y_['current_six'], 2)} out of 1 with the larger set, beside {r(y_['random_six'], 2)} for six at random (a gap of {res.val['loss']}). {r(100 * y_['p'], 1)}% of the random sixes did worse than mine"
    rows[1]["bar"] = "Holds if the gap is 0.05 or less and at least 10% do worse. Fails if the gap is larger and under 2.5% do worse."
    rows[2]["value"] = f"{res.val['rel6']} out of 1 (95% interval {res.val['rel6_lo']} to {res.val['rel6_hi']})"
    pl["short"], rs["gate"] = s, (rs["gate"] + " " + more).strip()
    new["site_entries.json"] = json.dumps(e, indent=1, ensure_ascii=False) + "\n"
    q = swap(old["SITE_PAGE.md"], was, s, "SITE_PAGE.md")
    was_rows = json.loads(old["site_entries.json"])["study-results.json"]["v0.75"]["rows"]
    for a_, b_ in zip(was_rows[1:], rows[1:]):
        q = swap(q, a_["value"] + ". **", b_["value"] + ". **", "SITE_PAGE.md")
        if a_["bar"] != b_["bar"]:
            q = swap(q, a_["bar"], b_["bar"], "SITE_PAGE.md")
    new["SITE_PAGE.md"] = swap(q, rs["source"], f"**{A.MORE}.** {rs['gate']}\n\n" + rs["source"], "SITE_PAGE.md")

    with tempfile.TemporaryDirectory() as d:
        B.build(res, a.chart, Path(d), a.final)
        new["REPORT.md"] = report_md()
        for n in names:
            (Path(d) / n).write_text(new[n], encoding="utf-8")
        keep.mkdir()
        for f in sorted(Path(d).iterdir()):
            if (a.out / f.name).exists():
                (a.out / f.name).rename(keep / f.name)
            shutil.copy(f, a.out / f.name)
    (a.out / "after_score_figures.json").write_text(json.dumps({**{k: x for k, x in F.items() if k != "exact"}, "three": {CATS[c]: x for c, x in F["three"].items()}, "note": "Post hoc. No verdict."}, indent=1) + "\n")
    print("after the score: summary", len(s.split()), "words", len(A.parts(s)), "sentences |", json.dumps({k: x for k, x in F.items() if not isinstance(x, dict)}))


if __name__ == "__main__":
    main()
