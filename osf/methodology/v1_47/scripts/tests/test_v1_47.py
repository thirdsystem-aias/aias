"""Tests on made-up answers in the form of v0.80's coded file. No real answer is opened."""
import pathlib
import sys
import unittest

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import code_traits_v1_47 as C          # noqa: E402
import config_v1_47 as K               # noqa: E402
import made_up_v1_47 as U              # noqa: E402
import model_v1_47 as M                # noqa: E402
import score2_v1_47 as S2              # noqa: E402
import score_v1_47 as S                # noqa: E402

T = S.traits()


def coded(seed, price=1.5, outside=1.0, drop=0.0, writer=0.6):
    """A coded file: rows with names, in a random order, some of them with a spelling that has to be joined."""
    rng, rows = np.random.default_rng(seed), []
    for c in dict.fromkeys(r["category"] for r in T):
        Q = [r for r in T if r["category"] == c]
        x = np.array([[float(r[k]) for k in K.TRAITS] for r in Q])
        n = 30
        fame, p = rng.normal(0, 1.6, n), rng.normal(0, price, (2, n))
        own = {s: rng.normal(0, writer, n) for s in K.OURS + K.OTHERS}
        for i, r in enumerate(Q):
            u = fame + x[i, :2] @ p * (outside if r["set"] in K.OTHERS else 1) + own[r["set"]] + rng.normal(0, 0.9, n)
            for m in K.MODELS:
                if rng.random() < drop:
                    continue
                five = np.argsort(-(u + rng.gumbel(0, 0.5, n)))[:5]
                names = ["~brand three" if b == 3 and rng.random() < 0.5 else "" if b == 29 else f"Brand {b}" for b in five]
                rows.append({"category": c, "set": r["set"], "question": r["question"], "model": m, "brands": "|".join(names)})
    rng.shuffle(rows)
    return rows, [{"category": c, "name": "brand three", "brand": "Brand 3"} for c in dict.fromkeys(r["category"] for r in T)]


class Test(unittest.TestCase):
    def test_traits_file(self):
        self.assertEqual(C.table()[1], (K.PREREG / "traits_v1_47.csv").read_text(encoding="utf-8"))
        self.assertEqual(len(T), 768)
        g = [r for r in T if r["set"] == "grid"]
        self.assertEqual([sum(int(r[k]) for r in g) for k in K.TRAITS], [64, 64, 48, 48, 48, 64])

    def test_two_scorers(self):
        seen = set()
        for seed in range(40):
            rows, joins = coded(seed, *[(1.5, 1.0), (0, 0), (1.5, 0.4), (0.8, 1.0), (2.5, 1.0)][seed % 5], drop=[0, 0.02, 0.10][seed % 3], writer=[0.6, 2.0][seed % 2])
            one, two = S.everything(S.joined(rows, joins), T)[0], S2.score(rows, joins, T)
            self.assertEqual(S2.differences(one, two), [], seed)
            seen |= {one["H_Traits_Help"], one["H_Beats_Same_Kind"], one["H_Margin"]}
        self.assertEqual(seen, {"CONFIRMED", "FALSIFIED", "UNDETERMINED"})

    def test_table_names_its_categories(self):
        rows, joins = coded(5)
        t = S.everything(S.joined(rows, joins), T)[1]
        self.assertEqual({r["category"] for r in t}, {r["category"] for r in T})
        self.assertTrue({"brand", "seen", "model", "brand_average", "category_average", "same_kind", "margin"} <= set(t[0]))

    def test_order_does_not_matter(self):
        rows, joins = coded(7)
        a = S.everything(S.joined(rows, joins), T)[0]
        b = S.everything(S.joined(rows[::-1], joins), T)[0]
        self.assertEqual({k: v for k, v in a.items() if k.startswith("H_")}, {k: v for k, v in b.items() if k.startswith("H_")})
        self.assertAlmostEqual(a["cut_against"]["average"]["low"], b["cut_against"]["average"]["low"], places=9)

    def test_joined(self):
        r = S.joined([{"category": "jeans", "brands": "~levis|Levi's|~a shop"}], [{"category": "jeans", "name": "~levis", "brand": "Levi's"}, {"category": "jeans", "name": "a shop", "brand": ""}])
        self.assertEqual(r[0]["names"], ["Levi's"])

    def test_too_little(self):
        rows, joins = coded(3, drop=0.4)
        v = S.everything(S.joined(rows, joins), T)[0]
        self.assertEqual({v["H_Traits_Help"], v["H_Beats_Same_Kind"], v["H_Margin"]}, {"UNDETERMINED"})
        self.assertEqual(S2.score(rows, joins, T)["H_Traits_Help"], "UNDETERMINED")

    def test_shrink(self):
        x = np.array([[1.0], [0.0]])
        level, part = M.fit(x, np.array([[1.0], [0.0]]), 0.5)
        self.assertAlmostEqual(part[0, 0], 0.5)          # half a sum of squares against a weight of a half
        self.assertAlmostEqual(level[0], 0.25)

    def test_student(self):
        self.assertAlmostEqual(S2.t975(15), 2.13145, places=4)

    def test_made_up_fame_fails(self):
        D, w = U.load(), U.BASE | U.WORLDS["fame alone"]
        v = M.verdicts({c: M.category(*U.answers(q, w, np.random.default_rng([1, i]))) for i, (c, q) in enumerate(D.items())})
        self.assertEqual(v["H_Traits_Help"], "FALSIFIED")


if __name__ == "__main__":
    unittest.main()
