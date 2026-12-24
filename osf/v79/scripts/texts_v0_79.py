#!/usr/bin/env python3
"""texts_v0_79.py -- the registered text for each outcome. The words are fixed before the lock; the scorer only fills in the figures.
python texts_v0_79.py          prints every text (section 7 of the registration shows them)
python texts_v0_79.py --gate   prints the text of the gate's result, from data/v79_gate.json"""
import json
import sys

import config_v0_79 as K

STOPPED = "The study stopped before any AI was asked. "
GATE = {
    "GO": "Being known and being searched for are different enough to tell apart ({link}). The AIs were asked.",
    "STOP: SEARCH NUMBERS INCOMPLETE": STOPPED + "The search numbers couldn't be completed within the 260 requests and the last day that had been fixed. Nothing can be said about the questions.",
    "STOP: TOO FEW BRANDS": STOPPED + "{both} brands had search numbers from both ways of asking (150 were needed). The two agreed well enough for {brands} brands in {questions} questions (130 in 12 were needed).",
    "STOP: SEARCH NUMBERS NOT STEADY": STOPPED + "Two pulls of the same search numbers agreed too little with each other ({agreement}, where 0.80 was needed).",
    "STOP: TOO CLOSE TO TELL APART": STOPPED + "For these brands, being known and being searched for are too close to tell apart ({link}; the upper end had to be under 0.90). The data can't say whether a survey would add anything to search counts."}

T = {
    "H_Adds": {
        "CONFIRMED": "What people say they know tells us something about AI naming that Google searches don't. Of two brands searched for equally, AI named the better-known one more ({f}). This doesn't show that AI follows fame, or that making a brand famous raises it. An AI that follows sales or talk on the web would give the same result.",
        "FALSIFIED": "Once Google searches are counted, a survey of how well people know a brand adds less than 0.30 ({f}). A smaller link may exist.",
        "UNDETERMINED": "The study can't tell whether being known adds something to being searched for ({f})."},
    "H_Closer": {
        "KNOWN": "Naming goes closer with what people say they know than with what they search for ({f}).",
        "SEARCHES": "Naming goes closer with what people search for than with what they say they know ({f}).",
        "UNDETERMINED": "The study can't tell which of the two goes closer with naming ({f})."},
    "H_Cheap": {
        "CONFIRMED": "At the same familiarity, AI named the dearer brands more, in the eight kinds of business where price levels could be set ({f}). The study can't say why. It could be the kind of place (fast food, dollar stores), a few prestigious names that everybody cites, or more searches for dear brands.",
        "FALSIFIED": "At the same familiarity, a link of 0.30 or more with price is ruled out ({f}). A smaller one may exist.",
        "UNDETERMINED": "The study can't tell whether AI passes over cheap brands that are equally well known ({f})."},
    "H_Liked": {
        "CONFIRMED": "At the same familiarity, AI named the better-liked brands more ({f}). That doesn't show that being liked causes it.",
        "FALSIFIED": "At the same familiarity, being liked adds less than 0.20 ({f}).",
        "UNDETERMINED": "Whether being liked adds anything to being known stays open ({f})."},
    "H_Old": {
        "CONFIRMED": "At the same familiarity, AI named the older brands more ({f}). More has been written about old brands. The survey's raters were 32 and 41 years old on average, and older brands may be better known to the public than to them. Either could explain it alone.",
        "FALSIFIED": "At the same familiarity, age adds less than 0.20 ({f}).",
        "UNDETERMINED": "Whether age adds anything to being known stays open ({f})."},
    "H_Searched": {
        "CONFIRMED": "Searches count too: at the same familiarity, AI named the more searched brands more ({f}).",
        "FALSIFIED": "At the same familiarity, being searched for more adds less than 0.20 ({f}).",
        "UNDETERMINED": "Whether searches add anything to being known stays open ({f})."},
    "H_Known": {
        "CONFIRMED": "Better-known brands are named more ({f}). Others had found this with search counts. It is a check and no news.",
        "FALSIFIED": "The link between being known and being named is weak here ({f}). Others had found a link with search counts.",
        "UNDETERMINED": "The link between being known and being named can't be placed above or below 0.30 ({f})."}}
OTHER_WAY = {"H_Adds": "The link runs the other way: of two brands searched for equally, AI named the less known one more.", "H_Cheap": "The link runs the other way: at the same familiarity, AI named the cheaper brands more.",
             "H_Liked": "The link runs the other way: at the same familiarity, AI named the less liked brands more.", "H_Old": "The link runs the other way: at the same familiarity, AI named the younger brands more.",
             "H_Searched": "The link runs the other way: at the same familiarity, AI named the less searched brands more.", "H_Known": "The link runs the other way: better-known brands are named less."}
ONE = "The main interval passes, but it rests on one question ({q}), so it doesn't count as confirmed."
# the two main tests read together; every other pair gets no extra line
BOTH = {("FALSIFIED", "SEARCHES"): "For these brands, search counts were the better guide, and a survey added less than 0.30 to them.",
        ("UNDETERMINED", "SEARCHES"): "For these brands, search counts were the better guide. Whether a survey adds a little stays open.",
        ("CONFIRMED", "SEARCHES"): "For these brands, search counts were the better guide, and a survey still added something.",
        ("CONFIRMED", "UNDETERMINED"): "Both tell something. Neither can be called the better guide.",
        ("CONFIRMED", "KNOWN"): "For these brands, the survey was the better guide."}
ALWAYS = "Three AIs, 17 questions, {n} answers, web search off, {when}. The study has no sales figures and says nothing about sales. No single brand gets a verdict."
WIDE = 1.5                           # an interval this wide means that the allowance for noise broke down


def figures(t, v):
    if not v["intervals"]:
        return "too few brands"
    r, lo, hi = v["intervals"][0]
    lo2, hi2 = min(i[1] for i in v["intervals"]), max(i[2] for i in v["intervals"])
    s = ("a difference of " if t == "H_Closer" else "") + f"{r:.2f}, 95% interval {lo:.2f} to {hi:.2f}"
    if len(v["intervals"]) > 1:
        what = "searches" if t == "H_Closer" else "what is held equal"
        s += f"; the noise in {what} can't be allowed for, because naming follows it too closely" if hi2 - lo2 > WIDE else f"; {lo2:.2f} to {hi2:.2f} when the noise in {what} is allowed for"
    return (s + f"; {v['brands']} brands").replace("-", "\u2212")


def one(t, lab, v):
    out = T[t][lab].format(f=figures(t, v))
    if "the link runs the other way" in v["note"]:
        out += " " + OTHER_WAY[t]
    if "it rests on one question" in v["note"]:
        out += " " + ONE.format(q=v["note"].split("question: ")[1].split(";")[0])
    return out


def outcome(r, n=None, when="December 2026 to February 2027"):
    """The text for readers, from the scorer's file."""
    V = r["verdicts"]
    L = ["# Known by people, named by AI: the result", ""]
    if any(x < K.MIN_ANSWERED for x in r["answered"].values()):
        L += ["One AI gave under 90% of its answers, so nothing can be concluded. The figures are printed for the record.", ""]
    for t in K.PRIMARY + K.SECONDARY:
        L += [f"**{'Main question' if t in K.PRIMARY else 'Beside it'} (`{t}`, {V[t]}).** " + one(t, V[t], r["tests"][t]), ""]
        if t == K.PRIMARY[-1] and (V["H_Adds"], V["H_Closer"]) in BOTH:
            L += [BOTH[V["H_Adds"], V["H_Closer"]], ""]
    if r["questions_left_out"]:
        L += ["Left out for missing answers: " + ", ".join(r["questions_left_out"]) + ".", ""]
    n = n or round(sum(r["answered"].values()) * K.N_CALLS / len(K.MODELS))
    return "\n".join(L + [ALWAYS.format(n=f"{n:,}", when=when)])


def gate_text(g):
    c = g.get("corrected")
    f = lambda x: "1.00 or more" if x >= 1 else f"{x:.2f}"      # noqa: E731
    link = f"a link of {f(c[0])}, 95% interval {f(c[1])} to {f(c[2])}, after allowing for noise" if c else ""
    return GATE[g["result"]].format(link=link, both=g.get("brands_with_both_numbers", 0), brands=g["brands_used"], questions=g["questions"], agreement=f"{g.get('pull_1_with_pull_2', 0):.2f}")


if __name__ == "__main__":
    if sys.argv[1:] == ["--gate"]:
        g = json.loads((K.DATA / "v79_gate.json").read_text(encoding="utf-8"))
        print(g["result"] + "\n" + gate_text(g))
        sys.exit()
    for k, v in GATE.items():
        print("GATE", k, "|", v)
    for t in T:
        for k, v in T[t].items():
            print(t, k, "|", v)
