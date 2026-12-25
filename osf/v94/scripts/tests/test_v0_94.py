"""Made-up answers only. python3 -B test_v0_94.py"""
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import config_v0_94 as K
import favorites_v0_94 as F
import power_v0_94 as P
import score2_v0_94 as S2
import score_v0_94 as S

SETS = np.repeat(np.arange(4), 12)


def rows(Y, drop=0, rng=None):
    out = []
    for c, y in Y.items():
        for j in range(48):
            for k, m in enumerate(K.AIS):
                if not (drop and rng.random() < drop):
                    out.append({"category": c, "set": K.SETS[SETS[j]], "question": f"{c}-{j:02d}", "model": m, "brands": [f"b{i}" for i in np.flatnonzero(y[:, j, k])]})
    return out


class V94(unittest.TestCase):
    def test_a_favorite_by_hand(self):
        """b0: AI 0 names it always, the others in the first 6 of each 12 -> lead 50 points everywhere"""
        y = np.zeros((3, 48, 3))
        y[0, :, 0] = 1
        y[0, np.arange(48) % 12 < 6, 1:] = 1
        y[1] = 1
        f = F.finds(y, SETS)
        self.assertEqual(len(f), 6)
        self.assertTrue(all(x[:2] == (0, 0) and abs(x[3] - .5) < 1e-9 and abs(x[4] - .5) < 1e-9 for x in f))

    def test_border_of_a_find_and_one_set_only(self):
        y = np.zeros((1, 48, 3))
        y[0, 36:, 2] = 1                                                    # only in the last set: found in 3 splits, gone in their other half
        f = F.finds(y, SETS)
        self.assertEqual([(x[3], x[4]) for x in f], [(.5, 0)] * 3)
        z = np.zeros((1, 40, 3))                                            # 10 questions a set: 2 of 10 more is exactly 20 points
        z[0, np.arange(40) % 10 < 2, 1] = 1
        self.assertEqual(len(F.finds(z, np.repeat(np.arange(4), 10))), 6)

    def test_words(self):
        self.assertEqual([F.word(.1, .2, 8), F.word(.02, .0999, 8), F.word(.05, .1, 8), F.word(.2, .3, 7), F.word(None, None, 0)],
                         ["THEY REPEAT", "THEY DON'T REPEAT", "CAN'T TELL", "CAN'T TELL", "CAN'T TELL"])

    def test_two_scorers(self):
        for i, (_, *w) in enumerate(P.WORLDS):
            for drop in (0, 0.03):
                rng = np.random.default_rng(i)
                R = rows({f"c{j:02d}": P.category(rng, *w)[0] for j in range(10)}, drop, rng)
                a, t, fav = S.score(R)
                b = S2.work([(r["category"], r["set"], r["question"], r["model"], r["brands"]) for r in R])
                self.assertEqual((a["word"], a["categories"], a["beside"]["finds"] if a["beside"] else 0), (b[0], b[4], b[5]))
                for u, v in zip((a["lead_left"], a["low"], a["high"]), b[1:4]):
                    self.assertTrue(v is None or abs(u - v) < 1e-9)
                self.assertEqual(len(t), b[5])

    def test_short_category_leaves(self):
        y = P.category(np.random.default_rng(1), *P.WORLDS[5][1:])[0]
        R = [r for r in rows({"a": y, "b": y}) if not (r["category"] == "a" and r["set"] == "openai" and int(r["question"][-2:]) < 27 and r["model"] == K.AIS[0])]
        C, left = S.cubes(R)
        self.assertEqual((list(C), left), (["b"], ["a"]))

    def test_order_of_brands_and_rows_changes_nothing(self):
        rng = np.random.default_rng(3)
        R = rows({f"c{j}": P.category(rng, *P.WORLDS[4][1:])[0] for j in range(9)})
        a = S.score(R)[0]
        b = S.score([R[i] for i in rng.permutation(len(R))])[0]
        self.assertEqual(a["word"], b["word"])
        self.assertAlmostEqual(a["lead_left"], b["lead_left"], places=12)


if __name__ == "__main__":
    unittest.main()
