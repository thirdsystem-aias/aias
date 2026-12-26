#!/usr/bin/env python3
"""v0.75, third version of the paper and the report (Entry 12 of DEVIATIONS.md). It takes the place of after_check_v0_75.py in the chain: it runs that
program unchanged and then puts in the passages below. Same usage, with the figures that kinds_after_v0_75.py has written beside this file:

  after_kinds_v0_75.py --data DATA --out OUT --chart FILE [--released] [--final]

Three things change. Section 3.8 of the paper compares every pair of kinds of question in the bank, and sections 4 and 2.11 name it. The sentence on Kishore
(2026) says that its data are simulated. The report's advice on kinds of question carries the new figure. No verdict, bar, registered figure, chart or
margin changes. The second version stays in OUT/before_entry_12."""
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import after_check_v0_75 as K  # noqa: E402

M = K.M
F = json.loads((HERE / "kinds_after_figures.json").read_text(encoding="utf-8"))
r = lambda x, n=0: M.V.rnd(x, n)      # noqa: E731
PART = {"need": "Need", "occasion": "Occasion", "budget": "Budget", "buyer": "Buyer", "form": "Wording"}
B, W, TOP = F["low_cost_against_ready_to_pay_more"], F["two_writers"], F["largest"]
WIDE = next(p for p in F["pairs"] if p["a"] == "low cost" and p["b"] == "ready to pay more")
BY = {c: v["moves"]["budget: low cost / ready to pay more"][0] for c, v in F["pairs_by_category"].items()}
CAR = F["pairs_by_category"]["Car insurance"]


def facts():
    """The words below hold only while these are true."""
    above = [p for p in F["pairs"] if p["p_18"] < .05]
    assert F["brands"] == 38 and [p["part"] for p in above] == ["need"] * 2 + ["budget"] * 3 and all("not what everybody picks" == p["b"] for p in above[:2])
    assert WIDE["move"] == TOP["largest_of_18"] > TOP["chance_for_the_largest_of_18"][3]
    assert sorted(BY.values())[0] == BY["Car insurance"] < 10 and CAR["largest_of_18"] == CAR["moves"]["need: quality / found in any state"][0]
    assert all(p["move"] < 9 for p in F["pairs"] if p["part"] in ("occasion", "buyer", "form"))
    assert max(F["each_budget_against_the_other_writers_28"], key=F["each_budget_against_the_other_writers_28"].get) == "low cost"


def table():
    rows = ["| Part | The two kinds of question | Move | Chance alone | P for 18 pairs |", "|:----------|:------------------------------------------------------------|---:|:-----------|:-----------|"]
    for p in sorted(F["pairs"], key=lambda p: -p["move"]):
        q = p["p_18"]
        rows.append(f"| {PART[p['part']]} | {p['a']}; {p['b']} | {r(p['move'])} | {r(p['chance'][0])} ({r(p['chance'][1])} to {r(p['chance'][2])}) | " + ("under 0.001" if q < .001 else r(q, 3) if q < .0995 else r(q, 2) if q < .995 else "1.00") + " |")
    return "\n".join(rows)


def section():
    lo, mid, hi = (F["each_budget_against_the_other_writers_28"][k] for k in ("low cost", "middle price", "ready to pay more"))
    d, up = B["down_most"], B["up_most"]
    size, gap = F["typical_size_with_chance_taken_out"], F["interval_brands_and_questions_drawn_again"]["difference"]
    c = TOP["chance_for_the_largest_of_18"]
    return f"""**Kinds of question inside the bank (added in the third version).** The bank has one writer, and all its questions were asked on the same days. So it can show how far a brand moves when only the kind of question changes. Its five parts have 16 levels, which make 18 pairs of levels of one part. The table lists all 18, so that none is picked. Each row compares the 9 or 12 questions a category of one level with those of the other, for the same 38 brands.

Chance alone was worked out by giving the 36 questions of a category each other's levels at random, 10,000 times. The column shows the median of these deals and the range of 95% of them. The effects of all five parts are in these deals, so small effects are judged strictly. The last column allows for a look at 18 pairs. It says how often the pair that stands out most in a deal stands out as much as this one.

Table: The median move of a brand between two kinds of question of the bank, in points. Post hoc, 38 brands.

{table()}

The budget moves brands most. Between questions that want to keep the cost low and questions ready to pay more, the median move is {r(WIDE['move'])} points. This is the largest of the 18, and the largest of 18 pairs is {r(c[0])} points by chance alone ({r(c[1])} to {r(c[2])}). No deal in 10,000 went above {r(c[3])}. The figure does not hang on the cut: with 5%, 20% or 30% in place of 10% it is {r(B['by_cut']['0.05'][1])}, {r(B['by_cut']['0.2'][1])} or {r(B['by_cut']['0.3'][1])}. Within single models it is {r(min(B['by_model'].values()))} to {r(max(B['by_model'].values()))}. The other two pairs of budgets stand above chance as well, and so do two of the six pairs of needs, both with the need for something "that isn't what everybody else picks". The occasion and the wording show nothing above chance. The three kinds of buyer do not either on this yardstick. With the budget's and the need's share taken out, buyers in their thirties and in their sixties differ by {r(next(p['move'] for p in F['pairs'] if p['a'] == 'thirties'))} points, where chance gives {r(F['other_three_parts_with_budget_and_need_taken_out']['buyer: thirties / sixties'][1])} (P {r(F['other_three_parts_with_budget_and_need_taken_out']['buyer: thirties / sixties'][2], 2)}, for the nine pairs that are left).

The direction is what a buyer would expect. {d[0][0]} is named in {d[0][1]}% of the answers to low-cost questions and in {d[0][2]}% when the buyer is ready to pay more. For {up[0][0]} the figures are {up[0][1]}% and {up[0][2]}%. So this is no error of the models. It shows how much of a brand's share belongs to the budget named in the question.

The budget does not lead everywhere. By category the same comparison gives {r(BY['Skincare'])} points in skincare, {r(BY['Makeup'])} in makeup, {r(BY['Premium spirits'])} in premium spirits and {r(BY['Hotels'])} in hotels, and only {r(BY['Car insurance'])} in car insurance. There the need moves brands most: {r(CAR['largest_of_18'])} points between quality and a company found in any state. (In the two services the brands are those in 10% or more of the bank's answers.)

**Two writers of the same kind of question.** The two other authors had each written two questions on the same seven subjects a category. Their sets lie {r(W['move'])} points apart in the median. Chance alone gives {r(W['chance_dealt_within_subject'][0])} ({r(W['chance_dealt_within_subject'][1])} to {r(W['chance_dealt_within_subject'][2])}) when the questions on each subject are dealt to the two at random (P {r(W['p_within_subject'], 3)}). So these two writers differ by a little more than chance. The move between the two budgets is larger by {r(WIDE['move'] - W['move'])} points ({r(gap[1])} to {r(gap[2])} when brands and questions are drawn again). With the part that chance explains taken out, the typical size (root mean square) is {r(size['low cost / ready to pay more'])} points for the two budgets and {r(size['two writers'])} for the two writers.

**What these two figures do not show.** They compare one contrast of kinds with one pair of writers. Both writers are AI models that followed the same rules, and people could differ more. Nor does the budget alone explain why the bank and the other authors' questions differ. Set beside those 28, the bank's low-cost questions alone are {r(lo)} points away, its middle-price questions {r(mid)} and those ready to pay more {r(hi)}."""


def main():
    out = Path(sys.argv[sys.argv.index("--out") + 1]).resolve()
    keep = out / "before_entry_12"
    if keep.exists():
        M.A.stop("this has run already")
    facts()
    first = M.main

    def report_then_paper():
        """after_check has set its own line of advice by now: it is replaced before the report is built"""
        do = M.C.DO["F"]
        i = [n for n, x in enumerate(do) if "It's only a hint." in x]
        if len(i) != 1:
            M.A.stop("the second version's advice isn't there")
        M.C.CODE = "TS-BR-v0.75-r3"
        do[i[0]] = (f"More questions of one kind won't close this gap. Ask which kinds are behind the score. In later checks (no tests), asking for low cost or for something better put the same brands {r(WIDE['move'])} points apart. "
                    f"Two AI models writing one kind of question ended {r(W['move'])} apart. Chance gives {r(WIDE['chance'][0])}.")
        M.A.AUTHOR = M.swap(M.A.AUTHOR, "The advice on another kind of question is new in this second version. ", "The advice on kinds of question came with the second version, and the 33 points with this third one. ", "AUTHOR")
        first()
    assert r(WIDE["move"]) == "33" and r(WIDE["chance"][0]) == r(W["chance_dealt_within_subject"][0])
    M.main = report_then_paper
    K.main()

    t = (out / "PAPER.md").read_text(encoding="utf-8")
    p = lambda o, n: M.swap(t, o, n, "PAPER.md")      # noqa: E731
    old = t
    t = p("Working paper, second version, 25 December 2026", "Working paper, third version, 25 December 2026")
    t = p("Kishore (2026) applied it to models that rate written requests. Repeated runs agreed at 0.91 to 0.94, while the coefficient over all sources of error was 0.74.",
          "Kishore (2026) explains it for models that rate written requests, in a tutorial with simulated data. In that made-up example repeated runs agree at 0.91 to 0.94, while the coefficient over all sources of error is 0.74.")
    t = p("**Single brands.** For ", section() + "\n\n**Single brands.** For ")
    t = p("and the bank was also asked on other days.", "and the bank was also asked on other days. The third version adds a firmer figure from inside the bank, with one writer and the same days. "
          f"The budget named in the question moves the same brands by {r(WIDE['move'])} points in the median (Section 3.8, post hoc). A share of answers belongs to the kinds of question behind it, and a report should name them and their mix.")
    t = p(" with a change to Section 6 (Entry 11).", " with a change to Section 6 (Entry 11). This third version adds the comparison of all kinds of question in the bank to Sections 3.8 and 4, and corrects the sentence on Kishore (2026) in Section 1 (Entry 12).")
    t = p("and a further one wrote the second version.", "and two further ones wrote the second and the third version.")
    keep.mkdir()
    shutil.copy(out / "PAPER.md", keep / "PAPER.md")
    assert t != old
    (out / "PAPER.md").write_text(t, encoding="utf-8")
    print("third version")


if __name__ == "__main__":
    main()
