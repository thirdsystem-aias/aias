"""The v0.67 paper, for every outcome the registration allows. Written on December 24, 2026, before the scoring, from the registration and
DEVIATIONS.md alone. Academic register, third person. The employer is named only in the Declarations, with the author's general statement and no list of ties."""
import json
from pathlib import Path

from texts_v0_67 import R, READS
from values_v0_67 import GRID, NAME, ci, num, pct

TITLE = "Size, Search and AI Answers: A Test with Car Makes and Fast-Food Chains"
YAML = r"""---
title: "Size, Search and AI Answers: A Test with Car Makes and Fast-Food Chains"
subtitle: "AIAS™ v0.67"
date: "December 2026"
mainfont: "Carlito"
fontsize: 11pt
geometry: [letterpaper, margin=1in]
header-includes: |
  \usepackage{setspace}
  \usepackage{float}
  \usepackage{caption}
  \usepackage{titlesec}
  \usepackage{needspace}
  \providecommand{\FloatBarrier}{\clearpage}
  \emergencystretch=3em
  \setstretch{1.36}
  \setlength{\parskip}{8pt}
  \setlength{\parindent}{0pt}
  \renewcommand{\maketitle}{}
  \providecommand{\xmpquote}[1]{#1}
  \widowpenalty=10000
  \clubpenalty=10000
  \renewcommand{\topfraction}{0.9}
  \renewcommand{\bottomfraction}{0.8}
  \makeatletter\def\fps@figure{tbp}\makeatother
  \usepackage{booktabs}
  \usepackage{array}
  \usepackage{longtable}
  \renewcommand{\textfraction}{0.07}
  \renewcommand{\floatpagefraction}{0.8}
  \makeatletter\setlength{\@fptop}{0pt}\setlength{\@fpsep}{14pt}\makeatother
---

\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{Size, Search and AI Answers:\\ A Test with Car Makes and Fast-Food Chains}\par}\vspace{8pt}

{\large A Registered Analysis of Archived Answers\\ (AIAS™ v0.67)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.67-prereg-r1} (commit \texttt{d7e4e003}), locked on December 22, 2026 (UTC)\\
Scored once on @@DATE@@\\[16pt]

@@STATUS@@

\end{center}
\end{titlepage}

"""


# Entry 8: written after the scoring. At the registered reliability the corrected partial has no value
NC = {
    "q2": "No estimate exists for the second test, which is inconclusive. Search and sales rank the {n2} brands almost alike (rank correlation {ns}), and the correction for a reliability of sales of 0.80 cannot be computed for a correlation that high.",
    "why": "The correction divides the correlations that involve sales by the square root of the assumed reliability. With 0.80, a correlation of {ns} between search and sales becomes larger than 1, so no partial exists. If the error in sales is random, search could match sales at 0.89 at most under that assumption. The observed correlation is above that ceiling. "
           "The registration counts the test as inconclusive when the correction fails in more than 5 percent of draws, and here it fails in {bad} percent. It did not foresee that the estimate itself would be missing. Its simulations of the rule used correlations of 0.4 to 0.8 between size and search.",
    "u": "Without the correction the partial is {u} (95% interval {u_ci}; one-sided permutation p = {pval}). The registration gives this figure no verdict, because it passes too often when size drives nearly everything. Without holding sales constant, naming and search correlate at {nx}, and naming and sales at {all} ({all_ci}).",
    "pull": "In the first pull, one request came back without data. It held five chains: Arby’s, Cava, Dutch Bros, Jimmy John’s and Whataburger. The registered rule counts them as zero in that pull, and it was applied. The other two pulls returned data for them. Without the first pull the uncorrected partial of the second test is {p1} ({p1_ci}), and the result is still inconclusive without an estimate.",
    "new": "For the brands never scored before, the corrected figure rests on draws of which {nu_bad} have no value. Uncorrected: {nu} ({nu_ci}).",
    "windows": "With searches over 52 weeks the correction cannot be computed either.",
    "left": "The registration marks 11 brands that agencies of the author's corporate group have worked with, and asks for the second test without them. A reading without 13 brands was declared before the scoring. Neither has a value at the registered reliability ({t11_n} and {t13_n} brands).",
    "all": "Over both categories the correlation is {all} ({all_ci}, {n2} brands). The registration gives this figure no verdict. The chains carry most of it ({ch}, {ch_ci}), and for 21 of them the link with this sales table was already public.",
    "fig": "Figure 1 was designed before the scoring, and it is a description. In five of its six groups of brands, by category and third of sales, the more searched brands also sell more. The figure therefore cannot tell search from sales.",
    "loo": "Leaving out any one brand does not give the corrected partial a value.",
    "mean": "Over both categories the bigger sellers are named more. The question of search stays open. In these data the brands that sell more are also searched more, almost in step, so a link with search cannot be told from a link with sales. The result supports neither the reading that naming repeats size nor the reading that it carries more.",
    "fame": "Fame was not measured. If search stands for fame, fame and size are too close here to separate, and the result speaks neither for fame nor against it. The simulations made before the scoring had shown how little an open result says. Models that follow only size gave it in {size_open_lo} to {size_open_hi} of 1,000 samples, and models that know only fame in up to {fame_open}.",
    "lit": "Monaco et al. (2026) showed a link between naming and search on a far larger set, without a measure of sales. The present set cannot settle how much of such a link is size.",
    "next": "A set in which search and sales come apart, or a second measure of size, would be needed to answer the second question."}
OLD_TEXT = "The text was written for every registered outcome before the scoring, and a script chose among the versions and filled in the numbers from the scorer's file. "
NEW_TEXT = "The text was written for every outcome foreseen before the scoring, and a script filled in the numbers from the scorer's file. The passages on a second test without an estimate were written after the result was known (Entry 8 of the deviations file). "


PULL = json.loads((Path(__file__).resolve().parent / "posthoc_without_pull_1.json").read_text(encoding="utf-8"))      # computed after the result


def nc(k, x):
    bad = pct(x.r["question_2_all"]["by_reliability_of_size"]["0.8"]["undefined_draws"] / 10000)[:-1]
    b = PULL["uncorrected"]
    return NC[k].format(**{**x.v, **R, "bad": bad, "p1": num(b["partial"], (0.0, 0.2)), "p1_ci": ci(b["ci95"])})


def flip(x):
    if x.flip is None or x.flip > .8:
        return "at the registered reliability of 0.80, although not at every higher value"
    return f"down to a reliability of sales of {x.v['flip']}" + (", the lowest value tried" if x.flip <= .5 else "")


def q1(x):
    v, e = x.v, "exploratory reading" if x.exp1 else "test"
    f = f"the rank correlation of naming with sales is {v['rho']} (95% interval {v['rho_ci']}, {v['n1']} makes)"
    return {"met": f"The first {e} is met: {f}, against a bar of 0.40.", "between": f"The first {e} is neither met nor failed: {f}. The bars are 0.40, with an interval above zero, and 0.20.",
            "failed": f"The first {e} failed: {f}, below the lower bar of 0.20."}[x.q1]


def q2(x):
    if x.nc:
        return nc("q2", x)
    v, e = x.v, "exploratory reading" if x.exp2 else "test"
    iv = "no interval could be computed" if x.no_ci else f"95% interval {v['p_ci']}"
    f = f"with sales held constant, the corrected partial rank correlation of naming with search is {v['p']} ({iv}, {v['n2']} brands)"
    if x.q2 in ("firm", "weak"):
        return (f"With sales held constant, the corrected partial rank correlation of naming with search is {v['p']} ({v['p_ci']}, {v['n2']} brands), with a 95% interval above zero {flip(x)}. "
                f"The second {e} is therefore passed {'with' if x.q2 == 'firm' else 'without'} the firm grade.")
    if x.q2 == "ruled out":
        return f"The second {e} rules out a positive link of 0.20 or more: {f}. Without the correction it is {v['u']} ({v['u_ci']})."
    return f"The second {e} is inconclusive: {f}."


def windows(x):
    if x.nc:
        return nc("windows", x)
    v = x.v
    if x.differ:
        return f"The two search windows give different results. With searches over 52 weeks the partial is {v['w52']} (95% interval {v['w52_ci']}), which would read: {READS[x.w52]}."
    return f"With searches over 52 weeks the reading is the same ({v['w52']}, 95% interval {v['w52_ci']})."


def left_out(x):
    if x.nc:
        return nc("left", x)
    v = x.v
    s = (f"The registration marks 11 brands that agencies of the author's corporate group have worked with, and asks for the second test without them. It gives {v['t11']} (95% interval {v['t11_ci']}, {v['t11_n']} brands). "
         f"Without 13 brands, a reading declared before the scoring, it gives {v['t13']} ({v['t13_ci']}, {v['t13_n']} brands).")
    d = [(n, r) for n, r in (("first", x.t11), ("second", x.t13)) if r != x.q2]
    for n, r in d:
        s += f" The {n} would read: {READS[r]}, which differs from the registered result."
    return s + (" A smaller set gives wider intervals, so a change of this kind can come from the number of brands alone." if d else "")


SHARE = {"size explains most of it": "By the registered rule, size explains most of it.", "size explains less than half": "By the registered rule, size explains less than half.", "unresolved": "By the registered rule, the share is unresolved."}
TONE = {"met": "Among car makes, naming follows sales, so the size reading had to be tested.", "between": "Among car makes, the registered bars do not settle the link of naming with sales.",
        "failed": "Among car makes, sales account for little of the order of naming."}
GAIN = "The size reading gains support in these two categories."
GAIN_NOT = "The registration reads this as support for size, but the first test failed, so among car makes sales do not account for the order either."
NEG = " The interval lies wholly below zero: at equal sales, the more searched brands were named less. The registration gives this case no reading of its own."
MEAN = {"firm": "Naming shares something with search that US sales do not carry, and random error in the sales figures is unlikely to explain it. The size reading is therefore incomplete in these two categories. The result does not say what the rest is.",
        "weak": "Naming shares something with search that US sales do not carry, provided that sales measure size well. If their reliability is below the flip point, brand size remains a possible explanation.",
        "ruled out": "Whatever naming shares with search beyond size is small. The size reading gains support in these two categories. A link below 0.20 is not excluded. The correction overshoots when sales are a good measure of size, so the uncorrected figure is printed beside it.",
        "inconclusive": "The question stays open. The result supports neither the reading that naming repeats size nor the reading that it carries more."}
FAME = {"firm": "Fame is the simplest account that remains. Simulated models that know only how famous a brand is passed this test in {loose_lo} to {loose_hi} of 1,000 samples when fame followed size loosely, and got the firm grade in {loose_firm} or more. Such a model often gives a pass, so the result does not separate what a model knows about a brand from how well known the brand is. Models that follow sales in dollars passed in up to {price} samples when unit sales of cars measured dollars badly. A model that follows only true size got the firm grade in up to {size62_firm} samples when the reliability of sales was 0.62.",
        "weak": "Two simple accounts remain. Simulated models that know only how famous a brand is passed this test in {loose_lo} to {loose_hi} of 1,000 samples when fame followed size loosely. A model that follows only true size passed in up to {size62} when the reliability of sales was 0.62.",
        "ruled out": "The result also speaks against fame as something apart from size. Simulated models that know only fame gave it in {fame_ruled} of 1,000 samples at most, unless fame was nearly the same as size.",
        "inconclusive": "The simulations show how little an open result says. Models that follow only size gave it in {size_open_lo} to {size_open_hi} of 1,000 samples, and models that know only fame in up to {fame_open}."}
LIT = {"firm": "Monaco et al. (2026) had shown the link between naming and search on a far larger set. The present result adds that the link remains when US sales are held constant.",
       "weak": "Monaco et al. (2026) had shown the link between naming and search on a far larger set. The present result suggests that the link remains when US sales are held constant, as long as sales measure size well.",
       "ruled out": "Monaco et al. (2026) showed a link between naming and search on a far larger set, without a measure of sales. The present result finds little sign of that link once sales are held constant. The two studies differ in country, categories and search measure, so this is no test of theirs.",
       "inconclusive": "Monaco et al. (2026) showed a link between naming and search on a far larger set, without a measure of sales. The present set is too small to settle how much of such a link is size."}


LIT_OPEN = "Monaco et al. (2026) showed a link between naming and search on a far larger set, without a measure of sales. The present result does not settle whether that link remains at equal sales."


def abstract(x):
    v = x.v
    last = "Fame was not measured, and simulated models that know only fame often pass the second test." if x.q2 in ("firm", "weak") else "Fame was not measured, and the study covers two categories, three models and a few weeks."
    if x.nc:
        last = f"Over both categories, brands that sell more are named more ({v['all']}, {v['all_ci']}), mostly from the chains, for 21 of which this link was already public. That figure has no registered verdict. Fame was not measured, and these data speak neither for nor against size or fame."
    few = " Too few brands had complete data for a registered verdict where a reading is called exploratory." if x.exp1 or x.exp2 else ""
    return ("AI assistants name large brands often, so the share of answers that name a brand may only repeat its size. Earlier work links naming with search volume and does not hold sales constant. "
            f"This study sets archived answers of three models against published US sales and Google search interest, for {v['n1']} car makes and {v['nq']} fast-food chains. "
            f"Registration came before any search figure was requested, although some of the naming scores were already public. {q1(x)} {q2(x)} {windows(x) + ' ' if x.differ else ''}{last}{few} Nothing here shows that naming causes sales or searches.")


SEC = [("units_never_scored_before", "Brands never scored before"), ("cars_only", "Car makes alone"), ("chains_only", "Fast-food chains alone"), ("standing_questions", "The three standing questions"),
       ("other_three_questions", "The three other questions"), ("search_over_52_weeks", "Searches over 52 weeks"), ("without_estimated_sales", "Without estimated sales figures"),
       ("without_agency_ties", "Without the 11 marked brands"), ("without_low_search_index", "Without brands with few searches")]
cell = lambda e, c: "not computable" if e is None else f"{num(e, (0.0,))} ({ci(c, (0.0,)) or 'no interval'})"      # noqa: E731


def second(x):
    a = x.r["all_units"]
    L = ["| Reading | Brands | Naming and sales | Naming and search |", "|:---------------------------------|---:|:-----------------------|:-----------------------|",
         f"| All brands, both categories | {a['n']} | {cell(a['size']['rho'], a['size']['ci95'])} | {cell(a['beyond_size']['partial'], a['beyond_size']['ci95'])} |"]
    for k, name in SEC:
        s = x.r["secondary"][k]
        L.append(f"| {name} | {s['n']} | {cell(s['size']['rho'], s['size']['ci95'])} | {cell(s['beyond_size']['partial'], s['beyond_size']['ci95'])} |")
    q = x.w["question_2"]
    return "\n".join(L + [f"| Without 13 brands (declared later) | {x.w['n']} | not declared | {cell(q['partial'], q['ci95'])} |"])


def grid(x):
    g = x.r["question_2_all"]["by_reliability_of_size"]
    L = ["| Assumed reliability of sales | Corrected partial | 95% interval | Draws without a value |", "|:----------------------------|---:|:------------------|---:|"]
    return "\n".join(L + [f"| {float(k):.2f} | {'none' if g[k]['partial'] is None else num(g[k]['partial'], (0.0, 0.2))} | {ci(g[k]['ci95']) or 'not computable'} | {g[k]['undefined_draws']:,} |" for k in GRID])


def shares(x):
    s = x.r["question_1_cars"]["share_of_rank_variance"]
    L = ["| Assumed reliability of naming | Share if sales measure size exactly | Interval |", "|:----------------------------|---:|:------------------|"]
    return "\n".join(L + [f"| {float(k):.2f}{' (registered)' if k == '0.72' else ''} | {pct(s[k]['estimate_if_sales_are_size'])} | {pct(s[k]['interval'][0])} to {pct(s[k]['interval'][1])} |" for k in ("0.72", "0.6", "1.0")])


def and_list(xs):
    return "none" if not xs else xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def appendix(x):
    from values_v0_67 import ANSWERS
    esc = lambda s: s.replace("&", r"\&")      # noqa: E731
    col = r">{\raggedright\arraybackslash}"
    L = [r"\begingroup\footnotesize\setstretch{1.0}\setlength{\parskip}{0pt}\renewcommand{\arraystretch}{1.0}", r"\begin{longtable}{@{}" + "".join(f"{col}p{{{w}\\linewidth}}" for w in (.36, .20, .34)) + "@{}}"]
    head = r"Brand & Sales rank & Answers that name it \\ \midrule"
    L += [r"\toprule " + head + r" \endfirsthead", r"\toprule " + head + r" \endhead", r"\bottomrule \endfoot"]
    for c, h in (("CAR", "Car makes"), ("QSR", "Fast-food chains")):
        if c == "QSR":
            L.append(r"\pagebreak")
        L.append(rf"\addlinespace[5pt] \multicolumn{{3}}{{@{{}}l}}{{\textbf{{{h}}}}} \\* \addlinespace[2pt]")
        L += [f"{esc(NAME[r['unit_id']])} & {int(-r['size'])} & {round(r['inc_all'] * ANSWERS[c])} of {ANSWERS[c]} \\\\" for r in sorted((r for r in x.rows if r["category"] == c), key=lambda r: -r["size"])]
    return "\n".join(L + [r"\end{longtable}", r"\endgroup"])


def paper(x, date="[DATE OF THE SCORE]", status="DRAFT, December 2026. Text not approved by the author.", statement="[AUTHOR STATEMENT OPEN]"):
    v, (lo, hi) = x.v, (x.loo["min"], x.loo["max"]) if x.loo else (None, None)
    lost = f" Lost later for want of search data: {and_list(x.lost)}." if x.lost else ""
    nl = {c: len(x.low[c]) for c in x.low}
    low = f" They are {and_list(x.low['CAR'] + x.low['QSR'])}." if sum(nl.values()) else ""
    P = ["# Abstract {-}", abstract(x),
         "**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; brand size; search interest; measurement error; large language models", "**JEL codes:** M31; L86, L15, D83, M37",
         r"\clearpage", "# 1. The question",
         "A person asks an AI assistant for a good car or a good place to eat, and it names a few brands. Large brands have more buyers, more searches and more pages written about them. The share of answers that name a brand could therefore be a slow way of reading a sales table.",
         "That naming goes with search is known. Monaco et al. (2026) set 1,176 brands in four Italian sectors against monthly Google searches, which they treat as popularity. The slope of the mention rate on popularity was 0.87 with web search off and 0.89 with it on. "
         "Malthouse et al. (2026) relate the prominence of brands in five categories to five signals of visibility, and search interest was the strongest. Neither study holds the sales of each brand constant. "
         "Earlier work in this program found that naming goes with search interest (González Castro, 2026a) and with market tier (González Castro, 2026b), and it did not hold sales constant either.",
         "Two questions follow. The first asks how closely naming follows sales. The second asks whether naming still follows search once sales are held constant. This study adds the sales of each brand and a decision rule published before the result. It does not measure fame, it uses far fewer brands than Monaco et al., and it leaves web search off.",
         "# 2. Method", "## 2.1 Brands and sales",
         "A category entered only if a public table gives sales for each brand under one definition. Two qualified. The car table gives US vehicle sales in 2025 for 46 makes (Automotive News Research & Data Center, 2026). The restaurant table gives US systemwide sales in 2024 for 50 chains (Klein, 2025). Both were taken whole, so no brand was picked by hand. The analysis uses ranks.",
         f"Five brands left before any search figure was requested, because the registered rules gave them no usable search topic: Lincoln, Mini, Wingstop, Church’s Chicken and Krispy Krunchy Chicken.{lost} The analysis covers {v['n1']} makes and {v['nq']} chains.",
         "## 2.2 Answers",
         "The answers were archived from earlier studies. Six questions in each category name no brand. Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon answered each question three times with web search off. The car questions were asked on November 11 and December 3, 2026 (108 answers), and the restaurant questions on November 24, 2026 (54 answers). "
         "The naming rate is the share of answers that name the brand, matched by rule on a locked list of names.",
         f"No answer names {v['pz_car']} of the makes and {v['pz_qsr']} of the chains.",
         "## 2.3 Search interest",
         "Google Trends gives weekly search interest in the United States. The main window is November 8 to December 5, 2026, which holds the three days of collection. A second window covers the 52 weeks to the same date. Values come from @@PULLS@@ pulls at least 24 hours apart. "
         f"Google rounds to whole numbers, which hides the order of brands with few searches. The number of brands with a mean index of 3 or lower is {nl['CAR']} for makes and {nl['QSR']} for chains.{low}",
         "After the lock, the look-up of search topics read the wrong field of the replies, so no topic could be chosen. The topics were then chosen from the saved replies with the locked functions, before any search figure was requested (Entry 2 of the deviations file).",
         *([nc("pull", x)] if x.nc else []), "## 2.4 Tests",
         "Every variable is ranked within its category. The first test is the rank correlation of naming and sales among car makes. It is met at 0.40 or more with an interval above zero, and it fails below 0.20.",
         "The second test is the partial rank correlation of naming and search with sales held constant, over both categories. Such a partial can stay positive only because the control is measured with error (Westfall & Yarkoni, 2016). The estimate is therefore corrected for a reliability of sales of 0.80. That value is an assumption. "
         "The test is passed when the 95% interval lies above zero, and a positive link of 0.20 or more is ruled out when the upper end is below 0.20. A pass is firm when the interval also lies above zero at a reliability of 0.70. Intervals come from 10,000 draws of brands within category.",
         "## 2.5 What was known before",
         "The answers existed before the registration, so the study registers an analysis. Naming scores had been published for 18 of the makes and 21 of the chains. For those chains, the rank correlations of naming with market tier (0.48) and with place in the same sales table (0.57) were public. Rough figures for seven other chains were public too. "
         "Between the first and second search pulls, a separate note of the program compared AI recommendations of May 2026 with 2025 sales for 11 makes, without a test. The registration does not cite Monaco et al. (2026), and the deviations file adds that study before the scoring.",
         "## 2.6 Simpler explanations, run before the result",
         "The registration tested its rule against models that follow size alone. After the lock and before the scoring, the same rule was run on simulated models with other simple explanations, 1,000 samples for each setting.",
         "Table: Samples in which a simulated model passes the second test. Ranges cover the settings tried.", R["table"],
         "The test was built to answer the size explanation. A pass cannot rule out fame, because fame is something beyond sales that naming and search may both follow.",
         "# 3. Results", "## 3.1 Naming and sales", q1(x) + f" Under the registered assumptions, sales account for an estimated {v['sh']} of the order of naming (interval {v['sh_lo']} to {v['sh_hi']}). " + SHARE[x.share],
         *([nc("all", x)] if x.nc else []), "Table: The share of the order of naming that sales account for. The upper end of each interval allows for error in sales.", shares(x),
         "## 3.2 Naming and search, with sales held constant", q2(x),
         *([nc("why", x), nc("u", x)] if x.nc else []), "" if x.nc else f"Before the correction the partial is {v['u']} ({v['u_ci']}; one-sided permutation p = {v['pval']}). At a reliability of 0.70 the corrected interval is {v['p70_ci']}. Without holding sales constant, naming and search correlate at {v['nx']}, and search and sales at {v['ns']}.",
         windows(x), left_out(x),
         "Table: The corrected partial at each assumed reliability of sales, on 10,000 draws. The registered value is 0.80, and the firm grade is read at 0.70.", grid(x),
         nc("fig", x) if x.nc else "Figure 1 shows the pattern without the correction. It was designed before the scoring, and it is a description.",
         "![Average share of answers that name a brand, by sales and searches. Each category is split in three by sales, and each third in two at its median of searches. The number of brands is in brackets.](@@FIGURE@@){width=100%}",
         "## 3.3 Other readings, without verdicts",
         "Table: Registered secondary readings and, in the last row, one declared after the lock and before the scoring. The last column holds sales constant, with the correction. Estimates with 95% intervals.", second(x),
         *([nc("new", x)] if x.nc else []), "Some marked brands had already left for want of a search topic, so the readings without them drop fewer brands than their names say.",
         nc("loo", x) if x.nc else f"Leaving out one brand at a time moves the corrected partial between {num(lo[1], (0.0, 0.2))} (without {NAME[lo[0]]}) and {num(hi[1], (0.0, 0.2))} (without {NAME[hi[0]]}).",
         "# 4. What it means", *([TONE[x.q1] + " " + nc("mean", x), nc("fame", x), nc("lit", x) + " " + nc("next", x)] if x.nc else []), *([] if x.nc else [TONE[x.q1] + " " + (MEAN[x.q2].replace(GAIN, GAIN_NOT) if x.q1 == "failed" else MEAN[x.q2]) + (NEG if x.neg2 else ""), *([windows(x) + " The reading above rests on the registered window and does not hold in the other."] if x.differ else []), FAME[x.q2].format(**R), LIT_OPEN if x.differ or x.exp2 else LIT[x.q2]]),
         "# 5. Limits",
         "\n".join(["1. Fame was not measured. A model that knows only how famous brands are could give a pass.",
                    "2. US sales are a rough measure of size. The car questions do not mention the United States, and unit sales understate expensive makes. The correction treats this error as random.",
                    "3. Three of the six car questions ask about heritage, affluent buyers or iconic identity, which favors makes that sell few cars.",
                    "4. Restaurant sales are for 2024, and the list stops at the 50th chain. Twenty-five sales figures are estimates by the sources.",
                    "5. Searches include owners and people looking for the nearest branch, and the four weeks contain Thanksgiving and Black Friday.",
                    "6. The intervals draw brands again. They treat the questions, the runs and the three models as fixed.",
                    "7. The tools that prepared the study had seen the note on 11 makes described in section 2.5."]),
         "No outcome shows that naming causes sales, or that sales cause naming.",
         "# Declarations {-}", "## Conflict of interest {-}",
         "I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research.",
         "Three facts matter here in particular. Samsung companies supply parts to many of the car makers. Samsung is an investor in Anthropic, which makes one of the models measured and the model that did this work. Samsung companies also do business with the makers of the other two models, Google and OpenAI. "
         "The screens made before the result are in section 10 of the locked registration and in Entries 0, 4 and 6 of the deviations file.",
         "## Financial interests {-}", "Third System, the author's research entity, began offering paid brand diagnostics based on this measure in December 2026.",
         "## Funding {-}", "Self-funded. No external funding supported this research.", "## Ethics {-}", "Not applicable; no human subjects. No brand was contacted.",
         "## Use of AI tools {-}",
         "Claude (Anthropic) wrote the registration, the scripts, their tests and this text. Claude Opus 5.6 did this work, and a separate Claude session reviewed the registration. The text was written for every registered outcome before the scoring, and a script chose among the versions and filled in the numbers from the scorer's file. "
         "Claude Fable 5.2, from the same company, is one of the three models measured. On December 22, 2026, the author approved locking and running the study from a short description of the plan. He did not check the text of the registration, the registries or the code himself. " + statement,
         "## Data and code availability {-}", "github.com/thirdsystem-aias/aias, folder osf/v67, and osf.io/ec6wh, folder v67. The sources do not allow their sales tables to be copied, so the registries hold ranks.",
         "# References {-}",
         "Automotive News Research & Data Center. (2026). *U.S. car and light-truck sales by make, 12 months 2025* [table]. <https://www.tvb.org/wp-content/uploads/2026/04/AutomotiveNews_AutoSales_FY25.pdf>",
         "González Castro, P. U. (2026a). *AI Availability Scores and Later Change in Brand Search Interest* (AIAS v0.43). Third System. <https://thirdsystem.ai/studies/v0-43/>",
         "González Castro, P. U. (2026b). *AI Availability in Eight Service and Retail Industries on the Newest Models* (AIAS v0.44). SSRN 7751758. <https://ssrn.com/abstract=7751758>",
         "Klein, D. (2025, August 1). QSR 50 2025: Top 50 fast-food chains, ranked by sales. *QSR magazine*. <https://www.qsrmagazine.com/story/the-2025-qsr-50-fast-foods-leading-annual-reportqsr-50-2025/>",
         "Malthouse, E., Lee, K.-Y., Yang, J., Pal, S., & Feng, X. (2026). Evaluating brand retrieval and ranking in large language model recommendations. *arXiv preprint* arXiv:2609.16304.",
         "Monaco, G., Lenti, J., & Pierri, F. (2026). The popular get more popular: Auditing brand bias in generative search. *arXiv preprint* arXiv:2611.07614.",
         "Westfall, J., & Yarkoni, T. (2016). Statistically controlling for confounding constructs is harder than you think. *PLOS ONE, 11*(3), e0152719. <https://doi.org/10.1371/journal.pone.0152719>",
         r"\clearpage", "# Appendix. How often each brand is named {-}",
         "**Descriptive. No row is a test.** The sales rank is the place in the source's full table, and brands that left the analysis are not shown. A repeat could change many rows. The table describes what the models said and makes no statement about any brand.", appendix(x)]
    if x.nc:
        P = [p.replace(OLD_TEXT, NEW_TEXT).replace("| none |", "| no value |").replace("| not computable |", "| no value |") for p in P if p]
        assert sum(NEW_TEXT in p for p in P) == 1
    return YAML.replace("@@DATE@@", date).replace("@@STATUS@@", status) + "\n\n".join(P) + "\n"
