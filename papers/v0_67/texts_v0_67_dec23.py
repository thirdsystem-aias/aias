#!/usr/bin/env python3
"""Report and paper texts for v0.67, written before any result was known (December 23, 2026).

  texts_v0_67.py blind OUT_DIR                                   every outcome, numbers as [brackets]
  texts_v0_67.py fill RESULTS.json WITHOUT13.json OUT_DIR [PULLS]    the outcome that came out, with its numbers

No sentence is chosen by hand: the block follows from the result, the grade, the label and the two windows.
Brackets that stay after `fill` need a person (dates, links, the author's statement).
"""
import csv
import json
import re
import sys
from pathlib import Path

FIVE_OUT = {"CAR24", "CAR32", "CHN19", "CHN47", "CHN48"}
BARS = (0.0, 0.2, 0.4, 0.5)
Q1S, Q2S = ("met", "between", "failed"), ("firm", "weak", "ruled out", "inconclusive")


def num(x):
    """Two decimals from full precision; more when rounding would hide the side of a bar."""
    if x is None:
        return "not computable"
    d = 2
    while d < 5 and any((round(x, d) >= b) != (x >= b) or (round(x, d) == b and x != b) for b in BARS):
        d += 1
    return f"{x:.{d}f}".replace("-", "\u2212")


def ci(c):
    return "interval not computable" if c[0] is None else f"95% interval {num(c[0])} to {num(c[1])}"


def values(r, w):
    a, b, s = r["question_1_cars"], r["question_2_all"], r["secondary"]
    lab = lambda q: "" if q["label"] == "registered test" else "exploratory "
    q2 = {"passed": "firm" if b["grade"] == "firm" else "weak", "ruled out at 0.20": "ruled out"}.get(b["result"], b["result"])
    w52 = s["search_over_52_weeks"]["beyond_size"]
    sh = a["share_of_rank_variance"]["0.72"]
    pc = lambda x: f"{100 * x:.0f}%"
    low = r["low_search_index"]["CAR"] + r["low_search_index"]["QSR"]
    v = dict(q1=a["result"], q2=q2, share=a["share_result"], lab1=lab(a), lab2=lab(b),
             n1=str(a["n"]), n2=str(b["n"]), nq=str(r["all_units"]["n_by_category"]["QSR"]),
             rho=num(a["rho"]), rho_ci=ci(a["ci95"]), sh_est=pc(sh["estimate_if_sales_are_size"]),
             sh_lo=pc(sh["interval"][0]), sh_hi=pc(sh["interval"][1]),
             p=num(b["partial"]), p_ci=ci(b["ci95"]), u=num(b["uncorrected"]["partial"]), u_ci=ci(b["uncorrected"]["ci95"]),
             p70_ci=ci(b["by_reliability_of_size"]["0.7"]["ci95"]), open_low=(b["ci95"][1] or 0) >= 0.2,
             pval=f"{b['p_one_sided_uncorrected']:.4f}", flip=b["above_zero_down_to_reliability"],
             w52=num(w52["partial"]), w52_ci=ci(w52["ci95"]), w52_res=w52["result"], w52_grade=w52["grade"],
             windows_differ=(w52["result"], w52["grade"]) != (b["result"], b["grade"]),
             zero_car=pc(r["all_units"]["share_at_zero"]["CAR"]), zero_qsr=pc(r["all_units"]["share_at_zero"]["QSR"]),
             low_car=str(len(r["low_search_index"]["CAR"])), low_qsr=str(len(r["low_search_index"]["QSR"])),
             low_names=low, ns=num(r["all_units"]["search_and_size"]), nx=num(r["all_units"]["search_and_inclusion"]),
             t13=num(w["question_2"]["partial"]), t13_ci=ci(w["question_2"]["ci95"]), t13_n=str(w["n"]),
             t13_res=w["would_read"], t13_grade=w["question_2"]["grade"], t13_differs=w["points_another_way"],
             lost=sorted(set(r["dropped_units"]) - FIVE_OUT), sec=s, loo=r["leave_one_out_partial"], blind=False)
    return v


def blind(q1, q2, share):
    k = "n1 n2 nq rho sh_est sh_lo sh_hi p u pval w52 w52_res zero_car zero_qsr low_car low_qsr ns nx t13 t13_n t13_res".split()
    v = {x: f"[{x}]" for x in k}
    v.update({x: f"95% interval [{x[:-3]} low] to [{x[:-3]} high]" for x in ("rho_ci", "p_ci", "u_ci", "p70_ci", "w52_ci", "t13_ci")})
    v.update(q1=q1, q2=q2, share=share, lab1="", lab2="", flip=None, windows_differ=False, t13_differs=False, lost=[],
             sec=None, loo=None, low_names=[], blind=True, t13_grade=None, w52_grade=None, open_low=True)
    return v


# ------------------------------------------------------------- blocks of the report
TITLE = {"firm": "AI names the brands people search for, even at equal sales",
         "weak": "AI may name the brands people search for, even at equal sales",
         "ruled out": "At equal sales, search says little about which brands AI names",
         "inconclusive": "We still can't tell AI naming apart from brand size"}
PAPER_TITLE = "Size, Search and AI Answers: A Test with Car Makes and Fast-Food Chains"
LIMIT = ("Read this first. The study covers two US markets, three AI models and a few weeks. It didn't measure how famous "
         "a brand is, and fame could give {this}. Nothing here shows that being named by AI sells anything.")
KNOWN = ("**What was known, and what we add.** AI names the brands that people search for more. An Italian study of 1,176 brands showed that "
         "before us, with web search on and off (Monaco, Lenti and Pierri, November 2026). It treats searches as popularity and "
         "holds no sales figure constant. We add the sales of each brand, for {n} brands in two US markets, and a rule that was "
         "public before the result. {end}")
KNOWN_END = {"firm": "So the link isn't our finding. Our finding is that it's still there at equal sales.",
             "weak": "So the link isn't our finding. Our finding is that it may still be there at equal sales.",
             "ruled out": "At equal sales, we find little of that link left. Our set is far smaller, so theirs still stands as a link without sales.",
             "inconclusive": "Our set is far smaller, and it couldn't settle what happens at equal sales."}


def flip_sentence(v):
    f = v["flip"]
    base = "The interval stays above zero as long as sales measure size with a reliability of "
    if v["blind"]:
        return base + "[flip] or more (1 is a perfect measure)"
    if f is None or f > 0.8:
        return ("The interval lies above zero at the registered reliability of 0.80 and doesn't at every higher value tried, "
                "so there's no single flip point")
    return base + f"{f:.2f} or more" + (", the lowest value tried" if f <= 0.5 else "") + " (1 is a perfect measure)"


def flip_short(v):
    f = v["flip"]
    if v["blind"]:
        return "down to a reliability of sales of [flip]"
    if f is None or f > 0.8:
        return "at the registered reliability of 0.80, although it does not at every higher value"
    return f"down to a reliability of sales of {f:.2f}" + (", the lowest value tried" if f <= 0.5 else "")


def q1_report(v):
    x = f"({v['rho']}, {v['rho_ci']}, {v['n1']} makes)"
    return {"met": f"**Car makes that sell more get named more.** This {v['lab1']}test is met {x}. The bar was 0.40.",
            "between": f"**Do car makes that sell more get named more? No clear answer.** The {v['lab1']}test landed between its bars {x}. "
                       "It needed 0.40 to be met, with an interval above zero, and less than 0.20 to fail.",
            "failed": f"**Selling more cars hardly goes with being named more.** This {v['lab1']}test failed {x}. "
                      "The bar was 0.40, and under 0.20 counts as failed."}[v["q1"]]


def share_report(v):
    head = (f"Sales would account for about {v['sh_est']} of the order in which AI names car makes, and the interval runs from "
            f"{v['sh_lo']} to {v['sh_hi']}.")
    return head + {"size explains most of it": " By our rule, size explains most of it.",
                   "size explains less than half": " By our rule, size explains less than half.",
                   "unresolved": " That's too wide to call."}[v["share"]]


def why_open(v):
    if "not computable" in v["p_ci"]:
        return "The correction for imprecise sales couldn't be computed often enough to give an interval."
    return "The interval includes zero, and it reaches 0.20 or more."


def q2_report(v):
    x = f"({v['p']}, {v['p_ci']}, {v['n2']} brands)"
    return {
        "firm": f"**At equal sales, brands with more searches get named more.** This {v['lab2']}test is passed, with the firm grade {x}. "
                f"{flip_sentence(v)}. So random error in the sales figures is unlikely to explain it.",
        "weak": f"**At equal sales, brands with more searches get named more, if sales are a good measure of size.** This {v['lab2']}test is passed, "
                f"without the firm grade {x}. {flip_sentence(v)}. Below that, brand size is still a possible explanation.",
        "ruled out": f"**At equal sales, searches say little about who gets named.** The {v['lab2']}test rules out a link of 0.20 or more {x}. "
                     f"Before the correction for imprecise sales, the figure is {v['u']} ({v['u_ci']}).",
        "inconclusive": f"**At equal sales, we can't tell.** The {v['lab2']}test is inconclusive {x}. {why_open(v)} "
                        "It doesn't show that size explains it all, and it doesn't show the opposite."}[v["q2"]]


def res_words(res, grade):
    return {"passed": "passed, firm grade" if grade == "firm" else "passed, without the firm grade"}.get(res, res)


def windows(v):
    if v["blind"]:
        return ("[If the two search windows agree:] Searches over a whole year give the same result ([w52], 95% interval [w52 low] to [w52 high]). "
                "[If they differ, here and in the first lines:] **The two search windows disagree.** The test uses four weeks. Over a whole year the "
                "same figure is [w52] (95% interval [w52 low] to [w52 high]), which would read: [w52_res].")
    if v["windows_differ"]:
        return (f"**The two search windows disagree.** The test uses four weeks. Over a whole year the same figure is {v['w52']} ({v['w52_ci']}), "
                f"which would read: {res_words(v['w52_res'], v['w52_grade'])}.")
    return f"Searches over a whole year give the same result ({v['w52']}, {v['w52_ci']})."


def ties(v):
    s = f"Without the 13 brands that have an agency tie to the author's employer's group, the figure is {v['t13']} ({v['t13_ci']})."
    if v["blind"]:
        return s + " [If it points another way:] That would read: [t13_res], which differs from the registered result."
    return s + (f" That would read: {res_words(v['t13_res'], v['t13_grade'])}, which differs from the registered result." if v["t13_differs"] else "")


FAME = {
    "firm": "**Fame could still be behind it.** Before we saw the result, we built made-up AIs that know only how famous a brand is, and ran them through the same test. "
            "When fame followed size loosely, they passed in {loose_lo} to {loose_hi} of 1,000 tries. AIs that follow sales in dollars passed too, in up to {price} tries, when the number of cars sold was a poor guide to dollars. So this pass says that something beyond our sales figures is at work, and fame may be all of it.",
    "weak": "**Fame could still be behind it, and so could size.** Before we saw the result, we built made-up AIs and ran them through the same test. "
            "Those that know only fame passed in {loose_lo} to {loose_hi} of 1,000 tries when fame followed size loosely. "
            "One that follows only true size passed in up to {size62} when sales were a poor measure of it.",
    "ruled out": "**This speaks against fame too, up to a point.** Made-up AIs that know only fame seldom gave this result ({fame_ruled} of 1,000 tries at most), "
                 "unless fame was nearly the same thing as size.",
    "inconclusive": "**An open result says little.** Before we saw it, we ran made-up AIs through the same test. Those that follow only size ended here in "
                    "{size_open_lo} to {size_open_hi} of 1,000 tries, and those that know only fame in up to {fame_open}."}
DO = {
    "firm": ["Read your place in AI answers beside your sales rank and your searches. The two go together here, and we don't know which one moves the other.",
             "Don't buy search ads to get named. This study didn't test that."],
    "weak": ["Treat this as a lead, and wait for a second study with a better measure of size.",
             "Read your place in AI answers beside your sales rank."],
    "ruled out": ["Compare your place in AI answers with your place in sales before anything else.",
                  "Don't read a rise in searches as a sign that AI will name you more."],
    "inconclusive": ["Don't claim that AI answers tell you more than your size does. Don't claim the opposite either.",
                     "Read your place in AI answers beside your sales rank."]}


def out_sentence(v):
    s = ("The full lists hold 46 makes and 50 chains. Five brands left before any search figure was requested, because the rules gave them no usable search topic: "
         "Lincoln, Mini, Wingstop, Church's Chicken and Krispy Krunchy Chicken.")
    return s + (" Lost later for want of search data: " + ", ".join(v["lost"]) + "." if v["lost"] else "")


def report(v, R):
    this = "the main result" if v["q2"] in ("firm", "weak") else "part of what we see"
    lead = [LIMIT.format(this=this)]
    if v["lab2"] or v["lab1"]:
        lead.append("Too few brands had complete data, so a test marked exploratory below carries no registered verdict.")
    if v["windows_differ"]:
        lead.append(windows(v).replace("**", ""))
    n = "[number]" if v["blind"] else R["pulls"]
    out = [f"# {TITLE[v['q2']]}", "", "BRIEF · DO AI ANSWERS SAY MORE THAN BRAND SIZE? | AIAS™ v0.67 · [date] | [document code]", "",
           " ".join(lead), "",
           "Big brands sell more, get searched more and get named more by AI. So a brand's place in AI answers might only repeat its sales. "
           f"We put that to the test with {v['n1']} car makes and {v['nq']} fast-food chains.", "",
           f"- **{v['rho']}** Match between a car make's US sales and how often AI names it. {v['rho_ci']}. 1 is the same order, 0 is no relation",
           f"- **{v['p']}** Match between searches and being named, at equal sales. {v['p_ci']}", "",
           "## What we found", "", q1_report(v), "", share_report(v), "", q2_report(v), "", windows(v), "", ties(v), "", FAME[v["q2"]].format(**R), "",
           KNOWN.format(n=v["n2"], end=KNOWN_END[v["q2"]]), "",
           "## How firm it is", "",
           "The rules, the brands and the code were public before the first search figure was requested. The AI answers were older, from November and early December. "
           "Some of their scores had been published, for 18 of the car makes and 21 of the chains.", "",
           "Sales are a rough stand-in for size, so the main figure is corrected for that. The correction assumes a reliability of 0.80, and nobody has measured it. "
           "The intervals speak for sets of brands like these. They don't cover other questions, other models or another month.", "",
           "## What to do", ""]
    for d in DO[v["q2"]]:
        out += [d, ""]
    out += ["## What it can't show", "",
            "It can't show what makes AI name a brand. Advertising and news move searches too, and so does fame.", "",
            "It can't rank single brands, and it says nothing about other countries or categories. The car questions didn't mention the US. "
            "Half of them ask about heritage, wealth or status, which favors makes that sell few cars.", "",
            "## The table", "", "[Chart: how often AI names each brand against its US sales rank, one panel for cars and one for chains.]", "",
            "## Notes", "",
            "1. Six questions a category that name no brand, asked three times each to Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon, with web search off. "
            "Cars: November 11 and December 3, 2026 (108 answers). Chains: November 24, 2026 (54 answers).",
            "2. Sales: Automotive News Research & Data Center (US vehicle sales, 2025) and QSR magazine's QSR 50, 2025 edition (US systemwide sales, 2024). We used ranks only.",
            f"3. Searches: Google Trends, United States, November 8 to December 5, 2026, {n} pulls on different days.", f"4. {out_sentence(v)}",
            "5. Rules, brands and code were locked at tag v0.67-prereg-r1 on December 22, 2026: github.com/thirdsystem-aias/aias. The runs with made-up AIs were written down before the scoring (DEVIATIONS.md, Entry 5).",
            "6. Monaco, G., Lenti, J., & Pierri, F. (2026). The popular get more popular: Auditing brand bias in generative search. arXiv:2611.07614.", "",
            "## Disclosures", "",
            "**Conflicts of interest.** The author is employed by a consumer-electronics company. Agencies of its corporate group work or have worked for 13 of the brands, "
            "group companies supply many of the car makers, and the group has ties with the makers of the three AI models. The paper's Declarations name them. "
            "Third System sells brand diagnostics based on this measure, so it gains if the measure says more than size.", "",
            "**AI use.** Anthropic's Claude (Claude Opus 5.6) wrote the plan, the code and this brief, and other Claude sessions checked them. One of the models tested is also a Claude model. "
            "No person checked the code. [The author's own statement on what he read and approved.]", "",
            "**Independence.** Self-funded. No brand was contacted, sponsored the work or saw it before publication. Third System is independent of the School of Visual Arts.", ""]
    return "\n".join(out)


# ------------------------------------------------------------- the paper
def q1_paper(v):
    x = f"the rank correlation of naming with sales is {v['rho']} ({v['rho_ci']}, {v['n1']} makes)"
    return {"met": f"The first {v['lab1']}test is met: {x}, against a bar of 0.40.",
            "between": f"The first {v['lab1']}test is neither met nor failed: {x}, against bars of 0.40 and 0.20.",
            "failed": f"The first {v['lab1']}test failed: {x}, below the lower bar of 0.20."}[v["q1"]]


def q2_paper(v):
    x = f"with sales held constant, the corrected partial rank correlation is {v['p']} ({v['p_ci']}, {v['n2']} brands)"
    return {"firm": f"The second {v['lab2']}test is passed with the firm grade: {x}. Its interval stays above zero {flip_short(v)}.",
            "weak": f"The second {v['lab2']}test is passed without the firm grade: {x}. Its interval stays above zero {flip_short(v)}.",
            "ruled out": f"The second {v['lab2']}test rules out a link of 0.20 or more: {x}. Without the correction it is {v['u']} ({v['u_ci']}).",
            "inconclusive": f"The second {v['lab2']}test is inconclusive: {x}."}[v["q2"]]


def win_paper(v):
    s = f"With searches over 52 weeks the second test would read differently ({res_words(v['w52_res'], v['w52_grade'])}; {v['w52']}, {v['w52_ci']}). "
    return "[Only if the windows differ:] " + s if v["blind"] else (s if v["windows_differ"] else "")


MEAN = {
    "firm": "Naming shares something with search that US sales do not carry, and random error in the sales figures is unlikely to explain it. The size reading is therefore incomplete in these two categories. The result does not say what the rest is.",
    "weak": "Naming shares something with search that US sales do not carry, provided that sales measure size well. If their reliability is below the flip point, brand size remains a possible explanation.",
    "ruled out": "Whatever naming shares with search beyond size is small. The size reading gains support in these two categories. A link below 0.20 is not excluded. The correction overshoots when sales are a good measure of size, so the uncorrected figure is printed beside it.",
    "inconclusive": "The question stays open. The result supports neither the reading that naming repeats size nor the reading that it carries more."}
TONE = {"met": "Among car makes, naming follows sales, so the size reading had to be tested.",
        "between": "Among car makes, the registered bars do not settle the link of naming with sales.",
        "failed": "Among car makes, sales account for little of the order of naming."}
FAME_PAPER = {
    "firm": "Fame is the simplest account that remains. Simulated models that know only how famous a brand is passed this test in {loose_lo} to {loose_hi} of 1,000 samples when fame followed size loosely. A pass is what such a model would give, so the result does not separate what a model knows about a brand from how well known the brand is. Models that follow sales in dollars passed in up to {price} samples when unit sales of cars measured dollars badly.",
    "weak": "Two simple accounts remain. Simulated models that know only how famous a brand is passed this test in {loose_lo} to {loose_hi} of 1,000 samples when fame followed size loosely. A model that follows only true size passed in up to {size62} when the reliability of sales was 0.62.",
    "ruled out": "The result also speaks against fame as something apart from size. Simulated models that know only fame gave it in {fame_ruled} of 1,000 samples at most, unless fame was nearly the same as size.",
    "inconclusive": "The simulations show how little an open result says. Models that follow only size gave it in {size_open_lo} to {size_open_hi} of 1,000 samples, and models that know only fame in up to {fame_open}."}
LIT = {
    "firm": "Monaco et al. (2026) had shown the link between naming and search on a far larger set. The present result adds that the link remains when US sales are held constant.",
    "weak": "Monaco et al. (2026) had shown the link between naming and search on a far larger set. The present result suggests that the link remains when US sales are held constant, as long as sales measure size well.",
    "ruled out": "Monaco et al. (2026) showed a link between naming and search on a far larger set, without a measure of sales. The present result suggests that size carries much of such a link. The two studies differ in country, categories and search measure, so this is no test of theirs.",
    "inconclusive": "Monaco et al. (2026) showed a link between naming and search on a far larger set, without a measure of sales. The present set is too small to settle how much of such a link is size."}


def abstract(v, R):
    last = ("Fame was not measured, and simulated models that know only fame often pass the second test." if v["q2"] in ("firm", "weak")
            else "Fame was not measured, and the study covers two categories, three models and a few weeks.")
    return ("AI assistants name large brands often, so the share of answers that name a brand may only repeat its size. Earlier work links naming with search volume and does not hold sales constant. "
            f"This study sets archived answers of three models against published US sales and Google search interest, for {v['n1']} car makes and {v['nq']} fast-food chains. "
            "Registration came before any search figure was requested, although some of the naming scores were already public. "
            f"{q1_paper(v)} {q2_paper(v)} {win_paper(v)}{last} Nothing here shows that naming causes sales or searches.")


SEC = [("units_never_scored_before", "Brands never scored before"), ("cars_only", "Car makes alone"), ("chains_only", "Fast-food chains alone"),
       ("standing_questions", "The three standing questions"), ("other_three_questions", "The three other questions"),
       ("search_over_52_weeks", "Searches over 52 weeks"), ("without_estimated_sales", "Without estimated sales figures"),
       ("without_agency_ties", "Without 11 brands with an agency tie"), ("without_low_search_index", "Without brands with few searches")]


def sec_table(v):
    rows = ["| Reading | Brands | Naming and sales | Naming and search |", "|:-----------------------------------|:-------|:---------------------|:---------------------|"]
    cell = lambda e, c: f"{num(e)} ({num(c[0])} to {num(c[1])})" if c[0] is not None else f"{num(e)} (no interval)"
    for k, name in SEC:
        s = None if v["blind"] else v["sec"][k]
        if v["blind"]:
            rows.append(f"| {name} | [n] | [rho] ([low] to [high]) | [partial] ([low] to [high]) |")
        elif s is None:
            rows.append(f"| {name} | under 10 | not computed | not computed |")
        else:
            rows.append(f"| {name} | {s['n']} | {cell(s['size']['rho'], s['size']['ci95'])} | {cell(s['beyond_size']['partial'], s['beyond_size']['ci95'])} |")
    rows.append(f"| Without 13 brands with an agency tie | {v['t13_n']} | not declared | {v['t13']} ({v['t13_ci'].replace('95% interval ', '')}) |")
    return "\n".join(rows)


def paper(v, R):
    loo = "[low, brand] and [high, brand]"
    if not v["blind"] and v["loo"]:
        loo = f"{num(v['loo']['min'][1])} (without {v['loo']['min'][0]}) and {num(v['loo']['max'][1])} (without {v['loo']['max'][0]})"
    low = "[names]" if v["blind"] else (", ".join(v["low_names"]) or "none")
    n = "[number]" if v["blind"] else R["pulls"]
    P = [f"# {PAPER_TITLE}", "", "Pablo Ulpiano González Castro", "School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)",
         "Third System™ (research entity; data archive and methodology venue), independent of the School of Visual Arts",
         "Correspondence: pablou@pablou.com · pablou.com", "ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)", "",
         "DRAFT, December 2026. AIAS™ v0.67. Text not approved by the author.", "",
         "Pre-registration: v0.67-prereg-r1 (commit d7e4e003), locked on December 22, 2026 (UTC). Scored on [date].", "",
         "## Abstract", "", abstract(v, R), "",
         "**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; brand size; search interest; measurement error; large language models", "",
         "**JEL codes:** M31; L86, L15, D83, M37", "",
         "## 1. The question", "",
         "A person asks an AI assistant for a good car or a good place to eat, and it names a few brands. Large brands have more buyers, more searches and more pages written about them. "
         "The share of answers that name a brand could therefore be a slow way of reading a sales table.", "",
         "That naming goes with search is known. Monaco et al. (2026) set 1,176 brands in four Italian sectors against monthly Google searches, which they treat as popularity. "
         "The slope of the mention rate on popularity was 0.87 with web search off and 0.89 with it on. Malthouse et al. (2026) relate the prominence of brands in five categories to five signals of visibility, and search interest was the strongest. "
         "Neither study holds the sales of each brand constant. Earlier work in this program found that naming goes with search interest and with market tier, and it did not hold sales constant either.", "",
         "Two questions follow. The first asks how closely naming follows sales. The second asks whether naming still follows search once sales are held constant. "
         "This study adds the sales of each brand and a decision rule published before the result. It does not measure fame, it uses far fewer brands than Monaco et al., and it leaves web search off.", "",
         "## 2. Method", "", "### 2.1 Brands and sales", "",
         "A category entered only if a public table gives sales for each brand under one definition. Two qualified. The car table gives US vehicle sales in 2025 for 46 makes (Automotive News Research & Data Center, 2026). The restaurant table gives US systemwide sales in 2024 for 50 chains (QSR magazine, 2025). "
         "Both were taken whole, so no brand was picked by hand. The analysis uses ranks.", "",
         f"{out_sentence(v)} The analysis covers {v['n1']} makes and {v['nq']} chains.", "",
         "### 2.2 Answers", "",
         "The answers were archived from earlier studies. Six questions in each category name no brand. Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon answered each question three times with web search off. "
         "The car questions were asked on November 11 and December 3, 2026 (108 answers), and the restaurant questions on November 24, 2026 (54 answers). "
         "The naming rate is the share of answers that name the brand, matched by rule on a locked list of names.", "",
         f"The share of brands that no answer names is {v['zero_car']} for makes and {v['zero_qsr']} for chains.", "",
         "### 2.3 Search interest", "",
         "Google Trends gives weekly search interest in the United States. The main window is November 8 to December 5, 2026, which holds the three days of collection. A second window covers the 52 weeks to the same date. "
         f"Values come from {n} pulls at least 24 hours apart. Google rounds to whole numbers, which hides the order of brands with few searches. The number of brands with a mean index of 3 or lower is {v['low_car']} for makes and {v['low_qsr']} for chains ({low}).", "",
         "### 2.4 Tests", "",
         "Every variable is ranked within its category. The first test is the rank correlation of naming and sales among car makes. It is met at 0.40 or more with an interval above zero, and it fails below 0.20.", "",
         "The second test is the partial rank correlation of naming and search with sales held constant, over both categories. Such a partial can stay positive only because the control is measured with error (Westfall & Yarkoni, 2016). "
         "The estimate is therefore corrected for a reliability of sales of 0.80. That value is an assumption. "
         "The test is passed when the 95% interval lies above zero, and a link of 0.20 is ruled out when the upper end is below 0.20. A pass is firm when the interval also lies above zero at a reliability of 0.70. Intervals come from 10,000 draws of brands within category.", "",
         "### 2.5 What was known before", "",
         "The answers existed before the registration, so the study registers an analysis. Naming scores had been published for 18 of the makes and 21 of the chains. "
         "For those chains, the rank correlations of naming with market tier (0.48) and with place in the same sales table (0.57) were public. Rough figures for seven other chains were public too. "
         "Between the first and second search pulls, a separate note of the program compared AI recommendations of May 2026 with 2025 sales for 11 makes, without a test. "
         "The registration does not cite Monaco et al. (2026), and the deviations file adds that study before the scoring.", "",
         "### 2.6 Simpler explanations, run before the result", "",
         "The registration tested its rule against models that follow size alone. After the lock and before the scoring, the same rule was run on simulated models with other simple explanations, 1,000 samples for each setting.", "",
         "Table: Samples in which a simulated model passes the second test. Ranges cover the settings tried.", "", R["table"], "",
         "The test was built to answer the size explanation. It cannot answer fame, because fame is something beyond sales that naming and search may both follow.", "",
         "## 3. Results", "", "### 3.1 Naming and sales", "",
         q1_paper(v) + f" Under the registered assumptions, sales account for an estimated {v['sh_est']} of the order of naming (interval {v['sh_lo']} to {v['sh_hi']}). " +
         {"size explains most of it": "By the registered rule, size explains most of it.", "size explains less than half": "By the registered rule, size explains less than half.",
          "unresolved": "By the registered rule, the share is unresolved."}[v["share"]], "",
         "### 3.2 Naming and search, with sales held constant", "", q2_paper(v), "",
         f"Before the correction the partial is {v['u']} ({v['u_ci']}; one-sided permutation p = {v['pval']}). At a reliability of 0.70 the corrected interval is {v['p70_ci'].replace('95% interval ', '')}. "
         f"Naming and search correlate at {v['nx']}, and search and sales at {v['ns']}.", "", windows(v), "", ties(v), "",
         "### 3.3 Other readings, without verdicts", "", "Table: Registered secondary readings and the reading declared before scoring. The last column holds sales constant, with the correction. Estimates with 95% intervals.", "", sec_table(v), "",
         "Some brands had already left for want of a search topic, so the readings without tied brands drop fewer brands than their names say.", "",
         f"Leaving out one brand at a time moves the corrected partial between {loo}.", "",
         "## 4. What it means", "", TONE[v["q1"]] + " " + MEAN[v["q2"]], "", FAME_PAPER[v["q2"]].format(**R), "", LIT[v["q2"]], "",
         "## 5. Limits", "",
         "- Fame was not measured. A model that knows only how famous brands are could give a pass.",
         "- US sales are a rough measure of size. The car questions do not mention the United States, and unit sales understate expensive makes. The correction treats this error as random.",
         "- Three of the six car questions ask about heritage, affluent buyers or iconic identity, which favors makes that sell few cars.",
         "- Restaurant sales are for 2024, and the list stops at the 50th chain. Twenty-five sales figures are estimates by the sources.",
         "- Searches include owners and people looking for the nearest branch, and the four weeks contain Thanksgiving and Black Friday.",
         "- The intervals draw brands again. They treat the questions, the runs and the three models as fixed.",
         "- The tools that prepared the study had seen the note on 11 makes described in section 2.5.", "",
         "No outcome shows that naming causes sales, or that sales cause naming.", "",
         "## Declarations", "",
         "**Conflict of interest.** [Copy section 10 of the registration word for word, then Entry 4 of DEVIATIONS.md with its correction on Samsung SDI. Tie count: 11 brands in the registered run, 13 in the declared one.]", "",
         "**Financial interest.** Third System, the author's research entity, began offering paid brand diagnostics based on this measure in December 2026.", "",
         "**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.", "",
         "**Use of AI tools.** Claude (Anthropic) wrote the registration, the scripts, their tests and this text, and separate Claude sessions reviewed them. Claude Opus 5.6 did this work. Claude Fable 5.2, from the same company, is one of the three models measured. "
         "On December 22, 2026, the author approved locking and running the study from a short description of the plan. He did not check the text, the registries or the code himself. [The author's statement on this paper.]", "",
         "**Data and code.** github.com/thirdsystem-aias/aias, folder osf/v67, and osf.io/ec6wh, folder v67.", "",
         "## References", "",
         "Automotive News Research & Data Center. (2026). [Title to be copied from the table.] https://www.tvb.org/wp-content/uploads/2026/04/AutomotiveNews_AutoSales_FY25.pdf", "",
         "[Earlier studies of the program: titles and SSRN numbers to be copied from the registry.]", "",
         "Malthouse, E., Lee, K.-Y., Yang, J., Pal, S., & Feng, X. (2026). Evaluating brand retrieval and ranking in large language model recommendations. *arXiv preprint* arXiv:2609.16304.", "",
         "Monaco, G., Lenti, J., & Pierri, F. (2026). The popular get more popular: Auditing brand bias in generative search. *arXiv preprint* arXiv:2611.07614.", "",
         "QSR magazine. (2025). [Title to be copied from the page.] https://www.qsrmagazine.com/story/the-2025-qsr-50-fast-foods-leading-annual-reportqsr-50-2025/", "",
         "Westfall, J., & Yarkoni, T. (2016). Statistically controlling for confounding constructs is harder than you think. *PLOS ONE, 11*(3), e0152719. https://doi.org/10.1371/journal.pone.0152719", ""]
    return "\n".join(P)


# ------------------------------------------------------------- the simulated rivals
def rivals(path):
    r = json.loads(Path(path).read_text())
    k = lambda x: f"{round(1000 * x):,}"
    g = lambda kind, **kw: [x for x in r if x["kind"] == kind and "shift" not in x and all(x.get(a) == b for a, b in kw.items())]
    rng = lambda xs, f="passed": k(min(x[f] for x in xs)) + (f" to {k(max(x[f] for x in xs))}" if len(xs) > 1 else "")
    size, fame, loose = g("size"), g("fame"), g("fame", fs=.6)
    T = ["| The simulated model | Passed (of 1,000) | Firm (of 1,000) |", "|:------------------------------------------------------------|:--------------|:--------------|"]
    for name, xs in (("Names brands at random", g("none")),
                     ("Follows true size; reliability of sales 0.80 or more", [x for x in size if x["rel"] >= .8]),
                     ("Follows true size; reliability of sales 0.70", g("size", rel=.7)), ("Follows true size; reliability of sales 0.62", g("size", rel=.62)),
                     ("Knows only fame, which follows size at 0.90", g("fame", fs=.9)), ("Knows only fame, which follows size at 0.75", g("fame", fs=.75)),
                     ("Knows only fame, which follows size at 0.60", loose),
                     ("Never names little-known brands (a cutoff on fame)", g("cutoff")),
                     ("Never names small brands; reliability of sales 0.80 or more", g("cutoff_size", rel=1.0) + g("cutoff_size", rel=.8)),
                     ("Never names small brands; reliability of sales 0.70", g("cutoff_size", rel=.7)),
                     ("Follows sales in dollars; unit sales of cars measure them badly", g("price")),
                     ("For comparison: follows search itself, beyond size", g("real"))):
        T.append(f"| {name} | {rng(xs)} | {rng(xs, 'firm')} |")
    return dict(loose_lo=k(min(x["passed"] for x in loose)), loose_hi=k(max(x["passed"] for x in loose)),
                price=k(max(x["passed"] for x in g("price"))), size62=k(max(x["passed"] for x in g("size", rel=.62))),
                fame_ruled=k(max(x["ruled out at 0.20"] for x in fame if x["fs"] < .9)), fame_open=k(max(x["inconclusive"] for x in fame)),
                size_open_lo=k(min(x["inconclusive"] for x in size)), size_open_hi=k(max(x["inconclusive"] for x in size)),
                table="\n".join(T), pulls="three")


def brands(here):
    for base in (here.parent, here.parent / "repo/osf/v67", here.parent.parent):
        if (base / "registries/cars.csv").exists():
            return {r["unit_id"]: r["brand"] for f in ("cars", "fast_food_chains")
                    for r in csv.DictReader(open(base / f"registries/{f}.csv", encoding="utf-8"))}
    raise SystemExit("registries not found")


def main():
    here = Path(__file__).resolve().parent
    R = rivals(next(p for p in (here / "rivals.json", here.parent / "rivals.json") if p.exists()))
    if sys.argv[1] == "blind":
        out = Path(sys.argv[2])
        out.mkdir(parents=True, exist_ok=True)
        for q2 in Q2S:
            v, t = blind("met", q2, "unresolved"), q2.replace(" ", "_")
            (out / f"REPORT_{t}.md").write_text(report(v, R), encoding="utf-8")
            (out / f"PAPER_{t}.md").write_text(paper(v, R), encoding="utf-8")
        alt = ["# Blocks that change with question 1, whatever question 2 gives", ""]
        for q1 in Q1S:
            v = blind(q1, "firm", "unresolved")
            alt += [f"## {q1}", "", "Report: " + q1_report(v), "", "Paper: " + q1_paper(v), "", "Paper, section 4: " + TONE[q1], ""]
        for s in ("size explains most of it", "size explains less than half", "unresolved"):
            alt += [f"## Share: {s}", "", share_report(blind("met", "firm", s)), ""]
        (out / "QUESTION_1_BLOCKS.md").write_text("\n".join(alt), encoding="utf-8")
        return
    r, w = (json.loads(Path(p).read_text(encoding="utf-8")) for p in sys.argv[2:4])
    v, out = values(r, w), Path(sys.argv[4])
    if len(sys.argv) > 5:
        R["pulls"] = sys.argv[5]
    out.mkdir(parents=True, exist_ok=True)
    names = brands(here)
    for name, f in (("REPORT.md", report), ("PAPER.md", paper)):
        t = re.sub(r"\b(?:CAR|CHN)\d\d\b", lambda m: names[m.group(0)], f(v, R))
        (out / name).write_text(("> MADE-UP TEST, NOT A RESULT.\n\n" if r.get("MADE_UP") else "") + t, encoding="utf-8")
    print(v["q1"], "|", v["q2"], "| windows differ:", v["windows_differ"], "| without 13 differs:", v["t13_differs"])


if __name__ == "__main__":
    main()
