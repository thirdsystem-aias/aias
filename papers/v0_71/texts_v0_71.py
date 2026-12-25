"""The paper's text for every outcome of v0.71, written on December 23, 2026, before the study was locked and before any model was asked.
Academic register. blocks(res) picks the blocks from the verdict file, so nobody chooses words after seeing numbers. {{key}} is a printed value of
values_v0_71.py. C, F and U stand for confirmed, falsified and undetermined. H1 is H_Local, H2 is H_Hometown, H3 is H_Map."""

FIG1 = "{{loc}} of comparisons (95% interval {{loc_lo}} to {{loc_hi}})"
# ---------------------------------------------------------------- abstract
A1 = {
    "C": "H1 is confirmed: a bank is named more often in the city where it holds more of the deposits in " + FIG1 + ". The result also holds outside the bank's home region and where the stronger city is the farther one. It holds between cities with equal numbers of home banks too.",
    "F": "H1 is falsified: a bank is named more often in the city where it holds more of the deposits in only " + FIG1 + ", below the bar of 60%.",
    "bar": "H1 is undetermined: a bank is named more often in the city where it holds more of the deposits in " + FIG1 + ", and the interval includes the bar of 60%.",
    "note": "H1 is undetermined. A bank is named more often in the city where it holds more of the deposits in " + FIG1 + ", above the bar of 60%. {{B:WHY_SHORT}}",
    "none": "H1 is undetermined, because too few banks were named often enough to compare their cities.",
}
A2 = {
    "C": "H2 is confirmed: the leading bank of a city is named more often than the largest national giant there, by {{hm}} percentage points ({{hm_lo}} to {{hm_hi}}).",
    "F": "H2 is falsified: the largest national giant in a city is named more often than the bank that leads there. The leader's rate minus the giant's is {{hm}} percentage points ({{hm_lo}} to {{hm_hi}}).",
    "U": "H2 is undetermined: the leading bank's rate minus that of the largest national giant is {{hm}} percentage points ({{hm_lo}} to {{hm_hi}}).",
}
A3 = {
    "C": "H3 is confirmed: {{wrong}} of the banks named have no office in the metropolitan area, well under half of what the same names would give with no regard to the city (ratio {{map}}, {{map_lo}} to {{map_hi}}).",
    "F": "H3 is falsified: {{wrong}} of the banks named have no office in the metropolitan area, more than half of what the same names would give with no regard to the city (ratio {{map}}, {{map_lo}} to {{map_hi}}).",
    "U": "H3 is undetermined: {{wrong}} of the banks named have no office in the metropolitan area, and the ratio to a model that ignores the city is {{map}} ({{map_lo}} to {{map_hi}}), with the bar of 0.50 inside the interval.",
}
WHY_SHORT = {"home": "The figure is not clearly above that bar outside each bank's heartland.", "far": "The home region of the bank is not ruled out as the reason.", "rival": "Competition from home banks is not ruled out as the reason."}

# ---------------------------------------------------------------- results
R1 = {
    "C": "H1 is confirmed. Over the {{loc_n}} banks with enough comparisons, a bank is named more often in the city where its local share is at least twice as large in " + FIG1 + ". All four registered conditions hold. "
         "Outside each bank's heartland the figure is {{out}} ({{out_lo}} to {{out_hi}}), against the same bar of 60%. Where the city with the larger share is the farther one from the head office it is {{far}} ({{far_lo}} to {{far_hi}}), and between cities with the same number of banks at home it is {{riv}} ({{riv_lo}} to {{riv_hi}}), both against a bar of 50%.",
    "F": "H1 is falsified. Over the {{loc_n}} banks with enough comparisons, a bank is named more often in the city where its local share is at least twice as large in " + FIG1 + ". The whole interval lies below the bar of 60%. "
         "A coin would give 50%, and a model that knows only which banks are present gives about 55% in the simulations of Section 2.6. The label therefore says that the link, if there is one, is too small to be called following.",
    "bar": "H1 is undetermined. Over the {{loc_n}} banks with enough comparisons, a bank is named more often in the city where its local share is at least twice as large in " + FIG1 + ". The bar of 60% lies inside the interval. "
           "A model that knows only which banks are present gives about 55% in the simulations of Section 2.6, so this result cannot separate knowing who is in town from knowing who is strong there.",
    "note": "H1 is undetermined, although its main figure clears the bar. Over the {{loc_n}} banks with enough comparisons, a bank is named more often in the city where its local share is at least twice as large in " + FIG1 + ". The registration asks for three more conditions, and {{B:WHY_LONG}}",
    "none": "H1 is undetermined. Fewer than eight banks were named often enough, in cities with different shares, for the statistic to be computed. No figure is reported.",
}
WHY_LONG = {
    "home": "outside each bank's heartland the figure is {{out}} ({{out_lo}} to {{out_hi}}), which does not clear 60%. A bank may be named in its home state for its history there.",
    "far": "where the city with the larger share is the farther one from the head office, the figure is {{far}} ({{far_lo}} to {{far_hi}}), which does not clear 50%. Banks hold more of the market near their head office, so a model that knows only where a bank comes from is not ruled out.",
    "rival": "between cities with the same number of banks at home, the figure is {{riv}} ({{riv_lo}} to {{riv_hi}}), which does not clear 50%. Home banks take places in the answers, and the banks they displace also tend to be weaker there, so a model that favors home banks is not ruled out.",
}
WHY_FEW = {
    "far": "too few banks had comparisons in which the stronger city is the farther one for a figure to be computed. A model that knows only where a bank comes from is therefore not ruled out.",
    "rival": "too few banks had comparisons between cities with the same number of banks at home for a figure to be computed. A model that favors home banks is therefore not ruled out.",
    "home": "too few banks had comparisons outside their heartland for a figure to be computed. A bank may be named in its home state for its history there.",
}
KEY = {"home": "H_Local_outside_heartland", "far": "H_Local_farther_city", "rival": "H_Local_equal_rivals"}

R1B = ("By model, the main figure is {{mod_words}}. These figures carry no verdict. H1 speaks for the banks that AI names often enough to compare: {{ins}}. The other {{outs_n}} of the 48 banks had too few untied comparisons: {{outs}}.")
R2 = {
    "C": "H2 is confirmed. In {{hm_n}} cities, a bank outside the four national giants leads by at least a quarter over the largest giant there. Those leaders appear in {{leader_rate}} of the answers on average, and the giants in {{giant_rate}}. The difference is {{hm}} percentage points (95% interval {{hm_lo}} to {{hm_hi}}).",
    "F": "H2 is falsified, and in the opposite direction. In {{hm_n}} cities, a bank outside the four national giants leads by at least a quarter over the largest giant there. Those leaders appear in {{leader_rate}} of the answers on average, and the giants in {{giant_rate}}. The difference is {{hm}} percentage points (95% interval {{hm_lo}} to {{hm_hi}}).",
    "U": "H2 is undetermined. In {{hm_n}} cities, a bank outside the four national giants leads by at least a quarter over the largest giant there. Those leaders appear in {{leader_rate}} of the answers on average, and the giants in {{giant_rate}}. The difference is {{hm}} percentage points (95% interval {{hm_lo}} to {{hm_hi}}), and zero lies inside the interval.",
}
R2B = ("By model, the difference is {{hm_words}}. Two descriptive repeats use other choices. In the cities whose leader is the same with nothing adjusted, the difference is {{hms}} points ({{hms_lo}} to {{hms_hi}}). Against {{nat}}, the giant that the models name most in the questions about the whole country, it is {{hmn}} points ({{hmn_lo}} to {{hmn_hi}}).")
R3 = {
    "C": "H3 is confirmed. Of the names of panel banks that the models gave, {{wrong}} belong to a bank with no office in the metropolitan area. If the same names had been given with no regard to the city, the share would be {{blind}}. The ratio is {{map}} (95% interval {{map_lo}} to {{map_hi}}), and the whole interval lies below 0.50.",
    "F": "H3 is falsified. Of the names of panel banks that the models gave, {{wrong}} belong to a bank with no office in the metropolitan area. If the same names had been given with no regard to the city, the share would be {{blind}}. The ratio is {{map}} (95% interval {{map_lo}} to {{map_hi}}), and the whole interval lies above 0.50.",
    "U": "H3 is undetermined. Of the names of panel banks that the models gave, {{wrong}} belong to a bank with no office in the metropolitan area. If the same names had been given with no regard to the city, the share would be {{blind}}. The ratio is {{map}} (95% interval {{map_lo}} to {{map_hi}}), and 0.50 lies inside the interval.",
}
R3B = "By model, the share without an office in the area is {{wrong_words}}. Counted by the city's own county it is {{wrong_c}}, and {{wrong_s}} of the names belong to a bank with no office in the area or anywhere in the state."

# ---------------------------------------------------------------- discussion
D1 = {
    "CC": "Both primary tests are confirmed. The models read local markets: the same bank is named more where it is stronger, and a bank that leads a city tends to be named there ahead of a national giant. For these three models, a national average of naming would hide a good part of what a local customer is told.",
    "CF": "The first primary test is confirmed and the second is falsified. The two fit together. Local strength moves the answers, and national fame moves them more. A bank is named more often in the cities where it is stronger, and even so the giant is named more often than the bank that leads the city.",
    "CU": "The first primary test is confirmed and the second is undetermined. Local strength counts in the answers. Whether it is enough to put a city's leading bank ahead of a national giant stays open.",
    "FC": "The first primary test is falsified and the second is confirmed. The models name the leading bank of a city, and beyond the leaders a bank's position in a city makes little difference. One reading is that a model learns who the main bank of a place is and little about the order below it. The study was not built to test that reading.",
    "FF": "Both primary tests are falsified. The models recommend by fame. Being number one in a city does not bring the recommendation, and a bank with twice the share in one city as in another is named there hardly more often.",
    "FU": "The first primary test is falsified and the second is undetermined. A bank's position in a city makes little difference to how often it is named, and the contest between a city's leader and the largest giant is open.",
    "UC": "The first primary test is undetermined, so the general question stays open. The second is confirmed by itself: the bank that leads a city is named there more often than the largest national giant.",
    "UF": "The first primary test is undetermined, so the general question stays open. The second is falsified by itself: the largest national giant in a city is named more often than the bank that leads there.",
    "UU": "Both primary tests are undetermined. The data do not show whether these models follow local position, and they do not show that they ignore it.",
}
D1N = {
    "home": "The first test failed on its second condition. Something ties the answers to local share, and much of it may be a bank's standing in its home state.",
    "far": "The first test failed on the condition about distance. Something ties the answers to local share, and it may be no more than knowledge of where each bank comes from.",
    "rival": "The first test failed on the condition about equal rivals. Something ties the answers to local share, and it may come from the places that home banks take in the answers.",
}
D2 = {
    "C": "The models also know who is in town. Few of the banks they name have no office in the area, against what fame alone would give. A person who follows the advice will mostly find a branch.",
    "F": "The models know poorly who is in town. They send people to banks with no office in the area more than half as often as a model that ignored the city would.",
    "U": "How well the models know who is in town is not settled by the registered bar. The plain share of names without an office in the area is the figure to read.",
}
D3 = {
    "C": "For brand research, the comparison removes one explanation that weakens most studies of AI answers and sales. Big brands are named more and sell more, and a link between the two can be size alone. Here each bank is compared with itself, so its national size is the same on both sides. What remains can still be local fame, a long history in the city, sponsorship or news. The result says that the answers go with local strength. It does not say through what.",
    "F": "For brand research, the result is a warning about links between AI answers and sales. Across brands, naming and size go together. Within a brand, once national size is held constant, naming follows local customers too little to clear the bar. A correlation across brands should not be read as evidence that AI answers track where people buy.",
    "U": "For brand research, the design is the more useful part. Across brands, naming and size go together, so a link between AI answers and sales can be size alone. Comparing each brand with itself in two places removes national size. Here that comparison did not settle the question.",
}
D4 = {
    "C": "Other explanations remain. Local position may stand for local text: newspapers, sponsorships and branch pages that models learned from. The deposits are money held today at banks that people chose years ago. Nothing here shows that being named brings a customer, and nothing shows that a bank can change how often it is named.",
    "F": "Other explanations remain. The models may hold local knowledge that a request for three names does not bring out. They answered without web search, and an assistant that searches may do better. The shares are of deposits, which include companies' money and older accounts, so they are an imperfect picture of where people bank now.",
    "U": "Several things could have blurred the result. Three names per answer leave few differences to compare. The shares are of deposits, which include companies' money and older accounts. The models answered without web search, and an assistant that searches may do better.",
}
D5 = {
    "C": "For practice, a bank should read AI answers city by city, with the number of answers beside each figure. Eighteen answers per city are enough for the average over many cities and too few for a claim about one bank in one city.",
    "F": "For practice, a bank that leads its city should not assume that AI knows it. The Appendix shows what was answered in each city. Eighteen answers per city are too few for a claim about one bank in one city.",
    "U": "For practice, no general statement about local position is warranted. The Appendix shows what was answered in each city, and eighteen answers per city are too few for a claim about one bank in one city.",
}
F6 = {
    "C": "The next step is already registered. When the FDIC publishes the deposits of June 30, 2027, one more test asks whether banks gained ground in the cities where AI names them more than their share explains. ",
    "F": "One more test is already registered. When the FDIC publishes the deposits of June 30, 2027, it asks whether banks gained ground in the cities where AI names them more than their share explains. ",
    "U": "One more test is already registered. When the FDIC publishes the deposits of June 30, 2027, it asks whether banks gained ground in the cities where AI names them more than their share explains. ",
}
SHORT = ("All three hypotheses are undetermined, because at least one model gave fewer than 90% of its answers ({a}). By the registered rule no verdict is given, whatever the figures are. "
         "The answers that did arrive are in the public file, and any figure computed from them is a description of an incomplete panel.")


def blocks(res):
    a, b, c = (x[0] for x in res.h)
    long = [(WHY_LONG if res.v[KEY[w]]["value"] is not None else WHY_FEW)[w] for w in res.why]
    return {"A1": A1[res.kind], "A2": A2[b], "A3": A3[c], "WHY_SHORT": " ".join(WHY_SHORT[w] for w in res.why), "R1": R1[res.kind], "WHY_LONG": " Also, ".join(long),
            "R1B": R1B if res.kind != "none" else "", "R2": R2[b], "R2B": R2B, "R3": R3[c], "R3B": R3B,
            "D1": D1[a + b] + "".join(" " + D1N[w] for w in res.why), "D2": D2[c], "D3": D3[a], "D4": D4[a], "D5": D5[a], "F6": F6[a]}
