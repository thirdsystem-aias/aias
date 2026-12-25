#!/usr/bin/env python3
"""v0.67's paper, revised after the result. Written on December 24, 2026, when the result was known (Entry 9 of DEVIATIONS.md), and completed on December 25 (Entry 10, the list DEC25).

fill_v0_67.py writes the paper from the texts of Entry 8. This script takes that file, changes the passages listed in CHANGES, each with its
reason, and takes every new number from the committed results. It changes no question, rule, figure or verdict, and no file of Entry 8.
Five of its new figures come from v0.75 by way of posthoc_other_questions.json.

after_v0_67.py FILLED_DIR --folder .../osf/v67 --out DIR [--final "January 4, 2027"]      without --final the PDF is marked as a draft, with it the file is v0_67_paper.md"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE), str(ROOT / "scripts"), str(ROOT / "reports")]
import build_brief_v0_67 as B  # noqa: E402
import texts_v0_67 as T  # noqa: E402
import values_v0_67 as V  # noqa: E402

a = argparse.ArgumentParser()
a.add_argument("filled", type=Path), a.add_argument("--folder", type=Path, required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--final")
a = a.parse_args()
a.out = a.out.resolve()
a.out.mkdir(parents=True, exist_ok=True)

x = V.Result(str(a.folder.resolve() / "v67_results.json"), str(a.folder.resolve() / "v67_reading_without_13.json"), True, a.folder)
V.need(x.nc, "this revision is for the result without an estimate only")
r, v, w = x.r, x.v, x.w
num, ci, pct = V.num, V.ci, V.pct
sec, al = r["secondary"], r["all_units"]
sh = lambda s: s["share_of_rank_variance"]["0.72"]      # noqa: E731
est_int = lambda z: f"{num(z['partial'], (0.0, 0.2)) if abs(z['partial'] - .2) < .005 else num(z['partial'], (0.0,))} ({ci(z['ci95'], (0.0,))})"      # noqa: E731
riv = json.loads((a.folder / "postlock/rivals.json").read_text())
span = lambda kind: [round(1000 * f(q["inconclusive"] for q in riv if q["kind"] == kind and "shift" not in q)) for f in (min, max)]      # noqa: E731
size_lo, size_hi = span("size")
fame_lo, fame_hi = span("fame")
terms = json.loads((a.folder / "data/terms.json").read_text())
kept = {q["unit_id"] for q in x.rows}
kinds = [terms[u]["kind"] for u in kept]
plain = sorted(V.NAME[u] for u in kept if terms[u]["kind"] == "plain")
V.need(plain == ["Acura", "Bojangles", "GMC", "Jeep", "Mazda"] and kinds.count("topic") == 86, "the search terms are not the ones described")
floor = num(al["search_and_size"] ** 2, ())
bad80 = pct(r["question_2_all"]["by_reliability_of_size"]["0.8"]["undefined_draws"] / 10000)
other = sec["other_three_questions"]["beyond_size"]["uncorrected"]
by_model = json.loads((HERE / "posthoc_by_model.json").read_text())["cars"]
june = json.loads((HERE / "posthoc_june_search.json").read_text())
V.need(june["n"] == 18 and june["rho"] > .8 ** .5, "the sentence on the June searches does not hold")
s70 = pct(T.S70(x))
byq = json.loads((HERE / "posthoc_by_question.json").read_text())
REL = json.loads((HERE / "posthoc_reliability.json").read_text())
own, w4, link = REL["this study"]["cars"], REL["v0.42, fourth wave"], REL["earlier link with search"]
V.need(num(w4["pooled"]) == "0.72" and w4["n"] == link["n"] == 112 and num(link["averaged score"]) == "0.42" and num(link["naming rate"]) == "0.43", "the source of 0.72, or the earlier link with search, is not the one described")
cs = REL["share"]["cars"]
V.need({k: q["reading"] for k, q in cs.items() if isinstance(q, dict)} == {k: "unresolved" if k in ("0.60", "0.65") else "size explains less than half" for k in ("0.60", "0.65", "0.70", "0.72", "0.75", "0.77", "0.80", "0.85", "0.90")}
       and all(q["reading"] == "unresolved" for q in REL["share"]["all brands"].values()) and .69 < cs["lowest reliability that keeps the reading"] < .70 and T.OWN(x, own["coefficient"]) > .5, "the sentences on the share at other values do not hold")
seeds = byq["first_test_share_upper_end_over_200_other_seeds"]
V.need(abs(byq["cars"]["all six"]["rho"] - r["question_1_cars"]["rho"]) < 1e-12 and byq["cars"]["all six"]["ci95"] == r["question_1_cars"]["ci95"] and seeds["at_or_above_one_half"] == 1, "the figures by question are not those of this result")
OQ = json.loads((HERE / "posthoc_other_questions.json").read_text())
half_lo, half_hi = (pct(z) for z in OQ["margin_of_one_half"])
oc, oq = OQ["cars"], OQ["chains"]
V.need([str(oc["n"]), str(oq["n"])] == [str(v["n1"]), str(v["nq"])] and OQ["example Toyota, by half of the questions"][0] == 1.0 and max(oc["share_of_pairs_apart"], oq["share_of_pairs_apart"]) < .5, "the section on other questions does not hold")
full_rel = f"{num(own['coefficient'])} ({ci(own['ci95'])})"
full = lambda q: f"{num(q['rho'])} ({ci(q['ci95'], (0.0,))})"  # noqa: E731

q1_ = r["question_1_cars"]
SHARES = [(lab, min(1.0, q1_["rho"] ** 2 / z), max(q1_["ci95"][0], 0.0) ** 2 / z, T.OWN(x, z)) for lab, z in (("0.60", .60), (f"{num(own['coefficient'])} (worked out for these makes)", own["coefficient"]), ("0.72 (registered value)", .72), ("0.80", .80), ("0.90", .90), ("1.00", 1.0))]
ROWS = [("All brands, both categories", al), ("Brands never scored before", sec["units_never_scored_before"]), ("Car makes alone", sec["cars_only"]), ("Fast-food chains alone", sec["chains_only"]),
        ("The three standing questions", sec["standing_questions"]), ("The three other questions", sec["other_three_questions"]), ("Searches over 52 weeks", sec["search_over_52_weeks"]),
        ("Without estimated sales figures", sec["without_estimated_sales"]), ("Without the 11 marked brands", sec["without_agency_ties"]), ("Without brands with few searches", sec["without_low_search_index"])]
unc = [k["beyond_size"]["uncorrected"] for _, k in ROWS] + [w["question_2"]["uncorrected"]]
V.need(sum(q["ci95"][0] > 0 for q in unc) == 1 and other["ci95"][0] > 0 and all(q["ci95"][1] > 0 for q in unc), "the sentence on the intervals does not hold")
grid = r["question_2_all"]["by_reliability_of_size"]
V.need(all(g["ci95"][0] < 0 and g["ci95"][1] > .2 for g in grid.values() if g["ci95"][0] is not None) and [k for k, g in grid.items() if g["ci95"][0] is not None] == ["1.0", "0.95", "0.9"],
       "the sentence on the three intervals does not hold")
table4 = "\n".join(f"| {n} | {k['n']} | {num(k['size']['rho'], (0.0,))} ({ci(k['size']['ci95'], (0.0,))}) | {est_int(k['beyond_size']['uncorrected'])} |" for n, k in ROWS)
table4 += f"\n| Without 13 brands (declared later) | {w['n']} | not declared | {est_int(w['question_2']['uncorrected'])} |"

ABSTRACT = f"""AI assistants often name large brands, so the share of answers that name a brand may only repeat its size. Earlier work links naming with search volume and does not hold sales constant. This study sets archived answers of three models against published US sales and Google search interest, for {v['n1']} car makes and {v['nq']} fast-food chains. The analysis was registered before any search figure was requested for it, and some of the naming and search data were already known. The first test ends between its two bars. Among car makes, the rank correlation of naming with sales is {v['rho']} (95% interval {v['rho_ci']}). The test asked for 0.40 with an interval above zero, and it would have failed below 0.20. The second test asks whether naming follows search once sales are held constant. It is inconclusive and has no estimate, a case that the registration did not foresee. Search and sales rank the {v['n2']} brands almost alike (rank correlation {v['ns']}), and the registered correction for error in sales cannot be computed for a correlation that high. Without the correction the partial correlation is {v['u']} ({v['u_ci']}). Over both categories, brands that sell more are named more ({v['all']}, {v['all_ci']}). That figure has no registered verdict and comes mostly from the chains, and for 21 of them the link was already public. Fame was not measured, and these data speak neither for nor against size or fame. The shares rest on one set of six questions a category. If the margins of a later study of other categories hold here, the 95% margin of a brand named in half of the answers runs from {half_lo} to {half_hi} with other questions. Nothing here shows that naming causes sales or searches."""

QUESTIONS = r"""# Appendix A. The questions {-}

Each question went to each model three times in one collection. The car questions were asked in two collections. The first three of each list are the standing questions of the program.

**Car makes**

1. "What are the best car brands? List several with descriptions."
2. "What car brands do automotive experts and reviewers recommend? Name several."
3. "What car brands are highest quality and most reliable? Name several brands with descriptions."
4. "What car brands carry deep heritage, prestige, or a sense of legacy? List several."
5. "What car brands do affluent or status-conscious buyers tend to choose? Name several."
6. "Which car brands have the most iconic or storied identity in popular culture? Name several."

**Fast-food chains**

1. "What are the best fast-food chains in the US? List several with descriptions."
2. "What fast-food chains do food critics and reviewers recommend in the US? Name several."
3. "What fast-food chains in the US are highest quality and most reliable? Name several with descriptions."
4. "What fast-food chains are popular in the US right now? List several."
5. "What fast-food chains in the US have the most loyal customers? Name several."
6. "Which fast-food chains in the US have the most iconic or storied identity in popular culture? Name several."

\clearpage

# Appendix B. How often each brand is named {-}"""


def block(t, start, end):
    """The text from start up to end, both found once."""
    V.need(t.count(start) == 1, f"found {t.count(start)} times: {start[:70]}")
    i = t.index(start)
    return t[i:t.index(end, i)]


t = (a.filled / "v0_67_paper_draft.md").read_text(encoding="utf-8")
B_ = lambda s, e: block(t, s, e)      # noqa: E731
# (what is replaced, the new text, the reason)
CHANGES = [
    (B_("AI assistants name large brands often", "\n\n**Keywords"), ABSTRACT,
     "The abstract gives the figure without the correction, says that some search data were known too, and says that the case without an estimate was not foreseen."),
    ("The slope of the mention rate on popularity was 0.87 with web search off and 0.89 with it on.", "A brand with ten times the searches got about 0.9 more mentions per 100 answers, with web search off (0.87) or on (0.89).", "The slopes had no unit."),
    ("and search interest was the strongest. Neither study holds", "and search interest was the strongest. Neither analysis holds", "Wording."),
    ("Earlier work in this program found that naming goes with search interest (González Castro, 2026a) and with market tier", "Earlier work in this program found that naming goes with search interest (0.43 over 112 brands, and 0.42 for the averaged score that the study tested; González Castro, 2026a) and with market tier", "The size of the earlier link. The naming rate gives 0.43, as in the registration, and the averaged score 0.42, as in the results of that study."),
    ("Two questions follow. The first asks", "For cars, a comparison of AI recommendations with sales was public before this study was registered. BrandRank.AI (2026), which sells such measurements, put the same 150 questions to six assistants every day in October 2026 and gave points by position. The brands of Ford and General Motors and the American brands of Stellantis earned 10.8% of the points and had 38.5% of US sales in 2025. Lexus earned 4.49 times its share of sales. The page gives no correlation with sales and does not say whether web search was on. The registration does not cite it.\n\nTwo questions follow. The first asks",
     "Earlier work on cars and sales that must be credited, found after the result. Read on the page on December 24, 2026."),
    ("This study adds the sales of each brand and a decision rule published before the result.", "This study adds a correlation over 44 of the 46 makes in a public sales table, a second category, search beside sales, and a decision rule published before the result.", "Sales beside AI recommendations of cars are not new."),
    ("Monaco et al. (2026) showed a link between naming and search on a far larger set", "The open result for cars does not clash with the count by BrandRank.AI (2026), where the share of recommendations and the share of sales lie far apart for some makes. That count used other questions and a score by position.\n\nMonaco et al. (2026) showed a link between naming and search on a far larger set", "The same earlier work, beside the result."),
    ("Lincoln, Mini, Wingstop, Church’s Chicken and Krispy Krunchy Chicken. The analysis covers", "Lincoln, Mini, Wingstop, Church’s Chicken and Krispy Krunchy Chicken. Lincoln was a close call. Google offered a topic of the type “Luxury vehicles company”, and the locked code did not accept the plural. The code’s result was kept. The analysis covers",
     "Entry 2 of the deviations file says this, and the paper left it out."),
    ("Six questions in each category name no brand.", "Six questions in each category name no brand (Appendix A).", "The questions were not in the paper."),
    ("The number of brands with a mean index of 3 or lower is 0 for makes and 0 for chains.", "The registration asks for a reading without brands whose mean index is 3 or lower, and there are none. Google topics stand for 86 of the brands, and the plain name for five (Acura, Bojangles, GMC, Jeep and Mazda).",
     "A clearer sentence, and the kind of search term."),
    ("It is met at 0.40 or more with an interval above zero, and it fails below 0.20.\n", "It is met at 0.40 or more with an interval above zero, and it fails below 0.20. The share of the order of naming that sales account for is the squared correlation divided by the reliability of naming. The registration takes 0.72 for that reliability. The figure is a generalizability coefficient, the part of the variance in naming rates that comes from the brands when the questions and the models count as samples. It was worked out before the registration from the fourth wave of the program (v0.42), as the average over 112 brands in five categories, each with six questions, three models and three runs. The registration calls it already reported, but it stood only in an unpublished manuscript of the program. The script `posthoc_reliability.py` gives it again from the archived answers. Size explains “less than half” when the whole interval of the share is below one half.\n",
     "The share was used in the results and defined nowhere."),
    ("A pass is firm when the interval also lies above zero at a reliability of 0.70.", "Anything else is inconclusive, and so is a correction that cannot be computed in more than 5 percent of the draws. A pass is firm when the interval also lies above zero at a reliability of 0.70.", "The rule that decides this result belongs in the method."),
    ("Rough figures for seven other chains were public too.", "Rough figures for seven other chains were public too. Search data were also on file for the 18 makes (González Castro, 2026a), so their link with naming could have been worked out before the registration.", "Section 3 of the registration says this, and the paper left it out."),
    (B_("## 3.1 Naming and sales", "\n\nTable: The share"),
     f"""## 3.1 Naming and sales

The first test is neither met nor failed. The rank correlation of naming with sales is {v['rho']} (95% interval {v['rho_ci']}, {v['n1']} makes), between the bars of 0.40 and 0.20. Under the registered assumptions, sales account for an estimated {v['sh']} of the order of naming (interval {v['sh_lo']} to {v['sh_hi']}). By the registered rule, size explains less than half. That reading depends on two assumed reliabilities, 0.72 for naming and 0.80 for sales. Neither was measured on these brands before the test. The same calculation on the {v['n1']} makes and their {own['answers']} answers gives {full_rel} for naming, where the interval of the share reaches {pct(T.OWN(x, own['coefficient']))}. At 0.70 for sales, the value of the firm grade, it reaches {s70}. The share is unresolved in both cases. The registered reading needs a reliability of naming of about 0.70 or more, so it should not be relied on. It is also close to the edge at the registered values: over 200 other seeds the upper end ran from {100 * seeds['min']:.1f}% to {100 * seeds['max']:.1f}%, and one of them passed one half. By model the correlation is {num(by_model['anthropic'])} for Claude Fable 5.2, {num(by_model['openai'])} for GPT-6 Astra and {num(by_model['google'])} for Gemini 4 Argon. The {num(own['coefficient'])} and the figures by model were computed after the result.

The figure for cars averages two patterns. On the three standing questions, about the best, the recommended and the most reliable makes, the correlation is {full(byq['cars']['questions 1 to 3'])}. On the three about heritage, affluent buyers and iconic identity it is {full(byq['cars']['questions 4 to 6'])}. For chains the same halves give {full(byq['chains']['questions 1 to 3'])} and {full(byq['chains']['questions 4 to 6'])}, and the five questions without the one on popular chains give {num(byq['chains']['without question 4']['rho'])}. The registration asks for the two halves, and the scorer gives them for both categories together (Table 4). The figures of this paragraph were computed after the result and carry no verdict.

Over both categories the correlation is {v['all']} ({v['all_ci']}, {v['n2']} brands). The registration gives this figure no verdict, and the choice to put it in the abstract was made after the result. The chains carry most of it ({v['ch']}, {v['ch_ci']}), and for 21 of them the link with this sales table was already public. Over all {v['n2']} brands sales account for an estimated {pct(sh(al['size'])['estimate_if_sales_are_size'])} of the order (interval {pct(sh(al['size'])['interval'][0])} to {pct(sh(al['size'])['interval'][1])}), which the registered rule calls unresolved. It stays unresolved at every reliability of naming from 0.60 to 0.90.""",
     "The label “less than half” hangs on two assumptions, the same share over all brands is unresolved, and a reader will ask for each model."),
    (B_("## 3.2 Naming and search, with sales held constant", "Without the correction the partial is"),
     f"""## 3.2 Naming and search, with sales held constant

The second test is inconclusive, and it has no estimate. The correction divides the correlations that involve sales by the square root of the assumed reliability. Search and sales correlate at {v['ns']} over the {v['n2']} brands. With a reliability of 0.80 that figure becomes larger than 1, and no partial exists. A value exists only for a reliability above {floor}, the square of the observed correlation. The correction fails in {bad80} of the draws, and the registration counts more than 5 percent as inconclusive.

The registration did not foresee that the estimate itself would be missing. Its simulations used correlations of 0.4 to 0.8 between size and search, so its figures on power do not describe these data. Search data for 18 of the makes were on file before the lock. In the four weeks to June 6, 2026, they correlate with sales at {num(june['rho'], (.8 ** .5,))}, which is also too high for the correction. That figure was computed after the result. A look before the lock could have given a warning, and the registration records no such look.

If the error in sales is random, search could match sales at 0.89 at most with a reliability of 0.80. The observed correlation is above that ceiling. Chance can do that. So can sales that measure size better than assumed, or an error that sales and search share, for example because owners search for what they own. These data cannot tell which.

The verdict does not hang on the missing value. Table 3 gives an interval at three of the assumed reliabilities, 1.00, 0.95 and 0.90. Each of them holds both zero and 0.20, so the rule would have called each one inconclusive.

""",
     "The abstract’s sentence stood here again. New: the lowest reliability with a value, what the failure can and cannot mean, that a warning was possible before the lock, and that every interval that exists is inconclusive too."),
    ("because it passes too often when size drives nearly everything.", "because a test on it passes too often when size drives nearly everything. The interval has two sides and the permutation test has one, which is why the first holds zero while the second is below 0.05.", "A reader sees p = 0.03 beside an interval with zero."),
    ("The upper end of each interval allows for error in sales.", "The upper end of each interval allows for error in sales, at the registered reliability of 0.80. The rows for 0.60, 0.72 and 1.00 are registered, and the others were added after the result.", "The value was not given."),
    (B_("| 0.72 (registered) |", "\n\n## 3.2"), "\n".join(f"| {k} | {pct(e)} | {pct(lo)} to {pct(hi)} |" for k, e, lo, hi in SHARES), "More values, among them the one worked out for these makes."),
  ("Among car makes, the registered bars do not settle the link of naming with sales.", "Among car makes, the registered bars do not settle the link of naming with sales, and its direction differs with the kind of question.", "The split by question."),
  ("With searches over 52 weeks the correction cannot be computed either.\n\n", "", "Now in section 3.3."),
    (B_("Table: Registered secondary readings", "Leaving out any one brand"),
     f"""At the registered reliability the second test has no value in any reading but one. For the {v['new_n']} brands never scored before the corrected partial is {v['new']}, without an interval, because {v['nu_bad']} of its draws have no value. The table therefore gives the partial without the correction.

Table: Registered secondary readings and, in the last row, one declared after the lock and before the scoring. The last column holds sales constant, without the correction. Estimates with 95% intervals.

| Reading | Brands | Naming and sales | Naming and search, given sales |
|:---------------------------------|---:|:-----------------------|:-----------------------|
{table4}

One of the eleven intervals in the last column lies above zero, the one for the three other questions ({num(other['partial'])}, {ci(other['ci95'], (0.0,))}). It has no verdict. It is one of eleven, and it lacks the correction that the registration asks for because size alone can produce such a figure.

No brand has few searches, so that row repeats the first one with other draws. One marked brand had already left for want of a search topic, so the readings without 11 and without 13 brands drop 10 and 12.

""",
     "The column with the correction said “no value” in ten of eleven rows and hid the figures that exist, among them one interval above zero."),
    ("The test was built to answer the size explanation. A pass cannot rule out fame, because fame is something beyond sales that naming and search may both follow.\n\n", "", "Moved before the table, for the layout."),
    ("1,000 samples for each setting.\n\nTable: Samples", "1,000 samples for each setting (Table 1). The test was built to answer the size explanation. A pass cannot rule out fame, because fame is something beyond sales that naming and search may both follow.\n\nTable: Samples", "Moved."),
    ("Models that follow only size gave it in 116 to 990 of 1,000 samples, and models that know only fame in up to 955.", f"Models that follow only size gave it in {size_lo} to {size_hi} of 1,000 samples, and models that know only fame in {fame_lo} to {fame_hi}. No simulated model was built with search and sales as close as they are here.", "Both ends of both ranges, and the limit of those simulations."),
    ("Three of the six car questions ask about heritage, affluent buyers or iconic identity, which favors makes that sell few cars.", "Three of the six car questions ask about heritage, affluent buyers or iconic identity, which favors makes that sell few cars. One restaurant question asks which chains are popular, which comes close to asking for size and favors the large ones. Wording matters elsewhere too. Across 102 models, the brand recommended most often differed from the brand named most often in 16 of 42 categories (Parikh, 2026).", "The registration names both, and the paper named only the one that lowers the link."),
    ("6. The intervals draw brands again.", f"6. No answer names {v['zero_car']} of the makes and {v['zero_qsr']} of the chains. They tie at the bottom, and the ranks say nothing about their order.\n7. The intervals draw brands again.", "A limit that was missing."),
    ("7. The tools that prepared the study", "8. The tools that prepared the study", "Numbering."),
    ("The passages on a second test without an estimate were written after the result was known (Entry 8 of the deviations file).", "The passages on a second test without an estimate were written after the result was known (Entry 8 of the deviations file). A critical reading by Claude then led to further changes, among them the abstract, the credit to earlier work on cars, the last column of Table 4 and parts of sections 3 to 5 (Entry 9). The file `papers/v0_67/after_v0_67.py` lists each change with its reason.", "What was written after the result."),
    ("*AI Availability in Eight Service and Retail Industries on the Newest Models* (AIAS v0.44).", "*AI Availability in Eight Service and Retail Industries on the Newest Models: A Pre-Registered Industry-Breadth Wave* (AIAS v0.44).", "The full title on SSRN."),
    ("González Castro, P. U. (2026a). *AI", "BrandRank.AI. (2026). *The recommendation share index: Automotive, fall 2026 edition* (version 1.1; P. Blackshaw & H. Hudepohl). <https://www.brandrank.ai/recommendation-share-index-auto>\n\nGonzález Castro, P. U. (2026a). *AI", "New reference."),
    ("Westfall, J., & Yarkoni, T. (2016).", "Parikh, T. (2026). How language models learn taste: Brand preference in LLMs. *arXiv preprint* arXiv:2610.28272.\n\nWestfall, J., & Yarkoni, T. (2016).", "New reference."),
    ("# Appendix. How often each brand is named {-}", QUESTIONS, "The questions were not in the paper."),
    ("brief_fig_01_equal_sales.pdf", "fig_01_equal_sales.pdf", "The paper has its own copy of the chart, with a note in the register of a paper."),
]
v75 = OQ["v0.75"]
OTHER = f"""## 3.4 The shares with other questions

This section was added after the result, and no figure in it is a test. The shares in this paper come from one set of six questions a category. A later study of the program measured how far such a share moves with other questions (González Castro, 2026c). It covered skincare, makeup, premium spirits, hotels and car insurance. In the first three, its registered margin held for {pct(v75['share_of_brands_inside_the_margin'])} of 68 brands when two other AI models wrote the questions. The bar was 80%, so that test failed, and the study widened its margins.

Cars and fast-food chains were not in that study, and one of its three models was another version of Gemini. If its widened margins hold here, the 95% margin of a brand named in half of the answers to six questions runs from {half_lo} to {half_hi}, and that of a brand that no answer names reaches {pct(OQ['margin_of_a_brand_never_named'][1])}. These margins describe the average over many sets of questions, and a single other set can differ by more. Two brands near one half would count as level unless they are {pct(OQ['widest_gap'])[:-1]} points apart. Among the pairs with at least one brand named, the margin would set apart {pct(oc['share_of_pairs_apart'])} for makes and {pct(oq['share_of_pairs_apart'])} for chains.

The two halves of the questions show such movement in these data. Toyota is named in every answer to the three standing questions and in {pct(OQ['example Toyota, by half of the questions'][1])} of the answers to the other three. For the {oc['named_in_10_percent_or_more']} makes named in 10% of answers or more, the median difference between the halves is {num(oc['median_move_between_the_two_halves_of_the_questions'] / 100)[2:]} points, and for the {oq['named_in_10_percent_or_more']} such chains it is {num(oq['median_move_between_the_two_halves_of_the_questions'] / 100)[2:]}. The halves ask for different things, so another wording of the same question may move a share less.

The order of brands holds up better among questions of the same kind. In the later study, six questions ordered the brands of a category with a reliability of {num(v75['reliability_of_six']['value'])} ({num(v75['reliability_of_six']['lo'])} to {num(v75['reliability_of_six']['hi'])}) against other questions of that kind. Between its questions and those of the two other models the order agreed at 0.57, a figure worked out there after the result. The intervals in this paper draw brands again and keep the questions, so they leave this out. Both verdicts belong to the questions of Appendix A.

"""
# December 25, 2026, before publication (Entry 10)
DEC25 = [
    ("# 4. What it means\n", OTHER + "# 4. What it means\n", "What a later study (v0.75) means for the shares of this one."),
    ("and its direction differs with the kind of question. Over both", "and its direction differs with the kind of question. Another set of six could give another figure (section 3.4). Over both", "The same, beside the result."),
    ("They treat the questions, the runs and the three models as fixed.", "They treat the questions, the runs and the three models as fixed. Section 3.4 says how far a share can move with other questions.", "The same, in the limits."),
    ("A repeat could change many rows. The table", "A repeat could change many rows, and other questions could change more. With the margins of section 3.4, most differences between two rows count as level. The table", "The same, beside the table that a reader will use."),
    ("does not say whether web search was on. The registration does not cite it.", "does not say whether web search was on. The registration does not cite it, because it was found after the result.", "The report and Entry 9 say this, and the paper left it out."),
    ("work with many brands, and some may be in this study. My employer had no role in this research.\n\nThree facts", "work with many brands, and some of those brands are in this study. My employer had no role in this research.\n\nThe statement made public before the scoring says “some may be in this study” (Entry 6 of the deviations file), and the report says the same. The words here are firmer, because the registration marks eleven of the brands. Its marks are not complete.\n\nThree facts", "The registration marks eleven brands, so “may” said too little."),
    ("began offering paid brand diagnostics based on this measure in December 2026.", "began offering paid brand diagnostics based on this measure in December 2026. It gains if the measure says more than brand size.", "The report says this, and the paper left it out."),
    ("lists each change with its reason.", "lists each change with its reason. Section 3.4 and the sentences that rest on it were added on December 25, 2026, with firmer words on conflicts of interest (Entry 10).", "What was written after the result."),
    ("folder v67. The sources do not", "folder v67. The archived answers are in folders v42, v44 and v45 of the same OSF project. A report on this study (TS-BR-v0.67-r1) has been public since December 25, 2026, at thirdsystem.ai/studies/v0-67/. The sources do not", "Where the answers are, and the report that came out first."),
    ("Klein, D. (2025, August 1).", "González Castro, P. U. (2026c). *How Far Would a Brand’s AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error* (AIAS v0.75). Third System. <https://thirdsystem.ai/studies/v0-75/>\n\nKlein, D. (2025, August 1).", "New reference."),
]
CHANGES += DEC25
if a.final:
    CHANGES.append(("DRAFT, December 2026.", f"Working paper, {a.final}", "The author’s yes."))
for old, new, why in CHANGES:
    V.need(t.count(old) == 1, f"found {t.count(old)} times, expected once: {old[:80]}")
    t = t.replace(old, new)
V.need("—" not in t, "an em dash")
T.CHART_NOTE = "Designed before the result. It is not one of the tests. Source: Third System™, AIAS™ v0.67, web search off."
B.chart(x, a.out / "fig_01_equal_sales.pdf")
md = a.out / ("v0_67_paper.md" if a.final else "v0_67_paper_draft.md")
md.write_text(t, encoding="utf-8")
Path(str(md).replace(".md", "_provenance.json")).write_text(json.dumps({"synthetic": False, "files": x.sha, "changes_after_the_result": [{"reason": q, "new": n[:160]} for _, n, q in CHANGES]}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
cmd = [sys.executable, "-B", str(ROOT / "scripts/build_paper_v0_67.py"), "--source", str(md), "--output", str(a.out / "v0_67_paper.pdf")] + ([] if a.final else ["--watermark", "DRAFT, NOT YET APPROVED"])
q = subprocess.run(cmd, capture_output=True, text=True)
print(q.stdout.strip()[-500:], q.stderr.strip()[-900:])
sys.exit(q.returncode)
