"""Made-up answers only. python3 -B test_v1_04.py"""
import json
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import config_v1_04 as K
import instead_v1_04 as F
import power_v1_04 as P
import score2_v1_04 as S2
import score_v1_04 as S

SETS = np.repeat(np.arange(4), 12)


def rows(Y, drop=0, rng=None):
    return [{"category": c, "set": K.SETS[SETS[j]], "question": f"{c}-{j:02d}", "model": m, "brands": [f"b{i:02d}" for i in np.flatnonzero(y[:, j, k])]}
            for c, y in Y.items() for j in range(48) for k, m in enumerate(K.AIS) if not (drop and rng.random() < drop)]


def keyed(R):
    return {(r["category"], r["set"], r["question"], r["model"]): r["brands"] for r in R}


def made(n, world, seed=0):
    g = np.random.default_rng(seed)
    return {f"c{j:02d}": P.category(g, j, **P.WORLDS[world][1])[0] for j in range(n)}


class V104(unittest.TestCase):
    def test_by_hand(self):
        """Even questions: b0, b1, b2, b3. Odd ones: b4, b5, b6, and b1. Without b0, its own list is b1, b4, b5; the leaders are b1 and then, level, b2 to b6"""
        y = np.zeros((7, 48, 3))
        y[:4, ::2] = 1
        y[4:, 1::2] = 1
        y[1] = 1
        z = [x for x in F.cases(y, SETS) if x["brand"] == 0]
        self.assertEqual(len(z), 6)
        for x in z:                                                         # level leaders are ordered by the own list, so the two lists are the same
            self.assertEqual((x["own"], x["board"], x["points"]), ([1, 4, 5], [1, 4, 5], None))
        y[2:4, np.flatnonzero(np.arange(48) % 12 == 1)] = 1                 # now b2 and b3 are named a little more than b4 to b6
        for x in [x for x in F.cases(y, SETS) if x["brand"] == 0]:
            self.assertEqual((set(x["own"]), set(x["board"]), x["won"]), ({1, 4, 5}, {1, 2, 3}, 1))
            self.assertAlmostEqual(x["points"], 1 - 1 / 6)

    def test_border_of_a_case(self):
        y = np.zeros((6, 48, 3))
        y[1:] = 1
        y[0, np.arange(48) % 12 < 10] = 1                                   # left out of 2 x 2 questions x 3 AIs = 12 answers a half
        self.assertEqual(len([x for x in F.cases(y, SETS) if x["brand"] == 0]), 6)
        y[0, 10, 0] = 1
        self.assertEqual(len([x for x in F.cases(y, SETS) if x["brand"] == 0]), 0)

    def test_words(self):
        self.assertEqual([F.word(.01, .2, 8), F.word(-.2, -.01, 8), F.word(0, .1, 8), F.word(-.1, 0, 8), F.word(.2, .3, 7), F.word(None, None, 0)],
                         ["YOUR LIST TELLS MORE", "THE LEADERBOARD TELLS MORE"] + ["CAN'T TELL"] * 4)

    def test_a_name_never_seen_is_on_no_list(self):
        """b0 and b1 stand in half of the answers, b2 only in the last set. Where the first half never names b2, no list holds it"""
        y = np.zeros((3, 48, 3))
        y[:2, ::2] = 1
        y[2, 36:] = 1
        for x in F.cases(y, SETS):
            if 3 not in F.SPLITS[x["split"]][0]:
                self.assertNotIn(2, x["own"] + x["board"])
        R = rows({f"c{j}": y for j in range(9)})
        self.assertEqual(S2.same(S2.work(keyed(R)), S.score(R)[0]), [])

    def test_a_word_that_hangs_on_one_category(self):
        by = {f"c{j}": v for j, v in enumerate([.02, .03, .02, .03, .02, .03, .02, .03, -.1])}
        word = lambda b: F.word(*F.interval(list(b.values()))[1:], len(b))
        self.assertEqual(word(by), "CAN'T TELL")
        self.assertEqual(S.without_one(by, word(by)), {"c8": "YOUR LIST TELLS MORE"})

    def test_a_yes_that_is_only_which_ai(self):
        """Very strong habits of each AI give a yes, and the check against each AI's own leaders marks it; two kinds of brands give one without the mark"""
        for world, mark in (("Very strong habits of each AI", True), ("Two kinds of brands, strong", False)):
            a, _ = S.score(rows(made(12, [w for w, _ in P.WORLDS].index(world))))
            self.assertEqual((a["word"], a["only_which_ai"]), ("YOUR LIST TELLS MORE", mark))

    def test_two_scorers(self):
        for w in range(len(P.WORLDS)):
            for drop in (0, 0.03):
                R = rows(made(9, w, w), drop, np.random.default_rng(w))
                a, t = S.score(R)
                self.assertEqual(S2.same(S2.work(keyed(R)), a), [])
                self.assertEqual(len(t), a["beside"]["cases_with_two_different_lists"])

    def test_nothing_missing_breaks_it(self):
        R = rows(made(16, 11))
        blank = lambda keep: [r if keep(r) else {**r, "brands": []} for r in R]
        for X in ([], [r for r in R if r["model"] != K.AIS[1]], [r for r in R if r["set"] != "google"], [r for r in R if r["category"] != "c03"],
                  blank(lambda r: r["model"] != K.AIS[0]), blank(lambda r: False)):
            a, _ = S.score(X)
            json.dumps(a, allow_nan=False)
            self.assertEqual(S2.same(S2.work(keyed(X)), a), [])
        few = [{**r, "brands": [b for b in r["brands"] if b < "b03"]} for r in R]                          # three brands and no more: a list can be shorter than three
        self.assertEqual(S2.same(S2.work(keyed(few)), S.score(few)[0]), [])
        self.assertEqual(S.score(R, [f"c{j:02d}" for j in range(13)])[0]["word"], "NO RESULT")
        self.assertEqual(S.score(R, [f"c{j:02d}" for j in range(14)])[0]["categories"], 14)

    def test_order_of_rows_changes_nothing(self):
        R = rows(made(9, 12))
        self.assertEqual(S.score(R), S.score([R[i] for i in np.random.default_rng(3).permutation(len(R))]))

    def test_the_anchor_has_to_be_older_than_the_first_call(self):
        raw = '{"started_utc": "2026-12-26T06:05:10+00:00"}\n{"started_utc": "2026-12-26T06:05:02Z"}\n{"status": "gap"}\n'
        self.assertEqual([S.anchored_first(t, raw) for t in ("2026-12-26T05:00:00+00:00", "2026-12-26T06:05:02+00:00", "2026-12-26T07:00:00+00:00")], [True, False, False])
        self.assertFalse(S.anchored_first("2026-12-26T05:00:00+00:00", ""))

    def test_short_category_leaves(self):
        R = [r for r in rows(made(2, 9)) if not (r["category"] == "c00" and r["set"] == "openai" and int(r["question"][-2:]) < 27 and r["model"] == K.AIS[0])]
        C, left = S.cubes(R)
        self.assertEqual((list(C), left), (["c01"], ["c00"]))


if __name__ == "__main__":
    unittest.main()
