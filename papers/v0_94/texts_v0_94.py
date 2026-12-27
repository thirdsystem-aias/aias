"""The paper's text for every ending of v0.94, written on December 25, 2026, before any answer of the test existed. Academic register.

blocks(res) picks the blocks that fit the scorer's file, so nobody chooses words after seeing numbers. {{key}} is a printed value of values_v0_94.py. R, D and U stand for
they repeat, they don't repeat and can't tell, T for too few categories with three finds, N for no result; first for the leads, then for the other side. The sentences of
section 7 of the registration come from the registration itself (res.reg) and stand in quotation marks."""
from kit_v0_94 import esc

LEAD = "Of a lead of 20 points or more, {{lead}} points are left on average on the questions that took no part in finding it (95% interval {{lead_ci}}), against a bar of 10 fixed in advance."
A_H = {"R": "By the registered rule such leads repeat. " + LEAD, "D": "By the registered rule such leads do not repeat. " + LEAD, "U": "Whether such leads repeat cannot be told. " + LEAD,
       "T": "Whether such leads repeat cannot be told, because only {{n_cat}} categories had three finds or more and the rule asks for eight. There were too few leads to test. The {{n_cat}} categories do not settle it either: {{lead}} points of the lead are left on average ({{lead_ci}}), and the bar is 10.",
       "N": "There is no result. The study that supplies the answers had {{n_usable}} usable categories, fewer than the 14 it needs, and the test does not move to older answers."}
A_FAV = {True: "They may be called favorites by the registered rule, because the leading model also places the brand higher in its own order than both others do.", False: "They are not called favorites, because a model that keeps to a narrow list of names would give the same."}
A_B = {"R": "On the other side, a brand that one model names far less than both others keeps a gap of {{gap}} points ({{gap_ci}}), and by the same rule such gaps repeat.",
       "D": "On the other side, a brand that one model names far less than both others keeps a gap of {{gap}} points ({{gap_ci}}), and by the same rule such gaps do not repeat.",
       "U": "On the other side, a brand that one model names far less than both others keeps a gap of {{gap}} points ({{gap_ci}}), and whether such gaps repeat cannot be told.",
       "T": "On the other side, brands that one model names far less than both others, there were too few gaps to test.", "N": ""}

# ---------------------------------------------------------------- 3
COUNTED = "Over the six splits, {{finds}} finds were made on the side of the leads and {{finds_b}} on the other side. The leads stand for {{brands}} different pairs of a brand and a model. {{>out}}Three finds or more were made in {{n_cat}} categories for the leads and in {{n_cat_b}} for the other side."
OUT = {True: "Of the categories that the study of the answers could use, {{n_out}} left because a question set kept fewer than 10 answered questions. ", False: ""}
COUNTED_N = "The study that supplies the answers could use {{n_usable}} of its 16 categories. With fewer than 14 it has no result of its own. The registration of the present study says that it then has none either, and that the test does not move to older answers."
MAIN = "The average lead left is {{lead}} points, with a 95% interval of {{lead_ci}} over {{n_cat}} categories. The bar is 10 points. {{>label}}"
LABEL = {"R": "The whole interval is at or above the bar, so the word is THEY REPEAT.", "D": "The whole interval is under the bar, so the word is THEY DON'T REPEAT.", "U": "The interval includes the bar, so the word is CAN'T TELL."}
MAIN_T = "Only {{n_cat}} categories have three finds or more, and the rule asks for eight. The word is CAN'T TELL, because there were too few leads to test. For the record, the average lead left over these {{n_cat}} is {{lead}} points, with a 95% interval of {{lead_ci}}. That interval includes the bar of 10, and no average is interpreted."
BELOW = "The whole interval lies under zero. On the other questions, the model that had led was on average behind the higher of the two others."
BELOW_B = "The whole interval lies under zero. On the other questions, the model that had trailed was on average no longer behind both others."
FIXED_H = "The registration fixed what this means for a brand manager: \"{0}\""
TIP = "Of the finds, {{tip}} are still 10 points or more ahead on the other questions, and {{tip_any}} are ahead at all. When found, the average lead was {{average_lead_when_found}} points. Against the average of the two other models, where luck pushes neither way, {{against_the_average_of_the_two_others}} points are left."
CLEAN = "Some questions were written by the maker of the leading model. On the {{clean_n}} finds tested without such questions, the lead left is {{clean}} points."
FAV = {"yes": "In {{own}} of the finds the leading model also places the brand higher in its own order than both others do in theirs (95% interval {{own_ci}}). The whole interval is above one half, so the registered rule allows the word favorite.",
       "no": "In {{own}} of the finds the leading model also places the brand higher in its own order than both others do in theirs (95% interval {{own_ci}}). The rule asks for a whole interval above one half. The leads last, and a model with a narrow list would give the same. They are therefore not called favorites.",
       "not": "The word favorite was reserved for leads that repeat, so it is not used here. For the record, the leading model places the brand higher in its own order than both others do in {{own}} of the finds ({{own_ci}}).",
       "few": "The word favorite was reserved for leads that repeat, so it is not used here. Entry 3 of the log promised the share of step 6 under two readings of brands that are level in one model's answers. If they share the middle of their places, as in the locked scorer, the leading model places the brand higher in its own order than both others do in {{own}} of the finds ({{own_ci}}). If they share the best place, it is {{own2}} ({{own2_ci}}). The word is not allowed under either reading, because it needs leads that repeat."}
SIDE_MAIN = "The average gap left is {{gap}} points, with a 95% interval of {{gap_ci}} over {{n_cat_b}} categories. {{>side_label}} Of the finds, {{back}} are still 10 points or more behind, and {{back_any}} are behind at all."
SIDE_T = "Only {{n_cat_b}} categories have three finds or more on this side, and the rule asks for eight. The word is CAN'T TELL, and there were too few gaps to test."
NARROW = "A model that keeps to a few famous names leads with all of them. The last two columns of the table show how narrow each model is."
NAMES = "The appendix has the leads of 20 points or more over all 48 questions with the same model ahead in each of the four question sets. Their number is {{n_ahead}}. On the other side, where one model trails in the same way, it is {{n_behind}}. In made-up answers without any habit, such leads come up 0.4 times on average in a study of 16 categories."
WARN_H = {"D": "On the leads, the result is a warning against building on one set of questions.", "U": "On the leads, the result gives no ground for building on them."}
WARN_B = {"D": "On the gaps, the result is a warning against picking a model because of one set of questions.", "U": "On the gaps, the result gives no ground for picking a model."}

# ---------------------------------------------------------------- 4
D_H = {
    "R": "On average, a good part of one model's lead with a brand outlives a change of questions. Luck does not explain that, because the questions that test took no part in the finding, and neither does a habit tied to one writer's questions. Fame can: a model that simply keeps to famous names leads with them on any questions, and the test passed in 94% of the made-up studies of such a model. For a brand the lead is real in both cases, and only one of them is a liking. The rule for the word favorite was written to tell the two apart.",
    "D": "A lead of one model that shows up on one set of questions shrinks, on average, to under ten points on another. Part of every large lead is luck, since it was picked for being large. Part may belong to the questions. The result does not say that the models are alike. It says that a lead seen once is a poor guide to the next set of questions.",
    "U": "The study leaves open whether leads repeat. Before the lock, a forecast from older answers had made this the likeliest ending. The registered rule asks for a whole interval on one side of the bar, and the categories are too few, or differ too much, for that.",
    "T": "The question stays open, because there were too few leads of 20 points to test. This is no sign that leads last, and no sign that they fade.",
    "N": "The question stays open. A new collection would be a new study with its own registration.",
}
D_B = {"R": "The other side has a result of its own. A gap that lasts need not mean that a model dislikes a brand. In the made-up studies, a model whose answers scatter more, or one that looks past the famous names, leaves the same gaps.",
       "D": "The other side has a result of its own, and it carries the advice on where to work first. On average such gaps shrink to under ten points on other questions, so one set of questions is no ground for picking a model.",
       "U": "The advice on which model to work on first rests on the other side alone, and there the study cannot tell.", "T": "The advice on which model to work on first rests on the other side alone, and there were too few gaps to test it.", "N": ""}
RARE = "That says something too. In at least half of the categories that could be used, it seldom or never happened that one model named a brand 20 points more often than both others."
D_P = "For practice, the registration fixed one sentence on the leads (\"{0}\") and one on the other side (\"{1}\")."
D_N = "For practice nothing follows from this study, on the leads or on the other side."
NO_SAY = "It also lists what no result can say: \"{0}\""


def blocks(res):
    h, b, reg = res.h, res.b, {k: esc(x) for k, x in res.reg.items()}
    out = {"a_result": A_H[h], "a_fav": A_FAV[res.favorite] if h == "R" else "", "a_side": A_B[b], "d_h": D_H[h], "d_b": D_B[b], "practice": D_N if h == "N" else D_P.format(reg["h:" + h], reg["b:" + b]), "no_say": NO_SAY.format(reg["NO SAY"])}
    if h == "N":
        return {**out, "counted": COUNTED_N}
    fav = "few" if h == "T" else "not" if h != "R" else "yes" if res.favorite else "no"
    warn = " ".join([*([WARN_H["D" if h == "D" else "U"]] if h != "R" and res.ahead else []), *([WARN_B["D" if b == "D" else "U"]] if b != "R" and res.behind else [])])
    return {**out, "rare": RARE if res.rare else "", "below_b": BELOW_B if b == "D" and res.back["high"] < 0 else "", "counted": COUNTED, "out": OUT[bool(res.v["categories_left_out"])], "main": MAIN_T if h == "T" else MAIN, "label": LABEL.get(h, ""), "below": BELOW if h == "D" and res.v["high"] < 0 else "", "fixed_h": FIXED_H.format(reg["h:" + h]),
            "tip": "" if h == "T" else TIP, "clean": "" if h == "T" or not int(res.val["clean_n"]) else CLEAN, "fav": FAV[fav], "side": SIDE_T if b == "T" else SIDE_MAIN, "side_label": LABEL.get(b, ""), "fixed_b": FIXED_H.format(reg["b:" + b]),
            "narrow": NARROW, "names": NAMES, "names_no": "The list is a description, and it is no ranking of brands." if res.ahead or res.behind else "", "names_warn": warn}
