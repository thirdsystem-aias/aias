"""The paper's text for every ending of v1.45, written on December 25, 2026, before v0.80, whose answers are the test, had an answer. Academic register.

blocks(res) picks the blocks that fit the scorer's file, so nobody chooses words after seeing numbers. {{key}} is a printed value of values_v1_45.py.
C, F and U stand for confirmed, falsified and undetermined, X for a study with fewer than 14 categories, N for a v0.80 without a result. The sentences fixed in section 5
of the registration come from the registration itself (res.reg) and stand in quotation marks."""

QUOTE = "In the words fixed before the collection: \"{0}\""
NUMBER = "The number of the test is {{gain}} of one writer's squared miss, with a 95% interval of {{gain_ci}}"
POINTS = "In points, 12 questions by one writer missed by {{one}}, 12 mixed ones by {{mix12}}, and 24 by one writer would miss by {{one24}}, by calculation."

ABSTRACT = {
    "C": "The test is confirmed. " + NUMBER + ", so on average over the categories the 12 mixed questions missed less than 24 by one writer would, by calculation. " + POINTS + " {{>a_against}}",
    "F": "The test is falsified. " + NUMBER + ", so on average over the categories the 12 mixed questions missed more than 24 by one writer would, by calculation. " + POINTS + " {{>a_against}}",
    "U": "The result is undetermined. " + NUMBER + ", which includes the bar of zero. " + POINTS,
    "X": "The result is undetermined, because only {{n}} of the 16 categories have enough answers and the rule asks for 14. No figure on the question is interpreted.",
    "N": "The study has no result, because v0.80, whose answers were to be its test, has none.",
}
A_SAME = "With the same number of questions the difference in favor of the mix is {{same}} of one writer's squared miss ({{same_ci}}), a figure that carries no verdict. It depends on one set: without the Claude set it is {{no_claude}} ({{no_claude_ci}})."

# ---------------------------------------------------------------- 3 results
WHO = "The test uses {{n_of}} categories and {{brands}} brands, counted once in each category."
MAIN = {
    "C": "The test is confirmed. " + NUMBER + ". The whole interval is above zero.",
    "F": "The test is falsified. " + NUMBER + ". The whole interval is below zero.",
    "U": "The result is undetermined. " + NUMBER + ". The interval includes zero, the value at which 12 mixed questions are worth exactly 24 by one writer.",
}
AGAINST = "These misses are pooled over all categories, so categories with large misses weigh more in them. They lean the other way from the verdict, which gives each category the same weight."
LEVEL = "To two decimals the last two are the same."
SPREAD = "The number is above zero in {{n_for}} categories. It is largest for {{top}} ({{top_gain}}) and smallest for {{bottom}} ({{bottom_gain}}). No category is a test by itself."
SAME = "**The same number of questions.** With 12 questions each way, the difference in favor of the mix is {{same}} of one writer's squared miss ({{same_ci}}). {{>same_read}}"
SAME_READ = {
    "above": "The whole interval is above zero, so in these answers the mix missed less at no extra calls. This depends on one set of questions. Without the Claude set the difference is {{no_claude}} ({{no_claude_ci}}), and nothing of it is left.",
    "zero": "The interval includes zero, so these answers do not show whether the mix missed less or more.",
    "below": "The whole interval is below zero, so in these answers the mix missed more. In made-up answers whose writers do not differ, this number is a little under zero too.",
}
HALF = "**Half the questions.** For six mixed questions against 12 by one writer the difference in favor of the mix is {{half}} of one writer's squared miss ({{half_ci}}). {{>half_read}}"
HALF_READ = {
    "above": "The whole interval is above zero, so the six mixed questions missed less.",
    "zero": "The interval includes zero.",
    "below": "The whole interval is below zero, so the six mixed questions missed more.",
}
NO_MORE = "Both figures hang on the same ratio as the test, carry no verdict and are no further evidence."
CLOSEST = "The closest single writer, picked after the fact for each set left out, missed by {{closest}} points. Nobody knows beforehand who that is."
SIDES = {
    True: "The interval keeps its side of zero in all {{n_sides}} variations.",
    False: "The interval lies on another side of zero, or includes it where the main one does not, in {{n_else}} of the {{n_sides}} variations: {{elsewhere}}. These figures carry no verdict.",
}
SIDES_U = {True: "The interval includes zero in all {{n_sides}} variations as well.", False: "The interval leaves zero on one side in {{n_else}} of the {{n_sides}} variations. Above it: {{up}}. Below it: {{down}}. These figures carry no verdict and do not settle the test."}
STYLE = "The style, the variance between writers as a share of p(1 − p), is {{style}} here. The variance between questions on the same scale is {{kappa}}. For the pair of sets that shares a maker, the grid and the Claude set, the style is {{style_own}}. For the five other pairs it runs from {{style_rest}}."
NEGATIVE = {"all": "A style below zero is an estimate that chance has pushed under its floor, and the table counts it as zero.", "pair": "A style below zero is an estimate that chance has pushed under its floor."}
NO_FIGURE = "No figure can be worked out {{no_figure}}."
GAP = "By the formula of the registration and with these two figures, two brands near one half are level unless they are {{gap_12_1}} points apart with 12 questions by one writer, {{gap_24_1}} with 24 by one, and {{gap_12_3}} with 12 by three. This is a calculation and no test."
FEW = "The rule asks for at least 14 categories, and {{n}} have enough answers. The result is therefore undetermined, whatever the figures are. The scorer also works out figures from the categories that are left. They are in the public file of results, and this paper does not interpret them."
FEW_TABLE = {True: "The table by category in the appendix is a description of those that are left.", False: "No category is left, so there is no table by category to print."}
NONE = "v0.80 has no result, for the reasons in its own log. The registration had fixed this case: \"{0}\" No answer was read for this study, and no figure exists."

# ---------------------------------------------------------------- 4 discussion
D1 = {
    "C": "On average over these categories the leaning of a single writer, with that writer's kind of question, was large enough beside the chance in the questions for a mix to be worth more than twice the calls. The gain has a ceiling. The set left out has a leaning of its own that no recipe can foretell, so even writers who differ without limit would let the mix cut the miss in points by 18% at most, against as many questions by one writer.",
    "F": "On average over these categories the leaning of a single writer, with that writer's kind of question, was too small beside the chance in the questions for a mix to be worth twice the calls. The bar asks more than a user of a mix needs, because at the same number of questions a mix costs no extra calls. The result therefore does not say that a mix is useless. {{>d_same}}",
    "U": "The study cannot say which of the two ways of spending effort steadies a share more. The bar asks more than a user of a mix needs, because at the same number of questions a mix costs no extra calls. The open result is no evidence that the two are equal, and none that a mix is worth more. The gain at the same number of questions is no ground to stand on alone, because it comes from the one set whose questions differ most from the others.",
    "X": "The study leaves its question where it was. The categories that are left may differ from those that dropped out, and the rule against reading them was fixed in advance.",
    "N": "The study leaves its question where it was. The tuning of Section 2.1 remains, and it tests nothing.",
}
D_SAME = {
    "above": "At equal cost the mix missed less here, by the figure without a verdict in Section 3.2.",
    "zero": "At equal cost the figure without a verdict in Section 3.2 does not show a difference in either direction.",
    "below": "At equal cost the mix also missed more here, by the figure without a verdict in Section 3.2.",
}
CANT = "The registration names what the design cannot separate: \"{0}\""
TOLD = {
    "C": "The registration also fixed what a client is told: \"{0}\" This paper gives no other advice.",
    "F": "The registration also fixed what a client is told: \"{0}\" This paper gives no other advice.",
    "U": "The registration also fixed what a client is told: \"{0}\"",
    "X": "The registration also fixed what a client is told: \"{0}\"",
    "N": "",
}


def blocks(res):
    from values_v1_45 import HALF as H, SAME as S, side
    h, reg = res.h, res.reg
    b = {"a_result": ABSTRACT[h], "a_against": AGAINST if res.against else "", "a_same": A_SAME if h in "CFU" else "", "fixed": QUOTE.format(reg["U" if h == "X" else h]), "d1": D1[h], "d_same": "", "cant": CANT.format(reg["OTHER"]),
         "told": TOLD[h].format(reg["DO:" + ("U" if h == "X" else h)]), "limit": reg["LIMIT"][0].lower() + reg["LIMIT"][1:], "declared": reg["DECLARED"], "false_yes": reg["GROUP_FALSE_YES"], "shared": reg["GROUP_SHARED"]}
    if h == "N":
        return {**b, "none": NONE.format(reg["N"])}
    if h == "X":
        return {**b, "few": FEW, "few_table": FEW_TABLE[bool(res.rows)]}
    s, half = (side(res.v[k]["low"], res.v[k]["high"]) for k in (S, H))
    calm = not res.elsewhere
    return {**b, "who": WHO, "main": MAIN[h], "points": POINTS, "level": LEVEL if res.level else "", "against": AGAINST if res.against else "", "spread": SPREAD, "same": SAME, "same_read": SAME_READ[s], "half": HALF, "half_read": HALF_READ[half],
            "no_more": NO_MORE, "closest": CLOSEST, "sides": (SIDES_U if h == "U" else SIDES)[calm] + (" " + NO_FIGURE if res.no_figure else ""),
            "style": STYLE + (" " + NEGATIVE["all"] if res.v["style"] < 0 else " " + NEGATIVE["pair"] if min(res.v["style by pair of sets"].values()) < 0 else ""), "gap": GAP, "d_same": D_SAME[s]}
