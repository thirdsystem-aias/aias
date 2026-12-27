"""The paper's text for every ending of v1.04, written on December 25, 2026, before any answer of the test existed. Academic register.

blocks(res) picks the blocks that fit the scorer's file, so nobody chooses words after seeing numbers. {{key}} is a printed value of values_v1_04.py. Y stands for your list
tells more, A for the same with the mark "only a matter of which AI", L for the leaderboard, U for can't tell, T for too few categories with three cases, N for no result.
The sentences of section 7 of the registration come from the registration itself (res.reg) and stand in quotation marks."""
from kit_v1_04 import esc

FIG = "Where the two lists differ, a name from the brand's own list comes up {{pts}} {{pts_u}} more often than a leader that is not on it (95% interval {{pts_ci}})."
FIG_L = "Where the two lists differ, a leader that is not on the brand's own list comes up {{down}} {{down_u}} more often than a name that is only on the own list (95% interval {{down_ci}})."
FIG_U = "Where the two lists differ, the average lead of a name from the brand's own list over a leader that is not on it is {{pts}} {{pts_u}} (95% interval {{pts_ci}}). The interval includes zero, and a figure under zero means that the leader comes up more."
BY_LITTLE = "The own list wins by little."
WHICH = "Against each model's own leaders the lead is {{second}} {{second_u}} (95% interval {{second_ci}}). It is not clearly above zero, so by the registered rule the result is only a matter of which AI leaves the brand out."
CLEAR = "The own list also stays ahead of each model's own leaders ({{second}} {{second_u}}, 95% interval {{second_ci}})."
ABSTRACT = {
    "Y": "By the registered rule the own list tells more. {{>little}} " + FIG + " " + CLEAR,
    "A": "By the registered rule the own list tells more, and the result carries a mark. {{>little}} " + FIG + " " + WHICH,
    "L": "By the registered rule the leaderboard tells more. " + FIG_L,
    "U": "The study cannot tell which list says more. " + FIG_U,
    "T": "The study cannot tell which list says more, because too few categories had three cases or more with two different lists. The rule asks for eight, and there were {{n_cat}}.",
    "N": "There is no result. The study that supplies the answers had {{n_usable}} usable categories, fewer than the 14 it needs, and the test does not move to older answers.",
}

# ---------------------------------------------------------------- 3
OUT = {True: "Of the categories that the study of the answers could use, {{n_out}} left because a question set kept fewer than 10 answered questions. ", False: ""}
COUNTED = "{{>out}}Over the six splits a brand was looked at {{cases}} times, and in {{cases_two}} of these its two lists were different. Three such cases or more were found in {{n_cat}} categories."
COUNTED_N = "The study that supplies the answers could use {{n_usable}} of its 16 categories. With fewer than 14 it has no result of its own. The registration of the present study says that it then has none either, and that the test does not move to older answers."
MAIN = {
    "Y": FIG + " The average covers {{n_cat}} categories. The whole interval is above zero, so the words are YOUR LIST TELLS MORE. {{>little}}",
    "L": FIG_L + " The average covers {{n_cat}} categories. Seen from the own list, the figure and its whole interval are under zero, and so they stand in the figure and the table below. The words are THE LEADERBOARD TELLS MORE.",
    "U": FIG_U + " The average covers {{n_cat}} categories. The words are CAN'T TELL.",
    "T": "The rule asks for eight categories with three cases, and the number that has them is {{n_cat}}. The words are CAN'T TELL, whatever the figures are, and no average is interpreted.",
}
MAIN["A"] = MAIN["Y"]
FIXED = "The registration fixed what this means for a brand manager: \"{0}\""
LEAN = "A model that leaves a brand out more often than the others also has names of its own, and the own list then leans toward them. The own list was therefore set against each model's own leaders as well, counted as often as that model leaves the brand out. There its lead is {{second}} {{second_u}} (95% interval {{second_ci}}). "
SECOND = {
    "Y": LEAN + "The whole interval is above zero, so the result does not carry the mark \"only a matter of which AI\".",
    "A": LEAN + "The interval is not wholly above zero, so the result carries the registered mark \"only a matter of which AI\".",
    "else": "Against each model's own leaders, counted as often as that model leaves the brand out, the lead of the own list is {{second}} {{second_u}} (95% interval {{second_ci}}). The registration uses this figure only to mark a win of the own list, so here it is a description.",
}
BESIDE = "The two lists differ in {{differ}} of the cases looked at. Where they do, the own list wins {{won}} of the swaps ({{won_ci}}), with as many counted as half a win. It is ahead in {{n_ahead}} of the {{n_cat}} categories. The figure is highest for {{top}} ({{top_pts}} {{top_u}}) and lowest for {{bottom}} ({{bottom_pts}}). With lists of five names it is {{five}} {{five_u}} ({{five_ci}}). This is one of several side counts, it has no verdict, and it does not change the result."
HOLDS = "A list can hold well and still say nothing new. Of the three names on the own list, {{own5}} are among the first five in the answers of the other half that leave the brand out. For the leaderboard it is {{board5}}."
HANGS = {True: "The words would be others if any one of the following were left out: {{hangs}}.", False: "No single category decides the words: they stay the same whichever one is left out."}

# ---------------------------------------------------------------- 4
D = {
    "Y": "On average a brand's own list holds news that the category's leaders do not. It comes from the answers to one half of the questions and shows in those to the other half. In the made-up studies luck worked against the own list, so luck is an unlikely source. Brands that serve different kinds of buyers would give this result, and so would pairs of brands that take each other's place. The design cannot tell the two apart, and nothing here shows that a rival took an answer from a brand.",
    "A": "The own list beats the leaders of all three models together, and it is not shown to beat the leaders of the model that leaves the brand out. In the made-up studies very strong habits of each model gave this ending in 98 of 100 cases. The useful question for a brand is then which model leaves it out, and the leaders of that model are the names to look at. It is no finding about the rivals of one brand.",
    "L": "A list made for one brand rests on fewer answers than the category's list and carries more accidents. Here, on average, the accidents weigh more than the news. In the made-up studies in which only fame and luck are at work, the leaderboard wins in 66 to 88 of 100. The result speaks about lists from this many answers. With many more, an own list could do better.",
    "U": "The study leaves open whether a list made for one brand is worth printing. The registration had said that a real gain of a few points would mostly end this way. That is a limit of the test and no sign that there is such a gain. The open result is no evidence that the two lists are equally good either. For practice it says that the simple list is enough for now.",
    "T": "The question stays open. Where the two lists hold the same names there is nothing to choose, and the simple list does.",
    "N": "The question stays open. A new collection would be a new study with its own registration.",
}
D_SMALL = "The win is under the five points that the registration set for the words \"by little\"."
D_HANGS = "The words would change if one category were left out (Section 3.2), so they should be read with care."
PRACTICE = "For the program's own reports the registration fixed this: \"{0}\""
NO_SAY = "It also lists what no result can say: \"{0}\""


def blocks(res):
    h, reg = res.h, {k: esc(x) for k, x in res.reg.items()}
    little = BY_LITTLE if h in "YA" and res.little else ""
    out = {"a_result": ABSTRACT[h], "little": little, "d1": D[h], "d_small": D_SMALL if little else "", "d_hangs": "", "no_say": NO_SAY.format(reg["NO SAY"])}
    if h == "N":
        return {**out, "no_say": out["no_say"].replace("It also lists", "The registration lists"), "counted": COUNTED_N, "practice": "For practice nothing follows from this study."}
    out |= {"counted": COUNTED, "out": OUT[bool(res.v["categories_left_out"])], "main": MAIN[h], "fixed": FIXED.format(reg[h]), "practice": PRACTICE.format(reg[h + ":report"]), "second": "", "beside": "", "holds": "", "hang": ""}
    if h == "T":
        return out
    return {**out, "second": SECOND.get(h, SECOND["else"]), "beside": BESIDE, "holds": HOLDS, "hang": HANGS[bool(res.hangs)], "d_hangs": D_HANGS if res.hangs else ""}
