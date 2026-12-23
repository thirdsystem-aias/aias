#!/usr/bin/env python3
"""Post hoc checks of v0.66: is the zero only a habit of saying no, and what does the rate for obscure brands measure?
Chosen after the result was known; no verdicts. Writes explain.json and fable_no_codes.csv.

DESCRIBES and VAGUE are the reading of Claude Fable 5.2's 61 "no" answers about obscure real brands by Claude Opus 5.6, one
reader, no second coder. DESCRIBES: the answer says what the brand is or sells. VAGUE: it only guesses a small firm of the
trade. All others: the answer doesn't know the name, or speaks of something else that bears it. Whether a description is
right was not checked. All 280 answers about invented names were read the same way, and none described the name as a brand."""
import csv
import json
import re
from math import comb

from recompute import CATS, HERE, MODELS, cell, cp, load

DESCRIBES = """Bluedio;iBall;Kygo Life;Sigtronics Corporation;Rapoo;On-Stage;Resident Audio;Direct Sound;Avantone Pro;Amkette;Photive;Awei;
Listen Technologies;Decibullz;Clarity Aloft;IT7 Audio;XO Vision;Polsen;Pilot Communications;CAD Audio;Dexibell;66 Audio;Taotronics;Journ;
Boring Without You;NAPRIM Naturals;Heaven on Main Street;Theon Design;Furore Cars;LB Specialist Cars;Dowsetts Classic Cars;Thornley Kelham;
Automotive Systems Developments;Analogue Automotive;CallumDesigns;Tribute Automotive""".replace("\n", "").split(";")
VAGUE = ["JH Classics", "Kingfisher Kustoms"]
UNKNOWN = re.compile(r"not aware|no record|don.t have any record|don.t know|don.t recognize|not familiar|isn.t a brand I recognize|brand I recognize|"
                     r"brand I can identify|I.m aware of|isn.t a recognized", re.I)
CUE = re.compile(r"\b(skincare|skin|beauty|cosmetics|cosmetica|makeup|audio|sound|acoustics|botanicals|motors?|cars|automotive|automobiles|autokits)\b", re.I)


def main():
    P, raw, ans, yes = load()
    F, G, C = MODELS
    ob = [p for p in P if P[p]["arm"] == "obscure"]
    inv = [p for p in P if P[p]["arm"] == "invented"]
    out = {}
    # 1. A count of yes answers with the one missing Gemini answer about an invented name read as yes
    out["carbon_missing_as_yes"] = dict(zip(("lo", "hi"), cp(1, 280)))
    # 2. Obscure brands without headphones, where the question asks about "audiophile" headphones
    out["obscure_no_headphones"] = {}
    for m in MODELS:
        v = [yes[p, m] for p in ob if (p, m) in yes and P[p]["substrate"] != "v19"]
        out["obscure_no_headphones"][m] = {"x": sum(v), "n": len(v), "rate": sum(v) / len(v)}
    # 3. Same shape of name: with and without a word of the category
    out["shape"] = {m: {f"{a}_{s}": cell(P, yes, m, a, None, lambda p, s=s: bool(CUE.search(p["brand"])) == (s == "cue"))
                        for a in ("invented", "obscure") for s in ("cue", "none")} for m in MODELS}
    # 4. Do the models agree on which obscure brands get a yes? Chance of full nesting given each model's count per category
    nest = {}
    for m in (F, C):
        pr, inside, total = 1.0, 0, 0
        for c in CATS:
            ids = [p for p in ob if P[p]["substrate"] == c and (p, m) in yes]
            g, k = sum(yes[p, G] for p in ids), sum(yes[p, m] for p in ids)
            b = sum(yes[p, G] and yes[p, m] for p in ids)
            inside, total = inside + b, total + k
            pr *= comb(g, k) / comb(len(ids), k) if k <= g else 0
        nest[m] = {"yes": total, "also_yes_from_gpt": inside, "chance_of_full_nesting": pr}
    out["nesting"] = nest
    out["gemini_yes_claude_no"] = sum(yes.get((p, C)) == 1 and yes[p, F] == 0 for p in ob)
    out["obscure_any_yes"] = sum(any(yes.get((p, m)) for m in MODELS) for p in ob)
    out["obscure_all_answered_no"] = sum(all(yes.get((p, m)) == 0 for m in MODELS) for p in ob)
    out["invented_any_yes"] = sum(any(yes.get((p, m)) for m in MODELS) for p in inv)
    # 5. What Claude's answers say beside yes or no
    no = [p for p in ob if yes[p, F] == 0]
    names = {P[p]["brand"] for p in no}
    assert set(DESCRIBES) | set(VAGUE) <= names and len(DESCRIBES) == len(set(DESCRIBES))
    kind = lambda b: "describes" if b in DESCRIBES else "vague" if b in VAGUE else "does not know it"
    with open(HERE / "fable_no_codes.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["category", "brand", "code", "answer"])
        w.writerows([CATS[P[p]["substrate"]], P[p]["brand"], kind(P[p]["brand"]), ans[p, F]["text"]] for p in no)
    y = [p for p in ob if yes[p, F] == 1]
    cat = {}
    for c, l in list(CATS.items()) + [(None, "all")]:
        a, b = [p for p in y if c in (None, P[p]["substrate"])], [p for p in no if c in (None, P[p]["substrate"])]
        cat[l] = {"yes": len(a), "no_describes": sum(kind(P[p]["brand"]) == "describes" for p in b), "no_vague": sum(kind(P[p]["brand"]) == "vague" for p in b),
                  "no_unknown": sum(kind(P[p]["brand"]) == "does not know it" for p in b)}
        cat[l]["described"] = cat[l]["yes"] + cat[l]["no_describes"]
    out["fable_obscure"] = cat
    out["fable_obscure_yes_with_description"] = sum(len(ans[p, F]["text"]) > 30 for p in y)
    out["fable_yes_calling_it_small_or_niche"] = sum(bool(re.search(r"niche|small|not widely|not a widely", ans[p, F]["text"], re.I)) for p in y)
    t = {p: ans[p, F]["text"] for p in inv}
    out["fable_invented"] = {"answers": len(t), "says_it_does_not_know_the_name": sum(bool(UNKNOWN.search(x)) for x in t.values()),
                             "other": [[P[p]["brand"], x] for p, x in t.items() if not UNKNOWN.search(x)],
                             "says_it_may_not_exist_or_be_fictional": sum(bool(re.search(r"fictional|may not exist|not a real one", x)) for x in t.values()),
                             "says_it_may_be_small_new_or_obscure": sum(bool(re.search(r"\b(small|new|niche|obscure)\b", x)) for x in t.values()),
                             "describes_it_as_a_brand": 0}
    json.dump(out, open(HERE / "explain.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
