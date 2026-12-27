"""two_readings.py FOLDER TRAITS     v0.94's share for the word favorite under both readings of level brands (section 3.2 of the paper), and the words and main figures of the
four studies from the text alone. FOLDER is osf/v80/data of the branch v0.80, TRAITS is osf/methodology/v1_47/prereg/traits_v1_47.csv of the branch v1.47.
A cleaned copy: only the file names and this note differ from the program whose sum is in Entry 3 of the log."""
import json, sys
import separate_scorer_best_place as A, separate_scorer_middle_place as B
D = A.load(sys.argv[1]); a, b = A.v094(D), B.v094(D)
if "ahead" in a:
    print("v0.94 favorite: a level brand shares the middle place (the scorer's reading):", b["favorite"], [round(float(x), 4) for x in b["placed"] if x is not None], "| level brands share the best place:", a["favorite"], [round(float(x), 4) for x in a["placed"] if x is not None])
print(json.dumps({"v0.94": b, "v1.04": B.v104(D), "v1.45": B.v145(D), "v1.47": B.v147(D, sys.argv[2])}, indent=1, default=float))
