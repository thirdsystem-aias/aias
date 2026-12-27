"""The paper's text for every ending of v1.47, written on December 25, 2026, before any answer of the test existed. Academic register.

blocks(res) picks the blocks that fit the scorer's file, so nobody chooses words after seeing numbers. {{key}} is a printed value of values_v1_47.py. C, F and U stand for
confirmed, falsified and undetermined, T for undetermined because too few categories counted, N for no result. The sentences of section 7 of the registration come from the
registration itself (res.reg) and stand in quotation marks."""
from kit_v1_47 import esc

FIGURES = "On the other writers' price questions the figure for the same price misses a brand's share by {{miss_same_kind}} points on average, and the brand's average over all questions by {{miss_average}}. The cut in the miss is {{cut}} (95% interval {{cut_ci}}), against a bar of 10% fixed in advance."
ABSTRACT = {
    "C": "The test is confirmed. " + FIGURES,
    "F": "The test is falsified. " + FIGURES + " This is a result about which figure to use, and it does not show that price does nothing.",
    "U": "The result is undetermined. " + FIGURES,
    "T": "The result is undetermined, because only {{n_cat}} categories could be counted and the rule asks for 12. No figure is interpreted.",
    "N": "There is no result. The study that supplies the answers had {{n_usable}} usable categories, fewer than the 14 it needs, and by a rule fixed in advance the test does not move to older answers.",
}
A_ROUGH = "The margin that would have held 90% of brands is {{needed}} points either way, too rough for a figure on one brand."
NEEDED = {True: "A margin of {{needed}} points either way would have held 90% of the judged brands and price groups. That is over 20 points, so the figure is too rough for one brand.",
          False: "A margin of {{needed}} points either way would have held 90% of the judged brands and price groups, which is not over the 20 points named in the registration."}

# ---------------------------------------------------------------- 3
COUNTED = "The first answer was asked for on {{first_call}}. The study that supplies the answers could use {{n_usable}} of its 16 categories, and {{n_cat}} of these have at least one price group here. Low price counts in {{c_low}} categories with {{q_low}} questions, and ready to pay more in {{c_more}} with {{q_more}}. In all, {{n_brands}} brands are judged."
COUNTED_T = "The first answer was asked for on {{first_call}}. The study that supplies the answers could use {{n_usable}} of its 16 categories. Only {{n_cat}} of these have enough answered questions of our own and a price group of three questions or more. The registration asks for 12, so all three labels are undetermined, whatever the figures are."
COUNTED_N = "The first answer was asked for on {{first_call}}. The study that supplies the answers could use {{n_usable}} of its 16 categories. With fewer than 14 it has no result of its own. The registration of the present study says that it then has none either, and that the test does not move to older answers."
MAIN = "The figure for the same price misses by {{miss_same_kind}} points on average, the brand's average by {{miss_average}} and one figure for all brands of a category by {{miss_category}}. Against the brand's average the cut is {{cut}} (95% interval {{cut_ci}}), and the bar is 10%. Against the one figure for all brands it is {{cut_all}} ({{cut_all_ci}}), and the bar is zero. {{>label}}"
LABEL = {"C": "Both intervals lie above their bars, so the test is confirmed.",
         "F low": "The first interval lies wholly under its bar, so the test is falsified.",
         "F all": "The second interval lies wholly under zero, so the test is falsified: the figure for the same price does worse than one figure for all brands.",
         "U bar": "The first interval includes its bar, so the label is undetermined.",
         "U all": "The first interval lies above its bar. The second includes zero, so the figure is not shown to beat one figure for all brands, and the label is undetermined."}
WORSE = "The whole first interval is under zero. The plain average over all questions was the better guide here."
NEGATIVE = "A cut under zero means that the figure misses by more than its rival."
FIXED = "In the words fixed before the first answer: \"{0}\""
BETTER = "The figure for the same price has the smaller miss in {{n_better}} of the {{n_cat}} categories."

SECOND = {
    True: "The model uses all 24 questions and six things that a question can ask for. It misses by {{miss_model}} points. Its cut against the figure for the same price is {{cut_model}} ({{cut_model_ci}}), and the label is {{>second_label}}. {{>second_says}} {{>second_plain}}",
    False: "The registration reads this test only if the first one is confirmed, because a model can beat the figure for the same price and still be worse than the brand's average. It is therefore printed and not read: the model misses by {{miss_model}} points, its cut against the figure for the same price is {{cut_model}} ({{cut_model_ci}}), and the label is {{>second_label}}. Against the brand's average the model's cut is {{cut_model_avg}} ({{cut_model_avg_ci}}), a figure without a label.",
}
# in the registered words on the model, "the plain average" is the figure for the same price; a reader would take it for the brand's average
PLAIN = "The plain average in these words is the figure for the same price."
MARGIN = "The margin was fixed on older answers and is meant to hold 90% of brands. Its half width is {{half}} points for the middle brand. It holds {{inside}} of the judged brands and price groups on average over categories ({{inside_ci}}), and the bar is 80%. {{>margin_says}}"
MARGIN_SAYS = {"CONFIRMED": "The margin held.", "FALSIFIED": "The margin did not hold.", "UNDETERMINED": "Whether the margin holds cannot be told."}
NEITHER = "On the others' questions that ask for neither price, the average of our own questions on a middle price misses by {{none_same}} points and the brand's average by {{none_average}}. The registration did not expect a gain there."
SIDE_CARE = "None of these rows is a test. Their labels were not worked out, so that no row can stand in for the main result. A row with fewer than 12 categories has no cut."

# ---------------------------------------------------------------- 4
D1 = {
    "C": "Questions about a price are answered with partly other brands than our questions taken together, and the difference carries over from our wording to that of two other makers' models. A brand's average over all questions hides it. The study cannot say why a brand goes up when money is tight. A model may know prices, or may only have read that a brand is cheap.",
    "F": "Five questions on a low price and four of a buyer ready to pay more make a rough figure. The average over 24 questions is steadier, and what the split gains here, if it gains anything, is under the tenth that would pay for a second figure. This is no evidence that price leaves these models unmoved. In the made-up studies of the registration the test is falsified in all or nearly all cases as well if price counts a third as much in other people's words, or if only one model of three follows it.",
    "F all": "The figure for the same price does worse here than giving every brand of a category the same share, so it is of no use as a second figure. This is no evidence that price leaves these models unmoved, because four or five questions make a rough figure.",
    "U": "The study leaves open whether a figure for the same price is worth a second number. In the made-up studies of the registration this ending is the usual one if price moves brands half as much as in the older answers, or only in half of the categories.",
    "T": "The question stays open. A new collection with the same questions would be a new study with its own registration.",
    "N": "The question stays open. The older answers of the program were used to choose the figure, so they cannot test it. A new collection would be a new study with its own registration.",
}
D2 = {"C": "The registration fixed what this means for a brand's report: \"{C}\"", "F": "The registration fixed what this means for a brand's report: \"{NO}\"", "U": "The registration fixed what this means for a brand's report: \"{NO}\"",
      "T": "The registration fixed what this means for a brand's report: \"{NO}\"", "N": "Shares by price are therefore not offered on the strength of this study."}
D3 = "\"{0}\""


def kind(res):
    """Which rule gave the label"""
    if res.h == "C":
        return "C"
    a, k = (res.v["cut_against"][x] for x in ("same_kind, against average", "same_kind, against category"))
    if res.h == "F":
        return "F low" if a["high"] < .10 else "F all"
    return "U bar" if a["low"] <= .10 else "U all"


def blocks(res):
    h, reg = res.h, {k: esc(x) for k, x in res.reg.items()}
    b = {"a_result": ABSTRACT[h], "a_rough": "", "counted": {"T": COUNTED_T, "N": COUNTED_N}.get(h, COUNTED), "fixed": FIXED.format(reg[h]), "d1": D1["F all" if h == "F" and kind(res) == "F all" else h], "d2": D2[h].replace("{C}", reg["CLIENT C"]).replace("{NO}", reg["CLIENT NO"]), "d3": D3.format(reg["NO MIX"])}
    if h in "TN":
        return b
    v = res.v
    low = min(v["cut_against"][k]["value"] for k in ("same_kind, against average", "same_kind, against category"))
    return {**b, "a_rough": A_ROUGH if res.rough else "", "main": MAIN, "label": LABEL[kind(res)] + (" " + NEGATIVE if low < 0 else ""), "worse": WORSE if v["cut_against"]["same_kind, against average"]["high"] < 0 else "", "better": BETTER,
            "second": SECOND[h == "C"], "second_label": v["H_Model_Adds"].lower(), "second_says": FIXED.format(reg["second:" + v["H_Model_Adds"]]), "second_plain": PLAIN if v["H_Model_Adds"] != "CONFIRMED" else "", "margin": MARGIN, "margin_says": MARGIN_SAYS[v["H_Margin"]], "needed_says": NEEDED[res.rough],
            "neither": NEITHER if res.neither else "", "side_care": SIDE_CARE}
