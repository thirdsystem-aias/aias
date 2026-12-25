"""The paper's text for every ending of v1.46, written on December 25, 2026, before the study was scored. Academic register.

blocks(res) picks the blocks that fit the scorer's file, so nobody chooses words after seeing numbers. {{key}} is a printed value of values_v1_46.py.
C, F and U stand for confirmed, falsified and undetermined, X for a study with fewer than six categories. The sentences fixed in section 7 of the registration come from
the registration itself (res.reg) and stand in quotation marks."""

QUOTE = "In the words of the registration: \"{0}\""
FIGURE = "The move of the share of mentions divided by that of the plain share is {{ratio}}, with a 95% interval of {{ci}}"
PAIRS = {True: "The share of mentions tells apart {{sep_mentions}} of the pairs of brands and the plain share {{sep_share}}, a loss of {{loss}} points against the three allowed.",
         False: "The share of mentions tells apart {{sep_mentions}} of the pairs of brands and the plain share {{sep_share}}. The rule allows a loss of three points."}

ABSTRACT = {
    "C": "The test is confirmed. " + FIGURE + ", and the bar was 0.90. This says nothing on who wrote the questions, and it leaves the order of brands inside one set as it was. By the registration the share of mentions is never printed without the plain share.",
    "F": "The test is falsified. " + FIGURE + ", so a gain of 10% is ruled out.",
    "U": "The result is undetermined. " + FIGURE + ", and the bar was 0.90. {{>a_why}} {{>why_less}}",
    "X": "The result is undetermined, because only {{n}} of the eight categories have enough brands and the rule asks for six. No figure on the question is interpreted.",
}

A_WHY = {"open": "The interval includes 1, the value at which the two move alike.", "short": "A gain of 10% is neither shown nor ruled out.", "pairs": "The share of mentions tells apart too few pairs of brands, and the rule asks for both."}

# ---------------------------------------------------------------- 3 results
MAIN = {
    "C": "The test uses {{n_of}} categories, and it is confirmed. " + FIGURE + ". The figure reaches the bar of 0.90, and the whole interval is below 1.",
    "F": "The test uses {{n_of}} categories, and it is falsified. " + FIGURE + ". The whole interval is above 0.90.",
    "U": "The test uses {{n_of}} categories, and its result is undetermined. " + FIGURE + ". {{>why}} {{>why_less}}",
}
WHY = {
    "open": "The figure reaches the bar of 0.90, and the interval includes 1, the value at which the two counts move alike.",
    "short": "The figure misses the bar of 0.90, and the interval includes it. A gain of 10% is neither shown nor ruled out.",
    "pairs": "The figure reaches the bar of 0.90 and the whole interval is below 1. The share of mentions, however, tells apart too few pairs of brands, and the rule asks for both.",
}
WHY_LESS = "The whole interval is below 1, so the share of mentions does move a little less."
ALSO_PAIRS = "The share of mentions also tells apart too few pairs of brands."
SMALL = {"less": "The whole interval is also below 1. The share of mentions therefore moves a little less than the plain share, by under 10%.", "more": "The whole interval is also above 1. The share of mentions therefore moves more than the plain share.", "": ""}
SPREAD = "The share of mentions moves less in {{n_less}} categories, and at least 10% less in {{n_bar}}. The figure is lowest for {{top}} ({{top_ratio}}) and highest for {{bottom}} ({{bottom_ratio}}). No category is a test by itself."
MOVES = "By the geometric mean over the categories, the plain share moves by {{move_share}} of the spread between brands, and the share of mentions by {{move_mentions}}."
LISTED = "**Where a gain can come from.** The two sets differ by two standard errors or more in the number of listed brands an answer names in {{n_apart}} categories. {{>listed_read}}"
LISTED_READ = {
    "none": "Chance between questions is therefore enough to explain any gain, and more questions would be a cure too.",
    "some": "In the others, chance between questions is enough to explain a gain. Nothing here says that the writer of the questions is the cause.",
    "all": "In these, one set brings up more listed brands than the other. Nothing here says that the writer of the questions is the cause.",
}
WITHIN = "**The way that ran level.** In the choice, the share within each answer ran level with the share of mentions. Here its figure against the plain share is {{within}} ({{within_ci}}). {{>within_read}} {{>within_pairs}} It carries no verdict."
WITHIN_READ = {
    "better": "It did better than the share of mentions on movement.",
    "level": "The two are again within 5% of each other, which the rule of the choice counts as level.",
    "level, lower": "It moved slightly less than the share of mentions. The two are within 5% of each other, which the rule of the choice counts as level.",
    "worse": "It did not do better than the share of mentions on movement.",
}
WITHIN_PAIRS = {True: "It tells apart {{within_sep}} of the pairs, over three points fewer than the plain share with {{sep_share}}, and the rule of the choice would drop it.", False: "It tells apart {{within_sep}} of the pairs, and the plain share {{sep_share}}."}
SEVEN = {
    "mentions": "In the six services, the rule of the choice would again pick the share of mentions among all seven ways.",
    "share": "In the six services, the rule of the choice would keep the plain share among all seven ways.",
    "other": "In the six services, the rule of the choice would pick another way among all seven, the {{winner}}. This was seen after the choice and is no test of it.",
}
SIDES = {
    True: "The figure stays on the same side of 0.90 in all {{n_sides}} variations.",
    False: "The figure lies on the other side of 0.90 in {{n_else}} of the {{n_sides}} variations: {{elsewhere}}. These figures carry no verdict.",
}
NAMED = "One row differs from the registration, which asks for every brand named at least once. The scorer took all {{listed}} brands on the lists, and {{never}} of them were in no answer. Without those the figure is {{named}}. This was found and worked out after the score."
NO_FIGURE = "No figure can be worked out {{no_figure}}."
FEW = "The rule asks for at least six categories, and {{n}} have five brands or more that reach 5%. The result is therefore undetermined, whatever the figures are. The scorer also works out figures from the categories that are left. They are in the public file of results, and this paper does not interpret them."

# ---------------------------------------------------------------- 4 discussion
D1 = {
    "C": "To hold a brand's number from one set of questions against a number from another, the share of mentions is the steadier of the two counts in these answers. That is the only use the result supports. The count cannot change the order of brands inside one set, because it divides every brand by the same number.",
    "F": "The choice on five categories gave the share of mentions a figure of 0.74 against the plain share, and that gain did not carry over to these categories. {{>d_small}} A rule that picks the best of seven ways on one set of data will often look better there than elsewhere, which is why the test was done on other categories.",
    "U": "The answers meet neither the rule for a yes nor the rule for a no. The registered consequence is to keep the plain share.",
    "X": "The study leaves its question where it was. The categories that are left may differ from those that dropped out, and the rule against reading them was fixed in advance.",
}
D_SMALL = {"less": "A gain of under 10% remains, which the registration had judged too small for a second number in a report.", "more": "Here the count moved more than the plain share.", "": ""}


def why(res):
    return "short" if res.m["ratio"] > .90 else "open" if res.m["high"] >= 1 else "pairs"


def less_u(res):
    """Undetermined because the bar is missed, although the whole interval is below 1."""
    return res.h == "U" and why(res) == "short" and res.m["high"] < 1


def small(res):
    return "less" if res.m["high"] < 1 else "more" if res.m["low"] > 1 else ""


def blocks(res):
    h, reg = res.h, res.reg
    b = {"a_result": ABSTRACT[h], "fixed": QUOTE.format(reg["U" if h == "X" else h]), "d1": D1[h], "d_small": "", "a_why": A_WHY[why(res)] if h == "U" else "", "why_less": WHY_LESS if h == "U" and less_u(res) else "", "declared": reg["DECLARED"], "example": reg["EXAMPLE"], "hides": "\n".join("| " + " | ".join(r) + " |" for r in reg["HIDES"]), "alone": reg["ALONE"],
         "false_yes": reg["GROUP_FALSE_YES"], "shared": reg["GROUP_SHARED"]}
    if h == "X":
        return {**b, "few": FEW}
    return {**b, "main": MAIN[h], "why": WHY[why(res)] if h == "U" else "", "small": SMALL[small(res)] if h == "F" else "", "pairs": PAIRS[res.fewer], "also_pairs": ALSO_PAIRS if h == "U" and why(res) != "pairs" and res.fewer else "", "spread": SPREAD, "moves": MOVES,
            "listed": LISTED, "listed_read": LISTED_READ["none" if not res.n_apart else "all" if res.n_apart == res.n else "some"], "within": WITHIN, "within_read": WITHIN_READ[res.within + (", lower" if res.within == "level" and res.within_lower else "")], "within_pairs": WITHIN_PAIRS[res.within_fewer],
            "seven": "" if not res.winner else SEVEN.get(res.winner, SEVEN["other"]), "sides": SIDES[not res.elsewhere] + (" " + NO_FIGURE if res.no_figure else "") + (" " + NAMED if res.has_named else ""), "d_small": D_SMALL[small(res)] if h == "F" else ""}
