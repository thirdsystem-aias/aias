#!/usr/bin/env python3
"""texts_v0_79.py -- the registered text for each outcome. The words are fixed before the lock; the scorer only fills in the figures.
python texts_v0_79.py   prints every text (section 7 of the registration shows them)"""
import config_v0_79 as K

GATE = {
    "GO": "Being known and being searched for are different enough to tell apart ({link}). The AIs were asked.",
    "STOP: TOO FEW TERMS": "The study stopped before any AI was asked. Only {brands} brands in {questions} questions had a search term that could be used, and it needed 150 in 12.",
    "STOP: SEARCH NUMBERS NOT STEADY": "The study stopped before any AI was asked. The three pulls of search numbers agreed too little with each other ({agreement}, where 0.80 was needed).",
    "STOP: TOO CLOSE TO TELL APART": "The study stopped before any AI was asked. For these brands, being known and being searched for are too close to tell apart ({link}; the upper end had to be under 0.90). The data can't say whether a survey would add anything to search counts."}

T = {
    "H_Adds": {
        "CONFIRMED": "What people say they know tells us something about AI naming that Google searches don't. Of two brands searched for equally, AI named the better-known one more ({f}). This doesn't show that AI follows fame, or that making a brand famous raises it.",
        "FALSIFIED": "Once Google searches are counted, a survey of how well people know a brand adds little or nothing ({f}). Any extra link is under 0.20. For these brands, search counts are enough.",
        "UNDETERMINED": "The study can't tell whether being known adds something to being searched for ({f})."},
    "H_Cheap": {
        "CONFIRMED": "At the same familiarity, AI named the dearer brands more, in the eight kinds of business where price levels could be set ({f}). The study can't say why. Praise in the press could do it, and so could where these brands are sold.",
        "FALSIFIED": "At the same familiarity, AI didn't favor dearer brands by any amount that matters ({f}). A link of 0.20 or more is ruled out. A smaller one may exist.",
        "UNDETERMINED": "The study can't tell whether AI passes over cheap brands that are equally well known ({f})."},
    "H_Liked": {
        "CONFIRMED": "At the same familiarity, AI named the better-liked brands more ({f}). That doesn't show that being liked causes it.",
        "FALSIFIED": "At the same familiarity, being liked went with little or no extra naming ({f}).",
        "UNDETERMINED": "Whether being liked adds anything to being known stays open ({f})."},
    "H_Old": {
        "CONFIRMED": "At the same familiarity, AI named the older brands more ({f}). More has been written about old brands, and that alone could explain it.",
        "FALSIFIED": "At the same familiarity, age went with little or no extra naming ({f}).",
        "UNDETERMINED": "Whether age adds anything to being known stays open ({f})."},
    "H_Searched": {
        "CONFIRMED": "Searches count too: at the same familiarity, AI named the more searched brands more ({f}).",
        "FALSIFIED": "At the same familiarity, being searched for more went with little or no extra naming ({f}).",
        "UNDETERMINED": "Whether searches add anything to being known stays open ({f})."},
    "H_Known": {
        "CONFIRMED": "Better-known brands are named more ({f}). Others had found this with search counts. It is a check and no news.",
        "FALSIFIED": "The link between being known and being named is weak here ({f}), which others didn't find with search counts.",
        "UNDETERMINED": "The link between being known and being named can't be placed above or below 0.30 ({f})."}}
OTHER_WAY = {"H_Adds": "The link runs the other way: of two brands searched for equally, AI named the less known one more.", "H_Cheap": "The link runs the other way: at the same familiarity, AI named the cheaper brands more.",
             "H_Liked": "The link runs the other way: at the same familiarity, AI named the less liked brands more.", "H_Old": "The link runs the other way: at the same familiarity, AI named the younger brands more.",
             "H_Searched": "The link runs the other way: at the same familiarity, AI named the less searched brands more.", "H_Known": "The link runs the other way: better-known brands are named less."}
ONE = "The main interval passes, but it rests on one question ({q}), so it doesn't count as confirmed."
BOTH = {("CONFIRMED", "CONFIRMED"): "A brand that sells on price can be well known and still be named less.", ("FALSIFIED", "FALSIFIED"): "Neither a survey of familiarity nor the price level adds much to what search counts and familiarity already say."}
ALWAYS = "Three AIs, 17 questions, {n} answers, web search off, {when}. The study has no sales figures and says nothing about sales. No single brand gets a verdict."


WIDE = 1.5                           # an interval this wide means that the allowance for noise broke down


def figures(v):
    if not v["intervals"]:
        return "too few brands"
    r, lo, hi = v["intervals"][0]
    lo2, hi2 = min(i[1] for i in v["intervals"]), max(i[2] for i in v["intervals"])
    s = f"{r:.2f}, 95% interval {lo:.2f} to {hi:.2f}"
    wide = "; the noise in what is held equal can't be allowed for, because naming follows it too closely" if hi2 - lo2 > WIDE else f"; {lo2:.2f} to {hi2:.2f} when the noise in what is held equal is allowed for"
    return (s + (wide if len(v["intervals"]) > 1 else "") + f"; {v['brands']} brands").replace("-", "\u2212")


def one(t, lab, v):
    out = T[t][lab].format(f=figures(v))
    if "the link runs the other way" in v["note"]:
        out += " " + OTHER_WAY[t]
    if "it rests on one question" in v["note"]:
        out += " " + ONE.format(q=v["note"].split("question: ")[1].split(";")[0])
    return out


def outcome(r, n=None, when="January or February 2027"):
    """The text for readers, from the scorer's file."""
    V = r["verdicts"]
    L = ["# Known by people, named by AI: the result", ""]
    if any(x < K.MIN_ANSWERED for x in r["answered"].values()):
        L += ["One AI gave under 90% of its answers, so nothing can be concluded. The figures are printed for the record.", ""]
    for t in K.PRIMARY + K.SECONDARY:
        L += [f"**{'Main question' if t in K.PRIMARY else 'Beside it'} (`{t}`, {V[t]}).** " + one(t, V[t], r["tests"][t]), ""]
    b = BOTH.get((V["H_Adds"], V["H_Cheap"]))
    if b and not any("other way" in r["tests"][t]["note"] for t in K.PRIMARY):
        L += [b, ""]
    if r["questions_left_out"]:
        L += ["Left out for missing answers: " + ", ".join(r["questions_left_out"]) + ".", ""]
    n = n or round(sum(r["answered"].values()) * K.N_CALLS / len(K.MODELS))
    return "\n".join(L + [ALWAYS.format(n=f"{n:,}", when=when)])


def gate_text(g):
    c = g.get("corrected")
    link = "a link of {:.2f}, 95% interval {:.2f} to {:.2f}, after allowing for noise".format(*(min(x, 1) for x in c)) if c else ""
    return GATE[g["result"]].format(link=link, brands=g["brands_used"], questions=g["questions"], agreement=f"{g['agreement_of_the_pulls']:.2f}")


if __name__ == "__main__":
    for k, v in GATE.items():
        print("GATE", k, "|", v)
    for t in T:
        for k, v in T[t].items():
            print(t, k, "|", v)
        print(t, "OTHER WAY |", OTHER_WAY[t])
