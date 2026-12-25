"""Every sentence of the v0.67 report and site page that depends on the result, for every outcome the registration allows.
Written on December 24, 2026, before the scoring, from the registration and DEVIATIONS.md alone. No sentence is chosen by hand: it follows from
the scorer's labels. Report: "we". Site: "I". The employer is never named here. Built on the texts of December 23 (Entry 5), without lists of ties."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[1] / "osf/v67"
Q1S, Q2S, SHARES = ("met", "between", "failed"), ("firm", "weak", "ruled out", "inconclusive"), ("size explains most of it", "size explains less than half", "unresolved")
READS = {"firm": "passed, with the firm grade", "weak": "passed, without the firm grade", "ruled out": "a positive link of 0.20 or more ruled out", "inconclusive": "inconclusive"}
RANK = ("inconclusive", "weak", "firm")


def rivals():
    """Counts per 1,000 samples from the runs with made-up AIs (Entry 5, public before the scoring)."""
    r = json.loads((STUDY / "postlock/rivals.json").read_text())
    k = lambda x: f"{round(1000 * x):,}"      # noqa: E731
    g = lambda kind, **kw: [x for x in r if x["kind"] == kind and "shift" not in x and all(x.get(a) == b for a, b in kw.items())]      # noqa: E731
    rng = lambda xs, f="passed": k(min(x[f] for x in xs)) + (f" to {k(max(x[f] for x in xs))}" if len(xs) > 1 else "")      # noqa: E731
    size, fame, loose = g("size"), g("fame"), g("fame", fs=.6)
    T = ["| The simulated model | Passed (of 1,000) | Firm (of 1,000) |", "|:------------------------------------------------------------|:--------------|:--------------|"]
    for name, xs in (("Names brands at random", g("none")),
                     ("Follows true size; reliability of sales 0.80 or more", [x for x in size if x["rel"] >= .8]),
                     ("Follows true size; reliability of sales 0.70", g("size", rel=.7)), ("Follows true size; reliability of sales 0.62", g("size", rel=.62)),
                     ("Knows only fame, which follows size at 0.90", g("fame", fs=.9)), ("Knows only fame, which follows size at 0.75", g("fame", fs=.75)),
                     ("Knows only fame, which follows size at 0.60", loose), ("Never names little-known brands (a cutoff on fame)", g("cutoff")),
                     ("Never names small brands; reliability of sales 0.80 or more", g("cutoff_size", rel=1.0) + g("cutoff_size", rel=.8)),
                     ("Never names small brands; reliability of sales 0.70", g("cutoff_size", rel=.7)),
                     ("Follows sales in dollars; unit sales of cars measure them badly", g("price")), ("For comparison: follows search itself, beyond size", g("real"))):
        T.append(f"| {name} | {rng(xs)} | {rng(xs, 'firm')} |")
    return dict(loose_lo=k(min(x["passed"] for x in loose)), loose_hi=k(max(x["passed"] for x in loose)), price=k(max(x["passed"] for x in g("price"))),
                size62=k(max(x["passed"] for x in g("size", rel=.62))), loose_firm=k(min(x["firm"] for x in loose)), size62_firm=k(max(x["firm"] for x in g("size", rel=.62))), fame_ruled=k(max(x["ruled out at 0.20"] for x in fame if x["fs"] < .9)),
                fame_open=k(max(x["inconclusive"] for x in fame)), size_open_lo=k(min(x["inconclusive"] for x in size)), size_open_hi=k(max(x["inconclusive"] for x in size)), table="\n".join(T))


R = rivals()

# ------------------------------------------------------------- titles (proposals: the author decides)
TITLE = {"firm": "At equal sales, AI names the more searched brands. Fame may be why",
         "weak": "At equal sales, AI may name the more searched brands. Size isn’t ruled out",
         "ruled out": "At equal sales, searches say little about which brands AI names",
         "negative": "At equal sales, the more searched brands don’t get named more by AI",
         "inconclusive": "Does AI just name the big brands? This study can’t tell",
         "differ": "Do AI answers follow searches at equal sales? It depends on the weeks we count",
         "few": "Do AI answers follow searches at equal sales? Too few brands to say",
         "none": "Do AI answers say more than brand size? Searches and sales move too closely to tell"}
TITLE_NONE_2 = "AI named the bigger sellers more. Among car makes alone, it’s undecided"      # the other proposal; --title 2


def headline(x):
    """The kind of title: a result that the two windows don't share is never carried by the title alone."""
    if x.nc:
        return "none"
    if x.exp2:
        return "few"
    if x.differ:
        return "weak" if {x.q2, x.w52} == {"firm", "weak"} else "differ"
    return "negative" if x.q2 == "ruled out" and x.neg2 else x.q2


title = lambda x: TITLE[headline(x)]      # noqa: E731

# ------------------------------------------------------------- Entry 8: written after the scoring. At the registered reliability the corrected figure has no value
NC = {
    "stand": "If AI simply names the big brands, a brand’s place in its answers only repeats its sales. We tested that with {n1} car makes and {nq} fast-food chains. The bigger sellers got named more, mostly among the chains. This data can’t say if searches add anything. We didn’t measure fame.",
    "share": " That rests on two assumed reliabilities, 0.72 for naming and 0.80 for sales. For these makes the first comes out at {rel}, and the interval reaches {sh_own}. At 0.70 for sales it’s {sh_s70}. So it isn’t settled, nor is it over all {n2} brands. <b>The questions pull apart.</b> On the three about the best, the recommended and the most reliable makes, the match is {q13} ({q13_ci}). On the three about heritage, status and icons it’s {q46} ({q46_ci}). The {rel} and this split came after the result and have no verdict.",
    "all": "<b>Over all {n2} brands, the bigger sellers got named more.</b> The match is {all} (95% interval {all_ci}). Our plan gives this figure no verdict. The chains carry most of it ({ch}, {ch_ci}), and for 21 of them the match with this sales list was public before. One chain question asks which are popular, which favors the big ones. Without it the chains match at {ch5}.",
    "q2": "<b>Do searches add anything at equal sales? This data can’t tell.</b> The test is inconclusive and has no figure. The brands that sell more are also searched more, almost in step ({ns}, where 1 is the same order). At the reliability our rule assumes for sales, 0.80, a match that close can’t be corrected. So a link with searches can’t be told from a link with sales. June searches for 18 of the makes were on file before our plan, and they match sales at {june}. A look at them could have warned us, and our plan records none. The result speaks neither for size nor against it. Before the correction the figure is {u} ({u_ci}), and it carries no verdict.",
    "windows": "Searches over a whole year give no figure either.",
    "parts": "Our locked plan also asks for the figure at equal sales without the 11 brands it marks for work with agencies of {who} (at least one had already left). We had also announced it without 13. Neither has a value ({t11_n} and {t13_n} brands).",
    "fame": "<b>What about fame?</b> We didn’t measure it. If searches stand for fame, being well known and selling a lot go together too closely here to tell them apart. The result speaks neither for fame nor against it. Before the scoring, we ran made-up AIs through the same test. Those that follow only size ended as inconclusive in {size_open_lo} to {size_open_hi} of 1,000 tries, and those that know only fame in up to {fame_open}.",
    "firm": "The rules, the brands and the code were public before the first search figure for them was requested. The AI answers were older, from November and early December, and some scores had been published, for 18 of the car makes and 21 of the chains, with rough figures for seven more chains. On the {new_n} brands never scored in a study before, being named and sales match at {nb} ({nb_ci}). "
            "We hadn’t foreseen a test without a figure, so its words came after the result (DEVIATIONS.md, Entries 8 and 9).",
    "known": "<b>What was known.</b> AI names the brands that people search for more. An Italian study of 1,176 brands showed it, without a sales figure{note}. For cars, BrandRank.AI set AI recommendations beside US sales on November 2, before our plan. Ford’s, GM’s and Stellantis’s American brands got 10.8% of its points with 38.5% of sales. We found it after the result. We add 44 makes, chains, searches beside sales and a rule set before the result.",
    "brandrank": " BrandRank.AI (2026), The recommendation share index: Automotive, fall 2026 edition.",
    "source": "Our numbers come from the study’s files and its locked plan. BrandRank.AI’s come from its page, read on December 24, 2026.",
    "gate": " Search figures from June were on file for the same 18 makes. They match sales at {june}, so a look at them could have warned that the second test might have no value. My plan doesn’t cite BrandRank.AI’s earlier count for cars, which turned up after the result.",
    "before": "Others had shown that AI names the brands people search for, and BrandRank.AI had set AI’s car picks beside US sales before my plan.",
    "under": "In the figures at the top, 1 is the same order and 0 is no relation. Only the first is a test. The chart can’t tell searches from sales either, because in most of its groups the more searched brands also sell more.",
    "chart": "How often does AI name brands, by sales and by searches?",
    "topic": "{n1} car makes and {nq} fast-food chains. Searches and sales go almost in step, so I can’t tell a link with one from a link with the other",
    "found": "Over {n2} car makes and chains, AI named the bigger sellers more ({all}), mostly among the chains. I can’t tell searches from sales.",
    "fig_note": "Designed before the result; it isn’t one of the tests. In most groups the more searched brands also sell more, so it can’t tell the two apart.",
    "ai": "Anthropic’s Claude (Claude Opus 5.6) wrote the plan, the code and this brief. The words for a test without a figure, and those that Entry 9 lists, were written after the scoring, and the rest before it. Other Claude sessions reviewed the plan. One of the models tested is also a Claude model. No person checked the code. {statement}"}


def after(x):
    """Entry 9: the share if sales measured size with a reliability of 0.70, from the committed interval, the match of the June searches with sales, and the match by kind of question."""
    from values_v0_67 import ci, num, pct
    q = json.loads((HERE / "posthoc_by_question.json").read_text())
    a, b = (q["cars"][k] for k in ("questions 1 to 3", "questions 4 to 6"))
    june = json.loads((HERE / "posthoc_june_search.json").read_text())
    if x.r["all_units"]["size"]["share_result"] != "unresolved" and not x.madeup:
        raise SystemExit("REFUSED: the sentence on the share over all brands does not hold")
    own = json.loads((HERE / "posthoc_reliability.json").read_text())["this study"]["cars"]
    if not x.madeup and OWN(x, own["coefficient"]) <= .5:
        raise SystemExit("REFUSED: the sentence on the share at the makes' own reliability does not hold")
    return {"rel": num(own["coefficient"]), "sh_own": pct(OWN(x, own["coefficient"])), "sh_s70": pct(S70(x)), "june": num(june["rho"], (.8 ** .5,)), "q13": num(a["rho"]), "q13_ci": ci(a["ci95"], (0.0,)), "q46": num(b["rho"]), "q46_ci": ci(b["ci95"], (0.0,)),
            "ch5": num(q["chains"]["without question 4"]["rho"])}


def S70(x):
    return min(1.0, max(x.r["question_1_cars"]["ci95"][1], 0.0) ** 2 / (.72 * .70))


def OWN(x, rel):
    """The upper end of the share at another reliability of naming, with sales at the registered 0.80."""
    return min(1.0, max(x.r["question_1_cars"]["ci95"][1], 0.0) ** 2 / (rel * .80))


def nc(k, x, **kw):
    return NC[k].format(**{**x.v, **R, **after(x), **kw})


def source_line(x):
    return NC["source"] if x.nc else SOURCE_LINE


def chart_title(x):
    return NC["chart"] if x.nc else CHART_TITLE


def disclosures(x):
    return {**DISC, "AI use": NC["ai"]} if x.nc else DISC


# ------------------------------------------------------------- shared pieces
def flip(x, sales="sales"):
    """The flip point, for the same sentence as a pass (the registration asks for it there)."""
    f = x.flip
    if f is None or f > .8:
        return f"as long as {sales} measure size with a reliability of about 0.80 (the interval isn’t above zero at every higher value we tried)"
    return f"as long as {sales} measure size with a reliability of {x.v['flip']} or more" + (", the lowest value tried" if f <= .5 else "")


def lead(x):
    """First lines when something limits the result; empty otherwise."""
    out = []
    if x.exp1 or x.exp2:
        which = "both tests are" if x.exp1 and x.exp2 else "the first test is" if x.exp1 else "the second test is"
        out.append(f"Too few brands had complete data, so {which} exploratory and {'carry' if x.exp1 and x.exp2 else 'carries'} no registered verdict.")
    if x.differ:
        out.append(windows(x))
    return out


def windows(x):
    v = x.v
    if x.nc:
        return NC["windows"]
    if x.differ:
        return (f"The two search windows disagree. The test uses four weeks: {READS[x.q2]} ({v['p']}). Over a whole year of searches the figure is {v['w52']} "
                f"(95% interval {v['w52_ci']}), which reads: {READS[x.w52]}.")
    return f"Searches over a whole year give the same reading ({v['w52']}, 95% interval {v['w52_ci']})."


def parts(x, who="the corporate group that employs the author"):
    """The registered reading without 11 marked brands and the one declared in Entry 4, without a list of ties."""
    v = x.v
    if x.nc:
        return nc("parts", x, who=who)
    s = (f"Our locked plan also asks for the figure at equal sales without the 11 brands it marks for work with agencies of {who} (at least one had already left): {v['t11']} (95% interval {v['t11_ci']}, {v['t11_n']} brands). "
         f"Without 13, a list made before the scoring, it’s {v['t13']} ({v['t13_ci']}, {v['t13_n']} brands).")
    a, b = x.t11 != x.q2, x.t13 != x.q2
    if a or b:
        if a and b and x.t11 == x.t13:
            s += f" Both would read: {READS[x.t11]}, which differs from the result for all brands."
        else:
            s += "".join(f" The {n} would read: {READS[r]}, which differs from the result for all brands." for n, r, d in (("first", x.t11, a), ("second", x.t13, b)) if d)
        s += " Fewer brands give wider intervals, so that alone can do this."
    return s


# ------------------------------------------------------------- the report
KICKER = "BRIEF · DO AI ANSWERS SAY MORE THAN BRAND SIZE?"
LABEL = "AIAS™ v0.67 · December 2026"
STAND = ("Big brands sell more and get searched more. If AI simply names the big ones, a brand’s place in its answers only repeats its sales. "
         "We put that to the test with {n1} car makes and {nq} fast-food chains.")


def big(s):
    """The large figure of the front page takes five characters; the text and the table carry the longer one."""
    if len(s) <= 5:
        return s
    f = float(s.replace("\u2212", "-"))
    r = f"{f:.2f}"
    return "0.00" if float(r) == 0 else ("<" if f < float(r) else ">") + r if f > 0 else r.replace("-", "\u2212")


def numbers(x):
    v = x.v
    if x.nc:
        return [{"value": big(v["rho"]), "label": "Match of sales and being named, car makes", "source": f"95% interval {v['rho_ci']}"},
                {"value": big(v["all"]), "label": f"The same match, all {v['n2']} brands", "source": f"95% interval {v['all_ci']}"},
                {"value": big(v["ns"]), "label": f"Match of searches and sales, all {v['n2']} brands", "source": "Too close to tell one from the other"}]
    return [{"value": big(v["rho"]), "label": "Match of sales and being named, car makes", "source": f"95% interval {v['rho_ci']}"},
            {"value": big(v["p"]), "label": "Match of searches and being named, at equal sales", "source": "No 95% interval" if x.no_ci else f"95% interval {v['p_ci']}"},
            {"value": v["zero"], "label": f"Of the {v['n2']} brands were never named", "source": f"{v['zero_car']} car makes, {v['zero_qsr']} chains"}]


def under_chart(x):
    """The line under the front page's chart: how to read the figures, and what a figure alone would hide."""
    if x.nc:
        return nc("under", x)
    v, s = x.v, "In the figures at the top, 1 is the same order and 0 is no relation."
    if x.q2 in ("firm", "weak"):
        s += f" The second one is above zero {flip(x)}."
    if x.differ:
        s += f" With a whole year of searches it’s {v['w52']} ({v['w52_ci']})."
    return s


def q1(x):
    v, t = x.v, "This exploratory reading" if x.exp1 else "This test"
    f = f"({v['rho']}, 95% interval {v['rho_ci']}, {v['n1']} makes)"
    if x.q1 == "met":
        return f"<b>Car makes that sell more get named more.</b> {t} is met {f}. The bar was 0.40."
    if x.q1 == "between":
        why = "It reached 0.40, and the interval had to be above zero too." if x.r["question_1_cars"]["rho"] >= .4 else "It needed 0.40 to be met and less than 0.20 to fail."
        return f"<b>Do car makes that sell more get named more? No clear answer.</b> {t} landed between its bars {f}. {why}"
    if x.neg1:
        return f"<b>Car makes that sell more get named less.</b> {t} failed {f}. The bar was 0.40, and under 0.20 counts as failed."
    return f"<b>Selling more cars hardly goes with being named more.</b> {t} failed {f}. The bar was 0.40, and under 0.20 counts as failed."


def share(x):
    v = x.v
    more = nc("share", x) if x.nc else ""
    return (f"Sales would account for about {v['sh']} of the order in which AI names car makes, with an interval from {v['sh_lo']} to {v['sh_hi']}. "
            + {"size explains most of it": "By our rule, size explains most of it.", "size explains less than half": "By our rule, size explains less than half.",
               "unresolved": "That’s too wide to call."}[x.share] + more)


def q2(x):
    v, t = x.v, "exploratory reading" if x.exp2 else "test"
    f = f"({v['p']}, 95% interval {v['p_ci']}, {v['n2']} brands)"
    if x.nc:
        return nc("q2", x)
    if x.no_ci:
        return (f"<b>At equal sales, we can’t tell.</b> The {t} is inconclusive ({v['p']}, {v['n2']} brands). The correction for imprecise sales couldn’t be computed often enough to give an interval.")
    return {
        "firm": f"<b>At equal sales, brands with more searches get named more.</b> This {t} is passed with the firm grade {f}, {flip(x)} (1 is a perfect measure). Random error in the sales figures is unlikely to explain it.",
        "weak": f"<b>At equal sales, brands with more searches get named more, if sales are a good measure of size.</b> This {t} is passed without the firm grade {f}, {flip(x)} (1 is a perfect measure). Below that, size could explain it.",
        "ruled out": f"<b>At equal sales, {'more searches don’t go with being named more' if x.neg2 else 'searches say little about who gets named'}.</b> This {t} rules out a positive link of 0.20 or more {f}. Before we correct for imprecise sales, the figure is {v['u']} (95% interval {v['u_ci']}). The correction can push it too low when sales measure size well." + (" The whole corrected interval is below zero: here, the more searched brands were named less." if x.neg2 else ""),
        "inconclusive": f"<b>At equal sales, we can’t tell.</b> This {t} is inconclusive {f}. The interval includes zero, and it reaches 0.20 or more. That doesn’t show that size explains it all, and it doesn’t show the opposite."}[x.q2]


FAME = {
    "firm": "<b>Fame could still be behind it.</b> We didn’t measure fame. Before the scoring, we ran made-up AIs through the same test. Those that know only how famous a brand is got the firm grade in {loose_firm} to {loose_hi} of 1,000 tries when fame followed size loosely. One that follows only true size got it in up to {size62_firm} when sales were a poor measure of it. So even where the test is passed, fame may be all there is to it.",
    "weak": "<b>Fame could still be behind it, and so could size.</b> We didn’t measure fame. Before the scoring, we ran made-up AIs through the same test. Those that know only fame passed in {loose_lo} to {loose_hi} of 1,000 tries when fame followed size loosely. One that follows only true size passed in up to {size62} when sales were a poor measure of it.",
    "ruled out": "<b>This speaks against fame too, up to a point.</b> We didn’t measure fame. Before the scoring, we ran made-up AIs through the same test. Those that know only fame seldom gave this result ({fame_ruled} of 1,000 tries at most), unless fame was nearly the same thing as size.",
    "inconclusive": "<b>An open result says little about fame or size.</b> We didn’t measure fame. Before the scoring, we ran made-up AIs through the same test. Those that follow only size ended here in {size_open_lo} to {size_open_hi} of 1,000 tries, and those that know only fame in up to {fame_open}."}
KNOWN = ("<b>What was known.</b> AI names the brands that people search for more. An Italian study of 1,176 brands showed that before us, without a sales figure{note}. "
         "We add the sales of each brand and a rule that was public before the result. {end}")
KNOWN_END = {"firm": "What’s new is that the link is still there at equal sales.", "weak": "What’s new is that the link may still be there at equal sales.",
             "ruled out": "At equal sales we find little sign of that link, on a far smaller set.", "inconclusive": "Our set is far smaller, and it couldn’t settle what happens at equal sales."}
UNSETTLED = "Whether that link is still there at equal sales isn’t settled here."
FIRM = ("The rules, the brands and the code were public before the first search figure was requested. The AI answers were older, from November and early December, and some scores had been published, for 18 of the car makes and 21 of the chains, with rough figures for seven more chains. "
        "On the {new_n} brands never scored in a study before, the match at equal sales is {new} (95% interval {new_ci}). The main figure takes sales as a measure of size with a reliability of 0.80. Nobody has measured that value.")
DO1 = {"met": "Read your place in AI answers beside your sales rank. Among car makes the big sellers get named more, so a high count may only reflect size.",
       "between": "Ask the questions about your own category and count. The averages here don’t settle your case.",
       "failed": "Don’t assume that a high sales rank gets you named. Among car makes it hardly did."}
DO2 = {"firm": "Don’t buy search ads to get named by AI. Searches and naming go together here, and we don’t know which one moves the other.",
       "weak": "Treat the link with searches as a lead. It needs a second study with a better measure of size.",
       "ruled out": "Don’t count on more searches alone to get you named. Among brands that sell alike, we found little sign that they help.",
       "inconclusive": "Don’t claim that AI answers say more than your size does. Don’t claim the opposite either."}
CANT = ["It can’t show what makes AI name a brand, or that being named sells anything. Advertising and news move searches too, and so does fame.",
        "It covers two US markets, three AI models and a few weeks. The car questions didn’t mention the US, and half of them ask about heritage, wealth or status, which favors makes that sell few cars."]
TABLE_KICKER = "{n2} BRANDS BY US SALES"
TABLE_LEAD = "<b>A description, with no test in any row.</b> The first column of figures is the brand’s sales rank in its category. The second is the number of answers that name it, of 108 for a car make and 54 for a chain. A repeat could change many rows."
CHART_TITLE = "How often does AI name brands with more and fewer searches, at similar sales?"
CHART_SUB = "Average share of answers that name a brand. Each category is split in three by sales, and each third in two by searches"
CHART_NOTE = "Designed before the result; it isn’t one of the tests. Source: Third System™, AIAS™ v0.67, web search off."
OUT = ("The full lists hold 46 makes and 50 chains. Lincoln, Mini, Wingstop, Church’s Chicken and Krispy Krunchy Chicken left before any search figure was requested, because the rules gave them no usable search topic.{lost}")


def notes(x):
    return ["Six questions a category that name no brand, three times each, to Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon, web search off. Cars: November 11 and December 3, 2026 (108 answers). Chains: November 24, 2026 (54).",
            "Sales ranks: Automotive News Research &amp; Data Center (US vehicle sales, 2025) and QSR magazine’s QSR 50 (US systemwide sales, 2024). Searches: Google Trends, United States, November 8 to December 5, 2026.",
            "Monaco, Lenti and Pierri (2026), The popular get more popular, arXiv:2611.07614." + (NC["brandrank"] if x.nc else ""),
            "Tag v0.67-prereg-r1, December 22, 2026: github.com/thirdsystem-aias/aias. The runs with made-up AIs are in DEVIATIONS.md, Entry 5.",
            OUT.format(lost=" Lost later for want of search data: " + ", ".join(x.lost) + "." if x.lost else "")]


SOURCE_LINE = "Every number comes from the study’s result file, its locked plan or the runs written down before the scoring."
STATEMENT = "[AUTHOR STATEMENT OPEN: his own words on what he read and approved]"
DISC = {
    "Conflicts of interest": "The author is employed by a US consumer-electronics company. Other companies in its corporate group, including its ad agencies, work with many brands, and some may be in this study. Group companies also supply many car makers and have ties with the makers of the three AI models. The author’s employer had no role in this research. Third System sells brand diagnostics based on this measure, so it gains if the measure says more than size.",
    "What we left out": "Every other category we considered, mostly because no public table gives sales for nearly every brand under one definition. The five discontinued makes of our earlier car list and Fisker, because they have no row in the sales table.",
    "AI use": "Anthropic’s Claude (Claude Opus 5.6) wrote the plan, the code and this brief, with a text ready for every outcome before the scoring. Other Claude sessions reviewed the plan. One of the models tested is also a Claude model. No person checked the code. {statement}",
    "Independence": "Self-funded. No brand was contacted, sponsored the work or saw it before publication. Third System is independent of the School of Visual Arts."}


def report(x):
    v, mark = x.v, "\ue001"          # the builder puts the note's number at the mark
    found = [q1(x) + " " + share(x), q2(x)] + ([] if x.differ else [windows(x)]) + [parts(x)]
    stand = STAND.format(**v)
    if x.nc:
        return {"title": title(x), "standfirst": nc("stand", x), "numbers": numbers(x), "under": under_chart(x),
                "sections": [("What we found", [q1(x) + " " + share(x), nc("all", x), q2(x), windows(x) + " " + parts(x)]), ("Is it size, fame or something else?", [nc("fame", x), nc("known", x, note=mark)]),
                             ("How firm it is", [nc("firm", x)]), ("What to do", [DO1[x.q1], DO2[x.q2]]), ("What it can’t show", CANT)]}
    if x.exp1 or x.exp2:
        stand += " Too few had complete data for a verdict."
    if x.differ:
        stand += " Four weeks and a whole year of searches give different results."
    stand += " We didn’t measure fame, and it could be behind the result." if x.q2 in ("firm", "weak") else " We didn’t measure fame."      # Entry 5: fame in the first lines
    return {"title": title(x), "standfirst": stand, "numbers": numbers(x), "under": under_chart(x),
            "sections": [("What we found", lead(x) + found), ("Is it size, fame or something else?", [FAME[x.q2].format(**R), KNOWN.format(end=UNSETTLED if x.differ or x.exp2 else KNOWN_END[x.q2], note=mark)]),
                         ("How firm it is", [FIRM.format(**v)]), ("What to do", [DO1[x.q1], DO2["weak" if (x.differ or x.exp2) and x.q2 == "firm" else x.q2]]), ("What it can’t show", CANT)]}


# ------------------------------------------------------------- the site page (first person)
TOPIC = {"firm": "{n1} car makes and {nq} fast-food chains, compared at equal sales. I didn’t measure fame, and it may explain the link",
         "weak": "{n1} car makes and {nq} fast-food chains, compared at equal sales. Size or fame may still explain the link",
         "ruled out": "{n1} car makes and {nq} fast-food chains, compared at equal sales. A positive link of 0.20 or more is ruled out",
         "negative": "{n1} car makes and {nq} fast-food chains, compared at equal sales. A positive link of 0.20 or more is ruled out",
         "inconclusive": "{n1} car makes and {nq} fast-food chains, compared at equal sales. The answer is open",
         "differ": "{n1} car makes and {nq} fast-food chains. Four weeks of searches and a whole year give different results",
         "few": "{n1} car makes and {nq} fast-food chains. Too few had complete data, so this carries no registered verdict"}


def topic(x):
    if x.nc:
        return nc("topic", x)
    k = "few" if x.exp2 else "differ" if x.differ else headline(x)
    s = TOPIC[k].format(**x.v)
    return s.replace("so this carries no registered verdict", "and four weeks of searches and a whole year differ") if x.exp2 and x.differ else s


def found(x):
    """One line on the Studies list, 60 to 160 characters. A pass carries its flip point, and two windows that differ are both named."""
    v = x.v
    if x.nc:
        return nc("found", x)
    if x.exp2:
        more = f", or {v['w52']} with a year of searches" if x.differ else ""
        at = f" (sales reliable at {'0.80' if x.flip is None or x.flip > .8 else v['flip']})" if x.q2 in ("firm", "weak") else ""
        return f"Too few brands had data for a verdict. At equal sales, the match of searches and being named is {v['p']}{at}{more}."
    if x.differ:
        w = {"firm": "a firm pass", "weak": "a pass without the firm grade", "ruled out": "no link of +0.20 or more", "inconclusive": "no clear answer"}
        at = f" (sales reliable at {'0.80' if x.flip is None or x.flip > .8 else v['flip']})" if x.flip or x.q2 in ("firm", "weak") else ""
        return f"At equal sales, do searches go with being named? Four weeks: {w[x.q2]}{at}. A whole year: {w[x.w52]}."
    r = "about 0.80" if x.flip is None or x.flip > .8 else v["flip"] + " or better"
    return {"firm": f"At equal sales, more searched brands get named more ({v['p']}), if sales track size at {r}. It may just be fame.",
            "weak": f"At equal sales, more searched brands may get named more ({v['p']}), if sales track size at {r}. Size may explain it.",
            "ruled out": f"At equal sales, searches say little about which brands AI names ({v['p']}), and a positive link of 0.20 or more is ruled out." if not x.neg2 else
                         f"At equal sales, the more searched brands don’t get named more ({v['p']}), and a positive link of 0.20 or more is ruled out.",
            "inconclusive": f"At equal sales, I can’t tell whether searches go with being named ({v['p']}). That speaks neither for size nor against it."}[x.q2]


def short(x):
    """In short on the study page: 2 to 11 sentences, at most 258 words, no sentence over 45 words."""
    v = x.v
    s = ["Big brands sell more and get searched more.", "If AI simply names the big ones, a place in its answers says nothing that sales don’t.",
         f"I compared {v['n1']} car makes and {v['nq']} fast-food chains with their US sales and Google searches."]
    f = f"({v['rho']}, 95% interval {v['rho_ci']})"
    s.append({"met": f"Among car makes, the ones that sell more get named more {f}, so size had to be tested.",
              "between": f"Whether car makes that sell more get named more isn’t clear {f}.",
              "failed": f"Among car makes, selling more {'goes with being named less' if x.neg1 else 'hardly goes with being named more'} {f}."}[x.q1])
    g = f"({v['p']}, 95% interval {v['p_ci']})"
    if x.exp1 or x.exp2:
        s.append("Too few brands had complete data, so " + ("neither figure carries" if x.exp1 and x.exp2 else "the figure for cars doesn’t carry" if x.exp1 else "the next figure doesn’t carry") + " a registered verdict.")
    if x.nc:
        return " ".join(s + [f"Over all {v['n2']} brands, the bigger sellers got named more ({v['all']}, {v['all_ci']}), mostly among the chains, and for 21 of those the link was already public.",
                             f"Do searches add anything at equal sales? I can’t tell, because the brands that sell more are also searched more, almost in step ({v['ns']}).",
                             "The test at equal sales is inconclusive and has no figure, which I hadn’t foreseen.", "It speaks neither for nor against size, or fame, which I didn’t measure.",
                             NC["before"],
                             "It’s two US markets and a few weeks, and none of it shows that being named sells anything."])
    if x.no_ci:
        s.append(f"At equal sales I can’t tell whether searches matter: the figure is {v['p']}, and its interval couldn’t be computed.")
    else:
        s.append({"firm": f"At equal sales, the brands with more searches get named more {g}, {flip(x).replace('we tried', 'I tried')}, where 1 is perfect.",
                  "weak": f"At equal sales, the brands with more searches get named more {g}, {flip(x).replace('we tried', 'I tried')}, where 1 is perfect.",
                  "ruled out": f"At equal sales, {'more searches don’t go with being named more' if x.neg2 else 'searches say little about who gets named'} {g}, and I can rule out a positive link of 0.20 or more.",
                  "inconclusive": f"At equal sales, I can’t tell whether searches go with being named {g}."}[x.q2])
    if x.differ:
        s.append(f"With a whole year of searches in place of four weeks it reads differently: {READS[x.w52]} ({v['w52']}, 95% interval {v['w52_ci']}).")
    if x.t11 != x.q2:
        s.append(f"Without 11 brands that agencies of my employer’s corporate group have worked with, it would read: {READS[x.t11]} ({v['t11']}, {v['t11_ci']}).")
    s.append({"firm": f"I didn’t measure fame, and it could be the whole reason: made-up AIs that know only fame passed the same test in up to {R['loose_hi']} of 1,000 tries.",
              "weak": f"Fame could be the whole reason, and so could size: a made-up AI that follows only size passed in up to {R['size62']} of 1,000 tries when sales measured it badly.",
              "ruled out": f"That speaks against fame too, because made-up AIs that know only fame gave this result in at most {R['fame_ruled']} of 1,000 tries, unless fame was nearly the same as size.",
              "inconclusive": f"I didn’t measure fame, and a result like this says little: made-up AIs that follow only size ended here in {R['size_open_lo']} to {R['size_open_hi']} of 1,000 tries."}[x.q2])
    s.append("Others had shown that AI names the brands people search for; what I add is each brand’s sales.")
    s.append("It’s two US markets and a few weeks, and none of it shows that being named sells anything.")
    return " ".join(s)


V1 = {"met": "MET", "between": "BETWEEN THE BARS", "failed": "FAILED"}
V2 = {"firm": "PASSED, FIRM GRADE", "weak": "CONDITIONAL PASS", "ruled out": "RULED OUT AT 0.20", "inconclusive": "INCONCLUSIVE"}
IN_REPORT = "The full paper is still being finished, so it isn’t here yet. The report has the findings and the disclosures."


def site(x, report_sha="[REPORT HASH]", pages=3):
    v = x.v
    n2 = f"Over a whole year of searches: {v['w52']} ({v['w52_ci']}), which reads {'the same' if not x.differ else READS[x.w52]}. Before the correction: {v['u']} ({v['u_ci']})."
    val2 = f"{v['p']} (interval not computable), {v['n2']} brands" if x.no_ci else f"{v['p']} (95% interval {v['p_ci']}), {v['n2']} brands"
    if x.nc:
        n2 = f"The correction can’t be computed: searches and sales match at {v['ns']}. Over a whole year of searches there’s no value either. Before the correction: {v['u']} ({v['u_ci']}), without a verdict."
        val2 = f"No value, {v['n2']} brands"
    if x.q2 in ("firm", "weak"):
        val2 += f", {flip(x).replace('we tried', 'I tried')}"
    rows = [{"id": "1", "name": "Naming goes with sales", "role": "First test, car makes", "ask": "Do car makes that sell more in the US come up more?",
             "value": f"{v['rho']} (95% interval {v['rho_ci']}), {v['n1']} makes", "bar": "Met at 0.40 or more with an interval above 0. Failed below 0.20.",
             "verdict": "EXPLORATORY" if x.exp1 else V1[x.q1], "note": share(x).replace("By our rule", "By my rule").replace("our plan", "my plan").replace("<b>", "").replace("</b>", "")},
            {"id": "2", "name": "Naming goes with searches at equal sales", "role": "Second test, all brands", "ask": "Among brands with similar sales, do the ones with more Google searches come up more?",
             "value": val2, "bar": "Passed if the whole interval is above 0 when sales measure size with a reliability of 0.80, and firm if it also is at 0.70. A positive link of 0.20 or more is ruled out if the whole interval is below 0.20.",
             "verdict": "EXPLORATORY" if x.exp2 else V2[x.q2], "note": n2}]
    gate = (parts(x, "my employer’s corporate group").replace("Our locked plan", "My locked plan") + " The answers existed before the plan, and some scores were public, for 18 of the makes and 21 of the chains. "
            "Separate Claude sessions checked the plan and the code, and no person did.")
    result = {"tableTitle": "Two tests", "tableIntro": "The brands, the rules and the code were public before the first search figure was requested. The second test is the one that can tell size apart.",
              "tableCaption": "Six questions a category that name no brand, three runs, three models, web search off. Cars: 11 November and 3 December 2026. Chains: 24 November 2026. Sales are ranks in Automotive News (2025) and the QSR 50 (2024). Searches are from Google Trends, 8 November to 5 December 2026.",
              "columns": ["Test", "Result and verdict"], "rows": rows, "gate": gate, "ruleTitle": "The author’s statement and interests", "ruleNote": "December 24, 2026. The interests are in the words of the report.",
              "rule": ["The author’s statement: " + STATEMENT, IN_REPORT, DISC["Conflicts of interest"], DISC["Independence"]],
              "records": [{"label": "Registration on GitHub", "href": "https://github.com/thirdsystem-aias/aias/blob/v0.67-prereg-r1/osf/v67/prereg/PRE_REGISTRATION_v0_67.md", "note": "22 December 2026"},
                          {"label": "Data on OSF", "href": "https://osf.io/ec6wh/files/osfstorage", "note": "Folder v67"}],
              "source": f"Source: Third System, AIAS™ v0.67, pre-registration tag v0.67-prereg-r1, scored once (results file SHA-256 {x.sha['results']}). Registration, search figures and results: osf.io/ec6wh, folder v67. Report TS-BR-v0.67-r1, SHA-256 {report_sha}.",
              "models": ["Claude Fable 5.2", "GPT-6 Astra", "Gemini 4 Argon"], "paperPending": True}
    ind = ["Cars", "Fast food"]
    lab = lambda g: f"{g['sales']}, {g['searches']}"      # noqa: E731
    from values_v0_67 import pct
    rounded = lambda m: "under 1%" if 0 < m < .01 else pct(m)      # noqa: E731
    fig = {"id": "size", "title": CHART_TITLE, "sub": CHART_SUB + ".",
           "rows": [{"label": lab(g), "w": round(100 * g["mean"], 2), "text": rounded(g["mean"]), "strong": g["searches"] == "more searches"} for g in x.groups if g["brands"]],
           "note": "Designed before the result; it isn’t one of the tests, and it doesn’t say why.",
           "table": {"title": "The figures with their ranges", "head": ["Match", "Figure", "95% interval"],
                     "rows": [["Naming and sales, car makes", v["rho"], v["rho_ci"]], ["Naming and searches at equal sales", v["p"], "not computable" if x.no_ci else v["p_ci"]],
                              ["With a year of searches", v["w52"], v["w52_ci"]], ["Brands never scored before", v["new"], v["new_ci"]]],
                     "more": None, "note": "1 is the same order and 0 is no relation. Only the first two are tests."}}
    if x.nc:
        fig.update(title=NC["chart"], note=NC["fig_note"])
        fig["table"]["rows"] = [fig["table"]["rows"][0], ["Naming and searches at equal sales", "no value", "not computable"], [f"Naming and sales, all {v['n2']} brands", v["all"], v["all_ci"]],
                                ["Naming and sales, chains", v["ch"], v["ch_ci"]], [f"Searches and sales, all {v['n2']} brands", v["ns"], "not given"]]
        result["tableIntro"] = result["tableIntro"].replace("The second test is the one that can tell size apart.", "The second test was meant to tell searches apart from size, and with this data it can’t.").replace("before the first search figure was requested", "before the first search figure for this study was requested")
        result["gate"] = result["gate"].replace("We had also announced it", "I had also announced it") + nc("gate", x)
    data = {"id": "v0.67", "date": "Dec 2026", "type": "Validity", "title": title(x).replace("we count", "I count"), "topic": topic(x), "report": "files/reports/TS-BR-v0.67-r1.pdf", "reportPages": pages,
            "found": found(x), "short": short(x), "ind": ind}
    return {"note": "Written by papers/v0_67/fill_v0_67.py. The report is public and the paper isn’t: no paper link.", "made_up": x.madeup, "outcome": [x.q1, x.share, x.q2], "data": data,
            "plain": {"found": found(x), "short": short(x), "ind": ind}, "result": result, "figure": fig,
            "ledger": {"id": "v0.67", "sha256": x.sha["results"], "tests": [{"name": "Q1_Size", "verdict": "EXPLORATORY" if x.exp1 else x.r["question_1_cars"]["result"]}, {"name": "Q2_Beyond_Size", "verdict": "EXPLORATORY" if x.exp2 else x.r["question_2_all"]["result"]}]}}
