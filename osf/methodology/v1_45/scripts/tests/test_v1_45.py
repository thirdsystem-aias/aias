"""python3 -B tests/test_v1_45.py -- made-up answers only."""
import json
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import config_v1_45 as K
import inputs_v1_45 as I
import made_up_v1_45 as M
import score2_v1_45 as S2
import score_v1_45 as S1
import stats_v1_45 as S


def coded(seed, writer, drop=0, categories=K.CATEGORIES):
    """Rows in the form of v0.80's coded file."""
    r, rows = np.random.default_rng(seed), []
    for c in categories:
        f, mo = r.normal(0, 1.5, 30), r.normal(0, 0.5, (3, 30))
        for s in K.SETS:
            w = r.normal(0, writer, 30)
            for q in range(12):
                e = r.normal(0, 1.2, 30)
                for j, m in enumerate(K.MODELS):
                    top = np.argsort(-(f + w + e + mo[j] + r.gumbel(0, 1, 30)))[:5]
                    rows.append({"category": c, "set": s, "question": f"{c}-{s}-{q + 1:02d}", "model": m, "brands": "|".join(f"B{b}" if b % 7 else f"~b{b}" for b in top)})
        rows.append({"category": c, "set": "six5", "question": f"{c}-six5-1", "model": K.MODELS[0], "brands": "B1|B2"})
    for i in sorted(r.choice(len(rows), drop, replace=False), reverse=True):
        del rows[i]
    return rows


JOINS = [{"category": "skincare", "name": "~b7", "brand": "B8"}, {"category": "makeup", "name": "~b14", "brand": ""}]


class T(unittest.TestCase):
    def test_two_scorers_agree(self):
        for seed, w, d in ((1, 0, 0), (2, 0.5, 0), (3, 0.6, 60), (4, 1.0, 100), (5, 1.6, 20)):
            rows = coded(seed, w, d)
            a, b = S1.score(rows, JOINS, [{"brand": "B3"}]), S2.score(rows, JOINS)
            self.assertTrue(S2.same(a, b), (seed, a["H_Writers"], b))

    def test_expected_value_is_the_mean_over_draws(self):
        x = M.category(np.random.default_rng(7), 1.0, 1.2)
        k, r, d = S.keep(x), np.random.default_rng(8), S.misses(x)
        for name, q in (("mix12", 4), ("mix6", 2)):
            got = []
            for _ in range(4000):
                e = []
                for t in x:
                    p = np.mean([x[s][k][:, r.choice(12, q, replace=False)].mean(1) for s in x if s != t], axis=0)
                    e.append(((p - x[t][k].mean(1)) ** 2).mean())
                got.append(np.mean(e))
            self.assertAlmostEqual(np.mean(got), d[name], delta=4 * np.std(got) / 4000 ** 0.5)

    def test_words(self):
        self.assertEqual(S.tests({c: x for c, (_, x) in I.cubes(coded(11, 0), []).items()})["H_Writers"]["label"], "FALSIFIED")
        self.assertEqual(S.tests({c: x for c, (_, x) in I.cubes(coded(12, 1.5), []).items()})["H_Writers"]["label"], "CONFIRMED")

    def test_too_few_categories(self):
        rows = coded(13, 1.5, categories=K.CATEGORIES[:13])
        self.assertEqual(S1.score(rows, [], [])["H_Writers"]["label"], "UNDETERMINED")
        self.assertEqual(S2.score(rows, [])["H_Writers"][3], "UNDETERMINED")

    def test_order_of_rows_and_names_makes_no_difference(self):
        rows = coded(14, 0.7)
        turned = [{**r, "brands": "|".join(reversed(r["brands"].split("|")))} for r in reversed(rows)]
        self.assertEqual(json.dumps(S1.score(rows, JOINS, []), default=float), json.dumps(S1.score(turned, JOINS[::-1], []), default=float))

    def test_a_missing_answer_takes_its_question_out(self):
        rows = [r for r in coded(15, 0.5) if not (r["question"] == "jeans-openai-03" and r["model"] == K.MODELS[1])]
        self.assertEqual(I.cubes(rows, [])["jeans"][1]["openai"].shape[1], 11)

    def test_nothing_missing_breaks_it(self):
        rows = coded(16, 1.0)
        for left in ([], [r for r in rows if r["model"] != K.MODELS[2]], [r for r in rows if r["set"] != "google"]):
            self.assertEqual(S1.score(left, [], [])["H_Writers"]["label"], "UNDETERMINED")
            self.assertEqual(S2.score(left, [])["H_Writers"][3], "UNDETERMINED")
        left = [r for r in rows if r["category"] != "jeans"]
        self.assertEqual(S1.score(left, [], [])["categories"], 15)
        self.assertTrue(S2.same(S1.score(left, [], []), S2.score(left, [])))

    def test_both_numbers_are_one_ratio(self):
        """Section 3 of the registration: with 12 questions in every set, both are 1/3 less a multiple of one ratio."""
        for w in (0, 0.5, 1.5):
            x = M.category(np.random.default_rng(int(10 * w) + 1), w, 1.2)
            k, d = S.keep(x), S.misses(x)
            r = np.mean([y[k].var(1, ddof=1).mean() for y in x.values()]) / d["one"]
            self.assertAlmostEqual(S.gains(d)[0], 1 / 3 - 7 * r / 72)
            self.assertAlmostEqual(S.gains(d)[1], 1 / 3 - 10 * r / 72)

    def test_doubling(self):
        """The credit for doubling equals the fall in one writer's expected miss from 12 to 24 questions."""
        x = M.category(np.random.default_rng(3), 0.8, 1.2)
        k = S.keep(x)
        v = np.mean([y[k].var(1, ddof=1).mean() for y in x.values()])
        self.assertAlmostEqual(S.misses(x)["twice"], v / 12 - v / 24)


if __name__ == "__main__":
    unittest.main()
