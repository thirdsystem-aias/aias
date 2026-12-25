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
import score3_v1_45 as S3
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


# as v0.80 writes them: the name as printed, without the ~ of the codes; an empty brand is no brand
JOINS = [{"category": c, "name": "b7", "brand": "B8"} for c in K.CATEGORIES] + [{"category": c, "name": "b14", "brand": ""} for c in K.CATEGORIES] + [{"category": "jeans", "name": "b21", "brand": "~b28"}]
TIES = [{"brand": "B3"}]


class T(unittest.TestCase):
    def test_three_scorers_agree(self):
        for seed, w, d in ((1, 0, 0), (2, 0.5, 0), (3, 0.6, 60), (4, 1.0, 100), (5, 1.6, 20), (6, 0.5, 250), (7, 0.5, 700)):
            rows = coded(seed, w, d)
            a = json.loads(json.dumps(S1.score(rows, JOINS, TIES), default=float))
            self.assertTrue(S2.same(a, S2.score(rows, JOINS)), seed)
            self.assertEqual(S3.differences(a, S3.score(rows, JOINS, TIES)), [], seed)

    def test_joins_are_applied_as_v0_80_applies_them(self):
        """The file has the plain name; the codes have it with ~. A joined name counts once an answer."""
        rows = coded(21, 0.5)
        by_hand = []
        for r in rows:
            new = [{"~b7": "B8", "~b14": "", "~b21": "~b28" if r["category"] == "jeans" else "~b21"}.get(b, b) for b in r["brands"].split("|")]
            by_hand.append({**r, "brands": "|".join(b for b in dict.fromkeys(new) if b)})
        for f in (lambda x, j: S1.score(x, j, []), S2.score, S3.score):
            self.assertEqual(json.dumps(f(rows, JOINS), default=float), json.dumps(f(by_hand, []), default=float))
            self.assertNotEqual(json.dumps(f(rows, JOINS), default=float), json.dumps(f(rows, []), default=float))

    def test_a_brand_at_exactly_ten_percent_stays(self):
        """12, 12, 10 and 10 questions; T is named in 1, 5, 3 and 4 answers: (1/36 + 5/36 + 3/30 + 4/30) / 4 is 0.1. U has one answer less."""
        rows = []
        for c in K.CATEGORIES:
            for i, (s, n, t) in enumerate(zip(K.SETS, (12, 12, 10, 10), (1, 5, 3, 4))):
                for q in range(n):
                    for j, m in enumerate(K.MODELS):
                        a = q * 3 + j
                        rows.append({"category": c, "set": s, "question": f"{c}-{s}-{q:02d}", "model": m, "brands": "|".join(["A", "B", "C"][: 1 + (a + i) % 3] + ["D"] * (a % 4 == i) + ["T"] * (a % n < t and a < n) + ["U"] * (0 < a < t))})
        one = S1.score(rows, [], [])
        self.assertEqual(one["by_category"]["jeans"]["brands"], 5)                                   # A, B, C, D and T
        a = json.loads(json.dumps(one, default=float))
        self.assertTrue(S2.same(a, S2.score(rows, [])))
        self.assertEqual(S3.differences(a, S3.score(rows, [])), [])
        self.assertEqual(S3.score(rows)["by_category"]["jeans"]["brands"], 5)

    def test_a_category_that_v0_80_cannot_use_is_out(self):
        rows = [r for r in coded(22, 0.5) if not (r["category"] == "jeans" and r["model"] == K.MODELS[0] and r["question"][-2:] == "03")]
        self.assertEqual(S1.score(rows, [], [])["categories"], 16)                                   # 44 of 48
        gone = [r for r in rows if not (r["question"] == "jeans-grid-04" and r["model"] == K.MODELS[0])]
        self.assertEqual(S1.score(gone, [], [])["categories"], 15)                                   # 43 of 48
        self.assertEqual(S3.score(gone)["categories"], 15)
        self.assertTrue(S2.same(S1.score(gone, [], []), S2.score(gone, [])))

    def test_rows_in_any_order(self):
        rows = coded(23, 0.7, 60)
        r = np.random.default_rng(1)
        for f in (lambda x, j, t: S1.score(x, j, t), lambda x, j, t: S2.score(x, j), S3.score):
            want = json.dumps(f(rows, JOINS, TIES), default=float)
            for _ in range(3):
                self.assertEqual(json.dumps(f([rows[i] for i in r.permutation(len(rows))], [JOINS[i] for i in r.permutation(len(JOINS))], TIES), default=float), want)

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
        for left in ([], [r for r in rows if r["model"] != K.MODELS[2]], [r for r in rows if r["set"] != "google"], [r for r in rows if r["category"] == "jeans"], [r for r in rows if r["category"] in ("jeans", "makeup")]):
            self.assertEqual(S1.score(left, [], [])["H_Writers"]["label"], "UNDETERMINED")
            self.assertEqual(S3.differences(json.loads(json.dumps(S1.score(left, [], []), default=float)), S3.score(left)), [])
            self.assertEqual(S2.score(left, [])["H_Writers"][3], "UNDETERMINED")
        left = [r for r in rows if r["category"] != "jeans"]
        self.assertEqual(S1.score(left, [], [])["categories"], 15)
        self.assertTrue(S2.same(S1.score(left, [], []), S2.score(left, [])))

    def test_the_three_numbers_are_one_ratio(self):
        """Section 3 of the registration: with 12 questions in every set, all three are 1/3 less a multiple of one ratio."""
        for w in (0, 0.5, 1.5):
            x = M.category(np.random.default_rng(int(10 * w) + 1), w, 1.2)
            k, d = S.keep(x), S.misses(x)
            r = np.mean([y[k].var(1, ddof=1).mean() for y in x.values()]) / d["one"]
            for h, times in zip(K.NUMBERS, (7, 4, 10)):
                self.assertAlmostEqual(S.gains(d)[h], 1 / 3 - times * r / 72)

    def test_doubling(self):
        """The credit for doubling equals the fall in one writer's expected miss from 12 to 24 questions."""
        x = M.category(np.random.default_rng(3), 0.8, 1.2)
        k = S.keep(x)
        v = np.mean([y[k].var(1, ddof=1).mean() for y in x.values()])
        self.assertAlmostEqual(S.misses(x)["twice"], v / 12 - v / 24)


if __name__ == "__main__":
    unittest.main()
