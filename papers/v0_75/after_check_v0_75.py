#!/usr/bin/env python3
"""v0.75, second version of the paper and the report (Entry 11 of DEVIATIONS.md). It takes the place of after_score_v0_75.py in the chain: it runs that
program unchanged and then puts in the passages below. Same usage:

  after_check_v0_75.py --data DATA --out OUT --chart FILE [--released] [--final]

Three things change. Section 1 of the paper names outside studies that the first version did not have, and says exactly what was not found. The advice on
whose questions to ask for, in the paper and in the report, names the kind of question as well as the author, with a post hoc check that is worked out here.
The paper says that this is its second version. No verdict, bar, registered figure, table or chart changes. The first version stays in OUT/before_entry_11."""
import argparse
import csv
import json
import shutil
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import after_score_v0_75 as M  # noqa: E402

CONSUMER, CUT, DRAWS, SEED = M.CONSUMER, M.CUT, 4000, 517


def figures(data):
    """Median move, in points, between the bank and each of the two other authors, and between these two, for the 38 brands of Section 3.8."""
    read = lambda p: list(csv.DictReader(open(p, encoding="utf-8", newline="")))      # noqa: E731
    units = {c: [b["unit"] for b in read(M.V.STUDY / "prereg/brands_v0_75.csv") if b["category"] == c and b["judged"] == "1"] for c in CONSUMER}
    bank, others = {}, {}
    for r in read(data / "v75_coded.csv"):
        if r["category"] in units and r["kind"] == "bank":
            for u in units[r["category"]]:
                bank.setdefault((r["category"], r["question"], u), []).append(u in r["named"].split("|"))
    for r in read(M.V.STUDY / "prereg/other_questions_v0_75.csv"):
        if r["category"] in units:
            others.setdefault((r["category"], r["question"], r["unit"]), []).append(float(r["rate"]))

    def table(d, keep):
        out = []
        for c in CONSUMER:
            qs = sorted({k[1] for k in d if k[0] == c and keep(k[1])})
            out.append(np.array([[np.mean(d[c, q, u]) for q in qs] for u in units[c]]))
        return out
    sets = table(bank, lambda q: True), table(others, lambda q: q.startswith("P0-")), table(others, lambda q: not q.startswith("P0-"))
    assert [{t.shape[1] for t in s} for s in sets] == [{36}, {14}, {14}]
    m = lambda s: np.concatenate([t.mean(1) for t in s])      # noqa: E731
    b, x, y = map(m, sets)
    keep = (b + (x + y) / 2) / 2 >= CUT
    move = lambda p, q, k: 100 * float(np.median(np.abs(p - q)[k]))      # noqa: E731
    rng, d = np.random.default_rng(SEED), []
    ends = np.cumsum([0, *(len(units[c]) for c in CONSUMER)])
    for _ in range(DRAWS):                          # brands and questions are drawn again within each category
        new, k = [[], [], []], []
        for j in range(len(CONSUMER)):
            i = rng.integers(0, len(sets[0][j]), len(sets[0][j]))
            for l_, s in zip(new, sets):
                l_.append(s[j][i][:, rng.integers(0, s[j].shape[1], s[j].shape[1])])
            k.append(keep[ends[j]:ends[j + 1]][i])
        k, (p, q, r) = np.concatenate(k), map(m, new)
        d.append((move(p, q, k) - move(q, r, k), move(p, r, k) - move(q, r, k)))
    lo, hi = np.percentile(d, [2.5, 97.5], axis=0)
    out = {"brands": int(keep.sum()), "bank_first": move(b, x, keep), "bank_second": move(b, y, keep), "first_second": move(x, y, keep)}
    for i, n in enumerate(("first", "second")):
        out[f"bank_{n}_minus_first_second"] = [out["bank_" + n] - out["first_second"], float(lo[i]), float(hi[i])]
    out["by_category"] = {M.CATS[c]: [int(k.sum()), *(move(p, q, k) for p, q in ((b, x), (b, y), (x, y)))] for j, c in enumerate(CONSUMER) for k in [keep & (np.arange(len(keep)) >= ends[j]) & (np.arange(len(keep)) < ends[j + 1])]}
    return out


RELATED = """Five other studies come near to this question, each with another quantity or another aim. Żatuchin (2026b) crosses 20 brands, eight languages, three systems and 15 prompts and splits an automatic score of tone. The language of the question accounts for 26% of its variance and the brand for 1%, and the language share falls to 5% without English. Żatuchin (2026a) splits the number of brands that an answer names. Over 250 questions and three systems, 84% of that variance lies between combinations of question and system, and 16% between runs. Busch-Geertsema et al. (2026) asked three search assistants 200 prompts, 50 times each. Two runs of one prompt opened with a different item 32% of the time, and how well runs agree depended mainly on the prompt. Tannenbaum (2026) looks at the first brand in answers to four monitored questions. Two answers shared it 21% of the time with the same question and model, and 2% with the same model and another question. Żatuchin (2026c) comes closest, because it reports how often each of 50 brands is named, over 250 questions, three systems and five runs. The type of question changes the odds of being named, and the variance is not split. No study was found that splits the variance of the rate at which a brand is named by question, model and run. The search was short."""

REFS = [("Brennan, R. L. (2001).", "Busch-Geertsema, B., Selby, D. A., & Vollmer, S. (2026). Ask again: Answer-list instability in generative engines. *arXiv preprint* arXiv:2611.30819.", "González Castro, P. U. (2026)."),
        ("Sielinski, R. (2026).", "Tannenbaum, B. (2026). Is there a \"17\" for brands? Category-specific brand associations in real consumer AI prompts. *arXiv preprint* arXiv:2612.11509.", "Wilson, E. B. (1927).")]
LAST = ["Żatuchin, D. (2026a). The Dice Roll Method: A standardized protocol for repeated-query auditing of large language model brand recommendations. *arXiv preprint* arXiv:2609.04047v2.",
        "Żatuchin, D. (2026b). Query language sensitivity in automated sentiment scores of LLM responses. *arXiv preprint* arXiv:2607.13304v2.",
        "Żatuchin, D. (2026c). Who owns the AI recommendation? A multi-industry empirical map of brand category ownership across large language models. *arXiv preprint* arXiv:2606.23057v2."]


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--data", type=Path, required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--chart", type=Path, required=True)
    a.add_argument("--released", action="store_true"), a.add_argument("--final", action="store_true")
    a = a.parse_args()
    out, keep = a.out.resolve(), a.out.resolve() / "before_entry_11"
    if keep.exists():
        M.A.stop("this has run already")
    F, r = figures(a.data.resolve()), lambda x, n=0: M.V.rnd(x, n).replace("-", "\u2212")      # noqa: E731
    one, two, both = r(F["bank_first"]), r(F["bank_second"]), r(F["first_second"])
    gap, lo, hi = F["bank_first_minus_first_second"]

    # the report: one line of advice, its code, and when the line was written
    M.C.CODE = "TS-BR-v0.75-r2"
    old = "More questions of the same kind won't close this gap. Ask for questions from another source as well."
    if M.C.DO["F"].count(old) != 1:
        M.A.stop("the report's advice isn't the registered one")
    M.C.DO["F"][M.C.DO["F"].index(old)] = (f"More questions of the same kind won't close this gap. Ask for another kind of question too, from another source. In a later check (no test), two AI models writing under the same rules ended {both} points apart, "
                                           f"and our set, of another kind, {one} and {two} points from theirs. It's only a hint.")
    M.A.AUTHOR = "The advice on another kind of question is new in this second version. " + M.A.AUTHOR
    M.main()                                        # the first version's program, unchanged

    skin = F["by_category"]["Skincare"]
    assert lo < 0 < hi and skin[1] < skin[3] and F["bank_second_minus_first_second"][1] > 0

    # the paper
    t = first = (out / "PAPER.md").read_text(encoding="utf-8")
    p = lambda o, n: M.swap(t, o, n, "PAPER.md")      # noqa: E731
    t = p("Working paper, 25 December 2026", "Working paper, second version, 25 December 2026")
    t = p(" No study was found that splits a brand's share of answers by question, model and run on a balanced set of questions. The search was short.\n\nThis paper does so for the inclusion rate, the share of answers that name a brand.",
          "\n\n" + RELATED + "\n\nThis paper does so on a balanced set of questions. It calls that rate the inclusion rate, the share of answers that name a brand.")
    t = p("corrected some sentences (`DEVIATIONS.md`, Entry 10).", "corrected some sentences (`DEVIATIONS.md`, Entry 10). This second version adds five outside studies to Section 1, and a post hoc check on the kind of question to Section 4 with a change to Section 6 (Entry 11).")
    t = p("Questions by more than one author may help more than further questions by the same one.",
          f"Questions of another kind, and by another author, may help more than further questions of the same kind by the same one. A check added in the second version, post hoc and no test, hints that the kind of question may matter as much as its author, or more: for the {F['brands']} brands of Section 3.8, the two other authors, who wrote situations under the same rules, lie {both} points apart in the median, and the bank lies {one} points from the first and {two} from the second. "
          f"For the first author the difference is not firm ({r(gap, 1)} points, 95% interval {r(lo)} to {r(hi)}) and runs the other way in skincare, and the bank was also asked on other days.")
    t = p("The next step is several authors for one bank, people among them, so that the author term is measured on more than three sources and can be brought down by design.",
          "The next step is several authors, people among them, who each write more than one kind of question. Then the author and the kind can be told apart, and the author term is measured on more than three sources and can be brought down by design.")
    t = p("Another one checked the text and its numbers after the result.", "Another one checked the text and its numbers after the result, and a further one wrote the second version.")
    for before, ref, after in REFS:
        if not t.index("\n" + before) < t.index("\n" + after):
            M.A.stop("the references are in another order")
        t = p("\n" + after, "\n" + ref + "\n\n" + after)
    end = "*Journal of the American Statistical Association, 22*(158), 209-212.\n"
    t = p(end, end + "\n" + "\n\n".join(LAST) + "\n")
    keep.mkdir()
    shutil.copy(out / "PAPER.md", keep / "PAPER.md")
    assert t != first
    (out / "PAPER.md").write_text(t, encoding="utf-8")
    (out / "after_check_figures.json").write_text(json.dumps({**F, "columns_by_category": "brands, bank and first author, bank and second author, first and second author", "note": "Post hoc. No verdict."}, indent=1) + "\n", encoding="utf-8")
    print("second version:", json.dumps(F))


if __name__ == "__main__":
    main()
