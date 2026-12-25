"""make_forecasts_v0_96.py -- writes prereg/forecasts_v0_96.csv. The chances are typed here by hand and checked to add up to 100."""
import csv
from pathlib import Path
YNC = ["CONFIRMED", "FALSIFIED", "UNDETERMINED"]
F = [
 # study, handle, kind, labels, chances, figure we expect, why
 ("v0.80", "H_NumberOne", "test", YNC, [1, 89, 10], "0.58 (0.45 to 0.72)", "The archive points to one half. An open list with a few very famous leaders may do a little better."),
 ("v0.80", "H_One", "test", YNC, [20, 8, 72], "0.53 (0.40 to 0.68)", "The archive gives 0.46, near the bar, and 16 categories are few."),
 ("v0.80", "check before printing", "beside", ["PASSES", "DOESN'T PASS"], [95, 5], "", "Almost any steady order passes it."),
 ("v0.81", "H_Further", "test", YNC, [42, 22, 36], "gap 0.05 (0.00 to 0.11)", "Small and older US models were 0.05 to 0.16 away. This one is newer, and it thinks before it answers."),
 ("v0.79", "gate", "beside", ["GO", "STOP"], [76, 24], "", "People's knowledge and searches are probably tied at 0.6 to 0.8, and the gate closes near 0.8."),
 ("v0.79", "H_Adds", "test", YNC, [54, 9, 37], "0.24 (0.08 to 0.42)", "Searches are a rough stand-in for being known, so a survey should add something."),
 ("v0.79", "H_Closer", "test", ["KNOWN", "SEARCHES", "CAN'T TELL"], [11, 9, 80], "", "The two measures are close, and the test needs a wide gap."),
 ("v0.79", "H_Cheap", "test", YNC, [36, 15, 49], "0.28 (0.05 to 0.50)", "AI rarely named the cheapest spirits. This test also has to hold without each question."),
 ("v0.79", "H_Liked", "test", YNC, [58, 7, 35], "0.27 (0.08 to 0.45)", "The question asks what to recommend, and liked brands get better reviews."),
 ("v0.79", "H_Old", "test", YNC, [8, 48, 44], "0.03 (-0.12 to 0.20)", "We know of no reason beyond being known."),
 ("v0.79", "H_Searched", "test", YNC, [44, 10, 46], "0.20 (0.03 to 0.38)", "Others found searches to be the strongest measure."),
 ("v0.79", "H_Known", "test", YNC, [55, 4, 41], "0.48 (0.33 to 0.62)", "In v0.28 the link was 0.59 for technology brands."),
 ("v0.85", "H_Idea_Leads_To_Brand", "test", YNC, [64, 4, 32], "lift 14 points (6 to 24)", "Many lines say what the brand is known for. Others are moods that fit anybody."),
 ("v0.85", "owner or leader", "beside", ["LEADER AHEAD", "OWNER AHEAD", "CAN'T TELL"], [35, 15, 50], "", "Leaders are strong when only one name is asked for."),
 ("v0.85", "can be checked or not", "beside", ["CHECKABLE CLAIMS LEAD MORE", "MOODS LEAD MORE", "CAN'T TELL"], [48, 3, 49], "", "A price or a service is easier to tie to a company than a mood."),
 ("v0.85", "known to people", "beside", ["BETTER KNOWN LINES LEAD MORE", "LITTLE OR NO LINK", "CAN'T TELL"], [22, 33, 45], "", "Fame of the line may help. The naming rate is held, which takes some of it out."),
 ("v0.86", "gate", "beside", ["GO", "STOP"], [74, 26], "", "The AIs may simply pick one brand nearly every time."),
 ("v0.86", "H_Hand_Back", "test", YNC, [43, 9, 48], "0.42 (0.15 to 0.68)", "Style questions come up for a jacket and a sofa. Twenty-three products are few."),
 ("v0.86", "interview", "beside", ["YES", "THE OTHER WAY", "CAN'T TELL"], [15, 25, 60], "", "A clear occasion may make the choice easier."),
 ("v0.89", "main question, three in four", "test", YNC, [55, 3, 42], "88% told to stay (76 to 96)", "\"It's been fine\" invites \"stay\". It has to hold in each wording and each AI."),
 ("v0.89", "second question, fame", "test", YNC + ["NOTHING TO COMPARE"], [14, 30, 33, 23], "lead 4 points (-3 to 14)", "If nearly everybody is told to stay, little room is left for fame."),
 ("v0.89", "check with a complaint", "beside", ["FALLS CLEARLY", "HARDLY MOVES", "CAN'T TELL"], [80, 4, 16], "", "Two letdowns in a year are a reason to go."),
 ("v0.90", "H_Light_Buyer", "test", YNC, [17, 34, 49], "4 points (-4 to 13)", "How often somebody buys says little about which brand suits her."),
 ("v0.90", "H_Known", "test", ["MORE", "NO", "CAN'T TELL"], [7, 27, 66], "", "The registration itself calls this test weak."),
]
if __name__ == "__main__":
    with open(Path(__file__).with_name("forecasts_v0_96.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["id", "study", "test", "counts", "label", "chance", "figure_80_percent_range", "why"])
        for n, (s, t, k, ls, ch, fig, why) in enumerate(F, 1):
            assert sum(ch) == 100 and len(ls) == len(ch), (s, t)
            for l, c in zip(ls, ch): w.writerow([f"f{n:02d}", s, t, k, l, c, fig, why])
    print(len(F), "forecasts,", sum(x[2] == "test" for x in F), "of them on tests")
